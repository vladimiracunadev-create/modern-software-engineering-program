# Paquete de trabajo

[↑ Glosario](../../README.md) · [← Paquete de migración](./paquete-de-migracion.md) · [Paquete del dispositivo →](./paquete-del-dispositivo.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md)

## Definición

Unidad de trabajo con esfuerzo, dependencias y entregable.

Definición de trabajo de [SE-P51-C008 — AS-IS, TO-BE, brechas y arquitecturas de transición](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P51-C012 — Proyecto: dossier de arquitectura empresarial trazable](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c012-proyecto-dossier-de-arquitectura-empresarial-trazable/README.md): Unidad de la hoja de ruta que cierra una brecha.

## Por qué importa

La clase donde se define, [SE-P51-C008 — AS-IS, TO-BE, brechas y arquitecturas de transición](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md), existe con este propósito: la clase existe para que conviertas la diferencia entre lo que hay (**AS-IS**) y lo que se quiere (**TO-BE**) en un plan que se pueda ejecutar con los recursos que existen.

## Cómo funciona

Según [SE-P51-C008 — AS-IS, TO-BE, brechas y arquitecturas de transición](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md):

Cada brecha se cubre con uno o más **paquetes de trabajo** con esfuerzo en persona-mes y dependencias. Los diez del caso suman 108 persona-mes. La **ruta crítica** es el encadenamiento de mayor esfuerzo: catálogo de datos (6), capa anticorrupción (10), módulo nuevo de permisos (22) y retiro de planillas (6) suman 44. Con recursos ilimitados el programa no baja de esa cadena.

Según [SE-P51-C012 — Proyecto: dossier de arquitectura empresarial trazable](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c012-proyecto-dossier-de-arquitectura-empresarial-trazable/README.md):

Un dossier mínimo tiene: **capacidades** dentro del alcance (3 en el caso), **requisitos** (4), **ADR** (2), **brechas** (3), **paquetes de trabajo** de la hoja de ruta (3) y **riesgos** con su control (2). Suman 17 elementos. El verificador comprueba 11 de ellos por trazabilidad (requisitos, ADR, paquetes y riesgos).

## Ejemplo

Caso medido en la sección «Paquetes de trabajo y dependencias» de [SE-P51-C008 — AS-IS, TO-BE, brechas y arquitecturas de transición](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md):

Cada brecha se cubre con uno o más **paquetes de trabajo** con esfuerzo en persona-mes y dependencias. Los diez del caso suman 108 persona-mes. La **ruta crítica** es el encadenamiento de mayor esfuerzo: catálogo de datos (6), capa anticorrupción (10), módulo nuevo de permisos (22) y retiro de planillas (6) suman 44. Con recursos ilimitados el programa no baja de esa cadena.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Cada brecha se cubre con uno o más **paquetes de trabajo** con esfuerzo en persona-mes y dependencias. ([SE-P51-C008](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md))

## Relación con otros conceptos

- **Prerrequisito:** [Brecha](../b/brecha.md).
- **Ver también:** [Dependencia](../d/dependencia.md), [Ruta](../r/ruta.md), [Trabajo](../t/trabajo.md), [Arquitectura de transición](../a/arquitectura-de-transicion.md), [AS-IS](../a/as-is.md), [Brecha](../b/brecha.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P51-C008 — AS-IS, TO-BE, brechas y arquitecturas de transición](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md) — [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md), Arquitectura empresarial y de soluciones.
- [SE-P51-C012 — Proyecto: dossier de arquitectura empresarial trazable](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c012-proyecto-dossier-de-arquitectura-empresarial-trazable/README.md) — [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md), Arquitectura empresarial y de soluciones.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Paquete de migración](./paquete-de-migracion.md) · [Paquete del dispositivo →](./paquete-del-dispositivo.md)
