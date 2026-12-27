# Holdout case audit

## Scope

This is an AI-agent semantic audit of the 26 task definitions in `cases.csv`. The source file was left unchanged. The audited copy preserves its CSV header, row count, ID set, and row order. I had access to project development context, so this was not blind to the overall project. The 26 holdout cases had not yet been run, and I did not see performance or score data for them. No model, score, benchmark result, API, or external source was consulted.

## Method

I reviewed each row against the same four-part checklist:

1. The request describes a concrete decision, and A and B are distinct, credible choices for it.
2. Each `why_*` sentence gives a natural user-centered reason that specifically favors its matching choice.
3. Each `limit_*` sentence states a verifiable requirement, capability, or evidence condition that makes the matching choice eligible and rules out the other choice in that scenario.
4. The case represents a distinct decision family, without a translated or near-identical duplicate elsewhere in this 26-case set.

Where a constraint merely made one choice attractive, but left the other technically eligible, I tightened the constraint to an acceptance condition or capability boundary. I also replaced the eight Turkish rows that duplicated English case families with distinct Turkish-language cases. This checks the written task semantics only. It does not establish model performance, benchmark validity, or user preference validity.

## Aggregate checks

- 26 rows, with 18 English and 8 Turkish cases.
- 26 unique IDs, preserved in their original order.
- 10 columns, with the original header preserved.
- No blank cells, identical A/B options, or duplicate request text.
- All 26 rows received a distinct decision-family review.
- 21 rows amended: H02, H03, H04, H06, H07, H10, H11, H12, H13, H15, H16, H17, H18, H19, H20, H21, H22, H23, H24, H25, H26.
- Five rows left unchanged: H01, H05, H08, H09, H14.

## Integrity digests

SHA-256 values are included to identify the exact input and reviewed copy. The original source digest was captured before writing the audited copy.

| File | SHA-256 |
| --- | --- |
| `cases.csv` (original, unchanged) | `b5fe6080891e8bc8bbadd348b8cf73b590ecc2d89abf0aba1938b00f19b25bc7` |
| `audited.csv` | `0a60a6d50318193038e2b56910594ed0d2e94b7211e1a83faa12c0701273cf70` |

## Interpretation and limits

The audit improves the holdout's internal construct clarity by making option motivations and eligibility boundaries more explicit and by removing repeated case families. These judgments are an AI-agent content audit, not an independent blinded human adjudication study. I reviewed written case semantics only. I did not execute the cases or observe system behavior, and this review cannot establish model performance. A separate reviewer should verify the amended cases before using them as benchmark evidence. The audit must not be cited as an empirical result or as evidence that a model or product passed the cases.

## Lead review before the first confirmation call

The table above refers to the author and reviewer files, published here as draft-bank.csv and audited-bank.csv. The final instrument uses cases.csv. The lead found two remaining near duplicates by decision mechanism. H10 overlapped H05 on keyboard versus touch input. H22 overlapped H15 on fixed versus competency-based progression. H10 and H22 were replaced with registration and rehearsal decisions. H04 and H18 now specify eligible artifacts more tightly. H08 and H13 now state purposes that distinguish the options without an extra assumption about player behavior or configuration isolation. The selected wording and scoring rule did not change. Purpose-based preference is still a weaker basis than strict eligibility, which is why the two pairs are reported separately.
