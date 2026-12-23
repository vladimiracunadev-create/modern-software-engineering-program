# Relevo

[↑ Glosario](../../README.md) · [← Release candidate](./release-candidate.md) · [Relleno →](./relleno.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Traspaso de la guardia, con el estado de lo que está abierto.

Definición de trabajo de [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P31-C005 — Outbox, inbox, sagas y compensación](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c005-outbox-inbox-sagas-y-compensacion/README.md): Proceso que lee los mensajes pendientes del outbox, los publica y los marca como enviados.
- En [SE-P20-C001 — Responsabilidades y fronteras del backend](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c001-responsabilidades-y-fronteras-del-backend/README.md): Proceso que lee eventos pendientes de una tabla y los publica, marcándolos como enviados.

## Por qué importa

En [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md), el tema «Relevo» importa porque un incidente abierto al cambiar de guardia pierde contexto.

## Cómo funciona

Según [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md):

Cuando una guardia cambia de manos con un incidente abierto, la persona entrante necesita el contexto: qué ocurre, qué se probó, qué falta. Con una nota de relevo estructurada, la recuperación cuesta unos minutos; sin ella, el modelo supone 25 en lugar de 5. En este modelo solo unos 0,4 incidentes por año cruzan el relevo y la diferencia anual es de 0,17 horas sin nota frente a 0,03 con nota. Es pequeña porque los incidentes son cortos y el cambio ocurre una vez por semana. El límite: un incidente largo (horas) que cruza el cambio de guardia cuesta mucho más que el modelo, y la nota importa precisamente en esos casos, que el experimento no incluye.

Según [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md):

La plataforma fija criterios escritos: no más de dos páginas por turno de 12 horas, no más de dos noches interrumpidas por semana de guardia y una semana de guardia como máximo cada seis. Revisa mensualmente cada página: si no fue accionable, se elimina, se baja a un aviso sin despertar o se deriva del consumo del presupuesto. Tiene un secundario para las semanas de despliegues grandes, no todo el año. Exige una nota de relevo con tres campos (qué ocurre, qué se probó, qué falta) para todo incidente abierto. Compara esta organización con la original en tres casos: una madrugada con dos páginas solapadas, una semana de despliegue grande y un incidente que cruza el cambio de guardia.

## Ejemplo

Ejemplo de [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md) (sección «Ejemplo profesional»):

La plataforma fija criterios escritos: no más de dos páginas por turno de 12 horas, no más de dos noches interrumpidas por semana de guardia y una semana de guardia como máximo cada seis. Revisa mensualmente cada página: si no fue accionable, se elimina, se baja a un aviso sin despertar o se deriva del consumo del presupuesto. Tiene un secundario para las semanas de despliegues grandes, no todo el año. Exige una nota de relevo con tres campos (qué ocurre, qué se probó, qué falta) para todo incidente abierto.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Un incidente se alarga al cambiar de guardia** — causa: relevo sin nota estructurada. Corrección: nota de tres campos para todo incidente abierto. ([SE-P41-C014](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md))
- **Entregas guardadas sin evento** — causa: se publicó después de confirmar, sin outbox. Corrección: outbox en la misma transacción y relevo. ([SE-P31-C005](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c005-outbox-inbox-sagas-y-compensacion/README.md))
- **Mensajes perdidos sin rastro** — causa: el relevo marca antes de publicar. Corrección: publicar y luego marcar; inbox en el receptor. ([SE-P31-C005](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c005-outbox-inbox-sagas-y-compensacion/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Con una nota de relevo estructurada, la recuperación cuesta unos minutos; sin ella, el modelo supone 25 en lugar de 5. ([SE-P41-C014](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C016](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c016-proyecto-aplicacion-web-accesible-y-offline/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Estado](../e/estado.md), [Evento](../e/evento.md), [Guardia](../g/guardia.md), [Outbox](../o/outbox.md), [Backend](../b/backend.md), [Cola larga](../c/cola-larga.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C001 — Responsabilidades y fronteras del backend](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c001-responsabilidades-y-fronteras-del-backend/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.
- [SE-P31-C005 — Outbox, inbox, sagas y compensación](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c005-outbox-inbox-sagas-y-compensacion/README.md) — [Parte 31](../../../classes/part-31-integracion-eventos-y-mensajeria/README.md), Integración, eventos y mensajería.
- [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

**También se usa en** (13 clases más lo mencionan; las que más):

[SE-P48-C004](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c004-gestion-de-contexto-resets-y-handoffs/README.md), [SE-P44-C002](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c002-diseno-de-equipos-y-ownership/README.md), [SE-P44-C003](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c003-comunicacion-facilitacion-y-conflicto/README.md), [SE-P16-C008](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c008-contribucion-gobernanza-y-comunidades-abiertas/README.md), [SE-P31-C012](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c012-proyecto-flujo-integrado-tolerante-a-reintentos/README.md), [SE-P29-C003](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c003-transacciones-aislamiento-y-concurrencia/README.md), [SE-P48-C012](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c012-proyecto-harness-minimo-gobernado-y-evaluado/README.md), [SE-P16-C007](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c007-convenciones-ownership-y-codeowners/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [microservices.io: Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html) — patrón del outbox y su relevo; autoridad: Chris Richardson, autor del catálogo.
- [Google SRE Book: Being On-Call](https://sre.google/sre-book/being-on-call/) — carga de la guardia, incidentes por turno y tamaño del equipo; autoridad: Google (libro técnico, no norma).
- [Google SRE Workbook: On-Call](https://sre.google/workbook/on-call/) — organización y evaluación de una rotación; autoridad: Google (libro técnico, no norma).
- [Google SRE Book: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — páginas accionables y urgentes; autoridad: Google (libro técnico, no norma).
- [Google SRE Book: Eliminating Toil](https://sre.google/sre-book/eliminating-toil/) — carga operativa y tiempo de mejora; autoridad: Google (libro técnico, no norma).

---

[↑ Glosario](../../README.md) · [← Release candidate](./release-candidate.md) · [Relleno →](./relleno.md)
