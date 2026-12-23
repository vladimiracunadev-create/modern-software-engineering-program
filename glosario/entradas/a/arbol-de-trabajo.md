# Árbol de trabajo

[↑ Glosario](../../README.md) · [← Árbol de métricas](./arbol-de-metricas.md) · [Árbol de utilidad →](./arbol-de-utilidad.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 48](../../../classes/part-48-harness-y-agentic-engineering/README.md)

## Definición

Copia de trabajo adicional del mismo repositorio.

Definición de trabajo de [SE-P48-C008 — Multiagente y coordinación dentro del harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c008-multiagente-y-coordinacion-dentro-del-harness/README.md).

## Por qué importa

La clase donde se define, [SE-P48-C008 — Multiagente y coordinación dentro del harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c008-multiagente-y-coordinacion-dentro-del-harness/README.md), existe con este propósito: la clase existe para que decidas cuándo añadir un segundo agente y cómo coordinarlo sin multiplicar los fallos.

## Cómo funciona

Según [SE-P48-C008 — Multiagente y coordinación dentro del harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c008-multiagente-y-coordinacion-dentro-del-harness/README.md):

Cada agente trabaja en su propia rama y, si comparten máquina, en su propio árbol de trabajo (`git worktree`), de modo que los archivos en disco no se pisen mientras trabajan. El aislamiento evita la interferencia en tiempo real; no evita el conflicto en la integración. Es la misma idea que el entorno desechable de `SE-P48-C006` aplicada a la coordinación.

## Ejemplo

Caso medido en la sección «Aislamiento por rama y árbol de trabajo» de [SE-P48-C008 — Multiagente y coordinación dentro del harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c008-multiagente-y-coordinacion-dentro-del-harness/README.md):

Cada agente trabaja en su propia rama y, si comparten máquina, en su propio árbol de trabajo (`git worktree`), de modo que los archivos en disco no se pisen mientras trabajan. El aislamiento evita la interferencia en tiempo real; no evita el conflicto en la integración. Es la misma idea que el entorno desechable de `SE-P48-C006` aplicada a la coordinación.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Cada agente trabaja en su propia rama y, si comparten máquina, en su propio árbol de trabajo (`git worktree`), de modo que los archivos en disco no se pisen mientras trabajan. ([SE-P48-C008](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c008-multiagente-y-coordinacion-dentro-del-harness/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P48-C001](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c001-anatomia-de-un-harness-modelo-contexto-herramientas-y-bucles/README.md), [SE-P48-C007](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c007-verificacion-gates-y-menu-unico-de-validacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Trabajo](../t/trabajo.md), [Canal de coordinación](../c/canal-de-coordinacion.md), [Conflicto semántico](../c/conflicto-semantico.md), [Conflicto textual](../c/conflicto-textual.md), [Integrador](../i/integrador.md), [Propiedad de archivos](../p/propiedad-de-archivos.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P48-C008 — Multiagente y coordinación dentro del harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c008-multiagente-y-coordinacion-dentro-del-harness/README.md) — [Parte 48](../../../classes/part-48-harness-y-agentic-engineering/README.md), Harness y agentic engineering.

**También se usa en** (5 clases más lo mencionan; las que más):

[SE-P16-C001](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c001-modelo-de-objetos-y-areas-de-git/README.md), [SE-P48-C006](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c006-sandboxes-reversibilidad-y-control-de-dano/README.md), [SE-P16-C002](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c002-commits-atomicos-historial-y-recuperacion/README.md), [SE-P09-C009](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c009-licencias-procedencia-y-reutilizacion/README.md), [SE-P47-C008](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c008-delegacion-subagentes-y-sistemas-multiagente/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «worktree».

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Árbol de métricas](./arbol-de-metricas.md) · [Árbol de utilidad →](./arbol-de-utilidad.md)
