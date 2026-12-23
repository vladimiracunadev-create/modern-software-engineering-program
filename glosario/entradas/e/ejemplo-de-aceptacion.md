# Ejemplo de aceptación

[↑ Glosario](../../README.md) · [← Ejemplo como especificación](./ejemplo-como-especificacion.md) · [Ejemplo ejecutable →](./ejemplo-ejecutable.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 45](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md)

## Definición

Caso concreto con entrada y resultado esperado acordado con negocio.

Definición de trabajo de [SE-P45-C005 — ATDD y Specification by Example: aceptación ejecutable](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c005-atdd-y-specification-by-example-aceptacion-ejecutable/README.md).

## Por qué importa

La clase donde se define, [SE-P45-C005 — ATDD y Specification by Example: aceptación ejecutable](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c005-atdd-y-specification-by-example-aceptacion-ejecutable/README.md), existe con este propósito: la clase existe para que elijas los **ejemplos de aceptación** con el mismo cuidado con que eliges el diseño.

## Cómo funciona

Según [SE-P45-C005 — ATDD y Specification by Example: aceptación ejecutable](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c005-atdd-y-specification-by-example-aceptacion-ejecutable/README.md):

ATDD añade a TDD un ciclo externo. Los ejemplos de aceptación se acuerdan primero, se convierten en una prueba de aceptación que falla y, mientras esa prueba está en rojo, se desarrolla el código con ciclos pequeños de rojo-verde-refactor (`SE-P45-C002`). Cuando la prueba de aceptación pasa, la funcionalidad cumple lo acordado. El ciclo externo responde «¿hicimos lo que se pidió?» y el interno, «¿cómo lo construimos?». Si solo existe el interno, el equipo puede construir con rigor algo que nadie pidió; si solo existe el externo, la construcción pierde la guía de pasos pequeños.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P45-C005 — ATDD y Specification by Example: aceptación ejecutable](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c005-atdd-y-specification-by-example-aceptacion-ejecutable/README.md):

*Escenario ilustrativo: las cifras y los resultados que aparecen en este ejemplo son supuestos de la narración, no mediciones.*

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P45-C005 — ATDD y Specification by Example: aceptación ejecutable](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c005-atdd-y-specification-by-example-aceptacion-ejecutable/README.md)) son: Los conjuntos y los mutantes son del autor y los resultados esperados vienen de un modelo; no se midió un proceso de acuerdo con personas. El siguiente paso, `SE-P45-C006`, trata las palabras de esos ejemplos: DDD ordena el lenguaje y los contextos donde cada palabra vale, porque «entrega» no significa lo mismo en todas partes.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P45-C004](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c004-bdd-ejemplos-conversacion-y-lenguaje-compartido/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Resultado](../r/resultado.md), [ATDD](../a/atdd.md), [Conjunto combinatorio](../c/conjunto-combinatorio.md), [Dimensión](../d/dimension.md), [Specification by Example](../s/specification-by-example.md), [Valor de frontera](../v/valor-de-frontera.md).
- **Se confunde con:** **Cómo leer la figura.** Cada barra es un conjunto de ejemplos de aceptación y su largo los mutantes que mata, de los 18 no equivalentes; la línea discontinua es el total.

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P45-C005 — ATDD y Specification by Example: aceptación ejecutable](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c005-atdd-y-specification-by-example-aceptacion-ejecutable/README.md) — [Parte 45](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md), Metodologías de desarrollo: de TDD a ODD.

**También se usa en** (7 clases más lo mencionan; las que más):

[SE-P45-C006](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c006-ddd-como-lenguaje-ubicuo-y-contexto-para-agentes/README.md), [SE-P12-C001](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c001-elicitacion-analisis-especificacion-y-validacion/README.md), [SE-P12-C002](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c002-requisitos-funcionales-y-reglas-de-negocio/README.md), [SE-P12-C005](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c005-criterios-de-aceptacion-y-ejemplos/README.md), [SE-P45-C001](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c001-mapa-de-metodologias-que-decide-cada-una-y-como-elegir/README.md), [SE-P45-C004](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c004-bdd-ejemplos-conversacion-y-lenguaje-compartido/README.md), [SE-P45-C011](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c011-taller-un-mismo-cambio-con-cinco-metodologias/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Ejemplo como especificación](./ejemplo-como-especificacion.md) · [Ejemplo ejecutable →](./ejemplo-ejecutable.md)
