# Emisor

[↑ Glosario](../../README.md) · [← Embudo](./embudo.md) · [Empaquetado →](./empaquetado.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Sistema que genera y envía los eventos.

Definición de trabajo de [SE-P20-C016 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md).

## Por qué importa

En [SE-P20-C016 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md), el tema «Autenticación del emisor» importa porque la dirección del receptor no es un secreto; sin firma, cualquiera envía eventos.

## Cómo funciona

Según [SE-P20-C016 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md):

El emisor envía un `POST` y espera una respuesta 2xx. Si la recibe, da el evento por entregado. Si no la recibe (error 5xx, tiempo agotado, conexión rota), no sabe si el receptor lo procesó: la respuesta pudo perderse *después* de que el receptor actuara. La única política segura para el emisor es reintentar, y por eso la entrega es **al menos una vez**: puede haber duplicados. Tampoco hay orden: un evento viejo cuyo primer intento falló puede llegar después de uno nuevo. Y no hay autenticación: cualquiera que conozca la dirección puede enviar algo con la forma de un evento.

Según [SE-P20-C016 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md):

Porque no se puede garantizar sobre una red que puede perder la confirmación: el emisor nunca sabe con certeza si el receptor actuó. Lo que sí se puede es lograr un *efecto* único: entrega al menos una vez más un receptor que ignora los duplicados.

## Ejemplo

Ejemplo de [SE-P20-C016 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md) (sección «Preguntas frecuentes»):

Porque no se puede garantizar sobre una red que puede perder la confirmación: el emisor nunca sabe con certeza si el receptor actuó. Lo que sí se puede es lograr un *efecto* único: entrega al menos una vez más un receptor que ignora los duplicados.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P20-C016 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md)) son:

- **Un efecto ocurre dos veces** — causa: el receptor no deduplica por identificador. Corrección: almacén de identificadores vistos con vida mayor que el último reintento.
- **La nota vieja pisa a la nueva** — causa: aplicación por orden de llegada. Corrección: versión por entidad y descarte de lo viejo.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- El emisor también debe poner un tiempo máximo a cada llamada y suspender la entrega a un destino que falla de forma persistente, para no gastar sus propios recursos. ([SE-P20-C016](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md))
- Porque no se puede garantizar sobre una red que puede perder la confirmación: el emisor nunca sabe con certeza si el receptor actuó. ([SE-P20-C016](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C006](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c006-idempotencia-reintentos-y-deduplicacion/README.md), [SE-P20-C007](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c007-jobs-colas-y-procesamiento-diferido/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Evento](./evento.md), [Cola de errores](../c/cola-de-errores.md), [Dispersión](../d/dispersion.md), [Entrega al menos una vez](./entrega-al-menos-una-vez.md), [Falsificación de solicitudes del lado del servidor](../f/falsificacion-de-solicitudes-del-lado-del-servidor.md), [Identificador de evento](../i/identificador-de-evento.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C016 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

**También se usa en** (37 clases más lo mencionan; las que más):

[SE-P32-C003](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c003-actores-canales-y-structured-concurrency/README.md), [SE-P40-C004](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c004-credenciales-efimeras-y-oidc/README.md), [SE-P20-C005](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c005-autenticacion-autorizacion-y-contexto/README.md), [SE-P23-C010](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c010-confianza-cero-en-la-practica/README.md), [SE-P31-C002](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c002-mensajes-eventos-comandos-y-documentos/README.md), [SE-P31-C007](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c007-webhooks-polling-y-suscripciones/README.md), [SE-P03-C009](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c009-sockets-conexiones-persistentes-y-tiempo-real/README.md), [SE-P20-C013](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-oauth-2-y-openid-connect-a-fondo/README.md).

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

[↑ Glosario](../../README.md) · [← Embudo](./embudo.md) · [Empaquetado →](./empaquetado.md)
