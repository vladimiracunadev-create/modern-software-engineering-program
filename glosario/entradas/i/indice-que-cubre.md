# Índice que cubre

[↑ Glosario](../../README.md) · [← Índice invertido](./indice-invertido.md) · [Índice secundario →](./indice-secundario.md)

> **Tipo:** métrica · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

Índice que contiene todas las columnas que pide la consulta.

Definición de trabajo de [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md).

## Por qué importa

En [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md), el tema «Índice que cubre» importa porque evita ir a la tabla por cada entrada del índice.

## Cómo funciona

Según [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md), en la sección «Índice que cubre»:

Un índice normal guarda la columna indexada y la clave de la fila; para devolver otras columnas hay que ir a la tabla una vez por fila. Un índice que contiene también las columnas que pide la consulta la resuelve sin tocar la tabla, y el plan lo dice con `COVERING INDEX`. En el experimento, `SELECT estudiante_id, nota FROM entregas WHERE curso = 'MAT120'` (210 filas) usó 1 269 pasos con un índice solo sobre `curso` y 1 059 con un índice sobre `(curso, estudiante_id, nota)`: un 17 % menos en una base que cabe en memoria. El motivo de que valga la pena es el acceso a la tabla que se evita, que en una base mayor que la memoria son lecturas de páginas dispersas.

## Ejemplo

Caso medido en la sección «Índice que cubre» de [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md):

Un índice normal guarda la columna indexada y la clave de la fila; para devolver otras columnas hay que ir a la tabla una vez por fila. Un índice que contiene también las columnas que pide la consulta la resuelve sin tocar la tabla, y el plan lo dice con `COVERING INDEX`. En el experimento, `SELECT estudiante_id, nota FROM entregas WHERE curso = 'MAT120'` (210 filas) usó 1 269 pasos con un índice solo sobre `curso` y 1 059 con un índice sobre `(curso, estudiante_id, nota)`: un 17 % menos en una base que cabe en memoria.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md)) son:

- **Existe el índice y la consulta lo ignora** — causa: función o conversión sobre la columna. Corrección: reescribir el predicado como comparación directa o rango.
- **`ANALYZE` no cambia el plan** — causa: la estadística es una media y el problema es el sesgo. Corrección: comprobar la distribución y decidir el plan para el valor mayoritario.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- El costo es que el índice es más ancho, ocupa más y cada inserción lo actualiza, como midió `SE-P29-C005`; un índice que cubre se justifica por una consulta frecuente y de pocas columnas, no por un afán general. ([SE-P29-C012](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C005](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c005-consultas-indices-y-patrones-de-acceso/README.md), [SE-P29-C011](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Índice](./indice.md), [Búsqueda](../b/busqueda.md), [Cardinalidad](../c/cardinalidad.md), [Desplazamiento](../d/desplazamiento.md), [Estadística de índice](../e/estadistica-de-indice.md), [Optimizador](../o/optimizador.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P30-C001](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c001-del-dato-operacional-al-analitico/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [SQLite: EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html) — cómo leer el plan; autoridad: proyecto SQLite.
- [SQLite: planificador de consultas](https://www.sqlite.org/queryplanner.html) — búsquedas por índice e índices que cubren; autoridad: proyecto SQLite.
- [SQLite: optimizador de consultas](https://www.sqlite.org/optoverview.html) — cuándo una condición usa un índice, `LIKE` y orden de las uniones; autoridad: proyecto SQLite.
- [SQLite: ANALYZE](https://www.sqlite.org/lang_analyze.html) — estadísticas por índice (`sqlite_stat1`) y STAT4; autoridad: proyecto SQLite.
- [SQLite: valores de fila](https://www.sqlite.org/rowvalue.html) — comparaciones de varias columnas; autoridad: proyecto SQLite.

---

[↑ Glosario](../../README.md) · [← Índice invertido](./indice-invertido.md) · [Índice secundario →](./indice-secundario.md)
