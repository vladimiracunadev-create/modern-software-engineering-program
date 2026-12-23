# Linealizabilidad

[↑ Glosario](../../README.md) · [← Línea base](./linea-base.md) · [Linealizable →](./linealizable.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md)

## Definición

Garantía de que cada operación parece ocurrir de forma instantánea entre su inicio y su fin, en un orden compatible con el tiempo real.

Definición de trabajo de [SE-P32-C006 — Consistencia, disponibilidad y particiones](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c006-consistencia-disponibilidad-y-particiones/README.md).

## Por qué importa

En [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md), el tema «Linealizabilidad» importa porque es la promesa que se puede exigir a un registro replicado: lo confirmado se ve después.

## Cómo funciona

Según [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md):

Herlihy y Wing definen la linealizabilidad para objetos concurrentes: cada operación parece ocurrir de forma instantánea en un punto entre su invocación y su respuesta, y el orden de esos puntos respeta el orden en tiempo real y la especificación secuencial del objeto. La causa de que sea la promesa útil es que coincide con la intuición de una sola copia: si una escritura terminó antes de que otra operación empezara, la segunda la ve. Si dos operaciones se solapan, el sistema puede ordenarlas de cualquier manera, pero debe elegir una y mantenerla para todos. El límite es que habla de un objeto cada vez: dos registros linealizables por separado no dan por sí solos una transacción sobre ambos, que es el terreno de `SE-P32-C013`.

Según [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md):

No. «Consistente» se usa para muchas cosas distintas. La linealizabilidad es una condición precisa sobre un objeto: orden total compatible con el tiempo real. Otros modelos, como la consistencia secuencial, exigen un orden total pero no que respete el tiempo real entre clientes distintos; son más débiles y por eso admiten lecturas viejas que la linealizabilidad prohíbe.

## Ejemplo

Ejemplo de [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md) (sección «Preguntas frecuentes»):

No. «Consistente» se usa para muchas cosas distintas. La linealizabilidad es una condición precisa sobre un objeto: orden total compatible con el tiempo real. Otros modelos, como la consistencia secuencial, exigen un orden total pero no que respete el tiempo real entre clientes distintos; son más débiles y por eso admiten lecturas viejas que la linealizabilidad prohíbe.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **El almacén «pasa» pero la lectura vieja llegó a producción** — causa: se comprueba que el valor existió, no su orden. Corrección: verificar linealizabilidad sobre la historia con tiempo real. ([SE-P32-C014](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Otros modelos, como la consistencia secuencial, exigen un orden total pero no que respete el tiempo real entre clientes distintos; son más débiles y por eso admiten lecturas viejas que la linealizabilidad prohíbe. ([SE-P32-C014](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md))
- El resultado es estrecho: habla de una partición real, de linealizabilidad y de disponibilidad total, y no dice nada sobre sistemas sin particiones ni sobre garantías más débiles. ([SE-P32-C006](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c006-consistencia-disponibilidad-y-particiones/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C007](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c007-replicacion-particion-y-distribucion/README.md), [SE-P32-C005](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c005-fallos-parciales-y-modelos-de-red/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Tiempo real](../t/tiempo-real.md), [Garantía](../g/garantia.md), [Instantánea](../i/instantanea.md), [Operación](../o/operacion.md), [Consistencia eventual](../c/consistencia-eventual.md), [Consistencia secuencial](../c/consistencia-secuencial.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P32-C006 — Consistencia, disponibilidad y particiones](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c006-consistencia-disponibilidad-y-particiones/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.
- [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

**También se usa en** (3 clases más lo mencionan; las que más):

[SE-P32-C015](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c015-taller-reproducir-una-carrera-y-un-fallo-parcial/README.md), [SE-P32-C013](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md), [SE-P32-C011](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Herlihy, M. P. y Wing, J. M., «Linearizability: A Correctness Condition for Concurrent Objects», ACM TOPLAS 12(3), 1990](https://cs.brown.edu/~mph/HerlihyW90/p463-herlihy.pdf) — definición de linealizabilidad; autoridad: autores del concepto (copia alojada por uno de ellos).
- [Jepsen: Consistency Models](https://jepsen.io/consistency) — mapa de modelos de consistencia, entre ellos la linealizabilidad y la secuencial; autoridad: Jepsen.
- [Knossos (repositorio)](https://github.com/jepsen-io/knossos) — verificador de linealizabilidad de Jepsen; autoridad: proyecto Jepsen.
- [Porcupine (repositorio)](https://github.com/anishathalye/porcupine) — verificador de linealizabilidad en Go; autoridad: autor del proyecto.
- [Lowe, G., «Testing for linearizability»](https://www.cs.ox.ac.uk/people/gavin.lowe/LinearizabilityTesting/paper.pdf) — verificación con memoria de estados; autoridad: autor y Universidad de Oxford.

---

[↑ Glosario](../../README.md) · [← Línea base](./linea-base.md) · [Linealizable →](./linealizable.md)
