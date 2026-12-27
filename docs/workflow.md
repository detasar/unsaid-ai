# Carry a decision through delivery

Use these Python components only in a host that owns the task and its state. They are optional. The skill and MCP server do not activate them. To try the examples from a checkout, put `plugin/` on the Python import path.

## A choice with known outputs

Suppose a site builder can make a handout or a talk. The host supplies its two supported modes and the cost of an incorrect choice. The model decides whether the brief selects one. Generate the response schema with `schema(options)`, then validate the returned proposal before using it.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from unsaid.choice import evaluate, schema

options = ["handout", "talk"]
response_schema = schema(options)
with TemporaryDirectory() as tmp:
    inbox = Path(tmp) / "inbox"
    request = dict(options=options, stage="intake", key="use",
                   impact="medium", dependent_action="Compose the slides")
    proposal = dict(basis="open", selection=None,
                    question="Will the reader have a presenter or read this alone?")
    step = evaluate(inbox, proposal, **request)
    assert step["next"]["action"] == "ask_focused"
    assert step["selection"] is None
    # After a verified reply requesting a self-contained document.
    proposal = dict(basis="given", selection="handout", question=None)
    result = evaluate(inbox, proposal, **request)
    assert result["selection"] == "handout"
    assert not result["authority_granted"]
```

Use a finite choice only when the real recipient can be served by the given options. Do not constrain creative work to an arbitrary menu. A held result has no usable selection. An unresolved low-impact preference may permit a reversible sample with no question. Read the policy and use the host's review path for anything still undecided. Validate that the work itself reflects the answer.

For general decisions use `inline.checkpoint`. It can avoid a separate model-visible router round. If evidence already settles the work and there are no observations, it skips settings I/O. Supply any previous holds from trusted host state. A fresh model response cannot clear them.

## Delayed answers

```mermaid
flowchart LR
  A[Unresolved choice] --> B{Policy}
  B -->|Source| C[Inspect evidence]
  B -->|Permission| H[Hold the action]
  B -->|Eligible| D[Claim one ticket]
  D --> E[Host sends once]
  E --> F[Continue independent work]
  E --> G{Verified current reply}
  G -->|Partial| I[Keep hold]
  G -->|Complete| J[Apply to this revision]
  J --> K[Verify artifact and close]
```

1. Supply `workflow.dispatch` with a private [ledger](pending.md), a consented channel, opaque requester and artifact IDs, task ID, decision revision and a trusted provider callback. Treat a different preferred channel as a hold. A policy recommendation by itself never sends a message.
2. The callback receives `ticket, question`. Pin the verified recipient and record the provider's outbound message ID with that ticket in protected host storage. The ledger tracks lifecycle state only. An uncertain send consumes the claim. Reconcile it with the provider before doing anything else. Reject duplicate creation for the same task, key and revision.
3. In this workflow use `Binding(channel, recipient, provider_message_id, ticket.question_id)`. The last field identifies **this specific question**. Pass that same token to the [provider normalizer](relay.md) as `revision`. The numeric task revision is separate, in `ticket.scope[2]`. Using the number as the binding token fails because unrelated questions may both belong to revision zero.
4. Verify origin, sender, thread, current task and provider event ID before processing. Reconstruct the binding from trusted storage. Call `receive_verified(ledger, ticket, binding, reply, complete=...)` only after assessing meaning. A partial answer leaves a hold. For a correction create a newer revision. Keep independent work running. Host state and identity checks must survive a restart.
5. After applying an accepted answer, inspect the output. Call `ticket.finish(ledger, artifact=artifact_id, verified=True)` only for the verified artifact. A successful close confers no authority to send or publish.

See the [executable mock round trip](../tests/test_workflow.py). Real provider authentication, dispatch, deduplication and resumption remain host responsibilities. No external message is sent during installation or testing.
