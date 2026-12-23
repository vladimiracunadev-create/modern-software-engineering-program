# Cupo

[↑ Glosario](../../README.md) · [← Cuota](./cuota.md) · [Cursor →](./cursor.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md)

## Definición

Parte del saldo asignada a una réplica para que decida sola.

Definición de trabajo de [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md).

## Por qué importa

La clase donde se define, [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md), existe con este propósito: la clase existe para que dejes de resolver los conflictos de réplicas escribiendo «gana el último» por reflejo, y puedas elegir con evidencia entre coordinar (consenso, como en Raft), sobrescribir (último escritor gana) o diseñar el dato para que cualquier orden de mensajes converja (tipos de datos replicados sin conflicto, CRDT).

## Cómo funciona

Según [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md):

Una invariante local se comprueba con el estado de una réplica («el título tiene menos de 120 caracteres»). Una no local depende de lo que todas hayan hecho («el saldo no es negativo»). Un CRDT garantiza que las réplicas coincidan, no que cada decisión local fuera compatible con las demás: dos réplicas pueden aceptar retiros que juntos superan el saldo. Para protegerla hay que coordinar, aunque sea poco: repartir el saldo en cupos por réplica convierte una comprobación global en una local, a cambio de rechazar peticiones que el saldo total habría cubierto. El límite: reasignar cupos entre réplicas vuelve a pedir coordinación.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md):

La plataforma separa sus datos replicados en tres grupos: contadores de uso (entregas recibidas, visitas) como contadores G; etiquetas y listas de seguimiento como OR-Set, con una poda programada cuando todas las réplicas confirman haber visto una baja; y las notas y el saldo de créditos, que tienen invariantes no locales, como datos coordinados con un registro por consenso (`SE-P32-C011`). Cada tipo declara su `merge`, sus tres pruebas de leyes y qué intención protege.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **El saldo queda negativo** — causa: invariante no local sin coordinación. Corrección: cupos o consenso para esa operación. ([SE-P32-C012](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- El límite: reasignar cupos entre réplicas vuelve a pedir coordinación. ([SE-P32-C012](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P32-C009](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c009-replicacion-sharding-y-balanceo/README.md), [SE-P32-C011](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Réplica](../r/replica.md), [Asociativa](../a/asociativa.md), [Conmutativa](./conmutativa.md), [Convergencia](./convergencia.md), [Convergencia fuerte eventual](./convergencia-fuerte-eventual.md), [CRDT](./crdt.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

**También se usa en** (23 clases más lo mencionan; las que más):

[SE-P32-C015](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c015-taller-reproducir-una-carrera-y-un-fallo-parcial/README.md), [SE-P29-C003](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c003-transacciones-aislamiento-y-concurrencia/README.md), [SE-P32-C013](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md), [SE-P00-C001](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c001-software-sistemas-y-productos-fronteras-de-la-disciplina/README.md), [SE-P32-C003](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c003-actores-canales-y-structured-concurrency/README.md), [SE-P32-C010](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c010-caos-controlado-y-pruebas-de-distribucion/README.md), [SE-P29-C009](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c009-backups-restauracion-y-pruebas-de-recuperacion/README.md), [SE-P31-C005](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c005-outbox-inbox-sagas-y-compensacion/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «escrow».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Shapiro, M., Preguiça, N., Baquero, C. y Zawirski, M., «Conflict-free Replicated Data Types» (informe de investigación RR-7687, 2011, en HAL)](https://inria.hal.science/inria-00555588) — definición de CRDT, convergencia fuerte eventual, variantes por estado y por operaciones; autoridad: autores del concepto, repositorio HAL de Inria.
- [crdt.tech](https://crdt.tech/) — bibliografía e implementaciones sobre CRDT; autoridad: sitio de la comunidad (no es una norma).
- [Jepsen: Consistency Models](https://jepsen.io/consistency) — mapa de modelos de consistencia; autoridad: proyecto Jepsen.
- [Python: random](https://docs.python.org/3/library/random.html) — generador con semilla usado en el experimento; autoridad: Python Software Foundation.

---

[↑ Glosario](../../README.md) · [← Cuota](./cuota.md) · [Cursor →](./cursor.md)
