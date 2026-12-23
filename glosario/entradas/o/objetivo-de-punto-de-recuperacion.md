# Objetivo de punto de recuperación

[↑ Glosario](../../README.md) · [← Objetivo de nivel de servicio](./objetivo-de-nivel-de-servicio.md) · [Objetivo de recuperación →](./objetivo-de-recuperacion.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

El **objetivo de punto de recuperación** (RPO, por *recovery point objective*) es la cantidad máxima de datos recientes que se acepta perder tras una falla o una restauración, expresada como un intervalo de tiempo (o, en algunos casos, como número de escrituras) ([SE-P32-C009](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c009-replicacion-sharding-y-balanceo/README.md), [SE-P29-C009](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c009-backups-restauracion-y-pruebas-de-recuperacion/README.md), [SE-P36-C008](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c008-disponibilidad-durabilidad-y-recuperacion/README.md)). [SE-P47-C012](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c012-proyecto-final-producto-operable-construido-desde-spec/README.md) lo usa en el contexto de agentes: la cantidad máxima de trabajo reciente que se acepta perder tras una restauración.

## Por qué importa

«No perder datos» no es un objetivo: es un deseo. El RPO convierte la tolerancia en un número que condiciona el diseño y su costo. Un RPO de un día se cumple con una copia diaria; uno de segundos exige replicación continua. La decisión que cambia es qué mecanismo de protección se elige y cuánto se paga por él, dato por dato.

## Cómo funciona

[SE-P29-C009](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c009-backups-restauracion-y-pruebas-de-recuperacion/README.md) deduce la estrategia del RPO: un RPO de un día se cumple con una copia diaria; uno de 15 minutos exige archivar el registro de cambios; uno de segundos exige replicación, que **no sustituye al respaldo** (una réplica replica también los errores).

[SE-P32-C009](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c009-replicacion-sharding-y-balanceo/README.md) desarrolla la parte de replicación. Una réplica asíncrona recibe los cambios después de que el primario confirma; si el primario cae antes de enviar los últimos, esos cambios, ya confirmados a las personas, se pierden al conmutar. Con replicación asíncrona, el RPO es el retraso de la réplica. La replicación **síncrona** espera la confirmación de la réplica antes de responder: RPO cero, a cambio de latencia (el tiempo de ida y vuelta) y de disponibilidad (si la réplica cae, el primario espera o degrada). La **semisíncrona** exige confirmar con al menos una réplica y mantiene las demás asíncronas. Elegir es dato por dato: lo que no puede perderse, síncrono; lo reconstruible, asíncrono.

## Ejemplo

El servicio de entregas de [SE-P32-C009](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c009-replicacion-sharding-y-balanceo/README.md) usa replicación semisíncrona hacia una réplica del mismo centro de datos (RPO cero) y asíncrona hacia otra región, con un RPO declarado de 30 segundos. Los acuses de recibo se emiten solo tras la confirmación semisíncrona, de modo que ninguna entrega con acuse se pierde en una conmutación local. El de 30 segundos es el precio aceptado para la región remota.

## Errores y confusiones comunes

- **Estudiantes con acuse y sin registro tras una conmutación**: replicación asíncrona con acuse previo; se corrige confirmando con una réplica antes del acuse.
- **Confundirlo con RTO**: el RPO mide cuántos datos se pierden; el RTO, cuánto tarda la recuperación.
- **Creer que la réplica reemplaza el respaldo**: replica también los borrados y la corrupción.
- **Declarar un RPO sin medir el retraso real** de la réplica.

## Límites y cuándo no aplica

Un RPO es un compromiso que se debe comprobar: una copia que nunca se restauró es una hipótesis (de ahí la prueba de restauración). RPO cero tiene un costo de latencia y disponibilidad que no siempre se justifica, y los datos reconstruibles no lo necesitan. El valor numérico depende del negocio; las cifras de los ejemplos (30 segundos, 15 minutos, un día) son de las clases, no valores recomendados.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C008](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c008-caches-y-consistencia-entre-capas/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Intervalo](../i/intervalo.md), [Medida](../m/medida.md), [Restauración](../r/restauracion.md), [Trabajo](../t/trabajo.md), [Archivo de transacciones](../a/archivo-de-transacciones.md), [Copia base](../c/copia-base.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C009 — Backups, restauración y pruebas de recuperación](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c009-backups-restauracion-y-pruebas-de-recuperacion/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.
- [SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.
- [SE-P32-C009 — Replicación, sharding y balanceo](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c009-replicacion-sharding-y-balanceo/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.
- [SE-P36-C008 — Disponibilidad, durabilidad y recuperación](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c008-disponibilidad-durabilidad-y-recuperacion/README.md) — [Parte 36](../../../classes/part-36-calidad-rendimiento-y-resiliencia/README.md), Calidad, rendimiento y resiliencia.
- [SE-P47-C012 — Proyecto final: producto operable construido desde SPEC](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c012-proyecto-final-producto-operable-construido-desde-spec/README.md) — [Parte 47](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/README.md), SPEC, agentes y ciclo de vida agentic.

**También se usa en** (2 clases más lo mencionan; las que más):

[SE-P41-C010](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c010-continuidad-disaster-recovery-y-ejercicios/README.md), [SE-P42-C006](../../../classes/part-42-ingenieria-del-caos/se-p42-c006-fallos-de-datos-y-de-estado-replicas-particiones-y-corrupcion/README.md).

## Sinónimos y traducción

**Sinónimos, siglas y variantes que usa el programa:** «RPO», «punto de recuperación».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [PostgreSQL: archivado continuo y recuperación a un punto en el tiempo](https://www.postgresql.org/docs/current/continuous-archiving.html) — copia base más archivo y objetivos de recuperación; autoridad: PostgreSQL Global Development Group.
- [PostgreSQL: WAL — introducción](https://www.postgresql.org/docs/current/wal-intro.html) — el registro anticipado reconstruye el estado; autoridad: PostgreSQL Global Development Group.
- [PostgreSQL: configuración del WAL](https://www.postgresql.org/docs/current/runtime-config-wal.html) — `archive_timeout` y archivado; autoridad: PostgreSQL Global Development Group.
- [SQLite: API de copia en línea](https://www.sqlite.org/backup.html) — copia consistente de una base en uso; autoridad: proyecto SQLite.
- [SQLite: registro de escritura anticipada](https://www.sqlite.org/wal.html) — marcos y puntos de control; autoridad: proyecto SQLite.

---

[↑ Glosario](../../README.md) · [← Objetivo de nivel de servicio](./objetivo-de-nivel-de-servicio.md) · [Objetivo de recuperación →](./objetivo-de-recuperacion.md)
