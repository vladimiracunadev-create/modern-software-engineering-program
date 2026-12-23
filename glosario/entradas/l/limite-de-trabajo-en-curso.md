# Límite de trabajo en curso

[↑ Glosario](../../README.md) · [← Límite de recursos](./limite-de-recursos.md) · [Límite declarado →](./limite-declarado.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** C — Producto, requisitos y especificación · **Primera aparición:** [Parte 15](../../../classes/part-15-procesos-planificacion-y-estimacion/README.md)

## Definición

Número máximo de elementos que pueden estar en marcha a la vez en una etapa o en todo el flujo.

Definición de trabajo de [SE-P15-C003 — Scrum, Kanban, XP y Shape Up](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c003-scrum-kanban-xp-y-shape-up/README.md).

## Por qué importa

La clase donde se define, [SE-P15-C003 — Scrum, Kanban, XP y Shape Up](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c003-scrum-kanban-xp-y-shape-up/README.md), existe con este propósito: la clase existe para que elijas o combines marcos por la política que cada uno impone (cuándo entra trabajo, cuánto se compromete, qué se recorta) y por el problema que resuelve, en lugar de adoptar uno entero por reputación.

## Cómo funciona

[SE-P15-C003 — Scrum, Kanban, XP y Shape Up](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c003-scrum-kanban-xp-y-shape-up/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P15-C003 — Scrum, Kanban, XP y Shape Up](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c003-scrum-kanban-xp-y-shape-up/README.md):

El equipo de la plataforma de entregas trabaja con sprints de dos semanas, pero define tres políticas explícitas. La primera reserva el 20 % de la capacidad para urgencias, con una ranura exprés y una definición de «urgente» escrita (afecta a notas o a plazos de entrega de estudiantes). La segunda compromete elementos con el mínimo de los últimos seis sprints y trata el resto como objetivo opcional ordenado por valor.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **«Hacemos Kanban» y el tablero acumula tarjetas** — causa: sin límite de trabajo en curso. Corrección: fijar un límite y respetarlo; revisar el flujo con métricas. ([SE-P15-C003](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c003-scrum-kanban-xp-y-shape-up/README.md))

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P15-C003 — Scrum, Kanban, XP y Shape Up](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c003-scrum-kanban-xp-y-shape-up/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron tres experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con resultados idénticos. No se observó ningún equipo real ni se aplicó ningún marco: los rendimientos, las duraciones y la separabilidad de las piezas son construcciones del autor. La siguiente clase explica con teoría de colas por qué limitar el trabajo en curso y reducir la variabilidad acortan la espera.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P15-C002](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c002-agile-como-principios-y-no-como-ceremonia/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Flujo](../f/flujo.md), [Apetito](../a/apetito.md), [Carril exprés](../c/carril-expres.md), [Compromiso](../c/compromiso.md), [Política de entrada](../p/politica-de-entrada.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P15-C003 — Scrum, Kanban, XP y Shape Up](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c003-scrum-kanban-xp-y-shape-up/README.md) — [Parte 15](../../../classes/part-15-procesos-planificacion-y-estimacion/README.md), Procesos, planificación y estimación.

**También se usa en** (3 clases más lo mencionan; las que más):

[SE-P44-C005](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c005-estimacion-organizacional-y-compromisos/README.md), [SE-P15-C004](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c004-lean-teoria-de-colas-y-limites-de-trabajo/README.md), [SE-P15-C010](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c010-retrospectivas-y-mejora-del-sistema-de-trabajo/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [The Scrum Guide](https://scrumguides.org/scrum-guide.html) — definición oficial de Scrum; autoridad: Scrum.org y Scrum Inc. (autores de la guía).
- [The Kanban Guide](https://kanbanguides.org/english/) — definición de Kanban y sus prácticas; autoridad: Scrum.org (Kanban Guide).
- [Extreme Programming: valores](http://www.extremeprogramming.org/values.html) — valores de XP; autoridad: sitio de la práctica.
- [Singer, «Shape Up»](https://basecamp.com/shapeup) — ciclos de apetito fijo y alcance variable; autoridad: Basecamp.
- [Fowler, «Continuous Integration»](https://martinfowler.com/articles/continuousIntegration.html) — integración frecuente como práctica técnica; autoridad: martinfowler.com.

---

[↑ Glosario](../../README.md) · [← Límite de recursos](./limite-de-recursos.md) · [Límite declarado →](./limite-declarado.md)
