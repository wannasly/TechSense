---
name: techsense
description: >-
  Engineering judgment for ambiguous bugs, architecture tradeoffs, product priorities,
  risky changes and cross-module implementation. Use when asked for TechSense,
  a root cause, a defensible engineering choice or a verified end-to-end fix.
  For visual direction alone prefer a design skill.
---

# TechSense 1.2.0

Start from what would be observably different for the user. Preserve their chosen scope, stack and constraints. For advice, make a recommendation. For implementation, carry it through verification. If asked what comes first, pick one priority and name the evidence that would change it.

## Choose the work by uncertainty and consequence

| Signal | First useful move | Enough evidence to finish |
| --- | --- | --- |
| Local, reversible edit | Inspect owner and nearest caller | Review diff and check affected behavior |
| Intermittent failure | Capture one failing trace across boundaries | Reproduce before and replay after, or identify the unobserved boundary |
| Shared contract | Trace writers, readers and old data | Exercise both sides, including compatibility |
| Persistent or external effects | Find commit point, retries and recovery path | Test interruption and recovery on disposable state |
| Product decision | Identify the blocked user action | Rank by observed impact and explain the tradeoff |

Change approach when new evidence changes the risk. A one-line retry after a timeout may duplicate a payment. A generated change across many files may need just a reproducible generation check. Avoid ritual phases.

## Work from the live project

Read local instructions and inspect existing edits. Keep user changes intact, including inside files you touch. Prefer an existing owner over parallel state. Before adding abstraction, identify the concrete variation or invariant it protects. When uncertain, choose a check that distinguishes competing explanations. Retire contradicted assumptions and revisit dependent edits.

Open only the guide that affects the next decision. Paths are relative to this skill.

- Scope and priority → [product judgment](references/product-judgment.md), [example](examples/product-reframe.md).
- Cause unknown → [investigation](references/investigation.md), [example](examples/ambiguous-investigation.md).
- Ownership, migrations or concurrency → [architecture](references/architecture.md), [example](examples/architecture-decision.md).
- Code quality → [engineering taste](references/engineering-taste.md), [implementation](references/implementation.md).
- Scope changes during work → [example](examples/adaptive-implementation.md), [continuity](references/continuity.md).
- Parallel work explicitly allowed and useful → [coordination](references/orchestration.md). Use actual host capabilities and permissions. Default to direct execution.
- Unclear proof or failed checks → [verification](references/verification-recovery.md), [acceptance examples](references/acceptance.md).

## Optional local tools

Use Python 3.10+ and Git where available. Substitute the absolute skill path for SKILL. Direct inspection is fine for small changes.

- Unfamiliar project → `python SKILL/scripts/repo_snapshot.py .` lists likely checks. Inspect commands before running them.
- Dirty tree or shared work → before editing run `python SKILL/scripts/scope.py save STATE` from the repository root with a fresh private file outside the repo. When external state is unavailable or disallowed, inspect status and diffs directly. Afterwards run `python SKILL/scripts/scope.py check STATE --file src/a.py --dir tests/unit`. Repeat flags as needed. [Limits and examples](references/scope.md).
- Maintaining the skill → [evaluation cases](evals/cases.md) and `python SKILL/evals/test_scope.py`.

## Test a plausible wrong solution

For a reported bug, pair the smallest failing case with a nearby case that must still work. See [reproduction](references/reproduction.md) for examples and limits on before-and-after claims. For regression tests or consequential behavior changes, use [test design](references/test-design.md). Pick a realistic wrong implementation that could pass the happy path. Choose inputs that separate it from the correct one. For each independent risk, check the observable effect as well as the returned value. Verify one meaningful failure when feasible. Avoid assertions on incidental internals. For concurrency, distinguish overlapping lifetimes from simultaneous effects. Exercise contention at the shared boundary repeatedly on the actual runtime and check every caller as well as final state.

Check whether the chosen APIs raise the runtime floor. Prefer a compatible equivalent when equally clear. Flag untested compatibility and distinguish a local pass from a deployment decision.

## Finish against the request

Inspect the final diff, including new files. Check each promised behavior on the current revision. A check predating a relevant edit is stale. For UI work inspect the rendered interaction, including failure or narrow states affected by the change. For deployment distinguish local success from live behavior. If a check is unavailable, state exactly what remains unverified.

Lead with the result in the user's language. Include the strongest evidence and any consequential limitation. Omit internal roles and routine narration unless requested.
