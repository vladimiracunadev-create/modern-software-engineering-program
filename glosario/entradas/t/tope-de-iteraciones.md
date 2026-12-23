# Tope de iteraciones

[↑ Glosario](../../README.md) · [← Tope de concurrencia](./tope-de-concurrencia.md) · [Tope de salida →](./tope-de-salida.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 48](../../../classes/part-48-harness-y-agentic-engineering/README.md)

## Definición

Número máximo de vueltas del bucle.

Definición de trabajo de [SE-P48-C005 — Loops de agentes y criterios de parada](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c005-loops-de-agentes-y-criterios-de-parada/README.md).

## Por qué importa

En [SE-P48-C005 — Loops de agentes y criterios de parada](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c005-loops-de-agentes-y-criterios-de-parada/README.md), el tema «Tope de iteraciones» importa porque limita el daño pero no distingue casi resuelto de inviable.

## Cómo funciona

[SE-P48-C005 — Loops de agentes y criterios de parada](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c005-loops-de-agentes-y-criterios-de-parada/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: consulta la clase para el mecanismo completo.

## Ejemplo

Caso medido en la sección «Tope de iteraciones: protección, no inteligencia» de [SE-P48-C005 — Loops de agentes y criterios de parada](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c005-loops-de-agentes-y-criterios-de-parada/README.md):

El tope es la regla más simple y es una protección útil: garantiza que el costo máximo por tarea es finito. Su defecto es que no usa información: trata igual a la tarea que lleva nueve intentos con mejoras visibles que a la que lleva nueve intentos con el mismo error. En la simulación, pasar de sin tope (60 vueltas técnicas) a un tope de 10 baja la resolución solo de 69,9 % a 68,8 %, y el costo medio de 20,1 a 5,0 vueltas.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P48-C005 — Loops de agentes y criterios de parada](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c005-loops-de-agentes-y-criterios-de-parada/README.md)) son: Se simularon cinco reglas sobre 4 000 tareas sintéticas con parámetros del autor y semilla 497, en Windows 11 con CPython 3.12.9. No se midió ningún agente real, ni el costo en dinero, ni el efecto de cambiar de plan en un modelo concreto. El siguiente paso, `SE-P48-C006`, trata lo que ocurre cuando, pese a las reglas, el agente hace algo dañino: cómo se acota y se deshace.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P48-C001](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c001-anatomia-de-un-harness-modelo-contexto-herramientas-y-bucles/README.md), [SE-P48-C004](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c004-gestion-de-contexto-resets-y-handoffs/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Cambio de plan](../c/cambio-de-plan.md), [Criterio de parada](../c/criterio-de-parada.md), [Escalada](../e/escalada.md), [Falta de progreso](../f/falta-de-progreso.md), [Presupuesto](../p/presupuesto.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P48-C005 — Loops de agentes y criterios de parada](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c005-loops-de-agentes-y-criterios-de-parada/README.md) — [Parte 48](../../../classes/part-48-harness-y-agentic-engineering/README.md), Harness y agentic engineering.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Tope de concurrencia](./tope-de-concurrencia.md) · [Tope de salida →](./tope-de-salida.md)
