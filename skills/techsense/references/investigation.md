# Investigation Playbook

Use this for ambiguous bugs, unfamiliar systems, conflicting evidence, intermittent behavior, or analysis where the root cause is unknown.

## Hypothesis-driven exploration

1. Capture concrete observations separately from interpretation.
2. Keep only explanations distinguishable by evidence. For multi-service failures trace the same event across boundaries and find the first divergence from a working example.
3. For each hypothesis identify:
   - evidence that would support it;
   - evidence that would falsify it;
   - the cheapest discriminating check.
4. Run the highest-information check first.
5. Update beliefs from actual results and retire disproven assumptions.

Do not read an entire repository before forming hypotheses. Start with top-level structure, manifests/config, entry points, relevant call paths, and current Git state, then narrow.

## Information-value rule

Before a read/search/test ask: **what decision could this result change?**

Skip calls whose plausible outcomes would not affect the diagnosis, priority, or implementation direction.

A build/test during analysis is useful when it can establish baseline health, reproduce the symptom, discriminate hypotheses, or invalidate the current plan. Running every test suite because it exists is not investigation.

## Evidence quality

Prefer, in order:
- direct runtime reproduction;
- narrow traces/logs/state inspection;
- targeted tests;
- source inspection tied to a concrete path;
- speculation.

Source plausibility without a runtime path is not proof of a bug.

## Stopping rule

Stop when one explanation or design path is supported strongly enough to act and the important alternatives have been meaningfully rejected. Do not continue searching for novelty after the decision is already stable.

If evidence breaks the working model, re-ground rather than patching explanations around a favored hypothesis.

