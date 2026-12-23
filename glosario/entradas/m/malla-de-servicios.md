# Malla de servicios

[↑ Glosario](../../README.md) · [← Maldición del optimizador](./maldicion-del-optimizador.md) · [Manejador →](./manejador.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md)

## Definición

Capa de proxies y control que gobierna el tráfico entre servicios.

Definición de trabajo de [SE-P28-C005 — BFF, API gateway y service mesh](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md).

## Por qué importa

La clase donde se define, [SE-P28-C005 — BFF, API gateway y service mesh](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md), existe con este propósito: la clase existe para que distingas tres componentes que se confunden en casi todas las conversaciones de arquitectura: el API gateway, el BFF (backend for frontend) y la malla de servicios.

## Cómo funciona

[SE-P28-C005 — BFF, API gateway y service mesh](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: consulta la clase para el mecanismo completo.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P28-C005 — BFF, API gateway y service mesh](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md):

*Escenario ilustrativo: las cifras y los resultados que aparecen en este ejemplo son supuestos de la narración, no mediciones.*

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P28-C005 — BFF, API gateway y service mesh](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md)) son: Los tamaños son de datos sintéticos, los tiempos de ronda son un modelo con supuestos del autor, el token es una demostración y el proxy es un reenviador mínimo. No se ejecutó ningún gateway, BFF ni malla real. El siguiente paso, `SE-P28-C006`, trata la identidad del inquilino: cómo se impide que los datos de un cliente aparezcan en la respuesta de otro y qué cuesta el aislamiento.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P26-C009](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c009-resiliencia-bulkhead-sidecar-ambassador-y-degradacion/README.md), [SE-P28-C004](../../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Capa](../c/capa.md), [Control](../c/control.md), [Servicio](../s/servicio.md), [Agregación](../a/agregacion.md), [API gateway](../a/api-gateway.md), [BFF](../b/bff.md).
- **Se confunde con:** **Punto profesional.** La clase existe para que distingas tres componentes que se confunden en casi todas las conversaciones de arquitectura: el API gateway, el BFF (backend for frontend) y la malla de servicios.

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P28-C005 — BFF, API gateway y service mesh](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md) — [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md), Estilos arquitectónicos.

**También se usa en** (5 clases más lo mencionan; las que más):

[SE-P23-C010](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c010-confianza-cero-en-la-practica/README.md), [SE-P33-C005](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c005-redes-identidad-y-secretos-en-cloud/README.md), [SE-P39-C008](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c008-canary-blue-green-y-rollback/README.md), [SE-P26-C009](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c009-resiliencia-bulkhead-sidecar-ambassador-y-degradacion/README.md), [SE-P28-C004](../../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Maldición del optimizador](./maldicion-del-optimizador.md) · [Manejador →](./manejador.md)
