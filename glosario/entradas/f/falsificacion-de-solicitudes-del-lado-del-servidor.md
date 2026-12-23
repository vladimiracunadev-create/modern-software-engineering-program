# Falsificación de solicitudes del lado del servidor

[↑ Glosario](../../README.md) · [← Falsable](./falsable.md) · [Falso negativo →](./falso-negativo.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Ataque que hace que un servidor llame a direcciones elegidas por el atacante.

Definición de trabajo de [SE-P20-C014 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-webhooks-y-eventos-salientes/README.md).

## Por qué importa

La clase donde se define, [SE-P20-C014 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-webhooks-y-eventos-salientes/README.md), existe con este propósito: la clase existe para que diseñes el sentido contrario de una API: la plataforma que llama al cliente cuando algo ocurre.

## Cómo funciona

Según [SE-P20-C014 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-webhooks-y-eventos-salientes/README.md):

El emisor calcula una firma HMAC sobre un mensaje que incluye una **marca de tiempo** y el **cuerpo** (y, según la especificación, el identificador) con un secreto compartido, y la envía en una cabecera junto con la marca de tiempo. El receptor recalcula la firma con la marca de tiempo recibida, la compara en tiempo constante, y rechaza la entrega si la marca de tiempo está fuera de una **ventana** (por ejemplo, cinco minutos). Cada pieza cierra un ataque: la firma impide fabricar o alterar un evento; la marca de tiempo firmada y la ventana impiden reenviar una entrega capturada horas después; el identificador visto impide repetirla dentro de la ventana. Para rotar el secreto sin interrumpir, el receptor acepta temporalmente dos secretos.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P20-C014 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-webhooks-y-eventos-salientes/README.md):

La plataforma publica los eventos de calificación a la secretaría con un identificador, una versión por entrega, una marca de tiempo y la firma de esos tres datos. La cola de salida reintenta ocho veces con retroceso exponencial y jitter, con un tiempo máximo de cinco segundos por llamada, y marca el destino como degradado tras una racha de fallos. La secretaría verifica la firma y la ventana, responde 2xx tras encolar, descarta los identificadores ya vistos y aplica solo versiones mayores.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P20-C014 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-webhooks-y-eventos-salientes/README.md)) son:

- **Un efecto ocurre dos veces** — causa: el receptor no deduplica por identificador. Corrección: almacén de identificadores vistos con vida mayor que el último reintento.
- **La nota vieja pisa a la nueva** — causa: aplicación por orden de llegada. Corrección: versión por entidad y descarte de lo viejo.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P20-C014 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-webhooks-y-eventos-salientes/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron tres experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió ningún receptor real, ni la capacidad de un receptor para sostener una avalancha, ni el comportamiento ante un secreto filtrado. La siguiente clase pregunta cómo se prueba todo lo anterior: qué defectos detecta una suite de pruebas de una API y qué no.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C006](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c006-idempotencia-reintentos-y-deduplicacion/README.md), [SE-P20-C007](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c007-jobs-colas-y-procesamiento-diferido/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Cola de errores](../c/cola-de-errores.md), [Dispersión](../d/dispersion.md), [Emisor](../e/emisor.md), [Entrega al menos una vez](../e/entrega-al-menos-una-vez.md), [Identificador de evento](../i/identificador-de-evento.md), [Receptor](../r/receptor.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C014 — Webhooks y eventos salientes](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-webhooks-y-eventos-salientes/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [OWASP API Security Top 10 (2023)](https://owasp.org/API-Security/editions/2023/en/0x11-t10/) — falsificación de solicitudes del lado del servidor; autoridad: OWASP.
- [Standard Webhooks](https://www.standardwebhooks.com/) — convención de identificador, marca de tiempo y firma; autoridad: iniciativa de varios proveedores (convención, no norma).
- [GitHub Docs: validating webhook deliveries](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries) — firma HMAC SHA-256 y comparación en tiempo constante; autoridad: GitHub.
- [Stripe Docs: webhooks](https://docs.stripe.com/webhooks) — marca de tiempo, tolerancia, repetidos y desorden; autoridad: Stripe.
- [Exponential Backoff and Jitter (AWS Architecture Blog)](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/) — retroceso exponencial con aleatoriedad; autoridad: AWS.

---

[↑ Glosario](../../README.md) · [← Falsable](./falsable.md) · [Falso negativo →](./falso-negativo.md)
