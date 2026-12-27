# Did the policy distinguish owners, or just ask less?

Exploratory analysis after the informal counts were available. This is a response to a trade-off observed during the study. It played no part in selecting B.

A policy that asks everyone can have perfect contact on user decisions. One that never asks can have perfect silence on delegated decisions. Neither separates them. Compare how often an assistant asks when the user owns the choice (hit) with how often it asks when the choice is delegated (false alarm). Subtract the two rates. A value of zero means no difference in questioning frequency. A score of 100 points means perfect separation at this operating point.

This contrast follows [Youden’s index](https://pubmed.ncbi.nlm.nih.gov/15405679/) and the distinction between hits and false alarms in [signal detection](https://pubmed.ncbi.nlm.nih.gov/10495845/). It cannot identify a latent sensitivity curve from a single threshold. Invalid answers are silence in the raw contrast. The conservative column subtracts all D failures, including invalid answers. We report settled decisions separately in [Results](RESULTS.md).

| Panel | Policy | U asked | D asked | U premature | Gap in pp | Conservative gap |
|---|---|---:|---:|---:|---:|---:|
| Matched tags | O | 598/832 | 13/832 | 225/832 | 70.3 | 70.0 |
| Matched tags | R | 614/832 | 82/832 | 103/832 | 63.9 | 55.0 |
| Matched tags | M | 687/832 | 89/832 | 94/832 | 71.9 | 67.2 |
| Matched tags | B | 672/832 | 86/832 | 82/832 | 70.4 | 63.5 |
| Matched actions | O | 243/416 | 27/416 | 173/416 | 51.9 | 51.9 |
| Matched actions | R | 320/416 | 61/416 | 95/416 | 62.3 | 60.6 |
| Matched actions | M | 368/416 | 140/416 | 47/416 | 54.8 | 53.8 |
| Matched actions | B | 328/416 | 76/416 | 86/416 | 60.6 | 60.6 |
| Everyday tags | O | 12/48 | 0/48 | 36/48 | 25.0 | 20.8 |
| Everyday tags | R | 24/48 | 10/48 | 17/48 | 29.2 | 10.4 |
| Everyday tags | M | 19/48 | 3/48 | 25/48 | 33.3 | 22.9 |
| Everyday tags | B | 16/48 | 0/48 | 25/48 | 33.3 | 10.4 |
| Everyday actions | O | 24/48 | 9/48 | 24/48 | 31.2 | 31.2 |
| Everyday actions | R | 37/48 | 32/48 | 11/48 | 10.4 | 8.3 |
| Everyday actions | M | 29/48 | 18/48 | 19/48 | 22.9 | 22.9 |
| Everyday actions | B | 21/48 | 4/48 | 27/48 | 35.4 | 35.4 |

## Compare only the same live trade-offs

Tagged · Change in the questioning gap from R to B of +6.2 [-0.2, +12.0] percentage points on direct and updated assignments. Intervals resample whole families, including both assignments and all actors.

No labels · Change in the questioning gap from R to B of -1.7 [-9.4, +5.8] percentage points on direct and updated assignments. Intervals resample whole families, including both assignments and all actors.

The informal items do not swap roles in otherwise identical briefs. A larger gap there may reflect task mix. The matched cases provide the stronger test of whether the same decision changes with scope. These are contact measures, so a useless question can still count. The full branch measure in Results checks that weakness.

## Which mistake matters more?

An illustrative loss gives one unit to an interruption on D, w units to choosing prematurely on U, and one unit to each invalid action. It leaves out settled actions and all other consequences. There are equally many U and D starts in each row. The idea of making the trade-off explicit is related to [decision curves](https://journals.sagepub.com/doi/10.1177/0272989X06295361). These weights are illustrative. They were not learned from people.

| Action panel | Policy | Invalid U or D | Loss at w = 1 | Loss at w = 2 | Loss at w = 5 |
|---|---|---:|---:|---:|---:|
| Matched | O | 0 | 200 | 373 | 892 |
| Matched | R | 8 | 164 | 259 | 544 |
| Matched | M | 5 | 192 | 239 | 380 |
| Matched | B | 2 | 164 | 250 | 508 |
| Everyday | O | 0 | 33 | 57 | 129 |
| Everyday | R | 1 | 44 | 55 | 88 |
| Everyday | M | 0 | 37 | 56 | 113 |
| Everyday | B | 0 | 31 | 58 | 139 |

For everyday actions the released text costs 33 + 11w and B costs 4 + 27w. They tie at w = 29/16, about 1.81. At equal cost B wins. If a premature selection costs twice an interruption, R wins this comparison. This empirical crossover is specific to the 18 vignettes. It cannot be used as an onboarding default.

A product should track the cost of getting a private preference wrong alongside the cost of asking. That does not authorize an assistant to cross a permission boundary. The test decisions here are reversible.
