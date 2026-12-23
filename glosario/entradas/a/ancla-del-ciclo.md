# Ancla del ciclo

[↑ Glosario](../../README.md) · [← Ancla de confianza](./ancla-de-confianza.md) · [Ancla externa →](./ancla-externa.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 34](../../../classes/part-34-saas-y-plataformas-de-producto/README.md)

## Definición

Día del mes (o fecha del año) a partir del cual se calculan las renovaciones.

Definición de trabajo de [SE-P34-C004 — Suscripciones, ciclos de facturación y dunning](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c004-suscripciones-ciclos-de-facturacion-y-dunning/README.md).

## Por qué importa

La clase donde se define, [SE-P34-C004 — Suscripciones, ciclos de facturación y dunning](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c004-suscripciones-ciclos-de-facturacion-y-dunning/README.md), existe con este propósito: la clase existe para que modeles una suscripción como lo que es: una máquina de estados con fechas, importes y eventos externos, y no como una fila con un campo «plan» y otro «vence».

## Cómo funciona

[SE-P34-C004 — Suscripciones, ciclos de facturación y dunning](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c004-suscripciones-ciclos-de-facturacion-y-dunning/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: consulta la clase para el mecanismo completo.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P34-C004 — Suscripciones, ciclos de facturación y dunning](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c004-suscripciones-ciclos-de-facturacion-y-dunning/README.md):

*Escenario ilustrativo: las cifras y los resultados de este ejemplo son supuestos de la narración, no mediciones.*

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P34-C004 — Suscripciones, ciclos de facturación y dunning](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c004-suscripciones-ciclos-de-facturacion-y-dunning/README.md)) son: Se ejecutaron una máquina de estados, un ciclo anclado y un prorrateo, y se simularon reintentos con semilla 34 y probabilidades del autor; no se llamó a un procesador, no hubo cobros reales ni se trataron impuestos, facturación electrónica ni reconocimiento contable de ingresos. Las probabilidades de recuperación no son las de ningún procesador.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P04-C009](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c009-modelado-de-estado-transiciones-y-eventos/README.md), [SE-P20-C006](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c006-idempotencia-reintentos-y-deduplicacion/README.md), [SE-P31-C004](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c004-entrega-orden-duplicacion-y-semanticas/README.md), [SE-P31-C007](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c007-webhooks-polling-y-suscripciones/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Dunning](../d/dunning.md), [Factura](../f/factura.md), [Máquina de estados](../m/maquina-de-estados.md), [Periodo de gracia](../p/periodo-de-gracia.md), [Prorrateo](../p/prorrateo.md), [Suscripción](../s/suscripcion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P34-C004 — Suscripciones, ciclos de facturación y dunning](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c004-suscripciones-ciclos-de-facturacion-y-dunning/README.md) — [Parte 34](../../../classes/part-34-saas-y-plataformas-de-producto/README.md), SaaS y plataformas de producto.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Ancla de confianza](./ancla-de-confianza.md) · [Ancla externa →](./ancla-externa.md)
