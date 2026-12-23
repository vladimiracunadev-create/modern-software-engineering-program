# Retorno neto

[↑ Glosario](../../README.md) · [← Retorno](./retorno.md) · [Retraso de detección →](./retraso-de-deteccion.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** G — Operación, evolución y liderazgo · **Primera aparición:** [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md)

## Definición

Horas semanales que ahorra una automatización menos las que cuesta mantenerla.

Definición de trabajo de [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md).

## Por qué importa

La clase donde se define, [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md), existe con este propósito: la clase existe para que dejes de decidir qué automatizar por molestia o por entusiasmo y de aplicar el presupuesto de error como un freno que se tira cuando ya es tarde.

## Cómo funciona

Según [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md):

Automatizar cuesta construir (horas, una vez) y mantener (horas por semana, siempre), y ahorra el tiempo de ejecutar la tarea. El retorno neto semanal es lo que ahorra menos lo que mantiene, y el **plazo de recuperación** es el costo de construcción dividido por ese retorno. Una tarea de 2,5 horas semanales con 40 horas de construcción y 0,5 de mantenimiento se recupera en 20 semanas; una de 0,5 horas semanales con 1 de mantenimiento no se recupera nunca, porque el mantenimiento supera lo que ahorra. La causa de que el mantenimiento importe es que una automatización es código con dependencias que cambian. El límite: el cálculo ignora los beneficios no horarios (menos errores humanos, menos interrupciones nocturnas) que a veces justifican automatizar una tarea de plazo largo.

## Ejemplo

Caso medido en la sección «Retorno neto y plazo de recuperación» de [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md):

Automatizar cuesta construir (horas, una vez) y mantener (horas por semana, siempre), y ahorra el tiempo de ejecutar la tarea. El retorno neto semanal es lo que ahorra menos lo que mantiene, y el **plazo de recuperación** es el costo de construcción dividido por ese retorno. Una tarea de 2,5 horas semanales con 40 horas de construcción y 0,5 de mantenimiento se recupera en 20 semanas; una de 0,5 horas semanales con 1 de mantenimiento no se recupera nunca, porque el mantenimiento supera lo que ahorra.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Se automatiza lo que más molesta** — causa: orden por molestia, no por retorno. Corrección: ordenar por retorno neto y descartar lo que no se recupera. ([SE-P41-C013](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- El retorno neto semanal es lo que ahorra menos lo que mantiene, y el **plazo de recuperación** es el costo de construcción dividido por ese retorno. ([SE-P41-C013](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P41-C005](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c005-sli-slo-sla-y-presupuestos-de-error/README.md), [SE-P41-C007](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c007-runbooks-on-call-y-escalamiento/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Congelamiento](../c/congelamiento.md), [Lote prudente](../l/lote-prudente.md), [Plazo de recuperación](../p/plazo-de-recuperacion.md), [Política de presupuesto de error](../p/politica-de-presupuesto-de-error.md), [Trabajo repetitivo](../t/trabajo-repetitivo.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P11-C009](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c009-portafolio-opciones-y-secuenciacion-de-inversion/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Google SRE Book: Eliminating Toil](https://sre.google/sre-book/eliminating-toil/) — definición y límite del trabajo repetitivo; autoridad: Google (libro técnico, no norma).
- [Google SRE Workbook: Error Budget Policy](https://sre.google/workbook/error-budget-policy/) — política de ejemplo con acciones al agotar el presupuesto; autoridad: Google (libro técnico, no norma).
- [Google SRE Book: Embracing Risk](https://sre.google/sre-book/embracing-risk/) — presupuesto de error como equilibrio entre fiabilidad y velocidad; autoridad: Google (libro técnico, no norma).
- [Google SRE Workbook: Implementing SLOs](https://sre.google/workbook/implementing-slos/) — indicadores, ventanas y decisiones con el presupuesto; autoridad: Google (libro técnico, no norma).
- [Google SRE Book: Being On-Call](https://sre.google/sre-book/being-on-call/) — carga operativa y tiempo para mejorar; autoridad: Google (libro técnico, no norma).

---

[↑ Glosario](../../README.md) · [← Retorno](./retorno.md) · [Retraso de detección →](./retraso-de-deteccion.md)
