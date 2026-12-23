# Optimizador

[↑ Glosario](../../README.md) · [← Optimismo de la selección](./optimismo-de-la-seleccion.md) · [Óptimo →](./optimo.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

Parte del motor que elige el plan comparando costos estimados.

Definición de trabajo de [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md).

## Por qué importa

La clase donde se define, [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md), existe con este propósito: la clase existe para que dejes de optimizar consultas «añadiendo un índice y mirando si va más rápido» y puedas leer el plan que eligió el motor, explicar por qué lo eligió, predecir cuándo una forma de escribir el predicado lo inutiliza y comprobar el efecto con un recuento y no con una impresión.

## Cómo funciona

Según [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md):

Un plan es la secuencia de accesos que el motor decide para contestar una consulta: qué tablas recorre, en qué orden, y para cada una si la recorre entera (`SCAN`) o entra por un índice (`SEARCH ... USING INDEX`). El optimizador lo elige comparando costos estimados de las alternativas con la información que tiene: los índices disponibles, el tamaño de las tablas y, si se calcularon, las estadísticas. La razón de leer el plan es que el texto SQL no dice nada de esto: dos consultas con el mismo resultado pueden tener planes que difieren en casi cuatro órdenes de magnitud, como se ve enseguida. El límite es que el plan es una decisión con estimaciones, no una medida: solo ejecutar la consulta y contar dice cuánto costó realmente.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md):

La plataforma mantiene una lista de diez consultas del panel con su plan esperado (`SEARCH` en las cuatro que filtran por estudiante, curso o estado raro) y su recuento de pasos con un conjunto de datos fijo. Una prueba las ejecuta con `EXPLAIN QUERY PLAN` y falla si una cambia de `SEARCH` a `SCAN` o si los pasos se multiplican por diez. El listado paginado usa la clave `(estado, id)`; el filtro por estado mayoritario se acepta como recorrido y queda anotado que el índice no ayuda.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md)) son:

- **Existe el índice y la consulta lo ignora** — causa: función o conversión sobre la columna. Corrección: reescribir el predicado como comparación directa o rango.
- **`ANALYZE` no cambia el plan** — causa: la estadística es una media y el problema es el sesgo. Corrección: comprobar la distribución y decidir el plan para el valor mayoritario.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- El caso de `LIKE` merece una nota: la documentación del optimizador de SQLite explica que `LIKE` solo puede usar un índice cuando se cumplen condiciones de intercalación y de configuración que aquí no se cumplían; que el rango sí lo use es la salida práctica. ([SE-P29-C012](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C005](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c005-consultas-indices-y-patrones-de-acceso/README.md), [SE-P29-C011](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Costo](../c/costo.md), [Motor](../m/motor.md), [Plan](../p/plan.md), [Búsqueda](../b/busqueda.md), [Cardinalidad](../c/cardinalidad.md), [Desplazamiento](../d/desplazamiento.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

**También se usa en** (8 clases más lo mencionan; las que más):

[SE-P11-C007](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c007-north-star-guardrails-y-metricas-contrarias/README.md), [SE-P46-C005](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c005-prototipado-scaffolding-y-exploracion-de-alternativas/README.md), [SE-P49-C003](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c003-orquestador-trabajadores-y-evaluador-optimizador/README.md), [SE-P50-C005](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c005-ajuste-fino-adaptacion-y-costo/README.md), [SE-P49-C002](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c002-encadenado-enrutamiento-y-paralelizacion/README.md), [SE-P29-C005](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c005-consultas-indices-y-patrones-de-acceso/README.md), [SE-P30-C008](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c008-warehouse-lake-lakehouse-y-formatos-columnares/README.md), [SE-P49-C004](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c004-react-plan-and-execute-y-reflexion/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [SQLite: optimizador de consultas](https://www.sqlite.org/optoverview.html) — cuándo una condición usa un índice, `LIKE` y orden de las uniones; autoridad: proyecto SQLite.
- [SQLite: EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html) — cómo leer el plan; autoridad: proyecto SQLite.
- [SQLite: planificador de consultas](https://www.sqlite.org/queryplanner.html) — búsquedas por índice e índices que cubren; autoridad: proyecto SQLite.
- [SQLite: ANALYZE](https://www.sqlite.org/lang_analyze.html) — estadísticas por índice (`sqlite_stat1`) y STAT4; autoridad: proyecto SQLite.
- [SQLite: valores de fila](https://www.sqlite.org/rowvalue.html) — comparaciones de varias columnas; autoridad: proyecto SQLite.

---

[↑ Glosario](../../README.md) · [← Optimismo de la selección](./optimismo-de-la-seleccion.md) · [Óptimo →](./optimo.md)
