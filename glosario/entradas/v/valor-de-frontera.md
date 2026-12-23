# Valor de frontera

[↑ Glosario](../../README.md) · [← Valor de borde](./valor-de-borde.md) · [Valor de referencia →](./valor-de-referencia.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 45](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md)

## Definición

Valor en el límite donde cambia la regla.

Definición de trabajo de [SE-P45-C005 — ATDD y Specification by Example: aceptación ejecutable](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c005-atdd-y-specification-by-example-aceptacion-ejecutable/README.md).

## Por qué importa

En [SE-P45-C005 — ATDD y Specification by Example: aceptación ejecutable](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c005-atdd-y-specification-by-example-aceptacion-ejecutable/README.md), el tema «Valores de frontera» importa porque los errores se concentran donde cambia la regla.

## Cómo funciona

Según [SE-P45-C005 — ATDD y Specification by Example: aceptación ejecutable](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c005-atdd-y-specification-by-example-aceptacion-ejecutable/README.md):

Antes de construir el silencio, el equipo y la docente hacen una lista de dimensiones: tiempo, estado de la entrega, silencio, avisos previos, curso, persona y canal. Para cada una deciden cuántos valores acordar: el tiempo, doce valores de frontera; el estado y el silencio, dos cada uno; los avisos previos, tres; el curso y la persona, dos de cada una con una condición explícita («una persona con dos cursos, uno silenciado»). Acuerdan veintiocho ejemplos, no 144, y los reparten: los de negocio (la regla del silencio por curso, el de la última hora) como escenarios legibles; los de límites del tiempo como una tabla que la docente revisa sin necesidad de leerla. El resto lo genera una propiedad sobre estados al azar.

## Ejemplo

Ejemplo de [SE-P45-C005 — ATDD y Specification by Example: aceptación ejecutable](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c005-atdd-y-specification-by-example-aceptacion-ejecutable/README.md) (sección «Ejemplo profesional»):

Antes de construir el silencio, el equipo y la docente hacen una lista de dimensiones: tiempo, estado de la entrega, silencio, avisos previos, curso, persona y canal. Para cada una deciden cuántos valores acordar: el tiempo, doce valores de frontera; el estado y el silencio, dos cada uno; los avisos previos, tres; el curso y la persona, dos de cada una con una condición explícita («una persona con dos cursos, uno silenciado»).

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P45-C005 — ATDD y Specification by Example: aceptación ejecutable](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c005-atdd-y-specification-by-example-aceptacion-ejecutable/README.md)) son: Los conjuntos y los mutantes son del autor y los resultados esperados vienen de un modelo; no se midió un proceso de acuerdo con personas. El siguiente paso, `SE-P45-C006`, trata las palabras de esos ejemplos: DDD ordena el lenguaje y los contextos donde cada palabra vale, porque «entrega» no significa lo mismo en todas partes.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P45-C004](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c004-bdd-ejemplos-conversacion-y-lenguaje-compartido/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Límite](../l/limite.md), [Regla](../r/regla.md), [Valor](./valor.md), [ATDD](../a/atdd.md), [Conjunto combinatorio](../c/conjunto-combinatorio.md), [Dimensión](../d/dimension.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P45-C005 — ATDD y Specification by Example: aceptación ejecutable](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c005-atdd-y-specification-by-example-aceptacion-ejecutable/README.md) — [Parte 45](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md), Metodologías de desarrollo: de TDD a ODD.

**También se usa en** (2 clases más lo mencionan; las que más):

[SE-P45-C008](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c008-sdd-spec-first-spec-anchored-y-spec-as-source/README.md), [SE-P35-C006](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «Valores de frontera».

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Valor de borde](./valor-de-borde.md) · [Valor de referencia →](./valor-de-referencia.md)
