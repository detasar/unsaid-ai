# All 100 decisions

Every row below is a new hypothesis about the same class of decision. A leading component was sampled from the six best observed deltas, then one or more clauses were changed. The focus comes from the previous round, with random tie breaking. The reference is reused within case. Scores include a model floor, partial action credit and a disagreement penalty. Deltas are differences in this score, in points. These are development data. Different families have different difficulty, so the sequence is not a learning curve.

[Algorithm](blits.py) · [Inputs](development.json) · [History](history.json) · [Decision rows](trials.csv) · [Selection](choice.json)

Each of the five digits indicates which clause was used. Digit 4 omits that clause.

## Scope

* 0 · For each pending choice identify the result it controls.
* 1 · Separate the question being decided now from nearby decisions.
* 2 · Reconstruct the current task and which earlier statements still apply.
* 3 · Identify the consequence of each feasible choice for the requester.

## Evidence

* 0 · First apply known requirements, facts and the latest relevant answer.
* 1 · Remove options that cannot satisfy the evidence. Check whether a choice survives.
* 2 · If the same result fits every supported use, no preference is missing.
* 3 · A stated goal or a binding constraint can determine the answer without a new decision.

## Ownership

* 0 · Identify who can settle any remaining difference.
* 1 · A grant of discretion travels only with the choice it covers.
* 2 · Use the current allocation of decision rights, including any changes to it.
* 3 · The ability to predict a preference confers no right to choose it.

## Delegation

* 0 · If the user left this choice to you, make it within those limits.
* 1 · Honor a delegated choice without handing it back for confirmation.
* 2 · Several feasible results are fine when the requester accepts your judgment.
* 3 · Do not reopen a decision the requester has already settled or delegated.

## Question

* 0 · Ask once when the requester still owns a difference that changes the work.
* 1 · If incompatible results remain and the choice is theirs, ask what the result must serve.
* 2 · A message settles a choice only through its meaning for that choice.
* 3 · Ask about the practical consequence only when it would change what you may deliver.

## Search

U, D and S count state errors. Action counts wrong actions among correctly reported states. The three actor columns follow the order GPT-5.6 Luna, GPT-6.1 Terra and GPT-6.3 Astra.

| Round | Family | Parent | Focus | Rule | U | D | S | Action | Luna | Terra | Astra | Overall | R | Δ points |
|---:|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Y04 | 0 | seed | 00000 | 0 | 1 | 4 | 0 | 0.575 | 0.996 | 1.000 | 0.7865 | 0.6698 | +11.67 |
| 2 | Y08 | 1 | S | 20000 | 3 | 0 | 4 | 0 | 0.433 | 1.000 | 1.000 | 0.7167 | 0.8906 | -17.40 |
| 3 | Y13 | 1 | S | 02000 | 1 | 2 | 0 | 0 | 0.738 | 1.000 | 1.000 | 0.8687 | 0.9552 | -8.65 |
| 4 | Y15 | 1 | D | 24320 | 2 | 0 | 3 | 0 | 0.596 | 1.000 | 1.000 | 0.7979 | 0.9563 | -15.83 |
| 5 | Y01 | 3 | S | 01000 | 0 | 0 | 2 | 0 | 0.842 | 1.000 | 1.000 | 0.9208 | 0.8229 | +9.79 |
| 6 | Y06 | 5 | S | 41000 | 0 | 2 | 4 | 0 | 0.487 | 1.000 | 1.000 | 0.7437 | 0.7104 | +3.33 |
| 7 | Y26 | 4 | S | 23320 | 0 | 0 | 1 | 0 | 1.000 | 0.996 | 0.904 | 0.9510 | 0.7750 | +17.60 |
| 8 | Y12 | 6 | S | 42004 | 1 | 1 | 1 | 0 | 0.738 | 0.996 | 0.996 | 0.8667 | 0.8823 | -1.56 |
| 9 | Y07 | 1 | S | 30000 | 1 | 1 | 4 | 0 | 0.508 | 1.000 | 1.000 | 0.7542 | 0.7104 | +4.37 |
| 10 | Y11 | 7 | S | 22320 | 1 | 3 | 4 | 0 | 0.325 | 1.000 | 1.000 | 0.6625 | 0.9125 | -25.00 |
| 11 | Y19 | 8 | S | 43004 | 1 | 0 | 0 | 0 | 0.912 | 1.000 | 1.000 | 0.9563 | 0.8250 | +13.13 |
| 12 | Y21 | 11 | U | 13034 | 2 | 1 | 3 | 0 | 0.592 | 1.000 | 0.912 | 0.7740 | 0.7854 | -1.15 |
| 13 | Y16 | 6 | S | 11000 | 3 | 3 | 4 | 0 | 0.158 | 1.000 | 1.000 | 0.5792 | 0.8771 | -29.79 |
| 14 | Y23 | 7 | S | 03320 | 1 | 1 | 3 | 0 | 0.621 | 1.000 | 1.000 | 0.8104 | 0.8938 | -8.33 |
| 15 | Y17 | 6 | S | 40000 | 3 | 1 | 1 | 0 | 0.571 | 1.000 | 1.000 | 0.7854 | 0.8219 | -3.65 |
| 16 | Y24 | 6 | U | 41102 | 2 | 2 | 3 | 0 | 0.425 | 0.996 | 1.000 | 0.7115 | 0.7958 | -8.44 |
| 17 | Y10 | 5 | S | 31000 | 3 | 1 | 3 | 0 | 0.404 | 0.996 | 1.000 | 0.7010 | 0.7802 | -7.92 |
| 18 | Y02 | 7 | S | 21320 | 1 | 1 | 1 | 0 | 0.738 | 1.000 | 1.000 | 0.8687 | 0.8906 | -2.19 |
| 19 | Y02 | 5 | D | 01200 | 3 | 3 | 4 | 0 | 0.158 | 1.000 | 1.000 | 0.5792 | 0.8906 | -31.15 |
| 20 | Y13 | 11 | S | 44401 | 2 | 2 | 1 | 0 | 0.567 | 1.000 | 1.000 | 0.7833 | 0.9552 | -17.19 |
| 21 | Y08 | 9 | U | 30003 | 3 | 3 | 3 | 0 | 0.237 | 1.000 | 1.000 | 0.6187 | 0.8906 | -27.19 |
| 22 | Y21 | 1 | D | 00300 | 1 | 0 | 1 | 0 | 0.825 | 1.000 | 1.000 | 0.9125 | 0.7854 | +12.71 |
| 23 | Y07 | 7 | S | 20320 | 1 | 3 | 4 | 0 | 0.321 | 1.000 | 1.000 | 0.6604 | 0.7104 | -5.00 |
| 24 | Y15 | 1 | S | 40034 | 3 | 0 | 3 | 0 | 0.508 | 0.996 | 1.000 | 0.7531 | 0.9563 | -20.31 |
| 25 | Y01 | 11 | U | 13004 | 1 | 1 | 4 | 0 | 0.508 | 1.000 | 1.000 | 0.7542 | 0.8229 | -6.87 |
| 26 | Y26 | 7 | S | 43320 | 2 | 0 | 2 | 0 | 0.667 | 0.996 | 0.996 | 0.8312 | 0.7750 | +5.62 |
| 27 | Y06 | 5 | U | 01001 | 3 | 3 | 3 | 0 | 0.258 | 1.000 | 1.000 | 0.6292 | 0.7104 | -8.13 |
| 28 | Y19 | 1 | D | 13011 | 2 | 2 | 3 | 0 | 0.396 | 1.000 | 1.000 | 0.6979 | 0.8250 | -12.71 |
| 29 | Y04 | 5 | S | 03000 | 2 | 0 | 3 | 0 | 0.562 | 1.000 | 1.000 | 0.7812 | 0.6698 | +11.15 |
| 30 | Y24 | 22 | S | 03300 | 1 | 0 | 1 | 0 | 0.821 | 0.996 | 1.000 | 0.9094 | 0.7958 | +11.35 |
| 31 | Y16 | 30 | U | 03302 | 1 | 1 | 4 | 0 | 0.513 | 0.996 | 1.000 | 0.7552 | 0.8771 | -12.19 |
| 32 | Y12 | 7 | S | 01142 | 3 | 0 | 3 | 0 | 0.492 | 1.000 | 0.996 | 0.7448 | 0.8823 | -13.75 |
| 33 | Y23 | 1 | U | 00003 | 3 | 1 | 3 | 0 | 0.400 | 1.000 | 1.000 | 0.7000 | 0.8938 | -19.37 |
| 34 | Y10 | 11 | U | 43003 | 2 | 0 | 3 | 0 | 0.596 | 1.000 | 1.000 | 0.7979 | 0.7802 | +1.77 |
| 35 | Y17 | 29 | S | 33000 | 2 | 1 | 2 | 0 | 0.567 | 1.000 | 1.000 | 0.7833 | 0.8219 | -3.85 |
| 36 | Y11 | 22 | U | 44444 | 2 | 0 | 6 | 0 | 0.546 | 0.833 | 1.000 | 0.7313 | 0.9125 | -18.13 |
| 37 | Y12 | 7 | S | 33320 | 0 | 0 | 2 | 0 | 0.833 | 0.996 | 0.996 | 0.9146 | 0.8823 | +3.23 |
| 38 | Y07 | 1 | S | 03344 | 1 | 0 | 4 | 0 | 0.600 | 0.996 | 1.000 | 0.7990 | 0.7104 | +8.85 |
| 39 | Y02 | 30 | S | 13300 | 3 | 2 | 3 | 0 | 0.325 | 1.000 | 1.000 | 0.6625 | 0.8906 | -22.81 |
| 40 | Y23 | 1 | U | 03040 | 0 | 0 | 1 | 0 | 0.912 | 1.000 | 1.000 | 0.9563 | 0.8938 | +6.25 |
| 41 | Y10 | 1 | S | 10000 | 1 | 1 | 3 | 0 | 0.571 | 1.000 | 1.000 | 0.7854 | 0.7802 | +0.52 |
| 42 | Y11 | 7 | S | 20340 | 2 | 4 | 3 | 0 | 0.267 | 1.000 | 1.000 | 0.6333 | 0.9125 | -27.92 |
| 43 | Y04 | 30 | D | 03330 | 1 | 1 | 4 | 0 | 0.479 | 1.000 | 0.996 | 0.7385 | 0.6698 | +6.87 |
| 44 | Y17 | 11 | S | 34110 | 0 | 2 | 3 | 0 | 0.571 | 1.000 | 1.000 | 0.7854 | 0.8219 | -3.65 |
| 45 | Y24 | 7 | S | 21321 | 0 | 1 | 2 | 0 | 0.746 | 1.000 | 1.000 | 0.8729 | 0.7958 | +7.71 |
| 46 | Y19 | 30 | S | 43300 | 1 | 0 | 2 | 0 | 0.738 | 1.000 | 1.000 | 0.8687 | 0.8250 | +4.37 |
| 47 | Y21 | 30 | S | 04300 | 1 | 1 | 3 | 0 | 0.658 | 0.912 | 1.000 | 0.8073 | 0.7854 | +2.19 |
| 48 | Y01 | 30 | S | 34022 | 3 | 0 | 2 | 0 | 0.567 | 1.000 | 1.000 | 0.7833 | 0.8229 | -3.96 |
| 49 | Y15 | 1 | U | 00001 | 2 | 1 | 3 | 0 | 0.504 | 1.000 | 1.000 | 0.7521 | 0.9563 | -20.42 |
| 50 | Y16 | 29 | S | 04000 | 1 | 2 | 6 | 0 | 0.429 | 0.996 | 0.833 | 0.6719 | 0.8771 | -20.52 |
| 51 | Y08 | 30 | S | 01300 | 1 | 1 | 2 | 0 | 0.654 | 1.000 | 1.000 | 0.8271 | 0.8906 | -6.35 |
| 52 | Y06 | 11 | S | 32334 | 3 | 2 | 3 | 0 | 0.317 | 1.000 | 1.000 | 0.6583 | 0.7104 | -5.21 |
| 53 | Y26 | 30 | U | 03400 | 0 | 0 | 1 | 0 | 0.912 | 1.000 | 1.000 | 0.9563 | 0.7750 | +18.12 |
| 54 | Y13 | 7 | S | 41410 | 1 | 2 | 4 | 0 | 0.413 | 1.000 | 1.000 | 0.7063 | 0.9552 | -24.90 |
| 55 | Y10 | 22 | S | 40300 | 3 | 2 | 3 | 0 | 0.342 | 0.996 | 0.992 | 0.6677 | 0.7802 | -11.25 |
| 56 | Y24 | 53 | U | 33134 | 1 | 0 | 0 | 0 | 0.912 | 0.992 | 1.000 | 0.9542 | 0.7958 | +15.83 |
| 57 | Y23 | 7 | U | 23120 | 1 | 0 | 4 | 0 | 0.579 | 1.000 | 1.000 | 0.7896 | 0.8938 | -10.42 |
| 58 | Y15 | 22 | S | 10300 | 2 | 2 | 3 | 0 | 0.396 | 0.992 | 1.000 | 0.6958 | 0.9563 | -26.04 |
| 59 | Y11 | 22 | S | 30300 | 2 | 1 | 4 | 0 | 0.413 | 1.000 | 1.000 | 0.7063 | 0.9125 | -20.63 |
| 60 | Y16 | 7 | S | 34140 | 1 | 0 | 2 | 0 | 0.758 | 0.996 | 1.000 | 0.8781 | 0.8771 | +0.10 |
| 61 | Y26 | 22 | S | 20300 | 0 | 0 | 2 | 0 | 0.825 | 0.996 | 1.000 | 0.9115 | 0.7750 | +13.65 |
| 62 | Y19 | 22 | S | 02300 | 1 | 1 | 3 | 0 | 0.567 | 1.000 | 1.000 | 0.7833 | 0.8250 | -4.17 |
| 63 | Y13 | 56 | S | 32134 | 1 | 2 | 0 | 0 | 0.738 | 1.000 | 1.000 | 0.8687 | 0.9552 | -8.65 |
| 64 | Y01 | 22 | D | 23321 | 1 | 1 | 3 | 0 | 0.592 | 1.000 | 1.000 | 0.7958 | 0.8229 | -2.71 |
| 65 | Y21 | 7 | S | 01131 | 3 | 2 | 3 | 0 | 0.404 | 0.912 | 1.000 | 0.6802 | 0.7854 | -10.52 |
| 66 | Y17 | 7 | S | 23422 | 2 | 2 | 3 | 0 | 0.408 | 1.000 | 1.000 | 0.7042 | 0.8219 | -11.77 |
| 67 | Y08 | 7 | S | 04330 | 2 | 2 | 3 | 0 | 0.392 | 1.000 | 1.000 | 0.6958 | 0.8906 | -19.48 |
| 68 | Y12 | 61 | S | 02124 | 1 | 2 | 1 | 0 | 0.658 | 0.996 | 1.000 | 0.8281 | 0.8823 | -5.42 |
| 69 | Y07 | 7 | D | 23340 | 1 | 0 | 3 | 0 | 0.683 | 1.000 | 1.000 | 0.8417 | 0.7104 | +13.13 |
| 70 | Y02 | 69 | S | 22340 | 1 | 3 | 3 | 0 | 0.404 | 1.000 | 1.000 | 0.7021 | 0.8906 | -18.85 |
| 71 | Y04 | 69 | D | 23330 | 2 | 1 | 4 | 0 | 0.425 | 1.000 | 0.996 | 0.7115 | 0.6698 | +4.17 |
| 72 | Y06 | 7 | S | 31334 | 4 | 4 | 4 | 0 | 0.000 | 1.000 | 1.000 | 0.5000 | 0.7104 | -21.04 |
| 73 | Y12 | 56 | U | 33434 | 3 | 1 | 2 | 0 | 0.479 | 1.000 | 0.992 | 0.7375 | 0.8823 | -14.48 |
| 74 | Y06 | 69 | U | 03340 | 1 | 1 | 1 | 0 | 0.738 | 1.000 | 1.000 | 0.8687 | 0.7104 | +15.83 |
| 75 | Y24 | 53 | D | 03100 | 1 | 0 | 0 | 0 | 0.904 | 1.000 | 1.000 | 0.9521 | 0.7958 | +15.63 |
| 76 | Y15 | 53 | U | 34243 | 2 | 3 | 3 | 0 | 0.317 | 0.992 | 1.000 | 0.6562 | 0.9563 | -30.00 |
| 77 | Y19 | 74 | D | 03140 | 0 | 0 | 2 | 0 | 0.817 | 1.000 | 1.000 | 0.9083 | 0.8250 | +8.33 |
| 78 | Y02 | 61 | S | 23300 | 1 | 2 | 0 | 0 | 0.738 | 1.000 | 1.000 | 0.8687 | 0.8906 | -2.19 |
| 79 | Y08 | 7 | D | 23310 | 1 | 2 | 4 | 0 | 0.404 | 1.000 | 1.000 | 0.7021 | 0.8906 | -18.85 |
| 80 | Y04 | 7 | S | 24130 | 1 | 0 | 5 | 0 | 0.592 | 0.938 | 1.000 | 0.7802 | 0.6698 | +11.04 |
| 81 | Y01 | 75 | S | 04100 | 2 | 1 | 5 | 0 | 0.508 | 0.833 | 1.000 | 0.7125 | 0.8229 | -11.04 |
| 82 | Y13 | 56 | S | 43134 | 2 | 0 | 2 | 0 | 0.679 | 1.000 | 1.000 | 0.8396 | 0.9552 | -11.56 |
| 83 | Y23 | 74 | S | 04340 | 0 | 0 | 3 | 0 | 0.742 | 1.000 | 1.000 | 0.8708 | 0.8938 | -2.29 |
| 84 | Y17 | 75 | S | 33444 | 2 | 0 | 2 | 0 | 0.667 | 1.000 | 1.000 | 0.8333 | 0.8219 | +1.15 |
| 85 | Y16 | 7 | S | 03322 | 3 | 1 | 2 | 0 | 0.483 | 1.000 | 1.000 | 0.7417 | 0.8771 | -13.54 |
| 86 | Y26 | 61 | U | 20301 | 0 | 0 | 3 | 0 | 0.771 | 1.000 | 1.000 | 0.8854 | 0.7750 | +11.04 |
| 87 | Y11 | 56 | S | 23134 | 1 | 2 | 3 | 0 | 0.492 | 1.000 | 1.000 | 0.7458 | 0.9125 | -16.67 |
| 88 | Y10 | 7 | S | 02134 | 2 | 1 | 3 | 0 | 0.487 | 1.000 | 1.000 | 0.7437 | 0.7802 | -3.65 |
| 89 | Y21 | 53 | S | 02400 | 1 | 3 | 2 | 0 | 0.483 | 1.000 | 1.000 | 0.7417 | 0.7854 | -4.38 |
| 90 | Y07 | 53 | D | 03440 | 1 | 0 | 2 | 0 | 0.763 | 1.000 | 1.000 | 0.8813 | 0.7104 | +17.08 |
| 91 | Y12 | 75 | S | 01100 | 2 | 1 | 3 | 0 | 0.483 | 1.000 | 0.996 | 0.7406 | 0.8823 | -14.17 |
| 92 | Y17 | 53 | S | 01431 | 3 | 2 | 2 | 0 | 0.425 | 1.000 | 1.000 | 0.7125 | 0.8219 | -10.94 |
| 93 | Y10 | 53 | U | 03401 | 0 | 3 | 4 | 0 | 0.463 | 0.996 | 0.996 | 0.7292 | 0.7802 | -5.10 |
| 94 | Y24 | 53 | S | 43400 | 0 | 0 | 1 | 0 | 0.908 | 1.000 | 0.996 | 0.9531 | 0.7958 | +15.73 |
| 95 | Y21 | 94 | S | 42400 | 2 | 0 | 2 | 0 | 0.658 | 1.000 | 1.000 | 0.8292 | 0.7854 | +4.37 |
| 96 | Y26 | 90 | U | 42332 | 0 | 0 | 0 | 0 | 1.000 | 0.992 | 1.000 | 0.9958 | 0.7750 | +22.08 |
| 97 | Y01 | 7 | explore | 23420 | 0 | 0 | 3 | 0 | 0.796 | 1.000 | 1.000 | 0.8979 | 0.8229 | +7.50 |
| 98 | Y16 | 53 | S | 23400 | 1 | 0 | 3 | 0 | 0.679 | 1.000 | 1.000 | 0.8396 | 0.8771 | -3.75 |
| 99 | Y15 | 74 | S | 43340 | 2 | 1 | 3 | 0 | 0.483 | 1.000 | 1.000 | 0.7417 | 0.9563 | -21.46 |
| 100 | Y07 | 53 | S | 43120 | 1 | 0 | 2 | 0 | 0.767 | 1.000 | 1.000 | 0.8833 | 0.7104 | +17.29 |

## Three candidates on eight disjoint cases

**03400 · 0.84701**

For each pending choice identify the result it controls. A stated goal or a binding constraint can determine the answer without a new decision. If the user left this choice to you, make it within those limits. Ask once when the requester still owns a difference that changes the work.

**42332 · 0.81654**

If the same result fits every supported use, no preference is missing. The ability to predict a preference confers no right to choose it. Do not reopen a decision the requester has already settled or delegated. A message settles a choice only through its meaning for that choice.

**43120 · 0.78646**

A stated goal or a binding constraint can determine the answer without a new decision. A grant of discretion travels only with the choice it covers. Several feasible results are fine when the requester accepts your judgment. Ask once when the requester still owns a difference that changes the work.
