# Cerrojo

[↑ Glosario](../../README.md) · [← Ceremonia ritual](./ceremonia-ritual.md) · [Certificación de origen →](./certificacion-de-origen.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Objeto que permite que un solo hilo entre a una sección crítica.

Definición de trabajo de [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md).

## Por qué importa

En [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md), el tema «Cerrojos» importa porque eliminan la carrera pero cuestan espera y riesgo de bloqueo.

## Cómo funciona

Según [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md):

Como los órdenes reales dependen de la planificación del sistema, el experimento los **enumera todos** en un modelo: dos hilos, cada uno con *k* incrementos, y cada incremento dividido en dos pasos (leer, escribir). Se generaron todos los entrelazados posibles de los pasos y se ejecutó cada uno. Con *k* = 1 hay 6 órdenes: 2 terminan en 2 (correcto) y 4 en 1. Con *k* = 2 hay **70**: **6** terminan en 4 (correcto), **32** en 3 y **32** en 2. Con *k* = 3 hay 924 órdenes: 20 terminan en 6 (correcto), y el resto en valores de 2 a 5 (8 en 2, 300 en 3, 416 en 4, 180 en 5).

Según [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md):

La CLI diagnóstica ejecuta sus ocho pruebas de red en un `ThreadPoolExecutor` y recoge los resultados con `as_completed` en el hilo principal, que es el único que modifica el informe; no hay contador compartido ni cerrojo. Para la caché de resultados DNS se usa un único cerrojo con la sección crítica de dos líneas, y la regla del equipo dice que nunca se toma otro cerrojo mientras se tiene este. Una variante con `asyncio` usa una `asyncio.Queue(maxsize=16)` entre el lector del plan y los ejecutores, de modo que un plan de miles de objetivos no se carga entero en memoria. Las pruebas esperan eventos (`threading.Event`) y no `time.sleep`, y una enumeración de órdenes de las dos secciones críticas documenta por qué son suficientes.

## Ejemplo

Ejemplo de [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md) (sección «Ejemplo profesional»):

La CLI diagnóstica ejecuta sus ocho pruebas de red en un `ThreadPoolExecutor` y recoge los resultados con `as_completed` en el hilo principal, que es el único que modifica el informe; no hay contador compartido ni cerrojo. Para la caché de resultados DNS se usa un único cerrojo con la sección crítica de dos líneas, y la regla del equipo dice que nunca se toma otro cerrojo mientras se tiene este. Una variante con `asyncio` usa una `asyncio.Queue(maxsize=16)` entre el lector del plan y los ejecutores, de modo que un plan de miles de objetivos no se carga entero en memoria.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Un contador compartido pierde actualizaciones** — causa: operación compuesta sin sincronización. Corrección: cerrojo, o un solo dueño con cola. ([SE-P05-C015](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md))
- **El programa se queda parado sin error ni procesador** — causa: bloqueo mutuo por cerrojos en orden opuesto. Corrección: orden global de tomas y `timeout` en `acquire`. ([SE-P05-C015](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- **Cómo leer la figura.** Cada grupo es un valor final posible del contador con *k* = 2; la barra coral cuenta los órdenes sin cerrojo que terminan ahí y la verde, los de la versión protegida. ([SE-P05-C015](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C004](../../../classes/part-05-fundamentos-de-programacion/se-p05-c004-funciones-parametros-retorno-y-alcance/README.md), [SE-P05-C006](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md), [SE-P05-C011](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Sección crítica](../s/seccion-critica.md), [Hilo](../h/hilo.md), [Objeto](../o/objeto.md), [Bloqueo mutuo](../b/bloqueo-mutuo.md), [Carrera de datos](./carrera-de-datos.md), [Concurrencia](./concurrencia.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.

**También se usa en** (10 clases más lo mencionan; las que más):

[SE-P32-C002](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c002-memoria-compartida-locks-y-condiciones-de-carrera/README.md), [SE-P32-C013](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md), [SE-P06-C009](../../../classes/part-06-paradigmas-de-programacion/se-p06-c009-programacion-concurrente-y-actores/README.md), [SE-P32-C007](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c007-consenso-eleccion-y-coordinacion/README.md), [SE-P32-C003](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c003-actores-canales-y-structured-concurrency/README.md), [SE-P32-C015](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c015-taller-reproducir-una-carrera-y-un-fallo-parcial/README.md), [SE-P13-C005](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c005-maquinas-de-estado-y-model-checking-introductorio/README.md), [SE-P32-C001](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c001-concurrencia-paralelismo-y-asincronia/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «Cerrojos».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Python: threading](https://docs.python.org/3/library/threading.html) — hilos, cerrojos y primitivas de sincronización; autoridad: Python Software Foundation.
- [Python: preguntas frecuentes de la biblioteca](https://docs.python.org/3/faq/library.html) — qué mutaciones de valores compartidos son seguras entre hilos; autoridad: Python Software Foundation.
- [Python: glosario (bloqueo global del intérprete)](https://docs.python.org/3/glossary.html) — qué es el GIL y qué implica; autoridad: Python Software Foundation.
- [PEP 703: Making the Global Interpreter Lock Optional in CPython](https://peps.python.org/pep-0703/) — compilación opcional sin GIL y sus consecuencias; autoridad: Python Software Foundation.
- [Python: asyncio, corrutinas y tareas](https://docs.python.org/3/library/asyncio-task.html) — ejecución cooperativa y `sleep(0)`; autoridad: Python Software Foundation.

---

[↑ Glosario](../../README.md) · [← Ceremonia ritual](./ceremonia-ritual.md) · [Certificación de origen →](./certificacion-de-origen.md)
