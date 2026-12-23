# Riesgo residual

[↑ Glosario](../../README.md) · [← Riesgo de cola](./riesgo-de-cola.md) · [Riesgo y confianza →](./riesgo-y-confianza.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** F — Calidad, seguridad y entrega · **Primera aparición:** [Parte 37](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/README.md)

## Definición

Riesgo que queda tras los controles, aceptado por una persona con autoridad.

Definición de trabajo de [SE-P37-C012 — Proyecto: paquete de aseguramiento de un controlador](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c012-proyecto-paquete-de-aseguramiento-de-un-controlador/README.md).

## Por qué importa

En [SE-P37-C012 — Proyecto: paquete de aseguramiento de un controlador](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c012-proyecto-paquete-de-aseguramiento-de-un-controlador/README.md), el tema «Riesgo residual» importa porque no todo se cierra: se acepta con nombre.

## Cómo funciona

Según [SE-P37-C012 — Proyecto: paquete de aseguramiento de un controlador](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c012-proyecto-paquete-de-aseguramiento-de-un-controlador/README.md):

Un hueco puede cerrarse (se añade el control o la prueba), escalarse (se encarga el análisis) o aceptarse como **riesgo residual**: se registra qué es, por qué se acepta, qué supuestos lo sostienen y quién lo acepta con su fecha. El peligro H5 del ejemplo, la deriva de calibración, podría aceptarse en un piloto de tres meses con calibración mensual, pero debe figurar como riesgo residual con su aceptante, y no como cumplido. La herramienta nunca decide esto: una herramienta que «acepta» un riesgo borra la responsabilidad que el registro debe preservar.

Según [SE-P37-C012 — Proyecto: paquete de aseguramiento de un controlador](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c012-proyecto-paquete-de-aseguramiento-de-un-controlador/README.md):

Se cierran con un control, se escalan para análisis o se aceptan como riesgo residual con su razón y su aceptante. Lo que no se admite es dejarlos fuera del paquete porque no hay solución.

## Ejemplo

Ejemplo de [SE-P37-C012 — Proyecto: paquete de aseguramiento de un controlador](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c012-proyecto-paquete-de-aseguramiento-de-un-controlador/README.md) (sección «Preguntas frecuentes»):

Se cierran con un control, se escalan para análisis o se aceptan como riesgo residual con su razón y su aceptante. Lo que no se admite es dejarlos fuera del paquete porque no hay solución.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- El peligro H5 del ejemplo, la deriva de calibración, podría aceptarse en un piloto de tres meses con calibración mensual, pero debe figurar como riesgo residual con su aceptante, y no como cumplido. ([SE-P37-C012](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c012-proyecto-paquete-de-aseguramiento-de-un-controlador/README.md))

## Relación con otros conceptos

- **Prerrequisito:** [Riesgo](./riesgo.md).
- **Ver también:** [Disparador de revisión](../d/disparador-de-revision.md), [Evidencia obsoleta](../e/evidencia-obsoleta.md), [Hueco de contenido](../h/hueco-de-contenido.md), [Manifiesto](../m/manifiesto.md), [Mantenimiento](../m/mantenimiento.md), [Paquete de aseguramiento](../p/paquete-de-aseguramiento.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P37-C012 — Proyecto: paquete de aseguramiento de un controlador](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c012-proyecto-paquete-de-aseguramiento-de-un-controlador/README.md) — [Parte 37](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/README.md), Sistemas críticos, tiempo real y normas de seguridad.

**También se usa en** (7 clases más lo mencionan; las que más):

[SE-P02-C011](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c011-taller-preparar-y-reparar-un-entorno-reproducible/README.md), [SE-P03-C011](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c011-taller-seguir-una-peticion-de-extremo-a-extremo/README.md), [SE-P15-C007](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c007-riesgos-supuestos-issues-y-decisiones/README.md), [SE-P29-C010](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md), [SE-P33-C001](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c001-iaas-paas-saas-y-responsabilidad-compartida/README.md), [SE-P40-C008](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c008-entornos-preview-y-datos-seguros/README.md), [SE-P43-C012](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c012-proyecto-migracion-incremental-reversible/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Riesgo de cola](./riesgo-de-cola.md) · [Riesgo y confianza →](./riesgo-y-confianza.md)
