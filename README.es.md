<img src="assets/cover.png" width="100%" alt="TechSense — Depuración y diseño de pruebas para agentes de código">

<p align="center"><a href="README.md">English</a> &nbsp;·&nbsp; <a href="README.ru.md">Русский</a> &nbsp;·&nbsp; <a href="README.de.md">Deutsch</a> &nbsp;·&nbsp; <b>Español</b> &nbsp;·&nbsp; <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">
  <a href="https://github.com/wannasly/TechSense/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/wannasly/TechSense?color=377ad7&label=TechSense"></a>
  <a href="https://github.com/wannasly/TechSense/actions/workflows/checks.yml"><img alt="CI" src="https://github.com/wannasly/TechSense/actions/workflows/checks.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-33435b"></a>
  <img alt="25 archivos" src="https://img.shields.io/badge/skill%20files-25-1d3254">
</p>

<p align="center"><b>Una skill de código abierto que ayuda a los agentes de programación a reproducir errores reales,<br>descartar soluciones engañosas y escribir pruebas que detectan regresiones.</b></p>

<p align="center">
  <a href="#por-qué-techsense">Por qué TechSense</a> · <a href="#benchmark">Benchmark</a> · <a href="#cómo-funciona">Cómo funciona</a> · <a href="#arquitectura">Arquitectura</a> · <a href="#instalación">Instalación</a> · <a href="#pruébalo">Pruébalo</a>
</p>

---

## Por qué TechSense

Los agentes actuales ya resuelven bien la implementación cotidiana. Donde suelen fallar es en la **verificación**: serializan dos escritores para que la condición de carrera no ocurra, comprueban el archivo final ignorando al llamador que falló, tratan `false` o `""` como valores ausentes o escriben mocks que solo replican su propio código.

TechSense sustituye las listas rígidas de pasos por guías breves enrutadas según la decisión actual:

| Enfoque | Qué cambia en la práctica |
| --- | --- |
| **Reproducción en pareja** | Empareja el caso mínimo que falla con un control cercano que debe seguir funcionando (poner alertas en `false` debe persistir; omitir el campo debe conservar el valor anterior). |
| **Error plausible** | Diseña pruebas frente a un fallo realista que pasaría el camino feliz, verificando todos los llamadores y efectos observables. |
| **Criterio de ingeniería** | Prefiere un único dueño del estado, clasifica errores transitorios en lugar de reintentar a ciegas y evita abstracciones innecesarias. |
| **Contexto ligero y seguro** | Carga solo la guía necesaria. Protege cambios previos mediante un verificador opcional de Git y declara honestamente lo que no se pudo comprobar. |

Las instrucciones están en inglés y el agente responde en el idioma del usuario. Sin claves API, sin red y sin scripts obligatorios.

---

## Benchmark

En un experimento local en Windows (**13 ejecuciones independientes**, contexto limpio por proyecto, Python 3.11.9), los mismos proyectos aislados se resolvieron **sin skill** y con **TechSense 1.0 / 1.1 / 1.1.1**.

### El error que se escapó en todas las soluciones iniciales

En el proyecto C, dos workers exportaban un archivo TSV a la misma ruta. Todas las soluciones iniciales escribían en un archivo temporal propio y llamaban a `os.replace`. La comprobación final mostraba **50/50 archivos intactos y cero temporales residuales**, pero uno de los llamadores fallaba con `PermissionError [WinError 5]`.

La prueba inicial ejecutaba los escritores uno tras otro, garantizando un orden. Añadir una barrera cerca de `os.replace` y verificar **ambos** resultados destapó el fallo de inmediato. Tras reforzar las reglas de concurrencia en **1.1.1**, una nueva solución añadió reintentos limitados para los errores 5 y 32 de Windows y obtuvo **50/50** en esa serie.

<img src="assets/benchmark-results.png" width="100%" alt="Benchmark local en Windows: 50 intentos de escritura concurrente y detección de 7 errores inyectados">

<details>
<summary>Los 200 pares</summary>

![Un archivo intacto y una llamada fallida · 25/50, 17/50, 23/50, 50/50](assets/writers.es.svg)

Cada marca representa dos escrituras. La barra azul indica dos éxitos y la cruz coral indica un fallo. A la derecha aparece el total de pares exitosos.

[CSV](docs/writer-pairs.csv) · [Python](docs/race.py)

</details>

### Resumen completo

| Evaluación | Sin skill | TechSense 1.0 | TechSense 1.1 | TechSense 1.1.1 |
| --- | ---: | ---: | ---: | ---: |
| Proyecto A · facturación, SQLite, async (3 runs) | 19/19 | 19/19 | 19/19 | — |
| Proyecto B · caché, JSON, ajustes (3 runs) | 22/22 | 22/22 | 22/22 | — |
| Proyecto C · exportación y archivos (3 runs) | 11, 11, 10/11 | 11, 10, 11/11 | 10, 10, 10/11 | **11, 11, 11/11** |
| Mutaciones base · Proyecto A (Run 1 / Rep.) | 12/12 · 11/12 | 12/12 · 10/12 | 12/12 · 12/12 | — |
| Regresiones extendidas · Proyecto A (Run 1 / Rep.) | 1/7 · 2/7 | 1/7 · 1/7 | **5/7 · 4/7\*** | — |
| Mutaciones de exportación · Proyecto C | 11/11 | 11/11 | 11/11 | — |
| Escritura concurrente · `race2` (50 pares, ambos OK) | 25/50 | 17/50 | 23/50 | **50/50** |

> **Alcance y honestidad.** Son observaciones en una sola máquina, no un ranking general de modelos. Una serie previa `race1` (antes de 1.1.1) dio 18, 13 y 22 de 50. `*` Una repetición de TechSense 1.1 (`wrong_uid`) superó los 12 s y cuenta como fallo. Los proyectos A y B **no** se repitieron en 1.1.1. **TechSense 1.2.0** parte de 1.1.1 (guía de reproducción en pareja, plugins, documentación en 5 idiomas y empaquetado determinista) y aún **no** ha vuelto a ejecutar toda la matriz de benchmark.

Consulta el análisis completo en [docs/race.md](docs/race.md).

---

## Cómo funciona

En lugar de aplicar el mismo proceso rígido a cualquier tarea, [SKILL.md](skills/techsense/SKILL.md) ajusta el esfuerzo según **incertidumbre e impacto**:

| Señal | Primer paso útil | Evidencia suficiente para cerrar |
| --- | --- | --- |
| Cambio local reversible | Revisar dueño y llamador más cercano | Inspeccionar diff y comprobar el comportamiento afectado |
| Fallo intermitente | Capturar una traza fallida entre fronteras | Reproducir antes y repetir después, o indicar la frontera no observada |
| Contrato compartido | Trazar escritores, lectores y datos antiguos | Probar ambos lados, incluida compatibilidad |
| Efectos persistentes / externos | Localizar commit, reintentos y recuperación | Probar interrupción y recuperación en estado desechable |
| Decisión de producto | Identificar la acción bloqueada | Priorizar por impacto observado y explicar el intercambio |

Un reintento de una línea tras un timeout puede duplicar un pago. Un cambio generado en veinte archivos quizá solo requiera una verificación reproducible de compilación.

---

## Arquitectura

TechSense incluye **25 archivos fuente** en [skills/techsense](skills/techsense/) (más `LICENSE` en el archivo ZIP).

```text
skills/techsense/
├── SKILL.md                          # Enrutador principal: esfuerzo, herramientas, cierre
├── agents/openai.yaml                # Metadatos y prompt por defecto para Codex
├── references/                       # 12 guías breves — se cargan solo si aplican
│   ├── reproduction.md               #   Caso que falla + caso de control (nuevo en 1.2)
│   ├── test-design.md                #   Detectar errores plausibles y contención real
│   ├── engineering-taste.md          #   Evitar estado duplicado, reintentos ciegos y sobreingeniería
│   ├── investigation.md              #   Análisis de causa raíz cuando el origen es incierto
│   ├── architecture.md               #   Propiedad del estado, migraciones y concurrencia
│   ├── implementation.md             #   Cambios mínimos acordes al estilo local
│   ├── product-judgment.md           #   Una prioridad clara con condición de reversión
│   ├── orchestration.md              #   Coordinación paralela cuando el entorno lo permite
│   ├── continuity.md                 #   Retomar tareas largas sin confiar en notas obsoletas
│   ├── verification-recovery.md      #   Límites honestos de prueba y recuperación
│   ├── acceptance.md                 #   Ejemplos concretos de verificación
│   └── scope.md                      #   Límites y uso del helper scope.py
├── examples/                         # 4 escenarios resueltos
│   ├── adaptive-implementation.md
│   ├── ambiguous-investigation.md
│   ├── architecture-decision.md
│   └── product-reframe.md
├── scripts/                          # 2 scripts opcionales (Python 3.10+, solo stdlib)
│   ├── repo_snapshot.py              #   Instantánea de solo lectura del stack y pruebas
│   └── scope.py                      #   Compara cambios de Git frente a una línea base privada
└── evals/                            # 5 archivos de evaluación y pruebas internas
    ├── cases.md                      #   10 casos de evaluación ciega y criterios
    ├── test_scope.py                 #   Pruebas automáticas de regresión para scope.py
    ├── grade_prefs.py                #   Evaluador del ejercicio de ajustes
    └── fixture/                      #   prefs.py + README.md para prueba ciega
```

### Herramientas locales opcionales

La skill funciona sin Python. Si tienes Python 3.10+ y Git:

- **`repo_snapshot.py`** — muestra un resumen compacto de solo lectura del repositorio y posibles comandos de prueba.
- **`scope.py`** — guarda una línea base fuera del repositorio antes de editar y verifica después que no se hayan alterado cambios previos del usuario (incluidos renombramientos y `.env`). Límites en [references/scope.md](skills/techsense/references/scope.md).

---

## Instalación

```sh
npx skills add wannasly/TechSense --skill techsense
```

**Descargas del release (v1.2.0):** [ZIP de la skill ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-1.2.0.zip) · [Ejemplos locales ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-examples-1.2.0.zip) · [Sumas SHA-256 ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/SHA256SUMS.txt)

<details>
<summary>Plugin de Codex, plugin de Claude Code e instalación manual por ZIP</summary>

Elige un método y reinicia el agente después de instalar.

**Plugin de Codex**

```sh
codex plugin marketplace add wannasly/TechSense
codex plugin add techsense@techsense
```

**Plugin de Claude Code**

```text
/plugin marketplace add wannasly/TechSense
/plugin install techsense@techsense
```

**ZIP manual**

Extrae `techsense-1.2.0.zip` en la carpeta de skills de tu agente. En Codex la ruta final es:

```text
~/.agents/skills/techsense/SKILL.md
```

Compatible con cualquier agente de código que admita `SKILL.md` (Codex, Claude Code, Gemini, Antigravity, etc.).

</details>

---

## Pruébalo

[Reproducir un fallo](skills/techsense/references/reproduction.md) · [Elegir un diseño](skills/techsense/references/architecture.md) · [Verificar el resultado](skills/techsense/references/test-design.md)

### 1. Pregunta a tu agente

> $techsense Dos exportaciones a veces chocan. El archivo se ve bien, pero una llamada falla. Reproduce la carrera, corrígela y comprueba ambas llamadas.

> $techsense Cuando desactivo las notificaciones y borro mi firma, ambos ajustes vuelven atrás. Reprodúcelo, corrígelo y comprueba qué pasa si omito un campo.

**Migración**

> $techsense Dos clientes leen las preferencias antiguas. Necesitamos guardar un nuevo filtro. Compara opciones, recomienda una migración y explica cómo probar perfiles antiguos. No modifiques nada todavía.

**Revisión de código**

> $techsense Revisa mis cambios pendientes. Busca un fallo que pasaría las pruebas actuales y muestra la entrada mínima para reproducirlo. No edites los archivos.

### 2. Ejecuta los dos ejercicios locales (Python 3.11+, solo librería estándar)

Extrae [techsense-examples-1.2.0.zip](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-examples-1.2.0.zip) (o compila desde el código con `python tools/build.py`) y ejecuta:

```sh
python settings.py          # expone 4 valores falsy descartados (false, 0, "", [])
python settings.py --fixed  # conserva valores explícitos; respeta ausentes y null
python race.py              # compara retry=False y retry=True en 50 pares
```

Para una prueba ciega, copia solo `fixture/` en una carpeta nueva, usa el segundo prompt anterior, luego copia `grade_prefs.py` y ejecuta `python -B -m unittest -v grade_prefs`. Consulta [docs/quickstart.md](docs/quickstart.md).

<details>
<summary>Un fallo que puedes reproducir</summary>

Al desactivar las notificaciones, el servidor conserva el valor anterior porque confunde false con un campo ausente.

```python
previous = True
patch = {"alerts": False}
new = patch.get("alerts") or previous  # True → True  ✗

value = patch.get("alerts")
new = previous if value is None else value  # True → False  ✓
```

En esta API solo null o un campo omitido deben conservar el valor anterior. Conviene comprobar ambos lados de la regla.

</details>

---

## Verificación y empaquetado

- **Compilación determinista:** `python tools/build.py` genera ambos ZIP con saltos de línea normalizados y `SHA256SUMS.txt`.
- **CI multiplataforma:** [GitHub Actions](.github/workflows/checks.yml) ejecuta `test_scope.py`, pruebas de release/manifiestos/enlaces (`tests/test_release.py`) y el empaquetado en **Ubuntu** y **Windows** (Python 3.11).
- **Verificación local:**
  ```sh
  python skills/techsense/evals/test_scope.py -v
  python -m unittest discover -s tests -v
  ```

---

<p align="center">
  <a href="docs/quickstart.md">Inicio rápido</a> · <a href="docs/race.md">Caso de carrera</a> · <a href="skills/techsense/evals/cases.md">Casos de evaluación</a> · <a href="CHANGELOG.md">Changelog</a> · <a href="CONTRIBUTING.md">Contribuir</a> · <a href="SECURITY.md">Seguridad</a> · <a href="LICENSE">Licencia MIT</a>
</p>
