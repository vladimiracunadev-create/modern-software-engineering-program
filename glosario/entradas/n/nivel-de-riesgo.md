# Nivel de riesgo

[↑ Glosario](../../README.md) · [← Nivel de prueba](./nivel-de-prueba.md) · [Nivel profesional →](./nivel-profesional.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 48](../../../classes/part-48-harness-y-agentic-engineering/README.md)

## Definición

Categoría del cambio según el daño potencial.

Definición de trabajo de [SE-P48-C010 — AI-DLC, gobierno y vibe coding frente a agentic engineering](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c010-ai-dlc-gobierno-y-vibe-coding-frente-a-agentic-engineering/README.md).

## Por qué importa

La clase donde se define, [SE-P48-C010 — AI-DLC, gobierno y vibe coding frente a agentic engineering](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c010-ai-dlc-gobierno-y-vibe-coding-frente-a-agentic-engineering/README.md), existe con este propósito: la clase existe para que puedas explicar a una organización qué significa trabajar con agentes *con gobierno* y qué lo separa del *vibe coding*.

## Cómo funciona

Según [SE-P48-C010 — AI-DLC, gobierno y vibe coding frente a agentic engineering](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c010-ai-dlc-gobierno-y-vibe-coding-frente-a-agentic-engineering/README.md):

Una política que nadie mide no se corrige. Se registra, para cada cambio integrado, el nivel de riesgo asignado, la evidencia presentada y quién aprobó; se mide cuántos defectos escaparon por nivel (incidentes, reversiones) y cuántas horas de revisión se gastaron. Con esos datos se ajustan las reglas: un defecto en un cambio de riesgo bajo es un caso nuevo para el clasificador. Es el mismo ciclo de `SE-P48-C009` aplicado a la política en vez de al harness.

Según [SE-P48-C010 — AI-DLC, gobierno y vibe coding frente a agentic engineering](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c010-ai-dlc-gobierno-y-vibe-coding-frente-a-agentic-engineering/README.md):

**Corrección.** Se añade al menú una compuerta de dependencias y se sube de nivel el cambio que las toca. La lección es que un nivel de riesgo se define por la evidencia que exige, y que una política se corrige con sus incidentes.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P48-C010 — AI-DLC, gobierno y vibe coding frente a agentic engineering](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c010-ai-dlc-gobierno-y-vibe-coding-frente-a-agentic-engineering/README.md):

*Escenario ilustrativo: las cifras y los resultados que aparecen en este ejemplo son supuestos de la narración, no mediciones.*

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P48-C010 — AI-DLC, gobierno y vibe coding frente a agentic engineering](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c010-ai-dlc-gobierno-y-vibe-coding-frente-a-agentic-engineering/README.md)) son: Se clasificaron doce cambios con reglas del autor y se simularon 20 000 con parámetros del autor y semilla 502, en Windows 11 con CPython 3.12.9. No se midió ninguna organización, ni el efecto de AI-DLC, ni la eficacia de ningún marco, ni la productividad. El siguiente paso, `SE-P48-C011`, es un taller: diagnosticar seis fallos inyectados en el harness a partir de su traza.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P45-C012](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c012-proyecto-politica-metodologica-de-equipo-con-evidencia/README.md), [SE-P48-C001](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c001-anatomia-de-un-harness-modelo-contexto-herramientas-y-bucles/README.md), [SE-P48-C009](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c009-observabilidad-y-evals-del-propio-harness/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Daño](../d/dano.md), [Agentic engineering](../a/agentic-engineering.md), [Aprobación humana](../a/aprobacion-humana.md), [Gobierno](../g/gobierno.md), [Proporcionalidad](../p/proporcionalidad.md), [Registro de decisiones](../r/registro-de-decisiones.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P48-C010 — AI-DLC, gobierno y vibe coding frente a agentic engineering](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c010-ai-dlc-gobierno-y-vibe-coding-frente-a-agentic-engineering/README.md) — [Parte 48](../../../classes/part-48-harness-y-agentic-engineering/README.md), Harness y agentic engineering.

**También se usa en** (3 clases más lo mencionan; las que más):

[SE-P34-C004](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c004-suscripciones-ciclos-de-facturacion-y-dunning/README.md), [SE-P46-C010](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c010-privacidad-propiedad-intelectual-y-codigo-inseguro/README.md), [SE-P50-C010](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c010-gobierno-de-ia-y-regulacion-eu-ai-act-iso-42001-y-nist-ai-rmf/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Nivel de prueba](./nivel-de-prueba.md) · [Nivel profesional →](./nivel-profesional.md)
