# Product Judgment Playbook

Use this when the current decision is about **what should be built, why, for whom, in what scope, or with what UX behavior**.

## Start from the outcome

Separate the user's underlying need from the mechanism they proposed.

Ask internally:
- Who experiences the problem and in what workflow?
- What outcome should improve if we solve it?
- Is the request a problem statement or already a proposed solution?
- What existing behavior must remain intact?
- What is the smallest version that solves the core need without creating new friction?

Do not challenge literal requests for sport. Reframe only when an alternative materially improves usability, correctness, maintainability, or scope.

## Priority and scope

Prefer this ordering unless evidence changes it:
1. Broken core behavior, security/data-loss/reliability risks.
2. Problems blocking the primary user journey.
3. High-frequency friction with meaningful user impact.
4. Missing core capability.
5. Convenience and polish.

Do not mechanically score features. Compare the few dimensions that can actually change the decision: user impact, frequency, urgency, risk, effort, reversibility, and strategic fit.

## MVP discipline

A good first version:
- solves the actual job-to-be-done;
- introduces the fewest new concepts and controls;
- preserves a path to extend later;
- does not pre-build speculative flexibility.

When a manual control can be replaced by a reliable automatic behavior with lower cognitive cost, prefer the automatic behavior. Keep manual fallback only when users genuinely need control or recovery.

## Product/engineering bridge

Before implementation, translate the decision into observable behavior:
- entry point;
- happy path;
- empty/loading/error states;
- backwards compatibility;
- what the user can see or verify;
- what explicitly remains out of scope.

Then let architecture follow the product contract, not the other way around.
