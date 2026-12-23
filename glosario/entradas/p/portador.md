# Portador

[↑ Glosario](../../README.md) · [← Portabilidad](./portabilidad.md) · [Portafolio →](./portafolio.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** G — Operación, evolución y liderazgo · **Primera aparición:** [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md)

## Definición

Estructura que transporta el contexto entre procesos (una cabecera, un campo de mensaje).

Definición de trabajo de [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md).

## Por qué importa

La clase donde se define, [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md), existe con este propósito: la clase existe para que dejes de tratar la instrumentación como «poner una biblioteca» y la trates como un conjunto de decisiones que se pueden medir: qué contexto cruza cada frontera, qué se muestrea y cuándo se decide, y qué atributos se ponen en cada span sin multiplicar las series.

## Cómo funciona

Según [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md):

El **contexto** es lo que identifica la traza y el span actual; viaja dentro del proceso por el mecanismo del lenguaje y entre procesos dentro de un **portador** (una cabecera HTTP, un campo de un mensaje). Un **propagador** sabe escribir (`inject`) y leer (`extract`) ese contexto; el predeterminado sigue W3C Trace Context y escribe `traceparent`. Las llamadas HTTP con bibliotecas instrumentadas lo hacen solas, y por eso la mayoría de las trazas parten bien. Una cola es otra cosa: el mensaje es el portador y nadie lo inyecta si el productor no usa una biblioteca instrumentada o escribe el mensaje a mano. La consecuencia medible es binaria por frontera: con ella cortada, ninguna traza llega entera, por alta que sea la calidad del resto.

Según [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md):

Reproduce el fallo de la clase: **una traza rota que parece sana**. Desactiva la inyección del `traceparent` en el productor de la cola. **Síntoma:** el panel muestra trazas cortas y ningún error de la subida llega al `worker` con su origen. **Hipótesis rivales:** (a) el `worker` está caído; (b) el contexto se pierde en la cola. **Prueba:** cuenta los spans consumidores sin padre y compara con los mensajes publicados; en el modelo, 20 000 de 20 000 peticiones quedan rotas. **Causa:** el mensaje no lleva portador. **Corrección:** inyectar y extraer el contexto. **Regresión:** una prueba que publica un mensaje, lo consume y comprueba que el identificador de traza del consumidor coincide con el del productor.

## Ejemplo

Ejemplo de [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md) (sección «Ejemplo mínimo»):

El fragmento reproduce una frontera de cola con y sin portador. Antes de ejecutarlo, predice qué devuelve la extracción de un mensaje sin cabecera.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md)) son:

- **Trazas que terminan en la cola** — causa: el mensaje no lleva el contexto. Corrección: inyectar `traceparent` al publicar y extraerlo al consumir.
- **Los errores raros nunca aparecen** — causa: muestreo de cabeza ciego al resultado. Corrección: muestreo de cola que conserve errores y lentitudes.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Una cola es otra cosa: el mensaje es el portador y nadie lo inyecta si el productor no usa una biblioteca instrumentada o escribe el mensaje a mano. ([SE-P41-C011](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P41-C003](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c003-metricas-dimensiones-y-cardinalidad/README.md), [SE-P41-C004](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Contextos](../c/contextos.md), [Estructura](../e/estructura.md), [Proceso](./proceso.md), [Enlace de span](../e/enlace-de-span.md), [Muestreo de cabeza](../m/muestreo-de-cabeza.md), [Muestreo de cola](../m/muestreo-de-cola.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

**También se usa en** (3 clases más lo mencionan; las que más):

[SE-P17-C005](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c005-diagramas-modelos-y-documentacion-visual/README.md), [SE-P38-C002](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c002-identidad-autenticacion-y-sesiones/README.md), [SE-P20-C011](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [OpenTelemetry: propagación de contexto](https://opentelemetry.io/docs/concepts/context-propagation/) — portadores, inyección y extracción; autoridad: proyecto OpenTelemetry.
- [OpenTelemetry: trazas](https://opentelemetry.io/docs/concepts/signals/traces/) — spans, tipos y relaciones; autoridad: proyecto OpenTelemetry (CNCF).
- [OpenTelemetry: muestreo](https://opentelemetry.io/docs/concepts/sampling/) — cabeza, cola y sus requisitos; autoridad: proyecto OpenTelemetry.
- [W3C Trace Context](https://www.w3.org/TR/trace-context/) — `traceparent`, `tracestate` y bandera de muestreo; autoridad: W3C (recomendación).
- [OpenTelemetry Collector](https://opentelemetry.io/docs/collector/) — receptores, procesadores y exportadores; autoridad: proyecto OpenTelemetry.

---

[↑ Glosario](../../README.md) · [← Portabilidad](./portabilidad.md) · [Portafolio →](./portafolio.md)
