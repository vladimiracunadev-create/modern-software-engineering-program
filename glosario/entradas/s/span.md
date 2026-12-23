# Span

[↑ Glosario](../../README.md) · [← SOUP](./soup.md) · [Spec-anchored →](./spec-anchored.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** G — Operación, evolución y liderazgo · **Primera aparición:** [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md)

## Definición

Tramo de una traza con nombre, inicio, duración, atributos y referencia a su padre.

Definición de trabajo de [SE-P41-C004 — Trazas distribuidas y contexto](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md): Unidad de trabajo con nombre, tipo, inicio, duración, atributos y estado, que pertenece a una traza.

## Por qué importa

En [SE-P41-C004 — Trazas distribuidas y contexto](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md), el tema «Traza y span» importa porque el modelo define qué se puede preguntar.

## Cómo funciona

Según [SE-P41-C004 — Trazas distribuidas y contexto](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md):

Una **traza** es el recorrido de una petición por un sistema; está formada por **spans**, cada uno con un nombre, un instante de inicio, una duración, atributos y una referencia a su span padre. El conjunto de relaciones padre-hijo forma un árbol. Dos tiempos describen cada span: su duración total, que incluye a sus hijos, y su **tiempo propio**, que es la duración menos el tiempo cubierto por los hijos. El tiempo propio indica dónde se gasta de verdad el tiempo (`SE-P41-C001`). Los atributos del span (endpoint, versión, estado, identificador de institución) son las dimensiones por las que se puede agrupar después, con la misma advertencia de cardinalidad y de datos personales que en las métricas.

Según [SE-P41-C004 — Trazas distribuidas y contexto](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md):

Supón, como caso hipotético de la plataforma y no como medición, que el equipo hace el inventario de fronteras de la API de entregas: pasarela → API (HTTP, propaga solo), API → cola (el cliente de mensajería no copia propiedades), cola → trabajador (el trabajador lee el mensaje sin contexto), trabajador → hilo de procesamiento de archivos (grupo de hilos sin contexto) y trabajador → almacenamiento (HTTP, propaga solo). Tres de las cinco fronteras necesitan trabajo explícito. Escriben una prueba por frontera: enviar un identificador en la entrada y comprobar que el span de salida lo tiene como padre.

## Ejemplo

Ejemplo de [SE-P41-C004 — Trazas distribuidas y contexto](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md) (sección «Ejemplo profesional»):

Supón, como caso hipotético de la plataforma y no como medición, que el equipo hace el inventario de fronteras de la API de entregas: pasarela → API (HTTP, propaga solo), API → cola (el cliente de mensajería no copia propiedades), cola → trabajador (el trabajador lee el mensaje sin contexto), trabajador → hilo de procesamiento de archivos (grupo de hilos sin contexto) y trabajador → almacenamiento (HTTP, propaga solo). Tres de las cinco fronteras necesitan trabajo explícito. Escriben una prueba por frontera: enviar un identificador en la entrada y comprobar que el span de salida lo tiene como padre.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Una traza está completa pero la mejora no llega** — causa: se optimizó un span fuera de la ruta crítica. Corrección: calcular la ruta crítica antes de elegir. ([SE-P41-C004](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md))
- **El muestreo de cola decide mal** — causa: los spans de una traza llegan a recolectores distintos. Corrección: enrutar por hash del identificador de traza. ([SE-P41-C004](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md))
- **El muestreo de cola guarda fragmentos** — causa: spans de una traza repartidos entre recolectores. Corrección: enrutar por identificador de traza en el primer nivel. ([SE-P41-C011](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Una **traza** es el recorrido de una petición por un sistema; está formada por **spans**, cada uno con un nombre, un instante de inicio, una duración, atributos y una referencia a su span padre. ([SE-P41-C004](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md))
- **optimizar el span más largo cuando no está en la ruta crítica**. ([SE-P41-C004](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P41-C002](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c002-logs-estructurados-y-correlacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Atributo](../a/atributo.md), [Estado](../e/estado.md), [Referencia](../r/referencia.md), [Tipo](../t/tipo.md), [Contexto de traza](../c/contexto-de-traza.md), [Enlace de span](../e/enlace-de-span.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P41-C004 — Trazas distribuidas y contexto](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.
- [SE-P41-C011 — OpenTelemetry en la práctica](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

**También se usa en** (7 clases más lo mencionan; las que más):

[SE-P41-C002](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c002-logs-estructurados-y-correlacion/README.md), [SE-P48-C009](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c009-observabilidad-y-evals-del-propio-harness/README.md), [SE-P19-C001](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c001-plataforma-web-html-semantico-y-css/README.md), [SE-P19-C002](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c002-javascript-dom-y-eventos-del-navegador/README.md), [SE-P31-C010](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c010-observabilidad-y-seguridad-de-integraciones/README.md), [SE-P41-C001](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c001-senales-eventos-y-observabilidad-util/README.md), [SE-P41-C012](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [OpenTelemetry: trazas](https://opentelemetry.io/docs/concepts/signals/traces/) — spans, tipos y relaciones; autoridad: proyecto OpenTelemetry (CNCF).
- [Convenciones semánticas de spans HTTP](https://opentelemetry.io/docs/specs/semconv/http/http-spans/) — `http.route` frente a la URL completa; autoridad: proyecto OpenTelemetry.
- [W3C Trace Context](https://www.w3.org/TR/trace-context/) — formato y reglas de `traceparent`; autoridad: Recomendación del W3C.
- [OpenTelemetry: propagación de contexto](https://opentelemetry.io/docs/concepts/context-propagation/) — cómo viaja el contexto; autoridad: proyecto OpenTelemetry (CNCF).
- [OpenTelemetry: muestreo](https://opentelemetry.io/docs/concepts/sampling/) — muestreo de cabeza y de cola; autoridad: proyecto OpenTelemetry (CNCF).

---

[↑ Glosario](../../README.md) · [← SOUP](./soup.md) · [Spec-anchored →](./spec-anchored.md)
