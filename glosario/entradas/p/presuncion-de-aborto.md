# Presunción de aborto

[↑ Glosario](../../README.md) · [← Presión hacia atrás](./presion-hacia-atras.md) · [Presupuesto →](./presupuesto.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md)

## Definición

Regla por la que un coordinador sin decisión registrada aborta al recuperarse.

Definición de trabajo de [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md).

## Por qué importa

En [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md), el tema «Terminación cooperativa y presunción de aborto» importa porque reduce el bloqueo pero no lo elimina.

## Cómo funciona

Según [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md):

Un participante preparado que no oye al coordinador está **en duda**: no puede abortar (quizá otro ya confirmó) ni confirmar (quizá otro votó «no»). Puede preguntar a los demás participantes (**terminación cooperativa**): si alguno no recibió «preparar», o votó «no», o ya conoce la decisión, el resto se resuelve. Si todos están preparados y nadie conoce la decisión, solo el coordinador puede resolverlo, y los cerrojos siguen retenidos hasta que vuelva. Es el motivo de que 2PC se llame *bloqueante*. Cuando el coordinador no tiene decisión registrada al recuperarse, la **presunción de aborto** permite abortar sin más; cuando la tiene, debe reenviarla.

Según [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md):

Reproduce el fallo de la clase: **el coordinador cae tras recoger los votos y antes de enviar la decisión**. Ejecuta el ejemplo mínimo con `caer_tras_votos=True`. **Síntoma:** los tres participantes quedan en `preparado` y las filas siguen retenidas. **Hipótesis rivales:** (a) un participante falló; (b) el coordinador cayó antes de decidir. **Prueba:** consulta los estados: ninguno abortó y ninguno confirmó, y los tres votaron «sí». **Causa:** no hay decisión conocida y nadie puede inferirla. **Corrección:** recuperar el coordinador (que reenvía la decisión o aplica la presunción de aborto si no registró ninguna) o replicar su registro por consenso. **Regresión:** una prueba que cae el coordinador en cada punto de la tabla y comprueba que, al volver, todos terminan en el mismo estado.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md):

La plataforma de cursos usa una saga orquestada para la compra: reservar cupo, cobrar, crear matrícula, con compensaciones idempotentes (liberar cupo, reembolsar) identificadas por la clave de la compra. Entre sus bases de datos de pagos y de matrículas, que comparten un gestor de transacciones externo, mantiene un 2PC solo para la única operación en que un estado intermedio sería inaceptable: asignar la matrícula y descontar el último cupo.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md)) son:

- **Un cupo queda ocupado sin pago** — causa: se confirma en cada servicio sin preparar ni compensar. Corrección: preparar antes de confirmar o compensar el paso previo.
- **Filas bloqueadas tras reiniciar el coordinador** — causa: participantes preparados sin decisión. Corrección: registrar la decisión antes de enviarla y recuperar desde ese registro.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Cuando el coordinador no tiene decisión registrada al recuperarse, la **presunción de aborto** permite abortar sin más; cuando la tiene, debe reenviarla. ([SE-P32-C013](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md))
- **Corrección:** recuperar el coordinador (que reenvía la decisión o aplica la presunción de aborto si no registró ninguna) o replicar su registro por consenso. ([SE-P32-C013](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P32-C011](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md), [SE-P32-C012](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Regla](../r/regla.md), [Acuerdo de compromiso](../a/acuerdo-de-compromiso.md), [Atomicidad](../a/atomicidad.md), [Compensación](../c/compensacion.md), [Coreografía](../c/coreografia.md), [En duda](../e/en-duda.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [PostgreSQL: PREPARE TRANSACTION](https://www.postgresql.org/docs/current/sql-prepare-transaction.html) — primitiva de compromiso en dos fases y sus avisos de uso; autoridad: proyecto PostgreSQL.
- [microservices.io: Saga](https://microservices.io/patterns/data/saga.html) — coreografía y orquestación y transacciones compensatorias; autoridad: Chris Richardson (patrón técnico, no norma).
- [Microsoft Learn: Saga distributed transactions pattern](https://learn.microsoft.com/en-us/azure/architecture/reference-architectures/saga/saga) — la saga como alternativa a la transacción distribuida; autoridad: Microsoft.
- [Raft: In Search of an Understandable Consensus Algorithm](https://raft.github.io/raft.pdf) — registro replicado por mayoría como base de un coordinador tolerante a fallos; autoridad: Ongaro y Ousterhout.

---

[↑ Glosario](../../README.md) · [← Presión hacia atrás](./presion-hacia-atras.md) · [Presupuesto →](./presupuesto.md)
