<img src="assets/cover.png" width="100%" alt="TechSense">

<p align="center"><b>English</b> &nbsp;·&nbsp; <a href="README.ru.md">Русский</a> &nbsp;·&nbsp; <a href="README.de.md">Deutsch</a> &nbsp;·&nbsp; <a href="README.es.md">Español</a> &nbsp;·&nbsp; <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">
  <a href="https://github.com/wannasly/TechSense/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/wannasly/TechSense?color=377ad7&label=TechSense"></a>
  <a href="https://github.com/wannasly/TechSense/actions/workflows/checks.yml"><img alt="CI" src="https://github.com/wannasly/TechSense/actions/workflows/checks.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-33435b"></a>
</p>

TechSense helps coding agents reproduce a bug and write a test that can tell a real fix from a lucky pass.

## Install

```sh
npx skills add wannasly/TechSense --skill techsense
```

[Download skill ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-1.2.0.zip) · [Local examples ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-examples-1.2.0.zip)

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

## Try it

> $techsense Two exports sometimes collide. The file looks fine, but one caller fails. Reproduce the race, fix it and check both callers.

[Field notes](docs/race.md) · [Read the skill](skills/techsense/SKILL.md) · [Changelog](CHANGELOG.md)
