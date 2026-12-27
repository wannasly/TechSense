# Finding tests that discriminate

Use when a change has several independently breakable promises. Start at the public boundary. For each high-cost failure ask which passing test would turn red. Prefer a tiny additional observation over another implementation-shaped test.

## Choose a counterexample

| Risk | Pair worth comparing | Observation |
| --- | --- | --- |
| Units or representation | Same quantity in different representations, then a different quantity with similar surface form | Compare against a separately derived answer. Include a large magnitude with the smallest meaningful increment when precision matters. |
| Ownership | Invoke the operation inside unrelated pending work and without it | Check both output and which state the caller can still undo. Include adjacent setup paths that write state. |
| Async work | Resolve in opposite orders, then fail or cancel one side | Confirm arguments, ordering, cleanup and absence of duplicate effects. Synchronize on events, avoid sleep as evidence. |
| Adapter | Two valid requests differing only in identity | Observe what actually reaches a fake boundary. A canned response can hide a lost argument. Preserve public error details when callers rely on them. |
| Streaming | Same data in different partitions with a failing suffix | Verify what the consumer can observe before the failure. |
| Compatibility | Existing data versus a fresh install | Include the oldest declared runtime. If unavailable, identify new version requirements explicitly. |

Example: a report for account B might show A's totals even though the count is right. Give two accounts the same count and different amounts. Assert the requested account and total. A fixture returning identical rows to every request cannot detect the mix-up.

## Calibrate confidence

Where cheap, run a test against the old implementation or an intentionally wrong variant in a disposable copy. Verify the failure points at the intended assertion. Never mutate the user's working files to manufacture a failure. If the wrong variant survives, decide whether it violates a promise before adding a test. Do not prescribe internal helper names, exact SQL, or call counts unless externally significant. Avoid permanent tests of unspecified behavior.

Keep locally executed checks separate from assumptions about other runtimes and services. A passing test of an adapter cannot prove remote delivery.

## Contention at the point of effect

A slow operation wrapping a fast one only proves one ordering. Locate the operation that actually changes shared state. For independent writers, bring both to a barrier as close as practical before that operation, collect both outcomes and inspect remaining state. Repeat on the target OS. Record failures as a fraction of attempts, including rare failures. Use a deadline so a regression cannot hang the suite.

If coordination is necessary, keep it near the shared effect. Never hold a shared lock while consuming an arbitrary callback or waiting for the competing worker. State the boundary of the guarantee, including separate processes. Do not mask a persistent failure with blanket retries, weaken atomicity or drop the original error.
