# SDD

[↑ Glosario](../../README.md) · [← SBOM](./sbom.md) · [Sdist y wheel →](./sdist-y-wheel.md)

> **Tipo:** sigla · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 45](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md)

## Definición

Forma de trabajar donde la especificación es el artefacto principal.

Definición de trabajo de [SE-P45-C008 — SDD: spec-first, spec-anchored y spec-as-source](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c008-sdd-spec-first-spec-anchored-y-spec-as-source/README.md).

## Por qué importa

En [SE-P45-C008 — SDD: spec-first, spec-anchored y spec-as-source](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c008-sdd-spec-first-spec-anchored-y-spec-as-source/README.md), el tema «Tres niveles de SDD» importa porque cada uno tiene un costo de mantenimiento y un riesgo distinto.

## Cómo funciona

Según [SE-P45-C008 — SDD: spec-first, spec-anchored y spec-as-source](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c008-sdd-spec-first-spec-anchored-y-spec-as-source/README.md):

En el primer nivel, la especificación se escribe antes y guía la construcción. Es la parte de SDD que más se practica y la que describen las herramientas como Spec Kit: de la especificación salen un plan, tareas y la implementación. Lo que ocurre después es la pregunta que queda abierta. Böckeler anota que, en los ejemplos que encontró de una herramienta, la especificación se usa para una tarea o una historia y no se explica cómo mantenerla a lo largo de varias tareas. En términos prácticos, spec-first sin más produce una especificación que envejece: valiosa el día uno y engañosa el día cien.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P45-C008 — SDD: spec-first, spec-anchored y spec-as-source](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c008-sdd-spec-first-spec-anchored-y-spec-as-source/README.md):

*Escenario ilustrativo: las cifras y los resultados que aparecen en este ejemplo son supuestos de la narración, no mediciones.*

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P45-C008 — SDD: spec-first, spec-anchored y spec-as-source](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c008-sdd-spec-first-spec-anchored-y-spec-as-source/README.md)) son: El generador es una plantilla y el comprobador y las diez derivas son del autor; no se ejecutó ninguna herramienta de SDD ni se midió productividad. El siguiente paso, `SE-P45-C009`, pasa a los componentes cuya salida es probabilística, donde una especificación no puede dictar un resultado único y el oráculo es una evaluación con umbral.

## Relación con otros conceptos

- **Prerrequisito:** [Especificación](../e/especificacion.md).
- **Ver también:** [Artefacto](../a/artefacto.md), [Principal](../p/principal.md), [Anclaje](../a/anclaje.md), [Archivo generado](../a/archivo-generado.md), [Deriva](../d/deriva.md), [Huella](../h/huella.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P45-C008 — SDD: spec-first, spec-anchored y spec-as-source](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c008-sdd-spec-first-spec-anchored-y-spec-as-source/README.md) — [Parte 45](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md), Metodologías de desarrollo: de TDD a ODD.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P47-C001](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c001-de-la-intencion-a-la-especificacion-durable/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «desarrollo guiado por especificaciones».

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← SBOM](./sbom.md) · [Sdist y wheel →](./sdist-y-wheel.md)
