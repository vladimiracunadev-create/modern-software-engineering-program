# Complejidad

[↑ Glosario](../../README.md) · [← Compilación y front-end](./compilacion-y-front-end.md) · [Complejidad accidental →](./complejidad-accidental.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md)

## Definición

Crecimiento de recursos respecto al tamaño.

Definición de trabajo de [SE-P04-C007 — Complejidad temporal y espacial](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c007-complejidad-temporal-y-espacial/README.md).

## Por qué importa

La clase donde se define, [SE-P04-C007 — Complejidad temporal y espacial](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c007-complejidad-temporal-y-espacial/README.md), existe con este propósito: la clase existe para comparar crecimiento temporal y espacial antes de interpretar benchmarks.

## Cómo funciona

[SE-P04-C007 — Complejidad temporal y espacial](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c007-complejidad-temporal-y-espacial/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: Las definiciones fijan el uso en el modelo de decisión diagnóstica. Si una fuente usa otra convención, documenta la traducción. Una palabra definida no equivale a una propiedad demostrada.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P04-C007 — Complejidad temporal y espacial](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c007-complejidad-temporal-y-espacial/README.md):

El modelo de decisión diagnóstica modela recorrido O(V+E) y memoria O(V). El benchmark genera grafos dispersos y densos, separa construcción de consulta y registra versión. Un presupuesto cancela antes de agotar memoria y reporta salida parcial como incompleta.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P04-C007 — Complejidad temporal y espacial](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c007-complejidad-temporal-y-espacial/README.md)) son:

- **Se concluye un crecimiento con dos puntos** — causa: muestra insuficiente. Corrección: medir al menos tres tamaños y comparar razones.
- **Los resultados cambian entre ejecuciones** — causa: una sola medición, ruido. Corrección: usar mediana de varias ejecuciones.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P04-C007 — Complejidad temporal y espacial](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c007-complejidad-temporal-y-espacial/README.md)) son: Las definiciones fijan el uso en el modelo de decisión diagnóstica. Si una fuente usa otra convención, documenta la traducción. Una palabra definida no equivale a una propiedad demostrada. Complejidad asintótica no sustituye perfilado ni incluye automáticamente red y energía. La próxima clase aborda problemas donde exactitud completa resulta demasiado costosa o imposible.

## Relación con otros conceptos

- **Prerrequisito:** ninguno declarado en las clases.
- **Ver también:** [Recurso](../r/recurso.md), [Amortizado](../a/amortizado.md), [Benchmark](../b/benchmark.md), [Cota](./cota.md), [Dominio](../d/dominio.md), [Estrategia](../e/estrategia.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P04-C007 — Complejidad temporal y espacial](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c007-complejidad-temporal-y-espacial/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.

**También se usa en** (84 clases más lo mencionan; las que más):

[SE-P25-C009](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c009-complejidad-accidental-y-esencial/README.md), [SE-P25-C010](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c010-deuda-tecnica-interes-y-opciones/README.md), [SE-P26-C001](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c001-criterios-para-usar-un-catalogo-de-patrones/README.md), [SE-P26-C011](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c011-taller-refactorizar-con-patrones-y-medir-su-costo/README.md), [SE-P25-C006](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c006-code-smells-y-diagnostico-contextual/README.md), [SE-P26-C010](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c010-antipatrones-y-deuda-de-diseno/README.md), [SE-P07-C011](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c011-taller-elegir-por-carga-y-no-por-costumbre/README.md), [SE-P23-C003](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c003-ebpf-observabilidad-red-y-seguridad-en-el-kernel/README.md).

**Aparece en los casos de estudio:** [Uber](../../../casos/exito/uber.md), [Amazon](../../../casos/exito/amazon.md), [Spotify](../../../casos/exito/spotify.md), [Airbnb](../../../casos/exito/airbnb.md), [Slack](../../../casos/exito/slack.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [MIT 18.404J — Theory of Computation](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/) — delimita computabilidad, complejidad y los límites de las soluciones algorítmicas.
- [MIT 6.006 — Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) — aporta definiciones, invariantes y análisis de estructuras y algoritmos usados en la clase.
- [MIT 6.042J — Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/) — aporta lógica, inducción, relaciones, grafos y técnicas de demostración aplicadas.

---

[↑ Glosario](../../README.md) · [← Compilación y front-end](./compilacion-y-front-end.md) · [Complejidad accidental →](./complejidad-accidental.md)
