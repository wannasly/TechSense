<img src="assets/cover.png" width="100%" alt="TechSense">

<p align="center"><a href="README.md">English</a> &nbsp;·&nbsp; <a href="README.ru.md">Русский</a> &nbsp;·&nbsp; <a href="README.de.md">Deutsch</a> &nbsp;·&nbsp; <b>Español</b> &nbsp;·&nbsp; <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">
  <a href="https://github.com/wannasly/TechSense/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/wannasly/TechSense?color=377ad7&label=TechSense"></a>
  <a href="https://github.com/wannasly/TechSense/actions/workflows/checks.yml"><img alt="CI" src="https://github.com/wannasly/TechSense/actions/workflows/checks.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-33435b"></a>
</p>

TechSense ayuda a los agentes de programación a reproducir un fallo y escribir una prueba que distinga una solución real de un acierto casual.

## Instalación

```sh
npx skills add wannasly/TechSense --skill techsense
```

[Descargar ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-1.2.0.zip) · [Ejemplos locales ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-examples-1.2.0.zip)

<details>
<summary>Instalación como complemento o a mano</summary>

Elige un método y reinicia el agente después de instalarlo.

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

Extrae el ZIP en la carpeta de habilidades. En Codex, la ruta final debe ser `~/.agents/skills/techsense/SKILL.md`.

Las instrucciones funcionan por sí solas. Las herramientas opcionales requieren Python 3.10+ y Git.

</details>

## Ejemplo

> $techsense Dos exportaciones coinciden. El archivo queda intacto, pero a veces falla una de las llamadas. Reproduce el fallo, corrígelo y comprueba ambas llamadas.

[Análisis del fallo](docs/race.md) · [Leer instrucciones](skills/techsense/SKILL.md) · [Cambios](CHANGELOG.md)
