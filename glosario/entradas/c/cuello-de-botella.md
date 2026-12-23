# Cuello de botella

[↑ Glosario](../../README.md) · [← Cubrimiento de pares](./cubrimiento-de-pares.md) · [Cuórum →](./cuorum.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md)

## Definición

Restricción dominante del resultado.

Definición de trabajo de [SE-P01-C010 — Rendimiento, consumo energético y límites físicos](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c010-rendimiento-consumo-energetico-y-limites-fisicos/README.md).

## Por qué importa

En [SE-P01-C010 — Rendimiento, consumo energético y límites físicos](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c010-rendimiento-consumo-energetico-y-limites-fisicos/README.md), el tema «Cuello de botella» importa porque limita mejora del sistema completo

## Cómo funciona

[SE-P01-C010 — Rendimiento, consumo energético y límites físicos](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c010-rendimiento-consumo-energetico-y-limites-fisicos/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: consulta la clase para el mecanismo completo.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P01-C010 — Rendimiento, consumo energético y límites físicos](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c010-rendimiento-consumo-energetico-y-limites-fisicos/README.md):

Comprimir reduce red y aumenta CPU. En red lenta puede mejorar latencia y energía total; en dispositivo limitado puede empeorar. Se mide el sistema bajo su unidad funcional.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P01-C010 — Rendimiento, consumo energético y límites físicos](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c010-rendimiento-consumo-energetico-y-limites-fisicos/README.md)) son:

- **una corrida decide** — causa: variación ignorada. Corrección: repite, alterna y reporta distribución.
- **versión rápida procesa menos** — causa: trabajo útil no verificado. Corrección: compara salida/invariantes antes del tiempo.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P01-C010 — Rendimiento, consumo energético y límites físicos](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c010-rendimiento-consumo-energetico-y-limites-fisicos/README.md)) son: No mide energía física ni simula producción. `SE-P01-C011` integra todas las observaciones en un taller vertical.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P00-C006](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c006-evidencia-incertidumbre-y-pensamiento-critico-en-ingenieria/README.md), [SE-P01-C006](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c006-memoria-caches-almacenamiento-y-jerarquias/README.md), [SE-P01-C009](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c009-runtimes-maquinas-virtuales-y-recoleccion-de-basura/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Restricciones](../r/restricciones.md), [Resultado](../r/resultado.md), [Benchmark](../b/benchmark.md), [Latencia](../l/latencia.md), [Potencia](../p/potencia.md), [Throughput](../t/throughput.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P01-C010 — Rendimiento, consumo energético y límites físicos](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c010-rendimiento-consumo-energetico-y-limites-fisicos/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.

**También se usa en** (24 clases más lo mencionan; las que más):

[SE-P28-C007](../../../classes/part-28-estilos-arquitectonicos/se-p28-c007-data-mesh-y-propiedad-de-los-datos/README.md), [SE-P00-C002](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c002-historia-de-la-crisis-del-software-a-la-ingenieria-continua/README.md), [SE-P08-C003](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c003-profilers-de-cpu-memoria-i-o-y-red/README.md), [SE-P25-C005](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c005-patrones-funcionales-reactivos-y-concurrentes/README.md), [SE-P44-C001](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c001-liderazgo-tecnico-sin-autoridad-formal/README.md), [SE-P46-C003](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c003-contexto-archivos-memoria-y-recuperacion/README.md), [SE-P48-C008](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c008-multiagente-y-coordinacion-dentro-del-harness/README.md), [SE-P51-C001](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md).

**Aparece en los casos de estudio:** [HealthCare.gov](../../../casos/fallo/healthcare-gov.md), [Incidente de base de datos de GitLab](../../../casos/fallo/gitlab-2017.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Cubrimiento de pares](./cubrimiento-de-pares.md) · [Cuórum →](./cuorum.md)
