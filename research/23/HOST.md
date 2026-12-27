# Unsaid host receipt and hold check

## Scope

This is a short offline synthetic check of the Unsaid 0.8.0 Python host modules. It follows a split flow across intake evidence discovery, a Telegram-shaped communication callback, and execution/delivery holds. The script uses a temporary inbox, a temporary synthetic profile selecting `telegram`, an in-process requester callback, and a temporary SQLite ledger. It does not read an ambient profile, contact a provider, open a real session, or inspect private or holdout data.

From the public Unsaid repository root, the command for the final research location is:

```sh
python3 -B research/23/host_check.py --plugin-root plugin
```

Exit status was 0. Both iterations reported the same results:

- One synthetic dispatch was submitted. A repeated claim was refused. A second workflow dispatch call for the same task, decision and revision was blocked by the ledger's unique scope constraint before the callback ran. The callback count remained one. That repeated call raises `sqlite3.IntegrityError` rather than returning a structured duplicate status.
- A mismatched transport binding was rejected before receipt recording.
- The text `Okay, thanks` with `complete=False` was not accepted. Supplying the decision key as a pending hold kept it held, suppressed another dependent question, allowed independent work to proceed, and granted no authority.
- The same authenticated text with `complete=True` was returned and the synthetic artifact could be closed after the caller asserted it had been verified. This demonstrates that the module does not determine whether text answers the question. Semantic completeness is a host-supplied judgment.
- A locally solvable fact routed to `check_evidence` without dispatch. A permission observation routed to `gate_action`, with no dispatch and no authority grant.
- Each case was repeated twice with fresh temporary state. All assertions passed.

## Boundary and limitations

Transport validation checks authentication metadata and exact channel, recipient, context and revision binding. It does not establish that the reply semantically resolves the observation. `receive_verified` forwards a host-provided `complete` boolean to the ledger. If a host marks an unrelated acknowledgement complete, the ledger accepts it. A host must interpret the content, preserve current holds itself, and verify the dependent artifact before resuming. The checkpoint can preserve only the pending keys the host supplies.

The duplicate test covers the SQLite ledger's single-process/scope behavior and repeated claim. A repeated `workflow.dispatch` call is stopped by the unique task/decision/revision row, but currently surfaces a database exception. This check does not test provider authentication, concurrency, restart reconciliation, durable host state, or real message delivery. It does not show that a deployed host supplies correct semantic judgments or retains holds across restarts.
