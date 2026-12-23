# Operación

[↑ Glosario](../../README.md) · [← Operabilidad](./operabilidad.md) · [Operación indeterminada →](./operacion-indeterminada.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 00](../../../classes/part-00-ingenieria-de-software-como-profesion/README.md)

## Definición

**Operación** tiene dos sentidos en el programa que importa distinguir:

- **Fase del ciclo de vida** ([SE-P00-C003](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md)): la etapa en la que el software sirve a quienes lo usan, con niveles de servicio y respuesta. Informa nuevos requisitos y no es el final del producto.
- **Acción individual que un sistema ejecuta** ([SE-P03-C004](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c004-tcp-udp-quic-y-decisiones-de-transporte/README.md), [SE-P03-C012](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c012-proyecto-servicio-observable-y-tolerante-a-fallos-de-red/README.md)): una llamada, una escritura, un cobro; sobre todo cuando importa si puede repetirse sin daño.

## Por qué importa

Tratar la entrega como final del producto deja a la operación, al soporte y a los usuarios con el trabajo invisible ([SE-P00-C003](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md)). Y en el sentido de acción, repetir una operación tras un timeout puede duplicarla: el timeout no prueba que no se ejecutó ([SE-P03-C004](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c004-tcp-udp-quic-y-decisiones-de-transporte/README.md)). Cambia qué se diseña antes del despliegue (responsables, niveles de servicio, retiro) y qué contrato tiene cada acción (idempotencia).

## Cómo funciona

**Fase** ([SE-P00-C003](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md)): un ciclo profesional conserva bucles. Lo aprendido al operar corrige requisitos; una dificultad de retiro revela una decisión de diseño pendiente. Cambiar un proveedor de correo, por ejemplo, involucra a producto (experiencia), ingeniería (contrato), seguridad (secretos), soporte (comunicación), operaciones (observación) y legal (conservación), y el retiro revoca las credenciales antiguas.

**Acción** ([SE-P03-C004](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c004-tcp-udp-quic-y-decisiones-de-transporte/README.md), [SE-P03-C012](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c012-proyecto-servicio-observable-y-tolerante-a-fallos-de-red/README.md)): ante un fallo, un cliente no sabe si la operación se ejecutó o no. Reintentar una operación que no es idempotente produce peticiones duplicadas. Por eso se exige idempotencia, claves de idempotencia o consulta previa del estado, y un plazo finito con una salida diagnóstica que indique la fase donde falló, sin repetir automáticamente.

## Ejemplo

```text
POST /cobros  (Idempotency-Key: 7f3a...)
-> primera vez: cobra y guarda resultado
-> reintento con la misma clave tras un timeout: devuelve el resultado guardado, no cobra otra vez
```

Para la fase, [SE-P00-C003](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md) pide añadir al ciclo operación, evolución, conservación y retiro con responsables.

## Errores y confusiones comunes

- **El ciclo termina en el despliegue.** Causa: se definió entrega como final del producto; corrección: añadir operación, evolución, conservación y retiro con responsables ([SE-P00-C003](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md)).
- **Peticiones duplicadas tras un timeout.** Causa: se reintentan operaciones no idempotentes; corrección: claves de idempotencia o consulta previa del estado ([SE-P03-C012](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c012-proyecto-servicio-observable-y-tolerante-a-fallos-de-red/README.md)).
- **Reintentar un cobro.** El timeout no prueba que no se ejecutó ([SE-P03-C004](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c004-tcp-udp-quic-y-decisiones-de-transporte/README.md)).

## Límites y cuándo no aplica

Si el equipo dice «terminado» sin decir cuál criterio, el trabajo restante queda invisible y suele caer sobre operación, soporte o usuarios ([SE-P00-C003](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md)). En software de un solo uso o desechable, la fase de operación es mínima. Y la idempotencia no se logra con reintentos automáticos: requiere un diseño explícito de la operación.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P00-C001](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c001-software-sistemas-y-productos-fronteras-de-la-disciplina/README.md), [SE-P00-C002](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c002-historia-de-la-crisis-del-software-a-la-ingenieria-continua/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Contrato](../c/contrato.md), [Evidencia negativa](../e/evidencia-negativa.md), [Flujo vertical](../f/flujo-vertical.md), [Fuente de verdad](../f/fuente-de-verdad.md), [Gap](../g/gap.md), [Mantenimiento](../m/mantenimiento.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P00-C003 — Ciclo de vida completo y responsabilidades profesionales](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md) — [Parte 00](../../../classes/part-00-ingenieria-de-software-como-profesion/README.md), Ingeniería de software como profesión.
- [SE-P00-C011 — Taller: anatomía verificable de un producto real](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c011-taller-anatomia-verificable-de-un-producto-real/README.md) — [Parte 00](../../../classes/part-00-ingenieria-de-software-como-profesion/README.md), Ingeniería de software como profesión.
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

**También se usa en** (302 clases más lo mencionan; las que más):

[SE-P32-C006](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c006-consistencia-disponibilidad-y-particiones/README.md), [SE-P32-C014](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md), [SE-P21-C008](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c008-offline-first-y-resolucion-de-conflictos/README.md), [SE-P21-C012](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c012-proyecto-cliente-multiplataforma-con-sincronizacion/README.md), [SE-P27-C003](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c003-monolito-modular-monolith-y-servicios/README.md), [SE-P13-C003](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c003-contratos-invariantes-y-diseno-por-contrato/README.md), [SE-P23-C004](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c004-gpu-y-aceleradores-modelo-de-ejecucion/README.md), [SE-P29-C003](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c003-transacciones-aislamiento-y-concurrencia/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md), [WhatsApp](../../../casos/exito/whatsapp.md), [Uber](../../../casos/exito/uber.md), [Mercado Libre](../../../casos/exito/mercado-libre.md), [Amazon](../../../casos/exito/amazon.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.
- [RFC 9111 — HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.
- [RFC 8446 — TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.
- [RFC 9000 — QUIC](https://www.rfc-editor.org/rfc/rfc9000) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.
- [RFC 1034 — Domain Names: Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.

---

[↑ Glosario](../../README.md) · [← Operabilidad](./operabilidad.md) · [Operación indeterminada →](./operacion-indeterminada.md)
