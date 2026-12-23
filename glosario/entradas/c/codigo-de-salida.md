# Código de salida

[↑ Glosario](../../README.md) · [← Código de estado](./codigo-de-estado.md) · [Código muerto →](./codigo-muerto.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md)

## Definición

El **código de salida** es el entero con que un proceso informa a su padre cómo terminó ([SE-P18-C004](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c004-codigos-de-salida-errores-y-diagnostico/README.md)). Por convención, 0 es éxito; en [SE-P09-C005](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c005-cli-flags-configuracion-y-codigos-de-salida/README.md) el cero es éxito contractual y los valores distintos de cero clasifican uso inválido, datos rechazados, dependencia fallida o error interno según una matriz publicada. [SE-P02-C004](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md) lo presenta como el valor con el que un proceso comunica una categoría de resultado.

## Por qué importa

Es la parte de una CLI que el sistema operativo y la integración continua interpretan sin leer una palabra ([SE-P09-C005](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c005-cli-flags-configuracion-y-codigos-de-salida/README.md)). Un script que encadena comandos, un job de CI o un orquestador deciden continuar o abortar a partir de ese número. Si un programa devuelve 0 tras fallar, la automatización sigue con datos malos; si devuelve 1 por cualquier cosa, nadie distingue un uso incorrecto de un fallo de la dependencia.

## Cómo funciona

Al terminar, el proceso entrega un entero al padre ([SE-P02-C004](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md), [SE-P02-C005](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c005-terminales-shells-y-composicion-de-comandos/README.md)). El intérprete de comandos lo expone y permite componerlo: continuar solo si el anterior tuvo éxito, o reaccionar según el valor. El diseño profesional ([SE-P09-C005](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c005-cli-flags-configuracion-y-codigos-de-salida/README.md), [SE-P18-C004](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c004-codigos-de-salida-errores-y-diagnostico/README.md)) consiste en:

- publicar una **tabla de códigos** (por ejemplo, uso inválido, datos rechazados, dependencia no disponible, error interno);
- una prueba por cada valor;
- reservar los detalles para otro canal: el código no transporta el detalle, que viaja por stderr o por JSON estructurado.

Por eso la separación habitual es: stdout para el resultado, stderr para diagnóstico y el código para la categoría. [SE-P05-C017](../../../classes/part-05-fundamentos-de-programacion/se-p05-c017-proyecto-herramienta-de-linea-de-comandos-probada/README.md) lo aplica en una herramienta de línea de comandos probada, y [SE-P48-C007](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c007-verificacion-gates-y-menu-unico-de-validacion/README.md) lo usa como contrato de las compuertas de validación.

## Ejemplo

[SE-P09-C005](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c005-cli-flags-configuracion-y-codigos-de-salida/README.md) prueba la CLI con `subprocess` y entradas explícitas: `capture_output=True`, entorno controlado y comparación del código de salida y de los bytes. Así se vieron la codificación y el CRLF; llamar a `main()` directamente no pasa por la tubería. Ilustración:

```python
r = subprocess.run(["herramienta", "--help"], capture_output=True)
assert r.returncode == 0
```

## Errores y confusiones comunes

- **`--help` o un error de uso devuelve un código inesperado.** Causa: los códigos no se documentaron; corrección: tabla en el README y una prueba por valor ([SE-P09-C005](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c005-cli-flags-configuracion-y-codigos-de-salida/README.md)).
- **Usar el código como mensaje.** Solo comunica una categoría; el detalle va por otro canal.
- **Probar la función y no el proceso.** Llamar a `main()` no verifica el código real que ve el padre.

## Límites y cuándo no aplica

Un entero comunica poco: distinguir causas finas exige salida estructurada. La convención 0/no cero es universal en los shells, pero el significado de cada valor no cero lo fija cada programa, y la tabla de [SE-P09-C005](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c005-cli-flags-configuracion-y-codigos-de-salida/README.md) es contrato de esa herramienta, no un estándar general. Para servicios que no terminan, el estado se expresa por otros medios (sondas, métricas).

## Relación con otros conceptos

- **Prerrequisito:** [Proceso](../p/proceso.md).
- **Ver también:** [Dependencia](../d/dependencia.md), [Matriz](../m/matriz.md), [Resultado](../r/resultado.md), [Término](../t/termino.md), [Argumento](../a/argumento.md), [Daemon/servicio](../d/daemon-servicio.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P02-C004 — Procesos, señales, servicios y tareas programadas](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md) — [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md), Sistemas operativos, terminal y automatización base.
- [SE-P02-C005 — Terminales, shells y composición de comandos](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c005-terminales-shells-y-composicion-de-comandos/README.md) — [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md), Sistemas operativos, terminal y automatización base.
- [SE-P05-C017 — Proyecto: herramienta de línea de comandos probada](../../../classes/part-05-fundamentos-de-programacion/se-p05-c017-proyecto-herramienta-de-linea-de-comandos-probada/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P09-C005 — CLI, flags, configuración y códigos de salida](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c005-cli-flags-configuracion-y-codigos-de-salida/README.md) — [Parte 09](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/README.md), Bibliotecas, paquetes, SDK y automatización.
- [SE-P18-C004 — Códigos de salida, errores y diagnóstico](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c004-codigos-de-salida-errores-y-diagnostico/README.md) — [Parte 18](../../../classes/part-18-cli-tui-servicios-y-automatizacion/README.md), CLI, TUI, servicios y automatización.
- [SE-P48-C007 — Verificación, gates y menú único de validación](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c007-verificacion-gates-y-menu-unico-de-validacion/README.md) — [Parte 48](../../../classes/part-48-harness-y-agentic-engineering/README.md), Harness y agentic engineering.

**También se usa en** (29 clases más lo mencionan; las que más):

[SE-P47-C006](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c006-skills-plugins-hooks-y-entornos-aislados/README.md), [SE-P02-C012](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c012-proyecto-kit-de-diagnostico-multiplataforma/README.md), [SE-P18-C001](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c001-diseno-de-interfaces-de-linea-de-comandos/README.md), [SE-P02-C011](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c011-taller-preparar-y-reparar-un-entorno-reproducible/README.md), [SE-P05-C009](../../../classes/part-05-fundamentos-de-programacion/se-p05-c009-pruebas-tempranas-y-diseno-por-ejemplos/README.md), [SE-P18-C003](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c003-configuracion-flags-archivos-y-precedencia/README.md), [SE-P02-C006](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c006-powershell-bash-y-portabilidad-de-scripts/README.md), [SE-P09-C004](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c004-paquetes-modulos-y-publicacion/README.md).

## Sinónimos y traducción

**Sinónimos, siglas y variantes que usa el programa:** «Códigos de salida», «códigos de salida».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html) — Api pública, versiones, prereleases y compatibilidad declarada; autoridad: Semantic Versioning project.
- [Python Packaging User Guide: Specifications](https://packaging.python.org/en/latest/specifications/) — Metadata, nombres, versiones, dependencias y artefactos de distribución; autoridad: Python Packaging Authority.
- [pylock.toml Specification](https://packaging.python.org/en/latest/specifications/pylock-toml/) — Lock files para instalaciones reproducibles y selección por entorno; autoridad: Python Packaging Authority.
- [Python Standard Library](https://docs.python.org/3/library/index.html) — Argparse, importlib.metadata, subprocess y apis de automatización; autoridad: Python Software Foundation.
- [SPDX Specification 3.0](https://spdx.dev/use/specifications/) — Identificadores, sbom y procedencia legible por máquinas; autoridad: Linux Foundation.

---

[↑ Glosario](../../README.md) · [← Código de estado](./codigo-de-estado.md) · [Código muerto →](./codigo-muerto.md)
