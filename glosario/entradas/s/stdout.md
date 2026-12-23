# Stdout

[↑ Glosario](../../README.md) · [← Stderr](./stderr.md) · [Stdout, stderr y formatos →](./stdout-stderr-y-formatos.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md)

## Definición

Stream de resultado normal.

Definición de trabajo de [SE-P05-C012 — Proyecto: herramienta de línea de comandos probada](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-proyecto-herramienta-de-linea-de-comandos-probada/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P02-C005 — Terminales, shells y composición de comandos](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c005-terminales-shells-y-composicion-de-comandos/README.md): Canal convencional de resultados o datos.

## Por qué importa

La clase donde se define, [SE-P05-C012 — Proyecto: herramienta de línea de comandos probada](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-proyecto-herramienta-de-linea-de-comandos-probada/README.md), existe con este propósito: la clase existe para integrar CLI, validación, archivos, pruebas y diagnóstico en una herramienta reproducible.

## Cómo funciona

Según [SE-P05-C012 — Proyecto: herramienta de línea de comandos probada](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-proyecto-herramienta-de-linea-de-comandos-probada/README.md):

Nombre, subcomandos, opciones, stdin/stdout/stderr y códigos de salida son interfaz pública. `--help` incluye propósito y ejemplos; argumentos inválidos fallan antes de modificar estado. La salida humana y JSON se seleccionan explícitamente.

Según [SE-P05-C012 — Proyecto: herramienta de línea de comandos probada](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-proyecto-herramienta-de-linea-de-comandos-probada/README.md):

La CLI diagnóstica acepta un paquete del modelo de decisión diagnóstica, genera recomendación y explica cobertura/costo. `--dry-run` valida sin escribir; JSON va a stdout y diagnóstico a stderr. La entrega incluye 12+ pruebas, fixtures pequeños, README y evidencia reproducible en Windows y Unix o una matriz honesta de lo no ejecutado.

## Ejemplo

Ejemplo de [SE-P05-C012 — Proyecto: herramienta de línea de comandos probada](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-proyecto-herramienta-de-linea-de-comandos-probada/README.md) (sección «Ejemplo profesional»):

La CLI diagnóstica acepta un paquete del modelo de decisión diagnóstica, genera recomendación y explica cobertura/costo. `--dry-run` valida sin escribir; JSON va a stdout y diagnóstico a stderr. La entrega incluye 12+ pruebas, fixtures pequeños, README y evidencia reproducible en Windows y Unix o una matriz honesta de lo no ejecutado.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **el consumidor falla al leer stdout** — causa: mensajes de diagnóstico mezclados con los datos. Corrección: stdout solo datos; stderr solo diagnóstico. ([SE-P05-C012](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-proyecto-herramienta-de-linea-de-comandos-probada/README.md))
- **Un archivo JSON contiene mensajes de progreso** — causa: stdout y stderr no tienen roles definidos. Corrección: reservar stdout para datos y stderr para diagnóstico. ([SE-P02-C005](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c005-terminales-shells-y-composicion-de-comandos/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- La ruta feliz produjo `0` y un JSON de 616 bytes (`status: resolved`, candidatos `[tls]`) en stdout, sin una línea en stderr. ([SE-P05-C012](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-proyecto-herramienta-de-linea-de-comandos-probada/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P01-C003](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md), [SE-P02-C004](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Flujo](../f/flujo.md), [Resultado](../r/resultado.md), [Argumento](../a/argumento.md), [CLI](../c/cli.md), [Código de salida](../c/codigo-de-salida.md), [Contrato](../c/contrato.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P02-C005 — Terminales, shells y composición de comandos](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c005-terminales-shells-y-composicion-de-comandos/README.md) — [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md), Sistemas operativos, terminal y automatización base.
- [SE-P05-C012 — Proyecto: herramienta de línea de comandos probada](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-proyecto-herramienta-de-linea-de-comandos-probada/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.

**También se usa en** (22 clases más lo mencionan; las que más):

[SE-P09-C005](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c005-cli-flags-configuracion-y-codigos-de-salida/README.md), [SE-P18-C002](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c002-entrada-estandar-salida-y-composicion-por-pipes/README.md), [SE-P05-C007](../../../classes/part-05-fundamentos-de-programacion/se-p05-c007-entrada-salida-y-serializacion/README.md), [SE-P18-C001](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c001-diseno-de-interfaces-de-linea-de-comandos/README.md), [SE-P05-C009](../../../classes/part-05-fundamentos-de-programacion/se-p05-c009-pruebas-tempranas-y-diseno-por-ejemplos/README.md), [SE-P18-C012](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c012-proyecto-herramienta-operable-multiplataforma/README.md), [SE-P02-C006](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c006-powershell-bash-y-portabilidad-de-scripts/README.md), [SE-P02-C007](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c007-variables-de-entorno-configuracion-y-secretos/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Python `argparse` documentation](https://docs.python.org/3/library/argparse.html) — define la semántica y los límites de la API de Python utilizada en el experimento.
- [Python `unittest` documentation](https://docs.python.org/3/library/unittest.html) — define la semántica y los límites de la API de Python utilizada en el experimento.
- [Python `json` documentation](https://docs.python.org/3/library/json.html) — define la semántica y los límites de la API de Python utilizada en el experimento.
- [Python `pathlib` documentation](https://docs.python.org/3/library/pathlib.html) — define la semántica y los límites de la API de Python utilizada en el experimento.
- [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) — sitúa la decisión dentro de construcción, diseño, pruebas y práctica profesional de ingeniería de software.

---

[↑ Glosario](../../README.md) · [← Stderr](./stderr.md) · [Stdout, stderr y formatos →](./stdout-stderr-y-formatos.md)
