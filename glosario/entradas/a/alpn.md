# ALPN

[↑ Glosario](../../README.md) · [← Almacenar y reenviar](./almacenar-y-reenviar.md) · [Alternativa textual →](./alternativa-textual.md)

> **Tipo:** sigla · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md)

## Definición

Negociación del protocolo de aplicación dentro de TLS.

Definición de trabajo de [SE-P03-C007 — TLS, certificados y confianza en tránsito](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c007-tls-certificados-y-confianza-en-transito/README.md).

## Por qué importa

La clase donde se define, [SE-P03-C007 — TLS, certificados y confianza en tránsito](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c007-tls-certificados-y-confianza-en-transito/README.md), existe con este propósito: la clase existe para explicar qué autentica y cifra TLS a partir de handshake, cadena y nombre del servicio.

## Cómo funciona

Según [SE-P03-C007 — TLS, certificados y confianza en tránsito](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c007-tls-certificados-y-confianza-en-transito/README.md):

SNI permite anunciar el nombre durante el handshake para que un servidor elija certificado; ALPN negocia protocolos como HTTP/2. Un balanceador puede terminar TLS y abrir una segunda conexión interna. El mapa de confianza debe incluir cada terminación, no asumir cifrado único extremo a extremo.

## Ejemplo

Caso medido en la sección «SNI, ALPN y virtualización» de [SE-P03-C007 — TLS, certificados y confianza en tránsito](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c007-tls-certificados-y-confianza-en-transito/README.md):

SNI permite anunciar el nombre durante el handshake para que un servidor elija certificado; ALPN negocia protocolos como HTTP/2. Un balanceador puede terminar TLS y abrir una segunda conexión interna. El mapa de confianza debe incluir cada terminación, no asumir cifrado único extremo a extremo.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P03-C007 — TLS, certificados y confianza en tránsito](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c007-tls-certificados-y-confianza-en-transito/README.md)) son:

- **`unable to get local issuer certificate`** — causa: el almacén del cliente no tiene la raíz o falta una intermedia. Corrección: comprobar el almacén de esa herramienta y la cadena que presenta el servidor.
- **`Hostname mismatch` con cadena válida** — causa: el nombre pedido no figura en la SAN. Corrección: usar el nombre correcto o emitir un certificado que lo incluya.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- (2) uno que confía en la CA del laboratorio y pide el nombre correcto tuvo éxito en 3,0 ms con TLS 1.3 y ALPN `h2`; ([SE-P03-C007](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c007-tls-certificados-y-confianza-en-transito/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P03-C006](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c006-http-semantica-cache-y-negociacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Alcance](./alcance.md), [Ancla de confianza](./ancla-de-confianza.md), [Certificado](../c/certificado.md), [Diagnóstico](../d/diagnostico.md), [Garantía](../g/garantia.md), [Handshake](../h/handshake.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P03-C007 — TLS, certificados y confianza en tránsito](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c007-tls-certificados-y-confianza-en-transito/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [RFC 8446 — TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.
- [RFC 5280 — Internet X.509 PKI Certificate and CRL Profile](https://www.rfc-editor.org/rfc/rfc5280) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.
- [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.

---

[↑ Glosario](../../README.md) · [← Almacenar y reenviar](./almacenar-y-reenviar.md) · [Alternativa textual →](./alternativa-textual.md)
