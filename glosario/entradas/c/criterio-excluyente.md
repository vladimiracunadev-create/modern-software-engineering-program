# Criterio excluyente

[↑ Glosario](../../README.md) · [← Criterio delegado](./criterio-delegado.md) · [Criticidad →](./criticidad.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md)

## Definición

Condición que descarta una opción sin importar el puntaje.

Definición de trabajo de [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md).

## Por qué importa

La clase donde se define, [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md), existe con este propósito: la clase existe para que puedas tomar una decisión de arquitectura de modo que otra persona pueda revisarla, repetirla y discutirla sin tener que confiar en tu autoridad.

## Cómo funciona

Según [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md), en la sección «Criterio excluyente»:

Un criterio **excluyente** (*knockout*) es una condición que descarta una opción sin importar el total: «el equipo de operación tiene al menos tres personas». Los microservicios no la cumplen (la persona de operaciones es a media jornada), así que quedan descartados aunque sumaran 5,00 en todo lo demás. No es un peso muy alto: es una puerta.

## Ejemplo

Caso medido en la sección «Criterio excluyente» de [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md):

Un criterio **excluyente** (*knockout*) es una condición que descarta una opción sin importar el total: «el equipo de operación tiene al menos tres personas». Los microservicios no la cumplen (la persona de operaciones es a media jornada), así que quedan descartados aunque sumaran 5,00 en todo lo demás. No es un peso muy alto: es una puerta.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Un criterio **excluyente** (*knockout*) es una condición que descarta una opción sin importar el total: ([SE-P51-C009](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P51-C008](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Condición](./condicion.md), [Opción](../o/opcion.md), [ADR](../a/adr.md), [Análisis de sensibilidad](../a/analisis-de-sensibilidad.md), [Matriz de decisión ponderada](../m/matriz-de-decision-ponderada.md), [Microservicio](../m/microservicio.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md) — [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md), Arquitectura empresarial y de soluciones.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Criterio delegado](./criterio-delegado.md) · [Criticidad →](./criticidad.md)
