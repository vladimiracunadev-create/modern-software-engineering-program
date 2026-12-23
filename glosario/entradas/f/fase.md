# Fase

[↑ Glosario](../../README.md) · [← Fanout](./fanout.md) · [Fase reversible →](./fase-reversible.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md)

## Definición

Etapa del ciclo con entradas, pasos y salidas definidos.

Definición de trabajo de [SE-P51-C003 — TOGAF: ADM, repositorio, bloques de arquitectura y contratos](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c003-togaf-adm-repositorio-bloques-de-arquitectura-y-contratos/README.md).

## Por qué importa

La clase donde se define, [SE-P51-C003 — TOGAF: ADM, repositorio, bloques de arquitectura y contratos](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c003-togaf-adm-repositorio-bloques-de-arquitectura-y-contratos/README.md), existe con este propósito: la clase existe para que puedas leer TOGAF como lo que es, una caja de herramientas con un método central, y no como un recetario ni como un sinónimo de «arquitectura empresarial».

## Cómo funciona

Según [SE-P51-C003 — TOGAF: ADM, repositorio, bloques de arquitectura y contratos](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c003-togaf-adm-repositorio-bloques-de-arquitectura-y-contratos/README.md):

Está en el centro porque todas las fases la consultan y la modifican. Si una fase produce un hallazgo que cambia un requisito y no se anota, la siguiente trabaja sobre uno obsoleto. El verificador de la clase lo trata como regla: una fase (salvo la preliminar) debe actualizar o confirmar requisitos.

Según [SE-P51-C003 — TOGAF: ADM, repositorio, bloques de arquitectura y contratos](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c003-togaf-adm-repositorio-bloques-de-arquitectura-y-contratos/README.md):

La tabla de bloques muestra que «gestionar identidad ciudadana» no tiene solución y que «gestionar permisos de edificación» y «integrar sistemas» dependen solo del sistema de permisos y del bus, ambos legados. Eso ordena la fase E: cerrar la brecha de identidad primero (es nueva y sin deuda) y encapsular lo legado antes de reemplazarlo. El número que más importa es 13 de 18: el alcance de esta visión deja fuera casi tres cuartos del inventario, y eso debe quedar escrito.

## Ejemplo

Ejemplo de [SE-P51-C003 — TOGAF: ADM, repositorio, bloques de arquitectura y contratos](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c003-togaf-adm-repositorio-bloques-de-arquitectura-y-contratos/README.md) (sección «Ejemplo mínimo»):

La bitácora salta de A a E; el verificador la rechaza con tres hallazgos. Si se añaden B, C y D antes de E, pasa. Si una de esas fases se hizo con «requisitos sin actualizar» (`False`), el verificador agrega otro hallazgo.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Si una fase produce un hallazgo que cambia un requisito y no se anota, la siguiente trabaja sobre uno obsoleto. ([SE-P51-C003](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c003-togaf-adm-repositorio-bloques-de-arquitectura-y-contratos/README.md))
- Anota qué fase no se hizo y qué costó. ([SE-P51-C003](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c003-togaf-adm-repositorio-bloques-de-arquitectura-y-contratos/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P51-C001](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md), [SE-P51-C002](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c002-estrategia-capacidades-y-cadena-de-valor/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Ciclo](../c/ciclo.md), [ADM](../a/adm.md), [Bloque de arquitectura](../b/bloque-de-arquitectura.md), [Bloque de solución](../b/bloque-de-solucion.md), [Contrato de arquitectura](../c/contrato-de-arquitectura.md), [Iteración](../i/iteracion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P51-C003 — TOGAF: ADM, repositorio, bloques de arquitectura y contratos](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c003-togaf-adm-repositorio-bloques-de-arquitectura-y-contratos/README.md) — [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md), Arquitectura empresarial y de soluciones.

**También se usa en** (133 clases más lo mencionan; las que más):

[SE-P43-C012](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c012-proyecto-migracion-incremental-reversible/README.md), [SE-P03-C010](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c010-captura-medicion-y-diagnostico-de-trafico/README.md), [SE-P29-C015](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c015-taller-corregir-una-migracion-peligrosa/README.md), [SE-P03-C012](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c012-proyecto-servicio-observable-y-tolerante-a-fallos-de-red/README.md), [SE-P25-C012](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c012-proyecto-evolucion-compatible-de-un-componente/README.md), [SE-P29-C006](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c006-migraciones-compatibles-y-evolucion-de-esquema/README.md), [SE-P03-C001](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c001-modelos-osi-y-tcp-ip-como-herramientas-de-diagnostico/README.md), [SE-P31-C008](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c008-compatibilidad-de-esquemas-y-registros/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Fanout](./fanout.md) · [Fase reversible →](./fase-reversible.md)
