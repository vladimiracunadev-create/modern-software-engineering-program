# Archivo de transacciones

[↑ Glosario](../../README.md) · [← Archivo de relevo](./archivo-de-relevo.md) · [Archivo generado →](./archivo-generado.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

Secuencia de transacciones confirmadas desde la copia base, con número, marca de tiempo y suma de comprobación.

Definición de trabajo de [SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md).

## Por qué importa

La clase donde se define, [SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md), existe con este propósito: la clase existe para que dejes de tratar una restauración como «volver a la última copia» y puedas diseñar y ensayar una recuperación a un punto exacto: una copia base más un archivo de las transacciones posteriores que permite detenerse justo antes del error.

## Cómo funciona

[SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md):

La plataforma toma una copia base cada 250 transacciones y archiva cada transacción con su LSN, su marca de tiempo y su suma en un almacén distinto del servidor. Cada trimestre ensaya una recuperación: elige un LSN al azar, restaura y compara la huella con la que guardó la producción en ese punto; un ensayo que no coincide es un incidente. El procedimiento ante un error pide siempre el LSN de la última transacción buena, que se saca del registro de auditoría, y no una hora.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md)) son:

- **La restauración incluye el error** — causa: objetivo por hora con desfase de reloj. Corrección: pedir el LSN o el identificador de transacción.
- **Se pierde más trabajo del esperado al volver** — causa: se restauró a antes del error sin copiar lo posterior. Corrección: restaurar en una base aparte y copiar de vuelta lo válido.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron cinco experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con recuentos idénticos. No se usó el archivado de ningún motor real, ni almacenamiento externo, ni tiempo de restauración, ni transacciones dependientes del reloj o de valores aleatorios; el archivo se simula en listas y la integridad es una suma CRC32.

## Relación con otros conceptos

- **Prerrequisito:** [Suma de comprobación](../s/suma-de-comprobacion.md).
- **Ver también:** [Copia base](../c/copia-base.md), [Base](../b/base.md), [Secuencia](../s/secuencia.md), [Transacción](../t/transaccion.md), [Desfase de reloj](../d/desfase-de-reloj.md), [Determinismo](../d/determinismo.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P29-C013](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md).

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

[↑ Glosario](../../README.md) · [← Archivo de relevo](./archivo-de-relevo.md) · [Archivo generado →](./archivo-generado.md)
