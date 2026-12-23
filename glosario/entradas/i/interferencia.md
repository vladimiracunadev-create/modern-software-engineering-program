# Interferencia

[↑ Glosario](../../README.md) · [← Interfaz de secuencia](./interfaz-de-secuencia.md) · [Intermediario →](./intermediario.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 23](../../../classes/part-23-runtimes-y-plataformas-modernas/README.md)

## Definición

La **interferencia** es el efecto de una carga sobre la latencia o el éxito de otra que comparte recursos. Es el sentido de [SE-P30-C001](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c001-del-dato-operacional-al-analitico/README.md) (del dato operacional al analítico): una lectura larga puede bloquear escrituras. Dos usos más del programa comparten solo el nombre: en [SE-P36-C005](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c005-perfiles-benchmarks-y-errores-de-medicion/README.md), la actividad ajena al programa que contamina una medición (otro proceso, un cambio de frecuencia); en [SE-P23-C008](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c008-computacion-cuantica-para-ingenieros-de-software/README.md), en computación cuántica, la suma de amplitudes que se refuerzan o se cancelan. Esta entrada desarrolla el primero y menciona los otros para no confundirlos.

## Por qué importa

Cuando análisis y operación comparten la misma base, una consulta pesada degrada los pedidos reales. Reconocer la interferencia permite decidir si separar los sistemas vale su costo, o si basta una solución más barata.

## Cómo funciona

El mecanismo es competencia por un recurso: bloqueos, entrada/salida, memoria o CPU. Una consulta analítica que recorre muchas filas retiene recursos y retrasa las escrituras del sistema operacional.

[SE-P30-C001](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c001-del-dato-operacional-al-analitico/README.md) ordena las soluciones por costo creciente:

1. **Réplica de lectura o vista materializada:** resuelve la interferencia sin añadir procesos. No resuelve la historia (la réplica guarda solo el estado actual) ni la forma (recorre filas completas).
2. **Separación con una plataforma de datos:** compensa cuando se cumplen a la vez tres cosas: el volumen hace que las preguntas analíticas compitan con la operación; la historia se necesita y se está perdiendo; varias personas o sistemas piden los mismos números.

Si solo ocurre una, suele bastar una solución local. Una plataforma que no se usa es un costo mensual.

En mediciones ([SE-P36-C005](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c005-perfiles-benchmarks-y-errores-de-medicion/README.md)), la interferencia exige aislar el entorno y repetir para distinguir el efecto del ruido.

## Ejemplo

Un sistema de entregas con pocos miles de filas, preguntas poco frecuentes y un equipo que responde a mano no necesita una plataforma de datos ([SE-P30-C001](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c001-del-dato-operacional-al-analitico/README.md)). Ilustración propia: un informe mensual que tarda minutos y bloquea las escrituras justo al cierre de plazo se redirige a una réplica de lectura, con lo que la interferencia desaparece.

## Errores y confusiones comunes

- **Montar una plataforma analítica para un problema de interferencia pequeño.**
- **Creer que la réplica resuelve la necesidad de historia o agregados sobre años.**
- **Confundir el sentido de carga compartida con el de medición o el cuántico.**
- **Medir rendimiento mientras otra carga corre en el mismo equipo.**

## Límites y cuándo no aplica

La réplica retrasa los datos (lag) y no sirve cuando el análisis exige el último valor. Si el problema es una consulta mal escrita, separar sistemas no lo corrige. Las decisiones de [SE-P30-C001](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c001-del-dato-operacional-al-analitico/README.md) dependen del volumen real; los umbrales de la clase son criterios, no fronteras fijas.

## Relación con otros conceptos

- **Prerrequisito:** [Medición](../m/medicion.md).
- **Ver también:** [Actividad](../a/actividad.md), [Amplitud](../a/amplitud.md), [Efecto](../e/efecto.md), [Latencia](../l/latencia.md), [Capa](../c/capa.md), [Carga analítica](../c/carga-analitica.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P23-C008 — Computación cuántica para ingenieros de software](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c008-computacion-cuantica-para-ingenieros-de-software/README.md) — [Parte 23](../../../classes/part-23-runtimes-y-plataformas-modernas/README.md), Runtimes y plataformas modernas.
- [SE-P30-C001 — Del dato operacional al analítico](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c001-del-dato-operacional-al-analitico/README.md) — [Parte 30](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/README.md), Ingeniería de datos y plataformas de datos.
- [SE-P36-C005 — Perfiles, benchmarks y errores de medición](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c005-perfiles-benchmarks-y-errores-de-medicion/README.md) — [Parte 36](../../../classes/part-36-calidad-rendimiento-y-resiliencia/README.md), Calidad, rendimiento y resiliencia.

**También se usa en** (12 clases más lo mencionan; las que más):

[SE-P37-C007](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c007-rtos-y-planificacion-de-tiempo-real/README.md), [SE-P33-C002](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c002-maquinas-virtuales-contenedores-y-aislamiento/README.md), [SE-P22-C002](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c002-microcontroladores-perifericos-y-buses/README.md), [SE-P22-C004](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c004-sistemas-de-tiempo-real-y-deadlines/README.md), [SE-P03-C002](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c002-ethernet-wi-fi-direccionamiento-y-redes-locales/README.md), [SE-P10-C007](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c007-prototipos-experimentos-y-reduccion-de-incertidumbre/README.md), [SE-P25-C005](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c005-patrones-funcionales-reactivos-y-concurrentes/README.md), [SE-P07-C010](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c010-complejidad-empirica-benchmarks-y-perfiles/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Mytkowicz et al., «Producing wrong data without doing anything obviously wrong!»](https://doi.org/10.1145/1508244.1508275) — factores ocultos que invierten conclusiones de benchmarks; autoridad: ASPLOS 2009.
- [Kalibera y Jones, «Rigorous benchmarking in reasonable time»](https://doi.org/10.1145/2464157.2464160) — repeticiones, niveles y reporte de incertidumbre; autoridad: ISMM 2013.
- [Python: timeit](https://docs.python.org/3/library/timeit.html) — uso del mínimo y advertencias de medición; autoridad: documentación de Python.
- [Python: profile y cProfile](https://docs.python.org/3/library/profile.html) — perfilado determinista y su sobrecarga; autoridad: documentación de Python.
- [Python: functools.lru_cache](https://docs.python.org/3/library/functools.html#functools.lru_cache) — caché que puede distorsionar un benchmark; autoridad: documentación de Python.

---

[↑ Glosario](../../README.md) · [← Interfaz de secuencia](./interfaz-de-secuencia.md) · [Intermediario →](./intermediario.md)
