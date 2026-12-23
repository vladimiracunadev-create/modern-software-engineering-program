# Abanico de uniones

[↑ Glosario](../../README.md) · [← Abandono y límites](./abandono-y-limites.md) · [ABI →](./abi.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 30](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/README.md)

## Definición

Error por unir tablas de distinto grano y sumar el lado «uno».

Definición de trabajo de [SE-P30-C003 — Modelado analítico: hechos, dimensiones y granularidad](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c003-modelado-analitico-hechos-dimensiones-y-granularidad/README.md).

## Por qué importa

En [SE-P30-C003 — Modelado analítico: hechos, dimensiones y granularidad](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c003-modelado-analitico-hechos-dimensiones-y-granularidad/README.md), el tema «Abanico de uniones» importa porque suma un atributo de nivel superior varias veces.

## Cómo funciona

[SE-P30-C003 — Modelado analítico: hechos, dimensiones y granularidad](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c003-modelado-analitico-hechos-dimensiones-y-granularidad/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: consulta la clase para el mecanismo completo.

## Ejemplo

Ejemplo de [SE-P30-C003 — Modelado analítico: hechos, dimensiones y granularidad](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c003-modelado-analitico-hechos-dimensiones-y-granularidad/README.md) (sección «Ejemplo mínimo»):

El abanico de uniones en diez líneas:

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P30-C003 — Modelado analítico: hechos, dimensiones y granularidad](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c003-modelado-analitico-hechos-dimensiones-y-granularidad/README.md)) son: Los 20 000 pedidos, las 132 mudanzas y las líneas por pedido son construcciones del autor; el vault es mínimo y no incluye la capa de negocio ni cargas paralelas. No se midió ningún almacén, ninguna herramienta de modelado ni el costo de mantener un vault real. El siguiente paso, `SE-P30-C004`, construye estas tablas con transformaciones idempotentes y cubre los reprocesos.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C001](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c001-modelado-conceptual-logico-y-fisico/README.md), [SE-P29-C004](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c004-restricciones-invariantes-y-consistencia/README.md), [SE-P30-C001](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c001-del-dato-operacional-al-analitico/README.md), [SE-P30-C002](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c002-ingesta-batch-y-streaming/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Clave sustituta](../c/clave-sustituta.md), [Dimensión](../d/dimension.md), [Dimensión de cambio lento](../d/dimension-de-cambio-lento.md), [Granularidad](../g/granularidad.md), [Hecho](../h/hecho.md), [Hub, enlace y satélite](../h/hub-enlace-y-satelite.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P30-C003 — Modelado analítico: hechos, dimensiones y granularidad](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c003-modelado-analitico-hechos-dimensiones-y-granularidad/README.md) — [Parte 30](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/README.md), Ingeniería de datos y plataformas de datos.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Abandono y límites](./abandono-y-limites.md) · [ABI →](./abi.md)
