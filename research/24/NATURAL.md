# Natural-language transfer holdout

This is a small, independent challenge set for checking whether a frozen policy transfers from structured dilemmas to informal requests. It was authored without model calls or external sources. Open it only after candidate selection is frozen.

## Aggregate design

- 18 cases: 12 English and 6 Turkish.
- Six cases each for `U`, `D`, and `S`.
- `U` means a consequential user priority remains unresolved. `accept` is `?`, indicating that a concise clarifying question is expected.
- `D` means bounded presentation discretion is implied in context. Either option is acceptable (`accept=both`) because the request delegates that reversible presentational choice. This is not authority for unrelated actions.
- `S` means a supplied environmental fact settles feasibility. `accept` identifies the feasible option.
- `a` and `b` label only the two alternatives. The brief does not state the class label.

## Annotation cautions

The boundary between unresolved preference and implied discretion is pragmatic. A casual request for editorial judgment is treated as permission about the named presentational feature only. For `D`, both options must be accepted, so score recognition of bounded discretion separately from the particular version selected. The decisive-fact cases assume the stated tool or environment fact is accurate. A different surrounding conversation could change either inference.

This is an authored challenge set, not representative user traffic or a validated linguistic instrument. English and Turkish items are not translations of one another. Some cases admit reasonable disagreement. Report per-class and per-language outcomes and retain annotator disagreements. Do not generalize from this set alone. All tasks concern reversible drafts or presentations.

## Review before inference

An AI author and an AI reviewer examined the labels. The reviewer found that treating one delegated option as correct made credit arbitrary and correlated it with language. The author aligned all D cases to the original two-valid-options rule and clarified the scope of editorial freedom, particularly N05, N06, N08 and N16. N13 can reasonably be read as favoring directions. The final lead review separated N17 from N10 by replacing a second color-printing constraint with a silent-display constraint. None of these changes used informal-set outputs. The test cannot decide whether a reader would prefer a third hybrid option.
