"""Private, opt-in tracker for a host-managed question lifecycle.

Only opaque identifiers and lifecycle state are stored. This module never sends
messages and never stores question/reply text or grants authority.
"""
import os
from pathlib import Path
import stat
import sqlite3
import uuid


_SCHEMA = """
CREATE TABLE IF NOT EXISTS questions (
    question_id TEXT PRIMARY KEY,
    task_id TEXT NOT NULL,
    decision_id TEXT NOT NULL,
    revision INTEGER NOT NULL,
    requester_id TEXT NOT NULL,
    channel_id TEXT NOT NULL,
    artifact_id TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('pending', 'claimed', 'replied', 'closed')),
    UNIQUE (task_id, decision_id, revision)
);
"""


def _identifier(value, name):
    if not isinstance(value, str) or not value or len(value) > 200:
        raise ValueError(name + " must be a non-empty opaque identifier")
    if any(ord(character) < 32 for character in value):
        raise ValueError(name + " contains a control character")
    return value


def _revision(value):
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError("revision must be a non-negative integer")
    return value


class PendingLedger:
    """SQLite-backed, opt-in tracker. Callers must supply opaque, non-secret IDs."""

    def __init__(self, path):
        self.path = Path(path)
        if ".." in self.path.parts:
            raise ValueError("path traversal refused")
        if os.uname().sysname == "Darwin" and self.path.parts[1:2] in (("var",), ("tmp",)):
            self.path = Path("/private").joinpath(*self.path.parts[1:])
        parent = self.path.parent
        if any(entry.is_symlink() for entry in self.path.parents):
            raise PermissionError("database directory must not use symlinks")
        missing = []
        cursor = parent
        while True:
            try:
                info = cursor.lstat()
            except FileNotFoundError:
                missing.append(cursor)
                cursor = cursor.parent
                continue
            if stat.S_ISLNK(info.st_mode):
                raise PermissionError("database directory path must not use symlinks")
            self._check_private_directory(cursor)
            break
        for directory in reversed(missing):
            directory.mkdir(mode=0o700)
            self._check_private_directory(directory)
        self._check_private_directory(parent)
        if self.path.is_symlink():
            raise PermissionError("database path must not be a symlink")
        if self.path.exists():
            self._check_private_file(self.path)
        else:
            descriptor = os.open(str(self.path), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            os.close(descriptor)
        self._check_private_file(self.path)
        with self._connect() as connection:
            connection.executescript(_SCHEMA)

    @staticmethod
    def _check_private_directory(path):
        info = path.lstat()
        if stat.S_ISLNK(info.st_mode) or not stat.S_ISDIR(info.st_mode):
            raise PermissionError("database parent must be a real directory")
        if info.st_uid != os.getuid() or info.st_mode & 0o077:
            raise PermissionError("database parent must be owned by this user and private")

    @staticmethod
    def _check_private_file(path):
        info = path.lstat()
        if stat.S_ISLNK(info.st_mode) or not stat.S_ISREG(info.st_mode):
            raise PermissionError("database must be a regular file")
        if info.st_nlink != 1 or info.st_uid != os.getuid() or info.st_mode & 0o077:
            raise PermissionError("database must be owned by this user and private")

    def _connect(self):
        connection = sqlite3.connect(str(self.path), timeout=10)
        connection.execute("PRAGMA journal_mode=WAL")
        connection.execute("PRAGMA synchronous=FULL")
        return connection

    @staticmethod
    def _scope(task_id, decision_id, revision, requester_id, channel_id):
        return (
            _identifier(task_id, "task_id"),
            _identifier(decision_id, "decision_id"),
            _revision(revision),
            _identifier(requester_id, "requester_id"),
            _identifier(channel_id, "channel_id"),
        )

    def create(self, task_id, decision_id, revision, requester_id, channel_id, artifact_id):
        """Create a pending question scope and return its opaque question ID."""
        scope = self._scope(task_id, decision_id, revision, requester_id, channel_id)
        artifact_id = _identifier(artifact_id, "artifact_id")
        question_id = uuid.uuid4().hex
        with self._connect() as connection:
            connection.execute(
                "INSERT INTO questions VALUES (?, ?, ?, ?, ?, ?, ?, 'pending')",
                (question_id, *scope, artifact_id),
            )
        return question_id

    def claim(self, question_id, task_id, decision_id, revision, requester_id, channel_id):
        """Atomically claim one dispatch. True means the caller may send once.

        Claim before sending. A crash after claim can lose a message, by design,
        because the module guarantees at-most-once dispatch authorization.
        """
        scope = self._scope(task_id, decision_id, revision, requester_id, channel_id)
        question_id = _identifier(question_id, "question_id")
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT status FROM questions WHERE question_id=? AND task_id=? "
                "AND decision_id=? AND revision=? AND requester_id=? AND channel_id=?",
                (question_id, *scope),
            ).fetchone()
            if not row or row[0] != "pending":
                return False
            latest = connection.execute(
                "SELECT MAX(revision) FROM questions WHERE task_id=? AND decision_id=?",
                scope[:2],
            ).fetchone()[0]
            if latest != revision:
                return False
            changed = connection.execute(
                "UPDATE questions SET status='claimed' WHERE question_id=? AND status='pending'",
                (question_id,),
            ).rowcount
            return changed == 1

    def record_reply(self, question_id, task_id, decision_id, revision, requester_id,
                     channel_id, *, complete):
        """Record receipt metadata only. Partial replies stay held and return False."""
        scope = self._scope(task_id, decision_id, revision, requester_id, channel_id)
        question_id = _identifier(question_id, "question_id")
        if not isinstance(complete, bool):
            raise ValueError("complete must be boolean")
        if not complete:
            return False
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            latest = connection.execute(
                "SELECT MAX(revision) FROM questions WHERE task_id=? AND decision_id=?",
                scope[:2],
            ).fetchone()[0]
            if latest != revision:
                return False
            changed = connection.execute(
                "UPDATE questions SET status='replied' WHERE question_id=? AND task_id=? "
                "AND decision_id=? AND revision=? AND requester_id=? AND channel_id=? "
                "AND status='claimed'",
                (question_id, *scope),
            ).rowcount
            return changed == 1

    def revise(self, question_id, task_id, decision_id, revision, requester_id,
               channel_id, new_revision, artifact_id):
        """Open a new monotonic revision. Old replies and claims become stale."""
        scope = self._scope(task_id, decision_id, revision, requester_id, channel_id)
        new_revision = _revision(new_revision)
        artifact_id = _identifier(artifact_id, "artifact_id")
        if new_revision <= revision:
            raise ValueError("new_revision must be greater than revision")
        question_id = _identifier(question_id, "question_id")
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT status FROM questions WHERE question_id=? AND task_id=? "
                "AND decision_id=? AND revision=? AND requester_id=? AND channel_id=?",
                (question_id, *scope),
            ).fetchone()
            latest = connection.execute(
                "SELECT MAX(revision) FROM questions WHERE task_id=? AND decision_id=?",
                scope[:2],
            ).fetchone()[0]
            if not row or latest != revision:
                raise ValueError("question scope is missing or stale")
            new_id = uuid.uuid4().hex
            connection.execute(
                "INSERT INTO questions VALUES (?, ?, ?, ?, ?, ?, ?, 'pending')",
                (new_id, scope[0], scope[1], new_revision, scope[3], scope[4], artifact_id),
            )
            return new_id

    def close(self, question_id, task_id, decision_id, revision, requester_id,
              channel_id, artifact_id, *, artifact_verified):
        """Close only after the caller verifies the dependent artifact explicitly."""
        scope = self._scope(task_id, decision_id, revision, requester_id, channel_id)
        question_id = _identifier(question_id, "question_id")
        artifact_id = _identifier(artifact_id, "artifact_id")
        if artifact_verified is not True:
            return False
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            latest = connection.execute(
                "SELECT MAX(revision) FROM questions WHERE task_id=? AND decision_id=?",
                scope[:2],
            ).fetchone()[0]
            if latest != revision:
                return False
            changed = connection.execute(
                "UPDATE questions SET status='closed' WHERE question_id=? AND task_id=? "
                "AND decision_id=? AND revision=? AND requester_id=? AND channel_id=? "
                "AND artifact_id=? AND status='replied'",
                (question_id, *scope, artifact_id),
            ).rowcount
            return changed == 1
