# Propagador

[↑ Glosario](../../README.md) · [← Propagación de contexto](./propagacion-de-contexto.md) · [Propiedad →](./propiedad.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** G — Operación, evolución y liderazgo · **Primera aparición:** [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md)

## Definición

Componente que inyecta y extrae el contexto de un portador.

Definición de trabajo de [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md).

## Por qué importa

La clase donde se define, [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md), existe con este propósito: la clase existe para que dejes de tratar la instrumentación como «poner una biblioteca» y la trates como un conjunto de decisiones que se pueden medir: qué contexto cruza cada frontera, qué se muestrea y cuándo se decide, y qué atributos se ponen en cada span sin multiplicar las series.

## Cómo funciona

Según [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md):

El **contexto** es lo que identifica la traza y el span actual; viaja dentro del proceso por el mecanismo del lenguaje y entre procesos dentro de un **portador** (una cabecera HTTP, un campo de un mensaje). Un **propagador** sabe escribir (`inject`) y leer (`extract`) ese contexto; el predeterminado sigue W3C Trace Context y escribe `traceparent`. Las llamadas HTTP con bibliotecas instrumentadas lo hacen solas, y por eso la mayoría de las trazas parten bien. Una cola es otra cosa: el mensaje es el portador y nadie lo inyecta si el productor no usa una biblioteca instrumentada o escribe el mensaje a mano. La consecuencia medible es binaria por frontera: con ella cortada, ninguna traza llega entera, por alta que sea la calidad del resto.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md):

El equipo de la plataforma instrumenta primero el productor y el consumidor de la cola, porque es la frontera con peor propagación, y añade una métrica de calidad de la propia telemetría: la fracción de spans consumidores sin padre. Pone un recolector de primer nivel que enruta por identificador de traza y uno de segundo nivel con la política «guardar todo error, toda traza de más de un segundo y el 1 % del resto».

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md)) son:

- **Trazas que terminan en la cola** — causa: el mensaje no lleva el contexto. Corrección: inyectar `traceparent` al publicar y extraerlo al consumir.
- **Los errores raros nunca aparecen** — causa: muestreo de cabeza ciego al resultado. Corrección: muestreo de cola que conserve errores y lentitudes.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md)) son: Las definiciones son operativas para la API de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se instrumentó ningún servicio real, no se usó el SDK de OpenTelemetry y los supuestos son del autor. El bloque continúa con `SE-P41-C012`, que cuantifica lo que cuesta la telemetría que esta clase hace crecer, y después con el taller `SE-P41-C015`.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P41-C003](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c003-metricas-dimensiones-y-cardinalidad/README.md), [SE-P41-C004](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Componente](../c/componente.md), [Contextos](../c/contextos.md), [Portador](./portador.md), [Enlace de span](../e/enlace-de-span.md), [Muestreo de cabeza](../m/muestreo-de-cabeza.md), [Muestreo de cola](../m/muestreo-de-cola.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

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

[↑ Glosario](../../README.md) · [← Propagación de contexto](./propagacion-de-contexto.md) · [Propiedad →](./propiedad.md)
