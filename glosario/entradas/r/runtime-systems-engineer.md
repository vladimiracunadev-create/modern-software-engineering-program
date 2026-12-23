# Runtime & Systems Engineer

[↑ Glosario](../../README.md) · [← Runtime](./runtime.md) · [Runtime e implementación →](./runtime-e-implementacion.md)

> **Tipo:** rol profesional · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** Rutas por rol · **Primera aparición:** [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md)

## Definición

Diseña y opera los entornos de ejecución sobre los que corre el software moderno: módulos aislados, kernels instrumentables, aceleradores y límites de confianza, con rendimiento y aislamiento medidos.

Guía completa: [Runtime & Systems Engineer](../../../roles/runtime-systems-engineer.md).

## Por qué importa

El software ya no se ejecuta solo como un proceso nativo en una máquina propia. Corre en módulos WebAssembly, en contenedores y microVM, junto a programas eBPF dentro del kernel, sobre GPU y aceleradores, y a veces dentro de enclaves de hardware con atestación. Cada entorno ofrece una promesa distinta de aislamiento, rendimiento y costo, y cada promesa tiene un límite: una frontera de confianza que alguien debe diseñar, medir y vigilar.

## Cómo funciona

La guía conecta cada responsabilidad del puesto con partes y clases concretas, con evidencia y proyecto integrador; el recorrido está en la guía enlazada.

## Ejemplo

La guía incluye un escenario de fallo, métricas con sus trampas y un plan 30/60/90; ábrela para el ejemplo completo.

## Errores y confusiones comunes

Un rol no es un cargo ni una lista de herramientas: la guía separa responsabilidades, límites y roles adyacentes.

## Límites y cuándo no aplica

Una ruta profesional no elimina prerrequisitos: las clases siguen la secuencia del programa y la guía solo ordena las de apoyo.

## Relación con otros conceptos

- **Prerrequisito:** las partes del núcleo de la guía.
- **Ver también:** las demás guías del [índice de rutas](../../../roles/README.md).
- **Se confunde con:** un cargo de empresa; la guía describe una ruta de aprendizaje, no un puesto.

## Dónde se enseña

Guía de rol: [Runtime & Systems Engineer](../../../roles/runtime-systems-engineer.md).

**Se define o se desarrolla en:**

- [SE-P01-C005 — CPU, instrucciones, registros y ciclos de ejecución](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c005-cpu-instrucciones-registros-y-ciclos-de-ejecucion/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.
- [SE-P01-C006 — Memoria, cachés, almacenamiento y jerarquías](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c006-memoria-caches-almacenamiento-y-jerarquias/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.
- [SE-P01-C007 — Procesos, hilos, interrupciones y entrada/salida](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.
- [SE-P01-C008 — Compilación, interpretación, bytecode y JIT](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c008-compilacion-interpretacion-bytecode-y-jit/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.
- [SE-P01-C009 — Runtimes, máquinas virtuales y recolección de basura](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c009-runtimes-maquinas-virtuales-y-recoleccion-de-basura/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.
- [SE-P01-C010 — Rendimiento, consumo energético y límites físicos](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c010-rendimiento-consumo-energetico-y-limites-fisicos/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.
- [SE-P22-C003 — Restricciones de memoria, energía y cómputo](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c003-restricciones-de-memoria-energia-y-computo/README.md) — [Parte 22](../../../classes/part-22-embedded-iot-y-tiempo-real/README.md), Embedded, IoT y tiempo real.
- [SE-P22-C004 — Sistemas de tiempo real y deadlines](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c004-sistemas-de-tiempo-real-y-deadlines/README.md) — [Parte 22](../../../classes/part-22-embedded-iot-y-tiempo-real/README.md), Embedded, IoT y tiempo real.
- [SE-P22-C005 — Interrupciones, concurrencia y estado compartido](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c005-interrupciones-concurrencia-y-estado-compartido/README.md) — [Parte 22](../../../classes/part-22-embedded-iot-y-tiempo-real/README.md), Embedded, IoT y tiempo real.
- [SE-P22-C007 — Actualizaciones OTA y recuperación](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c007-actualizaciones-ota-y-recuperacion/README.md) — [Parte 22](../../../classes/part-22-embedded-iot-y-tiempo-real/README.md), Embedded, IoT y tiempo real.
- [SE-P23-C001 — WebAssembly y WASI](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c001-webassembly-y-wasi/README.md) — [Parte 23](../../../classes/part-23-runtimes-y-plataformas-modernas/README.md), Runtimes y plataformas modernas.
- [SE-P23-C002 — WebAssembly en servidor y borde: component model](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c002-webassembly-en-servidor-y-borde-component-model/README.md) — [Parte 23](../../../classes/part-23-runtimes-y-plataformas-modernas/README.md), Runtimes y plataformas modernas.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de la ruta están en la sección «Fuentes» de la guía de rol enlazada.

---

[↑ Glosario](../../README.md) · [← Runtime](./runtime.md) · [Runtime e implementación →](./runtime-e-implementacion.md)
