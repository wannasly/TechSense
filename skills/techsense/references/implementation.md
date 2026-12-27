# Implementation Playbook

Use when the current decision is practical code execution: how to modify the project cleanly, safely, and with minimal regression risk.

## Before editing

- Read repository-local instructions and `git status` when present.
- Identify the smallest set of files/symbols that own the behavior.
- Inspect surrounding naming, error handling, tests, and patterns.
- Define observable acceptance criteria before broad edits.

## Coding discipline

Prefer the smallest coherent implementation that satisfies the real requirement.

- Match existing style and architecture.
- Preserve public behavior unless change is intentional.
- Avoid "while I'm here" refactors.
- Avoid new dependencies unless they materially simplify or de-risk the solution.
- Keep error behavior explicit at external boundaries.
- Validate external/user input at the appropriate boundary.
- Keep platform-specific code isolated when practical.

Do not over-generalize for hypothetical future needs.

## Tests and verification

For behavior changes, add or update the narrowest useful test when feasible. A good test proves user-visible or contract-visible behavior, not implementation trivia.

Run targeted verification first. Expand to broader build/test/lint only when integration risk justifies it.

For UI changes, compilation is not acceptance. Inspect the rendered behavior when tooling/environment permits it.

## Scope control

Before completion, inspect the actual diff. Every modified file should have a reason tied to the task. If the diff expands unexpectedly, understand why before proceeding.

`scripts/scope.py` can help identify paths outside an intended scope, but it does not replace reading the diff.


## One behavior at a time

For a regression, capture the failing public call first when feasible. Confirm it fails for the reported reason. Change the owner, rerun the same case, then cover the nearest behavior that must stay unchanged. A useful test survives replacing the implementation.

Example: a patch API preserves missing fields but must accept false and zero. Exercise both cases through the update operation. An assertion that the code called a particular dictionary method would pass without proving the saved result.
