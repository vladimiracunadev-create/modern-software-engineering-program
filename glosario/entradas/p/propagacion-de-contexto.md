# Propagación de contexto

[↑ Glosario](../../README.md) · [← Propagación](./propagacion.md) · [Propagador →](./propagador.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 31](../../../classes/part-31-integracion-eventos-y-mensajeria/README.md)

## Definición

Reenvío del contexto de una traza en los encabezados o atributos de cada llamada o mensaje.

Definición de trabajo de [SE-P31-C010 — Observabilidad y seguridad de integraciones](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c010-observabilidad-y-seguridad-de-integraciones/README.md).

## Por qué importa

En [SE-P41-C004 — Trazas distribuidas y contexto](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md), el tema «Propagación de contexto» importa porque sin contexto, la traza se parte.

## Cómo funciona

Según [SE-P41-C004 — Trazas distribuidas y contexto](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md), en la sección «Propagación de contexto»:

Para que un servicio conecte su span con el del llamador, recibe el **contexto**: el identificador de la traza y el del span padre. El estándar W3C lo transporta en la cabecera `traceparent`, con la forma `00-<traza de 32 hex>-<span de 16 hex>-<banderas de 2 hex>`; por ejemplo, `00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01`. Los identificadores de ceros son inválidos, las letras van en minúsculas y las banderas indican, entre otras cosas, si la traza está muestreada. Un receptor debe rechazar una cabecera mal formada y empezar una traza nueva; uno que la acepta con mayúsculas o con campos cortos produce identificadores que no coinciden con los del emisor. La **propagación** es la obligación de copiar ese contexto a toda llamada saliente.

## Ejemplo

Caso medido en la sección «Propagación de contexto» de [SE-P41-C004 — Trazas distribuidas y contexto](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md):

Para que un servicio conecte su span con el del llamador, recibe el **contexto**: el identificador de la traza y el del span padre. El estándar W3C lo transporta en la cabecera `traceparent`, con la forma `00-<traza de 32 hex>-<span de 16 hex>-<banderas de 2 hex>`; por ejemplo, `00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01`. Los identificadores de ceros son inválidos, las letras van en minúsculas y las banderas indican, entre otras cosas, si la traza está muestreada.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P41-C004 — Trazas distribuidas y contexto](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md)) son:

- **Hay trazas huérfanas de 3 segundos** — causa: contexto perdido en un grupo de hilos o en una cola. Corrección: copiar el contexto explícitamente y probar la frontera.
- **Una traza está completa pero la mejora no llega** — causa: se optimizó un span fuera de la ruta crítica. Corrección: calcular la ruta crítica antes de elegir.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P41-C004 — Trazas distribuidas y contexto](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md)) son: Las definiciones son operativas para la API de entregas. No convierten términos con una historia más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron tres experimentos con tiempo virtual y semillas fijas en Windows y Ubuntu (WSL2) con resultados idénticos.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P31-C009](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c009-anti-corruption-layers-y-traduccion-de-modelos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Atributo](../a/atributo.md), [Contextos](../c/contextos.md), [Traza](../t/traza.md), [Contexto de traza](../c/contexto-de-traza.md), [Identificador de correlación](../i/identificador-de-correlacion.md), [Lista de permitidos](../l/lista-de-permitidos.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P31-C010 — Observabilidad y seguridad de integraciones](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c010-observabilidad-y-seguridad-de-integraciones/README.md) — [Parte 31](../../../classes/part-31-integracion-eventos-y-mensajeria/README.md), Integración, eventos y mensajería.
- [SE-P41-C004 — Trazas distribuidas y contexto](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P41-C011](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [OpenTelemetry: propagación de contexto](https://opentelemetry.io/docs/concepts/context-propagation/) — cómo viaja el contexto; autoridad: proyecto OpenTelemetry (CNCF).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/) — formato y reglas de `traceparent`; autoridad: Recomendación del W3C.
- [OpenTelemetry: muestreo](https://opentelemetry.io/docs/concepts/sampling/) — muestreo de cabeza y de cola; autoridad: proyecto OpenTelemetry (CNCF).
- [Sigelman et al., «Dapper»](https://research.google/pubs/dapper-a-large-scale-distributed-systems-tracing-infrastructure/) — trazado distribuido de bajo coste; autoridad: informe técnico de Google Research.
- [Python: re](https://docs.python.org/3/library/re.html) — expresiones regulares usadas para validar el formato; autoridad: documentación de Python.

---

[↑ Glosario](../../README.md) · [← Propagación](./propagacion.md) · [Propagador →](./propagador.md)
