# División

[↑ Glosario](../../README.md) · [← Divide y vencerás](./divide-y-venceras.md) · [División de código →](./division-de-codigo.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

Reparto de un nodo lleno en dos con un separador que sube al padre.

Definición de trabajo de [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md).

## Por qué importa

En [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md), el tema «División de páginas y ocupación» importa porque las claves aleatorias dejan las hojas al 69 % y las crecientes al 100 %.

## Cómo funciona

Según [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md):

Cuando una hoja se llena, el árbol la divide en dos, sube un separador al padre y, si el padre también se llena, lo divide a su vez. Esa es la causa de que el árbol esté siempre balanceado: crece por la raíz, no por una rama. También es la causa de que las hojas no estén llenas: tras una división cada mitad queda al 50 %. Con 50 000 claves aleatorias el experimento dejó 1 799 hojas con una ocupación media del 69,5 %; con claves crecientes, donde el árbol no divide por la mitad sino que abre una hoja nueva al final, quedaron 1 250 hojas al 100 %.

## Ejemplo

Caso medido en la sección «División de páginas y ocupación» de [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md):

Cuando una hoja se llena, el árbol la divide en dos, sube un separador al padre y, si el padre también se llena, lo divide a su vez. Esa es la causa de que el árbol esté siempre balanceado: crece por la raíz, no por una rama. También es la causa de que las hojas no estén llenas: tras una división cada mitad queda al 50 %.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Un índice sobre un identificador aleatorio ocupa más de lo esperado** — causa: hojas al 69 % tras divisiones. Corrección: preferir claves que crecen o aceptar el espacio. ([SE-P29-C011](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- También es la causa de que las hojas no estén llenas: tras una división cada mitad queda al 50 %. ([SE-P29-C011](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C005](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c005-consultas-indices-y-patrones-de-acceso/README.md), [SE-P29-C009](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c009-backups-restauracion-y-pruebas-de-recuperacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Amplificación de escritura](../a/amplificacion-de-escritura.md), [Amplificación de espacio](../a/amplificacion-de-espacio.md), [Compactación](../c/compactacion.md), [Confirmación de grupo](../c/confirmacion-de-grupo.md), [Corrida](../c/corrida.md), [Fanout](../f/fanout.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

**También se usa en** (24 clases más lo mencionan; las que más):

[SE-P19-C012](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md), [SE-P43-C006](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c006-migraciones-de-runtime-lenguaje-y-framework/README.md), [SE-P49-C003](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c003-orquestador-trabajadores-y-evaluador-optimizador/README.md), [SE-P48-C008](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c008-multiagente-y-coordinacion-dentro-del-harness/README.md), [SE-P05-C001](../../../classes/part-05-fundamentos-de-programacion/se-p05-c001-valores-expresiones-tipos-y-variables/README.md), [SE-P05-C016](../../../classes/part-05-fundamentos-de-programacion/se-p05-c016-taller-transferir-una-solucion-entre-lenguajes/README.md), [SE-P07-C008](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c008-backtracking-divide-y-venceras/README.md), [SE-P12-C004](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c004-casos-de-uso-historias-y-job-stories/README.md).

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

[↑ Glosario](../../README.md) · [← Divide y vencerás](./divide-y-venceras.md) · [División de código →](./division-de-codigo.md)
