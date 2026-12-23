# Agregación

[↑ Glosario](../../README.md) · [← Agilidad criptográfica](./agilidad-criptografica.md) · [Agregación y segmentos →](./agregacion-y-segmentos.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md)

## Definición

Combinar en una respuesta datos de varios servicios.

Definición de trabajo de [SE-P28-C005 — BFF, API gateway y service mesh](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md): Resumen de muchas muestras en una por ventana de tiempo.

## Por qué importa

En [SE-P28-C005 — BFF, API gateway y service mesh](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md), el tema «Agregación» importa porque ahorra rondas al cliente.

## Cómo funciona

Según [SE-P28-C005 — BFF, API gateway y service mesh](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md):

El gateway responde «¿quién puede entrar y por dónde?»: enrutamiento, autenticación, límites de tasa, terminación de TLS, a veces agregación simple. El BFF responde «¿qué necesita esta pantalla?»: una API pensada para un tipo de cliente, propiedad del equipo que construye ese cliente, que consume los servicios y devuelve exactamente lo que la interfaz usa. La malla responde «¿cómo se hablan los servicios entre sí?»: cifrado, reintentos, plazos, métricas, políticas de acceso entre servicios, aplicados por proxies sin cambiar el código de cada uno. Se confunden porque los tres son proxies en algún sentido; se distinguen por su dueño y por su dirección del tráfico (norte-sur frente a este-oeste).

Según [SE-P28-C005 — BFF, API gateway y service mesh](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md):

Una agregación simple (juntar respuestas) es composición; una agregación que decide qué mostrar según reglas de negocio es lógica de dominio y debería vivir en un servicio o en el BFF de quien posee esa experiencia.

## Ejemplo

Ejemplo de [SE-P28-C005 — BFF, API gateway y service mesh](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md) (sección «Preguntas frecuentes»):

Una agregación simple (juntar respuestas) es composición; una agregación que decide qué mostrar según reglas de negocio es lógica de dominio y debería vivir en un servicio o en el BFF de quien posee esa experiencia.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Los picos cortos ya no disparan alertas** — causa: agregación por media con ventana larga. Corrección: guardar el máximo y percentiles, y alertar sobre ellos. ([SE-P41-C012](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- El gateway responde «¿quién puede entrar y por dónde?»: enrutamiento, autenticación, límites de tasa, terminación de TLS, a veces agregación simple. ([SE-P28-C005](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P26-C009](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c009-resiliencia-bulkhead-sidecar-ambassador-y-degradacion/README.md), [SE-P28-C004](../../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Muestra](../m/muestra.md), [Resumen](../r/resumen.md), [Servicio](../s/servicio.md), [Ventana](../v/ventana.md), [API gateway](./api-gateway.md), [BFF](../b/bff.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P28-C005 — BFF, API gateway y service mesh](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md) — [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md), Estilos arquitectónicos.
- [SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

**También se usa en** (21 clases más lo mencionan; las que más):

[SE-P30-C001](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c001-del-dato-operacional-al-analitico/README.md), [SE-P10-C002](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c002-usuarios-actores-trabajos-y-contextos/README.md), [SE-P12-C006](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c006-priorizacion-dependencias-y-negociacion/README.md), [SE-P34-C005](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c005-medicion-de-uso-y-facturacion-por-consumo/README.md), [SE-P15-C005](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c005-estimacion-por-tamano-rango-y-evidencia-historica/README.md), [SE-P24-C002](../../../classes/part-24-software-especializado-y-dominios/se-p24-c002-ingenieria-de-datos-y-procesamiento-analitico/README.md), [SE-P29-C005](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c005-consultas-indices-y-patrones-de-acceso/README.md), [SE-P36-C004](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c004-latencia-throughput-saturacion-y-capacidad/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Google SRE Workbook: Implementing SLOs](https://sre.google/workbook/implementing-slos/) — agregación y ventanas; autoridad: Google (libro técnico, no norma).
- [Prometheus: prácticas de instrumentación](https://prometheus.io/docs/practices/instrumentation/) — etiquetas y cardinalidad; autoridad: proyecto Prometheus (CNCF).
- [Prometheus: nombres y etiquetas](https://prometheus.io/docs/practices/naming/) — cada combinación de etiquetas es una serie; autoridad: proyecto Prometheus.
- [Google SRE Book: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — pocas señales útiles y costo de mantenimiento; autoridad: Google (libro técnico, no norma).
- [OpenTelemetry: muestreo](https://opentelemetry.io/docs/concepts/sampling/) — reducir volumen conservando lo valioso; autoridad: proyecto OpenTelemetry.

---

[↑ Glosario](../../README.md) · [← Agilidad criptográfica](./agilidad-criptografica.md) · [Agregación y segmentos →](./agregacion-y-segmentos.md)
