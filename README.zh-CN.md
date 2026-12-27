<img src="assets/cover.png" width="100%" alt="TechSense">

<p align="center"><a href="README.md">English</a> &nbsp;·&nbsp; <a href="README.ru.md">Русский</a> &nbsp;·&nbsp; <a href="README.de.md">Deutsch</a> &nbsp;·&nbsp; <a href="README.es.md">Español</a> &nbsp;·&nbsp; <b>简体中文</b></p>

<p align="center">
  <a href="https://github.com/wannasly/TechSense/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/wannasly/TechSense?color=377ad7&label=TechSense"></a>
  <a href="https://github.com/wannasly/TechSense/actions/workflows/checks.yml"><img alt="CI" src="https://github.com/wannasly/TechSense/actions/workflows/checks.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-33435b"></a>
</p>

TechSense 帮助编程智能体复现错误，并编写能区分真正修复与偶然通过的回归测试。

## 安装

```sh
npx skills add wannasly/TechSense --skill techsense
```

[下载技能 ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-1.2.0.zip) · [本地示例 ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-examples-1.2.0.zip)

<details>
<summary>插件安装与手动安装</summary>

选择一种方式，安装后重启智能体。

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

将技能压缩包解压到技能目录。对于 Codex，最终文件路径应为 `~/.agents/skills/techsense/SKILL.md`.

使用说明本身没有依赖。可选工具需要 Python 3.10+ 和 Git。

</details>

## 示例

> $techsense 两个导出任务同时运行时，文件看起来完好，但有时其中一个调用会失败。请复现并修复这个问题，然后分别验证两个调用的结果。

[问题分析](docs/race.md) · [查看技能说明](skills/techsense/SKILL.md) · [更新日志](CHANGELOG.md)
