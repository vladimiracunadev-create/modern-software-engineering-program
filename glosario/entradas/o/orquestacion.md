# Orquestación

[↑ Glosario](../../README.md) · [← Origen](./origen.md) · [Orquestador →](./orquestador.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md)

## Definición

Coordinación de una saga por un orquestador que ordena los pasos.

Definición de trabajo de [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P34-C003 — Alta, aprovisionamiento y configuración por cliente](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c003-alta-aprovisionamiento-y-configuracion-por-cliente/README.md): Un componente central lleva el estado de la saga y llama a cada paso.

## Por qué importa

La clase donde se define, [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md), existe con este propósito: la clase existe para que, cuando una operación de negocio toque tres servicios con tres bases de datos, sepas elegir entre confirmar todo o nada con un protocolo de compromiso en dos fases (2PC) y encadenar transacciones locales con compensaciones (una saga), y sepas decir qué se paga en cada caso: espera y bloqueo en el primero, estados intermedios visibles y código de compensación en el segundo.

## Cómo funciona

Según [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md):

Una **saga** divide la operación en transacciones locales que confirman cada una en su servicio. Si un paso falla por una regla de negocio, se ejecutan **compensaciones** de los pasos ya confirmados (cancelar el cupo, devolver el cobro). Se coordina por **coreografía** (cada servicio publica eventos que disparan al siguiente) o por **orquestación** (un orquestador ordena los pasos y guarda su estado). La saga no retiene cerrojos entre pasos, pero otras transacciones pueden leer el resultado de un paso antes de que la saga termine, y una compensación no es un retroceso: es una operación nueva, visible, que también puede fallar. Debe ser idempotente, porque el orquestador puede reintentarla.

Según [SE-P34-C003 — Alta, aprovisionamiento y configuración por cliente](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c003-alta-aprovisionamiento-y-configuracion-por-cliente/README.md):

Una saga es una secuencia de transacciones locales, cada una confirmada en su propio sistema, con acciones compensatorias para deshacer los efectos cuando un paso posterior falla. El alta de un cliente encaja exactamente: crear el registro del inquilino (base del producto), sembrar sus datos (base del producto), crear al administrador (proveedor de identidad), crear al cliente de facturación (procesador de pagos) y enviar el correo de bienvenida. No existe una transacción única que abarque cinco sistemas; existe un orden de pasos y una política para cada falla. La orquestación (un componente que lleva el estado y llama a cada paso) es más fácil de observar que la coreografía (cada paso reacciona a eventos del anterior), y para un alta con pocos pasos es la elección habitual.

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
- **Ver también:** [Componente](../c/componente.md), [Estado](../e/estado.md), [Orquestador](./orquestador.md), [Saga](../s/saga.md), [Acuerdo de compromiso](../a/acuerdo-de-compromiso.md), [Aprovisionamiento](../a/aprovisionamiento.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.
- [SE-P34-C003 — Alta, aprovisionamiento y configuración por cliente](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c003-alta-aprovisionamiento-y-configuracion-por-cliente/README.md) — [Parte 34](../../../classes/part-34-saas-y-plataformas-de-producto/README.md), SaaS y plataformas de producto.

**También se usa en** (14 clases más lo mencionan; las que más):

[SE-P33-C003](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c003-orquestacion-y-scheduling/README.md), [SE-P28-C006](../../../classes/part-28-estilos-arquitectonicos/se-p28-c006-multi-tenancy-y-aislamiento/README.md), [SE-P30-C004](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c004-transformacion-y-orquestacion-idempotente-con-backfills/README.md), [SE-P31-C005](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c005-outbox-inbox-sagas-y-compensacion/README.md), [SE-P33-C004](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c004-serverless-y-ejecucion-gestionada/README.md), [SE-P42-C005](../../../classes/part-42-ingenieria-del-caos/se-p42-c005-caos-en-kubernetes-y-en-plataformas-cloud/README.md), [SE-P33-C002](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c002-maquinas-virtuales-contenedores-y-aislamiento/README.md), [SE-P02-C010](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c010-virtualizacion-wsl-y-aislamiento-local/README.md).

**Aparece en los casos de estudio:** [Uber](../../../casos/exito/uber.md), [Airbnb](../../../casos/exito/airbnb.md), [Stripe](../../../casos/exito/stripe.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [microservices.io: Saga](https://microservices.io/patterns/data/saga.html) — coreografía y orquestación y transacciones compensatorias; autoridad: Chris Richardson (patrón técnico, no norma).
- [PostgreSQL: PREPARE TRANSACTION](https://www.postgresql.org/docs/current/sql-prepare-transaction.html) — primitiva de compromiso en dos fases y sus avisos de uso; autoridad: proyecto PostgreSQL.
- [Microsoft Learn: Saga distributed transactions pattern](https://learn.microsoft.com/en-us/azure/architecture/reference-architectures/saga/saga) — la saga como alternativa a la transacción distribuida; autoridad: Microsoft.
- [Raft: In Search of an Understandable Consensus Algorithm](https://raft.github.io/raft.pdf) — registro replicado por mayoría como base de un coordinador tolerante a fallos; autoridad: Ongaro y Ousterhout.

---

[↑ Glosario](../../README.md) · [← Origen](./origen.md) · [Orquestador →](./orquestador.md)
