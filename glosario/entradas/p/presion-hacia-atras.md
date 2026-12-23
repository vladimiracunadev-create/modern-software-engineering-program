# Presión hacia atrás

[↑ Glosario](../../README.md) · [← Prerelease y metadata](./prerelease-y-metadata.md) · [Presunción de aborto →](./presuncion-de-aborto.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Mecanismo que hace esperar al productor cuando el consumidor no da abasto.

Definición de trabajo de [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md).

## Por qué importa

En [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md), el tema «Colas y presión hacia atrás» importa porque un productor sin límite acumula trabajo y memoria.

## Cómo funciona

[SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: Las definiciones son operativas para la CLI diagnóstica. La documentación de `threading` y de `asyncio` enlazada al final fija el comportamiento exacto de cada primitiva.

## Ejemplo

Caso medido en la sección «Colas y presión hacia atrás» de [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md):

Cuando un productor genera trabajo más rápido que un consumidor lo procesa, la cola entre ambos crece. Una cola **sin límite** acepta todo y la memoria absorbe la diferencia; una cola **con límite** hace esperar al productor cuando está llena (en `asyncio.Queue(maxsize=n)`, `put` espera): la lentitud del consumidor se propaga hacia atrás en lugar de acumularse. En el experimento, un productor de 10 elementos y un consumidor que cede en cada uno: sin límite la profundidad máxima llegó a **10** elementos, con límite 2 llegó a **2**.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **La memoria crece con un productor rápido** — causa: cola sin límite. Corrección: `maxsize` y presión hacia atrás. ([SE-P05-C015](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md))

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md)) son: Las definiciones son operativas para la CLI diagnóstica. La documentación de `threading` y de `asyncio` enlazada al final fija el comportamiento exacto de cada primitiva. Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió el rendimiento de ningún modelo de concurrencia, no se probaron procesos, memoria compartida ni CPython sin GIL, y los modelos de órdenes y de bloqueo usan dos hilos y pasos definidos por el autor.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C004](../../../classes/part-05-fundamentos-de-programacion/se-p05-c004-funciones-parametros-retorno-y-alcance/README.md), [SE-P05-C006](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md), [SE-P05-C011](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Mecanismo](../m/mecanismo.md), [Bloqueo mutuo](../b/bloqueo-mutuo.md), [Carrera de datos](../c/carrera-de-datos.md), [Cerrojo](../c/cerrojo.md), [Concurrencia](../c/concurrencia.md), [Corrutina](../c/corrutina.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P26-C009](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c009-resiliencia-bulkhead-sidecar-ambassador-y-degradacion/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Python: threading](https://docs.python.org/3/library/threading.html) — hilos, cerrojos y primitivas de sincronización; autoridad: Python Software Foundation.
- [Python: preguntas frecuentes de la biblioteca](https://docs.python.org/3/faq/library.html) — qué mutaciones de valores compartidos son seguras entre hilos; autoridad: Python Software Foundation.
- [Python: glosario (bloqueo global del intérprete)](https://docs.python.org/3/glossary.html) — qué es el GIL y qué implica; autoridad: Python Software Foundation.
- [PEP 703: Making the Global Interpreter Lock Optional in CPython](https://peps.python.org/pep-0703/) — compilación opcional sin GIL y sus consecuencias; autoridad: Python Software Foundation.
- [Python: asyncio, corrutinas y tareas](https://docs.python.org/3/library/asyncio-task.html) — ejecución cooperativa y `sleep(0)`; autoridad: Python Software Foundation.

---

[↑ Glosario](../../README.md) · [← Prerelease y metadata](./prerelease-y-metadata.md) · [Presunción de aborto →](./presuncion-de-aborto.md)
