# Evento

[↑ Glosario](../../README.md) · [← Evasión](./evasion.md) · [Evento ancho →](./evento-ancho.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md)

## Definición

Un **evento** es un mensaje que afirma un hecho ya ocurrido, inmutable y sin destinatario conocido ([SE-P31-C002](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c002-mensajes-eventos-comandos-y-documentos/README.md)). Otras clases lo matizan: observación estructurada con significado estable ([SE-P02-C009](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c009-logs-del-sistema-y-diagnostico-de-fallos/README.md)), hecho que puede activar una transición ([SE-P04-C009](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c009-modelado-de-estado-transiciones-y-eventos/README.md)) y mensaje que comunica que algo ocurrió sin esperar respuesta inmediata ([SE-P13-C007](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c007-openapi-asyncapi-graphql-y-contratos-de-eventos/README.md)).

## Por qué importa

Permite acoplar poco: el emisor no conoce a quienes reaccionan, así que se puede añadir un consumidor sin tocarlo ([SE-P31-C002](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c002-mensajes-eventos-comandos-y-documentos/README.md)). La contrapartida es la que la clase señala: si no hay ningún oyente, nadie se entera. La decisión que cambia es qué se modela como evento (un hecho) y qué como comando (una orden).

## Cómo funciona

Un evento se nombra en pasado («la entrega 4721 fue recibida»), no se modifica (no se puede «desrecibir»: se emite otro evento) y no ordena nada: lo que el receptor haga con él es decisión suya. [SE-P31-C002](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c002-mensajes-eventos-comandos-y-documentos/README.md) contrasta:

- un **comando** espera un receptor y falla si no está;
- un **evento** acepta cero o muchos oyentes.

Disfrazar un comando de evento (una «EntregaRecibida» que en realidad dispara al calificador y nadie más debe reaccionar) acopla al emisor con la lógica de otro y esconde una dependencia. El contenido del evento es un diseño: si solo lleva un identificador, los consumidores llaman todos de vuelta; si lleva el estado completo, puede quedar viejo cuando la entidad cambie.

## Ejemplo

```json
{"tipo": "EntregaRecibida", "id": 4721, "version": 3, "curso": "SE-P08-C005", "ts": "2026-03-04T10:15:00Z"}
```

Incluir `version` permite que un consumidor compare con la vigente donde importe ([SE-P31-C002](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c002-mensajes-eventos-comandos-y-documentos/README.md)). En [SE-P02-C009](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c009-logs-del-sistema-y-diagnostico-de-fallos/README.md), un evento de registro es una observación estructurada con significado estable, lo que habilita la correlación entre señales.

## Errores y confusiones comunes

- **Nadie reacciona y no hay error.** Causa: ningún oyente registrado y el bus descarta en silencio; corrección: alarma por eventos sin consumidor donde importe ([SE-P31-C002](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c002-mensajes-eventos-comandos-y-documentos/README.md)).
- **Los consumidores llaman todos de vuelta.** Causa: el evento solo lleva un identificador; corrección: incluir el contenido mínimo que casi todos necesitan ([SE-P31-C002](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c002-mensajes-eventos-comandos-y-documentos/README.md)).
- **Los consumidores operan con datos viejos.** Causa: el evento lleva el estado y la entidad cambió; corrección: incluir una versión y comparar con la vigente ([SE-P31-C002](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c002-mensajes-eventos-comandos-y-documentos/README.md)).

## Límites y cuándo no aplica

Un evento no sirve cuando se necesita una respuesta inmediata o una garantía de que alguien actúe: ahí corresponde un comando. Una arquitectura basada en eventos hace más difícil seguir el flujo de punta a punta, y lo que [SE-P31-C002](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c002-mensajes-eventos-comandos-y-documentos/README.md) describe es el sentido del programa, no el de todos los marcos de mensajería (algunos llaman «evento» a cualquier notificación).

## Relación con otros conceptos

- **Prerrequisito:** [Espera](./espera.md).
- **Ver también:** [Hecho](../h/hecho.md), [Observación](../o/observacion.md), [Transición](../t/transicion.md), [Correlación](../c/correlacion.md), [Dominio](../d/dominio.md), [Estado](./estado.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P02-C009 — Logs del sistema y diagnóstico de fallos](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c009-logs-del-sistema-y-diagnostico-de-fallos/README.md) — [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md), Sistemas operativos, terminal y automatización base.
- [SE-P04-C009 — Modelado de estado, transiciones y eventos](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c009-modelado-de-estado-transiciones-y-eventos/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.
- [SE-P13-C007 — OpenAPI, AsyncAPI, GraphQL y contratos de eventos](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c007-openapi-asyncapi-graphql-y-contratos-de-eventos/README.md) — [Parte 13](../../../classes/part-13-especificaciones-contratos-y-modelos/README.md), Especificaciones, contratos y modelos.
- [SE-P31-C002 — Mensajes, eventos, comandos y documentos](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c002-mensajes-eventos-comandos-y-documentos/README.md) — [Parte 31](../../../classes/part-31-integracion-eventos-y-mensajeria/README.md), Integración, eventos y mensajería.

**También se usa en** (214 clases más lo mencionan; las que más):

[SE-P27-C006](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c006-event-driven-cqrs-y-event-sourcing/README.md), [SE-P34-C005](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c005-medicion-de-uso-y-facturacion-por-consumo/README.md), [SE-P30-C002](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c002-ingesta-batch-y-streaming/README.md), [SE-P19-C002](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c002-javascript-dom-y-eventos-del-navegador/README.md), [SE-P06-C007](../../../classes/part-06-paradigmas-de-programacion/se-p06-c007-programacion-orientada-a-eventos/README.md), [SE-P31-C007](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c007-webhooks-polling-y-suscripciones/README.md), [SE-P24-C002](../../../classes/part-24-software-especializado-y-dominios/se-p24-c002-ingenieria-de-datos-y-procesamiento-analitico/README.md), [SE-P11-C005](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c005-telemetria-de-producto-y-consentimiento/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md), [WhatsApp](../../../casos/exito/whatsapp.md), [Spotify](../../../casos/exito/spotify.md), [Airbnb](../../../casos/exito/airbnb.md), [Stripe](../../../casos/exito/stripe.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Fowler, «What do you mean by Event-Driven?»](https://martinfowler.com/articles/201701-event-driven.html) — cuatro significados de dirigido por eventos; autoridad: autor del texto.
- [CloudEvents: especificación](https://github.com/cloudevents/spec/blob/main/cloudevents/spec.md) — atributos comunes de un evento; autoridad: proyecto CloudEvents de la CNCF.
- [systemd — journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html) — define ciclo de vida, supervisión o consulta de eventos en systemd.
- [CloudEvents](https://cloudevents.io/) — envoltura estándar de eventos con identificador, tipo y origen; autoridad: CNCF.
- [EIP: Command Message](https://www.enterpriseintegrationpatterns.com/patterns/messaging/CommandMessage.html) — mensaje que invoca una acción en otra aplicación; autoridad: autores del libro.

---

[↑ Glosario](../../README.md) · [← Evasión](./evasion.md) · [Evento ancho →](./evento-ancho.md)
