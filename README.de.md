<img src="assets/cover.png" width="100%" alt="TechSense">

<p align="center"><a href="README.md">English</a> &nbsp;·&nbsp; <a href="README.ru.md">Русский</a> &nbsp;·&nbsp; <b>Deutsch</b> &nbsp;·&nbsp; <a href="README.es.md">Español</a> &nbsp;·&nbsp; <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">
  <a href="https://github.com/wannasly/TechSense/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/wannasly/TechSense?color=377ad7&label=TechSense"></a>
  <a href="https://github.com/wannasly/TechSense/actions/workflows/checks.yml"><img alt="CI" src="https://github.com/wannasly/TechSense/actions/workflows/checks.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-33435b"></a>
</p>

TechSense hilft Coding-Agenten, Fehler nachzustellen und mit einem Test zu prüfen, ob die Korrektur auch unter den entscheidenden Bedingungen greift.

## Installation

```sh
npx skills add wannasly/TechSense --skill techsense
```

[Skill herunterladen ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-1.2.0.zip) · [Lokale Beispiele ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-examples-1.2.0.zip)

<details>
<summary>Plugin oder manuelle Installation</summary>

Wähle eine Methode und starte den Agenten danach neu.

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

Entpacke das Skill-Archiv im Skills-Verzeichnis. Für Codex lautet der vollständige Pfad `~/.agents/skills/techsense/SKILL.md`.

Die Anleitung funktioniert eigenständig. Die optionalen Werkzeuge benötigen Python 3.10+ und Git.

</details>

## Beispiel

> $techsense Zwei Exporte laufen gleichzeitig. Die Datei ist intakt, aber einer der Aufrufe schlägt manchmal fehl. Stelle den Fehler nach, behebe ihn und prüfe beide Aufrufe.

[Fehleranalyse](docs/race.md) · [Skill lesen](skills/techsense/SKILL.md) · [Änderungen](CHANGELOG.md)
