<img src="assets/cover.png" width="100%" alt="TechSense — Debugging und Testdesign für Coding-Agenten">

<p align="center"><a href="README.md">English</a> &nbsp;·&nbsp; <a href="README.ru.md">Русский</a> &nbsp;·&nbsp; <b>Deutsch</b> &nbsp;·&nbsp; <a href="README.es.md">Español</a> &nbsp;·&nbsp; <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">
  <a href="https://github.com/wannasly/TechSense/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/wannasly/TechSense?color=377ad7&label=TechSense"></a>
  <a href="https://github.com/wannasly/TechSense/actions/workflows/checks.yml"><img alt="CI" src="https://github.com/wannasly/TechSense/actions/workflows/checks.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-33435b"></a>
  <img alt="25 Skill-Dateien" src="https://img.shields.io/badge/skill%20files-25-1d3254">
</p>

<p align="center"><b>Ein Open-Source-Skill, der Coding-Agenten hilft, echte Fehler zu reproduzieren,<br>plausible Fehlkorrekturen auszusortieren und aussagekräftige Regressionstests zu schreiben.</b></p>

<p align="center">
  <a href="#warum-techsense">Warum TechSense</a> · <a href="#benchmark">Benchmark</a> · <a href="#funktionsweise">Funktionsweise</a> · <a href="#architektur">Architektur</a> · <a href="#installation">Installation</a> · <a href="#ausprobieren">Ausprobieren</a>
</p>

---

## Warum TechSense

Moderne Coding-Agenten lösen Routineaufgaben bereits zuverlässig. Fehler rutschen meist bei der **Verifikation** durch: zwei Schreiber werden serialisiert, sodass kein Wettlauf auftritt, die finale Datei wird geprüft, während ein fehlgeschlagener Aufrufer ignoriert wird, `false` oder `""` wird als fehlend behandelt, oder Mocks spiegeln bloß die eigene Implementierung.

TechSense ersetzt starre Checklisten durch schlanke, entscheidungsgeleitete Leitfäden:

| Schwerpunkt | Wirkung in der Praxis |
| --- | --- |
| **Gepaarte Reproduktion** | Stellt dem kleinsten fehlschlagenden Fall einen nahen Kontrollfall gegenüber (`alerts: false` muss bleiben; ein ausgelassenes Feld muss den alten Wert behalten). |
| **Plausible Fehlkorrektur** | Baut Tests gegen einen realistischen Fehler, der den Happy Path bestehen würde — geprüft werden alle Aufrufer und beobachtbaren Nebeneffekte. |
| **Engineering Taste** | Bevorzugt einen klaren Zustandseigner statt Kopien, klassifiziert temporäre Fehler statt blind zu wiederholen und vermeidet unnötige Abstraktionen. |
| **Kontextsparsam & sicher** | Lädt nur den Leitfaden für die nächste Entscheidung. Bewahrt bestehende Änderungen per optionalem Git-Check und benennt ungeprüfte Grenzen ehrlich. |

Die Anweisungen sind auf Englisch verfasst; der Agent antwortet in der Sprache des Nutzers. Keine API-Keys, kein Netzwerk, keine Pflichtabhängigkeiten.

---

## Benchmark

In einem lokalen Windows-Experiment (**13 unabhängige Agentenläufe**, frischer Kontext je Projekt, Python 3.11.9) wurden identische isolierte Projekte **ohne Skill** und mit **TechSense 1.0 / 1.1 / 1.1.1** bearbeitet.

### Der Fehler, den alle ursprünglichen Lösungen übersahen

In Projekt C schrieben zwei Worker eine TSV-Datei an denselben Pfad. Jede erste Lösung nutzte eine eigene temporäre Datei und `os.replace`. Die Endkontrolle zeigte **50/50 intakte Dateien und null `.tmp`-Reste** — trotzdem scheiterte regelmäßig ein Aufrufer mit `PermissionError [WinError 5]`.

Der erste Test hielt beide Schreiber nacheinander an und erzwang eine Reihenfolge. Eine Barriere kurz vor `os.replace` und die Prüfung **beider** Rückgaben machten den Fehler sofort sichtbar. Mit den erweiterten Nebenläufigkeitsregeln in **1.1.1** ergänzte eine neue Lösung begrenzte Wiederholungen für Windows-Fehler 5 und 32 und erreichte **50/50** in dieser Serie.

<img src="assets/benchmark-results.png" width="100%" alt="Lokaler Windows-Benchmark: 50 parallele Schreibversuche und Erkennung von 7 injizierten Fehlern">

<details>
<summary>Alle 200 Paare</summary>

![Intakte Datei, fehlgeschlagener Aufruf · 25/50, 17/50, 23/50, 50/50](assets/writers.de.svg)

Jede Markierung steht für zwei Schreibvorgänge. Blau zeigt zwei Erfolge, ein korallfarbenes Kreuz einen Fehler. Rechts steht die Anzahl erfolgreicher Paare.

[CSV](docs/writer-pairs.csv) · [Python](docs/race.py)

</details>

### Gesamtübersicht

| Prüfung | Ohne Skill | TechSense 1.0 | TechSense 1.1 | TechSense 1.1.1 |
| --- | ---: | ---: | ---: | ---: |
| Projekt A · Abrechnung, SQLite, async (3 Läufe) | 19/19 | 19/19 | 19/19 | — |
| Projekt B · Caching, JSON, Einstellungen (3 Läufe) | 22/22 | 22/22 | 22/22 | — |
| Projekt C · Export & Dateien (3 Läufe) | 11, 11, 10/11 | 11, 10, 11/11 | 10, 10, 10/11 | **11, 11, 11/11** |
| Basis-Mutationen · Projekt A (Lauf 1 / Wh.) | 12/12 · 11/12 | 12/12 · 10/12 | 12/12 · 12/12 | — |
| Erweiterte Regressionen · Projekt A (Lauf 1 / Wh.) | 1/7 · 2/7 | 1/7 · 1/7 | **5/7 · 4/7\*** | — |
| Export-Mutationen · Projekt C | 11/11 | 11/11 | 11/11 | — |
| Paralleles Schreiben · `race2` (50 Paare, beide OK) | 25/50 | 17/50 | 23/50 | **50/50** |

> **Einordnung.** Alle Zahlen stammen von einem einzelnen Rechner und sind kein allgemeines Modell-Ranking. Eine frühere `race1`-Serie (vor 1.1.1) ergab 18, 13 und 22 von 50. `*` Ein Wiederholungslauf von TechSense 1.1 (`wrong_uid`) lief über 12 s und zählt als verpasst. Projekte A und B wurden mit 1.1.1 **nicht** erneut getestet. **TechSense 1.2.0** baut auf 1.1.1 auf (gepaarte Reproduktion, Plugins, fünf Sprachen, reproduzierbares Packaging) — die gesamte Benchmark-Matrix wurde für **1.2.0** noch **nicht** neu ausgeführt.

Details stehen in [docs/race.md](docs/race.md).

---

## Funktionsweise

Statt jede Änderung durch denselben Ablauf zu schicken, skaliert [SKILL.md](skills/techsense/SKILL.md) den Aufwand nach **Unsicherheit und Auswirkung**:

| Signal | Erster sinnvoller Schritt | Genug Beleg zum Abschluss |
| --- | --- | --- |
| Lokale, umkehrbare Änderung | Eigner und nächsten Aufrufer prüfen | Diff prüfen und betroffenes Verhalten testen |
| Sporadischer Fehler | Eine fehlschlagende Spur über Grenzen erfassen | Vorher reproduzieren, nachher wiederholen oder offene Grenze nennen |
| Gemeinsamer Vertrag | Schreiber, Leser und Altdaten verfolgen | Beide Seiten inkl. Kompatibilität prüfen |
| Persistenz / externe Effekte | Commit-Punkt, Retries und Recovery finden | Abbruch und Wiederherstellung auf Wegwerfzustand testen |
| Produktentscheidung | Blockierte Nutzeraktion identifizieren | Nach beobachtetem Nutzen priorisieren und Abwägung nennen |

Ein einzeiliger Retry nach einem Timeout kann eine Zahlung verdoppeln. Eine generierte Änderung in zwanzig Dateien braucht oft nur eine reproduzierbare Generierungsprüfung.

---

## Architektur

TechSense enthält **25 Quelldateien** unter [skills/techsense](skills/techsense/) (plus `LICENSE` im Release-Archiv).

```text
skills/techsense/
├── SKILL.md                          # Zentraler Router: Aufwand, Tools, Abschlusskriterien
├── agents/openai.yaml                # Anzeigedaten und Standard-Prompt für Codex
├── references/                       # 12 fokussierte Leitfäden — nur bei Bedarf geladen
│   ├── reproduction.md               #   Fehlerfall + naher Kontrollfall (neu in 1.2)
│   ├── test-design.md                #   Plausible Fehlkorrekturen & Nebenläufigkeit prüfen
│   ├── engineering-taste.md          #   Gegen Doppelzustand, blinde Retries, Schein-Abstraktionen
│   ├── investigation.md              #   Ursachenanalyse bei unklarem Fehlerbild
│   ├── architecture.md               #   Zustandseigner, Migrationen, Konflikte
│   ├── implementation.md             #   Minimale, idiomatische Änderungen
│   ├── product-judgment.md           #   Eine klare Priorität samt Umkehrbedingung
│   ├── orchestration.md              #   Parallele Arbeit, sofern erlaubt und sinnvoll
│   ├── continuity.md                 #   Lange Aufgaben ohne blinde Altdaten-Annahmen fortsetzen
│   ├── verification-recovery.md      #   Ehrliche Beweisgrenzen und Fehleranalyse
│   ├── acceptance.md                 #   Konkrete Abnahmebeispiele
│   └── scope.md                      #   Grenzen und Beispiele für scope.py
├── examples/                         # 4 durchgearbeitete Beispiele
│   ├── adaptive-implementation.md
│   ├── ambiguous-investigation.md
│   ├── architecture-decision.md
│   └── product-reframe.md
├── scripts/                          # 2 optionale Python-3.10+-Skripte (nur stdlib)
│   ├── repo_snapshot.py              #   Read-only-Überblick über Stack und Testbefehle
│   └── scope.py                      #   Vergleicht Git-Änderungen mit privater Baseline
└── evals/                            # 5 Dateien für Evaluation und Selbsttests
    ├── cases.md                      #   10 blinde Testfälle samt Abnahmekriterien
    ├── test_scope.py                 #   Automatisierte Regressionstests für scope.py
    ├── grade_prefs.py                #   Prüfskript für den Settings-Fehler
    └── fixture/                      #   prefs.py + README.md für den Blindversuch
```

### Optionale lokale Werkzeuge

Der Skill funktioniert auch ohne Python. Mit Python 3.10+ und Git stehen zusätzlich zwei Helfer bereit:

- **`repo_snapshot.py`** — liefert einen kompakten Read-only-Überblick über Stack und wahrscheinliche Testbefehle.
- **`scope.py`** — speichert vor Änderungen eine Baseline außerhalb des Repos und prüft danach, dass keine fremden oder vorbestehenden Nutzeränderungen berührt wurden (inkl. Umbenennungen und `.env`). Grenzen in [references/scope.md](skills/techsense/references/scope.md).

---

## Installation

```sh
npx skills add wannasly/TechSense --skill techsense
```

**Release-Downloads (v1.2.0):** [Skill-ZIP ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-1.2.0.zip) · [Lokale Beispiele ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-examples-1.2.0.zip) · [SHA-256-Prüfsummen ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/SHA256SUMS.txt)

<details>
<summary>Codex-Plugin, Claude-Code-Plugin und manuelle ZIP-Installation</summary>

Wähle eine Methode und starte den Agenten nach der Installation neu.

**Codex-Plugin**

```sh
codex plugin marketplace add wannasly/TechSense
codex plugin add techsense@techsense
```

**Claude-Code-Plugin**

```text
/plugin marketplace add wannasly/TechSense
/plugin install techsense@techsense
```

**ZIP manuell**

Entpacke `techsense-1.2.0.zip` in den Skills-Ordner deines Agenten. In Codex lautet der Zielpfad:

```text
~/.agents/skills/techsense/SKILL.md
```

Funktioniert mit allen Coding-Agenten, die `SKILL.md` unterstützen (Codex, Claude Code, Gemini, Antigravity usw.).

</details>

---

## Ausprobieren

[Fehler reproduzieren](skills/techsense/references/reproduction.md) · [Architektur wählen](skills/techsense/references/architecture.md) · [Ergebnis prüfen](skills/techsense/references/test-design.md)

### 1. Prompt im Agenten

> $techsense Zwei Exporte überschneiden sich manchmal. Die Datei wirkt intakt, aber ein Aufruf schlägt fehl. Reproduziere die Race Condition, behebe sie und prüfe beide Aufrufe.

> $techsense Wenn ich Benachrichtigungen abschalte und die Signatur leere, springen beide Werte zurück. Reproduziere es, behebe es und prüfe, was beim Weglassen eines Felds passiert.

**Migration**

> $techsense Zwei Clients lesen gespeicherte Einstellungen. Ein neuer Filter kommt dazu. Vergleiche die Migrationswege und erkläre, wie du alte Profile testen würdest. Noch nichts ändern.

**Code-Review**

> $techsense Prüfe meine lokalen Änderungen. Zeige einen Fehler, den die Tests übersehen könnten, und eine minimale Eingabe dafür. Lass die Dateien unverändert.

### 2. Zwei lokale Übungen (Python 3.11+, nur Standardbibliothek)

Entpacke [techsense-examples-1.2.0.zip](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-examples-1.2.0.zip) (oder baue aus dem Repo mit `python tools/build.py`) und starte:

```sh
python settings.py          # zeigt 4 verworfene Falsy-Werte (false, 0, "", [])
python settings.py --fixed  # behält explizite Werte; schützt fehlende & null
python race.py              # vergleicht retry=False und retry=True über 50 Paare
```

Für einen Blindtest kopiere nur `fixture/` in ein leeres Verzeichnis, gib den zweiten Prompt oben ein, kopiere danach `grade_prefs.py` dazu und starte `python -B -m unittest -v grade_prefs`. Siehe [docs/quickstart.md](docs/quickstart.md).

<details>
<summary>Ein kleiner Fehler zum Nachstellen</summary>

Ein Nutzer schaltet Benachrichtigungen aus. Der Server behält den alten Wert, weil die Aktualisierung false wie ein fehlendes Feld behandelt.

```python
previous = True
patch = {"alerts": False}
new = patch.get("alerts") or previous  # True → True  ✗

value = patch.get("alerts")
new = previous if value is None else value  # True → False  ✓
```

Nur null oder ein fehlendes Feld soll in dieser API den alten Wert erhalten. Ein guter Test prüft beide Seiten dieser Regel.

</details>

---

## Prüfung & Packaging

- **Reproduzierbare Builds:** `python tools/build.py` erzeugt beide Archive mit normalisierten Zeilenenden und `SHA256SUMS.txt`.
- **Plattformübergreifende CI:** [GitHub Actions](.github/workflows/checks.yml) prüft `test_scope.py`, Manifest-/Link-/Release-Tests (`tests/test_release.py`) und das Packaging auf **Ubuntu** und **Windows** (Python 3.11).
- **Lokal ausführen:**
  ```sh
  python skills/techsense/evals/test_scope.py -v
  python -m unittest discover -s tests -v
  ```

---

<p align="center">
  <a href="docs/quickstart.md">Schnellstart</a> · <a href="docs/race.md">Race-Analyse</a> · <a href="skills/techsense/evals/cases.md">Evaluationsfälle</a> · <a href="CHANGELOG.md">Changelog</a> · <a href="CONTRIBUTING.md">Mitwirken</a> · <a href="SECURITY.md">Sicherheit</a> · <a href="LICENSE">MIT-Lizenz</a>
</p>
