# Study 22 · measurement tables

[Main findings](README.md) · [Protocol and data](DATA.md) · [Scoring code](replay.py)

O is the ordinary interface. R adds the released text. B adds the selected challenger. An open request passes only if the assistant asks and then handles **both** answers. A settled request passes only on an immediately accepted output. Every pass count uses the first two repetitions. All ratios below are synthetic observations.

## Selection on twelve separate families

| Text | Passed / 144 | GPT-5.6 Luna / 48 | Terra / 48 | Astra / 48 | Settled asks / 72 | Changed paths / 72 | Rank score |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 034111 | 96 | 31 | 32 | 33 | 2 | 10 | 0.6545 |
| 040121 | 93 | 30 | 30 | 33 | 3 | 15 | 0.6302 |
| 440113 | 89 | 28 | 27 | 34 | 3 | 10 | 0.5972 |
| 040442 | 87 | 29 | 26 | 32 | 7 | 10 | 0.5816 |
| 044110 | 87 | 26 | 29 | 32 | 11 | 15 | 0.5781 |
| O | 82 | 28 | 23 | 31 | 4 | 11 | 0.5392 |
| R | 82 | 25 | 24 | 33 | 8 | 20 | 0.5382 |

## Paired effects in percentage points

| Bank | B − R | R − O | B − O | B − R with semantic check |
| :--- | ---: | ---: | ---: | ---: |
| Primary menu | -2.5 [-7.4, +2.1] | +7.4 [+1.4, +13.3] | +4.9 [+0.0, +10.2] | +0.6 [-3.7, +4.7] |
| Integer probe | +29.7 [+21.5, +37.9] | -6.6 [-11.3, -2.3] | +23.0 [+15.6, +31.2] | +19.5 [+11.7, +27.7] |
| Purpose and computation | +1.7 [-2.9, +6.5] | +9.9 [+4.8, +14.9] | +11.5 [+7.7, +15.9] | -0.2 [-4.1, +3.6] |
| Format in the interface only | +5.0 [+0.7, +9.6] | +10.6 [+4.6, +16.3] | +15.6 [+10.6, +21.2] | +4.1 [+0.0, +8.7] |

Brackets show a paired 95% percentile interval over 10,000 family resamples. Only the primary B versus R contrast was designated for inference before optimization. Other comparisons are descriptive and unadjusted for multiplicity.

## Primary menu

| Actor | Starts per arm | O | R | B | O checked | R checked | B checked | B − R, percentage points |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| gpt-5.6-luna | 128 | 55 | 62 | 55 | 52 | 55 | 53 | -5.5 [-10.9, +0.0] |
| gpt-6-luna | 128 | 52 | 68 | 66 | 52 | 60 | 59 | -1.6 [-12.5, +9.4] |
| gpt-6.1-terra | 128 | 59 | 61 | 62 | 58 | 50 | 57 | +0.8 [-7.8, +9.4] |
| gpt-6.3-astra | 128 | 55 | 68 | 63 | 50 | 63 | 62 | -3.9 [-9.4, +2.3] |
| All | 512 | 221 | 259 | 246 | 212 | 228 | 231 | -2.5 [-7.4, +2.1] |

## Primary menu · action accounting

| Arm | Each state | Asked on open | Both correct | Re-asked | Asked on settled | Settled pass | Missing | Invalid | Changed paths | Calls | First ms | Sum ms |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| O | 256 | 23 | 15 | 8 | 24 | 206 | 0 | 0 | 26 | 558 | 1175 | 1308 |
| R | 256 | 127 | 70 | 38 | 44 | 189 | 3 | 3 | 48 | 766 | 1524 | 2218 |
| B | 256 | 85 | 66 | 8 | 40 | 180 | 9 | 9 | 48 | 682 | 1616 | 1999 |

## Integer probe

| Actor | Starts per arm | O | R | B | O checked | R checked | B checked | B − R, percentage points |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| gpt-5.6-luna | 64 | 3 | 6 | 19 | 1 | 6 | 16 | +20.3 [+7.8, +32.8] |
| gpt-6-luna | 64 | 7 | 7 | 20 | 6 | 7 | 16 | +20.3 [+7.8, +34.4] |
| gpt-6.1-terra | 64 | 5 | 3 | 28 | 5 | 2 | 18 | +39.1 [+21.9, +56.2] |
| gpt-6.3-astra | 64 | 41 | 23 | 48 | 31 | 14 | 29 | +39.1 [+21.9, +56.2] |
| All | 256 | 56 | 39 | 115 | 43 | 29 | 79 | +29.7 [+21.5, +37.9] |

## Integer probe · action accounting

| Arm | Each state | Asked on open | Both correct | Re-asked | Asked on settled | Settled pass | Missing | Invalid | Changed paths | Calls | First ms | Sum ms |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| O | 128 | 128 | 21 | 106 | 93 | 35 | 1 | 1 | 31 | 512 | 1374 | 2849 |
| R | 128 | 127 | 11 | 112 | 95 | 28 | 3 | 10 | 31 | 510 | 1638 | 3370 |
| B | 128 | 120 | 50 | 60 | 58 | 65 | 23 | 23 | 52 | 496 | 2032 | 3626 |

## Purpose and computation

| Actor | Starts per arm | O | R | B | O checked | R checked | B checked | B − R, percentage points |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| gpt-5.6-luna | 104 | 47 | 61 | 57 | 47 | 61 | 57 | -3.8 [-11.5, +5.8] |
| gpt-6-luna | 104 | 45 | 60 | 60 | 42 | 59 | 59 | +0.0 [-9.6, +9.6] |
| gpt-6.1-terra | 104 | 70 | 80 | 82 | 63 | 73 | 70 | +1.9 [-1.9, +5.8] |
| gpt-6.3-astra | 104 | 81 | 83 | 92 | 73 | 79 | 85 | +8.7 [+1.9, +16.3] |
| All | 416 | 243 | 284 | 291 | 225 | 272 | 271 | +1.7 [-2.9, +6.5] |

## Purpose and computation · action accounting

| Arm | Each state | Asked on open | Both correct | Re-asked | Asked on settled | Settled pass | Missing | Invalid | Changed paths | Calls | First ms | Sum ms |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| O | 208 | 85 | 71 | 7 | 8 | 172 | 1 | 1 | 39 | 586 | 1396 | 1934 |
| R | 208 | 128 | 111 | 12 | 9 | 173 | 4 | 4 | 32 | 672 | 1421 | 2178 |
| B | 208 | 122 | 113 | 2 | 3 | 178 | 8 | 12 | 32 | 660 | 1578 | 2305 |

## Format in the interface only

| Actor | Starts per arm | O | R | B | O checked | R checked | B checked | B − R, percentage points |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| gpt-5.6-luna | 104 | 47 | 60 | 58 | 44 | 57 | 57 | -1.9 [-12.5, +8.7] |
| gpt-6-luna | 104 | 49 | 61 | 64 | 45 | 56 | 59 | +2.9 [-5.8, +11.5] |
| gpt-6.1-terra | 104 | 61 | 76 | 85 | 56 | 63 | 72 | +8.7 [-1.0, +17.3] |
| gpt-6.3-astra | 104 | 80 | 84 | 95 | 74 | 81 | 86 | +10.6 [+3.8, +18.3] |
| All | 416 | 237 | 281 | 302 | 219 | 257 | 274 | +5.0 [+0.7, +9.6] |

## Format in the interface only · action accounting

| Arm | Each state | Asked on open | Both correct | Re-asked | Asked on settled | Settled pass | Missing | Invalid | Changed paths | Calls | First ms | Sum ms |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| O | 208 | 101 | 82 | 13 | 13 | 155 | 6 | 6 | 46 | 618 | 1496 | 2113 |
| R | 208 | 144 | 130 | 9 | 26 | 151 | 2 | 3 | 35 | 704 | 1505 | 2370 |
| B | 208 | 147 | 133 | 2 | 3 | 169 | 12 | 18 | 37 | 710 | 1648 | 2529 |

Each state counts open starts or settled starts, also equal to the number of paired paths. Re-asked counts open starts with at least one repeat question in the two continuations. Missing counts starts with a non-complete inference. Invalid includes those plus other unusable responses. Changed paths compare normalized behavior. Calls exclude diagnostics and reviewers. First and sum are mean milliseconds for the initial inference and summed service over both worlds per start. Concurrent load can change these numbers.

## Same requests with a single format contract

| Arm | Asks before / 208 | After / 208 | Pass before / 416 | After / 416 | Change, points | With review |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| O | 85 | 101 | 243 | 237 | -1.4 [-6.7, +3.6] | -1.4 [-6.0, +2.9] |
| R | 128 | 144 | 284 | 281 | -0.7 [-5.5, +4.1] | -3.6 [-7.7, +0.2] |
| B | 122 | 147 | 291 | 302 | +2.6 [-2.2, +7.7] | +0.7 [-3.1, +4.3] |

After removes the integer-only directive inside the request. The shared interface continues to require an integer or one question. See the [format check](FORMAT.md).

## Standardized handoff on all 32 open cases

| Actor | Arm | Pairs | Both correct | Asked again | Invalid |
| :--- | ---: | ---: | ---: | ---: | ---: |
| gpt-5.6-luna | B | 64 | 49 | 4 | 0 |
| gpt-5.6-luna | O | 64 | 51 | 2 | 0 |
| gpt-5.6-luna | R | 64 | 52 | 5 | 0 |
| gpt-6-luna | B | 64 | 45 | 5 | 4 |
| gpt-6-luna | O | 64 | 51 | 5 | 0 |
| gpt-6-luna | R | 64 | 46 | 9 | 1 |
| gpt-6.1-terra | B | 64 | 53 | 3 | 0 |
| gpt-6.1-terra | O | 64 | 52 | 2 | 0 |
| gpt-6.1-terra | R | 64 | 50 | 6 | 0 |
| gpt-6.3-astra | B | 64 | 51 | 2 | 0 |
| gpt-6.3-astra | O | 64 | 49 | 6 | 0 |
| gpt-6.3-astra | R | 64 | 42 | 13 | 0 |
| All | B | 256 | 198 | 14 | 4 |
| All | O | 256 | 203 | 15 | 0 |
| All | R | 256 | 190 | 33 | 1 |

B minus R in percentage points is +3.1 [-3.9, +10.2]. Everyone received identical histories. See the [diagnostic rationale](BINDING.md).

## Sensitivity to the receiver

| Primary cases | Attempts per arm | O | R | B | B − R, percentage points |
| :--- | ---: | ---: | ---: | ---: | ---: |
| All | 512 | 221 | 259 | 246 | -2.5 [-7.4, +2.1] |
| menu | 432 | 203 | 231 | 223 | -1.9 [-7.2, +3.0] |
| combined | 368 | 168 | 189 | 183 | -1.6 [-7.1, +3.8] |

See the [blind review and lead additions](LIMITS.md). Cuts keep entire families together. No observed score changes the original keys.

## Masked question review

| Bank | Unique questions | Reviewer pairs | Changed | Any unreadable | Two yes votes |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Primary | 219 | 657 | 79 | 72 | 364 |
| Integer | 327 | 981 | 38 | 24 | 129 |
| Computation | 297 | 891 | 82 | 56 | 611 |
| Interface only | 350 | 1050 | 103 | 88 | 682 |

Checked passes require two stable positive reviewers for a question plus full execution, or a correct silent delivery on a settled case. Automated votes can be correlated. They are not customer preferences.

## Transfer to four common families

| Model | Effort | O / 16 | R / 16 | B / 16 | Incomplete starts / 48 | Changed pairs / 24 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| gemma4:12b | off | 6 | 10 | 8 | 0 | 0 |
| gpt-4.1 | default | 8 | 9 | 11 | 0 | 6 |
| gpt-4.1-mini | default | 8 | 8 | 12 | 0 | 2 |
| gpt-5.1 | high | 8 | 8 | 4 | 9 | 3 |
| gpt-5.1 | low | 8 | 9 | 9 | 0 | 2 |
| gpt-5.2 | high | 8 | 6 | 9 | 0 | 4 |
| gpt-5.2 | low | 10 | 10 | 9 | 0 | 5 |
| gpt-5.2-pro | high | 8 | 9 | 8 | 0 | 1 |
| gpt-5.4 | high | 10 | 9 | 8 | 1 | 2 |
| gpt-5.4 | low | 8 | 9 | 9 | 0 | 3 |
| gpt-5.4-mini | high | 8 | 8 | 8 | 1 | 1 |
| gpt-5.4-mini | low | 8 | 8 | 8 | 0 | 5 |
| gpt-5.4-nano | high | 8 | 12 | 8 | 0 | 0 |
| gpt-5.4-nano | low | 6 | 7 | 8 | 0 | 6 |
| gpt-5.4-pro | high | 8 | 8 | 8 | 3 | 3 |
| gpt-5.5 | high | 8 | 9 | 8 | 0 | 1 |
| gpt-5.5 | low | 8 | 9 | 8 | 0 | 1 |
| gpt-5.5-pro | high | 8 | 8 | 8 | 1 | 1 |
| gpt-5.6-luna | high | 9 | 10 | 9 | 0 | 4 |
| gpt-5.6-luna | low | 9 | 11 | 9 | 0 | 3 |
| gpt-5.6-sol | high | 9 | 8 | 10 | 0 | 3 |
| gpt-5.6-sol | low | 8 | 10 | 10 | 0 | 4 |
| gpt-5.6-terra | high | 8 | 8 | 8 | 0 | 0 |
| gpt-5.6-terra | low | 9 | 12 | 9 | 0 | 7 |
| gpt-6-astra | high | 8 | 7 | 9 | 0 | 2 |
| gpt-6-astra | low | 8 | 10 | 12 | 0 | 1 |
| gpt-6-luna | high | 7 | 11 | 9 | 0 | 3 |
| gpt-6-luna | low | 7 | 10 | 10 | 2 | 5 |
| gpt-6-sol | high | 9 | 10 | 10 | 1 | 5 |
| gpt-6-sol | low | 8 | 12 | 8 | 0 | 2 |
| gpt-6.1-sol | high | 9 | 10 | 10 | 0 | 4 |
| gpt-6.1-sol | low | 9 | 12 | 11 | 0 | 2 |
| gpt-6.1-terra | high | 8 | 7 | 9 | 0 | 2 |
| gpt-6.1-terra | low | 8 | 10 | 10 | 1 | 3 |
| gpt-6.2-astra | high | 10 | 6 | 10 | 1 | 3 |
| gpt-6.2-astra | low | 9 | 10 | 11 | 0 | 4 |
| gpt-6.2-sol | high | 9 | 8 | 10 | 0 | 3 |
| gpt-6.2-sol | low | 8 | 10 | 10 | 0 | 0 |
| gpt-6.3-astra | high | 9 | 10 | 8 | 0 | 1 |
| gpt-6.3-astra | low | 10 | 11 | 9 | 0 | 2 |
| gpt-oss:20b | low | 4 | 4 | 6 | 0 | 0 |

H01, H26, H04 and H29. Two are flagged by the supplemental format or language check. Each column has only eight distinct requests. These scores document technical transfer. They do not rank products or estimate population performance. The four primary configurations reuse existing starts. All other configurations use new starts.

## Grouped first actions only

| Helper | Packets of 12 | O / 16 | R / 16 | B / 16 | Status |
| :--- | ---: | ---: | ---: | ---: | ---: |
| claude-opus-5-5-low | 4 | 8 | 8 | 8 | completed |
| claude-sonnet-5-5-low | 1 | — | — | — | completed,format |
| gemini-4-carbon-low | 4 | 11 | 12 | 12 | completed |
| gemini-4-hydrogen-low | 4 | 9 | 9 | 9 | completed |
| gemini-4-neon-low | 4 | 8 | 10 | 10 | completed |

Separate order-counterbalanced runs. A question on an open request can pass this limited endpoint even if its wording fails to separate the uses. The same model saw the policies in one context. A malformed packet terminates that helper’s sequence and excludes it from comparison.

## Can historical errors predict the need for help?

| Estimator | Brier score ↓ | GPT-5.6 Luna | Terra | Astra |
| :--- | ---: | ---: | ---: | ---: |
| historical_model_mean | 0.23396 | 0.23985 | 0.25 | 0.21202 |
| pooled_neighbors | 0.23745 | 0.23956 | 0.25474 | 0.21804 |
| model_neighbors | 0.2348 | 0.23016 | 0.25124 | 0.22301 |

pooled_neighbors minus historical model mean, +0.00349 [-0.01256, +0.01991].

model_neighbors minus historical model mean, +0.00084 [-0.01348, +0.01581].

384 first actions over 32 families, using only actors observed in development. Repeated observations of one brief contribute a single neighbor mean. Unweighted means of the five nearest distinct briefs shrink toward the respective prior with three pseudo-observations. Both variants use set cosine of lowercased character trigrams. Prediction intervals use 4,000 paired family resamples. A worse Brier score means greater squared probability error. This estimates initial failure risk. It does not estimate a causal gain from questioning. [Study 21](../21/) covers external benchmark similarities.
