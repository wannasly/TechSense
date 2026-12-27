<img src="assets/cover.png" width="100%" alt="TechSense — Debugging and test design for coding agents">

<p align="center"><b>English</b> &nbsp;·&nbsp; <a href="README.ru.md">Русский</a> &nbsp;·&nbsp; <a href="README.de.md">Deutsch</a> &nbsp;·&nbsp; <a href="README.es.md">Español</a> &nbsp;·&nbsp; <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">
  <a href="https://github.com/wannasly/TechSense/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/wannasly/TechSense?color=377ad7&label=TechSense"></a>
  <a href="https://github.com/wannasly/TechSense/actions/workflows/checks.yml"><img alt="CI" src="https://github.com/wannasly/TechSense/actions/workflows/checks.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-33435b"></a>
  <img alt="25 skill files" src="https://img.shields.io/badge/skill%20files-25-1d3254">
</p>

<p align="center"><b>An open-source engineering skill that helps coding agents reproduce real bugs,<br>reject plausible wrong fixes, and write tests that actually catch regressions.</b></p>

<p align="center">
  <a href="#why-techsense">Why TechSense</a> · <a href="#benchmark">Benchmark</a> · <a href="#how-it-works">How it works</a> · <a href="#architecture">Architecture</a> · <a href="#install">Install</a> · <a href="#try-it">Try it</a>
</p>

---

## Why TechSense

Modern coding agents already handle routine implementation well. Where they still slip is **verification**: pausing one writer so a race never fires, checking the final file while ignoring a failed caller, treating `false` or `""` as missing, or writing mocks that mirror their own code.

TechSense replaces rigid phase checklists with compact, decision-routed engineering guidance:

| Focus | What changes in practice |
| --- | --- |
| **Paired reproduction** | Pairs the smallest failing input with a nearby control case that must keep working (e.g., turning alerts `false` must stick; omitting `alerts` must keep the old value). |
| **Plausible wrong fix** | Designs tests against a realistic mistake that would still pass the happy path — checking caller outcomes and side effects, not just return values or final bytes. |
| **Engineering taste** | Prefers a single owner over mirrored state, classifies transient retries instead of retrying blindly, and skips abstractions that protect no real invariant. |
| **Context-light & safe** | Routes only the guide needed for the next decision. Preserves unrelated edits via an optional Git scope checker and flags unverified runtime boundaries honestly. |

The instructions are written in English and respond in the user's language. No API keys, no network calls, and no mandatory scripts — the Markdown skill works on its own.

---

## Benchmark

In a local Windows experiment (**13 independent agent runs** shown below, fresh context per project, Python 3.11.9), identical isolated projects were solved with **no skill** and with **TechSense 1.0 / 1.1 / 1.1.1**.

### The bug that slipped past every initial run

In Project C, two workers exported a TSV file to the same path. Every initial solution wrote to its own temp file and called `os.replace`. Checking the final directory showed **50/50 intact files and zero leftover `.tmp` files** — yet one caller routinely failed with `PermissionError [WinError 5]` during replacement.

The earlier check serialized the writers, guaranteeing an order. Placing a barrier near the replacement boundary and checking **both** callers immediately exposed the failure. After adding contention-focused guidance in **1.1.1**, a fresh solution added bounded retries for transient Windows errors 5 and 32 and passed **50/50** in that series.

<img src="assets/benchmark-results.png" width="100%" alt="Local Windows benchmark: 50-attempt concurrent file write outcomes and 7-bug regression detection across variants">

<details>
<summary>Inspect all 200 pairs</summary>

![One intact file, two different outcomes · 25/50, 17/50, 23/50, 50/50](assets/writers.svg)

Each mark represents one pair of writers. A blue bar means both calls succeeded. A coral cross means one failed. The number on the right counts successful pairs.

[CSV](docs/writer-pairs.csv) · [Python](docs/race.py)

</details>

### Full summary

| Evaluation | No skill | TechSense 1.0 | TechSense 1.1 | TechSense 1.1.1 |
| --- | ---: | ---: | ---: | ---: |
| Project A · billing, SQLite, async (3 runs) | 19/19 | 19/19 | 19/19 | — |
| Project B · caching, JSON, settings (3 runs) | 22/22 | 22/22 | 22/22 | — |
| Project C · export & file ops (3 runs) | 11, 11, 10/11 | 11, 10, 11/11 | 10, 10, 10/11 | **11, 11, 11/11** |
| Base mutations · Project A (Run 1 / Repeat) | 12/12 · 11/12 | 12/12 · 10/12 | 12/12 · 12/12 | — |
| Extended regressions · Project A (Run 1 / Repeat) | 1/7 · 2/7 | 1/7 · 1/7 | **5/7 · 4/7\*** | — |
| Export mutations · Project C | 11/11 | 11/11 | 11/11 | — |
| Concurrent write · `race2` (50 pairs, both OK) | 25/50 | 17/50 | 23/50 | **50/50** |

> **Scope & honesty note.** Every row is a single-machine observation, not a general model ranking. Earlier `race1` series (before 1.1.1 existed) gave 18, 13, and 22 of 50. `*` One TechSense 1.1 repeat check (`wrong_uid`) exceeded the 12 s timeout and is counted as missed. Projects A and B were **not** re-run on 1.1.1. **TechSense 1.2.0** builds on 1.1.1 with paired reproduction guidance, plugin installers, five-language docs, and deterministic packaging — the full benchmark matrix has **not** yet been re-run on 1.2.0.

Read the full walkthrough in [docs/race.md](docs/race.md).

---

## How it works

Instead of forcing every edit through the same workflow, [SKILL.md](skills/techsense/SKILL.md) scales effort by **uncertainty and consequence**:

| Signal | First useful move | Enough evidence to finish |
| --- | --- | --- |
| Local, reversible edit | Inspect owner and nearest caller | Review diff and check affected behavior |
| Intermittent failure | Capture one failing trace across boundaries | Reproduce before and replay after, or name the unobserved boundary |
| Shared contract | Trace writers, readers and old data | Exercise both sides, including compatibility |
| Persistent or external effects | Find commit point, retries and recovery path | Test interruption and recovery on disposable state |
| Product decision | Identify the blocked user action | Rank by observed impact and explain the tradeoff |

A one-line retry after a timeout can duplicate a payment. A generated change across twenty files may only need a reproducible build check. The model adjusts depth as evidence changes and opens only the reference file that affects its next decision.

---

## Architecture

TechSense ships **25 source files** inside [skills/techsense](skills/techsense/) (plus `LICENSE` in the release archive).

```text
skills/techsense/
├── SKILL.md                          # Core router: effort scaling, tools, finish bar
├── agents/openai.yaml                # Display metadata and default prompt for Codex
├── references/                       # 12 focused guides — loaded only when relevant
│   ├── reproduction.md               #   Pair a failing case with a nearby control (new in 1.2)
│   ├── test-design.md                #   Catch plausible wrong fixes & contention at boundaries
│   ├── engineering-taste.md          #   Avoid mirrored state, blind retries, fake abstractions
│   ├── investigation.md              #   Root-cause tracing when the cause is unknown
│   ├── architecture.md               #   Ownership, migrations, concurrency tradeoffs
│   ├── implementation.md             #   Minimal, idiomatic edits that preserve local style
│   ├── product-judgment.md           #   Pick one priority with reversal evidence
│   ├── orchestration.md              #   Optional parallel coordination when host allows
│   ├── continuity.md                 #   Resume long work without trusting stale notes
│   ├── verification-recovery.md      #   Honest proof boundaries and failed-check recovery
│   ├── acceptance.md                 #   Worked checks separating real fixes from lucky passes
│   └── scope.md                      #   Limits & usage of the Git scope helper
├── examples/                         # 4 short worked scenarios
│   ├── adaptive-implementation.md
│   ├── ambiguous-investigation.md
│   ├── architecture-decision.md
│   └── product-reframe.md
├── scripts/                          # 2 optional stdlib-only Python 3.10+ helpers
│   ├── repo_snapshot.py              #   Read-only stack & candidate test command discovery
│   └── scope.py                      #   Compare visible Git changes vs. a private baseline
└── evals/                            # 5 evaluation & self-test files
    ├── cases.md                      #   10 blind evaluation prompts + acceptance rules
    ├── test_scope.py                 #   Automated regression suite for scope.py
    ├── grade_prefs.py                #   Grader for the falsy-settings fixture
    └── fixture/                      #   prefs.py + README.md for a blind agent trial
```

### Optional local tools

The Markdown skill works without Python. When Python 3.10+ and Git are available:

- **`repo_snapshot.py`** — prints a compact read-only snapshot of an unfamiliar repository's stack and likely verification commands.
- **`scope.py`** — saves a baseline outside the repo before editing and checks afterward that only intended files changed, preserving pre-existing user edits (including handling renames and `.env` edge cases). See [references/scope.md](skills/techsense/references/scope.md) for limits.

---

## Install

```sh
npx skills add wannasly/TechSense --skill techsense
```

**Release downloads (v1.2.0):** [Skill ZIP ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-1.2.0.zip) · [Local examples ZIP ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-examples-1.2.0.zip) · [SHA-256 checksums ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/SHA256SUMS.txt)

<details>
<summary>Codex plugin, Claude Code plugin, and manual ZIP setup</summary>

Choose one method and restart your agent after installation.

**Codex plugin**

```sh
codex plugin marketplace add wannasly/TechSense
codex plugin add techsense@techsense
```

**Claude Code plugin**

```text
/plugin marketplace add wannasly/TechSense
/plugin install techsense@techsense
```

**Manual ZIP**

Extract `techsense-1.2.0.zip` into your agent's skills directory. For Codex, the final path is:

```text
~/.agents/skills/techsense/SKILL.md
```

Works with any coding agent that supports `SKILL.md` (Codex, Claude Code, Gemini, Antigravity, etc.).

</details>

---

## Try it

[Reproduce a bug](skills/techsense/references/reproduction.md) · [Choose a design](skills/techsense/references/architecture.md) · [Verify a result](skills/techsense/references/test-design.md)

### 1. Ask your agent

> $techsense Two exports sometimes collide. The file looks fine, but one caller fails. Reproduce the race, fix it and check both callers.

> $techsense When I turn notifications off and clear my signature, both settings revert. Reproduce it, fix it and check what happens when I omit a field.

**Plan a migration**

> $techsense We need to save a new filter. Two clients read the old settings. Compare the options, recommend a migration and show how to test old profiles. No edits yet.

**Review a change**

> $techsense Review my pending diff. Find one realistic bug that could pass the current tests. Show the smallest input that would expose it. Leave my files untouched.

### 2. Run the two local exercises (Python 3.11+, stdlib only)

Extract [techsense-examples-1.2.0.zip](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-examples-1.2.0.zip) (or build from source with `python tools/build.py`) and run:

```sh
python settings.py          # exposes 4 discarded falsy values (false, 0, "", [])
python settings.py --fixed  # keeps explicit values; preserves missing & null
python race.py              # compares retry=False vs retry=True across 50 pairs
```

For a blind agent trial, copy only `fixture/` into a fresh directory, run the settings prompt above, then copy `grade_prefs.py` in and run `python -B -m unittest -v grade_prefs`. See [docs/quickstart.md](docs/quickstart.md).

<details>
<summary>A small bug you can run locally</summary>

A user turns notifications off. The server saves the old value because the update treats every falsy value as missing.

```python
previous = True
patch = {"alerts": False}
new = patch.get("alerts") or previous  # True → True  ✗

value = patch.get("alerts")
new = previous if value is None else value  # True → False  ✓
```

Only an omitted field or null means “leave it alone” in this API. A useful test checks both sides of that rule.

</details>

---

## Verification & Packaging

- **Deterministic builds:** `python tools/build.py` creates both release ZIPs with normalized line endings and `SHA256SUMS.txt`.
- **Cross-platform CI:** [GitHub Actions](.github/workflows/checks.yml) runs `test_scope.py`, release/manifest/link tests (`tests/test_release.py`), and archive builds on both **Ubuntu** and **Windows** (Python 3.11).
- **Local verification:**
  ```sh
  python skills/techsense/evals/test_scope.py -v
  python -m unittest discover -s tests -v
  ```

---

<p align="center">
  <a href="docs/quickstart.md">Quickstart</a> · <a href="docs/race.md">Race field notes</a> · <a href="skills/techsense/evals/cases.md">Evaluation cases</a> · <a href="CHANGELOG.md">Changelog</a> · <a href="CONTRIBUTING.md">Contributing</a> · <a href="SECURITY.md">Security</a> · <a href="LICENSE">MIT License</a>
</p>
