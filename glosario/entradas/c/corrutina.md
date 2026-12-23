# Corrutina

[↑ Glosario](../../README.md) · [← Corriente media](./corriente-media.md) · [Corte →](./corte.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Función que puede suspenderse en un `await` y reanudarse después, gestionada por un bucle de eventos.

Definición de trabajo de [SE-P32-C001 — Concurrencia, paralelismo y asincronía](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c001-concurrencia-paralelismo-y-asincronia/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md): Función que puede suspenderse en un `await` y reanudarse después.

## Por qué importa

La clase donde se define, [SE-P32-C001 — Concurrencia, paralelismo y asincronía](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c001-concurrencia-paralelismo-y-asincronia/README.md), existe con este propósito: la clase existe para que distingas tres ideas que se usan como sinónimos y resuelven problemas distintos: la concurrencia (varias cosas en curso a la vez), el paralelismo (varias cosas ejecutándose a la vez en hardware distinto) y la asincronía (un modo de escribir programas que esperan sin ocupar un hilo), y para que decidas cuál necesita un servicio antes de pagar su costo en complejidad.

## Cómo funciona

Según [SE-P32-C001 — Concurrencia, paralelismo y asincronía](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c001-concurrencia-paralelismo-y-asincronia/README.md):

En `asyncio` un solo hilo ejecuta un bucle de eventos; cada corrutina corre hasta el siguiente `await` y entrega el control al bucle, que elige otra lista para continuar. Es concurrencia sin intercalaciones arbitrarias: dos corrutinas solo se alternan en puntos de `await`, lo que elimina muchas carreras de la clase siguiente. El precio es la **cooperación**: si una corrutina calcula durante cuatrocientos milisegundos sin `await`, las demás, incluido el latido de salud, esperan. La asincronía no hace el cálculo más rápido ni usa más núcleos; hace barata la espera. Por eso conviene para servicios con mucha entrada y salida y por eso un cálculo pesado dentro del bucle es un defecto que no falla una prueba pequeña y sí falla en producción.

Según [SE-P32-C001 — Concurrencia, paralelismo y asincronía](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c001-concurrencia-paralelismo-y-asincronia/README.md):

El equipo del servicio de entregas clasifica sus tareas en una tabla antes de tocar el código: guardar el archivo (espera de disco), consultar el estado del curso (espera de red), calcular la similitud contra entregas anteriores (cálculo de 300 ms) y enviar el acuse (espera de red). Las tres esperas pasan a corrutinas con un límite de 50 conexiones simultáneas. El cálculo de similitud no se trocea dentro del bucle: se envía a un grupo de procesos de tamaño igual al número de núcleos menos uno, y el servicio sigue respondiendo mientras tanto. El latido de salud sale de una tarea propia que no comparte código con el cálculo.

## Ejemplo

Ejemplo de [SE-P32-C001 — Concurrencia, paralelismo y asincronía](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c001-concurrencia-paralelismo-y-asincronia/README.md) (sección «Ejemplo profesional»):

El equipo del servicio de entregas clasifica sus tareas en una tabla antes de tocar el código: guardar el archivo (espera de disco), consultar el estado del curso (espera de red), calcular la similitud contra entregas anteriores (cálculo de 300 ms) y enviar el acuse (espera de red). Las tres esperas pasan a corrutinas con un límite de 50 conexiones simultáneas. El cálculo de similitud no se trocea dentro del bucle: se envía a un grupo de procesos de tamaño igual al número de núcleos menos uno, y el servicio sigue respondiendo mientras tanto. El latido de salud sale de una tarea propia que no comparte código con el cálculo.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **El latido de salud se detiene a ratos** — causa: una corrutina calcula sin `await`. Corrección: trocear con `await` o sacar el cálculo del bucle. ([SE-P32-C001](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c001-concurrencia-paralelismo-y-asincronia/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- En `asyncio` un solo hilo ejecuta un bucle de eventos; cada corrutina corre hasta el siguiente `await` y entrega el control al bucle, que elige otra lista para continuar. ([SE-P32-C001](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c001-concurrencia-paralelismo-y-asincronia/README.md))
- Ambos solapan esperas; la ventaja de `async` es el costo por tarea: miles de corrutinas caben donde miles de hilos serían caros, y no hay intercalaciones arbitrarias entre `await`. ([SE-P32-C001](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c001-concurrencia-paralelismo-y-asincronia/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C004](../../../classes/part-05-fundamentos-de-programacion/se-p05-c004-funciones-parametros-retorno-y-alcance/README.md), [SE-P05-C006](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md), [SE-P05-C011](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Evento](../e/evento.md), [Función](../f/funcion.md), [Bloqueo mutuo](../b/bloqueo-mutuo.md), [Carrera de datos](./carrera-de-datos.md), [Cerrojo](./cerrojo.md), [Concurrencia](./concurrencia.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P32-C001 — Concurrencia, paralelismo y asincronía](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c001-concurrencia-paralelismo-y-asincronia/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

**También se usa en** (13 clases más lo mencionan; las que más):

[SE-P06-C007](../../../classes/part-06-paradigmas-de-programacion/se-p06-c007-programacion-orientada-a-eventos/README.md), [SE-P32-C003](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c003-actores-canales-y-structured-concurrency/README.md), [SE-P06-C001](../../../classes/part-06-paradigmas-de-programacion/se-p06-c001-programacion-imperativa-y-estado-mutable/README.md), [SE-P06-C002](../../../classes/part-06-paradigmas-de-programacion/se-p06-c002-programacion-procedural-y-descomposicion-funcional/README.md), [SE-P06-C003](../../../classes/part-06-paradigmas-de-programacion/se-p06-c003-orientacion-a-objetos-mensajes-y-encapsulacion/README.md), [SE-P06-C004](../../../classes/part-06-paradigmas-de-programacion/se-p06-c004-programacion-funcional-composicion-e-inmutabilidad/README.md), [SE-P06-C005](../../../classes/part-06-paradigmas-de-programacion/se-p06-c005-programacion-declarativa-y-basada-en-reglas/README.md), [SE-P06-C006](../../../classes/part-06-paradigmas-de-programacion/se-p06-c006-programacion-logica-y-resolucion/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Python: asyncio](https://docs.python.org/3/library/asyncio.html) — bucle de eventos y corrutinas; autoridad: documentación de Python.
- [Python: asyncio, corrutinas y tareas](https://docs.python.org/3/library/asyncio-task.html) — ejecución cooperativa y `sleep(0)`; autoridad: Python Software Foundation.
- [Python: desarrollo con asyncio](https://docs.python.org/3/library/asyncio-dev.html) — modo de depuración y código bloqueante; autoridad: documentación de Python.
- [Python: glosario](https://docs.python.org/3/glossary.html) — definición del bloqueo global del intérprete; autoridad: documentación de Python.
- [Python: concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html) — ejecutores de hilos y procesos; autoridad: documentación de Python.

---

[↑ Glosario](../../README.md) · [← Corriente media](./corriente-media.md) · [Corte →](./corte.md)
