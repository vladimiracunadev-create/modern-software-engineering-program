# Plan de ejecución

[↑ Glosario](../../README.md) · [← Plan adaptativo](./plan-adaptativo.md) · [Plan de salida →](./plan-de-salida.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

El **plan de ejecución** es la secuencia de operaciones que el motor de base de datos elige para resolver una consulta ([SE-P29-C005](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c005-consultas-indices-y-patrones-de-acceso/README.md)): recorrer toda la tabla, buscar con un índice, ordenar aparte, usar un índice como cobertura. No es lo que el programador escribe en SQL, sino lo que el motor decide hacer con ello.

## Por qué importa

SQL declara qué se quiere, no cómo obtenerlo. Por eso una consulta correcta puede ser rápida o lenta según el plan que el motor elija, y el programador no lo ve salvo que lo pida. La decisión que cambia es cómo se justifica un índice o una reescritura: mirando el plan, no confiando en que «debería ayudar».

## Cómo funciona

[SE-P29-C005](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c005-consultas-indices-y-patrones-de-acceso/README.md) enumera las decisiones que el plan refleja: `SCAN` (recorrer toda la tabla), `SEARCH ... USING INDEX` (buscar con un índice), ordenar aparte, usar un índice como cobertura (la consulta se responde solo con el índice). Se lee con `EXPLAIN QUERY PLAN` en SQLite y con `EXPLAIN` en PostgreSQL.

La regla central de la clase: **mirar el plan antes de creer en un índice y después de crearlo**. El motor puede decidir no usarlo, usarlo de forma parcial o elegir otro. Y el plan no es estable: cambia con las estadísticas, el volumen y la forma de los parámetros. La clase da los motivos por los que un índice recién creado puede no mejorar la consulta: la condición es poco selectiva (casi todas las filas cumplen), o la forma de la consulta no coincide con el prefijo del índice compuesto.

El plan también sirve para detectar problemas de patrón, como el N+1, y para contar el costo de los índices: cada uno acelera lecturas pero encarece escrituras, de modo que acumular índices sin una consulta que los justifique vuelve lentas las escrituras con el tiempo; se corrige con un catálogo de patrones y revisión periódica.

## Ejemplo

Se crea un índice sobre `estado` en una tabla de entregas donde el 95 % de las filas tienen el mismo estado. `EXPLAIN QUERY PLAN` muestra que el motor sigue haciendo un `SCAN`, porque usar el índice no compensa con una condición tan poco selectiva. Con un índice compuesto que coincide con el filtro y el orden de la consulta, el plan pasa a `SEARCH ... USING INDEX`. Caso en la línea de [SE-P29-C005](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c005-consultas-indices-y-patrones-de-acceso/README.md).

## Errores y confusiones comunes

- **Se crea un índice y la consulta no mejora**: condición poco selectiva o forma que no coincide con el prefijo; se corrige mirando el plan y la selectividad antes y después.
- **Las escrituras se vuelven lentas con el tiempo**: índices acumulados sin consulta que los justifiquen.
- **Dar por hecho que el plan es estable**: cambia con las estadísticas y el volumen.
- **Optimizar sin mirar el plan**.

## Límites y cuándo no aplica

[SE-P29-C005](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c005-consultas-indices-y-patrones-de-acceso/README.md) precisa que sus experimentos usan datos sintéticos, no miden tiempo de reloj ni usan otro motor: los recorridos y las decisiones del planificador son de SQLite 3.45 tras `ANALYZE` y pueden cambiar con otra versión o sin estadísticas. Cada motor tiene su propio planificador y su propia notación. El plan dice qué hace el motor, no cuánto tarda en tu hardware: para eso hace falta medir.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C002](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c002-rest-y-semantica-de-recursos/README.md), [SE-P20-C003](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c003-rpc-graphql-y-seleccion-de-interfaz/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Búsqueda](../b/busqueda.md), [Índice](../i/indice.md), [Motor](../m/motor.md), [Operación](../o/operacion.md), [Cursor](../c/cursor.md), [Desempate](../d/desempate.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C012 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.
- [SE-P29-C005 — Consultas, índices y patrones de acceso](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c005-consultas-indices-y-patrones-de-acceso/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.
- [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

**También se usa en** (2 clases más lo mencionan; las que más):

[SE-P23-C002](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c002-webassembly-en-servidor-y-borde-component-model/README.md), [SE-P29-C015](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c015-taller-corregir-una-migracion-peligrosa/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [SQLite: planificador de consultas](https://www.sqlite.org/queryplanner.html) — índices y planes; autoridad: documentación oficial de SQLite.
- [SQLite: EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html) — lectura de un plan; autoridad: documentación oficial de SQLite.
- [SQLite: optimizador](https://www.sqlite.org/optoverview.html) — uso de índices y recorrido por saltos; autoridad: documentación oficial de SQLite.
- [SQLite: ANALYZE](https://www.sqlite.org/lang_analyze.html) — estadísticas del planificador; autoridad: documentación oficial de SQLite.
- [PostgreSQL: índices de varias columnas](https://www.postgresql.org/docs/current/indexes-multicolumn.html) — orden de columnas; autoridad: documentación oficial de PostgreSQL.

---

[↑ Glosario](../../README.md) · [← Plan adaptativo](./plan-adaptativo.md) · [Plan de salida →](./plan-de-salida.md)
