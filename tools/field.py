#!/usr/bin/env python3
"""Anonymous local outcome counts for optional human evaluation."""
import argparse
import fcntl
import json
import os
from pathlib import Path
import stat
import sys

CONDITIONS = ("off", "skill", "plugin")
ACCEPTANCE = ("unchanged", "revised", "abandoned")
CORRECTNESS = ("correct", "incorrect", "unknown")


def _number(value, name):
    try:
        result = int(value)
    except (TypeError, ValueError):
        raise ValueError(name + " must be a non-negative integer")
    if str(result) != str(value) or result < 0:
        raise ValueError(name + " must be a non-negative integer")
    return result


def record(path, condition, acceptance, correctness, elapsed, edit, interruptions):
    if condition not in CONDITIONS or acceptance not in ACCEPTANCE or correctness not in CORRECTNESS:
        raise ValueError("unknown condition or outcome")
    row = {"condition": condition, "acceptance": acceptance,
           "correctness": correctness, "elapsed_seconds": _number(elapsed, "elapsed"),
           "edit_seconds": _number(edit, "edit"), "interruptions": _number(interruptions, "interruptions")}
    path = Path(path).expanduser()
    with _parent(path, create=True) as (directory, name):
        try:
            fd = os.open(name, os.O_CREAT | os.O_APPEND | os.O_WRONLY | os.O_NOFOLLOW,
                         0o600, dir_fd=directory)
        except OSError:
            raise ValueError("cannot safely open data file")
        try:
            info = os.fstat(fd)
            if (not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid()
                    or info.st_mode & 0o077 or info.st_nlink != 1):
                raise ValueError("data file must be private and regular")
            fcntl.flock(fd, fcntl.LOCK_EX)
            os.write(fd, (json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n").encode())
            os.fsync(fd)
        finally:
            os.close(fd)


class _parent:
    """Pin every directory without following links, as ProfileStore does."""
    def __init__(self, path, create):
        if ".." in path.parts or not path.name:
            raise ValueError("invalid data path")
        path = Path(os.path.abspath(path))
        if sys.platform == "darwin" and path.parts[1] in ("tmp", "var"):
            path = Path("/private").joinpath(*path.parts[1:])
        self.name = path.name
        self.fd = os.open(path.anchor, os.O_RDONLY | os.O_DIRECTORY)
        try:
            for index, part in enumerate(path.parent.parts[1:], 1):
                if create:
                    try:
                        os.mkdir(part, 0o700, dir_fd=self.fd)
                    except FileExistsError:
                        pass
                next_fd = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW,
                                  dir_fd=self.fd)
                os.close(self.fd)
                self.fd = next_fd
            info = os.fstat(self.fd)
            if (info.st_uid != os.getuid() or info.st_mode & 0o077):
                raise ValueError("data directory must be private and owned by this user")
        except Exception:
            os.close(self.fd)
            raise

    def __enter__(self):
        return self.fd, self.name

    def __exit__(self, *_):
        os.close(self.fd)


def summarize(path):
    result = {c: {"n": 0, "acceptance": {a: 0 for a in ACCEPTANCE},
                  "correctness": {a: 0 for a in CORRECTNESS}, "elapsed_seconds": 0,
                  "edit_seconds": 0, "interruptions": 0} for c in CONDITIONS}
    path = Path(path).expanduser()
    try:
        parent = _parent(path, create=False)
    except FileNotFoundError:
        return result
    with parent as (directory, name):
      try:
        fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=directory)
      except FileNotFoundError:
        return result
      info = os.fstat(fd)
      if (not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid()
              or info.st_mode & 0o077 or info.st_nlink != 1):
        os.close(fd)
        raise ValueError("data file must be private and regular")
      with os.fdopen(fd, encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            c, a, q = row["condition"], row["acceptance"], row["correctness"]
            if c not in result or a not in ACCEPTANCE or q not in CORRECTNESS:
                raise ValueError("invalid record")
            group = result[c]
            group["n"] += 1
            group["acceptance"][a] += 1
            group["correctness"][q] += 1
            for key in ("elapsed_seconds", "edit_seconds", "interruptions"):
                group[key] += _number(row[key], key)
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", default=str(Path.home() / ".local/share/unsaid/field.jsonl"))
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("record")
    add.add_argument("--condition", choices=CONDITIONS, required=True)
    add.add_argument("--acceptance", choices=ACCEPTANCE, required=True)
    add.add_argument("--correctness", choices=CORRECTNESS, required=True)
    add.add_argument("--elapsed", type=int, required=True)
    add.add_argument("--edit", type=int, required=True)
    add.add_argument("--interruptions", type=int, required=True)
    sub.add_parser("report")
    args = parser.parse_args(argv)
    try:
        if args.command == "record":
            record(args.file, args.condition, args.acceptance, args.correctness,
                   args.elapsed, args.edit, args.interruptions)
            print("Recorded one anonymous outcome.")
        else:
            print(json.dumps(summarize(args.file), indent=2, sort_keys=True))
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print("Cannot use this private outcome file: " + str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
