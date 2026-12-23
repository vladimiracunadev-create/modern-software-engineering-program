# Suma de comprobación

[↑ Glosario](../../README.md) · [← Sujeto](./sujeto.md) · [Suma de verificación →](./suma-de-verificacion.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

Valor calculado sobre unos bytes que permite detectar que cambiaron o se cortaron.

Definición de trabajo de [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md).

## Por qué importa

La clase donde se define, [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md), existe con este propósito: la clase existe para que dejes de tratar «guardar un dato» como una sola operación y puedas explicar qué ocurre entre la llamada de la aplicación y los bytes en disco: qué estructura ordena los datos, cuántos bytes se escriben por cada byte que el usuario inserta, qué registro permite recuperarse de una caída y qué se pierde si ese registro no se sincroniza.

## Cómo funciona

Según [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md):

Una caída borra la memoria. Si las páginas sucias del B-tree o la memtabla del LSM solo existen allí, lo confirmado desde el último volcado se pierde. El registro anticipado (WAL) lo evita con una regla: antes de modificar el estado, se añade al final de un archivo un registro de la operación; tras una caída, se repite el registro y el estado se reconstruye. Cada registro lleva su longitud y una suma de comprobación para distinguir el último registro entero de uno cortado por la caída: la recuperación lee mientras los registros sean válidos y se detiene en el primero que no lo sea. Esa detención es deliberada: lo que sigue a un registro dañado puede depender de él, así que no se aplica.

## Ejemplo

Ejemplo de [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md) (sección «Ejemplo mínimo»):

El fragmento escribe cinco registros con longitud y suma de comprobación, simula un corte que deja el último a medias y lee lo que sobrevive. Antes de ejecutarlo, predice cuántos registros recupera de cada copia.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md)) son:

- **El disco se desgasta más de lo previsto** — causa: amplificación de escritura ignorada: una página por registro. Corrección: medir bytes escritos por byte de usuario y agrupar volcados.
- **Un índice sobre un identificador aleatorio ocupa más de lo esperado** — causa: hojas al 69 % tras divisiones. Corrección: preferir claves que crecen o aceptar el espacio.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Cada registro lleva su longitud y una suma de comprobación para distinguir el último registro entero de uno cortado por la caída: la recuperación lee mientras los registros sean válidos y se detiene en el primero que no lo sea. ([SE-P29-C011](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C005](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c005-consultas-indices-y-patrones-de-acceso/README.md), [SE-P29-C009](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c009-backups-restauracion-y-pruebas-de-recuperacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Byte](../b/byte.md), [Sobre](./sobre.md), [Valor](../v/valor.md), [Amplificación de escritura](../a/amplificacion-de-escritura.md), [Amplificación de espacio](../a/amplificacion-de-espacio.md), [Compactación](../c/compactacion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

**También se usa en** (7 clases más lo mencionan; las que más):

[SE-P29-C014](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md), [SE-P33-C012](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c012-proyecto-plataforma-minima-reproducible/README.md), [SE-P22-C007](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c007-actualizaciones-ota-y-recuperacion/README.md), [SE-P15-C008](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c008-definition-of-ready-done-y-aceptacion/README.md), [SE-P22-C002](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c002-microcontroladores-perifericos-y-buses/README.md), [SE-P23-C007](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c007-hardware-seguro-tee-y-atestacion/README.md), [SE-P43-C007](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c007-migraciones-de-datos-sin-interrupcion/README.md).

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

[↑ Glosario](../../README.md) · [← Sujeto](./sujeto.md) · [Suma de verificación →](./suma-de-verificacion.md)
