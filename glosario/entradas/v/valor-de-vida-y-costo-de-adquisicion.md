# Valor de vida y costo de adquisición

[↑ Glosario](../../README.md) · [← Valor de Shapley](./valor-de-shapley.md) · [Valor definido →](./valor-definido.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** C — Producto, requisitos y especificación · **Primera aparición:** [Parte 11](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/README.md)

## Definición

Margen futuro esperado de un cliente (margen mensual dividido por abandono mensual) y lo que cuesta conseguirlo.

Definición de trabajo de [SE-P11-C001 — Modelos de negocio y sostenibilidad](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c001-modelos-de-negocio-y-sostenibilidad/README.md).

## Por qué importa

La clase donde se define, [SE-P11-C001 — Modelos de negocio y sostenibilidad](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c001-modelos-de-negocio-y-sostenibilidad/README.md), existe con este propósito: la clase existe para separar quién paga, qué valor recibe, cuánto cuesta servirlo y qué mantiene vivo al producto, de modo que una decisión de negocio no descanse en una razón de adquisición que solo funciona con los valores centrales.

## Cómo funciona

Según [SE-P11-C001 — Modelos de negocio y sostenibilidad](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c001-modelos-de-negocio-y-sostenibilidad/README.md):

El margen de contribución de un centro es su ingreso menos lo que cuesta servirlo (infraestructura por alumno, soporte, comisiones). El valor de vida aproxima el margen futuro como margen mensual dividido por abandono mensual; si el abandono tiende a cero, el valor tiende a infinito, y por eso un abandono pequeño supuesto convierte cualquier negocio en bueno. La razón entre valor de vida y costo de adquisición solo es informativa con un rango, el horizonte declarado y un abandono medido, no deseado.

## Ejemplo

Caso medido en la sección «La razón entre valor de vida y costo de adquisición: un punto o un rango» de [SE-P11-C001 — Modelos de negocio y sostenibilidad](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c001-modelos-de-negocio-y-sostenibilidad/README.md):

La hoja del equipo calcula la razón con valores centrales: 400 alumnos por centro, un precio de 1,5 por alumno y mes, un costo de servir de 0,6 por alumno, 50 de soporte mensual, un abandono de 3 % mensual y 900 de costo de adquisición. El margen mensual es 400 × (1,5 − 0,6) − 50 = 310, el valor de vida 310 / 0,03 = 10 333 y la razón 11,5 veces. Predicción antes de ejecutar: si cada supuesto es incierto, la razón no debería ser un punto.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P11-C001 — Modelos de negocio y sostenibilidad](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c001-modelos-de-negocio-y-sostenibilidad/README.md)) son:

- **La hoja muestra 11 veces y la dirección pide más ventas sin preguntar nada** — causa: se informó la razón con valores centrales y sin intervalo. Corrección: informar p5, mediana y p95 con el supuesto que más contribuye.
- **El plan se equilibra en el mes 4 y la caja se agota en el mes 8** — causa: se miró el flujo mensual y no la caja acumulada. Corrección: calcular la caja mínima y financiar hasta ese punto.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- La razón entre valor de vida y costo de adquisición solo es informativa con un rango, el horizonte declarado y un abandono medido, no deseado. ([SE-P11-C001](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c001-modelos-de-negocio-y-sostenibilidad/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P10-C012](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c012-proyecto-product-brief-respaldado-por-evidencia/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Margen](../m/margen.md), [Concentración](../c/concentracion.md), [Margen de contribución](../m/margen-de-contribucion.md), [Modelo de ingreso](../m/modelo-de-ingreso.md), [Pagador, usuario y decisor](../p/pagador-usuario-y-decisor.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P11-C001 — Modelos de negocio y sostenibilidad](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c001-modelos-de-negocio-y-sostenibilidad/README.md) — [Parte 11](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/README.md), Economía, métricas y decisiones de producto.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Open Source Guides: Getting paid for open source work](https://opensource.guide/getting-paid/) — decisiones de financiación y sostenimiento de un proyecto; autoridad: GitHub, con contribuciones de la comunidad.
- [Strategyzer: The Business Model Canvas](https://www.strategyzer.com/library/the-business-model-canvas) — descripción de un modelo de negocio por bloques; autoridad: Strategyzer (Osterwalder y Pigneur).
- [Why Business Models Matter (Harvard Business Review, 2002)](https://hbr.org/2002/05/why-business-models-matter) — qué es un modelo de negocio y por qué debe poder contrastarse; autoridad: Harvard Business Review (artículo parcialmente de pago).
- [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) — economía de la ingeniería de software y medición; autoridad: IEEE Computer Society.
- [GOV.UK Service Manual: Measuring success](https://www.gov.uk/service-manual/measuring-success) — cómo medir si un servicio cumple su propósito; autoridad: Government Digital Service (Reino Unido).

---

[↑ Glosario](../../README.md) · [← Valor de Shapley](./valor-de-shapley.md) · [Valor definido →](./valor-definido.md)
