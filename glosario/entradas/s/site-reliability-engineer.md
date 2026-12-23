# Site Reliability Engineer

[↑ Glosario](../../README.md) · [← Sistema operativo](./sistema-operativo.md) · [Situación peligrosa →](./situacion-peligrosa.md)

> **Tipo:** rol profesional · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** Rutas por rol · **Primera aparición:** [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md)

## Definición

Aplica ingeniería de software a la confiabilidad: convierte expectativas de servicio en señales, automatización, límites de riesgo y aprendizaje operativo.

Guía completa: [Site Reliability Engineer](../../../roles/site-reliability-engineer.md).

## Por qué importa

SRE gestiona la tensión entre velocidad de cambio y confiabilidad mediante objetivos explícitos. Define SLI/SLO, usa error budgets, reduce toil con software y aprende de incidentes sin buscar culpables. No promete disponibilidad infinita: acuerda qué nivel de servicio importa y qué inversión lo sostiene.

## Cómo funciona

La guía conecta cada responsabilidad del puesto con partes y clases concretas, con evidencia y proyecto integrador; el recorrido está en la guía enlazada.

## Ejemplo

La guía incluye un escenario de fallo, métricas con sus trampas y un plan 30/60/90; ábrela para el ejemplo completo.

## Errores y confusiones comunes

Un rol no es un cargo ni una lista de herramientas: la guía separa responsabilidades, límites y roles adyacentes.

## Límites y cuándo no aplica

Una ruta profesional no elimina prerrequisitos: las clases siguen la secuencia del programa y la guía solo ordena las de apoyo.

## Relación con otros conceptos

- **Prerrequisito:** las partes del núcleo de la guía.
- **Ver también:** las demás guías del [índice de rutas](../../../roles/README.md).
- **Se confunde con:** un cargo de empresa; la guía describe una ruta de aprendizaje, no un puesto.

## Dónde se enseña

Guía de rol: [Site Reliability Engineer](../../../roles/site-reliability-engineer.md).

**Se define o se desarrolla en:**

- [SE-P03-C004 — TCP, UDP, QUIC y decisiones de transporte](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c004-tcp-udp-quic-y-decisiones-de-transporte/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P03-C005 — DNS, nombres, resolución y fallos](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c005-dns-nombres-resolucion-y-fallos/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P03-C008 — Proxies, balanceadores, gateways y CDN](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c008-proxies-balanceadores-gateways-y-cdn/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P03-C010 — Captura, medición y diagnóstico de tráfico](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c010-captura-medicion-y-diagnostico-de-trafico/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P23-C003 — eBPF: observabilidad, red y seguridad en el kernel](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c003-ebpf-observabilidad-red-y-seguridad-en-el-kernel/README.md) — [Parte 23](../../../classes/part-23-runtimes-y-plataformas-modernas/README.md), Runtimes y plataformas modernas.
- [SE-P23-C006 — Contenedores, microVM y sandboxes](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c006-contenedores-microvm-y-sandboxes/README.md) — [Parte 23](../../../classes/part-23-runtimes-y-plataformas-modernas/README.md), Runtimes y plataformas modernas.
- [SE-P23-C010 — Confianza cero en la práctica](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c010-confianza-cero-en-la-practica/README.md) — [Parte 23](../../../classes/part-23-runtimes-y-plataformas-modernas/README.md), Runtimes y plataformas modernas.
- [SE-P23-C011 — Taller: elegir y aislar un runtime para una carga no confiable](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c011-taller-elegir-y-aislar-un-runtime-para-una-carga-no-confiable/README.md) — [Parte 23](../../../classes/part-23-runtimes-y-plataformas-modernas/README.md), Runtimes y plataformas modernas.
- [SE-P26-C007 — Enterprise Integration Patterns como lenguaje común](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c007-enterprise-integration-patterns-como-lenguaje-comun/README.md) — [Parte 26](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/README.md), Patrones de diseño, empresariales y de resiliencia.
- [SE-P26-C008 — Resiliencia: timeout, retry con jitter y circuit breaker](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c008-resiliencia-timeout-retry-con-jitter-y-circuit-breaker/README.md) — [Parte 26](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/README.md), Patrones de diseño, empresariales y de resiliencia.
- [SE-P26-C009 — Resiliencia: bulkhead, sidecar, ambassador y degradación](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c009-resiliencia-bulkhead-sidecar-ambassador-y-degradacion/README.md) — [Parte 26](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/README.md), Patrones de diseño, empresariales y de resiliencia.
- [SE-P26-C010 — Antipatrones y deuda de diseño](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c010-antipatrones-y-deuda-de-diseno/README.md) — [Parte 26](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/README.md), Patrones de diseño, empresariales y de resiliencia.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de la ruta están en la sección «Fuentes» de la guía de rol enlazada.

---

[↑ Glosario](../../README.md) · [← Sistema operativo](./sistema-operativo.md) · [Situación peligrosa →](./situacion-peligrosa.md)
