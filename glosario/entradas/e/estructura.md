# Estructura

[↑ Glosario](../../README.md) · [← Estrategias de despliegue](./estrategias-de-despliegue.md) · [Estructura del paquete →](./estructura-del-paquete.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md)

## Definición

En el programa, **estructura** es lo que se conserva de un problema cuando se descartan los detalles que no importan: las relaciones entre sus partes. [SE-P04-C001](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c001-descomposicion-abstraccion-y-reconocimiento-de-patrones/README.md) lo plantea como pregunta («¿qué relaciones se conservan?») dentro del pensamiento computacional, y [SE-P04-C003](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c003-conjuntos-relaciones-funciones-y-grafos/README.md) la concreta en las **estructuras de datos**: la forma en que se organizan los elementos para responder bien a las consultas que importan. Una estructura se elige por las preguntas que debe contestar, no por familiaridad.

## Por qué importa

Elegir la estructura es declarar las consultas del problema ([SE-P04-C003](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c003-conjuntos-relaciones-funciones-y-grafos/README.md)). Si hay que preguntar «¿esto ya fue visto?», la estructura correcta es un conjunto, no una lista; usar la equivocada convierte una consulta casi inmediata en un recorrido completo. Además, la estructura puede ser lo que garantiza que un algoritmo termine.

## Cómo funciona

[SE-P04-C003](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c003-conjuntos-relaciones-funciones-y-grafos/README.md) da el criterio de elección: la estructura que **preserve la operación que importa**.

- ¿«ya fue visto»? → un conjunto.
- ¿asociar clave y valor? → un mapa.
- ¿las relaciones entre elementos son el dato? → un grafo.

Y muestra un segundo papel: en un recorrido de un grafo con ciclo, sin precauciones, el proceso no termina. En el grafo A→{B,C}, B→D, C→D, D→A, un recorrido en anchura con un conjunto de visitados produce A, B, C, D y se detiene: cada nodo entra una sola vez. Esa estructura es el invariante que garantiza la terminación, y se puede enunciar como una medida que decrece: la cantidad de nodos aún no visitados. La terminación se demuestra, no se espera.

## Ejemplo

Ilustración con la misma consulta en dos estructuras:

```python
vistos_lista = []            # "x in vistos_lista" recorre la lista: O(n)
vistos_conjunto = set()      # "x in vistos_conjunto" es de costo promedio constante
```

En el recorrido del grafo anterior, sin `vistos` el ciclo D→A reinicia el recorrido indefinidamente.

## Errores y confusiones comunes

- **Una lista donde se pregunta «¿ya está?».** Causa: estructura equivocada para la consulta; corrección: cambiar a conjunto o mapa y medir ([SE-P04-C003](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c003-conjuntos-relaciones-funciones-y-grafos/README.md)).
- **Recorrer un grafo sin conjunto de visitados.** El ciclo impide la terminación.
- **Confundir estructura de datos con estructura del problema.** La primera es una elección de implementación; la segunda son las relaciones que el modelo preserva ([SE-P04-C001](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c001-descomposicion-abstraccion-y-reconocimiento-de-patrones/README.md)).

## Límites y cuándo no aplica

No hay estructura óptima en abstracto: depende del conjunto de consultas y del tamaño. Para colecciones pequeñas la diferencia puede ser irrelevante y la claridad pesa más. Y la elección debe medirse ([SE-P04-C003](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c003-conjuntos-relaciones-funciones-y-grafos/README.md) pide medir al cambiar), porque la constante oculta o la localidad de memoria pueden invertir la expectativa teórica.

## Relación con otros conceptos

- **Prerrequisito:** ninguno declarado en las clases.
- **Ver también:** [Abstracción](../a/abstraccion.md), [Cuantificador](../c/cuantificador.md), [Descomposición](../d/descomposicion.md), [Dominio](../d/dominio.md), [Estrategia](./estrategia.md), [Implicación](../i/implicacion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P04-C001 — Descomposición, abstracción y reconocimiento de patrones](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c001-descomposicion-abstraccion-y-reconocimiento-de-patrones/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.
- [SE-P04-C002 — Lógica proposicional, predicados e inferencia](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c002-logica-proposicional-predicados-e-inferencia/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.
- [SE-P04-C003 — Conjuntos, relaciones, funciones y grafos](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c003-conjuntos-relaciones-funciones-y-grafos/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.
- [SE-P04-C004 — Invariantes, precondiciones y poscondiciones](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c004-invariantes-precondiciones-y-poscondiciones/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.
- [SE-P04-C005 — Recursión, inducción y razonamiento estructural](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c005-recursion-induccion-y-razonamiento-estructural/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.
- [SE-P04-C006 — Algoritmos, corrección y terminación](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c006-algoritmos-correccion-y-terminacion/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.
- [SE-P04-C007 — Complejidad temporal y espacial](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c007-complejidad-temporal-y-espacial/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.
- [SE-P04-C008 — Heurísticas, aproximación y límites computacionales](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c008-heuristicas-aproximacion-y-limites-computacionales/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.
- [SE-P04-C009 — Modelado de estado, transiciones y eventos](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c009-modelado-de-estado-transiciones-y-eventos/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.
- [SE-P04-C010 — Resolución sistemática y registro de hipótesis](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c010-resolucion-sistematica-y-registro-de-hipotesis/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.
- [SE-P04-C011 — Taller: descomponer un problema ambiguo](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c011-taller-descomponer-un-problema-ambiguo/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.
- [SE-P04-C012 — Proyecto: especificación y solución contrastable](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c012-proyecto-especificacion-y-solucion-contrastable/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.

**También se usa en** (294 clases más lo mencionan; las que más):

[SE-P14-C002](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c002-arquitectura-de-informacion-y-navegacion/README.md), [SE-P31-C003](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c003-brokers-colas-topics-y-logs-distribuidos/README.md), [SE-P07-C009](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c009-indices-probabilisticas-y-estructuras-persistentes/README.md), [SE-P07-C004](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c004-arboles-tries-y-estructuras-jerarquicas/README.md), [SE-P07-C011](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c011-taller-elegir-por-carga-y-no-por-costumbre/README.md), [SE-P07-C001](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c001-arreglos-listas-y-secuencias/README.md), [SE-P07-C002](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c002-pilas-colas-deques-y-prioridades/README.md), [SE-P19-C001](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c001-plataforma-web-html-semantico-y-css/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md), [WhatsApp](../../../casos/exito/whatsapp.md), [Uber](../../../casos/exito/uber.md), [Mercado Libre](../../../casos/exito/mercado-libre.md), [Amazon](../../../casos/exito/amazon.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [MIT 6.006 — Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) — aporta definiciones, invariantes y análisis de estructuras y algoritmos usados en la clase.
- [MIT 6.042J — Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/) — aporta lógica, inducción, relaciones, grafos y técnicas de demostración aplicadas.
- [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) — sitúa la decisión dentro de construcción, diseño, pruebas y práctica profesional de ingeniería de software.

---

[↑ Glosario](../../README.md) · [← Estrategias de despliegue](./estrategias-de-despliegue.md) · [Estructura del paquete →](./estructura-del-paquete.md)
