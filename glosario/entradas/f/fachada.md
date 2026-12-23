# Fachada

[↑ Glosario](../../README.md) · [← Facade](./facade.md) · [Facilitación →](./facilitacion.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md)

## Definición

Componente que decide qué sistema atiende cada petición.

Definición de trabajo de [SE-P28-C010 — Evolución y migración entre estilos](../../../classes/part-28-estilos-arquitectonicos/se-p28-c010-evolucion-y-migracion-entre-estilos/README.md).

## Por qué importa

En [SE-P28-C010 — Evolución y migración entre estilos](../../../classes/part-28-estilos-arquitectonicos/se-p28-c010-evolucion-y-migracion-entre-estilos/README.md), el tema «Fachada y estrangulamiento» importa porque permite mover funcionalidad por partes.

## Cómo funciona

Según [SE-P28-C010 — Evolución y migración entre estilos](../../../classes/part-28-estilos-arquitectonicos/se-p28-c010-evolucion-y-migracion-entre-estilos/README.md):

Un cambio grande se descompone en pasos tales que cada uno se puede revertir sin consecuencias y deja el sistema funcionando. La lista habitual es: introducir una abstracción o fachada, implementar lo nuevo detrás de ella sin activarlo, compararlo en sombra, subir el tráfico por escalones, migrar los datos con compatibilidad y retirar lo antiguo. Lo que cambia respecto de una reescritura es que en cada momento el sistema está en producción y funciona, y el riesgo se reparte en muchos cambios pequeños en lugar de uno enorme. El costo es que durante la migración hay dos cosas que mantener, y que la fachada y la comparación son trabajo adicional.

## Ejemplo

Caso medido en la sección «Estrangular: una fachada que decide a dónde va cada cosa» de [SE-P28-C010 — Evolución y migración entre estilos](../../../classes/part-28-estilos-arquitectonicos/se-p28-c010-evolucion-y-migracion-entre-estilos/README.md):

El patrón del estrangulamiento coloca delante del sistema antiguo una fachada que, para cada petición, decide si la atiende el antiguo o el nuevo. Se empieza con todo al antiguo y se desvían rutas, inquilinos o tipos de operación hacia el nuevo, una a una. Cuando el último tramo se ha movido y el antiguo no recibe tráfico, se retira. El nombre viene de una planta que crece alrededor de un árbol hasta reemplazarlo.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- La lista habitual es: introducir una abstracción o fachada, implementar lo nuevo detrás de ella sin activarlo, compararlo en sombra, subir el tráfico por escalones, migrar los datos con compatibilidad y retirar lo antiguo. ([SE-P28-C010](../../../classes/part-28-estilos-arquitectonicos/se-p28-c010-evolucion-y-migracion-entre-estilos/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P27-C008](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c008-fitness-functions-y-arquitectura-evolutiva/README.md), [SE-P28-C004](../../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md), [SE-P28-C009](../../../classes/part-28-estilos-arquitectonicos/se-p28-c009-12-factor-y-aplicaciones-nativas-de-la-nube/README.md), [SE-P35-C003](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c003-integracion-componentes-y-contratos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Componente](../c/componente.md), [Abstracción de rama](../a/abstraccion-de-rama.md), [Criterio de retroceso](../c/criterio-de-retroceso.md), [Escalón de tráfico](../e/escalon-de-trafico.md), [Estrangulamiento](../e/estrangulamiento.md), [Expandir, migrar y contraer](../e/expandir-migrar-y-contraer.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P28-C010 — Evolución y migración entre estilos](../../../classes/part-28-estilos-arquitectonicos/se-p28-c010-evolucion-y-migracion-entre-estilos/README.md) — [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md), Estilos arquitectónicos.

**También se usa en** (5 clases más lo mencionan; las que más):

[SE-P43-C005](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c005-strangler-branch-by-abstraction-y-anticorruption/README.md), [SE-P26-C003](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c003-gof-estructurales-adapter-decorator-facade-proxy-y-composite/README.md), [SE-P25-C001](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c001-cohesion-acoplamiento-y-encapsulacion/README.md), [SE-P25-C004](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c004-patrones-creacionales-estructurales-y-conductuales/README.md), [SE-P28-C005](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Facade](./facade.md) · [Facilitación →](./facilitacion.md)
