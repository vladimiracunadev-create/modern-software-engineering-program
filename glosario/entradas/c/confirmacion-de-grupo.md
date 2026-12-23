# Confirmación de grupo

[↑ Glosario](../../README.md) · [← Confirmación](./confirmacion.md) · [Conflicto →](./conflicto.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

Técnica que sincroniza una vez para varias confirmaciones y responde a todas después.

Definición de trabajo de [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md).

## Por qué importa

La clase donde se define, [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md), existe con este propósito: la clase existe para que dejes de tratar «guardar un dato» como una sola operación y puedas explicar qué ocurre entre la llamada de la aplicación y los bytes en disco: qué estructura ordena los datos, cuántos bytes se escriben por cada byte que el usuario inserta, qué registro permite recuperarse de una caída y qué se pierde si ese registro no se sincroniza.

## Cómo funciona

Según [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md):

**Cómo leer la figura.** Cada grupo es una política de sincronización con su número de `fsync` entre paréntesis; las dos barras son la pérdida media y la máxima de confirmaciones que la aplicación ya había dado por buenas. Sin registro se pierde la memtabla entera de 1 000 entradas (499 de media). Sincronizar cada commit no pierde nada y cuesta 2 000 sincronizaciones; hacerlo cada 100 cuesta 20 y puede perder hasta 99. **Dónde deja de valer:** el modelo supone que el disco cumple la sincronización; un disco con caché que miente sobre ella invalida cualquier política.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md):

La plataforma guarda sus entregas en un almacén de páginas con índice y su registro de eventos de auditoría (alta de entregas, cambios de nota) en un archivo de solo adiciones. Para las entregas elige un B-tree porque lee por clave y por rango más de lo que escribe; para auditoría, que escribe sin parar y se lee rara vez, un registro que solo añade.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md)) son:

- **El disco se desgasta más de lo previsto** — causa: amplificación de escritura ignorada: una página por registro. Corrección: medir bytes escritos por byte de usuario y agrupar volcados.
- **Un índice sobre un identificador aleatorio ocupa más de lo esperado** — causa: hojas al 69 % tras divisiones. Corrección: preferir claves que crecen o aceptar el espacio.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Si la aplicación confirma solo después de sincronizar (confirmación de grupo), la pérdida es 0 en todas las filas y el costo pasa a ser la espera, de hasta 99 commits en la última. ([SE-P29-C011](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C005](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c005-consultas-indices-y-patrones-de-acceso/README.md), [SE-P29-C009](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c009-backups-restauracion-y-pruebas-de-recuperacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Confirmación](./confirmacion.md), [Amplificación de escritura](../a/amplificacion-de-escritura.md), [Amplificación de espacio](../a/amplificacion-de-espacio.md), [Compactación](./compactacion.md), [Corrida](./corrida.md), [División](../d/division.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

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

[↑ Glosario](../../README.md) · [← Confirmación](./confirmacion.md) · [Conflicto →](./conflicto.md)
