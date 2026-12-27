<img src="assets/cover.png" width="100%" alt="TechSense">

<p align="center"><a href="README.md">English</a> &nbsp;·&nbsp; <a href="README.ru.md">Русский</a> &nbsp;·&nbsp; <a href="README.de.md">Deutsch</a> &nbsp;·&nbsp; <b>Español</b> &nbsp;·&nbsp; <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">
  <a href="https://github.com/wannasly/TechSense/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/wannasly/TechSense?color=377ad7&label=TechSense"></a>
  <a href="https://github.com/wannasly/TechSense/actions/workflows/checks.yml"><img alt="CI" src="https://github.com/wannasly/TechSense/actions/workflows/checks.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-33435b"></a>
</p>

**TechSense es una habilidad de ingeniería para agentes de programación.** Ayuda a localizar un fallo, elegir una corrección y diseñar una prueba capaz de detectar una solución engañosa.

Dos exportaciones escriben en el mismo archivo. El archivo se abre bien, pero una llamada ha fallado. TechSense guía al agente para que compruebe ambas llamadas y repita las condiciones del fallo.

[Instalación](#setup) · [Usos](#use) · [Ejemplos](#examples) · [Resultados](#benchmark) · [Estructura](#architecture) · [Participa](#participate)

<a name="setup"></a>

## Instalación

```sh
npx skills add wannasly/TechSense --skill techsense
```

[Descargar ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-1.2.0.zip) · [Ejemplos locales ↗](https://github.com/wannasly/TechSense/releases/download/v1.2.0/techsense-examples-1.2.0.zip)

Codex y Claude Code admiten los complementos siguientes. Para otros agentes que lean `SKILL.md`, usa la CLI o instala el ZIP manualmente.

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

<details>
<summary>Novedades de 1.2</summary>

La nueva guía combina cada fallo con un caso de control. También incluye complementos, instrucciones en cinco idiomas y un ZIP de ejercicios.

[TechSense 1.2.0](https://github.com/wannasly/TechSense/releases/tag/v1.2.0)

</details>

<a name="use"></a>

## Qué cambia al trabajar con el agente

Una modificación local puede requerir una sola prueba. Reintentar una operación tras agotar el tiempo de espera exige más cuidado. La primera petición ya podría haber escrito los datos.

| Tarea | Qué examina el agente | Resultado |
| --- | --- | --- |
| Diagnóstico | Dónde divergen la petición correcta y la fallida | Un caso mínimo y otro de control |
| Arquitectura | Quién lee y escribe los datos y qué versiones deben seguir funcionando | Una recomendación con sus límites |
| Desarrollo | Cambios locales, interfaces y posibles fallos | Un parche acotado y pruebas de regresión |
| Prioridades | Qué acción se bloquea, con qué frecuencia y a qué coste | Un primer paso justificado |
| Retomar el trabajo | Qué supuestos siguen siendo válidos tras una pausa | Un plan actualizado que conserva el trabajo pendiente |

<a name="examples"></a>

## Pruébalo en tu proyecto

Estos ejemplos usan Codex tras instalar con la CLI de skills. En otras integraciones, selecciona TechSense y envía la misma petición.

**Concurrencia**

> $techsense Dos exportaciones coinciden. El archivo queda intacto, pero a veces falla una de las llamadas. Reproduce el fallo, corrígelo y comprueba ambas llamadas.

**Migración**

> $techsense Dos clientes leen las preferencias antiguas. Necesitamos guardar un nuevo filtro. Compara opciones, recomienda una migración y explica cómo probar perfiles antiguos. No modifiques nada todavía.

**Revisión de código**

> $techsense Revisa mis cambios pendientes. Busca un fallo que pasaría las pruebas actuales y muestra la entrada mínima para reproducirlo. No edites los archivos.

### Un fallo que puedes reproducir

Al desactivar las notificaciones, el servidor conserva el valor anterior porque confunde false con un campo ausente.

```python
previous = True
patch = {"alerts": False}
new = patch.get("alerts") or previous  # True → True  ✗

value = patch.get("alerts")
new = previous if value is None else value  # True → False  ✓
```

En esta API solo null o un campo omitido deben conservar el valor anterior. Conviene comprobar ambos lados de la regla.

Abre la carpeta `examples` del ZIP descomprimido y usa Python 3.11+. La primera ejecución muestra cuatro discrepancias. La segunda conserva los cuatro valores explícitos.

```sh
python settings.py
python settings.py --fixed
```

[Ejercicio sin pistas](docs/quickstart.md) · [Ver la solución](examples/settings.py)

<a name="benchmark"></a>

## Un archivo intacto y una llamada fallida

En una prueba local en Windows, dos hilos intentaron reemplazar el mismo archivo. **Todos los archivos quedaron intactos.** Comprobar solo el archivo habría ocultado todos los fallos.

![Un archivo intacto y una llamada fallida · 25/50, 21/50, 17/50, 23/50, 50/50](assets/writers.es.svg)

Cada marca representa dos escrituras. La barra azul indica dos éxitos y la cruz coral indica un fallo. A la derecha aparece el total de pares exitosos.

La solución con 1.1.1 limitó los reintentos a dos códigos de error de Windows y a un número máximo de intentos. Un bloqueo persistente aún puede causar fallos. Son cinco programas en un equipo. **La versión 1.2 no participó en esta serie.**

[Experimento](docs/race.md) · [Los 250 pares](docs/writer-pairs.csv) · [Código de ejemplo](docs/race.py)

<details>
<summary>Cómo se evaluaron las 17 sesiones</summary>

Cuatro configuraciones resolvieron tres proyectos en Python. Se repitió el primero en sesiones nuevas. Una última sesión evaluó la exportación con 1.1.1.

| Codex · Python 3.11 | Reservas | Preferencias, caché y JSON | Exportación TSV |
| --- | ---: | ---: | ---: |
| Sin skill | 19/19 | 22/22 | 10/11 |
| Fable 2 | 19/19 | 22/22 | 10/11 |
| TechSense 1.0 | 19/19 | 22/22 | 10/11 |
| TechSense 1.1 | 19/19 | 22/22 | 10/11 |
| TechSense 1.1.1 | — | — | 11/11 |

Las cuatro configuraciones superaron la misma cantidad de pruebas. Cada prueba debía pasar tres veces sobre la misma solución. Con 1.1.1 solo se repitió la exportación. La muestra es demasiado pequeña para clasificar modelos.

</details>

<a name="architecture"></a>

## Estructura de la habilidad

El agente parte del archivo principal y consulta las guías que pueden cambiar la siguiente decisión. Las instrucciones están en inglés. El agente responde en tu idioma.

- [`SKILL.md`](skills/techsense/SKILL.md) — Inicio
- [`references/`](skills/techsense/references/) — Guías (12)
- [`examples/`](skills/techsense/examples/) — Ejemplos (4)
- [`scripts/`](skills/techsense/scripts/) — Herramientas Git (2)
- [`evals/`](skills/techsense/evals/) — Evaluación

[Reproducir un fallo](skills/techsense/references/reproduction.md) · [Elegir un diseño](skills/techsense/references/architecture.md) · [Verificar el resultado](skills/techsense/references/test-design.md)

Las utilidades opcionales de Python identifican el entorno y las posibles pruebas o comparan los cambios visibles en Git con un estado inicial privado. La comparación no identifica autores ni archivos ignorados.

[Resumen del proyecto](skills/techsense/scripts/repo_snapshot.py) · [Límites](skills/techsense/references/scope.md) · [Seguridad](SECURITY.md)

<a name="participate"></a>

## Participa

¿Las pruebas pasaron y el usuario encontró un fallo? Comparte un ejemplo mínimo sin datos privados y explica qué se escapó.

[Enviar caso](https://github.com/wannasly/TechSense/issues/new?template=case.md) · [Cómo contribuir](CONTRIBUTING.md) · [Cambios](CHANGELOG.md) · [MIT](LICENSE)
