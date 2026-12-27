# Verification & Recovery Playbook

Use when deciding whether evidence is sufficient, when a result has high blast radius, for visual/runtime acceptance, or after failed commands/hypotheses.

## Match proof to claim

A focused regression can establish a boundary more precisely than a broad smoke test. A rendered view can establish layout while leaving persistence unknown. Name what a check actually observed. Independent review can challenge an inference but cannot replace missing runtime evidence. See [test design](test-design.md) for discriminating examples.

## Visual acceptance

For UI, CSS, layout, window lifecycle, animation, or rendering changes:
- build/typecheck success is necessary but not sufficient;
- render and inspect the actual behavior when feasible;
- check relevant states, not just the default screen;
- if visual execution is unavailable, say so and do not claim visual correctness.

## Recovery loop

When a command/test/approach fails:
1. Read the exact error/output.
2. Inspect current filesystem/process/state instead of repeating blindly.
3. Decide whether the failure invalidates the command, environment assumption, or underlying hypothesis.
4. Choose a targeted next check/fix.
5. Verify again from fresh evidence.

Do not rerun identical failing commands without a reason the conditions changed.

## Critical findings

For security, data corruption/loss, concurrency, or major rewrite recommendations, seek independent evidence, using a separate verifier only when available and authorized. Ask it to return one of: `CONFIRMED`, `REJECTED`, `INSUFFICIENT_EVIDENCE`, with concrete evidence.

