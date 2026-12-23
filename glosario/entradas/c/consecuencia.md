# Consecuencia

[↑ Glosario](../../README.md) · [← Conocimiento tácito y supuestos](./conocimiento-tacito-y-supuestos.md) · [Consecuencia negativa →](./consecuencia-negativa.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 26](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/README.md)

## Definición

Efecto del patrón, favorable o costoso, sobre otras cualidades.

Definición de trabajo de [SE-P26-C001 — Criterios para usar un catálogo de patrones](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c001-criterios-para-usar-un-catalogo-de-patrones/README.md).

## Por qué importa

En [SE-P26-C001 — Criterios para usar un catálogo de patrones](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c001-criterios-para-usar-un-catalogo-de-patrones/README.md), el tema «Qué es un patrón» importa porque sin contexto y consecuencias, un patrón es solo una forma

## Cómo funciona

Según [SE-P26-C001 — Criterios para usar un catálogo de patrones](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c001-criterios-para-usar-un-catalogo-de-patrones/README.md):

El formato del catálogo de la Gang of Four fija lo que debe llevar un patrón: un **nombre** que permita conversar, el **problema** y su contexto, la **solución** como estructura de clases y colaboraciones, y las **consecuencias** con sus ventajas y costos. Cuando se aplica un patrón sin contexto ni consecuencias, queda solo la forma: una jerarquía de clases cuyo propósito nadie recuerda. Por eso el criterio de esta clase obliga a escribir las cinco partes aunque la solución sea conocida. El esfuerzo no es burocrático: la segunda y la cuarta suelen revelar que el contexto no es el del catálogo.

Según [SE-P26-C001 — Criterios para usar un catálogo de patrones](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c001-criterios-para-usar-un-catalogo-de-patrones/README.md):

Con las cinco partes: contexto, fuerza, solución, consecuencias y salida. Una revisión que pregunta «¿qué dolor resuelve esto hoy?» es más útil que una que pregunta «¿es el patrón correcto?».

## Ejemplo

Ejemplo de [SE-P26-C001 — Criterios para usar un catálogo de patrones](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c001-criterios-para-usar-un-catalogo-de-patrones/README.md) (sección «Preguntas frecuentes»):

Con las cinco partes: contexto, fuerza, solución, consecuencias y salida. Una revisión que pregunta «¿qué dolor resuelve esto hoy?» es más útil que una que pregunta «¿es el patrón correcto?».

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Cuando se aplica un patrón sin contexto ni consecuencias, queda solo la forma: una jerarquía de clases cuyo propósito nadie recuerda. ([SE-P26-C001](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c001-criterios-para-usar-un-catalogo-de-patrones/README.md))

## Relación con otros conceptos

- **Prerrequisito:** ninguno declarado en las clases.
- **Ver también:** [Efecto](../e/efecto.md), [Patrón](../p/patron.md), [Sobre](../s/sobre.md), [Condición de salida](./condicion-de-salida.md), [Costo estructural](./costo-estructural.md), [Fuerza](../f/fuerza.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P26-C001 — Criterios para usar un catálogo de patrones](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c001-criterios-para-usar-un-catalogo-de-patrones/README.md) — [Parte 26](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/README.md), Patrones de diseño, empresariales y de resiliencia.

**También se usa en** (226 clases más lo mencionan; las que más):

[SE-P28-C012](../../../classes/part-28-estilos-arquitectonicos/se-p28-c012-proyecto-decision-arquitectonica-defendida-con-adr/README.md), [SE-P10-C001](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c001-problemas-sintomas-necesidades-y-oportunidades/README.md), [SE-P27-C009](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c009-trade-offs-adr-y-evaluacion-de-alternativas/README.md), [SE-P10-C011](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c011-taller-convertir-una-peticion-en-un-problema-investigable/README.md), [SE-P17-C004](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c004-adrs-rfcs-y-registro-de-decisiones/README.md), [SE-P00-C008](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c008-restricciones-riesgos-y-compromisos-entre-atributos/README.md), [SE-P41-C005](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c005-sli-slo-sla-y-presupuestos-de-error/README.md), [SE-P00-C011](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c011-taller-anatomia-verificable-de-un-producto-real/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md), [WhatsApp](../../../casos/exito/whatsapp.md), [Knight Capital](../../../casos/fallo/knight-capital.md), [TSB Bank](../../../casos/fallo/tsb.md), [Caída global de Meta](../../../casos/fallo/meta-2021.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Conocimiento tácito y supuestos](./conocimiento-tacito-y-supuestos.md) · [Consecuencia negativa →](./consecuencia-negativa.md)
