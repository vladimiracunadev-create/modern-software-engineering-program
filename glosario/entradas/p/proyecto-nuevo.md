# Proyecto nuevo

[↑ Glosario](../../README.md) · [← Proyección](./proyeccion.md) · [Proyector →](./proyector.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 47](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/README.md)

## Definición

Construcción de un sistema que no existe, sin restricciones de código previo.

Definición de trabajo de [SE-P47-C004 — Greenfield, brownfield, bug fixing e idea assessment](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c004-greenfield-brownfield-bug-fixing-e-idea-assessment/README.md).

## Por qué importa

En [SE-P47-C004 — Greenfield, brownfield, bug fixing e idea assessment](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c004-greenfield-brownfield-bug-fixing-e-idea-assessment/README.md), el tema «Proyecto nuevo» importa porque se paga la especificación completa porque no hay nada más a lo que agarrarse.

## Cómo funciona

Según [SE-P47-C004 — Greenfield, brownfield, bug fixing e idea assessment](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c004-greenfield-brownfield-bug-fixing-e-idea-assessment/README.md):

La elección se resume en preguntas. ¿Existe ya el sistema? Si no, proyecto nuevo; si sí, mapa y caracterización. ¿Hay un comportamiento que contradice lo esperado? Entonces es una corrección y el artefacto es el diagnóstico. ¿No se sabe si debe hacerse? Evaluación. Muchas peticiones mezclan situaciones: «cambiar los umbrales» puede ser un cambio sobre código existente y, además, ocultar un error latente; «avisos por mensajería» puede empezar como evaluación y terminar como proyecto nuevo. La disciplina consiste en nombrar la situación antes de empezar y revisar el nombre cuando aparezca evidencia nueva.

## Ejemplo

Caso medido en la sección «Proyecto nuevo: la especificación completa» de [SE-P47-C004 — Greenfield, brownfield, bug fixing e idea assessment](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c004-greenfield-brownfield-bug-fixing-e-idea-assessment/README.md):

En un proyecto sin código previo el riesgo es construir lo equivocado con rapidez, y por eso el proceso de `SE-P47-C001` a `SE-P47-C003` es el apropiado: constitución, especificación con clarificación, plan, tareas, implementación y convergencia. La libertad es grande y el costo de una ambigüedad es alto precisamente porque nada limita las lecturas posibles. El riesgo opuesto también existe: especificar con detalle lo que no se entiende todavía. Una funcionalidad cuya demanda no está probada merece antes una evaluación; una cuya demanda está probada merece la cadena completa.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P47-C004 — Greenfield, brownfield, bug fixing e idea assessment](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c004-greenfield-brownfield-bug-fixing-e-idea-assessment/README.md)) son:

- **El agente cambia una función y rompe un módulo lejano** — causa: búsqueda solo por nombre. Corrección: añadir una pregunta por usos dinámicos y una prueba de caracterización.
- **El mismo error vuelve con otra entrada** — causa: se arregló el síntoma. Corrección: exigir diagnóstico de la causa y casos vecinos.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P47-C004 — Greenfield, brownfield, bug fixing e idea assessment](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c004-greenfield-brownfield-bug-fixing-e-idea-assessment/README.md)) son: Las definiciones son operativas para el servicio *Avisos*. No convierten términos con una historia más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron tres experimentos en Windows y Ubuntu (WSL2) con resultados idénticos: la lectura del repositorio sintético y las pruebas de las políticas de verificación son ejecuciones reales de código y el cálculo del valor de evaluar es una simulación con semilla fija. No se invocó ningún modelo, no se ejecutó ninguna extensión de Spec Kit y no se observó ningún sistema real.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P47-C003](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c003-implementacion-analisis-y-convergencia-contra-spec/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Restricciones](../r/restricciones.md), [Arreglo del síntoma](../a/arreglo-del-sintoma.md), [Cambio sobre código existente](../c/cambio-sobre-codigo-existente.md), [Diagnóstico](../d/diagnostico.md), [Evaluación de idea](../e/evaluacion-de-idea.md), [Veredicto de corrección](../v/veredicto-de-correccion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P47-C004 — Greenfield, brownfield, bug fixing e idea assessment](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c004-greenfield-brownfield-bug-fixing-e-idea-assessment/README.md) — [Parte 47](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/README.md), SPEC, agentes y ciclo de vida agentic.

**También se usa en** (3 clases más lo mencionan; las que más):

[SE-P47-C003](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c003-implementacion-analisis-y-convergencia-contra-spec/README.md), [SE-P47-C005](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c005-agentes-herramientas-permisos-y-limites-de-autoridad/README.md), [SE-P34-C004](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c004-suscripciones-ciclos-de-facturacion-y-dunning/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «greenfield».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Spec Kit — repositorio](https://github.com/github/spec-kit) — procesos de funcionalidad, corrección y evaluación como puntos de entrada independientes; autoridad: GitHub y mantenedores de la comunidad.
- [Spec Kit — guía de corrección de errores](https://github.github.io/spec-kit/guides/bugfix.html) — evaluar, corregir y probar, y veredictos; autoridad: GitHub y mantenedores.
- [Spec Kit — proyectos existentes](https://github.github.io/spec-kit/how-to/existing-projects.html) — adoptar el proceso en un repositorio con código; autoridad: GitHub y mantenedores.
- [Feathers, «Working Effectively with Legacy Code»](https://www.pearson.com/en-us/subject-catalog/p/working-effectively-with-legacy-code/P200000009466/9780131177055) — caracterización y costuras; autoridad: libro de referencia.

---

[↑ Glosario](../../README.md) · [← Proyección](./proyeccion.md) · [Proyector →](./proyector.md)
