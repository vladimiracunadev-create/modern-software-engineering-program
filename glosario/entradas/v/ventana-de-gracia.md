# Ventana de gracia

[↑ Glosario](../../README.md) · [← Ventana de exposición](./ventana-de-exposicion.md) · [Ventana de reproceso →](./ventana-de-reproceso.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 34](../../../classes/part-34-saas-y-plataformas-de-producto/README.md)

## Definición

Plazo tras el fin del periodo durante el cual aún se aceptan eventos antes de emitir la factura.

Definición de trabajo de [SE-P34-C005 — Medición de uso y facturación por consumo](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c005-medicion-de-uso-y-facturacion-por-consumo/README.md).

## Por qué importa

En [SE-P34-C005 — Medición de uso y facturación por consumo](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c005-medicion-de-uso-y-facturacion-por-consumo/README.md), el tema «Cierre del periodo» importa porque fija cuándo un número deja de cambiar.

## Cómo funciona

Según [SE-P34-C005 — Medición de uso y facturación por consumo](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c005-medicion-de-uso-y-facturacion-por-consumo/README.md):

Un evento tardío puede llegar en cualquier momento, pero la factura debe emitirse en una fecha. La práctica es una *ventana de gracia*: el periodo se cierra N horas después de su fin (por ejemplo 24 horas) y la factura se emite desde ahí. Los eventos que llegan después del cierre no cambian la factura emitida (es inmutable): se registran como ajuste en la factura siguiente, con su concepto. El borrador previo al cierre se puede recalcular las veces que haga falta porque es una consulta determinista sobre los eventos crudos; la factura emitida no.

Según [SE-P34-C005 — Medición de uso y facturación por consumo](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c005-medicion-de-uso-y-facturacion-por-consumo/README.md):

**Diagnóstico paso a paso.** (1) Se compara el agregado de la tubería con el recálculo nocturno desde los eventos crudos: coinciden con el panel, no con la factura. (2) La factura se calculó con un agregado por hora que el trabajador regeneró durante una migración y que sumó dos veces un lote de la hora 14 del día 17. (3) La tabla de agregados no tenía restricción de unicidad por (cliente, hora, lote), solo una por (cliente, hora) que el trabajador omitió con una opción de «reemplazar» mal configurada. (4) Se detecta con la comparación de cierre: la diferencia es cero salvo en esa hora.

## Ejemplo

Caso medido en la sección «El cierre del periodo fija cuándo un número deja de cambiar» de [SE-P34-C005 — Medición de uso y facturación por consumo](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c005-medicion-de-uso-y-facturacion-por-consumo/README.md):

Un evento tardío puede llegar en cualquier momento, pero la factura debe emitirse en una fecha. La práctica es una *ventana de gracia*: el periodo se cierra N horas después de su fin (por ejemplo 24 horas) y la factura se emite desde ahí. Los eventos que llegan después del cierre no cambian la factura emitida (es inmutable): se registran como ajuste en la factura siguiente, con su concepto. El borrador previo al cierre se puede recalcular las veces que haga falta porque es una consulta determinista sobre los eventos crudos; la factura emitida no.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Los eventos que llegan después del cierre no cambian la factura emitida (es inmutable): se registran como ajuste en la factura siguiente, con su concepto. ([SE-P34-C005](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c005-medicion-de-uso-y-facturacion-por-consumo/README.md))

## Relación con otros conceptos

- **Prerrequisito:** [Evento](../e/evento.md), [Factura](../f/factura.md).
- **Ver también:** [Plazo](../p/plazo.md), [Ajuste](../a/ajuste.md), [Deduplicación](../d/deduplicacion.md), [Evento de uso](../e/evento-de-uso.md), [Métrica facturable](../m/metrica-facturable.md), [Tiempo de ocurrencia / de procesamiento](../t/tiempo-de-ocurrencia-de-procesamiento.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P34-C005 — Medición de uso y facturación por consumo](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c005-medicion-de-uso-y-facturacion-por-consumo/README.md) — [Parte 34](../../../classes/part-34-saas-y-plataformas-de-producto/README.md), SaaS y plataformas de producto.

**También se usa en** (159 clases más lo mencionan; las que más):

[SE-P43-C005](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c005-strangler-branch-by-abstraction-y-anticorruption/README.md), [SE-P38-C006](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c006-secretos-configuracion-y-separacion-de-ambientes/README.md), [SE-P16-C006](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c006-issues-discusiones-y-trazabilidad-del-cambio/README.md), [SE-P11-C003](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c003-resultados-outputs-actividad-y-vanity-metrics/README.md), [SE-P30-C002](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c002-ingesta-batch-y-streaming/README.md), [SE-P10-C010](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c010-criterios-de-no-exito-y-decisiones-de-abandono/README.md), [SE-P12-C006](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c006-priorizacion-dependencias-y-negociacion/README.md), [SE-P18-C002](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c002-entrada-estandar-salida-y-composicion-por-pipes/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md), [WhatsApp](../../../casos/exito/whatsapp.md), [Mercado Libre](../../../casos/exito/mercado-libre.md), [Amazon](../../../casos/exito/amazon.md), [Slack](../../../casos/exito/slack.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «cierre».

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Ventana de exposición](./ventana-de-exposicion.md) · [Ventana de reproceso →](./ventana-de-reproceso.md)
