# Copia base

[↑ Glosario](../../README.md) · [← Convergencia fuerte eventual](./convergencia-fuerte-eventual.md) · [Copia consistente →](./copia-consistente.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

Imagen consistente de la base en un momento, punto de partida de una recuperación.

Definición de trabajo de [SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md).

## Por qué importa

En [SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md), el tema «Copia base más archivo» importa porque permite llegar a un punto entre dos copias, no solo a una copia.

## Cómo funciona

Según [SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md):

Una copia base es una imagen consistente de la base en un momento; el archivo es la secuencia de transacciones confirmadas desde entonces, cada una con un número creciente (el LSN), su marca de tiempo y una suma de comprobación. Restaurar a un punto es cargar la copia y repetir las transacciones en orden hasta la que se pidió, sin aplicar ninguna más. La razón de que funcione es la que explicó `SE-P29-C011` para el registro anticipado: si el estado inicial es consistente y cada transacción es determinista, repetirlas reproduce el estado. PostgreSQL lo documenta como archivado continuo con una copia base y recuperación a un objetivo de hora, LSN, identificador de transacción o nombre.

Según [SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md):

La plataforma toma una copia base cada 250 transacciones y archiva cada transacción con su LSN, su marca de tiempo y su suma en un almacén distinto del servidor. Cada trimestre ensaya una recuperación: elige un LSN al azar, restaura y compara la huella con la que guardó la producción en ese punto; un ensayo que no coincide es un incidente. El procedimiento ante un error pide siempre el LSN de la última transacción buena, que se saca del registro de auditoría, y no una hora.

## Ejemplo

Ejemplo de [SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md) (sección «Ejemplo profesional»):

La plataforma toma una copia base cada 250 transacciones y archiva cada transacción con su LSN, su marca de tiempo y su suma en un almacén distinto del servidor. Cada trimestre ensaya una recuperación: elige un LSN al azar, restaura y compara la huella con la que guardó la producción en ese punto; un ensayo que no coincide es un incidente. El procedimiento ante un error pide siempre el LSN de la última transacción buena, que se saca del registro de auditoría, y no una hora.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **La recuperación tarda más de lo previsto** — causa: copias base muy espaciadas. Corrección: ajustar la frecuencia al tiempo de recuperación aceptado. ([SE-P29-C014](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md))

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron cinco experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con recuentos idénticos. No se usó el archivado de ningún motor real, ni almacenamiento externo, ni tiempo de restauración, ni transacciones dependientes del reloj o de valores aleatorios; el archivo se simula en listas y la integridad es una suma CRC32.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C009](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c009-backups-restauracion-y-pruebas-de-recuperacion/README.md), [SE-P29-C011](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Base](../b/base.md), [Imagen](../i/imagen.md), [Recuperación](../r/recuperacion.md), [Archivo de transacciones](../a/archivo-de-transacciones.md), [Desfase de reloj](../d/desfase-de-reloj.md), [Determinismo](../d/determinismo.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

**También se usa en** (2 clases más lo mencionan; las que más):

[SE-P29-C009](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c009-backups-restauracion-y-pruebas-de-recuperacion/README.md), [SE-P29-C013](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md).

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

[↑ Glosario](../../README.md) · [← Convergencia fuerte eventual](./convergencia-fuerte-eventual.md) · [Copia consistente →](./copia-consistente.md)
