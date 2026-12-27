# Connect a verified requester channel

**For host developers.** The default MCP server still exposes only `unsaid_route`. Installing Unsaid does not give it access to a conversation, inbox, account or delivery channel. This optional Python interface is for a host that already has a verified way to reach the requester.

## Where a call can be removed

A split host can receive a recommendation to ask, return to the model, and invoke another tool to send the proposed question. The adapter can evaluate the same rule and ask inside one tool invocation. A caller that already knows what to deliver should still be able to save directly.

```mermaid
flowchart TD
    A[Evidence or reply arrives] --> B{Different work still possible?}
    B -->|No| C[Honor pending holds and continue]
    B -->|Yes| D[Evaluate saved stage policy]
    D --> E{First action}
    E -->|Check evidence| F[Inspect an authorized source]
    E -->|Permission| G[Hold the dependent action]
    E -->|Reversible| H[Offer an editable sample]
    E -->|Ask| I{Verified session available?}
    I -->|Yes| J[Claim one dispatch and ask]
    I -->|No| G
    J --> K{Current reply verified?}
    K -->|Yes| L[Apply the reply and check the result]
    K -->|Pending| M[Continue independent work]
    F --> A
```

## Try it locally

From the extracted plugin directory, run the following with Python 3.9+ on a POSIX system. It reads an isolated default policy, calls a fictional requester once and performs no external operations.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from unsaid.session import DecisionSession

with TemporaryDirectory() as folder:
    def ask(key, question):
        return "Count the time the room was occupied."

    session = DecisionSession(Path(folder) / "inbox", ask)
    result = session.resolve(
        stage="execution",
        basis="open",
        observations=[dict(
            key="unit",
            kind="preference",
            impact="high",
            solvable_by="user",
            question="Should overlapping reservations count once or twice?",
            dependent_action="Compute the usage total",
        )],
    )
    assert result["status"] == "reply" and result["key"] == "unit"
    assert result["policy"]["authority_granted"] is False
```

A practical host can register `RESOLVE_TOOL` and bind its handler to `session.resolve`. Supply the host's actual inbox path and trusted callback at construction. Expose only the interface the assistant is meant to use. The default skill and server refer to the read-only route. The study's [policy builder](../research/20/trial.py) shows the matching instruction for a combined host.

| Status | What the host knows | Next responsibility |
| --- | --- | --- |
| `routed` | The adapter did not dispatch a session question | Follow the policy. A permission gate, evidence check or different channel may still be pending |
| `pending` | No verified synchronous answer is available | Preserve the hold. Reconcile the original attempt through the host before any further contact |
| `reply` | The callback returned nonempty text for a key | Validate meaning and scope, apply only the resolved part and check the actual work |

## Ownership and safety

- Bind a single instance to a trusted job, decision and revision. Keep that instance across repeated or concurrent calls. A model-supplied key alone cannot establish identity. Authenticate the recipient and check the active revision before returning text. Reject stale or mismatched replies in the host.
- The callback is claimed before dispatch. A timeout, empty result or exception consumes that claim. A second call cannot resend the question or poll for an answer. A host with a nonblocking channel can return `None` and deliver the verified reply later through its normal event handling. The host owns durable pending state and must reconcile it across restarts.
- The returned policy is the pre-contact decision. Its holds remain visible. A reply may be partial or unrelated. Validate the reply before releasing any dependent work. Permission requests always require the host's separate authorization path.
- Keep question text minimal and review it before sending. Do not record model observations, contacts or replies in analytics. No external messaging implementation is included.
- Do not allow a model to create a fresh session to evade a hold. If the host cannot enforce that boundary, retain the read-only server.

[Study 20](../research/20/) evaluates this interface with an instantaneous scripted recipient. The cost and reliability of live messaging remain unknown.
