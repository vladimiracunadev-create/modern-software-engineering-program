# Gateway

[↑ Glosario](../../README.md) · [← Gate](./gate.md) · [Gemelo simulado →](./gemelo-simulado.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md)

## Definición

Siguiente salto usado para alcanzar otras redes.

Definición de trabajo de [SE-P03-C002 — Ethernet, Wi-Fi, direccionamiento y redes locales](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c002-ethernet-wi-fi-direccionamiento-y-redes-locales/README.md).

## Por qué importa

En [SE-P28-C005 — BFF, API gateway y service mesh](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md), el tema «Gateway» importa porque centraliza autenticación, límites y enrutamiento en el borde.

## Cómo funciona

Según [SE-P28-C005 — BFF, API gateway y service mesh](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md):

El gateway responde «¿quién puede entrar y por dónde?»: enrutamiento, autenticación, límites de tasa, terminación de TLS, a veces agregación simple. El BFF responde «¿qué necesita esta pantalla?»: una API pensada para un tipo de cliente, propiedad del equipo que construye ese cliente, que consume los servicios y devuelve exactamente lo que la interfaz usa. La malla responde «¿cómo se hablan los servicios entre sí?»: cifrado, reintentos, plazos, métricas, políticas de acceso entre servicios, aplicados por proxies sin cambiar el código de cada uno. Se confunden porque los tres son proxies en algún sentido; se distinguen por su dueño y por su dirección del tráfico (norte-sur frente a este-oeste).

Según [SE-P28-C005 — BFF, API gateway y service mesh](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md):

El equipo móvil de *Avisos* mide la pantalla de inicio en una red 3G simulada y observa que la mayor parte del tiempo se va en tres idas y vueltas y en descargar listas completas. Propone un BFF móvil. El equipo de plataforma, que mantiene el gateway, propone en cambio que el gateway agregue las llamadas. Discuten con los números del modelo: agregar ahorra una ronda; proyectar ahorra bytes y, además, independiza al equipo móvil. Deciden un BFF móvil propiedad del equipo móvil, que consume los servicios a través del gateway existente (para no duplicar autenticación) y que no contiene reglas de dominio: solo composición y formato.

## Ejemplo

Ejemplo de [SE-P28-C005 — BFF, API gateway y service mesh](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md) (sección «Ejemplo mínimo»):

`compare_digest` compara en tiempo constante, lo que evita revelar por el tiempo cuántos caracteres coinciden. Un servicio que trata `forged` como válida porque «ya pasó por el gateway» es el fallo que la clase demuestra.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Suponer que ARP funciona entre subredes** — causa: ARP solo opera dentro del dominio de difusión. Corrección: revisar el gateway y la tabla de rutas. ([SE-P03-C002](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c002-ethernet-wi-fi-direccionamiento-y-redes-locales/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- El gateway responde «¿quién puede entrar y por dónde?»: enrutamiento, autenticación, límites de tasa, terminación de TLS, a veces agregación simple. ([SE-P28-C005](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md))
- Diferencia `sin asociación`, `sin dirección`, `vecino no resuelto` y `gateway sin respuesta`; restaura automáticamente la configuración original. ([SE-P03-C002](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c002-ethernet-wi-fi-direccionamiento-y-redes-locales/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P03-C001](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c001-modelos-osi-y-tcp-ip-como-herramientas-de-diagnostico/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Salto](../s/salto.md), [Agregación](../a/agregacion.md), [Alcance](../a/alcance.md), [API gateway](../a/api-gateway.md), [ARP](../a/arp.md), [BFF](../b/bff.md).
- **Se confunde con:** **Punto profesional.** La clase existe para que distingas tres componentes que se confunden en casi todas las conversaciones de arquitectura: el API gateway, el BFF (backend for frontend) y la malla de servicios.

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P03-C002 — Ethernet, Wi-Fi, direccionamiento y redes locales](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c002-ethernet-wi-fi-direccionamiento-y-redes-locales/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P28-C005 — BFF, API gateway y service mesh](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md) — [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md), Estilos arquitectónicos.

**También se usa en** (11 clases más lo mencionan; las que más):

[SE-P03-C008](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c008-proxies-balanceadores-gateways-y-cdn/README.md), [SE-P03-C003](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c003-ipv4-ipv6-subredes-rutas-y-nat/README.md), [SE-P03-C007](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c007-tls-certificados-y-confianza-en-transito/README.md), [SE-P03-C009](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c009-sockets-conexiones-persistentes-y-tiempo-real/README.md), [SE-P22-C008](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c008-identidad-de-dispositivo-y-gestion-de-claves/README.md), [SE-P22-C009](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c009-edge-gateways-y-procesamiento-local/README.md), [SE-P22-C010](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c010-safety-seguridad-y-vida-util-prolongada/README.md), [SE-P28-C004](../../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [RFC 826 — An Ethernet Address Resolution Protocol](https://www.rfc-editor.org/rfc/rfc826) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.
- [RFC 894 — IP Datagrams over Ethernet Networks](https://www.rfc-editor.org/rfc/rfc894) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.
- [RFC 1122 — Requirements for Internet Hosts: Communication Layers](https://www.rfc-editor.org/rfc/rfc1122) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.

---

[↑ Glosario](../../README.md) · [← Gate](./gate.md) · [Gemelo simulado →](./gemelo-simulado.md)
