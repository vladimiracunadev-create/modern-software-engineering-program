# Tiempo real

[↑ Glosario](../../README.md) · [← Tiempo hasta detectar](./tiempo-hasta-detectar.md) · [Tiempo, plazos y zonas →](./tiempo-plazos-y-zonas.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md)

## Definición

Orden en que los clientes observan que una operación termina antes de que otra empiece.

Definición de trabajo de [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md).

## Por qué importa

La clase donde se define, [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md), existe con este propósito: la clase existe para que dejes de afirmar «el almacén es consistente» por haber leído su documentación o por haber visto pasar unas pruebas, y empieces a comprobarlo: generar historias de operaciones concurrentes con fallos inyectados, registrar qué se invocó y qué se respondió, y preguntar a un verificador si existe algún orden único, compatible con el tiempo real, que explique lo observado.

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

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P32-C011](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md), [SE-P32-C013](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Operación](../o/operacion.md), [Consistencia secuencial](../c/consistencia-secuencial.md), [Historia](../h/historia.md), [Historia mínima](../h/historia-minima.md), [Linealizabilidad](../l/linealizabilidad.md), [Linealizable](../l/linealizable.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

**También se usa en** (35 clases más lo mencionan; las que más):

[SE-P22-C004](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c004-sistemas-de-tiempo-real-y-deadlines/README.md), [SE-P37-C007](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c007-rtos-y-planificacion-de-tiempo-real/README.md), [SE-P24-C004](../../../classes/part-24-software-especializado-y-dominios/se-p24-c004-videojuegos-loops-entidades-y-simulacion/README.md), [SE-P03-C008](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c008-proxies-balanceadores-gateways-y-cdn/README.md), [SE-P32-C006](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c006-consistencia-disponibilidad-y-particiones/README.md), [SE-P37-C010](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c010-verificacion-y-cobertura-mc-dc-hil-y-sil/README.md), [SE-P38-C002](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c002-identidad-autenticacion-y-sesiones/README.md), [SE-P03-C009](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c009-sockets-conexiones-persistentes-y-tiempo-real/README.md).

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

[↑ Glosario](../../README.md) · [← Tiempo hasta detectar](./tiempo-hasta-detectar.md) · [Tiempo, plazos y zonas →](./tiempo-plazos-y-zonas.md)
