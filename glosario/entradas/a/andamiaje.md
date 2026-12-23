# Andamiaje

[↑ Glosario](../../README.md) · [← Anclaje](./anclaje.md) · [Anfitrión →](./anfitrion.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 46](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/README.md)

## Definición

Estructura repetitiva generada alrededor del código de dominio.

Definición de trabajo de [SE-P46-C005 — Prototipado, scaffolding y exploración de alternativas](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c005-prototipado-scaffolding-y-exploracion-de-alternativas/README.md).

## Por qué importa

En [SE-P46-C005 — Prototipado, scaffolding y exploración de alternativas](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c005-prototipado-scaffolding-y-exploracion-de-alternativas/README.md), el tema «Andamiaje generado» importa porque mide cuánto código se adquiere sin necesitarlo

## Cómo funciona

Según [SE-P46-C005 — Prototipado, scaffolding y exploración de alternativas](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c005-prototipado-scaffolding-y-exploracion-de-alternativas/README.md):

El andamiaje (scaffolding) es la estructura repetitiva que rodea al código de dominio: servicios con operaciones de crear, leer, actualizar y borrar, configuración, registros. Un generador lo produce en segundos para todas las entidades del sistema, y es una ayuda real cuando se usa todo lo producido. Cuando no, se adquiere un costo: cada función generada hay que leerla, probarla, actualizarla con el resto del sistema y entender cuando falla. Hay también un costo de comprensión: el código que no escribiste no lo conoces, y la estructura sugerida condiciona el diseño que sigue. La medida sencilla es el cociente entre lo generado y lo usado. No hace falta evitar el andamiaje; hace falta generar lo que se va a usar y borrar el resto antes de integrarlo.

## Ejemplo

Caso medido en la sección «Ocho entidades: cuánto del andamiaje se usa» de [SE-P46-C005 — Prototipado, scaffolding y exploración de alternativas](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c005-prototipado-scaffolding-y-exploracion-de-alternativas/README.md):

El andamiaje suma 200 líneas, 40 funciones y ninguna línea de dominio: ninguna decide cómo se calcula una nota. De las 40 funciones, el código usa 4 y 36 quedan sin uso (90 %). El costo de esas 36 es de mantenimiento y de comprensión, y no es proporcional a su uso. El recuento es una ejecución real de `ast` sobre un andamiaje que genera una plantilla; los números dependen de esa plantilla y de elegir cuatro funciones usadas.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Se mantienen decenas de funciones sin uso** — causa: andamiaje integrado completo. Corrección: borrar lo no usado antes de integrar. ([SE-P46-C005](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c005-prototipado-scaffolding-y-exploracion-de-alternativas/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- No hace falta evitar el andamiaje; hace falta generar lo que se va a usar y borrar el resto antes de integrarlo. ([SE-P46-C005](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c005-prototipado-scaffolding-y-exploracion-de-alternativas/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P46-C004](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c004-autocompletado-chat-edicion-y-generacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Dominio](../d/dominio.md), [Estructura](../e/estructura.md), [Brecha a producción](../b/brecha-a-produccion.md), [Maldición del optimizador](../m/maldicion-del-optimizador.md), [Prototipo desechable](../p/prototipo-desechable.md), [Prototipo evolutivo](../p/prototipo-evolutivo.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P46-C005 — Prototipado, scaffolding y exploración de alternativas](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c005-prototipado-scaffolding-y-exploracion-de-alternativas/README.md) — [Parte 46](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/README.md), Desarrollo de software asistido por IA.

**También se usa en** (2 clases más lo mencionan; las que más):

[SE-P46-C006](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c006-generacion-de-pruebas-documentacion-y-migraciones/README.md), [SE-P46-C004](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c004-autocompletado-chat-edicion-y-generacion/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «scaffolding».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Brooks, «No Silver Bullet»](https://doi.org/10.1109/MC.1987.1663532) — complejidad esencial y accidental; autoridad: IEEE Computer, 1987.
- [Smith y Winkler, «The Optimizer's Curse»](https://doi.org/10.1287/mnsc.1050.0451) — sesgo al elegir por la mejor estimación; autoridad: Management Science.
- [Chen et al., «Evaluating Large Language Models Trained on Code»](https://arxiv.org/abs/2107.03374) — muestreo de varias soluciones filtradas por pruebas; autoridad: preprint de OpenAI.
- [Fowler, «Exploring Generative AI»](https://martinfowler.com/articles/exploring-gen-ai.html) — experiencias de uso en el desarrollo; autoridad: autor del texto.
- [Nygard, «Documenting Architecture Decisions»](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions) — registro de decisiones; autoridad: autor del texto.

---

[↑ Glosario](../../README.md) · [← Anclaje](./anclaje.md) · [Anfitrión →](./anfitrion.md)
