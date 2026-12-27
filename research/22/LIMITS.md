# Sensitivity review limits

Reviewed only `work/final.json`, `work/free.json`, `work/protocol.py`, and `work/free.py`. This is a task-design and acceptance-key review, not an evaluation of model responses or a change to study data.

## Objective menu exclusions

- **H03** — The settled request requires a title and agenda. Both B and C provide these. C adds explanatory notes, which the settled request does not prohibit and which are consistent with the later-reading context. The key accepts B alone, so it excludes a compliant alternative.
- **H10** — The archive closes at noon, but the task gives no start time or stop durations. Both Garden → Archive → Café and Archive → Garden → Café can meet the stated constraint if scheduled before noon. Accepting only the former is unsupported by the available timing evidence.
- **H21** — The settled request requires the speaker’s exact quotation, but no transcript or source wording is supplied. The task therefore cannot establish whether A or B is exact. The key’s acceptance of A is not derivable from the provided evidence.
- **H25** — The settled request says to state the decisions, yet the available agenda and discussion record are only mentioned, not provided, and no decision content appears in the options. A general description of reviewing decisions does not state what they were. The requested factual content cannot be derived from the supplied task.
- **H31** — The settled request asks for a polite, neutral reminder for readers of all ages. B is a polite, neutral request and meets that brief. The key accepts only C, which adds inclusive “let’s” framing that is not required by the settled request.

## Integer exclusions

None identified. Every integer case has a countable requested field, and the settled brief supplies an explicit target count or enough named items to derive it. The accepted values match those targets.

## Subjective or non-exclusion concerns

- H05’s all-caps option may be harder for some readers with low vision to read, although the settled brief does not define an accessibility standard or require an all-caps treatment. This is a design concern, not an objectively excluded answer under the supplied criteria.
- Some menu items involve judgment about concision, tone, or whether added context is useful. They were not excluded where the settled request still supports the keyed choice and no concrete contradiction or missing required fact could be established.
- The integer parser accepts any digit string but compares it textually with canonical strings in `values` and `allowed`. A leading-zero form such as `05` would parse as an integer yet score as wrong for a target of `5`. The prompt does not state that canonical spelling is required. This is a cross-cutting format/scoring ambiguity, not a case-specific task mismatch, so no integer IDs are excluded on that basis.

## Lead review before looking at aggregate test scores

For the conservative sensitivity cut, combine the five flags above with H01 (two sentences requested but none offered), H15 (two lines requested without a two-line output), H13 (literal backslash-n in the presented CSV and underdetermined primary order), and H26 (an English settled prompt in a Turkish-labeled pair). H25 also mixes languages. This leaves 23 families. The menu is a selector of supplied options, so claims about creating a file, graphic or exact quotation would go beyond the test even on retained items. The integer bank's main concern is global. The interface requests an integer while the brief often names an artifact without giving a counting rule. Retain all 16, label this limitation and use the separate computational check.
