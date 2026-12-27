# Architecture Judgment Playbook

Use when the current decision changes ownership, interfaces, state, persistence, migrations, concurrency, or boundaries between subsystems.

## Existing architecture first

Understand the current pattern before introducing a new one. Prefer consistency with a working local convention unless that convention is the demonstrated source of the problem.

Architecture should make the important behavior easier to reason about, not merely add abstraction.

## High-leverage questions

- Who owns each piece of mutable state?
- Is there one authoritative source of truth?
- What are the stable contracts between components?
- Which invariants must hold across failures/restarts/concurrency?
- What is the blast radius if this contract changes?
- Can the change be introduced incrementally and reversibly?
- Which assumptions cross process, network, persistence, or privilege boundaries?

## Prefer

- explicit ownership;
- narrow interfaces;
- local reasoning;
- backwards-compatible migrations;
- reversible rollout paths;
- small coherent units;
- existing project conventions;
- one abstraction only when it serves multiple real consumers or isolates genuine complexity.

## Be suspicious of

- duplicated mutable state;
- hidden coupling;
- global state without clear ownership;
- cross-layer shortcuts;
- new generic frameworks for one use case;
- full rewrites when an incremental replacement can preserve working behavior;
- migrations without rollback/compatibility thinking;
- concurrency designs justified only by intuition.

## Choosing among designs

Compare viable candidates when the tradeoff affects the outcome. Choose a default based on the constraints that matter now: correctness, blast radius, reversibility, compatibility, complexity, and delivery cost.

State what future condition would make the runner-up preferable. This calibrates the decision without refusing to decide.

