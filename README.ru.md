<img src="assets/cover.png" width="100%" alt="TechSense">

<p align="center"><a href="README.md">English</a> &nbsp;·&nbsp; <b>Русский</b> &nbsp;·&nbsp; <a href="README.de.md">Deutsch</a> &nbsp;·&nbsp; <a href="README.es.md">Español</a> &nbsp;·&nbsp; <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">
  <a href="https://github.com/wannasly/TechSense/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/wannasly/TechSense?color=377ad7&label=TechSense"></a>
  <a href="https://github.com/wannasly/TechSense/actions/workflows/checks.yml"><img alt="CI" src="https://github.com/wannasly/TechSense/actions/workflows/checks.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-33435b"></a>
</p>

TechSense помогает ИИ-агенту воспроизвести ошибку и написать тест, который отличит настоящее исправление от случайного успеха.

## Установка

```sh
npx skills add wannasly/TechSense --skill techsense
```

[Скачать скилл ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-1.2.0.zip) · [Локальные примеры ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-examples-1.2.0.zip)

<details>
<summary>Установка плагина и настройка вручную</summary>

Выбери один способ и перезапусти агента после установки.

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

Распакуй архив скилла в папку скиллов. В Codex итоговый путь к файлу должен быть таким `~/.agents/skills/techsense/SKILL.md`.

Инструкции работают сами по себе. Дополнительным инструментам нужны Python 3.10+ и Git.

</details>

## Пример запроса

> $techsense При одновременном экспорте файл выглядит целым, но один из двух вызовов иногда завершается ошибкой. Воспроизведи сбой, исправь его и проверь оба вызова.

[Разбор ошибки](docs/race.md) · [Инструкции скилла](skills/techsense/SKILL.md) · [История версий](CHANGELOG.md)
