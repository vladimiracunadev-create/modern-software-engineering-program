# OR-Set

[↑ Glosario](../../README.md) · [← Option value](./option-value.md) · [Oráculo →](./oraculo.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md)

## Definición

Conjunto en que cada alta lleva una etiqueta única y una baja elimina solo las etiquetas que había visto.

Definición de trabajo de [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md).

## Por qué importa

En [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md), el tema «Conjuntos OR-Set» importa porque muestran qué es «quitar solo lo visto» y su costo en metadatos.

## Cómo funciona

Según [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md):

Un conjunto con último-escritor-gana guarda por elemento una marca de alta y una de baja y decide por comparación. Un OR-Set (observado y eliminado) etiqueta cada alta con un identificador único; una baja elimina solo las etiquetas que la réplica que la ejecutó había visto. Si otra réplica añade el mismo elemento al mismo tiempo, su etiqueta nueva no estaba en la baja y sobrevive: «un alta concurrente gana». Esa semántica es una elección de diseño, no la verdad: otro diseño podría preferir que la baja gane. El costo es que las etiquetas eliminadas deben recordarse para que un estado viejo que aún las contiene no las resucite, así que los metadatos crecen hasta que se pueden podar.

Según [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md):

La plataforma separa sus datos replicados en tres grupos: contadores de uso (entregas recibidas, visitas) como contadores G; etiquetas y listas de seguimiento como OR-Set, con una poda programada cuando todas las réplicas confirman haber visto una baja; y las notas y el saldo de créditos, que tienen invariantes no locales, como datos coordinados con un registro por consenso (`SE-P32-C011`). Cada tipo declara su `merge`, sus tres pruebas de leyes y qué intención protege. Compara esta organización con la original en tres casos: dos incrementos concurrentes, una baja concurrente con un alta y un retiro que alcanzaba en cada réplica pero no en el total.

## Ejemplo

Ejemplo de [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md) (sección «Ejemplo mínimo»):

El fragmento implementa un contador G y un OR-Set de pocas líneas. Antes de ejecutarlo, predice qué valor ve cada réplica del contador tras recibir dos veces el mismo estado y si el elemento «p» sobrevive a una baja concurrente con un alta.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md)) son:

- **Faltan incrementos aunque las réplicas coinciden** — causa: se confunde convergencia con conservación. Corrección: un componente por réplica y unión por máximo.
- **Un contador crece al reenviar mensajes** — causa: unión no idempotente (suma). Corrección: máximo por componente o deduplicación por identificador.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Un OR-Set (observado y eliminado) etiqueta cada alta con un identificador único; una baja elimina solo las etiquetas que la réplica que la ejecutó había visto. ([SE-P32-C012](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P32-C009](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c009-replicacion-sharding-y-balanceo/README.md), [SE-P32-C011](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Baja](../b/baja.md), [Conjunto](../c/conjunto.md), [Etiqueta](../e/etiqueta.md), [Asociativa](../a/asociativa.md), [Conmutativa](../c/conmutativa.md), [Convergencia](../c/convergencia.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P32-C006](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c006-consistencia-disponibilidad-y-particiones/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Shapiro, M., Preguiça, N., Baquero, C. y Zawirski, M., «Conflict-free Replicated Data Types» (informe de investigación RR-7687, 2011, en HAL)](https://inria.hal.science/inria-00555588) — definición de CRDT, convergencia fuerte eventual, variantes por estado y por operaciones; autoridad: autores del concepto, repositorio HAL de Inria.
- [crdt.tech](https://crdt.tech/) — bibliografía e implementaciones sobre CRDT; autoridad: sitio de la comunidad (no es una norma).
- [Jepsen: Consistency Models](https://jepsen.io/consistency) — mapa de modelos de consistencia; autoridad: proyecto Jepsen.
- [Python: random](https://docs.python.org/3/library/random.html) — generador con semilla usado en el experimento; autoridad: Python Software Foundation.

---

[↑ Glosario](../../README.md) · [← Option value](./option-value.md) · [Oráculo →](./oraculo.md)
