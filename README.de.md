<img src="assets/cover.png" width="100%" alt="TechSense">

<p align="center"><a href="README.md">English</a> &nbsp;·&nbsp; <a href="README.ru.md">Русский</a> &nbsp;·&nbsp; <b>Deutsch</b> &nbsp;·&nbsp; <a href="README.es.md">Español</a> &nbsp;·&nbsp; <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">
  <a href="https://github.com/wannasly/TechSense/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/wannasly/TechSense?color=377ad7&label=TechSense"></a>
  <a href="https://github.com/wannasly/TechSense/actions/workflows/checks.yml"><img alt="CI" src="https://github.com/wannasly/TechSense/actions/workflows/checks.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-33435b"></a>
</p>

**TechSense ist ein Skill für Coding-Agenten.** Er hilft bei der Fehlersuche, der Wahl einer Lösung und der Frage, welcher Test eine scheinbar richtige Änderung entlarven würde.

Zwei Exporte schreiben dieselbe Datei. Sie lässt sich öffnen, obwohl ein Aufruf fehlgeschlagen ist. TechSense lenkt den Blick auf beide Aufrufe und die Bedingungen, unter denen der Fehler auftritt.

[Installation](#setup) · [Einsatz](#use) · [Beispiele](#examples) · [Benchmark](#benchmark) · [Aufbau](#architecture) · [Mitmachen](#participate)

<a name="setup"></a>

## Installation

```sh
npx skills add wannasly/TechSense --skill techsense
```

[Skill herunterladen ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-1.2.0.zip) · [Lokale Beispiele ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-examples-1.2.0.zip)

Codex und Claude Code unterstützen die Plugins unten. Für andere Agenten mit `SKILL.md` die CLI oder das ZIP verwenden.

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

<details>
<summary>Neu in 1.2</summary>

Der neue Leitfaden verbindet Fehlerfälle mit passenden Kontrollfällen. Dazu kommen Plugins, Installationshinweise in fünf Sprachen und Übungen als ZIP.

[TechSense 1.2.0](https://github.com/wannasly/TechSense/releases/tag/v1.2.0)

</details>

<a name="use"></a>

## Wie sich die Arbeit mit dem Agenten ändert

Bei einer lokalen Änderung reicht oft ein gezielter Test. Ein erneuter Versuch nach einer Zeitüberschreitung verlangt mehr Sorgfalt. Schon die erste Anfrage könnte Daten geschrieben haben.

| Aufgabe | Was der Agent prüft | Ergebnis |
| --- | --- | --- |
| Fehlersuche | Wo sich erfolgreiche und fehlerhafte Abläufe erstmals unterscheiden | Ein minimaler Fehlerfall mit passendem Kontrollfall |
| Architektur | Wer Daten liest und schreibt und welche Versionen kompatibel bleiben müssen | Eine begründete Empfehlung mit Grenzen |
| Implementierung | Lokale Änderungen, Schnittstellen und Fehlerpfade | Ein gezielter Patch mit Regressionstests |
| Priorisierung | Was Nutzer blockiert, wie oft und mit welchen Folgen | Ein begründeter erster Schritt |
| Übergabe | Welche Annahmen nach einer Pause noch stimmen | Ein aktueller Plan, der offene Änderungen berücksichtigt |

<a name="examples"></a>

## Im Projekt ausprobieren

Diese Beispiele verwenden Codex nach der Installation mit der Skills-CLI. In anderen Integrationen zuerst TechSense auswählen.

**Nebenläufigkeit**

> $techsense Zwei Exporte laufen gleichzeitig. Die Datei ist intakt, aber einer der Aufrufe schlägt manchmal fehl. Stelle den Fehler nach, behebe ihn und prüfe beide Aufrufe.

**Migration**

> $techsense Zwei Clients lesen gespeicherte Einstellungen. Ein neuer Filter kommt dazu. Vergleiche die Migrationswege und erkläre, wie du alte Profile testen würdest. Noch nichts ändern.

**Code-Review**

> $techsense Prüfe meine lokalen Änderungen. Zeige einen Fehler, den die Tests übersehen könnten, und eine minimale Eingabe dafür. Lass die Dateien unverändert.

### Ein kleiner Fehler zum Nachstellen

Ein Nutzer schaltet Benachrichtigungen aus. Der Server behält den alten Wert, weil die Aktualisierung false wie ein fehlendes Feld behandelt.

```python
previous = True
patch = {"alerts": False}
new = patch.get("alerts") or previous  # True → True  ✗

value = patch.get("alerts")
new = previous if value is None else value  # True → False  ✓
```

Nur null oder ein fehlendes Feld soll in dieser API den alten Wert erhalten. Ein guter Test prüft beide Seiten dieser Regel.

Öffne nach dem Entpacken den Ordner `examples` und verwende Python 3.11+. Der erste Lauf zeigt vier Abweichungen. Der zweite übernimmt alle vier Werte.

```sh
python settings.py
python settings.py --fixed
```

[Aufgabe ohne Lösung](docs/quickstart.md) · [Korrektur ansehen](examples/settings.py)

<a name="benchmark"></a>

## Intakte Datei, fehlgeschlagener Aufruf

In einem lokalen Windows-Test ersetzten zwei Threads dieselbe Datei. **Alle Dateien blieben intakt.** Eine reine Dateiprüfung hätte jeden Fehler übersehen.

![Intakte Datei, fehlgeschlagener Aufruf · 25/50, 21/50, 17/50, 23/50, 50/50](assets/writers.de.svg)

Jede Markierung steht für zwei Schreibvorgänge. Blau zeigt zwei Erfolge, ein korallfarbenes Kreuz einen Fehler. Rechts steht die Anzahl erfolgreicher Paare.

Die Lösung mit 1.1.1 wiederholte die Operation bei zwei Windows-Fehlercodes begrenzt oft. Dauerhafte Sperren bleiben möglich. Der Versuch vergleicht fünf Programme auf einem Rechner. **Version 1.2 war nicht Teil des Versuchs.**

[Versuchsaufbau](docs/race.md) · [Alle 250 Paare](docs/writer-pairs.csv) · [Beispielcode](docs/race.py)

<details>
<summary>Auswertung der 17 Agentenläufe</summary>

Vier Konfigurationen bearbeiteten drei Python-Projekte. Das erste Projekt wurde in neuen Sitzungen wiederholt. Ein letzter Lauf prüfte den Export mit 1.1.1.

| Codex · Python 3.11 | Buchungen | Einstellungen, Cache und JSON | TSV-Export |
| --- | ---: | ---: | ---: |
| Ohne Skill | 19/19 | 22/22 | 10/11 |
| Fable 2 | 19/19 | 22/22 | 10/11 |
| TechSense 1.0 | 19/19 | 22/22 | 10/11 |
| TechSense 1.1 | 19/19 | 22/22 | 10/11 |
| TechSense 1.1.1 | — | — | 11/11 |

Die vier Konfigurationen bestanden gleich viele Prüfungen. Jede Prüfung musste dreimal am selben Ergebnis gelingen. Mit 1.1.1 wurde nur der Export erneut geprüft. Für eine Rangliste ist die Stichprobe zu klein.

</details>

<a name="architecture"></a>

## Aufbau des Skills

Der Agent beginnt mit der Hauptdatei und liest passende Leitfäden bei Bedarf. Die Anleitungen sind auf Englisch. Der Agent antwortet in deiner Sprache.

- [`SKILL.md`](skills/techsense/SKILL.md) — Einstieg
- [`references/`](skills/techsense/references/) — Leitfäden (12)
- [`examples/`](skills/techsense/examples/) — Beispiele (4)
- [`scripts/`](skills/techsense/scripts/) — Git-Werkzeuge (2)
- [`evals/`](skills/techsense/evals/) — Testfälle

[Fehler reproduzieren](skills/techsense/references/reproduction.md) · [Architektur wählen](skills/techsense/references/architecture.md) · [Ergebnis prüfen](skills/techsense/references/test-design.md)

Die optionalen Python-Werkzeuge zeigen die Projektstruktur und mögliche Prüfungen oder vergleichen sichtbare Git-Änderungen mit dem Ausgangszustand. Der Vergleich erkennt weder Urheber noch ignorierte Dateien.

[Projektübersicht](skills/techsense/scripts/repo_snapshot.py) · [Grenzen](skills/techsense/references/scope.md) · [Sicherheit](SECURITY.md)

<a name="participate"></a>

## Mitmachen

Ein Test ist grün und der Fehler bleibt? Teile ein kleines Beispiel ohne vertrauliche Daten und beschreibe, was dem Test entgangen ist.

[Fall melden](https://github.com/wannasly/TechSense/issues/new?template=case.md) · [Mitwirken](CONTRIBUTING.md) · [Änderungen](CHANGELOG.md) · [MIT](LICENSE)
