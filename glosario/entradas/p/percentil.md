# Percentil

[↑ Glosario](../../README.md) · [← Peor caso de ejecución](./peor-caso-de-ejecucion.md) · [Percentil 75 →](./percentil-75.md)

> **Tipo:** métrica · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** C — Producto, requisitos y especificación · **Primera aparición:** [Parte 15](../../../classes/part-15-procesos-planificacion-y-estimacion/README.md)

## Definición

Valor por debajo del cual queda una proporción dada de las mediciones; el p95 deja por debajo el 95 %.

Definición de trabajo de [SE-P36-C001 — Modelos de calidad y atributos medibles](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c001-modelos-de-calidad-y-atributos-medibles/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P15-C005 — Estimación por tamaño, rango y evidencia histórica](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c005-estimacion-por-tamano-rango-y-evidencia-historica/README.md): Valor por debajo del cual cae la proporción indicada de los resultados; el percentil 85 deja al 85 % por debajo.
- En [SE-P51-C006 — BPMN y DMN: procesos y decisiones ejecutables](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c006-bpmn-y-dmn-procesos-y-decisiones-ejecutables/README.md): Valor bajo el cual cae una fracción dada de los casos.

## Por qué importa

La clase donde se define, [SE-P36-C001 — Modelos de calidad y atributos medibles](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c001-modelos-de-calidad-y-atributos-medibles/README.md), existe con este propósito: la clase existe para que conviertas una palabra como «rápido», «fiable» o «usable» en una promesa que se pueda comprobar: qué atributo de calidad importa, en qué situación, con qué estadístico, sobre qué ventana y con qué umbral.

## Cómo funciona

Según [SE-P36-C001 — Modelos de calidad y atributos medibles](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c001-modelos-de-calidad-y-atributos-medibles/README.md):

Un **indicador** resume un conjunto de mediciones en un número: una media, una mediana, un percentil, una tasa de errores. Cada estadístico responde una pregunta. La **media** responde «cuánto tarda en promedio» y la domina el cuerpo de la distribución; la **mediana** responde cuánto tarda la petición típica; el **percentil 95** responde cuánto tarda la peor de cada veinte y el **percentil 99** la peor de cada cien. Cuando una pequeña fracción de las peticiones es mucho más lenta, la media se desplaza poco y el percentil alto cambia de orden de magnitud. El mismo problema aparece con la **ventana**: un percentil sobre todo el mes diluye un incidente de tres horas porque 59 de cada 60 peticiones fueron normales, mientras que un percentil por día lo expone.

Según [SE-P15-C005 — Estimación por tamaño, rango y evidencia histórica](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c005-estimacion-por-tamano-rango-y-evidencia-historica/README.md):

Resultado, idéntico en Windows (CPython 3.12.9) y en Ubuntu bajo WSL2 (3.12.3): cumplir la suma de medianas ocurre en el **12,4 %** de los proyectos; la media del total es 108,9, la mediana 108,1, el percentil 85 es 120,8 y el 95 es 129,4. Con σ = 0,2 la probabilidad sube a 31,9 %, con σ = 0,8 baja a 4,1 % y con σ = 1,1 a 1,5 %. Un margen de 25 % en cada tarea (plan de 120 días) se cumple en el 83,5 %.

## Ejemplo

Ejemplo de [SE-P36-C001 — Modelos de calidad y atributos medibles](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c001-modelos-de-calidad-y-atributos-medibles/README.md) (sección «Ejemplo mínimo»):

La media es 158 ms (por debajo de 200) mientras que 2 de cada 100 peticiones tardan 3 s: el percentil 98 ya vale 100 y el 99 vale 3 000. Registra versión de Python, comando y salida; después añade un percentil 99 al criterio y comprueba que el objetivo deja de cumplirse.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **El informe dice «cumple» y hay quejas** — causa: ventana demasiado amplia o media como estadístico. Corrección: medir por ventana corta y con percentil. ([SE-P36-C001](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c001-modelos-de-calidad-y-atributos-medibles/README.md))
- **Se pide «p99.99» sin datos suficientes** — causa: el percentil no se puede estimar con pocas muestras. Corrección: calcular cuántas peticiones hacen falta para estimarlo. ([SE-P36-C001](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c001-modelos-de-calidad-y-atributos-medibles/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- **Dónde deja de valer:** un objetivo diario exige cientos de peticiones por día para estimar un p95 estable; con 20 peticiones diarias el percentil es ruido. ([SE-P36-C001](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c001-modelos-de-calidad-y-atributos-medibles/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P15-C004](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c004-lean-teoria-de-colas-y-limites-de-trabajo/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Percentil 85](./percentil-85.md), [Medición](../m/medicion.md), [Resultado](../r/resultado.md), [Valor](../v/valor.md), [Característica de calidad](../c/caracteristica-de-calidad.md), [Clase de referencia](../c/clase-de-referencia.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P15-C005 — Estimación por tamaño, rango y evidencia histórica](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c005-estimacion-por-tamano-rango-y-evidencia-historica/README.md) — [Parte 15](../../../classes/part-15-procesos-planificacion-y-estimacion/README.md), Procesos, planificación y estimación.
- [SE-P36-C001 — Modelos de calidad y atributos medibles](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c001-modelos-de-calidad-y-atributos-medibles/README.md) — [Parte 36](../../../classes/part-36-calidad-rendimiento-y-resiliencia/README.md), Calidad, rendimiento y resiliencia.
- [SE-P51-C006 — BPMN y DMN: procesos y decisiones ejecutables](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c006-bpmn-y-dmn-procesos-y-decisiones-ejecutables/README.md) — [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md), Arquitectura empresarial y de soluciones.

**También se usa en** (114 clases más lo mencionan; las que más):

[SE-P19-C007](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c007-rendimiento-web-y-presupuestos/README.md), [SE-P44-C005](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c005-estimacion-organizacional-y-compromisos/README.md), [SE-P15-C011](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c011-taller-planificar-bajo-incertidumbre-explicita/README.md), [SE-P15-C009](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c009-metricas-de-flujo-calidad-y-resultados/README.md), [SE-P12-C003](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c003-atributos-de-calidad-y-restricciones/README.md), [SE-P32-C009](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c009-replicacion-sharding-y-balanceo/README.md), [SE-P11-C002](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c002-costos-de-construccion-operacion-y-oportunidad/README.md), [SE-P12-C011](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c011-taller-reparar-requisitos-no-verificables/README.md).

**Aparece en los casos de estudio:** [Amazon](../../../casos/exito/amazon.md), [Discord](../../../casos/exito/discord.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html) — modelo de calidad del producto con nueve características; autoridad: organismo de normalización (texto completo de pago).
- [Google SRE: Service Level Objectives](https://sre.google/sre-book/service-level-objectives/) — indicadores, objetivos y percentiles; autoridad: Google, libro de ingeniería de confiabilidad.
- [Bass, Clements y Kazman, «Software Architecture in Practice»](https://www.sei.cmu.edu/library/software-architecture-in-practice-fourth-edition/) — escenarios de calidad y árbol de utilidad; autoridad: Software Engineering Institute.
- [Python: statistics](https://docs.python.org/3/library/statistics.html) — media, mediana y cuantiles usados en los experimentos; autoridad: documentación de Python.
- [Python: random](https://docs.python.org/3/library/random.html) — generador con semilla para reproducir las muestras; autoridad: documentación de Python.

---

[↑ Glosario](../../README.md) · [← Peor caso de ejecución](./peor-caso-de-ejecucion.md) · [Percentil 75 →](./percentil-75.md)
