# En duda

[↑ Glosario](../../README.md) · [← Empaquetado](./empaquetado.md) · [Encadenado →](./encadenado.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md)

## Definición

Estado de un participante preparado que no conoce la decisión.

Definición de trabajo de [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md).

## Por qué importa

En [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md), el tema «Estado en duda y bloqueo» importa porque explica los cerrojos retenidos horas tras una caída.

## Cómo funciona

Según [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md):

Un participante preparado que no oye al coordinador está **en duda**: no puede abortar (quizá otro ya confirmó) ni confirmar (quizá otro votó «no»). Puede preguntar a los demás participantes (**terminación cooperativa**): si alguno no recibió «preparar», o votó «no», o ya conoce la decisión, el resto se resuelve. Si todos están preparados y nadie conoce la decisión, solo el coordinador puede resolverlo, y los cerrojos siguen retenidos hasta que vuelva. Es el motivo de que 2PC se llame *bloqueante*. Cuando el coordinador no tiene decisión registrada al recuperarse, la **presunción de aborto** permite abortar sin más; cuando la tiene, debe reenviarla.

## Ejemplo

Caso medido en la sección «Estado en duda y bloqueo» de [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md):

Un participante preparado que no oye al coordinador está **en duda**: no puede abortar (quizá otro ya confirmó) ni confirmar (quizá otro votó «no»). Puede preguntar a los demás participantes (**terminación cooperativa**): si alguno no recibió «preparar», o votó «no», o ya conoce la decisión, el resto se resuelve. Si todos están preparados y nadie conoce la decisión, solo el coordinador puede resolverlo, y los cerrojos siguen retenidos hasta que vuelva. Es el motivo de que 2PC se llame *bloqueante*.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md)) son:

- **Un cupo queda ocupado sin pago** — causa: se confirma en cada servicio sin preparar ni compensar. Corrección: preparar antes de confirmar o compensar el paso previo.
- **Filas bloqueadas tras reiniciar el coordinador** — causa: participantes preparados sin decisión. Corrección: registrar la decisión antes de enviarla y recuperar desde ese registro.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Un participante preparado que no oye al coordinador está **en duda**: no puede abortar (quizá otro ya confirmó) ni confirmar (quizá otro votó «no»). ([SE-P32-C013](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P32-C011](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md), [SE-P32-C012](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Estado](./estado.md), [Preparado](../p/preparado.md), [Acuerdo de compromiso](../a/acuerdo-de-compromiso.md), [Atomicidad](../a/atomicidad.md), [Compensación](../c/compensacion.md), [Coreografía](../c/coreografia.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

**También se usa en** (5 clases más lo mencionan; las que más):

[SE-P32-C011](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md), [SE-P10-C008](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c008-priorizacion-por-valor-riesgo-y-aprendizaje/README.md), [SE-P26-C012](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c012-proyecto-catalogo-de-patrones-de-un-sistema-real/README.md), [SE-P30-C011](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c011-taller-reparar-un-pipeline-defectuoso/README.md), [SE-P35-C010](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c010-flakiness-diagnostico-y-mantenimiento/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [PostgreSQL: PREPARE TRANSACTION](https://www.postgresql.org/docs/current/sql-prepare-transaction.html) — primitiva de compromiso en dos fases y sus avisos de uso; autoridad: proyecto PostgreSQL.
- [microservices.io: Saga](https://microservices.io/patterns/data/saga.html) — coreografía y orquestación y transacciones compensatorias; autoridad: Chris Richardson (patrón técnico, no norma).
- [Microsoft Learn: Saga distributed transactions pattern](https://learn.microsoft.com/en-us/azure/architecture/reference-architectures/saga/saga) — la saga como alternativa a la transacción distribuida; autoridad: Microsoft.
- [Raft: In Search of an Understandable Consensus Algorithm](https://raft.github.io/raft.pdf) — registro replicado por mayoría como base de un coordinador tolerante a fallos; autoridad: Ongaro y Ousterhout.

---

[↑ Glosario](../../README.md) · [← Empaquetado](./empaquetado.md) · [Encadenado →](./encadenado.md)
