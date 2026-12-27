# Optional pending decision tracker

This small SQLite component is opt-in. The default MCP server and skill do not use it. A host may use it when it already knows the task, decision, revision, requester and verified channel.

The ledger stores opaque IDs and lifecycle state only. It does not store question or answer text, contact details, credentials, or permission grants. The host keeps content transiently and applies accepted answers itself. This component does not send messages.

## API

```python
from unsaid.pending import PendingLedger

ledger = PendingLedger(private_dir / "pending.sqlite3")
scope = ("task-id", "decision-id", 0, "requester-id", "session-id")
question_id = ledger.create(*scope, artifact_id="artifact-id")

if ledger.claim(question_id, *scope):
    # Send once through the verified channel.
    pass

# Call after the host determines that the answer resolves this decision.
accepted = ledger.record_reply(question_id, *scope, complete=True)

# A changed decision gets a higher revision and a new question ID.
next_id = ledger.revise(question_id, *scope, new_revision=1,
                        artifact_id="new-artifact-id")

# Close only after checking the dependent artifact.
closed = ledger.close(next_id, "task-id", "decision-id", 1,
                      "requester-id", "session-id", "new-artifact-id",
                      artifact_verified=True)
```

Every ID must be opaque and non-secret. Do not use names, email addresses, phone numbers, message text or tokens. Keep the database in a user-private directory. New directories are created with mode `0700`. Existing directories must already be owned by the current user and private. The database must be a private regular file, and symlink paths are rejected.

Claim before sending. The SQLite transaction allows only one process to claim a revision. A crash after a claim can result in no message. The guarantee is at-most-once dispatch authorization, not exactly-once delivery. Stale revisions and mismatched requester or channel bindings fail. Partial answers remain held. A newer revision invalidates prior claims and replies.

The caller decides whether a reply is semantically complete. The ledger cannot judge its meaning. A corrected answer should be associated with a higher revision. Closing also requires the caller to confirm that the dependent artifact was checked. Nothing in this API grants authority for consequential actions.

## Limits

The component does not restore host execution, ask the user, receive replies, verify files, or synchronize devices. After restart, the host must reconcile external messages and resume work itself. Hosts should keep question and answer content out of logs as well as the ledger.
