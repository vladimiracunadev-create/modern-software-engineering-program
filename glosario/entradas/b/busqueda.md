# Búsqueda

[↑ Glosario](../../README.md) · [← Business Architect](./business-architect.md) · [Búsqueda lineal y binaria →](./busqueda-lineal-y-binaria.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

Acceso que entra al índice por un valor o un rango.

Definición de trabajo de [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md).

## Por qué importa

En [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md), el tema «Predicados que anulan el índice» importa porque una función sobre la columna convierte una búsqueda en un recorrido completo.

## Cómo funciona

Según [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md):

Un plan es la secuencia de accesos que el motor decide para contestar una consulta: qué tablas recorre, en qué orden, y para cada una si la recorre entera (`SCAN`) o entra por un índice (`SEARCH ... USING INDEX`). El optimizador lo elige comparando costos estimados de las alternativas con la información que tiene: los índices disponibles, el tamaño de las tablas y, si se calcularon, las estadísticas. La razón de leer el plan es que el texto SQL no dice nada de esto: dos consultas con el mismo resultado pueden tener planes que difieren en casi cuatro órdenes de magnitud, como se ve enseguida. El límite es que el plan es una decisión con estimaciones, no una medida: solo ejecutar la consulta y contar dice cuánto costó realmente.

Según [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md):

La plataforma mantiene una lista de diez consultas del panel con su plan esperado (`SEARCH` en las cuatro que filtran por estudiante, curso o estado raro) y su recuento de pasos con un conjunto de datos fijo. Una prueba las ejecuta con `EXPLAIN QUERY PLAN` y falla si una cambia de `SEARCH` a `SCAN` o si los pasos se multiplican por diez. El listado paginado usa la clave `(estado, id)`; el filtro por estado mayoritario se acepta como recorrido y queda anotado que el índice no ayuda. Cada índice nuevo se justifica con una consulta del panel y con el costo de escritura medido en `SE-P29-C005`.

## Ejemplo

Ejemplo de [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md) (sección «Ejemplo mínimo»):

Resultado: `est = 7 -> SEARCH e USING COVERING INDEX ix (est=?)` y `est + 0 = 7 -> SCAN e USING COVERING INDEX ix`. Las dos devuelven 50 filas; la primera baja al valor y la segunda evalúa `est + 0` en las 5 000 entradas.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md)) son:

- **Existe el índice y la consulta lo ignora** — causa: función o conversión sobre la columna. Corrección: reescribir el predicado como comparación directa o rango.
- **`ANALYZE` no cambia el plan** — causa: la estadística es una media y el problema es el sesgo. Corrección: comprobar la distribución y decidir el plan para el valor mayoritario.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Las barras de 200 000 pasos son recorridos completos del índice (cuatro pasos por entrada de 50 000); la del rango es una búsqueda que recorre solo las 10 003 entradas de esas áreas. ([SE-P29-C012](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md))
- **Causa:** el valor es mayoritario y el índice obliga a una búsqueda por fila; las estadísticas no distinguen la frecuencia del valor. ([SE-P29-C012](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C005](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c005-consultas-indices-y-patrones-de-acceso/README.md), [SE-P29-C011](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Índice](../i/indice.md), [Rango](../r/rango.md), [Valor](../v/valor.md), [Cardinalidad](../c/cardinalidad.md), [Desplazamiento](../d/desplazamiento.md), [Estadística de índice](../e/estadistica-de-indice.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

**También se usa en** (126 clases más lo mencionan; las que más):

[SE-P29-C013](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md), [SE-P44-C008](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c008-propiedad-intelectual-contratos-y-etica/README.md), [SE-P13-C005](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c005-maquinas-de-estado-y-model-checking-introductorio/README.md), [SE-P17-C011](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c011-taller-reconstruir-conocimiento-perdido/README.md), [SE-P06-C006](../../../classes/part-06-paradigmas-de-programacion/se-p06-c006-programacion-logica-y-resolucion/README.md), [SE-P14-C002](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c002-arquitectura-de-informacion-y-navegacion/README.md), [SE-P21-C010](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c010-firma-sandbox-y-seguridad-del-cliente/README.md), [SE-P07-C006](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c006-busqueda-ordenamiento-y-seleccion/README.md).

## Sinónimos y traducción

**Sinónimos, siglas y variantes que usa el programa:** «SEARCH».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [SQLite: planificador de consultas](https://www.sqlite.org/queryplanner.html) — búsquedas por índice e índices que cubren; autoridad: proyecto SQLite.
- [SQLite: EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html) — cómo leer el plan; autoridad: proyecto SQLite.
- [SQLite: optimizador de consultas](https://www.sqlite.org/optoverview.html) — cuándo una condición usa un índice, `LIKE` y orden de las uniones; autoridad: proyecto SQLite.
- [SQLite: ANALYZE](https://www.sqlite.org/lang_analyze.html) — estadísticas por índice (`sqlite_stat1`) y STAT4; autoridad: proyecto SQLite.
- [SQLite: valores de fila](https://www.sqlite.org/rowvalue.html) — comparaciones de varias columnas; autoridad: proyecto SQLite.

---

[↑ Glosario](../../README.md) · [← Business Architect](./business-architect.md) · [Búsqueda lineal y binaria →](./busqueda-lineal-y-binaria.md)
