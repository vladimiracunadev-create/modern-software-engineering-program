# Interpretación

[↑ Glosario](../../README.md) · [← Interoperabilidad](./interoperabilidad.md) · [Interpretación estricta →](./interpretacion-estricta.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 46](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/README.md)

## Definición

Combinación coherente de opciones que satisface la petición tal como está escrita.

Definición de trabajo de [SE-P46-C008 — Context engineering y reducción de ambigüedad](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c008-context-engineering-y-reduccion-de-ambiguedad/README.md).

## Por qué importa

En [SE-P46-C008 — Context engineering y reducción de ambigüedad](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c008-context-engineering-y-reduccion-de-ambiguedad/README.md), el tema «Espacio de interpretaciones» importa porque convierte «ambiguo» en un número

## Cómo funciona

Según [SE-P46-C008 — Context engineering y reducción de ambigüedad](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c008-context-engineering-y-reduccion-de-ambiguedad/README.md):

Cada restricción divide el espacio por tres. Con tres restricciones aún quedan 27 interpretaciones y una probabilidad de 3,7 % de acertar al azar; con cinco quedan 3, y recién con seis la petición es inequívoca. La conclusión práctica es que «casi especificado» está lejos de «especificado»: las últimas decisiones valen tanto como las primeras. Y no todas valen lo mismo, porque algunas se resuelven con un valor por defecto sensato (los decimales) y otras no (la nota ausente).

Según [SE-P46-C008 — Context engineering y reducción de ambigüedad](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c008-context-engineering-y-reduccion-de-ambiguedad/README.md):

Reproduce el fallo clásico de la clase: **una petición ambigua que produce una función distinta en cada ejecución**. Enumera las interpretaciones de «calcula la nota final» y toma una al azar tres veces.

## Ejemplo

Ejemplo de [SE-P46-C008 — Context engineering y reducción de ambigüedad](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c008-context-engineering-y-reduccion-de-ambiguedad/README.md) (sección «Ejemplo mínimo»):

El fragmento cuenta interpretaciones de una petición con tres dimensiones. Antes de ejecutarlo, predice cuántas quedan al fijar una.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P46-C008 — Context engineering y reducción de ambigüedad](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c008-context-engineering-y-reduccion-de-ambiguedad/README.md)) son:

- **Cada ejecución produce una variante distinta** — causa: muchas dimensiones abiertas. Corrección: enumerar dimensiones y fijar las consecuentes.
- **El asistente alterna entre dos estilos** — causa: reglas contradictorias. Corrección: detectar pares y escribir una precedencia.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Mira la recta descendente: cada restricción divide las interpretaciones por tres, y solo con todas queda una. ([SE-P46-C008](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c008-context-engineering-y-reduccion-de-ambiguedad/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P46-C007](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c007-revision-refactorizacion-y-explicacion-asistidas/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Combinación](../c/combinacion.md), [Opción](../o/opcion.md), [Context engineering](../c/context-engineering.md), [Contradicción](../c/contradiccion.md), [Dimensión de decisión](../d/dimension-de-decision.md), [Metadato de versión](../m/metadato-de-version.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P46-C008 — Context engineering y reducción de ambigüedad](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c008-context-engineering-y-reduccion-de-ambiguedad/README.md) — [Parte 46](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/README.md), Desarrollo de software asistido por IA.

**También se usa en** (68 clases más lo mencionan; las que más):

[SE-P12-C008](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c008-requisitos-regulatorios-de-datos-y-seguridad/README.md), [SE-P04-C011](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c011-taller-descomponer-un-problema-ambiguo/README.md), [SE-P18-C003](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c003-configuracion-flags-archivos-y-precedencia/README.md), [SE-P00-C010](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c010-como-leer-estandares-documentacion-y-literatura-tecnica/README.md), [SE-P04-C002](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c002-logica-proposicional-predicados-e-inferencia/README.md), [SE-P04-C010](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c010-resolucion-sistematica-y-registro-de-hipotesis/README.md), [SE-P43-C012](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c012-proyecto-migracion-incremental-reversible/README.md), [SE-P02-C005](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c005-terminales-shells-y-composicion-de-comandos/README.md).

**Aparece en los casos de estudio:** [Spotify](../../../casos/exito/spotify.md), [Slack](../../../casos/exito/slack.md), [Instagram](../../../casos/exito/instagram.md), [Quibi](../../../casos/fallo/quibi.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Anthropic: effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — conjunto mínimo de información de alta señal; autoridad: Anthropic.
- [Anthropic: context windows](https://docs.anthropic.com/en/docs/build-with-claude/context-windows) — la ventana como recurso finito; autoridad: documentación de Anthropic.
- [AGENTS.md](https://agents.md) — archivo de instrucciones para agentes de programación; autoridad: especificación abierta del proyecto.
- [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) — palabras clave de obligatoriedad; autoridad: IETF.
- [Wallace et al., «The Instruction Hierarchy»](https://arxiv.org/abs/2404.13208) — jerarquía de instrucciones; autoridad: preprint de OpenAI.

---

[↑ Glosario](../../README.md) · [← Interoperabilidad](./interoperabilidad.md) · [Interpretación estricta →](./interpretacion-estricta.md)
