# What would catch a plausible wrong fix?

| Request | Misleading success | Stronger check |
| --- | --- | --- |
| Fix duplicate notifications | One event sends once | Replay same ID concurrently, then send another ID and restart |
| Fix mobile menu | Screenshot of open menu | Open at narrow width, navigate, close with keyboard, check focus and scroll |
| Preserve user settings | New profile loads defaults | Upgrade a populated old profile twice and compare unrelated fields |
| Restore a service | Process is running | Check readiness and the requested route through the actual proxy |
| Speed up search | One warm query | Compare same dataset, result equality and latency distribution |
| Update dependency | Resolver succeeded | Exercise changed API and minimum supported runtime |

Distinguish a failed assertion from an unavailable prerequisite. If a failure predates the patch, establish that with evidence from a safe baseline before attributing it. Never reset a user's tree to obtain a comparison.
