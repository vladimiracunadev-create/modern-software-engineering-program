# Muestreo de cabeza

[↑ Glosario](../../README.md) · [← Muestreo de auditoría](./muestreo-de-auditoria.md) · [Muestreo de cola →](./muestreo-de-cola.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** G — Operación, evolución y liderazgo · **Primera aparición:** [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md)

## Definición

Decisión de guardar una traza al iniciarla, sin conocer el resultado.

Definición de trabajo de [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md).

## Por qué importa

En [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md), el tema «Muestreo de cabeza y de cola» importa porque decidir antes de conocer el resultado descarta los errores; decidir después cuesta memoria y enrutado.

## Cómo funciona

Según [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md):

El muestreo de **cabeza** decide al crear el span raíz, antes de saber qué ocurrirá: barato y sin estado, pero ciego al resultado, de modo que descarta con la misma probabilidad los errores y los éxitos. La decisión viaja en la bandera de `traceparent` y las demás partes la respetan (un muestreador «basado en el padre»). El muestreo de **cola** decide cuando la traza terminó, con todos los spans a la vista, y puede conservar todo error y toda traza lenta. Su costo es doble: hay que retener los spans en memoria hasta decidir, y todos los spans de una traza deben llegar al **mismo** recolector; si el tráfico se reparte al azar entre varios recolectores, cada uno ve un fragmento y decide con información parcial.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md):

El equipo de la plataforma instrumenta primero el productor y el consumidor de la cola, porque es la frontera con peor propagación, y añade una métrica de calidad de la propia telemetría: la fracción de spans consumidores sin padre. Pone un recolector de primer nivel que enruta por identificador de traza y uno de segundo nivel con la política «guardar todo error, toda traza de más de un segundo y el 1 % del resto».

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Los errores raros nunca aparecen** — causa: muestreo de cabeza ciego al resultado. Corrección: muestreo de cola que conserve errores y lentitudes. ([SE-P41-C011](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- El muestreo de **cabeza** decide al crear el span raíz, antes de saber qué ocurrirá: barato y sin estado, pero ciego al resultado, de modo que descarta con la misma probabilidad los errores y los éxitos. ([SE-P41-C011](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md))

## Relación con otros conceptos

- **Prerrequisito:** [Traza](../t/traza.md).
- **Ver también:** [Resultado](../r/resultado.md), [Enlace de span](../e/enlace-de-span.md), [Muestreo de cola](./muestreo-de-cola.md), [Portador](../p/portador.md), [Propagador](../p/propagador.md), [Recolector](../r/recolector.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

**También se usa en** (2 clases más lo mencionan; las que más):

[SE-P41-C004](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md), [SE-P41-C012](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [OpenTelemetry: trazas](https://opentelemetry.io/docs/concepts/signals/traces/) — spans, tipos y relaciones; autoridad: proyecto OpenTelemetry (CNCF).
- [OpenTelemetry: propagación de contexto](https://opentelemetry.io/docs/concepts/context-propagation/) — portadores, inyección y extracción; autoridad: proyecto OpenTelemetry.
- [OpenTelemetry: muestreo](https://opentelemetry.io/docs/concepts/sampling/) — cabeza, cola y sus requisitos; autoridad: proyecto OpenTelemetry.
- [W3C Trace Context](https://www.w3.org/TR/trace-context/) — `traceparent`, `tracestate` y bandera de muestreo; autoridad: W3C (recomendación).
- [OpenTelemetry Collector](https://opentelemetry.io/docs/collector/) — receptores, procesadores y exportadores; autoridad: proyecto OpenTelemetry.

---

[↑ Glosario](../../README.md) · [← Muestreo de auditoría](./muestreo-de-auditoria.md) · [Muestreo de cola →](./muestreo-de-cola.md)
