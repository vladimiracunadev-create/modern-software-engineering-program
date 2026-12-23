# Política metodológica

[↑ Glosario](../../README.md) · [← Política de solape](./politica-de-solape.md) · [Portabilidad →](./portabilidad.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 45](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md)

## Definición

Tabla que asigna prácticas a clases de cambio, con excepciones y revisión.

Definición de trabajo de [SE-P45-C012 — Proyecto: política metodológica de equipo con evidencia](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c012-proyecto-politica-metodologica-de-equipo-con-evidencia/README.md).

## Por qué importa

La clase donde se define, [SE-P45-C012 — Proyecto: política metodológica de equipo con evidencia](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c012-proyecto-politica-metodologica-de-equipo-con-evidencia/README.md), existe con este propósito: el proyecto existe para que conviertas lo medido en las once clases anteriores en **una política de equipo**: una tabla que dice qué evidencia se exige a cada clase de cambio, quién la produce, dónde se ejecuta y cuándo se revisa la propia política.

## Cómo funciona

[SE-P45-C012 — Proyecto: política metodológica de equipo con evidencia](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c012-proyecto-politica-metodologica-de-equipo-con-evidencia/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: consulta la clase para el mecanismo completo.

## Ejemplo

Caso medido en la sección «Una política metodológica es una tabla de decisión» de [SE-P45-C001 — Mapa de metodologías: qué decide cada una y cómo elegir](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c001-mapa-de-metodologias-que-decide-cada-una-y-como-elegir/README.md):

La elección no se toma una vez para todo el proyecto. Un cambio de bajo riesgo en una función pura se protege bien con pruebas de ejemplo. Un cambio que cruza una frontera entre servicios necesita un contrato. Un cambio cuyo comportamiento acordó negocio necesita ejemplos con el vocabulario de negocio. Un cambio en un componente con salida probabilística necesita una evaluación con umbral. La política del equipo es la tabla que asigna prácticas a clases de cambio, con sus excepciones y con una fecha de revisión. La clase `SE-P45-C012` construye una.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P45-C012 — Proyecto: política metodológica de equipo con evidencia](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c012-proyecto-politica-metodologica-de-equipo-con-evidencia/README.md)) son: La simulación usa supuestos del autor salvo las tasas de detección, y estas salen de una función pequeña con defectos sembrados; no se midió ningún equipo. La [Parte 48](../../../classes/part-48-harness-y-agentic-engineering/README.md) (`SE-P48-C001` en adelante) estudia el harness que hace cumplir políticas como esta a un agente: instrucciones de repositorio, herramientas, permisos, contexto y bucles.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P47-C012](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c012-proyecto-final-producto-operable-construido-desde-spec/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Clase de cambio](../c/clase-de-cambio.md), [Excepción](../e/excepcion.md), [Práctica](./practica.md), [Revisión](../r/revision.md), [Impacto escapado](../i/impacto-escapado.md), [Impacto evitado por hora](../i/impacto-evitado-por-hora.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P45-C001 — Mapa de metodologías: qué decide cada una y cómo elegir](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c001-mapa-de-metodologias-que-decide-cada-una-y-como-elegir/README.md) — [Parte 45](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md), Metodologías de desarrollo: de TDD a ODD.
- [SE-P45-C012 — Proyecto: política metodológica de equipo con evidencia](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c012-proyecto-politica-metodologica-de-equipo-con-evidencia/README.md) — [Parte 45](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md), Metodologías de desarrollo: de TDD a ODD.

**También se usa en** (2 clases más lo mencionan; las que más):

[SE-P45-C011](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c011-taller-un-mismo-cambio-con-cinco-metodologias/README.md), [SE-P48-C001](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c001-anatomia-de-un-harness-modelo-contexto-herramientas-y-bucles/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Política de solape](./politica-de-solape.md) · [Portabilidad →](./portabilidad.md)
