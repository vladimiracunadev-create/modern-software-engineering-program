# Registro anticipado

[↑ Glosario](../../README.md) · [← Registro](./registro.md) · [Registro de auditoría →](./registro-de-auditoria.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

Archivo de solo adiciones en el que cada cambio se anota antes de aplicarse al estado.

Definición de trabajo de [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md).

## Por qué importa

En [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md), el tema «Registro anticipado y sincronización» importa porque decide cuánto se pierde en una caída y cuánto cuesta cada confirmación.

## Cómo funciona

Según [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md):

Un B-tree modifica páginas donde están. Insertar un registro de 100 bytes modifica una hoja de 4 096 bytes, y si hubo división modifica además la hoja nueva y el padre. Sin agrupar, cada inserción escribió 1,07 páginas de media (43,9 bytes por byte de usuario con claves aleatorias; 43,0 con crecientes). La forma de reducirlo es no volcar la página en cada operación: un punto de control escribe una vez cada página sucia aunque se haya modificado muchas veces. Con claves crecientes basta agrupar 100 operaciones para que el costo caiga a 1,86 bytes por byte, porque todas modifican la misma hoja; con claves aleatorias cada operación toca una hoja distinta y hacen falta 10 000 operaciones por punto de control para bajar a 4,4.

## Ejemplo

Caso medido en la sección «Registro anticipado: qué se pierde y cuándo» de [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md):

Una caída borra la memoria. Si las páginas sucias del B-tree o la memtabla del LSM solo existen allí, lo confirmado desde el último volcado se pierde. El registro anticipado (WAL) lo evita con una regla: antes de modificar el estado, se añade al final de un archivo un registro de la operación; tras una caída, se repite el registro y el estado se reconstruye.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md)) son:

- **El disco se desgasta más de lo previsto** — causa: amplificación de escritura ignorada: una página por registro. Corrección: medir bytes escritos por byte de usuario y agrupar volcados.
- **Un índice sobre un identificador aleatorio ocupa más de lo esperado** — causa: hojas al 69 % tras divisiones. Corrección: preferir claves que crecen o aceptar el espacio.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- La contrapartida es que lo que está en memoria y no se ha volcado se pierde en una caída, y por eso el B-tree no puede prescindir del registro anticipado que se explica más abajo. ([SE-P29-C011](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C005](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c005-consultas-indices-y-patrones-de-acceso/README.md), [SE-P29-C009](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c009-backups-restauracion-y-pruebas-de-recuperacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Estado](../e/estado.md), [Amplificación de escritura](../a/amplificacion-de-escritura.md), [Amplificación de espacio](../a/amplificacion-de-espacio.md), [Compactación](../c/compactacion.md), [Confirmación de grupo](../c/confirmacion-de-grupo.md), [Corrida](../c/corrida.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

**También se usa en** (3 clases más lo mencionan; las que más):

[SE-P29-C014](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md), [SE-P29-C013](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md), [SE-P30-C001](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c001-del-dato-operacional-al-analitico/README.md).

## Sinónimos y traducción

**Sinónimos, siglas y variantes que usa el programa:** «WAL».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [SQLite: registro de escritura anticipada](https://www.sqlite.org/wal.html) — marcos, puntos de control y modo WAL; autoridad: proyecto SQLite.
- [PostgreSQL: WAL — introducción](https://www.postgresql.org/docs/current/wal-intro.html) — registrar antes de aplicar y recuperar tras una caída; autoridad: PostgreSQL Global Development Group.
- [SQLite: formato de archivo de la base de datos](https://www.sqlite.org/fileformat2.html) — árboles B de páginas de tamaño fijo; autoridad: proyecto SQLite.
- [LevelDB: notas de implementación](https://github.com/google/leveldb/blob/main/doc/impl.md) — memtabla, registro, archivos ordenados y compactación; autoridad: proyecto LevelDB.
- [RocksDB: compactación](https://github.com/facebook/rocksdb/wiki/Compaction) — compactación por niveles y escalonada; autoridad: proyecto RocksDB.

---

[↑ Glosario](../../README.md) · [← Registro](./registro.md) · [Registro de auditoría →](./registro-de-auditoria.md)
