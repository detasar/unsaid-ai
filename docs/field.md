# Optional local outcome counts

This standalone utility can help a consenting user record a small real-use evaluation. It is not a plugin feature and sends nothing. It stores only the condition, a coarse outcome, seconds and an interruption count. Never include a task description, reply, user name, account identifier or transcript.

From a checkout, run `python3 tools/field.py record --condition plugin --acceptance revised --correctness correct --elapsed 360 --edit 45 --interruptions 1`. Choose `off`, `skill` or `plugin` for the condition. Choose `unchanged`, `revised` or `abandoned` independently from `correct`, `incorrect` or `unknown`. Timings and interruption counts are whole, non-negative numbers. Review aggregate counts with `python3 tools/field.py report`.

By default, data stays in `~/.local/share/unsaid/field.jsonl`, with private permissions. Override `--file` to choose a different private path. The utility creates no identifiers, no timestamps and no task text. Treat the counters as sensitive personal records. Delete the file when it is no longer useful.

This is descriptive, self-selected data. It cannot establish that Unsaid caused a change because tasks, models, stakes, users and order may differ. Do not compare raw acceptance percentages as a causal result. Keep correctness distinct from unchanged acceptance, keep unknown correctness in the denominator visible, and report counts and time distributions from a study protocol before claiming an effect. Balanced conditions and randomized task assignment help, while consenting participant studies with stronger design are still needed.
