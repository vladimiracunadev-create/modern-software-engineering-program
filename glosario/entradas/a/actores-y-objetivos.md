# Actores y objetivos

[↑ Glosario](../../README.md) · [← Actores y cadena de decisión](./actores-y-cadena-de-decision.md) · [Actualización condicionada por versión →](./actualizacion-condicionada-por-version.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** C — Producto, requisitos y especificación · **Primera aparición:** [Parte 12](../../../classes/part-12-ingenieria-de-requisitos/README.md)

## Definición

Quien interactúa con el sistema y el resultado que busca lograr.

Definición de trabajo de [SE-P12-C004 — Casos de uso, historias y job stories](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c004-casos-de-uso-historias-y-job-stories/README.md).

## Por qué importa

En [SE-P12-C004 — Casos de uso, historias y job stories](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c004-casos-de-uso-historias-y-job-stories/README.md), el tema «Actores y objetivos» importa porque un requisito sin actor no tiene a quién preguntar.

## Cómo funciona

Según [SE-P12-C004 — Casos de uso, historias y job stories](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c004-casos-de-uso-historias-y-job-stories/README.md), en la sección «Actores y objetivos»:

Un actor es quien o lo que interactúa con el sistema para lograr algo: una estudiante, una docente, el sistema de correo, una auditora. El objetivo es el resultado que busca, no la acción que realiza. Distinguir actores primarios (quienes tienen el objetivo) de secundarios (quienes ayudan a lograrlo) evita dos defectos: historias para un «usuario» genérico y actores que nadie consultó. El catálogo de actores es un artefacto vivo, con nombre, objetivo y cómo contactarlo.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P12-C004 — Casos de uso, historias y job stories](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c004-casos-de-uso-historias-y-job-stories/README.md):

El requisito conductor se cuenta con las tres formas, cada una para una pregunta distinta:

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P12-C004 — Casos de uso, historias y job stories](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c004-casos-de-uso-historias-y-job-stories/README.md)) son:

- **Todas las historias empiezan con «Como usuario»** — causa: no se definió el catálogo de actores. Corrección: crear el catálogo con objetivo y contacto y exigir que cada historia nombre uno.
- **El caso de uso solo describe el camino feliz** — causa: las extensiones se consideraron «detalles». Corrección: enumerar las alternativas por paso y decidir cuáles se prueban.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P12-C004 — Casos de uso, historias y job stories](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c004-casos-de-uso-historias-y-job-stories/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron tres experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con resultados idénticos. No se midió ningún equipo, no se comparó la comprensión de personas con cada forma de relato y las capacidades e historias son supuestos del autor. La siguiente clase añade a cada historia los ejemplos concretos que permiten aceptar o rechazar el trabajo.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P12-C003](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c003-atributos-de-calidad-y-restricciones/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Resultado](../r/resultado.md), [Casos de uso](../c/casos-de-uso.md), [Corte vertical](../c/corte-vertical.md), [Historias de usuario](../h/historias-de-usuario.md), [Job stories](../j/job-stories.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P12-C004 — Casos de uso, historias y job stories](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c004-casos-de-uso-historias-y-job-stories/README.md) — [Parte 12](../../../classes/part-12-ingenieria-de-requisitos/README.md), Ingeniería de requisitos.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Wake: INVEST in Good Stories, and SMART Tasks](https://xp123.com/articles/invest-in-good-stories-and-smart-tasks/) — criterios de una buena historia; autoridad: autor del acrónimo.
- [Klement: Replacing the User Story with the Job Story](https://medium.com/@jtbd.info/replacing-the-user-story-with-the-job-story-af7cdee10c27) — propuesta de job stories; autoridad: autor de la propuesta.
- [GOV.UK Service Manual: Writing user stories](https://www.gov.uk/service-manual/agile-delivery/writing-user-stories) — historias basadas en necesidades; autoridad: Government Digital Service.
- [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html) — información sobre conceptos de operación y requisitos de las partes interesadas; autoridad: ISO, IEC e IEEE.
- [Python: `itertools`](https://docs.python.org/3/library/itertools.html) — herramientas de enumeración.

---

[↑ Glosario](../../README.md) · [← Actores y cadena de decisión](./actores-y-cadena-de-decision.md) · [Actualización condicionada por versión →](./actualizacion-condicionada-por-version.md)
