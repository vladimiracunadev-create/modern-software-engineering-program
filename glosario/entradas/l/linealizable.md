# Linealizable

[↑ Glosario](../../README.md) · [← Linealizabilidad](./linealizabilidad.md) · [Linter →](./linter.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md)

## Definición

Historia para la que existe un orden total de las operaciones, que respeta el tiempo real y la especificación secuencial del objeto.

Definición de trabajo de [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md).

## Por qué importa

La clase donde se define, [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md), existe con este propósito: la clase existe para que dejes de afirmar «el almacén es consistente» por haber leído su documentación o por haber visto pasar unas pruebas, y empieces a comprobarlo: generar historias de operaciones concurrentes con fallos inyectados, registrar qué se invocó y qué se respondió, y preguntar a un verificador si existe algún orden único, compatible con el tiempo real, que explique lo observado.

## Cómo funciona

Según [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md):

Herlihy y Wing definen la linealizabilidad para objetos concurrentes: cada operación parece ocurrir de forma instantánea en un punto entre su invocación y su respuesta, y el orden de esos puntos respeta el orden en tiempo real y la especificación secuencial del objeto. La causa de que sea la promesa útil es que coincide con la intuición de una sola copia: si una escritura terminó antes de que otra operación empezara, la segunda la ve. Si dos operaciones se solapan, el sistema puede ordenarlas de cualquier manera, pero debe elegir una y mantenerla para todos. El límite es que habla de un objeto cada vez: dos registros linealizables por separado no dan por sí solos una transacción sobre ambos, que es el terreno de `SE-P32-C013`.

Según [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md):

Reproduce el fallo de la clase: **una comprobación de valores deja pasar un almacén que viola el orden**. Activa el almacén `lectura_vieja` (20 % de las lecturas devuelven un valor de hasta 12 pasos atrás) y compara los dos chequeos. **Síntoma:** la comprobación débil informa 0 de 1 500 historias con problema, mientras 1 406 contienen una lectura distinta del valor actual. **Hipótesis rivales:** (a) las lecturas viejas no ocurren; (b) ocurren pero el chequeo no mira el orden. **Prueba:** ejecuta el verificador sobre las mismas historias y obtén 962 no linealizables. **Causa:** el chequeo débil ignora el tiempo real, así que acepta valores reales en un orden imposible. **Corrección:** sustituirlo por el verificador y conservar el débil solo como filtro rápido.

## Ejemplo

Ejemplo de [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md) (sección «Caso conductor»):

La plataforma de entregas guarda la nota y el plazo de cada estudiante en tres réplicas (`SE-P32-C009`) con consenso para el líder (`SE-P32-C011`). Ahora se comprueba la promesa: se registran las lecturas y escrituras del portal durante un calendario de caos (`SE-P32-C010`) y se verifica cada historia. Cambia después una sola decisión, permitir lecturas desde cualquier réplica, y revisa qué parte de la historia deja de ser linealizable. Recupera `SE-P32-C015`: el taller reproduce una carrera con un calendario fijo; esta clase explica con una medida por qué algunas anomalías aparecen en muchas historias y otras casi en ninguna.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md)) son:

- **El almacén «pasa» pero la lectura vieja llegó a producción** — causa: se comprueba que el valor existió, no su orden. Corrección: verificar linealizabilidad sobre la historia con tiempo real.
- **El verificador condena un almacén correcto** — causa: se registró el instante de aplicación en lugar de invocación y respuesta. Corrección: registrar solo lo que ve el cliente.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- El límite es que habla de un objeto cada vez: dos registros linealizables por separado no dan por sí solos una transacción sobre ambos, que es el terreno de `SE-P32-C013`. ([SE-P32-C014](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md))
- **Prueba:** ejecuta el verificador sobre las mismas historias y obtén 962 no linealizables. ([SE-P32-C014](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P32-C011](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md), [SE-P32-C013](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Orden total](../o/orden-total.md), [Tiempo real](../t/tiempo-real.md), [Especificación](../e/especificacion.md), [Historia](../h/historia.md), [Consistencia secuencial](../c/consistencia-secuencial.md), [Historia mínima](../h/historia-minima.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P32-C006](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c006-consistencia-disponibilidad-y-particiones/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Herlihy, M. P. y Wing, J. M., «Linearizability: A Correctness Condition for Concurrent Objects», ACM TOPLAS 12(3), 1990](https://cs.brown.edu/~mph/HerlihyW90/p463-herlihy.pdf) — definición de linealizabilidad; autoridad: autores del concepto (copia alojada por uno de ellos).
- [Lowe, G., «Testing for linearizability»](https://www.cs.ox.ac.uk/people/gavin.lowe/LinearizabilityTesting/paper.pdf) — verificación con memoria de estados; autoridad: autor y Universidad de Oxford.
- [Jepsen: Analyses](https://jepsen.io/analyses) — análisis publicados de sistemas distribuidos con el método; autoridad: Jepsen.
- [Jepsen: Consistency Models](https://jepsen.io/consistency) — mapa de modelos de consistencia, entre ellos la linealizabilidad y la secuencial; autoridad: Jepsen.
- [Jepsen (repositorio)](https://github.com/jepsen-io/jepsen) — marco de pruebas con generadores y nemesis; autoridad: proyecto Jepsen.

---

[↑ Glosario](../../README.md) · [← Linealizabilidad](./linealizabilidad.md) · [Linter →](./linter.md)
