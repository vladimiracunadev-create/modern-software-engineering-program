# Costo de salida

[↑ Glosario](../../README.md) · [← Costo de reversión](./costo-de-reversion.md) · [Costo de un experimento →](./costo-de-un-experimento.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md)

## Definición

Costo de dejar una solución.

Definición de trabajo de [SE-P51-C010 — Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md).

## Por qué importa

La clase donde se define, [SE-P51-C010 — Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md), existe con este propósito: la clase existe para que entiendas el gobierno de arquitectura como un mecanismo concreto y no como una reunión mensual: reglas escritas (estándares), quién las hace cumplir (un comité o un responsable), cómo se piden y se vencen las excepciones, cómo se mide la conformidad del portafolio de aplicaciones y cómo se decide entre **construir, comprar o reutilizar** una solución con su **costo total de propiedad** (TCO, *total cost of ownership*) y su **costo de salida**.

## Cómo funciona

Según [SE-P51-C010 — Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md):

Tres opciones con costo inicial, costo anual y costo de salida (en miles de ¤): construir (360, 90, 120), comprar un SaaS (60, 118, 150) y reutilizar la plataforma común (40, 75, 30). A cinco años, el costo acumulado es 810, 650 y 415. A tres años, 630, 414 y 265; a ocho, 1.080, 1.004 y 640. Reutilizar gana en los tres horizontes porque sus supuestos lo favorecen. Comprar es más barato que construir a todos los plazos.

Según [SE-P51-C010 — Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md):

El gobierno saca tres acciones concretas: renovar o cerrar X01 de inmediato (riesgo 3 vencido), llevar el sistema de permisos y la ficha social al plan de inversión (conformidad más baja con prioridad alta y media) y exigir un costo de salida en toda compra. El ADR de la decisión de construir, comprar o reutilizar incluye el costo de salida y el supuesto de precio.

## Ejemplo

Ejemplo de [SE-P51-C010 — Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md) (sección «Ejemplo profesional»):

El gobierno saca tres acciones concretas: renovar o cerrar X01 de inmediato (riesgo 3 vencido), llevar el sistema de permisos y la ficha social al plan de inversión (conformidad más baja con prioridad alta y media) y exigir un costo de salida en toda compra. El ADR de la decisión de construir, comprar o reutilizar incluye el costo de salida y el supuesto de precio.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P51-C010 — Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md)) son: Las excepciones, la conformidad y los costos (en miles de ¤) son supuestos del autor; no corresponden a un producto ni a un proveedor. El alza anual del 8 % es una hipótesis. No se evaluó ninguna herramienta de gobierno ni de FinOps. El siguiente paso, `SE-P51-C011`, es un taller que reúne las herramientas de la parte para evaluar una institución de punta a punta.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P51-C001](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md), [SE-P51-C009](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Costo](./costo.md), [Evidencia](../e/evidencia.md), [Comité de revisión de arquitectura](./comite-de-revision-de-arquitectura.md), [Conformidad](./conformidad.md), [Estándar interno](../e/estandar-interno.md), [Excepción](../e/excepcion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P51-C010 — Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md) — [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md), Arquitectura empresarial y de soluciones.

**También se usa en** (4 clases más lo mencionan; las que más):

[SE-P33-C009](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c009-multi-cloud-hibrido-y-portabilidad-real/README.md), [SE-P44-C007](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c007-compras-proveedores-y-evaluacion-tecnica/README.md), [SE-P11-C012](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c012-proyecto-caso-de-viabilidad-tecnico-economica/README.md), [SE-P51-C009](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Costo de reversión](./costo-de-reversion.md) · [Costo de un experimento →](./costo-de-un-experimento.md)
