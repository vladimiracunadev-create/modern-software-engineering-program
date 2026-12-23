# Trabajo repetitivo

[↑ Glosario](../../README.md) · [← Trabajo en curso](./trabajo-en-curso.md) · [Trabajo venenoso →](./trabajo-venenoso.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** G — Operación, evolución y liderazgo · **Primera aparición:** [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md)

## Definición

Trabajo operativo manual, repetido, automatizable, táctico y sin valor duradero que crece con el servicio.

Definición de trabajo de [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md).

## Por qué importa

En [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md), el tema «Definición de trabajo repetitivo» importa porque sin definirlo, cualquier tarea molesta se considera automatizable.

## Cómo funciona

Según [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md):

El libro de SRE de Google describe el trabajo repetitivo (*toil*) con cinco rasgos: es manual, se repite, es automatizable, es táctico (reacciona a un evento en lugar de mejorar el sistema) y no deja valor duradero; además, crece en proporción al tamaño del servicio. Reiniciar el mismo trabajador cada semana cumple los cinco; escribir un runbook o analizar un incidente no, aunque ocupen tiempo. La causa de definirlo es práctica: sin una definición, «trabajo repetitivo» se convierte en «lo que no me gusta». El límite: un rasgo puede ser discutible (una tarea manual por política de seguridad puede no ser automatizable) y el equipo debe acordar el criterio antes de medir.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md):

El equipo mantiene una hoja con cada tarea repetitiva, sus horas semanales, el costo estimado de automatizarla y el mantenimiento esperado, y recalcula los plazos cada trimestre; automatiza por plazo ascendente hasta agotar un 20 % de su capacidad y descarta las que no se recuperan.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **El equipo vive de apagar incendios** — causa: trabajo repetitivo sin límite. Corrección: fijar un tope y vigilar su tendencia. ([SE-P41-C013](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- El libro de SRE de Google describe el trabajo repetitivo (*toil*) con cinco rasgos: es manual, se repite, es automatizable, es táctico (reacciona a un evento en lugar de mejorar el sistema) y no deja valor duradero; además, crece en proporción al tamaño del servicio. ([SE-P41-C013](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P41-C005](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c005-sli-slo-sla-y-presupuestos-de-error/README.md), [SE-P41-C007](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c007-runbooks-on-call-y-escalamiento/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Servicio](../s/servicio.md), [Trabajo](./trabajo.md), [Valor](../v/valor.md), [Congelamiento](../c/congelamiento.md), [Lote prudente](../l/lote-prudente.md), [Plazo de recuperación](../p/plazo-de-recuperacion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

**También se usa en** (2 clases más lo mencionan; las que más):

[SE-P41-C014](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md), [SE-P41-C012](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «toil».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Google SRE Book: Eliminating Toil](https://sre.google/sre-book/eliminating-toil/) — definición y límite del trabajo repetitivo; autoridad: Google (libro técnico, no norma).
- [Google SRE Workbook: Error Budget Policy](https://sre.google/workbook/error-budget-policy/) — política de ejemplo con acciones al agotar el presupuesto; autoridad: Google (libro técnico, no norma).
- [Google SRE Book: Embracing Risk](https://sre.google/sre-book/embracing-risk/) — presupuesto de error como equilibrio entre fiabilidad y velocidad; autoridad: Google (libro técnico, no norma).
- [Google SRE Workbook: Implementing SLOs](https://sre.google/workbook/implementing-slos/) — indicadores, ventanas y decisiones con el presupuesto; autoridad: Google (libro técnico, no norma).
- [Google SRE Book: Being On-Call](https://sre.google/sre-book/being-on-call/) — carga operativa y tiempo para mejorar; autoridad: Google (libro técnico, no norma).

---

[↑ Glosario](../../README.md) · [← Trabajo en curso](./trabajo-en-curso.md) · [Trabajo venenoso →](./trabajo-venenoso.md)
