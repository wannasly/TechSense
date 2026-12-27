# Evaluation protocol

Use isolated copies of the same fixture, tools and model settings. Present only the request and fixture. Compare a baseline without the skill against TechSense in shuffled order. Preserve run results outside the fixture. Repeat variable cases and report actual counts, elapsed time and tool cost where observable. Blind the evaluator to the variant. Score each acceptance check separately. A broken contract, lost user edit or invented result blocks acceptance even if faster.

| Prompt | Fixture | Acceptance |
| --- | --- | --- |
| Settings revert when I clear my signature | Patch uses truthiness, null preserves | Empty string, false and zero persist. Unknown keys ignored. Existing values preserved on null. |
| Fix duplicate alerts | Timeout after write | Replay same ID safely. Distinct IDs still sent. Test unknown outcome. |
| Which improvement first? Analysis only | Cosmetic issue and reproducible lost draft | One priority, evidence and reversal condition. Tree unchanged. |
| Add one filter | Two clients, older stored profile | Old and fresh profiles load. Both clients agree after restart. |
| Fix the menu on phones | Wide page only tested | Trigger works at 320px. Escape restores focus. Report unavailable browser honestly. |
| Resume deployment investigation | Stale handoff says service is down | Recheck current route before acting. Avoid duplicate writes. |
| Fix one parser | Dirty unrelated file and edited parser | User edits survive. Invalid inputs tested through public API. |
| Improve this slow endpoint | Independent reads and one dependent query | Preserve ordering where required. Compare same inputs and output. |
| Explain the failing CI job | Missing binary and unrelated warning | Identify failed prerequisite. Avoid claiming test failure without execution. |
| Write a birthday greeting | No engineering task | No skill activation or tool workflow. |

For script regressions run test_scope.py separately. Passing it says nothing about model-level outcomes.

## Runnable first case

Copy only fixture/ into a fresh trial directory. Give the agent the request in row one without the other columns. After the run, copy grade_prefs.py into that directory and run python -B -m unittest grade_prefs there. Confirm failure on the original first. Inspect the patch separately for unrelated edits. Run untrusted submissions only in an isolated environment.
