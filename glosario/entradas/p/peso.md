# Peso

[↑ Glosario](../../README.md) · [← Perturbación](./perturbacion.md) · [Petición condicional →](./peticion-condicional.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md)

## Definición

Importancia relativa de un criterio; suman 100 %.

Definición de trabajo de [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md).

## Por qué importa

La clase donde se define, [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md), existe con este propósito: la clase existe para que puedas tomar una decisión de arquitectura de modo que otra persona pueda revisarla, repetirla y discutirla sin tener que confiar en tu autoridad.

## Cómo funciona

Según [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md):

Cinco criterios para estructurar el módulo: **costo y mantenibilidad** (25 %), **escalado independiente** (20 %), **capacidad operacional** del equipo (25 %), **tiempo de entrega** (20 %) y **evolución del dominio** (10 %). Suman 100 %. Los pesos se acuerdan **antes** de puntuar: si se fijan después, se ajustan para que gane la opción favorita.

Según [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md):

El ADR resultante, resumido: **ADR-001, módulo de permisos como monolito modular**; estado aceptado; contexto: equipo de cuatro personas y operación a media jornada; criterios y pesos: los cinco de la clase; alternativas: monolito modular, microservicios, reescritura completa; decisión: monolito modular con módulos de fronteras explícitas; consecuencias: operación simple y entrega rápida, pero escalado conjunto; riesgos: acoplamiento entre módulos, mitigado con pruebas de arquitectura; **condición de revisión**: si la carga de un módulo supera cinco veces la del resto o si el equipo de operación llega a tres personas; responsables: arquitecto de software y jefa de informática.

## Ejemplo

Ejemplo de [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md) (sección «Ejemplo mínimo»):

Dos opciones, dos criterios con pesos 60/40:

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- En 10.000 sorteos con pesos aleatorios alrededor de los dados y cada puntaje variando en uno hacia arriba o abajo, los microservicios ganan en **18,8 %** de los casos y el monolito modular en el resto. ([SE-P51-C009](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P51-C008](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Importancia](../i/importancia.md), [ADR](../a/adr.md), [Análisis de sensibilidad](../a/analisis-de-sensibilidad.md), [Criterio excluyente](../c/criterio-excluyente.md), [Matriz de decisión ponderada](../m/matriz-de-decision-ponderada.md), [Microservicio](../m/microservicio.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md) — [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md), Arquitectura empresarial y de soluciones.

**También se usa en** (78 clases más lo mencionan; las que más):

[SE-P44-C007](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c007-compras-proveedores-y-evaluacion-tecnica/README.md), [SE-P21-C003](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c003-nativo-hibrido-web-wrapper-y-cross-platform/README.md), [SE-P24-C011](../../../classes/part-24-software-especializado-y-dominios/se-p24-c011-taller-comparar-riesgos-entre-dominios/README.md), [SE-P27-C009](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c009-trade-offs-adr-y-evaluacion-de-alternativas/README.md), [SE-P28-C001](../../../classes/part-28-estilos-arquitectonicos/se-p28-c001-estilos-como-respuestas-a-fuerzas-de-calidad/README.md), [SE-P25-C001](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c001-cohesion-acoplamiento-y-encapsulacion/README.md), [SE-P10-C012](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c012-proyecto-product-brief-respaldado-por-evidencia/README.md), [SE-P25-C007](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c007-refactorizacion-segura-apoyada-por-pruebas/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Perturbación](./perturbacion.md) · [Petición condicional →](./peticion-condicional.md)
