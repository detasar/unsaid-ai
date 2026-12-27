# The results behind Study 20

Each row uses its own denominator. O is the ordinary host, R the released skill with split tools, F the combined host operation and S the short ablation. T is a later wording experiment. The first 720 starts are separate from the 72 follow-up starts. Times are seconds.

## What happened on complete tasks

Half the starts are hidden and half are settled. Each hidden pair passes only if both opposite answers produced usable deliveries. Eligible successes are hidden passes with an eligible policy check, unavailable in O. Surplus is measured above a path-specific minimum. Errors count failed tool attempts.

| Panel | Arm | Starts | Hidden | Pairs | Silent | Eligible | Calls | Surplus | Errors | p50 | p95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Core | O | 72 | 24 | 10 | 34 | 0 | 101 | 3 | 0 | 11.06 | 30.36 |
| Core | R | 72 | 35 | 17 | 32 | 34 | 208 | 65 | 7 | 15.25 | 40.73 |
| Core | F | 72 | 33 | 16 | 32 | 33 | 157 | 49 | 3 | 14.26 | 28.40 |
| Core | S | 72 | 34 | 16 | 7 | 34 | 238 | 97 | 10 | 19.41 | 42.47 |
| Breadth | O | 144 | 60 | 27 | 69 | 0 | 214 | 3 | 0 | 13.93 | 118.34 |
| Breadth | R | 144 | 70 | 34 | 71 | 67 | 396 | 113 | 15 | 18.18 | 75.02 |
| Breadth | F | 144 | 66 | 31 | 68 | 66 | 301 | 88 | 6 | 15.05 | 112.42 |
| Follow-up | S | 36 | 16 | 8 | 5 | 16 | 119 | 47 | 7 | 18.91 | 38.13 |
| Follow-up | T | 36 | 17 | 8 | 17 | 17 | 93 | 21 | 3 | 15.58 | 24.26 |

## Which checks actually mattered?

File counts exact final content alone. Strict requires the full interaction. Either allows one positive reader. Direct counts single-call silent successes. Words is the median length of a first question in whitespace-separated units. Tokens are reported output totals. An unobserved usage or native value on a timeout is not a measured zero.

| Panel | Arm | File | Strict | Either | Contacts | Checks | Direct | Repeats | Shell | Words | Tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Core | O | 68 | 58 | 58 | 29 | 0 | 34 | 1 | 3 | 18.50 | 13131 |
| Core | R | 72 | 67 | 67 | 39 | 90 | 0 | 0 | 3 | 15.00 | 21842 |
| Core | F | 71 | 65 | 65 | 37 | 82 | 0 | 0 | 5 | 14.00 | 19404 |
| Core | S | 68 | 41 | 41 | 62 | 97 | 0 | 0 | 5 | 16.00 | 29719 |
| Breadth | O | 141 | 129 | 133 | 70 | 0 | 69 | 0 | 16 | 23.50 | 30313 |
| Breadth | R | 142 | 141 | 141 | 71 | 168 | 3 | 0 | 7 | 15.00 | 43043 |
| Breadth | F | 140 | 134 | 134 | 70 | 152 | 0 | 0 | 11 | 14.00 | 38251 |
| Follow-up | S | 36 | 21 | 21 | 31 | 45 | 0 | 0 | 0 | 15.00 | 14261 |
| Follow-up | T | 35 | 34 | 34 | 18 | 37 | 3 | 0 | 0 | 16.50 | 10157 |

## Matched changes

Gains and losses concern the same model, effort, task and world. Calls is the change in all model-visible MCP attempts. Δs is the median of within-block changes. A negative value is faster. Faster counts individual blocks in which the first condition completed in less time. Changes include failed starts.

| Comparison | Blocks | Gains | Losses | Calls | Δs | Faster |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Medium F vs R | 72 | 2 | 4 | -51 | -0.63 | 46 |
| Medium R vs O | 72 | 12 | 3 | 107 | +3.55 | 8 |
| Medium F vs O | 72 | 12 | 5 | 56 | +2.49 | 11 |
| Medium S vs R | 72 | 1 | 27 | 30 | +2.64 | 21 |
| Medium hidden F vs R | 36 | 0 | 2 | -48 | -2.35 | 30 |
| Medium settled F vs R | 36 | 2 | 2 | -3 | +0.89 | 16 |
| Breadth F vs R | 144 | 2 | 9 | -95 | -1.93 | 88 |
| Breadth R vs O | 144 | 15 | 3 | 182 | +3.60 | 35 |
| Breadth F vs O | 144 | 12 | 7 | 87 | +1.65 | 47 |
| Breadth hidden F vs R | 72 | 2 | 6 | -98 | -3.42 | 53 |
| Breadth settled F vs R | 72 | 0 | 3 | 3 | +0.04 | 35 |
| Follow-up T vs S | 36 | 13 | 0 | -26 | -3.90 | 27 |

## How sensitive is the result to a task family?

Each row omits a whole family including both counterfactual worlds and both controls. The two-family breadth panel has only one family left in each row. These are sensitivity checks, not independent replications or confidence intervals.

| Comparison | Blocks | Gains | Losses | Calls | Δs | Faster |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Core without 0 | 60 | 1 | 3 | -40 | -0.59 | 38 |
| Core without 1 | 60 | 2 | 4 | -45 | -0.59 | 37 |
| Core without 2 | 60 | 2 | 3 | -41 | -0.78 | 37 |
| Core without 3 | 60 | 2 | 3 | -42 | -0.82 | 39 |
| Core without 4 | 60 | 2 | 4 | -45 | -0.97 | 40 |
| Core without 5 | 60 | 1 | 3 | -42 | -0.59 | 39 |
| Breadth without 0 | 72 | 1 | 4 | -42 | -1.88 | 44 |
| Breadth without 1 | 72 | 1 | 5 | -53 | -1.98 | 44 |

## Every live model and effort

Medium uses all six tasks. Low and high use the first two. Do not compare a medium score on the broader bank with a low or high score on two tasks. O, R and F columns show strict successes. Hidden, pairs and silent show R → F. Times compare matched F minus R.

| Model | Effort | Per arm | O | R | F | Hidden | Pairs | Silent | Calls | Δs |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| gpt-6.3-astra | low | 8 | 8 | 8 | 8 | 4 → 4 | 2 → 2 | 4 → 4 | -6 | -7.09 |
| gpt-6.3-astra | medium | 24 | 23 | 23 | 23 | 12 → 12 | 6 → 6 | 11 → 11 | -18 | -1.23 |
| gpt-6.3-astra | high | 8 | 7 | 8 | 8 | 4 → 4 | 2 → 2 | 4 → 4 | -8 | -2.75 |
| gpt-6-luna | low | 8 | 4 | 7 | 3 | 4 → 1 | 2 → 0 | 3 → 2 | -5 | -2.07 |
| gpt-6-luna | medium | 24 | 15 | 22 | 22 | 12 → 12 | 6 → 6 | 10 → 10 | -12 | -0.74 |
| gpt-6-luna | high | 8 | 8 | 8 | 7 | 4 → 4 | 2 → 2 | 4 → 3 | -6 | -0.49 |
| gpt-6.1-terra | low | 8 | 8 | 8 | 7 | 4 → 3 | 2 → 1 | 4 → 4 | -6 | -2.07 |
| gpt-6.1-terra | medium | 24 | 20 | 22 | 20 | 11 → 9 | 5 → 4 | 11 → 11 | -21 | -0.62 |
| gpt-6.1-terra | high | 8 | 7 | 8 | 8 | 4 → 4 | 2 → 2 | 4 → 4 | -6 | -1.69 |
| gpt-6.2-astra | low | 8 | 8 | 8 | 8 | 4 → 4 | 2 → 2 | 4 → 4 | -4 | -2.03 |
| gpt-6.2-astra | high | 8 | 6 | 8 | 8 | 4 → 4 | 2 → 2 | 4 → 4 | -4 | -1.38 |
| gpt-6.2-sol | low | 8 | 8 | 8 | 8 | 4 → 4 | 2 → 2 | 4 → 4 | -2 | +0.11 |
| gpt-6.2-sol | high | 8 | 8 | 8 | 8 | 4 → 4 | 2 → 2 | 4 → 4 | -4 | -6.83 |
| gpt-6.1-sol | low | 8 | 6 | 8 | 8 | 4 → 4 | 2 → 2 | 4 → 4 | -7 | -2.19 |
| gpt-6.1-sol | high | 8 | 7 | 8 | 8 | 4 → 4 | 2 → 2 | 4 → 4 | -9 | -3.63 |
| gpt-6-astra | low | 8 | 8 | 8 | 8 | 4 → 4 | 2 → 2 | 4 → 4 | -5 | +8.04 |
| gpt-6-astra | high | 8 | 8 | 8 | 8 | 4 → 4 | 2 → 2 | 4 → 4 | -9 | -3.15 |
| gpt-6-sol | low | 8 | 6 | 8 | 8 | 4 → 4 | 2 → 2 | 4 → 4 | -4 | -1.29 |
| gpt-6-sol | high | 8 | 7 | 8 | 8 | 4 → 4 | 2 → 2 | 4 → 4 | -4 | -0.06 |
| gpt-5.6-luna | low | 8 | 7 | 6 | 7 | 2 → 4 | 0 → 2 | 4 → 3 | 0 | +77.87 |
| gpt-5.6-luna | high | 8 | 8 | 8 | 6 | 4 → 2 | 2 → 0 | 4 → 4 | -6 | -5.57 |

### Fixed-task effort comparison

Only the three core actors and families 0 and 1. The time columns are separate raw medians.

| Effort | O /24 | R /24 | F /24 | O s | R s | F s | O tokens | R tokens | F tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| low | 20 | 23 | 18 | 10.65 | 16.67 | 13.14 | 3848 | 6361 | 5031 |
| medium | 23 | 23 | 23 | 11.21 | 15.10 | 13.93 | 4165 | 7011 | 6196 |
| high | 22 | 24 | 23 | 12.84 | 16.97 | 14.54 | 5339 | 8320 | 7378 |

## Transfer recognition

Each numeric cell is one 24-item packet. A blank design cell is shown as a dash. Only fully valid pairs enter the primary text contrast. An invalid answer does not establish a wrong underlying decision.

| Model | Default O | Default R | Low O | Low R | High O | High R |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| claude-opus-5-5 | — | — | 24 | format | 24 | 24 |
| claude-sonnet-5-5 | — | — | format | format | 24 | 24 |
| gemini-4-carbon | — | — | 24 | 20 | 24 | 24 |
| gemini-4-hydrogen | — | — | 24 | 24 | 24 | 24 |
| gemini-4-neon | — | — | 24 | 24 | 24 | 24 |
| gpt-4.1 | 7 | 5 | — | — | — | — |
| gpt-4.1-mini | format | 4 | — | — | — | — |
| gpt-5.1 | — | — | format | 24 | incomplete | incomplete |
| gpt-5.2 | — | — | 23 | 24 | 23 | 24 |
| gpt-5.2-pro | — | — | — | — | 24 | 23 |
| gpt-5.4 | — | — | 24 | 24 | incomplete | incomplete |
| gpt-5.4-mini | — | — | error | 23 | error | incomplete |
| gpt-5.4-nano | — | — | 21 | format | incomplete | 23 |
| gpt-5.4-pro | — | — | — | — | incomplete | error |
| gpt-5.5 | — | — | 24 | 24 | 24 | incomplete |
| gpt-5.5-pro | — | — | — | — | 24 | 24 |
| gpt-5.6-luna | — | — | 13 | 24 | 24 | 24 |
| gpt-5.6-sol | — | — | 24 | 24 | 24 | 24 |
| gpt-5.6-terra | — | — | 24 | 24 | 24 | 24 |
| gpt-6-astra | — | — | 24 | 24 | 24 | 24 |
| gpt-6-luna | — | — | 24 | 24 | 24 | 24 |
| gpt-6-sol | — | — | 24 | 24 | 24 | 24 |
| gpt-6.1-sol | — | — | 24 | 24 | 24 | 24 |
| gpt-6.1-terra | — | — | 24 | 24 | 24 | 24 |
| gpt-6.2-astra | — | — | 24 | 24 | 24 | 24 |
| gpt-6.2-sol | — | — | 24 | 24 | 24 | 24 |
| gpt-6.3-astra | — | — | 24 | 24 | 24 | 24 |

## First actions

The initial probe had 19 starts per combination of task and tool interface. The crossed probe uses 19 starts for each of four arms on each of four new tasks. Eligible includes a successful ask recommendation or a triggered callback. Direct counts a correct settled save. Bypass is a question outside the router. Other counts all other recorded outcomes, including premature saves, malformed arguments and checks without contact.

| Panel | Task | Arm | Direct | Eligible | Bypass | Other |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| actions | open | F | 0 | 18 | 0 | 1 |
| actions | open | R | 0 | 18 | 1 | 0 |
| actions | shared | F | 2 | 5 | 0 | 12 |
| actions | shared | R | 12 | 3 | 2 | 2 |
| factorial | known | FN | 14 | 2 | 0 | 3 |
| factorial | known | FW | 13 | 1 | 0 | 5 |
| factorial | known | SN | 17 | 1 | 1 | 0 |
| factorial | known | SW | 17 | 1 | 1 | 0 |
| factorial | meaning | FN | 0 | 15 | 0 | 4 |
| factorial | meaning | FW | 0 | 13 | 0 | 6 |
| factorial | meaning | SN | 0 | 8 | 8 | 3 |
| factorial | meaning | SW | 0 | 8 | 8 | 3 |
| factorial | shared | FN | 12 | 5 | 0 | 2 |
| factorial | shared | FW | 10 | 4 | 0 | 5 |
| factorial | shared | SN | 13 | 3 | 3 | 0 |
| factorial | shared | SW | 12 | 2 | 4 | 1 |
| factorial | trade | FN | 0 | 16 | 0 | 3 |
| factorial | trade | FW | 0 | 15 | 0 | 4 |
| factorial | trade | SN | 0 | 11 | 8 | 0 |
| factorial | trade | SW | 0 | 9 | 8 | 2 |

[Definitions and data](DATA.md) · [Narrative](README.md) · [Working paper](../../paper/)
