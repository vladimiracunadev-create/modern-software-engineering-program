# Ventana de reproceso

[↑ Glosario](../../README.md) · [← Ventana de gracia](./ventana-de-gracia.md) · [Ventana de retención →](./ventana-de-retencion.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 30](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/README.md)

## Definición

Número de días anteriores que se vuelven a calcular en cada ejecución.

Definición de trabajo de [SE-P30-C004 — Transformación y orquestación idempotente con backfills](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c004-transformacion-y-orquestacion-idempotente-con-backfills/README.md).

## Por qué importa

En [SE-P30-C004 — Transformación y orquestación idempotente con backfills](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c004-transformacion-y-orquestacion-idempotente-con-backfills/README.md), el tema «Datos tardíos» importa porque la ventana de reproceso los recoge a un costo.

## Cómo funciona

[SE-P30-C004 — Transformación y orquestación idempotente con backfills](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c004-transformacion-y-orquestacion-idempotente-con-backfills/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: consulta la clase para el mecanismo completo.

## Ejemplo

Caso medido en la sección «Datos tardíos y la ventana de reproceso» de [SE-P30-C004 — Transformación y orquestación idempotente con backfills](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c004-transformacion-y-orquestacion-idempotente-con-backfills/README.md):

Una carga incremental diaria que mira solo la partición de ayer no ve las filas que llegan dos días tarde. La solución más simple es reprocesar una ventana de N días en cada ejecución. En el laboratorio, con 10 % de filas que llegan 1 a 5 días tarde sobre 6 000 filas: con ventana de 0 días se pierden 619 filas tardías; con 1 día, 349; con 2, 226; con 3, 118; con 6, 0. El costo sube lineal (100 filas reprocesadas con ventana 0, 700 con ventana 6), el beneficio decrece.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P30-C004 — Transformación y orquestación idempotente con backfills](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c004-transformacion-y-orquestacion-idempotente-con-backfills/README.md)) son: Las particiones, el fallo y los retrasos son construcciones del autor; no se ejecutó ningún orquestador ni se midió una carga con millones de filas, y el tiempo de reemplazar una partición grande no se midió. El resultado «reemplazar y fusionar son idempotentes» vale con transacción o con una clave bien definida, y se comprobó solo para esos casos.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C003](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c003-transacciones-aislamiento-y-concurrencia/README.md), [SE-P30-C001](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c001-del-dato-operacional-al-analitico/README.md), [SE-P30-C003](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c003-modelado-analitico-hechos-dimensiones-y-granularidad/README.md), [SE-P31-C005](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c005-outbox-inbox-sagas-y-compensacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Backfill](../b/backfill.md), [Dato tardío](../d/dato-tardio.md), [Determinismo](../d/determinismo.md), [Fusión por clave](../f/fusion-por-clave.md), [Idempotencia](../i/idempotencia.md), [Orden topológico](../o/orden-topologico.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P30-C004 — Transformación y orquestación idempotente con backfills](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c004-transformacion-y-orquestacion-idempotente-con-backfills/README.md) — [Parte 30](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/README.md), Ingeniería de datos y plataformas de datos.

**También se usa en** (2 clases más lo mencionan; las que más):

[SE-P30-C010](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c010-costos-y-operacion-de-plataformas-de-datos/README.md), [SE-P30-C011](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c011-taller-reparar-un-pipeline-defectuoso/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Ventana de gracia](./ventana-de-gracia.md) · [Ventana de retención →](./ventana-de-retencion.md)
