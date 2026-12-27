<img src="assets/cover.png" width="100%" alt="TechSense">

<p align="center"><b>English</b> &nbsp;·&nbsp; <a href="README.ru.md">Русский</a> &nbsp;·&nbsp; <a href="README.de.md">Deutsch</a> &nbsp;·&nbsp; <a href="README.es.md">Español</a> &nbsp;·&nbsp; <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">
  <a href="https://github.com/wannasly/TechSense/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/wannasly/TechSense?color=377ad7&label=TechSense"></a>
  <a href="https://github.com/wannasly/TechSense/actions/workflows/checks.yml"><img alt="CI" src="https://github.com/wannasly/TechSense/actions/workflows/checks.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-33435b"></a>
</p>

**TechSense is an engineering skill for coding agents.** It helps an agent decide where to look, what to change and which test would catch a convincing but wrong fix.

A file can be perfectly readable even when one of two exports fails. TechSense asks the agent to check what each caller saw, then repeat the operation under the conditions that triggered the bug.

[Install](#setup) · [Use cases](#use) · [Examples](#examples) · [Benchmark](#benchmark) · [Architecture](#architecture) · [Contribute](#participate)

<a name="setup"></a>

## Install

```sh
npx skills add wannasly/TechSense --skill techsense
```

[Download skill ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-1.2.0.zip) · [Local examples ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-examples-1.2.0.zip)

Codex and Claude Code support the plugin routes below. For another agent that reads `SKILL.md`, use the CLI if it lists your agent or install the ZIP manually.

<details>
<summary>Plugin installation and manual setup</summary>

Choose one method. Restart your agent after installation.

**Codex**

```sh
codex plugin marketplace add wannasly/TechSense
codex plugin add techsense@techsense
```

**Claude Code**

```text
/plugin marketplace add wannasly/TechSense
/plugin install techsense@techsense
```

**ZIP**

Extract the skill ZIP into your skills directory. For Codex, the final path is `~/.agents/skills/techsense/SKILL.md`.

The instructions work on their own. Optional tools use Python 3.10+ and Git.

</details>

<details>
<summary>What changed in 1.2</summary>

The new reproduction guide pairs a failing input with a control. This release also adds plugin manifests, five setup languages and a separate exercises ZIP.

[TechSense 1.2.0](https://github.com/wannasly/TechSense/releases/tag/v1.2.0)

</details>

<a name="use"></a>

## What changes in a coding session?

If the task is a local edit, the agent can inspect the caller and run a focused check. A one-line retry after a timeout deserves more scrutiny: the first request may already have written the data.

| When you ask for | The agent looks for | A useful result |
| --- | --- | --- |
| A root cause | The first difference between a working request and a failing one | A minimal reproduction and a nearby case that still works |
| An architecture decision | Who owns the data, who reads it and which older versions must work | One recommendation, its trade-off and what would change it |
| An implementation | Existing edits, public interfaces and failure paths | A focused patch with regression coverage |
| A product priority | Which user action is blocked, how often and at what cost | One first move, backed by evidence |
| A handoff | Which facts still hold after a pause or a change of plans | An updated starting point that preserves unfinished work |

<a name="examples"></a>

## Try it in your project

Use these prompts with the skills CLI installation in Codex. With other integrations, select TechSense in your agent and use the same request.

**Debug a race**

> $techsense Two exports sometimes collide. The file looks fine, but one caller fails. Reproduce the race, fix it and check both callers.

**Plan a migration**

> $techsense We need to save a new filter. Two clients read the old settings. Compare the options, recommend a migration and show how to test old profiles. No edits yet.

**Review a change**

> $techsense Review my pending diff. Find one realistic bug that could pass the current tests. Show the smallest input that would expose it. Leave my files untouched.

### A small bug you can run locally

A user turns notifications off. The server saves the old value because the update treats every falsy value as missing.

```python
previous = True
patch = {"alerts": False}
new = patch.get("alerts") or previous  # True → True  ✗

value = patch.get("alerts")
new = previous if value is None else value  # True → False  ✓
```

Only an omitted field or null means “leave it alone” in this API. A useful test checks both sides of that rule.

Unzip the examples package, open its `examples` directory and run these commands with Python 3.11+. The first run exposes four mismatches. The second keeps all four explicit values.

```sh
python settings.py
python settings.py --fixed
```

[Run the blind exercise](docs/quickstart.md) · [Inspect the fix](examples/settings.py)

<a name="benchmark"></a>

## One intact file, two different outcomes

In a local Windows experiment, two threads tried to replace the same file. **Every final file was intact.** A check on the file alone would have missed every failed call.

![One intact file, two different outcomes · 25/50, 21/50, 17/50, 23/50, 50/50](assets/writers.svg)

Each mark represents one pair of writers. A blue bar means both calls succeeded. A coral cross means one failed. The number on the right counts successful pairs.

The 1.1.1 solution retried two Windows errors a limited number of times. A persistent lock can still make it fail. These counts describe five generated programs on one machine. **Version 1.2 was not evaluated in this series.**

[Read the experiment](docs/race.md) · [Inspect all 250 pairs](docs/writer-pairs.csv) · [Run the smaller reproduction](docs/race.py)

<details>
<summary>How the 17 agent runs were scored</summary>

Four configurations tackled three Python projects. The first project was repeated in fresh sessions. A final run retested the export task with 1.1.1.

| Codex · Python 3.11 | Bookings | Settings, cache and JSON | TSV export |
| --- | ---: | ---: | ---: |
| No skill | 19/19 | 22/22 | 10/11 |
| Fable 2 | 19/19 | 22/22 | 10/11 |
| TechSense 1.0 | 19/19 | 22/22 | 10/11 |
| TechSense 1.1 | 19/19 | 22/22 | 10/11 |
| TechSense 1.1.1 | — | — | 11/11 |

All four initial configurations passed the same functional checks. Each check had to pass three times on the same solution. Only 1.1.1 was retested on the export task after the contention guidance changed. The sample is too small to rank models.

</details>

<a name="architecture"></a>

## Inside the skill

The agent starts with the entry file and opens a guide when it can change the next decision. The instructions are in English. Responses follow your language.

- [`SKILL.md`](skills/techsense/SKILL.md) — Entry point
- [`references/`](skills/techsense/references/) — Decision guides (12)
- [`examples/`](skills/techsense/examples/) — Worked examples (4)
- [`scripts/`](skills/techsense/scripts/) — Optional Git tools (2)
- [`evals/`](skills/techsense/evals/) — Evaluation cases

[Reproduce a bug](skills/techsense/references/reproduction.md) · [Choose a design](skills/techsense/references/architecture.md) · [Verify a result](skills/techsense/references/test-design.md)

The two Python helpers run on demand. One lists project clues and possible checks. The other compares Git-visible changes against a private baseline. It cannot identify authors or detect ignored files.

[Project snapshot](skills/techsense/scripts/repo_snapshot.py) · [Scope and limits](skills/techsense/references/scope.md) · [Security](SECURITY.md)

<a name="participate"></a>

## Contribute

Have a case where a test passed and the user still hit a bug? Share a small, sanitized reproduction and the observation the test missed.

[Open a case](https://github.com/wannasly/TechSense/issues/new?template=case.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [MIT](LICENSE)
