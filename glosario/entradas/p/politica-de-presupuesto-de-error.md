# Política de presupuesto de error

[↑ Glosario](../../README.md) · [← Política de presupuesto](./politica-de-presupuesto.md) · [Política de reentrenamiento →](./politica-de-reentrenamiento.md)

> **Tipo:** métrica · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** G — Operación, evolución y liderazgo · **Primera aparición:** [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md)

## Definición

Reglas escritas que ligan lo que queda del presupuesto con las acciones sobre los despliegues.

Definición de trabajo de [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md).

## Por qué importa

En [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md), el tema «Política de presupuesto de error» importa porque convierte el presupuesto en una decisión de despliegue.

## Cómo funciona

Según [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md):

El equipo mantiene una hoja con cada tarea repetitiva, sus horas semanales, el costo estimado de automatizarla y el mantenimiento esperado, y recalcula los plazos cada trimestre; automatiza por plazo ascendente hasta agotar un 20 % de su capacidad y descarta las que no se recuperan. Su política de presupuesto de error tiene dos umbrales: al 50 % consumido, los despliegues pasan a lotes pequeños con revisión y una prueba de reversión, y al 100 % se congela todo salvo correcciones de fiabilidad y seguridad, con una excepción firmada por la persona responsable del producto. Cada trimestre compara incumplimientos, despliegues y minutos de caída con los del anterior.

## Ejemplo

Ejemplo de [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md) (sección «Ejemplo profesional»):

El equipo mantiene una hoja con cada tarea repetitiva, sus horas semanales, el costo estimado de automatizarla y el mantenimiento esperado, y recalcula los plazos cada trimestre; automatiza por plazo ascendente hasta agotar un 20 % de su capacidad y descarta las que no se recuperan. Su política de presupuesto de error tiene dos umbrales: al 50 % consumido, los despliegues pasan a lotes pequeños con revisión y una prueba de reversión, y al 100 % se congela todo salvo correcciones de fiabilidad y seguridad, con una excepción firmada por la persona responsable del producto. Cada trimestre compara incumplimientos, despliegues y minutos de caída con los del anterior.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md)) son:

- **La automatización cuesta más que la tarea** — causa: no se contó el mantenimiento. Corrección: calcular el plazo de recuperación con mantenimiento.
- **Se automatiza lo que más molesta** — causa: orden por molestia, no por retorno. Corrección: ordenar por retorno neto y descartar lo que no se recupera.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md)) son: Las definiciones son operativas para la API de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron dos simuladores con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió ningún equipo ni ningún despliegue reales; las tareas, los costos y las tasas de falla son supuestos del autor, y las políticas se compararon sobre la misma semilla. El bloque continúa con `SE-P41-C014`, que mide el costo humano de la guardia, y después con el taller `SE-P41-C015`.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P41-C005](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c005-sli-slo-sla-y-presupuestos-de-error/README.md), [SE-P41-C007](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c007-runbooks-on-call-y-escalamiento/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Presupuesto](./presupuesto.md), [Regla](../r/regla.md), [Sobre](../s/sobre.md), [Congelamiento](../c/congelamiento.md), [Lote prudente](../l/lote-prudente.md), [Plazo de recuperación](./plazo-de-recuperacion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

**También se usa en** (3 clases más lo mencionan; las que más):

[SE-P34-C011](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c011-sla-por-nivel-soporte-y-operacion-del-producto/README.md), [SE-P41-C012](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md), [SE-P41-C014](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md).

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

[↑ Glosario](../../README.md) · [← Política de presupuesto](./politica-de-presupuesto.md) · [Política de reentrenamiento →](./politica-de-reentrenamiento.md)
