# Bloqueo mutuo

[↑ Glosario](../../README.md) · [← Bloqueo del estado](./bloqueo-del-estado.md) · [Blue-green →](./blue-green.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Situación en que dos o más hilos esperan cada uno un recurso que otro tiene.

Definición de trabajo de [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md).

## Por qué importa

En [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md), el tema «Bloqueo mutuo» importa porque dos cerrojos en orden opuesto pueden detener el programa.

## Cómo funciona

Según [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md):

Un **cerrojo** (`Lock`) permite que un solo hilo ejecute una sección crítica; los demás esperan. Se usa con `with` para que se libere aunque haya una excepción. Cuando un hilo necesita dos cerrojos puede ocurrir un **bloqueo mutuo** (*deadlock*): el hilo A tiene el cerrojo 1 y espera el 2, el hilo B tiene el 2 y espera el 1. Ninguno avanza y el programa no falla ni consume procesador: se queda parado.

## Ejemplo

Caso medido en la sección «Cerrojos y bloqueo mutuo» de [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md):

Un **cerrojo** (`Lock`) permite que un solo hilo ejecute una sección crítica; los demás esperan. Se usa con `with` para que se libere aunque haya una excepción. Cuando un hilo necesita dos cerrojos puede ocurrir un **bloqueo mutuo** (*deadlock*): el hilo A tiene el cerrojo 1 y espera el 2, el hilo B tiene el 2 y espera el 1. Ninguno avanza y el programa no falla ni consume procesador: se queda parado.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **El programa se queda parado sin error ni procesador** — causa: bloqueo mutuo por cerrojos en orden opuesto. Corrección: orden global de tomas y `timeout` en `acquire`. ([SE-P05-C015](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md))

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md)) son: Las definiciones son operativas para la CLI diagnóstica. La documentación de `threading` y de `asyncio` enlazada al final fija el comportamiento exacto de cada primitiva. Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió el rendimiento de ningún modelo de concurrencia, no se probaron procesos, memoria compartida ni CPython sin GIL, y los modelos de órdenes y de bloqueo usan dos hilos y pasos definidos por el autor.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C004](../../../classes/part-05-fundamentos-de-programacion/se-p05-c004-funciones-parametros-retorno-y-alcance/README.md), [SE-P05-C006](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md), [SE-P05-C011](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Hilo](../h/hilo.md), [Recurso](../r/recurso.md), [Carrera de datos](../c/carrera-de-datos.md), [Cerrojo](../c/cerrojo.md), [Concurrencia](../c/concurrencia.md), [Corrutina](../c/corrutina.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.

**También se usa en** (2 clases más lo mencionan; las que más):

[SE-P06-C009](../../../classes/part-06-paradigmas-de-programacion/se-p06-c009-programacion-concurrente-y-actores/README.md), [SE-P22-C004](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c004-sistemas-de-tiempo-real-y-deadlines/README.md).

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

[↑ Glosario](../../README.md) · [← Bloqueo del estado](./bloqueo-del-estado.md) · [Blue-green →](./blue-green.md)
