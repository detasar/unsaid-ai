# Host smoke check

Ran `python3 research/22/host_check.py` against the installed launcher. It reported release 0.8.0 and passed all 5 synthetic checks twice, for 10 passing executions and 0 failures.

Coverage includes read-only behavior with no saved profile, the optional router call contract, ordered permission/evidence/sample decisions and retained holds, redaction of malformed synthetic input, and routing changes from a synthetic stage-specific profile. The script creates fresh temporary homes and inbox paths for each repetition and prints check names and counts only.

This is a bounded offline smoke check. It does not establish live host integration, real identity or reply verification, message dispatch, human preference setup, persistence under concurrent writers, or behavior outside the tested cases. It did not run the full test suite, inspect study inputs or results, use a model, or contact an external service.
