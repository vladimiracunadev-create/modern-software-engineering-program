# Peor caso

[↑ Glosario](../../README.md) · [← Peligro](./peligro.md) · [Peor caso de ejecución →](./peor-caso-de-ejecucion.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md)

## Definición

Máximo costo entre entradas del mismo tamaño.

Definición de trabajo de [SE-P04-C007 — Complejidad temporal y espacial](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c007-complejidad-temporal-y-espacial/README.md).

## Por qué importa

La clase donde se define, [SE-P04-C007 — Complejidad temporal y espacial](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c007-complejidad-temporal-y-espacial/README.md), existe con este propósito: la clase existe para comparar crecimiento temporal y espacial antes de interpretar benchmarks.

## Cómo funciona

Según [SE-P04-C007 — Complejidad temporal y espacial](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c007-complejidad-temporal-y-espacial/README.md):

El peor caso fija garantía; promedio exige distribución justificada; amortizado reparte secuencias de operaciones sin asumir azar. Presentar el caso favorable como promedio es un error. El modelo de decisión diagnóstica usa peor caso para deadline y medición para distribución observada.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P04-C007 — Complejidad temporal y espacial](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c007-complejidad-temporal-y-espacial/README.md):

El modelo de decisión diagnóstica modela recorrido O(V+E) y memoria O(V). El benchmark genera grafos dispersos y densos, separa construcción de consulta y registra versión. Un presupuesto cancela antes de agotar memoria y reporta salida parcial como incompleta.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **«Es O(1)» y un caso tarda mucho** — causa: se confundió amortizado con peor caso. Corrección: declarar si el dato es promedio o peor caso. ([SE-P04-C007](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c007-complejidad-temporal-y-espacial/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- El peor caso fija garantía; promedio exige distribución justificada; amortizado reparte secuencias de operaciones sin asumir azar. ([SE-P04-C007](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c007-complejidad-temporal-y-espacial/README.md))

## Relación con otros conceptos

- **Prerrequisito:** ninguno declarado en las clases.
- **Ver también:** [Costo](../c/costo.md), [Amortizado](../a/amortizado.md), [Benchmark](../b/benchmark.md), [Complejidad](../c/complejidad.md), [Cota](../c/cota.md), [Dominio](../d/dominio.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P04-C007 — Complejidad temporal y espacial](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c007-complejidad-temporal-y-espacial/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.

**También se usa en** (48 clases más lo mencionan; las que más):

[SE-P22-C004](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c004-sistemas-de-tiempo-real-y-deadlines/README.md), [SE-P37-C007](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c007-rtos-y-planificacion-de-tiempo-real/README.md), [SE-P04-C008](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c008-heuristicas-aproximacion-y-limites-computacionales/README.md), [SE-P04-C006](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c006-algoritmos-correccion-y-terminacion/README.md), [SE-P07-C011](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c011-taller-elegir-por-carga-y-no-por-costumbre/README.md), [SE-P32-C012](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-proyecto-servicio-distribuido-con-degradacion/README.md), [SE-P07-C008](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c008-backtracking-divide-y-venceras/README.md), [SE-P26-C008](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c008-resiliencia-timeout-retry-con-jitter-y-circuit-breaker/README.md).

**Aparece en los casos de estudio:** [Discord](../../../casos/exito/discord.md), [Caída global de Meta](../../../casos/fallo/meta-2021.md), [CrowdStrike](../../../casos/fallo/crowdstrike.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [MIT 6.006 — Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) — aporta definiciones, invariantes y análisis de estructuras y algoritmos usados en la clase.
- [MIT 6.042J — Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/) — aporta lógica, inducción, relaciones, grafos y técnicas de demostración aplicadas.
- [MIT 18.404J — Theory of Computation](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/) — delimita computabilidad, complejidad y los límites de las soluciones algorítmicas.

---

[↑ Glosario](../../README.md) · [← Peligro](./peligro.md) · [Peor caso de ejecución →](./peor-caso-de-ejecucion.md)
