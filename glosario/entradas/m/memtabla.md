# Memtabla

[↑ Glosario](../../README.md) · [← Memoria virtual](./memoria-virtual.md) · [Menor privilegio →](./menor-privilegio.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

Tabla ordenada en memoria que acumula las escrituras de un LSM antes de volcarlas.

Definición de trabajo de [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md).

## Por qué importa

La clase donde se define, [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md), existe con este propósito: la clase existe para que dejes de tratar «guardar un dato» como una sola operación y puedas explicar qué ocurre entre la llamada de la aplicación y los bytes en disco: qué estructura ordena los datos, cuántos bytes se escriben por cada byte que el usuario inserta, qué registro permite recuperarse de una caída y qué se pierde si ese registro no se sincroniza.

## Cómo funciona

Según [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md):

Un árbol de fusión estructurado (LSM) evita reescribir páginas: las escrituras se acumulan en una tabla ordenada en memoria (la memtabla) y, cuando está llena, se vuelcan de una vez como una corrida inmutable ordenada en disco. Cada put cuesta una inserción en memoria y, cuando le toca, una escritura secuencial. El precio se paga en las lecturas, porque una clave puede estar en cualquiera de las corridas (la más reciente gana), y en la compactación, que fusiona corridas para acotar su número y descartar versiones viejas. El experimento hizo 50 000 puts sobre 25 000 claves posibles con una memtabla de 1 000 entradas y comparó dos políticas.

Según [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md):

Sí, si se quiere conservar lo que está en la memtabla. El experimento muestra 499 confirmaciones perdidas de media sin registro. La alternativa es aceptar esa pérdida, como hace una caché, y declararla.

## Ejemplo

Ejemplo de [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md) (sección «Preguntas frecuentes»):

Sí, si se quiere conservar lo que está en la memtabla. El experimento muestra 499 confirmaciones perdidas de media sin registro. La alternativa es aceptar esa pérdida, como hace una caché, y declararla.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md)) son:

- **El disco se desgasta más de lo previsto** — causa: amplificación de escritura ignorada: una página por registro. Corrección: medir bytes escritos por byte de usuario y agrupar volcados.
- **Un índice sobre un identificador aleatorio ocupa más de lo esperado** — causa: hojas al 69 % tras divisiones. Corrección: preferir claves que crecen o aceptar el espacio.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Si las páginas sucias del B-tree o la memtabla del LSM solo existen allí, lo confirmado desde el último volcado se pierde. ([SE-P29-C011](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C005](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c005-consultas-indices-y-patrones-de-acceso/README.md), [SE-P29-C009](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c009-backups-restauracion-y-pruebas-de-recuperacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Amplificación de escritura](../a/amplificacion-de-escritura.md), [Amplificación de espacio](../a/amplificacion-de-espacio.md), [Compactación](../c/compactacion.md), [Confirmación de grupo](../c/confirmacion-de-grupo.md), [Corrida](../c/corrida.md), [División](../d/division.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [LevelDB: notas de implementación](https://github.com/google/leveldb/blob/main/doc/impl.md) — memtabla, registro, archivos ordenados y compactación; autoridad: proyecto LevelDB.
- [SQLite: formato de archivo de la base de datos](https://www.sqlite.org/fileformat2.html) — árboles B de páginas de tamaño fijo; autoridad: proyecto SQLite.
- [RocksDB: compactación](https://github.com/facebook/rocksdb/wiki/Compaction) — compactación por niveles y escalonada; autoridad: proyecto RocksDB.
- [SQLite: registro de escritura anticipada](https://www.sqlite.org/wal.html) — marcos, puntos de control y modo WAL; autoridad: proyecto SQLite.
- [SQLite: confirmación atómica](https://www.sqlite.org/atomiccommit.html) — qué debe garantizar el medio de almacenamiento para que una confirmación sea atómica y durable; autoridad: proyecto SQLite.

---

[↑ Glosario](../../README.md) · [← Memoria virtual](./memoria-virtual.md) · [Menor privilegio →](./menor-privilegio.md)
