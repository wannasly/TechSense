# Example — Adaptive Implementation

## BAD INSTINCT
Classify a task as small at the beginning and keep executing the original plan even after new cross-module state/migration requirements appear.

## WHY IT FAILS
Effort mode and topology are hypotheses about the work, not permanent labels.

## BETTER BEHAVIOR
Initial task: persist one UI filter. During grounding, discover persistence is centralized, schema versioning exists, and two consumers depend on the same state.

Reclassify the current decision from local UI edit to persistence contract change. Load architecture guidance, define the migration/contract centrally, then decide whether implementation still fits solo execution or now has separable workstreams. Update verification to include migration compatibility and both consumers.

## ADAPTATION PRINCIPLE
When evidence changes blast radius or ownership, re-ground and change the plan/topology instead of forcing the old classification.
