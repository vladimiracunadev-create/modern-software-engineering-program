# Recolector

[↑ Glosario](../../README.md) · [← Rechazo implícito](./rechazo-implicito.md) · [Recolector cíclico →](./recolector-ciclico.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** G — Operación, evolución y liderazgo · **Primera aparición:** [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md)

## Definición

Proceso que recibe, procesa y reenvía la telemetría.

Definición de trabajo de [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md).

## Por qué importa

En [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md), el tema «Modelo de instrumentación» importa porque distinguir API, SDK, procesador, exportador y recolector evita instalar piezas que no hacen lo que se espera.

## Cómo funciona

Según [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md):

OpenTelemetry separa la **API** (lo que llama el código de la aplicación: crear un span, poner un atributo) del **SDK** (la implementación: procesa y exporta). Un proveedor de trazas (`TracerProvider`) crea trazadores; cada span se entrega a un **procesador** (por lotes o simple), que lo pasa a un **exportador** (normalmente por el protocolo OTLP) que lo envía a un **recolector** o a un almacén. El recolector es un proceso aparte con receptores, procesadores y exportadores propios: puede agrupar, filtrar, muestrear y enrutar. La causa de separar API y SDK es que una biblioteca puede instrumentarse con la API sin imponer un SDK a quien la usa; sin SDK, las llamadas no hacen nada.

Según [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md):

El equipo de la plataforma instrumenta primero el productor y el consumidor de la cola, porque es la frontera con peor propagación, y añade una métrica de calidad de la propia telemetría: la fracción de spans consumidores sin padre. Pone un recolector de primer nivel que enruta por identificador de traza y uno de segundo nivel con la política «guardar todo error, toda traza de más de un segundo y el 1 % del resto». En las métricas derivadas usa la ruta con plantilla y deja el identificador de entrega en el span. Compara esta organización con la original en tres casos: un error de un curso pequeño, una subida lenta en hora punta y un cambio que añade el identificador de usuario como dimensión.

## Ejemplo

Ejemplo de [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md) (sección «Ejemplo profesional»):

El equipo de la plataforma instrumenta primero el productor y el consumidor de la cola, porque es la frontera con peor propagación, y añade una métrica de calidad de la propia telemetría: la fracción de spans consumidores sin padre. Pone un recolector de primer nivel que enruta por identificador de traza y uno de segundo nivel con la política «guardar todo error, toda traza de más de un segundo y el 1 % del resto». En las métricas derivadas usa la ruta con plantilla y deja el identificador de entrega en el span.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **El muestreo de cola guarda fragmentos** — causa: spans de una traza repartidos entre recolectores. Corrección: enrutar por identificador de traza en el primer nivel. ([SE-P41-C011](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Su costo es doble: hay que retener los spans en memoria hasta decidir, y todos los spans de una traza deben llegar al **mismo** recolector; si el tráfico se reparte al azar entre varios recolectores, cada uno ve un fragmento y decide con información parcial. ([SE-P41-C011](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P41-C003](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c003-metricas-dimensiones-y-cardinalidad/README.md), [SE-P41-C004](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Proceso](../p/proceso.md), [Telemetría](../t/telemetria.md), [Enlace de span](../e/enlace-de-span.md), [Muestreo de cabeza](../m/muestreo-de-cabeza.md), [Muestreo de cola](../m/muestreo-de-cola.md), [Portador](../p/portador.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

**También se usa en** (8 clases más lo mencionan; las que más):

[SE-P01-C009](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c009-runtimes-maquinas-virtuales-y-recoleccion-de-basura/README.md), [SE-P41-C004](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md), [SE-P05-C011](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md), [SE-P07-C010](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c010-complejidad-empirica-benchmarks-y-perfiles/README.md), [SE-P01-C006](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c006-memoria-caches-almacenamiento-y-jerarquias/README.md), [SE-P05-C006](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md), [SE-P07-C001](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c001-arreglos-listas-y-secuencias/README.md), [SE-P36-C005](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c005-perfiles-benchmarks-y-errores-de-medicion/README.md).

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

[↑ Glosario](../../README.md) · [← Rechazo implícito](./rechazo-implicito.md) · [Recolector cíclico →](./recolector-ciclico.md)
