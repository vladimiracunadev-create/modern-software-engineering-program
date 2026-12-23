# Aproximación

[↑ Glosario](../../README.md) · [← Aprovisionamiento](./aprovisionamiento.md) · [Árbol →](./arbol.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md)

## Definición

Algoritmo con calidad acotada respecto al óptimo.

Definición de trabajo de [SE-P04-C008 — Heurísticas, aproximación y límites computacionales](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c008-heuristicas-aproximacion-y-limites-computacionales/README.md).

## Por qué importa

La clase donde se define, [SE-P04-C008 — Heurísticas, aproximación y límites computacionales](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c008-heuristicas-aproximacion-y-limites-computacionales/README.md), existe con este propósito: la clase existe para usar heurísticas y aproximaciones declarando objetivo, garantía y contraejemplo.

## Cómo funciona

Según [SE-P04-C008 — Heurísticas, aproximación y límites computacionales](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c008-heuristicas-aproximacion-y-limites-computacionales/README.md), en la sección «Aproximación»:

Un algoritmo de aproximación ofrece una relación demostrable con el óptimo para una clase de problemas. La garantía no es lo mismo que buen promedio empírico. Si el modelo no satisface sus supuestos, la razón deja de aplicar.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P04-C008 — Heurísticas, aproximación y límites computacionales](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c008-heuristicas-aproximacion-y-limites-computacionales/README.md):

El modelo de decisión diagnóstica usa greedy como primera solución, luego búsqueda acotada por 200 ms. Reporta costo de la mejor secuencia, límite inferior disponible y si probó optimalidad. Bajo presión mantiene autorización y cobertura mínima como restricciones duras.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Una heurística se llama «aproximación»** — causa: se confunde con garantía. Corrección: declarar si hay cota demostrada. ([SE-P04-C008](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c008-heuristicas-aproximacion-y-limites-computacionales/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Un algoritmo exacto de crecimiento factorial se vuelve inviable muy pronto, y por eso se usan heurísticas, aproximaciones con garantía y límites de tiempo. ([SE-P04-C008](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c008-heuristicas-aproximacion-y-limites-computacionales/README.md))

## Relación con otros conceptos

- **Prerrequisito:** ninguno declarado en las clases.
- **Ver también:** [Algoritmo](./algoritmo.md), [Óptimo](../o/optimo.md), [Anytime](./anytime.md), [Decidibilidad](../d/decidibilidad.md), [Dominio](../d/dominio.md), [Estrategia](../e/estrategia.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P04-C008 — Heurísticas, aproximación y límites computacionales](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c008-heuristicas-aproximacion-y-limites-computacionales/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.

**También se usa en** (35 clases más lo mencionan; las que más):

[SE-P36-C008](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c008-disponibilidad-durabilidad-y-recuperacion/README.md), [SE-P14-C007](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c007-diseno-visual-tipografia-color-y-contraste/README.md), [SE-P04-C007](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c007-complejidad-temporal-y-espacial/README.md), [SE-P04-C009](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c009-modelado-de-estado-transiciones-y-eventos/README.md), [SE-P07-C009](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c009-indices-probabilisticas-y-estructuras-persistentes/README.md), [SE-P15-C004](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c004-lean-teoria-de-colas-y-limites-de-trabajo/README.md), [SE-P26-C005](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c005-grasp-y-asignacion-de-responsabilidades/README.md), [SE-P26-C010](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c010-antipatrones-y-deuda-de-diseno/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [MIT 6.006 — Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) — aporta definiciones, invariantes y análisis de estructuras y algoritmos usados en la clase.
- [MIT 18.404J — Theory of Computation](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/) — delimita computabilidad, complejidad y los límites de las soluciones algorítmicas.
- [MIT 6.042J — Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/) — aporta lógica, inducción, relaciones, grafos y técnicas de demostración aplicadas.

---

[↑ Glosario](../../README.md) · [← Aprovisionamiento](./aprovisionamiento.md) · [Árbol →](./arbol.md)
