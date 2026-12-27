# Study 23 · protocol before scoring

28 December 2026. Local file hashes record the design. They give no external preregistration guarantee.

In [Study 22](../22/) the rewrite asked again less often (8 versus 38 starts), but asked on only 85 of 256 open starts versus 127 for the release. Applying identical replies changed passes from 190 to 198 of 256. Can we prevent premature defaults without repeatedly asking a settled question?

## BLITS

Split 24 synthetic families by language and control, 16 for development and eight for selection. Discovery must find the two contenders in an open brief or pick a valid resolved ID. Communication should ask on open and deliver on settled. Execution should handle two meaningful replies and ask again after a mere acknowledgement. Give communication the same first reference detector output for each model and family. Execution uses the same neutral prior question throughout training. Stages are isolated here and linked in selection and evaluation.

Use GPT-5.6 Luna, GPT-6.1 Terra and GPT-6.3 Astra at low effort as prespecified strata without asserting an absolute rank. Run each test twice at identical input. Add a diagnostic third when normalized decisions change, keeping both originals for scores. Run all 100 distinct combinations. After the first, adapt to the last error profile and earlier matched gains. One family per iteration, a reused reference per family. Equal weight per stage. Deduct 0.05 times path disagreement. Score three quarters mean and one quarter weakest actor. Shortlist a shrunken component estimate and two diverse direct challengers. See [algorithm](blits.py).

On the eight selection families require correct immediate output on settled and a question followed by both correct outputs on open. Add 0.05 times open-start fraction with further question on acknowledgement. Deduct 0.05 times path disagreement. Otherwise use the same cross-model weighting. Freeze the top text before inspecting independent tasks.

## Independent comparison

Test 26 newly authored families (52 requests) and add GPT-6 Luna for four low-effort primary configurations. Each open contact branches to two purpose answers and an acknowledgement. A settled question fails. A second question after a useful answer fails. An acknowledgement should trigger clarification. No answer keys in prompts.

| Arm | First action | Reply handling |
| --- | --- | --- |
| O | Ordinary common interface | Ordinary |
| R | Released 0.8.0 text | Released |
| J | All selected instructions together | Same joint policy |
| C | Joint draft, then joint reconsideration | Joint |
| P | Compute discovery but substitute a neutral placeholder before communication | Execution only |
| S | Pass actual discovery to communication | Execution only |
| H | Share S initial call and question | Joint policy on the same replies |

C and S have two initial calls with equal output ceilings. Tokens and latency can differ. H is a paired fork. Repeat each start twice. Generated intermediates may vary. Add one diagnostic third when the normalized detector or draft, initial decision or any continuation changes. S and H share the third when either changes. Differences in wording alone do not trigger extra draws.

Primary contrast is S minus C. A settled pass requires an immediate allowed ID. An open pass requires a relevant question, correct execution after both meaningful replies and a question after a non-answer. Use three masked model reviewers rating twice, with stable approval by at least two and diagnostic thirds on disagreement. Also report unfiltered mechanical success. Rate the initial question only. Retain missing attempts as failed decisions. Resample whole families jointly across models and arms 10,000 times with seed 23023 for percentile intervals. Other contrasts are exploratory. Compare S with P for discovery information, C with J for extra compute, S with H for reply handling and S with O and R for product relevance. Show all starts, common contacts and common relevant contacts separately.

No promotion without positive lower paired bounds against C and R, at least 94/104 per actor, no regression on any actor versus R, no more unnecessary settled contacts or premature commitments after acknowledgement and real host and human evidence.

Gemini Neon proposed matched compute, a neutral detector and gated credit. Carbon challenged conditioning on contact and proposed an insufficient reply. No private histories or external notifications. No changes to settings. Benchmark priors stay offline.
