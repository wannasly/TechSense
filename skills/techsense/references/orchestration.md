# Adaptive Orchestration Playbook

Use when multiple agents may improve a non-trivial task or when topology/ownership is the current decision.

## Choose topology by work shape

**Solo** — one coherent workstream; coordination would cost more than it saves.

**Scout** — one researcher maps an unfamiliar area, then the main agent decides/implements.

**Competing hypotheses** — independent researchers investigate different explanations or one attempts to disprove another.

**Parallel implementation** — shared contracts are frozen first; workers own substantially non-overlapping files/workstreams; integration follows.

**Red-team verification** — a fresh verifier tries to break a high-impact finding or implementation.

Do not use a swarm merely because a task sounds large.

## Positive-value delegation

Delegation is strongly justified when all or most are true:
- at least two substantial workstreams exist;
- shared contracts can be defined centrally;
- ownership can be partitioned with little overlap;
- each workstream has meaningful implementation or investigation value;
- parallelism preserves main-agent attention or materially reduces elapsed work.

If boundaries overlap heavily or the task is dominated by one architectural decision, keep it centralized.

## Worker contract

A delegated implementation prompt should contain:
- GOAL;
- OWNED FILES / symbols;
- READ-ONLY CONTEXT;
- SHARED/FROZEN CONTRACTS;
- OUT OF SCOPE;
- DEFINITION OF DONE;
- VALIDATION command/behavior;
- concise expected return: changed files, result, tests, unresolved concerns.

Workers must not silently alter frozen interfaces. Route defects back to the responsible existing worker rather than spawning replacements.

## Budget

Respect host permissions and capacity. If parallel work is unavailable or coordination dominates, work directly. When a contract changes, pause dependent edits, communicate the delta and recheck integration.

Main-agent attention stays on intent, architecture, contracts, adjudication, integration, and evidence sufficiency.

