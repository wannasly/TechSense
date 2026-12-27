# Turn a symptom into a failing example

Record a small input, the prior state, the action and what a caller can actually observe. Use a disposable fixture with synthetic data. Pick a control where the old code should still work.

| Failure | Small failing example | Control that limits the fix |
| --- | --- | --- |
| A setting reverts | Start with alerts enabled. Submit false and read back the saved value. | Omit alerts and verify the previous value survives. Check the documented meaning of null separately. |
| A writer reports failure despite a valid file | Align the two writers near replacement. Record each outcome and the final bytes separately. | One writer succeeds. A permanent failure remains visible and the old file survives. |
| Stale response after navigation | Select A, then B. Deliver B first and A last. | Deliver the same requests in order. Verify both visible selection and saved identity. |

## Keep the evidence comparable

- Run the same observation on the old and new implementations when safe. Confirm that the old case fails for the expected reason. A missing dependency is a setup failure.
- If the original is unavailable, state that explicitly. A passing test on the current tree alone cannot establish that the patch fixed the reported regression.
- For timing bugs, keep the same synchronization point and workload. Report attempts, observed failures, runtime and platform. Avoid inferring a guarantee from zero observed failures.
- When reporting, name the triggering input, the changed result and one remaining uncertainty. Skip a full checklist for small changes.
