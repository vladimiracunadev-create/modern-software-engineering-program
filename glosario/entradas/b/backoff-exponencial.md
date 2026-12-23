# Backoff exponencial

[↑ Glosario](../../README.md) · [← Backoff](./backoff.md) · [Backport →](./backport.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 26](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/README.md)

## Definición

Espera entre reintentos que crece geométricamente.

Definición de trabajo de [SE-P26-C008 — Resiliencia: timeout, retry con jitter y circuit breaker](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c008-resiliencia-timeout-retry-con-jitter-y-circuit-breaker/README.md).

## Por qué importa

La clase donde se define, [SE-P26-C008 — Resiliencia: timeout, retry con jitter y circuit breaker](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c008-resiliencia-timeout-retry-con-jitter-y-circuit-breaker/README.md), existe con este propósito: la clase existe para que configures **tres controles de una llamada a una dependencia** (cuánto espera, cuántas veces reintenta, cuándo deja de intentar) sabiendo que cada uno puede ayudar o empeorar un incidente según cómo interactúe con los otros y con las demás capas del sistema.

## Cómo funciona

[SE-P26-C008 — Resiliencia: timeout, retry con jitter y circuit breaker](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c008-resiliencia-timeout-retry-con-jitter-y-circuit-breaker/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: consulta la clase para el mecanismo completo.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P26-C008 — Resiliencia: timeout, retry con jitter y circuit breaker](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c008-resiliencia-timeout-retry-con-jitter-y-circuit-breaker/README.md):

*Escenario ilustrativo: las cifras de este ejemplo son supuestos de la narración, no mediciones.*

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P26-C008 — Resiliencia: timeout, retry con jitter y circuit breaker](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c008-resiliencia-timeout-retry-con-jitter-y-circuit-breaker/README.md)) son: La simulación usa un servicio con capacidad fija y una caída total, latencias lognormales elegidas por el autor y un reloj virtual; no se midió una dependencia real ni fallos correlacionados con la carga. El siguiente paso, `SE-P26-C009`, pregunta qué ocurre cuando los plazos no bastan y una dependencia lenta agota los recursos que comparte con las sanas.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P26-C003](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c003-gof-estructurales-adapter-decorator-facade-proxy-y-composite/README.md), [SE-P26-C007](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c007-enterprise-integration-patterns-como-lenguaje-comun/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Espera](../e/espera.md), [Reintentos](../r/reintentos.md), [Circuit breaker](../c/circuit-breaker.md), [Dispersión](../d/dispersion.md), [Presupuesto de reintentos](../p/presupuesto-de-reintentos.md), [Semiabierto](../s/semiabierto.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P26-C008 — Resiliencia: timeout, retry con jitter y circuit breaker](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c008-resiliencia-timeout-retry-con-jitter-y-circuit-breaker/README.md) — [Parte 26](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/README.md), Patrones de diseño, empresariales y de resiliencia.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Backoff](./backoff.md) · [Backport →](./backport.md)
