# LSN

[↑ Glosario](../../README.md) · [← LSB](./lsb.md) · [M/M/1 →](../m/m-m-1.md)

> **Tipo:** sigla · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

Número de secuencia que identifica una transacción y crece con cada una.

Definición de trabajo de [SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md).

## Por qué importa

La clase donde se define, [SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md), existe con este propósito: la clase existe para que dejes de tratar una restauración como «volver a la última copia» y puedas diseñar y ensayar una recuperación a un punto exacto: una copia base más un archivo de las transacciones posteriores que permite detenerse justo antes del error.

## Cómo funciona

Según [SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md):

Una copia base es una imagen consistente de la base en un momento; el archivo es la secuencia de transacciones confirmadas desde entonces, cada una con un número creciente (el LSN), su marca de tiempo y una suma de comprobación. Restaurar a un punto es cargar la copia y repetir las transacciones en orden hasta la que se pidió, sin aplicar ninguna más. La razón de que funcione es la que explicó `SE-P29-C011` para el registro anticipado: si el estado inicial es consistente y cada transacción es determinista, repetirlas reproduce el estado. PostgreSQL lo documenta como archivado continuo con una copia base y recuperación a un objetivo de hora, LSN, identificador de transacción o nombre.

Según [SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md):

La plataforma toma una copia base cada 250 transacciones y archiva cada transacción con su LSN, su marca de tiempo y su suma en un almacén distinto del servidor. Cada trimestre ensaya una recuperación: elige un LSN al azar, restaura y compara la huella con la que guardó la producción en ese punto; un ensayo que no coincide es un incidente. El procedimiento ante un error pide siempre el LSN de la última transacción buena, que se saca del registro de auditoría, y no una hora.

## Ejemplo

Ejemplo de [SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md) (sección «Ejemplo mínimo»):

Resultado: `2 0`. Recuperar hasta el LSN 2 deja las dos filas; hasta el 3 repite el borrado y las pierde. Es la decisión de la clase en miniatura: el punto se elige, no se descubre.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **La restauración incluye el error** — causa: objetivo por hora con desfase de reloj. Corrección: pedir el LSN o el identificador de transacción. ([SE-P29-C014](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- La recuperación comprueba, para cada registro, que su suma de comprobación coincide y que su LSN continúa al anterior; en cuanto una condición falla, se detiene, porque lo que sigue puede depender del registro dañado. ([SE-P29-C014](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md))
- **Regresión:** una prueba que restaura con desfases de -40 a +40 segundos y exige que, si el objetivo es un LSN, el resultado no cambie, y que si es una marca de tiempo, avise cuando el último LSN supere el del incidente conocido. ([SE-P29-C014](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C009](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c009-backups-restauracion-y-pruebas-de-recuperacion/README.md), [SE-P29-C011](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Secuencia](../s/secuencia.md), [Transacción](../t/transaccion.md), [Archivo de transacciones](../a/archivo-de-transacciones.md), [Copia base](../c/copia-base.md), [Desfase de reloj](../d/desfase-de-reloj.md), [Determinismo](../d/determinismo.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [PostgreSQL: archivado continuo y recuperación a un punto en el tiempo](https://www.postgresql.org/docs/current/continuous-archiving.html) — copia base más archivo y objetivos de recuperación; autoridad: PostgreSQL Global Development Group.
- [PostgreSQL: WAL — introducción](https://www.postgresql.org/docs/current/wal-intro.html) — el registro anticipado reconstruye el estado; autoridad: PostgreSQL Global Development Group.
- [PostgreSQL: configuración del WAL](https://www.postgresql.org/docs/current/runtime-config-wal.html) — `archive_timeout` y archivado; autoridad: PostgreSQL Global Development Group.
- [SQLite: API de copia en línea](https://www.sqlite.org/backup.html) — copia consistente de una base en uso; autoridad: proyecto SQLite.
- [SQLite: registro de escritura anticipada](https://www.sqlite.org/wal.html) — marcos y puntos de control; autoridad: proyecto SQLite.

---

[↑ Glosario](../../README.md) · [← LSB](./lsb.md) · [M/M/1 →](../m/m-m-1.md)
