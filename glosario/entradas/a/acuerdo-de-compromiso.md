# Acuerdo de compromiso

[↑ Glosario](../../README.md) · [← Actualización y rollback](./actualizacion-y-rollback.md) · [Acuerdo entre evaluadores →](./acuerdo-entre-evaluadores.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md)

## Definición

Problema de que todos los participantes terminen confirmando o todos abortando.

Definición de trabajo de [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md).

## Por qué importa

En [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md), el tema «Atomicidad y acuerdo de compromiso» importa porque es el problema de que varias partes decidan lo mismo aunque una falle.

## Cómo funciona

Según [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md):

Una transacción local es atómica porque un solo motor decide y registra el resultado. Con tres bases de datos no hay un motor que decida por todas: cada una puede confirmar o abortar por su cuenta, y si una confirma mientras otra aborta, ningún motor puede deshacerlo sin ayuda. El problema se llama **acuerdo de compromiso**: todos los participantes deben terminar en el mismo estado, confirmado o abortado, aunque algunos fallen. La condición es más fuerte que la de una réplica: aquí basta que *uno* diga que no para que *todos* deban abortar, y un «sí» solo vale si quien lo dio puede cumplirlo después.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md):

La plataforma de cursos usa una saga orquestada para la compra: reservar cupo, cobrar, crear matrícula, con compensaciones idempotentes (liberar cupo, reembolsar) identificadas por la clave de la compra. Entre sus bases de datos de pagos y de matrículas, que comparten un gestor de transacciones externo, mantiene un 2PC solo para la única operación en que un estado intermedio sería inaceptable: asignar la matrícula y descontar el último cupo.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md)) son:

- **Un cupo queda ocupado sin pago** — causa: se confirma en cada servicio sin preparar ni compensar. Corrección: preparar antes de confirmar o compensar el paso previo.
- **Filas bloqueadas tras reiniciar el coordinador** — causa: participantes preparados sin decisión. Corrección: registrar la decisión antes de enviarla y recuperar desde ese registro.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md)) son: Las definiciones son operativas para la plataforma de cursos. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron dos experimentos con datos sintéticos (enumeración de 88 escenarios y 20 000 transacciones simuladas) en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió ningún coordinador real, no se modelaron particiones de red ni más de un fallo simultáneo, y los porcentajes de fallo los fijó el autor.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P32-C011](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md), [SE-P32-C012](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Problemas](../p/problemas.md), [Atomicidad](./atomicidad.md), [Compensación](../c/compensacion.md), [Coreografía](../c/coreografia.md), [En duda](../e/en-duda.md), [Orquestación](../o/orquestacion.md).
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

[↑ Glosario](../../README.md) · [← Actualización y rollback](./actualizacion-y-rollback.md) · [Acuerdo entre evaluadores →](./acuerdo-entre-evaluadores.md)
