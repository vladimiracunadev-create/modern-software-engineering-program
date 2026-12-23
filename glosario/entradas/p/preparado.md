# Preparado

[↑ Glosario](../../README.md) · [← Preocupación](./preocupacion.md) · [Prerelease y metadata →](./prerelease-y-metadata.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md)

## Definición

Estado de un participante que votó «sí», registró su promesa y espera la decisión.

Definición de trabajo de [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md).

## Por qué importa

La clase donde se define, [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md), existe con este propósito: la clase existe para que, cuando una operación de negocio toque tres servicios con tres bases de datos, sepas elegir entre confirmar todo o nada con un protocolo de compromiso en dos fases (2PC) y encadenar transacciones locales con compensaciones (una saga), y sepas decir qué se paga en cada caso: espera y bloqueo en el primero, estados intermedios visibles y código de compensación en el segundo.

## Cómo funciona

Según [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md):

El protocolo tiene dos fases. En la **fase de preparación** el coordinador pregunta a cada participante si puede confirmar; quien responde «sí» escribe en disco que está **preparado** (conserva sus cerrojos y sus cambios sin confirmar) y renuncia a abortar por su cuenta. En la **fase de decisión**, si todos dijeron «sí», el coordinador registra «confirmar» en disco y lo envía; si alguno dijo «no» o no contestó, registra «abortar». La regla de orden es la parte delicada: el coordinador escribe la decisión *antes* de enviarla, y el participante escribe «preparado» *antes* de decir «sí». Si esas escrituras no sobreviven a un reinicio, la atomicidad se rompe.

Según [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md):

Reproduce el fallo de la clase: **el coordinador cae tras recoger los votos y antes de enviar la decisión**. Ejecuta el ejemplo mínimo con `caer_tras_votos=True`. **Síntoma:** los tres participantes quedan en `preparado` y las filas siguen retenidas. **Hipótesis rivales:** (a) un participante falló; (b) el coordinador cayó antes de decidir. **Prueba:** consulta los estados: ninguno abortó y ninguno confirmó, y los tres votaron «sí». **Causa:** no hay decisión conocida y nadie puede inferirla. **Corrección:** recuperar el coordinador (que reenvía la decisión o aplica la presunción de aborto si no registró ninguna) o replicar su registro por consenso. **Regresión:** una prueba que cae el coordinador en cada punto de la tabla y comprueba que, al volver, todos terminan en el mismo estado.

## Ejemplo

Ejemplo de [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md) (sección «Ejemplo mínimo»):

Resultado ejecutado: sin caída, `decisión: comprometido` y los tres participantes en `comprometido`; con la caída, `decisión: None` y los tres en `preparado`. Los tres votaron «sí», nadie conoce la decisión y ninguno puede abortar ni confirmar por su cuenta: es el escenario bloqueado de la figura. El ejemplo omite el registro en disco, los mensajes y la recuperación; es solo la forma del estado.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Filas bloqueadas tras reiniciar el coordinador** — causa: participantes preparados sin decisión. Corrección: registrar la decisión antes de enviarla y recuperar desde ese registro. ([SE-P32-C013](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- En la **fase de preparación** el coordinador pregunta a cada participante si puede confirmar; quien responde «sí» escribe en disco que está **preparado** (conserva sus cerrojos y sus cambios sin confirmar) y renuncia a abortar por su cuenta. ([SE-P32-C013](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P32-C011](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md), [SE-P32-C012](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Espera](../e/espera.md), [Estado](../e/estado.md), [Registro](../r/registro.md), [Acuerdo de compromiso](../a/acuerdo-de-compromiso.md), [Atomicidad](../a/atomicidad.md), [Compensación](../c/compensacion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

**También se usa en** (8 clases más lo mencionan; las que más):

[SE-P18-C006](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c006-daemons-servicios-y-ciclo-de-vida/README.md), [SE-P05-C009](../../../classes/part-05-fundamentos-de-programacion/se-p05-c009-pruebas-tempranas-y-diseno-por-ejemplos/README.md), [SE-P39-C009](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c009-instaladores-paquetes-y-actualizaciones/README.md), [SE-P02-C004](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md), [SE-P33-C004](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c004-serverless-y-ejecucion-gestionada/README.md), [SE-P34-C010](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c010-comercio-electronico-carrito-inventario-pagos-y-devoluciones/README.md), [SE-P47-C011](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c011-taller-detener-recuperar-y-evaluar-un-agente/README.md), [SE-P49-C011](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c011-taller-elegir-y-degradar-un-patron-agentico/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [PostgreSQL: PREPARE TRANSACTION](https://www.postgresql.org/docs/current/sql-prepare-transaction.html) — primitiva de compromiso en dos fases y sus avisos de uso; autoridad: proyecto PostgreSQL.
- [microservices.io: Saga](https://microservices.io/patterns/data/saga.html) — coreografía y orquestación y transacciones compensatorias; autoridad: Chris Richardson (patrón técnico, no norma).
- [Microsoft Learn: Saga distributed transactions pattern](https://learn.microsoft.com/en-us/azure/architecture/reference-architectures/saga/saga) — la saga como alternativa a la transacción distribuida; autoridad: Microsoft.
- [Raft: In Search of an Understandable Consensus Algorithm](https://raft.github.io/raft.pdf) — registro replicado por mayoría como base de un coordinador tolerante a fallos; autoridad: Ongaro y Ousterhout.

---

[↑ Glosario](../../README.md) · [← Preocupación](./preocupacion.md) · [Prerelease y metadata →](./prerelease-y-metadata.md)
