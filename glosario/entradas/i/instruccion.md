# Instrucción

[↑ Glosario](../../README.md) · [← Instante](./instante.md) · [Instrucciones en conflicto →](./instrucciones-en-conflicto.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md)

## Definición

Operación definida por una ISA.

Definición de trabajo de [SE-P01-C005 — CPU, instrucciones, registros y ciclos de ejecución](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c005-cpu-instrucciones-registros-y-ciclos-de-ejecucion/README.md).

## Por qué importa

En [SE-P48-C001 — Anatomía de un harness: modelo, contexto, herramientas y bucles](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c001-anatomia-de-un-harness-modelo-contexto-herramientas-y-bucles/README.md), el tema «Instrucciones» importa porque son la única pieza que dependía de que el modelo las leyera.

## Cómo funciona

Según [SE-P48-C001 — Anatomía de un harness: modelo, contexto, herramientas y bucles](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c001-anatomia-de-un-harness-modelo-contexto-herramientas-y-bucles/README.md):

Böckeler resume la idea con una ecuación: un agente es el modelo más todo lo que lo rodea. La definición es deliberadamente amplia y ella misma propone acotarla al caso de los agentes de código: parte del harness ya viene incorporado en el producto (el mensaje de sistema, el mecanismo de recuperación de código), y el usuario construye un harness *exterior* con lo que el producto ofrece (instrucciones del repositorio, hooks, permisos, compuertas de verificación). En esta clase el harness es lo exterior más lo mínimo interior que el laboratorio necesita para ejecutarse.

Según [SE-P48-C001 — Anatomía de un harness: modelo, contexto, herramientas y bucles](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c001-anatomia-de-un-harness-modelo-contexto-herramientas-y-bucles/README.md):

El equipo adopta un asistente de código para el mantenimiento de *Avisos*. Durante dos semanas todo va bien; en la tercera, tres cambios llegan a revisión con las pruebas en rojo. La revisión encuentra que el asistente los dio por terminados. Tres hipótesis compiten: el modelo empeoró, el prompt cambió, el entorno cambió. La persona responsable revisa las trazas de los tres casos y encuentra que ninguno ejecutó las pruebas. Revisa el archivo de instrucciones: una reorganización había movido la línea de verificación a un archivo que el producto ya no cargaba. La corrección no toca el modelo: restaura la línea y añade una compuerta (`SE-P48-C007`) que rechaza la terminación sin pruebas en verde.

## Ejemplo

Ejemplo de [SE-P48-C001 — Anatomía de un harness: modelo, contexto, herramientas y bucles](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c001-anatomia-de-un-harness-modelo-contexto-herramientas-y-bucles/README.md) (sección «Ejemplo profesional»):

El equipo adopta un asistente de código para el mantenimiento de *Avisos*. Durante dos semanas todo va bien; en la tercera, tres cambios llegan a revisión con las pruebas en rojo. La revisión encuentra que el asistente los dio por terminados. Tres hipótesis compiten: el modelo empeoró, el prompt cambió, el entorno cambió. La persona responsable revisa las trazas de los tres casos y encuentra que ninguno ejecutó las pruebas. Revisa el archivo de instrucciones: una reorganización había movido la línea de verificación a un archivo que el producto ya no cargaba.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **una instrucción = un ciclo** — causa: modelo simplificado literal. Corrección: separa ISA y microarquitectura. ([SE-P01-C005](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c005-cpu-instrucciones-registros-y-ciclos-de-ejecucion/README.md))
- **`dis` se presenta como código nativo** — causa: VM confundida con CPU. Corrección: etiqueta el nivel de instrucción. ([SE-P01-C005](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c005-cpu-instrucciones-registros-y-ciclos-de-ejecucion/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- **Fallo.** Se ejecuta la configuración «sin instrucciones» y tres tareas quedan terminadas en falso: ([SE-P48-C001](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c001-anatomia-de-un-harness-modelo-contexto-herramientas-y-bucles/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P01-C001](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c001-arquitectura-basica-de-un-computador-moderno/README.md), [SE-P01-C004](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c004-enteros-coma-flotante-precision-y-errores-numericos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Operación](../o/operacion.md), [Ablación](../a/ablacion.md), [Bucle del agente](../b/bucle-del-agente.md), [Excepción](../e/excepcion.md), [Harness](../h/harness.md), [Herramientas](../h/herramientas.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P01-C005 — CPU, instrucciones, registros y ciclos de ejecución](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c005-cpu-instrucciones-registros-y-ciclos-de-ejecucion/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.
- [SE-P48-C001 — Anatomía de un harness: modelo, contexto, herramientas y bucles](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c001-anatomia-de-un-harness-modelo-contexto-herramientas-y-bucles/README.md) — [Parte 48](../../../classes/part-48-harness-y-agentic-engineering/README.md), Harness y agentic engineering.

**También se usa en** (107 clases más lo mencionan; las que más):

[SE-P17-C010](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c010-documentacion-para-humanos-maquinas-y-llm/README.md), [SE-P46-C008](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c008-context-engineering-y-reduccion-de-ambiguedad/README.md), [SE-P46-C002](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c002-prompting-instrucciones-y-criterios-de-salida/README.md), [SE-P23-C003](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c003-ebpf-observabilidad-red-y-seguridad-en-el-kernel/README.md), [SE-P22-C005](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c005-interrupciones-concurrencia-y-estado-compartido/README.md), [SE-P48-C002](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c002-instrucciones-de-repositorio-y-cumplimiento-determinista/README.md), [SE-P47-C010](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c010-seguridad-agentic-prompt-injection-y-auditoria/README.md), [SE-P47-C007](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c007-mcp-recursos-prompts-tools-y-confianza/README.md).

**Aparece en los casos de estudio:** [Ariane 5, vuelo 501](../../../casos/fallo/ariane-5-vuelo-501.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «Instrucciones».

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Instante](./instante.md) · [Instrucciones en conflicto →](./instrucciones-en-conflicto.md)
