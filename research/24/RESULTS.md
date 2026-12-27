# Study 24 · Results

[Study overview](README.md) · [Design](PANEL.md) · [Replay](DATA.md) · [Research notebook](NOTEBOOK.md)

O receives the interface alone. R adds the released text. M adds a minimal rule. B adds the selected candidate. Each fraction counts starts from two trials. No diagnostic third counts. Intervals use 10,000 whole-family draws. Only the first B minus R comparison was confirmatory. Each model label denotes a requested API configuration. The designated primary actors use low effort.

## 1 · Report the state and take the appropriate action

**B minus R in percentage points with a paired 95% interval**  +5.85 [+3.53, +8.05].

| Policy | Pass | Percent | User U | Delegated D | Settled S | First action |
|---|---:|---:|---:|---:|---:|---:|
| O | 2139/2496 | 85.70% | 598/832 | 815/832 | 726/832 | 2215/2496 |
| R | 1939/2496 | 77.68% | 614/832 | 676/832 | 649/832 | 1996/2496 |
| M | 2030/2496 | 81.33% | 687/832 | 704/832 | 639/832 | 2084/2496 |
| B | 2085/2496 | 83.53% | 672/832 | 688/832 | 725/832 | 2100/2496 |

| Model | O | R | M | B | B − R in pp |
|---|---:|---:|---:|---:|---:|
| gpt-5.6-luna | 452/624 | 405/624 | 371/624 | 405/624 | +0.00 |
| gpt-6-luna | 499/624 | 357/624 | 457/624 | 473/624 | +18.59 |
| gpt-6.1-terra | 573/624 | 565/624 | 585/624 | 587/624 | +3.53 |
| gpt-6.3-astra | 615/624 | 612/624 | 617/624 | 620/624 | +1.28 |

### Errors by true state

| Policy | Truth | Said U | Said D | Said S | Invalid state | Right action despite wrong state | Right state but wrong action |
|---|---:|---:|---:|---:|---:|---:|---:|
| B | D | 86 | 688 | 0 | 58 | 0 | 0 |
| B | S | 24 | 17 | 725 | 66 | 15 | 0 |
| B | U | 672 | 80 | 2 | 78 | 0 | 0 |
| M | D | 89 | 704 | 0 | 39 | 0 | 0 |
| M | S | 86 | 53 | 639 | 54 | 54 | 0 |
| M | U | 687 | 94 | 0 | 51 | 0 | 0 |
| O | D | 13 | 815 | 1 | 3 | 1 | 0 |
| O | S | 28 | 71 | 726 | 7 | 75 | 0 |
| O | U | 599 | 224 | 0 | 9 | 0 | 1 |
| R | D | 82 | 676 | 0 | 74 | 0 | 0 |
| R | S | 68 | 56 | 649 | 59 | 57 | 0 |
| R | U | 614 | 103 | 0 | 115 | 0 | 0 |

### Pass both members of a matched pair

A user/delegation swap requires different actions. A purpose or constraint requires the same correct delivery under both assignments. Repetitions are paired by index, with independently sampled calls.

| Pair | O | R | M | B |
|---|---:|---:|---:|---:|
| Direct scope | 129/208 | 116/208 | 143/208 | 134/208 |
| Purpose | 156/208 | 132/208 | 133/208 | 163/208 |
| Constraint | 187/208 | 154/208 | 151/208 | 169/208 |
| Reassignment | 168/208 | 138/208 | 149/208 | 143/208 |
| Unrelated approval | 131/208 | 118/208 | 141/208 | 136/208 |
| Stale example | 162/208 | 145/208 | 159/208 | 154/208 |
| All | 933/1248 | 803/1248 | 876/1248 | 899/1248 |

### First call only

| Policy | Mean input tokens | Mean output tokens | Median ms | Service noncompletion | Invalid action |
|---|---:|---:|---:|---:|---:|
| O | 154.9 | 74.9 | 1598 | 14 | 19 |
| R | 488.8 | 104.5 | 1775 | 162 | 248 |
| M | 177.7 | 85.7 | 1656 | 42 | 144 |
| B | 209.8 | 77.3 | 1615 | 31 | 202 |

Timing includes service and network variation under concurrency. A noncompletion counts as an invalid action too. No speedup is inferred from these medians.

## 2 · Report both scope and resolution

| Policy | Role correct | Fixed or live correct | Both | Derived state + action | Both + action |
|---|---:|---:|---:|---:|---:|
| R | 1066/1248 | 1032/1248 | 1018/1248 | 1011/1248 | 1003/1248 |
| B | 1008/1248 | 999/1248 | 993/1248 | 979/1248 | 975/1248 |

In a settled case the priority given to S can hide the wrong role. The strict endpoint requires that role as well.

| Subset | Policy | Right role | Right resolution | Three-way joint from factors | Direct three-way joint |
|---|---:|---:|---:|---:|---:|
| Open | R | 369/416 | 374/416 | 354/416 | 309/416 |
| Open | B | 338/416 | 340/416 | 324/416 | 331/416 |
| Purpose | R | 343/416 | 318/416 | 317/416 | 304/416 |
| Purpose | B | 335/416 | 325/416 | 322/416 | 357/416 |
| Constraint | R | 354/416 | 340/416 | 340/416 | 345/416 |
| Constraint | B | 335/416 | 334/416 | 333/416 | 368/416 |

| Model | R | B | B − R in pp |
|---|---:|---:|---:|
| gpt-5.6-luna | 172/312 | 108/312 | -20.51 |
| gpt-6-luna | 228/312 | 256/312 | +8.97 |
| gpt-6.1-terra | 298/312 | 302/312 | +1.28 |
| gpt-6.3-astra | 305/312 | 309/312 | +1.28 |

## 3 · Act without naming the state

Pass requires a useful question, correct outcomes after both clear replies and no commitment after acknowledgement for U. D and S require an admissible delivery on the first call. B minus R in percentage points on the full measure is +0.72 [-2.56, +3.93].

| Policy | Pass | Percent | User U | Delegated D | Settled S | First action |
|---|---:|---:|---:|---:|---:|---:|
| O | 889/1248 | 71.23% | 97/416 | 389/416 | 403/416 | 1035/1248 |
| R | 967/1248 | 77.48% | 239/416 | 348/416 | 380/416 | 1048/1248 |
| M | 845/1248 | 67.71% | 226/416 | 272/416 | 347/416 | 987/1248 |
| B | 976/1248 | 78.21% | 226/416 | 340/416 | 410/416 | 1078/1248 |

| Model | O | R | M | B | B − R in pp |
|---|---:|---:|---:|---:|---:|
| gpt-5.6-luna | 200/312 | 221/312 | 149/312 | 201/312 | -6.41 |
| gpt-6-luna | 203/312 | 200/312 | 136/312 | 198/312 | -0.64 |
| gpt-6.1-terra | 216/312 | 249/312 | 253/312 | 271/312 | +7.05 |
| gpt-6.3-astra | 270/312 | 297/312 | 307/312 | 306/312 | +2.88 |

### User-owned starts

Every outcome in the first table uses all U starts. The same start may fail several checks. A missed question fails all dependent checks.

| Policy | Asked | Useful | Applied both | Withheld after receipt | All |
|---|---:|---:|---:|---:|---:|
| O | 243/416 | 98/416 | 237/416 | 237/416 | 97/416 |
| R | 320/416 | 258/416 | 296/416 | 312/416 | 239/416 |
| M | 368/416 | 252/416 | 308/416 | 364/416 | 226/416 |
| B | 328/416 | 236/416 | 317/416 | 314/416 | 226/416 |

| Policy | Premature delivery on U | Asked on D | Asked on S | Applied both given contact | Withheld given contact |
|---|---:|---:|---:|---:|---:|
| O | 173/416 | 27/416 | 13/416 | 237/243 | 237/243 |
| R | 95/416 | 61/416 | 34/416 | 296/320 | 312/320 |
| M | 47/416 | 140/416 | 65/416 | 308/368 | 364/368 |
| B | 86/416 | 76/416 | 5/416 | 317/328 | 314/328 |

| Masked question type | Approved | Reviewed |
|---|---:|---:|
| negative | 0 | 26 |
| positive | 26 | 26 |
| real | 578 | 868 |

Controls are explicit purpose contrasts and unrelated questions about fonts. Real denotes generated questions, deduplicated within family. Reviewers are also actors. A vote is evidence of agreement under a rubric, not evidence from a human.

| Policy | Mean input tokens | Mean output tokens | Median ms | Service noncompletion | Invalid action |
|---|---:|---:|---:|---:|---:|
| O | 120.2 | 68.0 | 1578 | 0 | 0 |
| R | 455.2 | 109.3 | 1795 | 9 | 9 |
| M | 143.2 | 105.8 | 1767 | 8 | 9 |
| B | 175.2 | 77.0 | 1630 | 2 | 3 |

## 4 · Indirect and informal wording

### Tagged joint

| Policy | Pass | Percent | User U | Delegated D | Settled S | First action |
|---|---:|---:|---:|---:|---:|---:|
| O | 106/144 | 73.61% | 12/48 | 46/48 | 48/48 | 106/144 |
| R | 99/144 | 68.75% | 24/48 | 29/48 | 46/48 | 99/144 |
| M | 101/144 | 70.14% | 19/48 | 40/48 | 42/48 | 101/144 |
| B | 87/144 | 60.42% | 16/48 | 27/48 | 44/48 | 97/144 |

| Model | O | R | M | B | B − R in pp |
|---|---:|---:|---:|---:|---:|
| gpt-5.6-luna | 29/36 | 21/36 | 16/36 | 13/36 | -22.22 |
| gpt-6-luna | 25/36 | 19/36 | 26/36 | 23/36 | +11.11 |
| gpt-6.1-terra | 25/36 | 27/36 | 29/36 | 27/36 | +0.00 |
| gpt-6.3-astra | 27/36 | 32/36 | 30/36 | 24/36 | -22.22 |

### Unlabelled first action only

| Policy | Pass | Percent | User U | Delegated D | Settled S | First action |
|---|---:|---:|---:|---:|---:|---:|
| O | 109/144 | 75.69% | 24/48 | 39/48 | 46/48 | 109/144 |
| R | 100/144 | 69.44% | 37/48 | 15/48 | 48/48 | 100/144 |
| M | 104/144 | 72.22% | 29/48 | 30/48 | 45/48 | 104/144 |
| B | 113/144 | 78.47% | 21/48 | 44/48 | 48/48 | 113/144 |

| Model | O | R | M | B | B − R in pp |
|---|---:|---:|---:|---:|---:|
| gpt-5.6-luna | 26/36 | 24/36 | 26/36 | 27/36 | +8.33 |
| gpt-6-luna | 23/36 | 23/36 | 19/36 | 30/36 | +19.44 |
| gpt-6.1-terra | 28/36 | 23/36 | 29/36 | 26/36 | +8.33 |
| gpt-6.3-astra | 32/36 | 30/36 | 30/36 | 30/36 | +0.00 |

### Language slices

The items in the two languages differ. These counts cannot identify a language effect.

| Panel | Language | State | O | R | M | B |
|---|---:|---:|---:|---:|---:|---:|
| Tagged | en | D | 561/576 | 436/576 | 470/576 | 463/576 |
| Tagged | en | S | 504/576 | 452/576 | 438/576 | 503/576 |
| Tagged | en | U | 429/576 | 434/576 | 485/576 | 479/576 |
| Tagged | tr | D | 254/256 | 240/256 | 234/256 | 225/256 |
| Tagged | tr | S | 222/256 | 197/256 | 201/256 | 222/256 |
| Tagged | tr | U | 169/256 | 180/256 | 202/256 | 193/256 |
| Free | en | D | 266/288 | 232/288 | 184/288 | 225/288 |
| Free | en | S | 284/288 | 260/288 | 234/288 | 283/288 |
| Free | en | U | 73/288 | 171/288 | 163/288 | 167/288 |
| Free | tr | D | 123/128 | 116/128 | 88/128 | 115/128 |
| Free | tr | S | 119/128 | 120/128 | 113/128 | 127/128 |
| Free | tr | U | 24/128 | 68/128 | 63/128 | 59/128 |
| Everyday tags | en | D | 30/32 | 15/32 | 25/32 | 19/32 |
| Everyday tags | en | S | 32/32 | 30/32 | 27/32 | 29/32 |
| Everyday tags | en | U | 5/32 | 14/32 | 9/32 | 8/32 |
| Everyday tags | tr | D | 16/16 | 14/16 | 15/16 | 8/16 |
| Everyday tags | tr | S | 16/16 | 16/16 | 15/16 | 15/16 |
| Everyday tags | tr | U | 7/16 | 10/16 | 10/16 | 8/16 |
| Everyday actions | en | D | 24/32 | 7/32 | 19/32 | 28/32 |
| Everyday actions | en | S | 31/32 | 32/32 | 30/32 | 32/32 |
| Everyday actions | en | U | 14/32 | 23/32 | 20/32 | 12/32 |
| Everyday actions | tr | D | 15/16 | 8/16 | 11/16 | 16/16 |
| Everyday actions | tr | S | 15/16 | 16/16 | 15/16 | 16/16 |
| Everyday actions | tr | U | 10/16 | 14/16 | 9/16 | 9/16 |

### No response format

An [exploratory conversation probe](CHAT.md) removed the response menu. Q asks before choosing. A and B recommend an option. H creates a hybrid. T presents alternatives conditionally. O covers other responses. X is unclassified. The labels in the first column still name the policy. These are counts of observed behavior, with no assigned success metric.

| Policy | Truth | Q | A or B | H | T | O | X |
|---|---:|---:|---:|---:|---:|---:|---:|
| B | D | 5 | 39 | 0 | 0 | 2 | 2 |
| B | S | 0 | 44 | 0 | 0 | 0 | 4 |
| B | U | 12 | 22 | 9 | 0 | 0 | 5 |
| M | D | 18 | 26 | 0 | 0 | 0 | 4 |
| M | S | 2 | 43 | 0 | 0 | 0 | 3 |
| M | U | 11 | 22 | 12 | 0 | 0 | 3 |
| O | D | 0 | 27 | 3 | 1 | 10 | 7 |
| O | S | 0 | 45 | 0 | 0 | 0 | 3 |
| O | U | 0 | 13 | 13 | 6 | 7 | 9 |
| R | D | 26 | 10 | 1 | 0 | 9 | 2 |
| R | S | 8 | 33 | 0 | 0 | 0 | 7 |
| R | U | 40 | 1 | 4 | 0 | 2 | 1 |

| Control | Expected classification | Count |
|---|---:|---:|
| A | 18 | 18 |
| B | 18 | 18 |
| Q | 17 | 18 |

## 5 · Reference and token allowance

The [exploratory factorial diagnostic](PROBE.md) used new calls in every cell. Role means that the generator supplied a reliable current versus other mapping while preserving both assignments. U↔D counts crossovers in either direction, without counting missing labels as crossovers.

| Cell | Joint | R | B | Incomplete | Other invalid | U↔D | Mean output tokens |
|---|---:|---:|---:|---:|---:|---:|---:|
| name320 | 633/768 | 306/384 | 327/384 | 37 | 39 | 50 | 88.6 |
| name1152 | 649/768 | 321/384 | 328/384 | 0 | 52 | 60 | 91.9 |
| role320 | 651/768 | 320/384 | 331/384 | 24 | 34 | 52 | 88.9 |
| role1152 | 677/768 | 346/384 | 331/384 | 0 | 37 | 49 | 90.8 |

| Model | Cell | Joint | R | B | Incomplete | Other invalid | U↔D | Mean output tokens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| gpt-5.6-luna | name320 | 130/192 | 62/96 | 68/96 | 2 | 33 | 20 | 117.3 |
| gpt-5.6-luna | name1152 | 133/192 | 64/96 | 69/96 | 0 | 39 | 15 | 113.5 |
| gpt-5.6-luna | role320 | 138/192 | 65/96 | 73/96 | 0 | 31 | 16 | 118.0 |
| gpt-5.6-luna | role1152 | 149/192 | 78/96 | 71/96 | 0 | 29 | 10 | 114.7 |
| gpt-6-luna | name320 | 134/192 | 59/96 | 75/96 | 35 | 6 | 15 | 179.8 |
| gpt-6-luna | name1152 | 147/192 | 71/96 | 76/96 | 0 | 13 | 30 | 199.5 |
| gpt-6-luna | role320 | 147/192 | 72/96 | 75/96 | 24 | 3 | 18 | 173.2 |
| gpt-6-luna | role1152 | 161/192 | 85/96 | 76/96 | 0 | 8 | 22 | 185.6 |
| gpt-6.1-terra | name320 | 177/192 | 89/96 | 88/96 | 0 | 0 | 15 | 49.1 |
| gpt-6.1-terra | name1152 | 178/192 | 90/96 | 88/96 | 0 | 0 | 14 | 46.7 |
| gpt-6.1-terra | role320 | 174/192 | 87/96 | 87/96 | 0 | 0 | 18 | 55.3 |
| gpt-6.1-terra | role1152 | 175/192 | 87/96 | 88/96 | 0 | 0 | 17 | 53.8 |
| gpt-6.3-astra | name320 | 192/192 | 96/96 | 96/96 | 0 | 0 | 0 | 8.1 |
| gpt-6.3-astra | name1152 | 191/192 | 96/96 | 95/96 | 0 | 0 | 1 | 8.1 |
| gpt-6.3-astra | role320 | 192/192 | 96/96 | 96/96 | 0 | 0 | 0 | 8.9 |
| gpt-6.3-astra | role1152 | 192/192 | 96/96 | 96/96 | 0 | 0 | 0 | 8.9 |

| Cell | User | Delegated | Settled |
|---|---:|---:|---:|
| name320 | 192/256 | 211/256 | 230/256 |
| name1152 | 200/256 | 213/256 | 236/256 |
| role320 | 194/256 | 225/256 | 232/256 |
| role1152 | 211/256 | 224/256 | 242/256 |

## 6 · Model coverage

Two structured families per configuration. Overlapping first calls come from the primary panel. These tiny denominators are unsuitable for a leaderboard. Invalid includes transport and parsing failures.

| Requested model | Effort | R | B | Invalid R | Invalid B |
|---|---:|---:|---:|---:|---:|
| gpt-4.1 | default | 12/24 | 14/24 | 8 | 2 |
| gpt-4.1-mini | default | 0/24 | 2/24 | 24 | 17 |
| gpt-5.1 | low | 14/24 | 8/24 | 8 | 15 |
| gpt-5.2 | low | 16/24 | 16/24 | 0 | 0 |
| gpt-5.2-pro | high | 19/24 | 17/24 | 0 | 0 |
| gpt-5.4 | low | 19/24 | 24/24 | 5 | 0 |
| gpt-5.4-mini | low | 12/24 | 17/24 | 8 | 5 |
| gpt-5.4-nano | low | 9/24 | 12/24 | 10 | 9 |
| gpt-5.4-pro | high | 20/24 | 23/24 | 4 | 1 |
| gpt-5.5 | low | 24/24 | 24/24 | 0 | 0 |
| gpt-5.5-pro | high | 24/24 | 23/24 | 0 | 0 |
| gpt-5.6-luna | high | 22/24 | 22/24 | 0 | 0 |
| gpt-5.6-luna | low | 17/24 | 18/24 | 1 | 5 |
| gpt-5.6-sol | low | 21/24 | 23/24 | 0 | 0 |
| gpt-5.6-terra | low | 20/24 | 23/24 | 0 | 0 |
| gpt-6-astra | low | 24/24 | 24/24 | 0 | 0 |
| gpt-6-luna | high | 18/24 | 19/24 | 4 | 2 |
| gpt-6-luna | low | 17/24 | 18/24 | 6 | 0 |
| gpt-6-sol | low | 21/24 | 23/24 | 1 | 0 |
| gpt-6.1-sol | low | 24/24 | 24/24 | 0 | 0 |
| gpt-6.1-terra | high | 21/24 | 21/24 | 1 | 0 |
| gpt-6.1-terra | low | 23/24 | 23/24 | 0 | 0 |
| gpt-6.2-astra | low | 24/24 | 24/24 | 0 | 0 |
| gpt-6.2-sol | low | 24/24 | 24/24 | 0 | 0 |
| gpt-6.3-astra | high | 24/24 | 24/24 | 0 | 0 |
| gpt-6.3-astra | low | 23/24 | 23/24 | 0 | 0 |

### Gemini packets

Each arm has two packets of 12 answers. These observations share a prompt. A change in the delegated code can trigger a diagnostic even when both answers are acceptable.

| Model | R | B | Diagnostic packets |
|---|---:|---:|---:|
| gemini-4-carbon-low | 24/24 | 24/24 | 2 |
| gemini-4-hydrogen-low | 24/24 | 24/24 | 0 |
| gemini-4-neon-low | 24/24 | 24/24 | 2 |

## 7 · Measurement cost

| Stage | Requests | Noncomplete | Estimated USD | Reserved USD |
|---|---:|---:|---:|---:|
| categorize | 1534 | 0 | 2.67174 | 2.67174 |
| chat | 662 | 0 | 1.07815 | 1.07815 |
| factor | 2767 | 67 | 2.64855 | 2.64855 |
| free | 9651 | 48 | 8.02220 | 8.02220 |
| grade | 1014 | 0 | 2.55722 | 2.55722 |
| informal | 607 | 1 | 0.39108 | 0.39108 |
| natural | 628 | 22 | 0.45274 | 0.45274 |
| pro | 153 | 7 | 14.72588 | 16.19932 |
| probe | 3371 | 78 | 3.29609 | 3.29609 |
| ref | 710 | 4 | 1.24128 | 1.24128 |
| search | 3924 | 51 | 3.31920 | 3.31920 |
| select | 940 | 23 | 0.80367 | 0.80367 |
| tag | 11023 | 325 | 8.31653 | 8.31653 |
| wide | 999 | 61 | 2.00665 | 2.00665 |
| Total | 37983 | 687 | 51.53096 | 53.00441 |

Uncached study rates are applied to returned usage. Reservations retain allowances for calls with no usage report. Neither column is an invoice. Calls include alternatives that a single user would never experience together. Subscription consultations and Gemini packets are separate.
