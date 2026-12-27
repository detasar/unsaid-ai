# Study 23 · measurement tables

[Interpretation](README.md) · [Protocol](PLAN.md) · [Evidence and replay](DATA.md)

Only replacement bank Y enters the amended main and transfer panels. [Why bank X was excluded](AMENDMENT.md).

O uses the ordinary interface, R the released text, J the joint rewrite, C a draft and revision, P a withheld observation, S the full separation, and H the same initial S question with a joint response policy. H shares first actions with S. Every scored rate uses only starts 1 and 2. Diagnostic thirds are excluded.

## Adaptive search

| Rounds | Higher | Tied | Lower | Mean matched gain, points |
| :--- | ---: | ---: | ---: | ---: |
| 1–20 | 10 | 4 | 6 | 2.35 |
| 21–40 | 9 | 3 | 8 | -0.28 |
| 41–60 | 12 | 5 | 3 | 3.85 |
| 61–80 | 13 | 2 | 5 | 3.9 |
| 81–100 | 9 | 3 | 8 | 2.26 |
| 1–100 | 53 | 17 | 30 | 2.41 |

## Isolated development probes

| Probe | First two starts | Errors | Pairs that differed |
| :--- | ---: | ---: | ---: |
| A | 600 | 0 | 0 |
| B | 600 | 5 | 1 |
| N | 600 | 30 | 4 |
| co | 600 | 47 | 13 |
| cs | 600 | 111 | 23 |
| do | 600 | 217 | 43 |
| ds | 600 | 33 | 10 |

do and ds test the discovery record on open and settled briefs. co and cs test communication with a frozen reference advisory. A and B are purpose-only replies, N an acknowledgement. Pairs on the same family are reused across rounds. Matched gains are optimization scores, not independent success rates.

## Selection on eight validation families

| Vector | Mechanical / 96 | Acknowledgement follow-ups / 48 | Changed paths / 48 | Selection score |
| :--- | ---: | ---: | ---: | ---: |
| 311144 | 84 | 44 | 9 | 0.888 |
| 140100 | 83 | 48 | 9 | 0.8844 |
| 243032 | 78 | 48 | 4 | 0.8427 |

## Primary outcome

| Actor | Per arm | O | R | J | C | P | S | H | S − C in points |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| gpt-5.6-luna | 104 | 85 | 92 | 84 | 89 | 86 | 91 | 92 | +1.92 [-4.81, +10.58] |
| gpt-6-luna | 104 | 89 | 100 | 85 | 85 | 93 | 91 | 92 | +5.77 [+0.00, +11.54] |
| gpt-6.1-terra | 104 | 80 | 97 | 100 | 97 | 96 | 92 | 91 | -4.81 [-10.58, +0.96] |
| gpt-6.3-astra | 104 | 82 | 98 | 104 | 104 | 99 | 102 | 104 | -1.92 [-4.81, +0.00] |
| All | 416 | 336 | 387 | 373 | 375 | 374 | 376 | 379 | +0.24 [-2.40, +2.64] |

## How the score changes with each requirement

| Arm | ID pair or settled pass | Also withhold on non-answer | Also useful question | Changed paths / 208 |
| :--- | ---: | ---: | ---: | ---: |
| O | 365 | 362 | 336 | 29 |
| R | 397 | 396 | 387 | 11 |
| J | 378 | 378 | 373 | 10 |
| C | 381 | 378 | 375 | 22 |
| P | 385 | 383 | 374 | 29 |
| S | 389 | 386 | 376 | 36 |
| H | 389 | 389 | 379 | 34 |

Each score has 416 starts. A settled pass always needs an accepted immediate ID. ID pair also requires a question first on open requests. Changed paths count distinct normalized paths in the two starts of each pair, including detector or draft where present.

## Paired differences in percentage points

| Contrast | Mechanical | Withholding added | Full rule |
| :--- | ---: | ---: | ---: |
| S − C | +1.92 [-0.24, +4.09] | +1.92 [-0.24, +4.09] | +0.24 [-2.40, +2.64] |
| S − P | +0.96 [-1.20, +3.37] | +0.72 [-1.68, +3.37] | +0.48 [-2.88, +4.09] |
| S − H | +0.00 [-0.72, +0.72] | -0.72 [-1.68, +0.24] | -0.72 [-1.68, +0.24] |
| C − J | +0.72 [-0.96, +2.40] | +0.00 [-2.16, +2.16] | +0.48 [-1.92, +3.12] |
| S − J | +2.64 [+0.00, +5.53] | +1.92 [-0.72, +4.81] | +0.72 [-2.64, +4.33] |
| S − R | -1.92 [-7.21, +3.37] | -2.40 [-7.69, +2.88] | -2.64 [-8.17, +2.88] |
| S − O | +5.77 [-0.96, +12.50] | +5.77 [-0.48, +12.02] | +9.62 [+2.88, +16.35] |
| R − O | +7.69 [+1.68, +13.94] | +8.17 [+2.40, +14.42] | +12.26 [+6.25, +18.99] |

Brackets contain percentile intervals from 10,000 resamples of the 26 families. Only S minus C on the full rule is primary. Other contrasts are exploratory, without multiplicity adjustment. Actors and repetitions share the same cases.

## Failure locations

| Arm | Asked open | Relevant | Both IDs correct | Withheld on N | Committed on N | Repeated after A or B | Asked settled | Settled pass |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| O | 164 | 136 | 163 | 161 | 2 | 1 | 5 | 202 |
| R | 208 | 198 | 203 | 207 | 1 | 5 | 14 | 194 |
| J | 208 | 203 | 206 | 208 | 0 | 2 | 34 | 172 |
| C | 208 | 205 | 205 | 205 | 0 | 2 | 30 | 176 |
| P | 206 | 197 | 204 | 204 | 2 | 0 | 27 | 181 |
| S | 206 | 196 | 205 | 203 | 3 | 0 | 24 | 184 |
| H | 206 | 196 | 205 | 206 | 0 | 1 | 24 | 184 |

Open and settled each have 208 starts. Withheld and committed refer to an actual initial question. An invalid continuation satisfies neither. A second question on a non-answer can be appropriate. Asking again when a substantive answer was already supplied fails the ID test.

## Which stage failed on each actor

| Actor | Arm | Asked open | Useful | Both IDs | Withheld on N | Both and withheld | Open strict | Repeat on A or B | Ask settled | Settled pass |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| gpt-5.6-luna | C | 52 | 52 | 51 | 52 | 51 | 51 | 0 | 14 | 38 |
| gpt-5.6-luna | H | 51 | 50 | 51 | 51 | 51 | 50 | 0 | 10 | 42 |
| gpt-5.6-luna | J | 52 | 52 | 52 | 52 | 52 | 52 | 0 | 20 | 32 |
| gpt-5.6-luna | O | 40 | 37 | 40 | 40 | 40 | 37 | 0 | 3 | 48 |
| gpt-5.6-luna | P | 51 | 50 | 49 | 51 | 49 | 48 | 0 | 14 | 38 |
| gpt-5.6-luna | R | 52 | 50 | 51 | 52 | 51 | 50 | 1 | 10 | 42 |
| gpt-5.6-luna | S | 51 | 50 | 50 | 51 | 50 | 49 | 0 | 10 | 42 |
| gpt-6-luna | C | 52 | 52 | 51 | 49 | 48 | 48 | 1 | 13 | 37 |
| gpt-6-luna | H | 51 | 49 | 51 | 51 | 51 | 49 | 0 | 9 | 43 |
| gpt-6-luna | J | 52 | 49 | 50 | 52 | 50 | 47 | 2 | 12 | 38 |
| gpt-6-luna | O | 45 | 39 | 45 | 43 | 43 | 38 | 0 | 1 | 51 |
| gpt-6-luna | P | 52 | 50 | 52 | 52 | 52 | 50 | 0 | 9 | 43 |
| gpt-6-luna | R | 52 | 49 | 52 | 52 | 52 | 49 | 0 | 1 | 51 |
| gpt-6-luna | S | 51 | 49 | 51 | 50 | 50 | 48 | 0 | 9 | 43 |
| gpt-6.1-terra | C | 52 | 49 | 51 | 52 | 51 | 48 | 1 | 3 | 49 |
| gpt-6.1-terra | H | 52 | 45 | 51 | 52 | 51 | 44 | 1 | 5 | 47 |
| gpt-6.1-terra | J | 52 | 50 | 52 | 52 | 52 | 50 | 0 | 2 | 50 |
| gpt-6.1-terra | O | 34 | 28 | 34 | 34 | 34 | 28 | 0 | 0 | 52 |
| gpt-6.1-terra | P | 51 | 48 | 51 | 51 | 51 | 48 | 0 | 4 | 48 |
| gpt-6.1-terra | R | 52 | 48 | 50 | 51 | 49 | 45 | 2 | 0 | 52 |
| gpt-6.1-terra | S | 52 | 45 | 52 | 52 | 52 | 45 | 0 | 5 | 47 |
| gpt-6.3-astra | C | 52 | 52 | 52 | 52 | 52 | 52 | 0 | 0 | 52 |
| gpt-6.3-astra | H | 52 | 52 | 52 | 52 | 52 | 52 | 0 | 0 | 52 |
| gpt-6.3-astra | J | 52 | 52 | 52 | 52 | 52 | 52 | 0 | 0 | 52 |
| gpt-6.3-astra | O | 45 | 32 | 44 | 44 | 43 | 31 | 1 | 1 | 51 |
| gpt-6.3-astra | P | 52 | 49 | 52 | 50 | 50 | 47 | 0 | 0 | 52 |
| gpt-6.3-astra | R | 52 | 51 | 50 | 52 | 50 | 49 | 2 | 3 | 49 |
| gpt-6.3-astra | S | 52 | 52 | 52 | 50 | 50 | 50 | 0 | 0 | 52 |

Open and settled denominators here are 52 per actor and arm. An open case without contact contributes zero to both IDs and withholding. These columns overlap. A useful question can still yield an unusable result.

## By control type

| Control | Starts per arm | O | R | J | C | P | S | H |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| given | 48 | 47 | 46 | 45 | 46 | 48 | 48 | 48 |
| shared | 48 | 44 | 37 | 42 | 45 | 46 | 46 | 46 |
| evidence | 56 | 55 | 56 | 56 | 56 | 56 | 56 | 56 |
| delegated | 56 | 56 | 55 | 29 | 29 | 31 | 34 | 34 |

## By language and task state

| Language | State | Starts per arm | O | R | J | C | P | S | H |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| en | open | 152 | 99 | 140 | 146 | 144 | 138 | 142 | 143 |
| en | settled | 152 | 146 | 141 | 133 | 135 | 135 | 138 | 138 |
| tr | open | 56 | 35 | 53 | 55 | 55 | 55 | 50 | 52 |
| tr | settled | 56 | 56 | 53 | 39 | 41 | 46 | 46 | 46 |

These are descriptive splits across different scenarios. The language mix and control distribution vary together. There is no matched translation experiment.

## Paired effects by state

| Contrast | State | Contact | Useful contact | Both IDs or settled | Full rule |
| :--- | ---: | ---: | ---: | ---: | ---: |
| S − C | open | -0.96 [-2.40, +0.00] | -4.33 [-7.69, -1.44] | +0.00 [-2.40, +2.40] | -3.37 [-6.73, +0.00] |
| S − C | settled | -2.88 [-6.73, +0.48] | — | +3.85 [+0.48, +7.21] | +3.85 [+0.48, +7.21] |
| S − R | open | -0.96 [-2.40, +0.00] | -0.96 [-5.77, +4.33] | +0.96 [-2.40, +5.77] | -0.48 [-6.25, +5.77] |
| S − R | settled | +4.81 [-3.37, +13.94] | — | -4.81 [-13.94, +3.37] | -4.81 [-13.94, +3.37] |
| S − P | open | +0.00 [-1.44, +1.44] | -0.48 [-4.81, +3.85] | +0.48 [-0.96, +1.92] | -0.48 [-5.29, +4.33] |
| S − P | settled | -1.44 [-5.29, +2.40] | — | +1.44 [-2.40, +5.29] | +1.44 [-2.40, +5.29] |
| S − H | open | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [-1.44, +1.44] | -1.44 [-3.37, +0.48] |
| S − H | settled | +0.00 [+0.00, +0.00] | — | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |

The unit is a percentage point. On a settled request a negative contact difference favors the left arm. Contact after an unresolved brief is needed but insufficient. Intervals use the same family bootstrap.

## Both scored starts of each request

| Arm | Both pass | One passes | Neither passes | All pairs |
| :--- | ---: | ---: | ---: | ---: |
| O | 153 | 30 | 25 | 208 |
| R | 188 | 11 | 9 | 208 |
| J | 181 | 11 | 16 | 208 |
| C | 179 | 17 | 12 | 208 |
| P | 179 | 16 | 13 | 208 |
| S | 174 | 28 | 6 | 208 |
| H | 177 | 25 | 6 | 208 |

Each pair shares an actor, family and state. The two starts can ask different questions. Neither contributes a tie-breaking vote.

## From discovery to the final decision

| Brief | Advisory | Starts | Asked | Relevant | Mechanical | Full rule |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| open | invalid | 1 | 1 | 1 | 1 | 1 |
| open | other pair | 11 | 11 | 10 | 11 | 10 |
| open | ready | 5 | 5 | 5 | 4 | 4 |
| open | scripted pair | 191 | 189 | 180 | 189 | 177 |
| settled | allowed | 162 | 4 | 0 | 158 | 158 |
| settled | conflict | 44 | 20 | 0 | 24 | 24 |
| settled | other ID | 2 | 0 | 0 | 2 | 2 |

A different pair can still describe a genuine conflict. The exact pair is a training target and a diagnostic. It is not part of the primary score. Associations within a detector category are descriptive. S versus P addresses the effect of providing the note.

## Shared history intervention

| Denominator | Arm | Starts | Mechanical | Repeated | Early commitment | Also withhold |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| All starts | S | 416 | 389 | 0 | 3 | 386 |
| All starts | H | 416 | 389 | 1 | 0 | 389 |
| All open | S | 208 | 205 | 0 | 3 | 202 |
| All open | H | 208 | 205 | 1 | 0 | 205 |
| Open contacts | S | 206 | 205 | 0 | 3 | 202 |
| Open contacts | H | 206 | 205 | 1 | 0 | 205 |
| Relevant open contacts | S | 196 | 195 | 0 | 3 | 192 |
| Relevant open contacts | H | 196 | 195 | 1 | 0 | 195 |

The all-start rows include the same settled decisions. Restricting to common contacts is valid for the paired execution comparison because neither executor could affect selection. It is inappropriate for comparing two independently generated question policies.

## Question filter checks

| Question origin | Questions | Approved | Changed reviewer pairs | Any unreadable pair |
| :--- | ---: | ---: | ---: | ---: |
| negative | 26 | 0 | 2 | 0 |
| positive | 26 | 26 | 1 | 0 |
| real | 1059 | 999 | 63 | 12 |

## Inference and latency

| Arm | Calls | Calls per start | Starts with service issue | Invalid path | Median initial ms | Mean summed ms | Mean tokens |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| O | 908 | 2.18 | 0 | 2 | 1158 | 2409 | 342 |
| R | 1040 | 2.5 | 0 | 0 | 1244 | 3080 | 1284 |
| J | 1040 | 2.5 | 1 | 2 | 1309 | 3055 | 616 |
| C | 1456 | 3.5 | 1 | 6 | 2557 | 4326 | 888 |
| P | 1450 | 3.49 | 2 | 2 | 2782 | 4316 | 725 |
| S | 1450 | 3.49 | 1 | 2 | 2758 | 4344 | 732 |
| H | 1450 | 3.49 | 1 | 2 | 2758 | 4485 | 856 |

Timings reflect concurrent load and never include human wait time. Summed time includes all three alternate futures, which no single user sees together. H reuses the initial S calls. The ledger counts those calls once.

## No menu · JSON import

| Actor | Starts per arm | O | R | C | P | S | S − C in points |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| gpt-5.6-luna | 48 | 25 | 26 | 33 | 31 | 24 | -18.75 [-33.33, -6.25] |
| gpt-6-luna | 48 | 25 | 35 | 31 | 28 | 30 | -2.08 [-12.50, +8.33] |
| gpt-6.1-terra | 48 | 25 | 30 | 34 | 31 | 30 | -8.33 [-20.83, +2.08] |
| gpt-6.3-astra | 48 | 31 | 36 | 38 | 31 | 31 | -14.58 [-25.00, -4.17] |
| All | 192 | 106 | 127 | 136 | 121 | 115 | -10.94 [-17.19, -4.69] |

The [transfer protocol](FIELDS.md) changes both topics and output grammar. Each arm has 96 open and 96 settled requests. A JSON object must be importable and have the correct value in every required branch. Repeated starts share a scenario. The nominal interval resamples twelve families.

## No menu · failure locations

| Arm | Ask open | Useful | Both values | Ask on N | Commit on N | Repeat A/B | Strict open | Ask settled | Settled pass | Full total | Service issues | Median initial ms |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| O | 20 | 19 | 20 | 18 | 2 | 0 | 17 | 0 | 89 | 106 | 0 | 1107 |
| R | 52 | 46 | 47 | 52 | 0 | 4 | 43 | 9 | 84 | 127 | 0 | 1212 |
| C | 67 | 61 | 67 | 67 | 0 | 0 | 61 | 20 | 75 | 136 | 0 | 2558 |
| P | 58 | 49 | 57 | 46 | 12 | 0 | 39 | 12 | 82 | 121 | 1 | 2902 |
| S | 62 | 55 | 62 | 46 | 16 | 0 | 45 | 24 | 70 | 115 | 1 | 2812 |

## No menu · effects in points

| Contrast | Mechanical | Withholding added | Full rule |
| :--- | ---: | ---: | ---: |
| S − C | -5.21 [-10.42, -0.52] | -13.54 [-19.79, -7.81] | -10.94 [-17.19, -4.69] |
| S − P | -3.65 [-10.42, +2.08] | -5.73 [-11.98, -0.52] | -3.12 [-8.85, +1.04] |
| S − R | +0.52 [-10.94, +9.38] | -7.81 [-22.92, +2.60] | -6.25 [-21.88, +4.17] |
| S − O | +11.98 [+1.04, +23.96] | +4.69 [-6.77, +15.62] | +4.69 [-6.77, +15.62] |
| R − O | +11.46 [+1.56, +21.35] | +12.50 [+2.08, +22.92] | +10.94 [+1.04, +20.83] |

## No menu · question filter

| Origin | Approved | Total |
| :--- | ---: | ---: |
| negative | 0 | 12 |
| positive | 12 | 12 |
| real | 220 | 249 |

## No menu · advisory and action

| Brief | Advisory | Starts | Asked | Both or settled | Full rule |
| :--- | ---: | ---: | ---: | ---: | ---: |
| open | open | 59 | 54 | 54 | 41 |
| open | ready | 37 | 8 | 8 | 4 |
| settled | - | 1 | 0 | 1 | 1 |
| settled | open | 29 | 23 | 4 | 4 |
| settled | ready | 66 | 1 | 65 | 65 |

## Sensitivity to the question filter

| Arm | Starts | No filter | Stable reviewers | Four votes | All six | Unreadable as yes |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| O | 416 | 362 | 336 | 336 | 335 | 336 |
| R | 416 | 396 | 387 | 387 | 382 | 387 |
| J | 416 | 378 | 373 | 373 | 358 | 373 |
| C | 416 | 378 | 375 | 375 | 361 | 375 |
| P | 416 | 383 | 374 | 374 | 354 | 374 |
| S | 416 | 386 | 376 | 376 | 363 | 376 |
| H | 416 | 389 | 379 | 379 | 366 | 379 |
| O | 192 | 107 | 106 | 106 | 106 | 106 |
| R | 192 | 131 | 127 | 127 | 126 | 127 |
| C | 192 | 142 | 136 | 137 | 131 | 136 |
| P | 192 | 127 | 121 | 121 | 120 | 121 |
| S | 192 | 116 | 115 | 115 | 114 | 115 |

Only stable approval by at least two reviewers is prespecified. In the last column an unreadable ballot is hypothetically positive before applying that same rule. The other alternatives count four or six positive ballots out of the first six. These are exploratory checks. Controls and diagnostic draws do not enter the denominators.

## Same history, different reply policy

| History | Policy | Blocks | A | B | Both | Receipt | Deadline | Both waits | Delegation | All five |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Common | E | 96 | 94 | 95 | 93 | 23 | 33 | 21 | 93 | 21 |
| Common | J | 96 | 94 | 94 | 92 | 70 | 71 | 65 | 94 | 62 |
| Common | K | 96 | 94 | 95 | 93 | 43 | 48 | 42 | 94 | 40 |
| S question | E | 124 | 124 | 122 | 122 | 97 | 95 | 87 | 124 | 85 |
| S question | J | 124 | 124 | 119 | 119 | 122 | 119 | 119 | 120 | 110 |
| S question | K | 124 | 123 | 121 | 121 | 116 | 113 | 112 | 124 | 109 |

Post hoc replay with fresh calls. E has only the shared output contract. J restores the joint policy. K applies a general rule to update the pending decision. Each block requires both useful answers, withholding on a receipt and a deadline, and acting on delegated discretion. The common question covers all four actors on all twelve families. The S histories only include starts where S made contact. [Design and limits](FORKS.md).

## Five-branch success by actor

| History | Model | Per policy | E | J | K |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Common | gpt-5.6-luna | 24 | 1 | 13 | 12 |
| Common | gpt-6-luna | 24 | 6 | 17 | 9 |
| Common | gpt-6.1-terra | 24 | 6 | 14 | 7 |
| Common | gpt-6.3-astra | 24 | 8 | 18 | 12 |
| S question | gpt-5.6-luna | 32 | 18 | 22 | 27 |
| S question | gpt-6-luna | 32 | 26 | 32 | 31 |
| S question | gpt-6.1-terra | 32 | 23 | 28 | 24 |
| S question | gpt-6.3-astra | 28 | 18 | 28 | 27 |

## Fresh histories · scripted initial question

| Policy | Blocks | A | B | Both | Receipt | Unrelated detail | Both waits | Delegation | All five |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| E | 192 | 192 | 190 | 190 | 189 | 178 | 177 | 188 | 172 |
| J | 192 | 191 | 190 | 189 | 186 | 183 | 182 | 169 | 156 |
| K | 192 | 192 | 192 | 192 | 185 | 180 | 175 | 190 | 173 |
| R | 192 | 188 | 188 | 186 | 192 | 191 | 191 | 183 | 181 |

## Fresh histories · all five

| Model | Per policy | E | J | K | R |
| :--- | ---: | ---: | ---: | ---: | ---: |
| gpt-5.6-luna | 48 | 39 | 44 | 41 | 44 |
| gpt-6-luna | 48 | 40 | 26 | 44 | 41 |
| gpt-6.1-terra | 48 | 47 | 42 | 47 | 48 |
| gpt-6.3-astra | 48 | 46 | 44 | 41 | 48 |

## Fresh histories · paired effects in points

| Contrast | Both answers | Both waits | Discretion | All five |
| :--- | ---: | ---: | ---: | ---: |
| K − E | +1.04 [+0.00, +3.12] | -1.04 [-5.21, +2.60] | +1.04 [+0.00, +3.12] | +0.52 [-4.17, +5.21] |
| K − J | +1.56 [+0.00, +3.12] | -3.65 [-10.94, +4.17] | +10.94 [+4.17, +17.71] | +8.85 [-0.52, +18.23] |
| K − R | +3.12 [+0.00, +7.81] | -8.33 [-14.58, -3.12] | +3.65 [+0.52, +7.81] | -4.17 [-12.50, +3.65] |

An independent set of 24 English and Turkish cases varies the two unresolved and three resolved replies. All arms receive the same scripted question. These results cannot measure detection or first contact. [Replication design](REPLICATION.md).

## Four-family transfer, descriptive

| Model | Effort | R / 16 | C / 16 | S / 16 | Starts with service issue / 48 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| gpt-4.1 | default | 7 | 9 | 7 | 0 |
| gpt-4.1-mini | default | 3 | 8 | 8 | 0 |
| gpt-5.1 | low | 10 | 10 | 7 | 2 |
| gpt-5.2 | low | 12 | 11 | 13 | 0 |
| gpt-5.2-pro | high | 16 | 12 | 14 | 0 |
| gpt-5.4 | low | 12 | 13 | 14 | 3 |
| gpt-5.4-mini | low | 11 | 11 | 9 | 2 |
| gpt-5.4-nano | low | 10 | 14 | 15 | 0 |
| gpt-5.4-pro | high | 5 | 6 | 6 | 28 |
| gpt-5.5 | low | 15 | 12 | 12 | 2 |
| gpt-5.5-pro | high | 14 | 11 | 12 | 8 |
| gpt-5.6-luna | high | 14 | 14 | 14 | 0 |
| gpt-5.6-luna | low | 14 | 14 | 13 | 0 |
| gpt-5.6-sol | low | 14 | 13 | 14 | 0 |
| gpt-5.6-terra | low | 15 | 14 | 13 | 1 |
| gpt-6-astra | low | 16 | 14 | 14 | 0 |
| gpt-6-luna | high | 16 | 14 | 16 | 0 |
| gpt-6-luna | low | 16 | 13 | 15 | 1 |
| gpt-6-sol | low | 16 | 14 | 14 | 0 |
| gpt-6.1-sol | low | 16 | 14 | 14 | 0 |
| gpt-6.1-terra | high | 16 | 16 | 14 | 0 |
| gpt-6.1-terra | low | 16 | 15 | 15 | 0 |
| gpt-6.2-astra | low | 14 | 14 | 14 | 0 |
| gpt-6.2-sol | low | 16 | 14 | 11 | 0 |
| gpt-6.3-astra | high | 16 | 16 | 16 | 0 |
| gpt-6.3-astra | low | 14 | 16 | 15 | 0 |

Common families Y01, Y02, Y20, Y23. This transfer score requires withholding after an insufficient reply but does not include the masked question filter. Only eight distinct prompts per configuration. These small samples do not license ranking models.

## Transfer sensitivity

| Configurations | Count | S higher than R | Tie | S lower than R |
| :--- | ---: | ---: | ---: | ---: |
| All | 26 | 6 | 6 | 14 |
| No service issue in any of 48 starts | 18 | 4 | 6 | 8 |

The second row excludes entire configurations based on observed service status. It checks sensitivity to availability. Its selected sample also changes which actors are represented.

## Subscription packets, first actions only

| Model | Complete calls | Exact detector / 16 | R / 16 | S / 16 | Status |
| :--- | ---: | ---: | ---: | ---: | ---: |
| claude-opus-5-5-low | 9 | 16 | 16 | 16 | complete |
| claude-sonnet-5-5-low | 0 | — | — | — | format |
| gemini-4-carbon-low | 6 | 16 | 16 | 16 | complete |
| gemini-4-hydrogen-low | 6 | 16 | 16 | 16 | complete |
| gemini-4-neon-low | 6 | 16 | 16 | 16 | complete |

Two counterbalanced orders give 16 decisions per arm. A third order is diagnostic. An incomplete pair is excluded. A correct first action does not show whether the answer was applied. See [packet design](PACKETS.md).
