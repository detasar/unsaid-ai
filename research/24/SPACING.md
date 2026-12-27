# When a missing space looks like a decision error

After the primary run we found a response-format artifact. The strict parser required whitespace between fields. For instance, U followed immediately by a question mark has a unique interpretation but the original rule rejects it. The effect differs by arm. Length limits were only one source of invalid responses.

This is a post hoc sensitivity check on existing responses. It does not replace the planned analysis, change the search, rerank the candidates or add new calls. Diagnostic trials still come from the original decision comparison. A search using the new parser could have followed a different path.

The supplemental parser accepts a missing separator only when the whole response has exactly the required labels and a single admissible code or contact marker. Capitalization, field order, vocabulary and action rules stay fixed. No extra explanations, alternative codes or text repair. [Bounded symbol records](spacing.csv) contain only the affected fields, with existing whitespace runs collapsed. No free-form replies are included.

| Panel | Policy | Strict successes | With optional spacing | Additional valid reports |
|---|---|---:|---:|---:|
| tag | B | 2085/2496 | 2235/2496 | 170 |
| tag | M | 2030/2496 | 2107/2496 | 102 |
| tag | O | 2139/2496 | 2141/2496 | 5 |
| tag | R | 1939/2496 | 2003/2496 | 82 |
| factor | B | 975/1248 | 1176/1248 | 218 |
| factor | R | 1003/1248 | 1115/1248 | 125 |
| natural | B | 87/144 | 102/144 | 20 |
| natural | M | 101/144 | 110/144 | 13 |
| natural | O | 106/144 | 106/144 | 0 |
| natural | R | 99/144 | 104/144 | 6 |
| wide | B | 368/456 | 386/456 | 26 |
| wide | R | 349/456 | 362/456 | 31 |
| pro | B | 63/72 | 63/72 | 0 |
| pro | R | 63/72 | 63/72 | 0 |
| probe | B | 1317/1536 | 1394/1536 | 95 |
| probe | R | 1293/1536 | 1342/1536 | 56 |

## Individual configurations and larger allowance

| Panel | Actor or cell | R | B |
|---|---|---:|---:|
| tag | gpt-5.6-luna | 460/624 | 530/624 |
| tag | gpt-6-luna | 366/624 | 498/624 |
| tag | gpt-6.1-terra | 565/624 | 587/624 |
| tag | gpt-6.3-astra | 612/624 | 620/624 |
| factor | gpt-5.6-luna | 265/312 | 286/312 |
| factor | gpt-6-luna | 247/312 | 279/312 |
| factor | gpt-6.1-terra | 298/312 | 302/312 |
| factor | gpt-6.3-astra | 305/312 | 309/312 |
| probe | name1152 | 338/384 | 347/384 |
| probe | name320 | 316/384 | 347/384 |
| probe | role1152 | 355/384 | 353/384 |
| probe | role320 | 333/384 | 347/384 |

With the extra token allowance, U and D were swapped in 119 reports after accounting for missing separators, versus 109 under the strict grammar. Resolving a formatting failure can expose a semantic error. The main candidate still misses the 90% floor on both Luna actors.

## Paired differences

* tag · B minus R +9.29 points, 95% family interval [+7.05, +11.58]
* factor · B minus R +4.89 points, 95% family interval [+3.29, +6.57]
* natural · B minus R -1.39 points, 95% family interval [-11.11, +9.03]

The wide and Pro rows cover only the separately collected configurations. The unlabelled and unrestricted conversations use no such state prefix. The correction cannot explain their behavior.
