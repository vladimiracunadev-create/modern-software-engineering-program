# CRDT

[↑ Glosario](../../README.md) · [← CRC](./crc.md) · [Creador →](./creador.md)

> **Tipo:** sigla · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md)

## Definición

Tipo de dato replicado cuya unión cumple las tres leyes y por ello converge sin coordinación.

Definición de trabajo de [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P32-C006 — Consistencia, disponibilidad y particiones](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c006-consistencia-disponibilidad-y-particiones/README.md): Tipo de dato replicado cuyas copias convergen sin coordinación porque sus operaciones conmutan.

## Por qué importa

La clase donde se define, [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md), existe con este propósito: la clase existe para que dejes de resolver los conflictos de réplicas escribiendo «gana el último» por reflejo, y puedas elegir con evidencia entre coordinar (consenso, como en Raft), sobrescribir (último escritor gana) o diseñar el dato para que cualquier orden de mensajes converja (tipos de datos replicados sin conflicto, CRDT).

## Cómo funciona

Según [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md):

Un CRDT basado en estado define un conjunto de estados con una unión `merge(a, b)` que debe cumplir tres leyes: conmutativa (`merge(a,b) = merge(b,a)`), asociativa (`merge(merge(a,b),c) = merge(a,merge(b,c))`) e idempotente (`merge(a,a) = a`). La causa de pedirlas es la red: el desorden exige la conmutatividad y la asociatividad, los reenvíos exigen la idempotencia. Con ellas, cualquier orden y cualquier cantidad de copias de los mismos estados dan el mismo resultado. Un ejemplo de lo que falla: sumar los estados como unión no es idempotente, porque recibir el mismo estado dos veces lo cuenta dos veces. El límite: comprobar las leyes con muestras aleatorias detecta defectos, no demuestra su ausencia.

Según [SE-P32-C006 — Consistencia, disponibilidad y particiones](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c006-consistencia-disponibilidad-y-particiones/README.md):

Si ambos lados aceptaron escrituras, al volver la red hay que **reconciliar**. La regla más simple, «gana la versión más reciente», descarta el trabajo del otro lado. Los **tipos de datos replicados sin conflicto** (CRDT) evitan perder trabajo cuando las operaciones conmutan: un contador por réplica se suma, un conjunto de solo añadir se une. Pero la fusión no es mágica: si un lado borra un elemento y el otro lo conserva, la unión simple lo resucita; un contador que admite restas y límites (un cupo) no se puede fusionar sin coordinación. La reparación debe diseñarse con los datos, antes de que ocurra la partición.

## Ejemplo

Caso medido en la sección «Saldo no negativo: lo que un CRDT no protege» de [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md):

Se simulan 1 000 cuentas con 100 unidades de saldo y entre 3 y 6 retiros de 20 a 60 unidades que llegan a réplicas al azar, con sincronización parcial del 30 %. Cada réplica con contador PN acepta un retiro si, con lo que ella sabe, el saldo alcanza; el diseño alternativo reparte el saldo en tres cupos fijos.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md)) son:

- **Faltan incrementos aunque las réplicas coinciden** — causa: se confunde convergencia con conservación. Corrección: un componente por réplica y unión por máximo.
- **Un contador crece al reenviar mensajes** — causa: unión no idempotente (suma). Corrección: máximo por componente o deduplicación por identificador.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Un CRDT garantiza que las réplicas coincidan, no que cada decisión local fuera compatible con las demás: dos réplicas pueden aceptar retiros que juntos superan el saldo. ([SE-P32-C012](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C007](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c007-replicacion-particion-y-distribucion/README.md), [SE-P32-C005](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c005-fallos-parciales-y-modelos-de-red/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Operación](../o/operacion.md), [Tipo](../t/tipo.md), [Unión](../u/union.md), [Asociativa](../a/asociativa.md), [Conmutativa](./conmutativa.md), [Consistencia eventual](./consistencia-eventual.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P32-C006 — Consistencia, disponibilidad y particiones](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c006-consistencia-disponibilidad-y-particiones/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.
- [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

**También se usa en** (3 clases más lo mencionan; las que más):

[SE-P32-C011](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md), [SE-P32-C013](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md), [SE-P32-C014](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Shapiro, M., Preguiça, N., Baquero, C. y Zawirski, M., «Conflict-free Replicated Data Types» (informe de investigación RR-7687, 2011, en HAL)](https://inria.hal.science/inria-00555588) — definición de CRDT, convergencia fuerte eventual, variantes por estado y por operaciones; autoridad: autores del concepto, repositorio HAL de Inria.
- [crdt.tech](https://crdt.tech/) — bibliografía e implementaciones sobre CRDT; autoridad: sitio de la comunidad (no es una norma).
- [Jepsen: Consistency Models](https://jepsen.io/consistency) — mapa de modelos de consistencia; autoridad: proyecto Jepsen.
- [Python: random](https://docs.python.org/3/library/random.html) — generador con semilla usado en el experimento; autoridad: Python Software Foundation.
- [Gilbert y Lynch, «Brewer's conjecture…»](https://doi.org/10.1145/564585.564601) — el resultado formal; autoridad: artículo original (2002).

---

[↑ Glosario](../../README.md) · [← CRC](./crc.md) · [Creador →](./creador.md)
