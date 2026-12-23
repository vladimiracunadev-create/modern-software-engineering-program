# Tabla hash

[↑ Glosario](../../README.md) · [← Tabla de diferencias](./tabla-de-diferencias.md) · [Tablas de decisión →](./tablas-de-decision.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

Estructura que permite sondear una clave en un número casi constante de operaciones.

Definición de trabajo de [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md).

## Por qué importa

La clase donde se define, [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md), existe con este propósito: la clase existe para que dejes de optimizar consultas «añadiendo un índice y mirando si va más rápido» y puedas leer el plan que eligió el motor, explicar por qué lo eligió, predecir cuándo una forma de escribir el predicado lo inutiliza y comprobar el efecto con un recuento y no con una impresión.

## Cómo funciona

Según [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md):

Unir dos tablas puede hacerse de tres maneras básicas. Con bucles anidados, por cada fila de una tabla se recorre la otra entera: 100 estudiantes del grupo G7 contra 50 000 entregas son 5 000 000 de comparaciones. Con un índice sobre la columna de la tabla grande, cada estudiante localiza sus entregas por búsqueda binaria: 2 587 comparaciones. Con una tabla hash sobre el lado pequeño, se lee la tabla grande una vez y se sondea: 50 100 operaciones. Los tres devolvieron 987 coincidencias. En SQLite, la misma unión sin índice sobre `entregas.estudiante_id` dio el plan `SCAN g | SEARCH e USING INTEGER PRIMARY KEY (rowid=?)` y 251 001 pasos: el optimizador recorrió las 50 000 entregas y buscó cada estudiante por su clave, filtrando el grupo después.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md):

La plataforma mantiene una lista de diez consultas del panel con su plan esperado (`SEARCH` en las cuatro que filtran por estudiante, curso o estado raro) y su recuento de pasos con un conjunto de datos fijo. Una prueba las ejecuta con `EXPLAIN QUERY PLAN` y falla si una cambia de `SEARCH` a `SCAN` o si los pasos se multiplican por diez. El listado paginado usa la clave `(estado, id)`; el filtro por estado mayoritario se acepta como recorrido y queda anotado que el índice no ayuda.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md)) son:

- **Existe el índice y la consulta lo ignora** — causa: función o conversión sobre la columna. Corrección: reescribir el predicado como comparación directa o rango.
- **`ANALYZE` no cambia el plan** — causa: la estadística es una media y el problema es el sesgo. Corrección: comprobar la distribución y decidir el plan para el valor mayoritario.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- La tabla hash cuesta lo que cuesta leer la tabla grande una vez; sin índice y con dos tablas grandes sería la mejor de las dos. ([SE-P29-C012](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C005](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c005-consultas-indices-y-patrones-de-acceso/README.md), [SE-P29-C011](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Estructura](../e/estructura.md), [Operación](../o/operacion.md), [Búsqueda](../b/busqueda.md), [Cardinalidad](../c/cardinalidad.md), [Desplazamiento](../d/desplazamiento.md), [Estadística de índice](../e/estadistica-de-indice.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

**También se usa en** (7 clases más lo mencionan; las que más):

[SE-P07-C003](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c003-tablas-hash-mapas-y-conjuntos/README.md), [SE-P07-C002](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c002-pilas-colas-deques-y-prioridades/README.md), [SE-P07-C004](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c004-arboles-tries-y-estructuras-jerarquicas/README.md), [SE-P05-C006](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md), [SE-P07-C009](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c009-indices-probabilisticas-y-estructuras-persistentes/README.md), [SE-P23-C003](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c003-ebpf-observabilidad-red-y-seguridad-en-el-kernel/README.md), [SE-P31-C003](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c003-brokers-colas-topics-y-logs-distribuidos/README.md).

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

[↑ Glosario](../../README.md) · [← Tabla de diferencias](./tabla-de-diferencias.md) · [Tablas de decisión →](./tablas-de-decision.md)
