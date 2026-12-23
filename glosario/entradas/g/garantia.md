# Garantía

[↑ Glosario](../../README.md) · [← Gap](./gap.md) · [Garantías de entrega →](./garantias-de-entrega.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md)

## Definición

Una **garantía** es un compromiso verificable sobre el comportamiento de una operación bajo condiciones y fallos declarados ([SE-P32-C012](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-proyecto-servicio-distribuido-con-degradacion/README.md)). Una garantía bien escrita dice qué operación, bajo qué fallo y con qué límite. No es un adjetivo («confiable») ni una intención: es una afirmación que se puede comprobar y que puede cumplirse o violarse.

## Por qué importa

Quien usa una operación decide en función de lo que cree garantizado. Si cree más de lo prometido, construye sobre arena; si la promesa es vaga, nadie puede probarla. Escribir garantías precisas cambia qué se comunica a otros equipos, qué se prueba y qué se asume.

## Cómo funciona

Una garantía tiene tres partes: la **operación** (guardar una entrega), el **fallo** o condición declarados (caída del nodo, red particionada) y el **límite** (en cuánto tiempo, con qué orden, a quién).

En redes ([SE-P03-C004](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c004-tcp-udp-quic-y-decisiones-de-transporte/README.md)) se ve la ausencia de garantías como diseño: UDP preserva fronteras de datagrama y aporta comprobación mínima, pero no promete entrega, orden, unicidad ni control de congestión para la aplicación. Eso es adecuado cuando importa la actualidad y perder una muestra es mejor que acumular retraso (voz, vídeo, telemetría de alta frecuencia), o cuando la aplicación necesita sus propias reglas; quien lo elige asume orden, duplicados, pérdida y congestión, y QUIC ofrece esas garantías sobre UDP. En [SE-P32-C012](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-proyecto-servicio-distribuido-con-degradacion/README.md), la garantía de un sistema de entregas distingue estados («recibida» y «guardada») porque el acuse en el momento de encolar no garantiza persistencia.

## Ejemplo

[SE-P32-C012](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-proyecto-servicio-distribuido-con-degradacion/README.md): un estudiante tiene acuse pero no entrega porque el acuse se emitió al encolar sin distinguir estados. La garantía corregida: «recibida» significa encolada; «guardada» significa persistida con réplica. Ilustración:

```text
Garantía: tras responder "guardada", la entrega sobrevive a la caída de un nodo y es legible en ≤ 5 s.
```

## Errores y confusiones comunes

- **Acuse sin estados.** Causa: se emite el acuse al encolar sin distinguir qué se cumplió; corrección: estados «recibida» y «guardada» en la garantía ([SE-P32-C012](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-proyecto-servicio-distribuido-con-degradacion/README.md)).
- **Confundir política con garantía.** Round robin, menor carga o hashing son políticas de selección, no garantías de igualdad ([SE-P03-C008](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c008-proxies-balanceadores-gateways-y-cdn/README.md)).
- **Asumir garantías que el protocolo no da.** Esperar orden o entrega de UDP.

## Límites y cuándo no aplica

Una garantía solo vale bajo las condiciones declaradas: fuera de ellas no se promete nada. Garantías muy fuertes cuestan latencia o disponibilidad, así que no siempre conviene exigir la más fuerte. Y una garantía no verificada es una intención: debe tener una prueba o una observación que la sostenga.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P02-C012](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c012-proyecto-kit-de-diagnostico-multiplataforma/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Compromiso](../c/compromiso.md), [Condición](../c/condicion.md), [Operación](../o/operacion.md), [Sobre](../s/sobre.md), [Alcance](../a/alcance.md), [ARP](../a/arp.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P03-C001 — Modelos OSI y TCP/IP como herramientas de diagnóstico](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c001-modelos-osi-y-tcp-ip-como-herramientas-de-diagnostico/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P03-C002 — Ethernet, Wi-Fi, direccionamiento y redes locales](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c002-ethernet-wi-fi-direccionamiento-y-redes-locales/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P03-C003 — IPv4, IPv6, subredes, rutas y NAT](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c003-ipv4-ipv6-subredes-rutas-y-nat/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P03-C004 — TCP, UDP, QUIC y decisiones de transporte](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c004-tcp-udp-quic-y-decisiones-de-transporte/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P03-C005 — DNS, nombres, resolución y fallos](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c005-dns-nombres-resolucion-y-fallos/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P03-C006 — HTTP, semántica, caché y negociación](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c006-http-semantica-cache-y-negociacion/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P03-C007 — TLS, certificados y confianza en tránsito](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c007-tls-certificados-y-confianza-en-transito/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P03-C008 — Proxies, balanceadores, gateways y CDN](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c008-proxies-balanceadores-gateways-y-cdn/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P03-C009 — Sockets, conexiones persistentes y tiempo real](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c009-sockets-conexiones-persistentes-y-tiempo-real/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P03-C010 — Captura, medición y diagnóstico de tráfico](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c010-captura-medicion-y-diagnostico-de-trafico/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P03-C011 — Taller: seguir una petición de extremo a extremo](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c011-taller-seguir-una-peticion-de-extremo-a-extremo/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P03-C012 — Proyecto: servicio observable y tolerante a fallos de red](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c012-proyecto-servicio-observable-y-tolerante-a-fallos-de-red/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P32-C012 — Proyecto: servicio distribuido con degradación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-proyecto-servicio-distribuido-con-degradacion/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

**También se usa en** (158 clases más lo mencionan; las que más):

[SE-P26-C007](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c007-enterprise-integration-patterns-como-lenguaje-comun/README.md), [SE-P22-C006](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c006-protocolos-iot-y-conectividad-intermitente/README.md), [SE-P21-C004](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c004-almacenamiento-local-y-sincronizacion/README.md), [SE-P32-C008](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c008-idempotencia-y-procesamiento-distribuido/README.md), [SE-P04-C008](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c008-heuristicas-aproximacion-y-limites-computacionales/README.md), [SE-P13-C007](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c007-openapi-asyncapi-graphql-y-contratos-de-eventos/README.md), [SE-P27-C006](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c006-event-driven-cqrs-y-event-sourcing/README.md), [SE-P29-C007](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c007-replicacion-particion-y-distribucion/README.md).

**Aparece en los casos de estudio:** [WhatsApp](../../../casos/exito/whatsapp.md), [Amazon](../../../casos/exito/amazon.md), [Spotify](../../../casos/exito/spotify.md), [Airbnb](../../../casos/exito/airbnb.md), [Stripe](../../../casos/exito/stripe.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [RFC 9293 — Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.
- [RFC 768 — User Datagram Protocol](https://www.rfc-editor.org/rfc/rfc768) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.
- [RFC 9000 — QUIC](https://www.rfc-editor.org/rfc/rfc9000) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.
- [RFC 8446 — TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.
- [RFC 5280 — Internet X.509 PKI Certificate and CRL Profile](https://www.rfc-editor.org/rfc/rfc5280) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.

---

[↑ Glosario](../../README.md) · [← Gap](./gap.md) · [Garantías de entrega →](./garantias-de-entrega.md)
