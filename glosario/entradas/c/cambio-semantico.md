# Cambio semántico

[↑ Glosario](../../README.md) · [← Cambio ruidoso](./cambio-ruidoso.md) · [Cambio silencioso →](./cambio-silencioso.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 30](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/README.md)

## Definición

Cambia el significado y conserva el esquema.

Definición de trabajo de [SE-P30-C006 — Contratos de datos y evolución de esquemas](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c006-contratos-de-datos-y-evolucion-de-esquemas/README.md).

## Por qué importa

En [SE-P30-C006 — Contratos de datos y evolución de esquemas](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c006-contratos-de-datos-y-evolucion-de-esquemas/README.md), el tema «Cambios semánticos» importa porque pasan el verificador y rompen resultados.

## Cómo funciona

[SE-P30-C006 — Contratos de datos y evolución de esquemas](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c006-contratos-de-datos-y-evolucion-de-esquemas/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: consulta la clase para el mecanismo completo.

## Ejemplo

Ejemplo de [SE-P30-C006 — Contratos de datos y evolución de esquemas](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c006-contratos-de-datos-y-evolucion-de-esquemas/README.md) (sección «Caso conductor»):

*Avisos* publica contratos con verificador de compatibilidad, pruebas de consumidor y registro de cambios semánticos. `SE-P30-C007` construye el mapa de quién consume qué campo, que es lo que permite saber cuándo contraer.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P30-C006 — Contratos de datos y evolución de esquemas](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c006-contratos-de-datos-y-evolucion-de-esquemas/README.md)) son: Los esquemas, las reglas de promoción y los registros son construcciones del autor; el verificador es una simplificación y no cubre tipos anidados, enumeraciones ni uniones. No se ejecutó ningún registro de esquemas ni se midió el costo de un cambio incompatible en una organización. El siguiente paso, `SE-P30-C007`, construye el linaje y el catálogo que dicen quién consume cada campo.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C006](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c006-migraciones-compatibles-y-evolucion-de-esquema/README.md), [SE-P30-C005](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c005-calidad-y-observabilidad-de-datos/README.md), [SE-P31-C008](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c008-compatibilidad-de-esquemas-y-registros/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Esquema](../e/esquema.md), [Compatibilidad hacia adelante](./compatibilidad-hacia-adelante.md), [Compatibilidad hacia atrás](./compatibilidad-hacia-atras.md), [Contrato de datos](./contrato-de-datos.md), [Expandir, migrar y contraer](../e/expandir-migrar-y-contraer.md), [Expandir y contraer](../e/expandir-y-contraer.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P30-C006 — Contratos de datos y evolución de esquemas](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c006-contratos-de-datos-y-evolucion-de-esquemas/README.md) — [Parte 30](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/README.md), Ingeniería de datos y plataformas de datos.

**También se usa en** (6 clases más lo mencionan; las que más):

[SE-P30-C012](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c012-proyecto-plataforma-de-datos-minima-gobernada/README.md), [SE-P09-C008](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c008-generacion-de-codigo-y-metaprogramacion/README.md), [SE-P10-C012](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c012-proyecto-product-brief-respaldado-por-evidencia/README.md), [SE-P28-C007](../../../classes/part-28-estilos-arquitectonicos/se-p28-c007-data-mesh-y-propiedad-de-los-datos/README.md), [SE-P30-C005](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c005-calidad-y-observabilidad-de-datos/README.md), [SE-P50-C002](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c002-datos-de-entrenamiento-etiquetas-y-feature-stores/README.md).

## Sinónimos y traducción

**Sinónimos, siglas y variantes que usa el programa:** «Cambios semánticos».

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Cambio ruidoso](./cambio-ruidoso.md) · [Cambio silencioso →](./cambio-silencioso.md)
