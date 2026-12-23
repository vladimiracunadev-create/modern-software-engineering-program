# Monolito modular

[↑ Glosario](../../README.md) · [← Monolito distribuido](./monolito-distribuido.md) · [Montaje →](./montaje.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 27](../../../classes/part-27-arquitectura-de-software-y-dominio/README.md)

## Definición

Un **monolito modular** es un monolito (una sola unidad de despliegue) con fronteras entre módulos que se verifican, de modo que cada módulo expone una API pública y oculta sus detalles ([SE-P27-C003](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c003-monolito-modular-monolith-y-servicios/README.md)). Es la alternativa intermedia entre un monolito sin estructura interna y una arquitectura de servicios distribuidos.

## Por qué importa

La elección suele plantearse como monolito contra microservicios. El monolito modular propone obtener los beneficios de la modularidad (cambios locales, equipos con áreas claras) sin pagar de inmediato el costo de la distribución (red, consistencia entre servicios, despliegues múltiples). La decisión que cambia es cuándo separar: se empieza con fronteras comprobadas y se separa solo el módulo que lo justifique.

## Cómo funciona

[SE-P27-C003](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c003-monolito-modular-monolith-y-servicios/README.md) define tres rasgos:

1. **Una única unidad de despliegue**: sigue siendo un solo proceso.
2. **Fronteras impuestas entre módulos**: cada módulo expone una API pública y oculta sus detalles.
3. **Una regla comprobable que prohíbe importar lo demás**: un comprobador de importaciones que falla si un módulo usa lo interno de otro.

Sigue el criterio de Parnas: ocultar la decisión que puede cambiar. Conserva las transacciones locales y las pruebas rápidas, y deja abierta la puerta a separar un módulo más adelante, porque la frontera ya existe y se comprueba. Su riesgo es que la regla se erosione si nadie la verifica; por eso el comprobador es parte de la arquitectura y no un añadido.

La clase conecta los síntomas con la causa. Un cambio pequeño que exige probar todo el sistema señala un monolito sin fronteras internas; la corrección es imponer API públicas y un comprobador de importaciones. Y si la latencia sube al separar un módulo, es que la frontera cruza muchas llamadas por operación: se mide la cantidad de llamadas por operación y se funden o se engruesa la API.

## Ejemplo

Una plataforma organiza el código en módulos de Entregas, Calificaciones y Avisos, cada uno con un paquete público y un interior prohibido para los demás. Una regla en la integración continua falla si Avisos importa algo interno de Calificaciones. Meses después, Avisos requiere escalar aparte: su frontera ya está definida y se extrae a un servicio sin reescribir. Ejemplo ilustrativo de [SE-P27-C003](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c003-monolito-modular-monolith-y-servicios/README.md).

## Errores y confusiones comunes

- **Un cambio pequeño exige probar todo el sistema**: monolito sin fronteras internas; se corrige imponiendo API públicas y un comprobador de importaciones.
- **La latencia sube al separar un módulo**: la frontera cruza muchas llamadas por operación; se mide y se funde o engruesa la API.
- **Fronteras solo en el organigrama o el diagrama**: sin comprobador, se erosionan.
- **Creerlo un paso obligatorio hacia microservicios**: puede ser el destino.

## Límites y cuándo no aplica

No resuelve los casos que piden despliegue o escalado independiente desde el inicio, ni aislamiento de fallos entre módulos (un defecto en un módulo puede tumbar el proceso entero). Y su valor depende de mantener el comprobador: sin verificación continua, vuelve a ser un monolito sin estructura. Para sistemas muy pequeños, la modularidad formal puede costar más que lo que ahorra.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P27-C002](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c002-vistas-logica-runtime-datos-y-despliegue/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Frontera](../f/frontera.md), [Módulo](./modulo.md), [Monolito](./monolito.md), [ADR](../a/adr.md), [Análisis de sensibilidad](../a/analisis-de-sensibilidad.md), [Criterio excluyente](../c/criterio-excluyente.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P27-C003 — Monolito, modular monolith y servicios](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c003-monolito-modular-monolith-y-servicios/README.md) — [Parte 27](../../../classes/part-27-arquitectura-de-software-y-dominio/README.md), Arquitectura de software y dominio.
- [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md) — [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md), Arquitectura empresarial y de soluciones.

**También se usa en** (12 clases más lo mencionan; las que más):

[SE-P28-C011](../../../classes/part-28-estilos-arquitectonicos/se-p28-c011-taller-seleccionar-un-estilo-con-escenarios-de-calidad/README.md), [SE-P28-C001](../../../classes/part-28-estilos-arquitectonicos/se-p28-c001-estilos-como-respuestas-a-fuerzas-de-calidad/README.md), [SE-P27-C009](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c009-trade-offs-adr-y-evaluacion-de-alternativas/README.md), [SE-P27-C012](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c012-proyecto-arquitectura-defendible-y-verificable/README.md), [SE-P27-C002](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c002-vistas-logica-runtime-datos-y-despliegue/README.md), [SE-P27-C004](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c004-capas-hexagonal-clean-y-ports-and-adapters/README.md), [SE-P28-C004](../../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md), [SE-P28-C012](../../../classes/part-28-estilos-arquitectonicos/se-p28-c012-proyecto-decision-arquitectonica-defendida-con-adr/README.md).

**Aparece en los casos de estudio:** [Uber](../../../casos/exito/uber.md), [Shopify](../../../casos/exito/shopify.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Fowler, «MonolithFirst»](https://martinfowler.com/bliki/MonolithFirst.html) — empezar por un monolito modular; autoridad: Martin Fowler.
- [Fowler y Lewis, «Microservices»](https://martinfowler.com/articles/microservices.html) — características, ventajas y costes de los servicios; autoridad: Martin Fowler y James Lewis.
- [Parnas, «On the criteria to be used in decomposing systems into modules» (CACM, 1972)](https://doi.org/10.1145/361598.361623) — ocultación de información como criterio de descomposición; autoridad: Communications of the ACM.
- [García-Molina y Salem, «Sagas» (SIGMOD, 1987)](https://doi.org/10.1145/38713.38742) — transacciones largas con compensación; autoridad: ACM SIGMOD.
- [Microsoft Learn, patrón Saga](https://learn.microsoft.com/en-us/azure/architecture/patterns/saga) — coordinación de transacciones distribuidas con compensaciones; autoridad: Microsoft.

---

[↑ Glosario](../../README.md) · [← Monolito distribuido](./monolito-distribuido.md) · [Montaje →](./montaje.md)
