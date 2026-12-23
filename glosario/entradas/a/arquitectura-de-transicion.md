# Arquitectura de transición

[↑ Glosario](../../README.md) · [← Arquitectura de información](./arquitectura-de-informacion.md) · [Arquitectura empresarial →](./arquitectura-empresarial.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md)

## Definición

Estado intermedio estable y operable entre AS-IS y TO-BE.

Definición de trabajo de [SE-P51-C008 — AS-IS, TO-BE, brechas y arquitecturas de transición](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md).

## Por qué importa

La clase donde se define, [SE-P51-C008 — AS-IS, TO-BE, brechas y arquitecturas de transición](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md), existe con este propósito: la clase existe para que conviertas la diferencia entre lo que hay (**AS-IS**) y lo que se quiere (**TO-BE**) en un plan que se pueda ejecutar con los recursos que existen.

## Cómo funciona

Según [SE-P51-C008 — AS-IS, TO-BE, brechas y arquitecturas de transición](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md), en la sección «Arquitecturas de transición»:

Cada trimestre en que termina algún paquete deja un estado estable. En el caso hay seis. La primera, tras el trimestre uno, tiene identidad única y catálogo de datos; la tercera añade la capa anticorrupción y el CRM integrado; la quinta, el módulo nuevo de permisos y la integración de emergencias; la sexta, los retiros. La regla: **si el programa se detiene en cualquier trimestre, lo construido debe poder operarse**. Un programa cuyo estado intermedio no es operable es una apuesta.

## Ejemplo

Ejemplo de [SE-P51-C008 — AS-IS, TO-BE, brechas y arquitecturas de transición](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md) (sección «Ejemplo profesional»):

La decisión que se toma: con 20 persona-mes, el programa son seis trimestres y no ganan nada los diez que se podrían pagar de más; lo que cambia el plazo es reducir dependencias (por ejemplo, adelantar la capa anticorrupción o dividir el módulo de permisos). La arquitectura de transición del tercer trimestre es la que se presenta como primer hito operable.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P51-C008 — AS-IS, TO-BE, brechas y arquitecturas de transición](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md)) son: Los paquetes, esfuerzos, dependencias y capacidades son supuestos del autor; el planificador voraz no es óptimo ni predictivo. No se evaluó ninguna herramienta de gestión de proyectos. El siguiente paso, `SE-P51-C009`, toma una de las decisiones de la hoja de ruta, la estructura del módulo nuevo de permisos, y la resuelve con una matriz ponderada, un análisis de sensibilidad y un registro de decisión.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P51-C002](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c002-estrategia-capacidades-y-cadena-de-valor/README.md), [SE-P51-C003](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c003-togaf-adm-repositorio-bloques-de-arquitectura-y-contratos/README.md), [SE-P51-C007](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c007-archimate-y-la-comparacion-de-notaciones/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [AS-IS](./as-is.md), [TO-BE](../t/to-be.md), [Estado](../e/estado.md), [Brecha](../b/brecha.md), [Capa anticorrupción](../c/capa-anticorrupcion.md), [Paquete de trabajo](../p/paquete-de-trabajo.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P51-C008 — AS-IS, TO-BE, brechas y arquitecturas de transición](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md) — [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md), Arquitectura empresarial y de soluciones.

**También se usa en** (2 clases más lo mencionan; las que más):

[SE-P51-C007](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c007-archimate-y-la-comparacion-de-notaciones/README.md), [SE-P51-C009](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Arquitectura de información](./arquitectura-de-informacion.md) · [Arquitectura empresarial →](./arquitectura-empresarial.md)
