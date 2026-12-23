# Outbox

[↑ Glosario](../../README.md) · [← Oscilación por supuesto](./oscilacion-por-supuesto.md) · [Outbox transaccional →](./outbox-transaccional.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md)

## Definición

Tabla en la que se escribe un mensaje junto con el cambio de datos para publicarlo después.

Definición de trabajo de [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md).

## Por qué importa

La clase donde se define, [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md), existe con este propósito: la clase existe para que, cuando una operación de negocio toque tres servicios con tres bases de datos, sepas elegir entre confirmar todo o nada con un protocolo de compromiso en dos fases (2PC) y encadenar transacciones locales con compensaciones (una saga), y sepas decir qué se paga en cada caso: espera y bloqueo en el primero, estados intermedios visibles y código de compensación en el segundo.

## Cómo funciona

Según [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md):

Un coordinador que se replica por consenso (la línea de Gray y Lamport, y de Raft como base) elimina el punto único de fallo: la decisión queda registrada en una mayoría y sobrevive a la caída de un nodo, a cambio de más mensajes. PostgreSQL expone `PREPARE TRANSACTION` para que un gestor externo lo use como primitiva de 2PC, y su propia documentación recomienda no usarlo desde aplicaciones. Para publicar un cambio y un mensaje sin transacción distribuida se usa una tabla de salida (*outbox*): el cambio y el mensaje se escriben en la misma transacción local, y un proceso publica después; la entrega es *al menos una vez*, de modo que el receptor debe ser idempotente.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md):

La plataforma de cursos usa una saga orquestada para la compra: reservar cupo, cobrar, crear matrícula, con compensaciones idempotentes (liberar cupo, reembolsar) identificadas por la clave de la compra. Entre sus bases de datos de pagos y de matrículas, que comparten un gestor de transacciones externo, mantiene un 2PC solo para la única operación en que un estado intermedio sería inaceptable: asignar la matrícula y descontar el último cupo.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md)) son:

- **Un cupo queda ocupado sin pago** — causa: se confirma en cada servicio sin preparar ni compensar. Corrección: preparar antes de confirmar o compensar el paso previo.
- **Filas bloqueadas tras reiniciar el coordinador** — causa: participantes preparados sin decisión. Corrección: registrar la decisión antes de enviarla y recuperar desde ese registro.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Para publicar un cambio y un mensaje sin transacción distribuida se usa una tabla de salida (*outbox*): el cambio y el mensaje se escriben en la misma transacción local, y un proceso publica después; la entrega es *al menos una vez*, de modo que el receptor debe ser idempotente. ([SE-P32-C013](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P32-C011](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md), [SE-P32-C012](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Acuerdo de compromiso](../a/acuerdo-de-compromiso.md), [Atomicidad](../a/atomicidad.md), [Compensación](../c/compensacion.md), [Coreografía](../c/coreografia.md), [En duda](../e/en-duda.md), [Orquestación](./orquestacion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

**También se usa en** (10 clases más lo mencionan; las que más):

[SE-P31-C005](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c005-outbox-inbox-sagas-y-compensacion/README.md), [SE-P31-C012](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c012-proyecto-flujo-integrado-tolerante-a-reintentos/README.md), [SE-P20-C001](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c001-responsabilidades-y-fronteras-del-backend/README.md), [SE-P31-C006](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c006-cdc-etl-elt-y-sincronizacion/README.md), [SE-P20-C017](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-proyecto-servicio-contractual-operable/README.md), [SE-P43-C008](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c008-compatibilidad-coexistencia-y-doble-escritura/README.md), [SE-P20-C007](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c007-jobs-colas-y-procesamiento-diferido/README.md), [SE-P31-C004](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c004-entrega-orden-duplicacion-y-semanticas/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [PostgreSQL: PREPARE TRANSACTION](https://www.postgresql.org/docs/current/sql-prepare-transaction.html) — primitiva de compromiso en dos fases y sus avisos de uso; autoridad: proyecto PostgreSQL.
- [microservices.io: Saga](https://microservices.io/patterns/data/saga.html) — coreografía y orquestación y transacciones compensatorias; autoridad: Chris Richardson (patrón técnico, no norma).
- [Microsoft Learn: Saga distributed transactions pattern](https://learn.microsoft.com/en-us/azure/architecture/reference-architectures/saga/saga) — la saga como alternativa a la transacción distribuida; autoridad: Microsoft.
- [Raft: In Search of an Understandable Consensus Algorithm](https://raft.github.io/raft.pdf) — registro replicado por mayoría como base de un coordinador tolerante a fallos; autoridad: Ongaro y Ousterhout.

---

[↑ Glosario](../../README.md) · [← Oscilación por supuesto](./oscilacion-por-supuesto.md) · [Outbox transaccional →](./outbox-transaccional.md)
