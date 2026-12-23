# Matriz de decisión ponderada

[↑ Glosario](../../README.md) · [← Matriz de decisión](./matriz-de-decision.md) · [Matriz de pruebas →](./matriz-de-pruebas.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md)

## Definición

Tabla de criterios con pesos y puntajes por opción.

Definición de trabajo de [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md).

## Por qué importa

La clase donde se define, [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md), existe con este propósito: la clase existe para que puedas tomar una decisión de arquitectura de modo que otra persona pueda revisarla, repetirla y discutirla sin tener que confiar en tu autoridad.

## Cómo funciona

[SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: consulta la clase para el mecanismo completo.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md):

El ADR resultante, resumido: **ADR-001, módulo de permisos como monolito modular**; estado aceptado; contexto: equipo de cuatro personas y operación a media jornada; criterios y pesos: los cinco de la clase; alternativas: monolito modular, microservicios, reescritura completa; decisión: monolito modular con módulos de fronteras explícitas; consecuencias: operación simple y entrega rápida, pero escalado conjunto; riesgos: acoplamiento entre módulos, mitigado con pruebas de arquitectura;

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md)) son: Los pesos, los puntajes y la distribución de incertidumbre son supuestos del autor para un equipo pequeño ficticio; la clase no recomienda un estilo para ninguna organización y la plantilla de trece campos es propia. No se midió ningún sistema. El siguiente paso, `SE-P51-C010`, lleva la decisión al gobierno de arquitectura: excepciones, portafolio y la pregunta de construir, comprar o reutilizar con costo de salida.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P51-C008](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Opción](../o/opcion.md), [Peso](../p/peso.md), [ADR](../a/adr.md), [Análisis de sensibilidad](../a/analisis-de-sensibilidad.md), [Criterio excluyente](../c/criterio-excluyente.md), [Microservicio](./microservicio.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md) — [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md), Arquitectura empresarial y de soluciones.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P27-C009](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c009-trade-offs-adr-y-evaluacion-de-alternativas/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Matriz de decisión](./matriz-de-decision.md) · [Matriz de pruebas →](./matriz-de-pruebas.md)
