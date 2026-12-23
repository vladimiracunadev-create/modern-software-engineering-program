# Filtro de Bloom

[↑ Glosario](../../README.md) · [← Filtro con estado](./filtro-con-estado.md) · [Finalización →](./finalizacion.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

Estructura que dice «seguro que no» o «quizá sí» sobre la pertenencia de una clave.

Definición de trabajo de [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md).

## Por qué importa

En [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md), el tema «Filtro de Bloom» importa porque evita consultar corridas que no contienen la clave.

## Cómo funciona

Según [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md):

Para leer una clave en un LSM hay que consultar las corridas de la más reciente a la más antigua hasta encontrarla, y para decir que una clave no existe hay que consultarlas todas. Con la política escalonada, una clave ausente obligó a mirar 5,0 corridas y 56 comparaciones; con una corrida por nivel, 2,0 y 29. Un filtro de Bloom por corrida (10 bits por clave y 7 funciones de dispersión) responde «seguro que no está» o «quizá esté»: con él, la búsqueda de una clave ausente consultó 0,05 corridas de media en la escalonada (0,018 en la de niveles) y la de una clave presente, 1,04 (1,006).

## Ejemplo

Caso medido en la sección «Leer en un LSM: corridas y filtro de Bloom» de [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md):

Para leer una clave en un LSM hay que consultar las corridas de la más reciente a la más antigua hasta encontrarla, y para decir que una clave no existe hay que consultarlas todas. Con la política escalonada, una clave ausente obligó a mirar 5,0 corridas y 56 comparaciones; con una corrida por nivel, 2,0 y 29.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Las lecturas de claves ausentes son lentas en un LSM** — causa: se consultan todas las corridas. Corrección: filtro de Bloom por corrida. ([SE-P29-C011](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Un filtro de Bloom por corrida (10 bits por clave y 7 funciones de dispersión) responde «seguro que no está» o «quizá esté»: con él, la búsqueda de una clave ausente consultó 0,05 corridas de media en la escalonada (0,018 en la de niveles) y la de una clave presente, 1,04 (1,006). ([SE-P29-C011](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C005](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c005-consultas-indices-y-patrones-de-acceso/README.md), [SE-P29-C009](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c009-backups-restauracion-y-pruebas-de-recuperacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Estructura](../e/estructura.md), [Sobre](../s/sobre.md), [Amplificación de escritura](../a/amplificacion-de-escritura.md), [Amplificación de espacio](../a/amplificacion-de-espacio.md), [Compactación](../c/compactacion.md), [Confirmación de grupo](../c/confirmacion-de-grupo.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P07-C009](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c009-indices-probabilisticas-y-estructuras-persistentes/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [SQLite: formato de archivo de la base de datos](https://www.sqlite.org/fileformat2.html) — árboles B de páginas de tamaño fijo; autoridad: proyecto SQLite.
- [LevelDB: notas de implementación](https://github.com/google/leveldb/blob/main/doc/impl.md) — memtabla, registro, archivos ordenados y compactación; autoridad: proyecto LevelDB.
- [RocksDB: compactación](https://github.com/facebook/rocksdb/wiki/Compaction) — compactación por niveles y escalonada; autoridad: proyecto RocksDB.
- [SQLite: registro de escritura anticipada](https://www.sqlite.org/wal.html) — marcos, puntos de control y modo WAL; autoridad: proyecto SQLite.
- [SQLite: confirmación atómica](https://www.sqlite.org/atomiccommit.html) — qué debe garantizar el medio de almacenamiento para que una confirmación sea atómica y durable; autoridad: proyecto SQLite.

---

[↑ Glosario](../../README.md) · [← Filtro con estado](./filtro-con-estado.md) · [Finalización →](./finalizacion.md)
