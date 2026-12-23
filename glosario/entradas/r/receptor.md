# Receptor

[↑ Glosario](../../README.md) · [← Recarga única](./recarga-unica.md) · [Receptor idempotente →](./receptor-idempotente.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Sistema que expone la dirección y procesa los eventos.

Definición de trabajo de [SE-P20-C014 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-webhooks-y-eventos-salientes/README.md).

## Por qué importa

En [SE-P20-C014 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-webhooks-y-eventos-salientes/README.md), el tema «Semántica de entrega» importa porque sin saber que es «al menos una vez», el receptor asume una sola.

## Cómo funciona

Según [SE-P20-C014 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-webhooks-y-eventos-salientes/README.md):

El emisor envía un `POST` y espera una respuesta 2xx. Si la recibe, da el evento por entregado. Si no la recibe (error 5xx, tiempo agotado, conexión rota), no sabe si el receptor lo procesó: la respuesta pudo perderse *después* de que el receptor actuara. La única política segura para el emisor es reintentar, y por eso la entrega es **al menos una vez**: puede haber duplicados. Tampoco hay orden: un evento viejo cuyo primer intento falló puede llegar después de uno nuevo. Y no hay autenticación: cualquiera que conozca la dirección puede enviar algo con la forma de un evento.

Según [SE-P20-C014 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-webhooks-y-eventos-salientes/README.md):

Porque no se puede garantizar sobre una red que puede perder la confirmación: el emisor nunca sabe con certeza si el receptor actuó. Lo que sí se puede es lograr un *efecto* único: entrega al menos una vez más un receptor que ignora los duplicados.

## Ejemplo

Ejemplo de [SE-P20-C014 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-webhooks-y-eventos-salientes/README.md) (sección «Caso conductor»):

La plataforma de entregas ya autentica, pagina y versiona (`SE-P20-C005`, `SE-P20-C011` a `SE-P20-C013`). Ahora avisa a terceros sin perder ni repetir efectos. Recupera `SE-P20-C006`: la clave de idempotencia del receptor es el identificador del evento, y `SE-P20-C007`: la cola de salida es una cola como cualquier otra, con sus mensajes venenosos y su cola de errores. Cambia después una sola decisión, el tiempo máximo por llamada de 5 a 30 segundos, y revisa qué artefactos hay que tocar: los hilos ocupados, el retroceso y la alerta de destinos degradados.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Un efecto ocurre dos veces** — causa: el receptor no deduplica por identificador. Corrección: almacén de identificadores vistos con vida mayor que el último reintento. ([SE-P20-C014](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-webhooks-y-eventos-salientes/README.md))
- **El receptor cae al recuperarse** — causa: reintentos sincronizados. Corrección: retroceso exponencial con jitter y límite de concurrencia. ([SE-P20-C014](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-webhooks-y-eventos-salientes/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Si no la recibe (error 5xx, tiempo agotado, conexión rota), no sabe si el receptor lo procesó: la respuesta pudo perderse *después* de que el receptor actuara. ([SE-P20-C014](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-webhooks-y-eventos-salientes/README.md))
- Porque no se puede garantizar sobre una red que puede perder la confirmación: el emisor nunca sabe con certeza si el receptor actuó. ([SE-P20-C014](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-webhooks-y-eventos-salientes/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C006](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c006-idempotencia-reintentos-y-deduplicacion/README.md), [SE-P20-C007](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c007-jobs-colas-y-procesamiento-diferido/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Evento](../e/evento.md), [Cola de errores](../c/cola-de-errores.md), [Dispersión](../d/dispersion.md), [Emisor](../e/emisor.md), [Entrega al menos una vez](../e/entrega-al-menos-una-vez.md), [Falsificación de solicitudes del lado del servidor](../f/falsificacion-de-solicitudes-del-lado-del-servidor.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C014 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-webhooks-y-eventos-salientes/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

**También se usa en** (36 clases más lo mencionan; las que más):

[SE-P26-C007](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c007-enterprise-integration-patterns-como-lenguaje-comun/README.md), [SE-P31-C007](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c007-webhooks-polling-y-suscripciones/README.md), [SE-P31-C004](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c004-entrega-orden-duplicacion-y-semanticas/README.md), [SE-P24-C010](../../../classes/part-24-software-especializado-y-dominios/se-p24-c010-low-code-no-code-y-automatizacion-visual/README.md), [SE-P40-C004](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c004-credenciales-efimeras-y-oidc/README.md), [SE-P03-C009](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c009-sockets-conexiones-persistentes-y-tiempo-real/README.md), [SE-P47-C011](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c011-taller-detener-recuperar-y-evaluar-un-agente/README.md), [SE-P31-C005](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c005-outbox-inbox-sagas-y-compensacion/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Standard Webhooks](https://www.standardwebhooks.com/) — convención de identificador, marca de tiempo y firma; autoridad: iniciativa de varios proveedores (convención, no norma).
- [GitHub Docs: validating webhook deliveries](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries) — firma HMAC SHA-256 y comparación en tiempo constante; autoridad: GitHub.
- [Stripe Docs: webhooks](https://docs.stripe.com/webhooks) — marca de tiempo, tolerancia, repetidos y desorden; autoridad: Stripe.
- [Exponential Backoff and Jitter (AWS Architecture Blog)](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/) — retroceso exponencial con aleatoriedad; autoridad: AWS.
- [HMAC (RFC 2104)](https://www.rfc-editor.org/rfc/rfc2104) — mecanismo de código de autenticación con clave; autoridad: IETF.

---

[↑ Glosario](../../README.md) · [← Recarga única](./recarga-unica.md) · [Receptor idempotente →](./receptor-idempotente.md)
