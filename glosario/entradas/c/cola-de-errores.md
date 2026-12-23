# Cola de errores

[↑ Glosario](../../README.md) · [← Cola de cartas muertas](./cola-de-cartas-muertas.md) · [Cola de fusión →](./cola-de-fusion.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Destino de los eventos que agotaron sus intentos para revisarlos y reenviarlos.

Definición de trabajo de [SE-P20-C016 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md).

## Por qué importa

La clase donde se define, [SE-P20-C016 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md), existe con este propósito: la clase existe para que diseñes el sentido contrario de una API: la plataforma que llama al cliente cuando algo ocurre.

## Cómo funciona

[SE-P20-C016 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo

Ejemplo de [SE-P20-C016 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md) (sección «Caso conductor»):

La plataforma de entregas ya autentica, pagina y versiona (`SE-P20-C005`, `SE-P20-C013` a `SE-P20-C015`). Ahora avisa a terceros sin perder ni repetir efectos. Recupera `SE-P20-C006`: la clave de idempotencia del receptor es el identificador del evento, y `SE-P20-C007`: la cola de salida es una cola como cualquier otra, con sus mensajes venenosos y su cola de errores. Cambia después una sola decisión, el tiempo máximo por llamada de 5 a 30 segundos, y revisa qué artefactos hay que tocar: los hilos ocupados, el retroceso y la alerta de destinos degradados.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P20-C016 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md)) son:

- **Un efecto ocurre dos veces** — causa: el receptor no deduplica por identificador. Corrección: almacén de identificadores vistos con vida mayor que el último reintento.
- **La nota vieja pisa a la nueva** — causa: aplicación por orden de llegada. Corrección: versión por entidad y descarte de lo viejo.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P20-C016 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron tres experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió ningún receptor real, ni la capacidad de un receptor para sostener una avalancha, ni el comportamiento ante un secreto filtrado. La siguiente clase pregunta cómo se prueba todo lo anterior: qué defectos detecta una suite de pruebas de una API y qué no.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C006](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c006-idempotencia-reintentos-y-deduplicacion/README.md), [SE-P20-C007](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c007-jobs-colas-y-procesamiento-diferido/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Evento](../e/evento.md), [Dispersión](../d/dispersion.md), [Emisor](../e/emisor.md), [Entrega al menos una vez](../e/entrega-al-menos-una-vez.md), [Falsificación de solicitudes del lado del servidor](../f/falsificacion-de-solicitudes-del-lado-del-servidor.md), [Identificador de evento](../i/identificador-de-evento.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C016 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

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

[↑ Glosario](../../README.md) · [← Cola de cartas muertas](./cola-de-cartas-muertas.md) · [Cola de fusión →](./cola-de-fusion.md)
