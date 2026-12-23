# Lote prudente

[↑ Glosario](../../README.md) · [← Lote dinámico](./lote-dinamico.md) · [Low-code →](./low-code.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** G — Operación, evolución y liderazgo · **Primera aparición:** [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md)

## Definición

Despliegue de menor tamaño y mayor revisión que se usa cuando el presupuesto está a medio consumir.

Definición de trabajo de [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md).

## Por qué importa

La clase donde se define, [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md), existe con este propósito: la clase existe para que dejes de decidir qué automatizar por molestia o por entusiasmo y de aplicar el presupuesto de error como un freno que se tira cuando ya es tarde.

## Cómo funciona

Según [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md):

Reproduce el fallo de la clase: **una política que congela y no protege**. Activa la política «congelar al agotar» y compárala con no tener política. **Síntoma:** el 12,5 % de las semanas queda congelado y el incumplimiento solo baja de 32,5 % a 31,5 %. **Hipótesis rivales:** (a) la política no funciona; (b) actúa tarde. **Prueba:** cambia el umbral al 80 % (28,6 %) y a un esquema gradual (26,2 %). **Causa:** el consumo previo al umbral ya es parte del incumplimiento. **Corrección:** umbral intermedio con lotes prudentes. **Regresión:** una prueba que ejecuta las políticas sobre la misma semilla y falla si la gradual no reduce el incumplimiento respecto a la de congelar al agotar.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md):

El equipo mantiene una hoja con cada tarea repetitiva, sus horas semanales, el costo estimado de automatizarla y el mantenimiento esperado, y recalcula los plazos cada trimestre; automatiza por plazo ascendente hasta agotar un 20 % de su capacidad y descarta las que no se recuperan.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Se congela y el objetivo se incumple igual** — causa: acción en el agotamiento, tarde. Corrección: umbral intermedio con lotes prudentes. ([SE-P41-C013](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md))

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md)) son: Las definiciones son operativas para la API de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron dos simuladores con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió ningún equipo ni ningún despliegue reales; las tareas, los costos y las tasas de falla son supuestos del autor, y las políticas se compararon sobre la misma semilla. El bloque continúa con `SE-P41-C014`, que mide el costo humano de la guardia, y después con el taller `SE-P41-C015`.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P41-C005](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c005-sli-slo-sla-y-presupuestos-de-error/README.md), [SE-P41-C007](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c007-runbooks-on-call-y-escalamiento/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Presupuesto](../p/presupuesto.md), [Revisión](../r/revision.md), [Congelamiento](../c/congelamiento.md), [Plazo de recuperación](../p/plazo-de-recuperacion.md), [Política de presupuesto de error](../p/politica-de-presupuesto-de-error.md), [Retorno neto](../r/retorno-neto.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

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

[↑ Glosario](../../README.md) · [← Lote dinámico](./lote-dinamico.md) · [Low-code →](./low-code.md)
