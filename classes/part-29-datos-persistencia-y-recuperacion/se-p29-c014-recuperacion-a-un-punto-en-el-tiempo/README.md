# SE-P29-C014 — Recuperación a un punto en el tiempo

[← SE-P29-C013 — Series temporales y búsqueda](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md) · [↑ Parte 29](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P29-C014.html) · [SE-P29-C015 — Taller: corregir una migración peligrosa →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/se-p29-c015-taller-corregir-una-migracion-peligrosa/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de tratar una restauración como «volver a la última copia» y puedas diseñar y ensayar una recuperación a un punto exacto: una copia base más un archivo de las transacciones posteriores que permite detenerse justo antes del error. Debes poder decir cuántas transacciones hay que repetir, cuántas se pierden, qué ocurre si el archivo está incompleto o alterado y por qué pedir el punto con un reloj puede dejar entrar el error que se quería evitar.

**Por qué aparece aquí.** `SE-P29-C009` midió la pérdida por intervalo de copia y qué verifica cada nivel de restauración; `SE-P29-C011` explicó el registro anticipado que hace posible reconstruir un estado. Esta clase junta las dos cosas: usa un registro archivado para llegar a un instante entre dos copias. Es una ampliación del bloque y prepara el taller de `SE-P29-C015`, donde una migración peligrosa exige saber a qué punto se puede volver.

**Error conceptual que debe corregir.** Creer que una copia nocturna basta porque «se puede restaurar», o que restaurar «a las 12:00» es una operación exacta. Una copia nocturna pierde hasta un día; el reloj de quien da la hora y el de la base no coinciden; y un archivo con un hueco o un bit alterado detiene la recuperación antes del punto que se pidió.

**Secuencia de aprendizaje.** Antes de ejecutar, predices a qué estado vuelve y cuántas transacciones válidas se pierden si una tabla se borra en la transacción 700 de 1 000; luego restauras con una copia base y un archivo, mides cuántas transacciones repites con tres frecuencias de copia, cuántas pierdes con tres tamaños de segmento, hasta dónde llegas con el archivo incompleto o alterado y qué estado obtienes al pedir el punto con relojes desfasados.

**Evidencia de aprendizaje.** `recuperacion-log.md` con la huella del estado recuperado frente a la de producción, la tabla de transacciones a repetir por frecuencia de copia, las pérdidas por tamaño de segmento, el LSN alcanzado con un archivo roto y con un reloj desfasado, y una nota que diga qué objetivo y qué punto de recuperación aceptarías para la plataforma.

**Límite de la conclusión.** La base (de 200 a 900 filas), el archivo (una transacción por registro, 1 000 transacciones) y el reloj (casi tres segundos entre transacciones de media) son una simulación del autor sobre SQLite en memoria. No se usó el archivado real de ningún motor ni almacenamiento externo; no se midió tiempo de restauración; los efectos fuera de la base (correos enviados, pagos) quedan fuera del modelo.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [PostgreSQL: archivado continuo y recuperación a un punto en el tiempo](https://www.postgresql.org/docs/current/continuous-archiving.html) | Describe una copia base más un archivo continuo de registros de escritura anticipada, y la recuperación hasta un objetivo (hora, LSN, identificador de transacción o nombre). | No es el único diseño ni describe SQLite. |
| [PostgreSQL: WAL — introducción](https://www.postgresql.org/docs/current/wal-intro.html) | Establece que el registro anticipado basta para reconstruir el estado desde una copia consistente. | No fija cuánto archivo se necesita. |
| [PostgreSQL: configuración del WAL](https://www.postgresql.org/docs/current/runtime-config-wal.html) | Documenta `archive_timeout`, que fuerza el cambio de segmento tras un tiempo y acota la pérdida de un servidor que desaparece. | No mide la pérdida en tu carga. |
| [SQLite: API de copia en línea](https://www.sqlite.org/backup.html) | Documenta cómo copiar una base en uso de forma consistente por páginas. | No cubre el archivo de transacciones posteriores. |
| [SQLite: registro de escritura anticipada](https://www.sqlite.org/wal.html) | Explica que el WAL de SQLite es un archivo de marcos y que los puntos de control lo devuelven a la base. | No ofrece recuperación a un punto en el tiempo por sí mismo. |
| [Litestream: cómo funciona](https://litestream.io/how-it-works/) | Describe una herramienta que replica los cambios del WAL de SQLite a otro destino para poder restaurar. | Describe un producto concreto y no se ejecutó en esta clase. |
| [Python: sqlite3](https://docs.python.org/3/library/sqlite3.html) | Documenta `serialize` y `deserialize`, con que el experimento toma y restaura copias en memoria. | No sustituye la copia de una base en disco con su sistema de archivos. |

## Antes de empezar

Recupera `SE-P29-C009` y `SE-P29-C011`: una copia consistente es la que se toma sin que la base cambie debajo, y un registro anticipado puede repetirse para reconstruir un estado. La pregunta activa es: **si alguien ejecuta un `DELETE` sin `WHERE` a las 12:00, ¿a qué punto exacto vuelvo, cuánto trabajo válido pierdo y qué tengo que haber guardado antes de que ocurra?**

## Prerrequisitos

- Haber completado `SE-P29-C009` y `SE-P29-C011`, o poder explicar qué es una copia consistente y qué es un registro anticipado.
- Python 3.11 o posterior con `sqlite3` (se usa `serialize` y `deserialize`, disponibles desde 3.11); el experimento usa solo la biblioteca estándar.
- Saber leer una sentencia `INSERT`, `UPDATE` y `DELETE`.
- Entender qué es un número de secuencia (aquí LSN) que identifica una transacción y crece con cada una.

## Problema auténtico

La plataforma toma una copia de su base cada noche. Un miércoles a media mañana, una persona de soporte ejecuta `DELETE FROM entregas` en el entorno equivocado. La base tiene 708 entregas antes del error y, en los minutos siguientes, los estudiantes siguen enviando tareas: 213 entregas nuevas llegan después del borrado. El responsable propone restaurar la copia de anoche, y alguien calcula que se perderían todas las entregas del día. Otra persona propone «volver a las 11:59:59», pero no sabe si su reloj y el de la base coinciden. La pregunta es qué ocurre con cada propuesta.

## Objetivos observables

Al terminar podrás:

1. restaurar una base a una transacción concreta con una copia base y un archivo de transacciones y comprobar con una huella que el estado coincide con el original;
2. decir cuántas transacciones válidas se pierden al volver a antes de un error y qué alternativa existe para conservarlas;
3. calcular cuántas transacciones se repiten según la frecuencia de las copias base y cuántas se pierden según el tamaño del segmento archivado;
4. explicar por qué la recuperación se detiene ante un hueco o una suma de comprobación incorrecta y qué transacciones quedan inalcanzables;
5. elegir entre pedir el punto por identificador o por marca de tiempo y cuantificar el error que introduce un reloj desfasado.

## Mapa conceptual

![Diagrama de flujo con 7 pasos. Recorrido: «Copia base consistente», «Archivo de transacciones con LSN y suma» y «Objetivo: LSN o marca de tiempo»; luego «Restauración»; luego «Verificación por huella»; luego «Hueco, suma o objetivo erróneo» y «Estado recuperado». Retornos: «Hueco, suma o objetivo erróneo» lleva a «Archivo de transacciones con LSN y suma».](../../../site/assets/figures/mermaid-267ac0685e.svg)

El mapa se lee de izquierda a derecha: la restauración combina una copia, un archivo y un objetivo; la verificación compara la huella del resultado con la esperada. Si difiere, la causa está en el archivo (hueco o suma incorrecta) o en el objetivo, y el retorno apunta al archivo porque es lo que se vuelve a revisar. El mapa no incluye los efectos externos a la base, que ninguna restauración deshace.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Copia base más archivo | Permite llegar a un punto entre dos copias, no solo a una copia. | Huella igual en el LSN 699 |
| Volver o repetir sin el error | Cada opción conserva y pierde cosas distintas. | Filas y transacciones perdidas de cada una |
| Frecuencia de copias y tamaño de segmento | Fijan cuánto se repite y cuánto se pierde. | Transacciones por frecuencia y por segmento |
| Integridad del archivo | Un hueco o un bit alterado limitan hasta dónde se llega. | LSN alcanzado con archivo roto |
| Objetivo por marca de tiempo | El desfase de un reloj puede incluir el error o descartar trabajo. | LSN alcanzado con relojes desfasados |

## Conceptos y decisiones

### 1. Una copia base y un archivo: cómo se llega a un punto

Una copia base es una imagen consistente de la base en un momento; el archivo es la secuencia de transacciones confirmadas desde entonces, cada una con un número creciente (el LSN), su marca de tiempo y una suma de comprobación. Restaurar a un punto es cargar la copia y repetir las transacciones en orden hasta la que se pidió, sin aplicar ninguna más. La razón de que funcione es la que explicó `SE-P29-C011` para el registro anticipado: si el estado inicial es consistente y cada transacción es determinista, repetirlas reproduce el estado. PostgreSQL lo documenta como archivado continuo con una copia base y recuperación a un objetivo de hora, LSN, identificador de transacción o nombre. En el experimento, 1 000 transacciones sobre una base de 200 filas inicial (un 70 % de inserciones, 25 % de cambios de nota y 5 % de cambios de estado) y un `DELETE FROM entregas` en la transacción 700: restaurar la copia inicial y repetir las 699 primeras produjo 708 filas con una huella (SHA-256 truncado) idéntica a la que tenía la producción justo antes del borrado. El límite es el supuesto de determinismo: una transacción que depende del reloj o de un valor aleatorio no se reproduce igual al repetirla.

### 2. Volver a antes del error o repetir todo salvo el error

Volver al LSN 699 recupera las 708 filas, pero descarta las 300 transacciones posteriores (la 701 a la 1000), entre ellas las 213 inserciones que los estudiantes hicieron tras el borrado y que en producción seguían vivas. La alternativa es repetir las 999 transacciones salvo la 700: el resultado tiene 921 filas, las 708 anteriores más las 213 posteriores, que es lo que se querría si el error no hubiera ocurrido. El costo es que las transacciones posteriores al error se escribieron sobre un mundo donde el borrado ya había pasado: una actualización de una entrega que ya no existía no hizo nada en producción y al repetirla sin el borrado sí modifica una fila, de modo que el estado resultante es uno que nunca existió. Es la decisión que no puede tomar un procedimiento: hay que decidir qué es peor, perder trabajo válido o aceptar un estado reconstruido, y comprobar con las personas afectadas. Una tercera vía es restaurar en una base aparte y copiar de vuelta a producción solo las filas que faltan: las 708 que el borrado eliminó, sin tocar las 213 nuevas.

### 3. Frecuencia de copias: cuánto hay que repetir

La recuperación empieza en la copia base más cercana anterior al punto. Con una sola copia inicial, llegar al LSN 699 exige repetir 699 transacciones; con una copia cada 250, la más cercana es la del LSN 500 y se repiten 199; con una cada 50, la del LSN 650 y se repiten 49. Las copias cuestan espacio: 8 192 bytes la inicial; 69 632 con cuatro copias (cada 250); 413 696 con veinte (cada 50), unas 50 veces más que una sola. La razón de la diferencia es que cada copia es una imagen entera de una base que crece. Lo que se compra con ese espacio es tiempo de recuperación: cuántas transacciones hay que repetir, que en un sistema real se traduce en minutos u horas según lo que cueste cada una.

![Barras con las transacciones a repetir para llegar al LSN 699 según la frecuencia de las copias base: 699 con una sola copia (1 copia, 8 192 bytes), 199 con una cada 250 (4 copias, 69 632 bytes) y 49 con una cada 50 (20 copias, 413 696 bytes).](../../../content/part-29/figures/se-p29-c014-transacciones-a-repetir-segun-la-copia-base.svg)

**Cómo leer la figura.** Cada barra es una política de copias y su longitud, las transacciones que hay que repetir; entre paréntesis, cuántas copias y cuántos bytes ocupan. La barra coral es la copia única; la turquesa, la más frecuente. Pasar de 699 a 49 cuesta unas 50 veces más espacio, no 14: el espacio crece más que lo que baja el trabajo, porque cada copia incluye todo lo anterior. **Dónde deja de valer:** es una base de 200 a 900 filas y un recuento de transacciones; el tiempo de repetir cada una en una base real, y el de copiar y descargar cada imagen, dependen de su tamaño y del medio y no se midieron.

### 4. El archivo y el punto de recuperación

Las transacciones solo están en el archivo cuando se archivan, y los archivos suelen enviarse por segmentos completos. Si el servidor y su disco desaparecen, lo que quedó en un segmento aún no enviado se pierde. En el experimento, con 200 caídas simuladas, un segmento de una transacción no perdió ninguna; uno de 16 perdió 8,0 de media y hasta 15; uno de 128, 65,1 de media y hasta 126. La causa es aritmética: en el peor caso se pierde un segmento menos una transacción. Por eso los sistemas fuerzan el envío de un segmento parcial tras un plazo (PostgreSQL lo documenta como `archive_timeout`), y por eso el objetivo de punto de recuperación se expresa como un tamaño de segmento o un plazo, no como «casi nada». Archivar cada transacción lo reduce a cero, pero cada envío cuesta.

![Barras agrupadas con las transacciones perdidas en 200 caídas simuladas: 0 de media y 0 como máximo con segmentos de 1; 8,0 y 15 con segmentos de 16; 65,1 y 126 con segmentos de 128.](../../../content/part-29/figures/se-p29-c014-transacciones-perdidas-segun-el-segmento.svg)

**Cómo leer la figura.** Cada grupo es un tamaño de segmento; la barra dorada es la pérdida media y la coral, la máxima. La media es la mitad del máximo porque la caída llega en un punto uniforme del segmento. Pasar de 16 a 128 multiplica por ocho la pérdida y por ocho divide los envíos. **Dónde deja de valer:** el modelo supone una caída uniforme y que el disco del servidor se pierde junto con el segmento abierto; si el segmento se replica de forma síncrona o el disco sobrevive, la pérdida es menor, y un envío continuo cambia el cálculo.

### 5. Integridad del archivo: qué detiene la recuperación

La recuperación comprueba, para cada registro, que su suma de comprobación coincide y que su LSN continúa al anterior; en cuanto una condición falla, se detiene, porque lo que sigue puede depender del registro dañado. Con el tramo 301 a 400 ausente, la recuperación al LSN 699 llegó al 300 y dejó 399 transacciones inalcanzables; con un bit alterado en la transacción 450, llegó al 449 y dejó 250. Lo notable no es que fallara, sino que dijo dónde y por qué: «hueco: faltan las transacciones 301 a 400» y «suma de comprobación incorrecta». Es el mismo comportamiento que `SE-P29-C011` mostró para el registro anticipado. Una suma CRC32 detecta alteraciones accidentales, no manipulaciones: quien pueda escribir el archivo puede recalcularla.

![Barras con el último LSN al que llega la recuperación con el objetivo en 699: 699 con el archivo íntegro, 449 con un bit alterado en la transacción 450 y 300 si falta el tramo 301 a 400.](../../../content/part-29/figures/se-p29-c014-lsn-alcanzado-con-un-archivo-roto.svg)

**Cómo leer la figura.** Cada barra es un estado del archivo y su longitud, el último LSN al que se pudo llegar; la meta es 699. La turquesa llega; la dorada se queda a 250 transacciones; la coral, a 399. La barra más corta no es la del archivo más dañado en bytes: un tramo de 100 transacciones ausente a la altura del 301 impide más que un bit alterado más adelante. **Dónde deja de valer:** el modelo detecta dos clases de daño; un archivo manipulado con sumas recalculadas, o una transacción reordenada con LSN correctos, no se detectaría.

### 6. Pedir el punto: identificador o marca de tiempo

«Vuelve a un segundo antes del borrado» parece preciso, pero requiere que quien da la hora y la base compartan reloj. La recuperación por marca de tiempo busca la última transacción cuya marca no supera el objetivo. En el experimento, las transacciones llegaban cada 2,97 segundos de media y el borrado ocurrió en la 700. Con el reloj de quien pide exacto (desfase 0), se llegó al LSN 699 con 708 filas. Con un reloj atrasado 10 segundos se llegó al 694 y se perdieron 5 transacciones válidas; con 40 segundos, al 685 y 14. Con un reloj adelantado 10 segundos, la recuperación llegó al 703 e incluyó el borrado: la tabla quedó con 2 filas, y con 40 segundos, al 713 y 8 filas. La causa es que un desfase de 10 segundos son 3 o 4 transacciones. La salida es pedir el LSN o el identificador de la transacción, que no depende de ningún reloj, y usar la marca de tiempo solo cuando no hay otra referencia, comprobando después qué transacción quedó como última.

![Línea con el último LSN alcanzado según el desfase del reloj: 685 con -40 segundos, 694 con -10, 699 con 0, 703 con +10 y 713 con +40; con +10 y +40 la recuperación incluye el borrado de la transacción 700.](../../../content/part-29/figures/se-p29-c014-lsn-alcanzado-segun-el-desfase-del-reloj.svg)

**Cómo leer la figura.** El eje horizontal es el desfase del reloj de quien da la hora y el vertical, el LSN al que llega la recuperación; la línea horizontal marca el borrado en la 700. Todo punto por encima de la línea ya incluyó el error. La pendiente es de unas 0,34 transacciones por segundo, el inverso del intervalo medio, y por eso cuarenta segundos alcanzan para saltarse el accidente con holgura. **Dónde deja de valer:** el desfase es constante aquí; un reloj real deriva, las transacciones llegan en ráfagas y las marcas de tiempo pueden asignarse al empezar y no al confirmar, lo que cambia cuál es «la última antes del objetivo».

## Definiciones de trabajo

- **[copia base](../../../glosario/entradas/c/copia-base.md):** imagen consistente de la base en un momento, punto de partida de una recuperación.
- **[archivo de transacciones](../../../glosario/entradas/a/archivo-de-transacciones.md):** secuencia de transacciones confirmadas desde la copia base, con número, marca de tiempo y suma de comprobación.
- **[LSN](../../../glosario/entradas/l/lsn.md):** número de secuencia que identifica una transacción y crece con cada una.
- **[objetivo de recuperación](../../../glosario/entradas/o/objetivo-de-recuperacion.md):** punto hasta el que se repite el archivo (un LSN, una transacción o una hora).
- **[punto de recuperación (RPO)](../../../glosario/entradas/o/objetivo-de-punto-de-recuperacion.md):** cantidad máxima de trabajo que se acepta perder, expresada aquí en transacciones.
- **[huella](../../../glosario/entradas/h/huella.md):** resumen criptográfico del contenido de una tabla que permite comparar dos estados.

Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El fragmento toma una copia de una base vacía, define un registro de tres transacciones (la tercera es un borrado total) y restaura hasta la segunda y hasta la tercera. Antes de ejecutarlo, predice cuántas filas tiene cada restauración.

```python
import sqlite3

base = sqlite3.connect(":memory:", isolation_level=None)
base.execute("CREATE TABLE t(id INTEGER PRIMARY KEY, v INTEGER)")
copia = base.serialize()
registro = [(1, "INSERT INTO t VALUES (1, 10)"), (2, "INSERT INTO t VALUES (2, 20)"), (3, "DELETE FROM t")]

def recuperar(hasta):
    c = sqlite3.connect(":memory:", isolation_level=None)
    c.deserialize(copia)
    for lsn, sql in registro:
        if lsn > hasta:
            break
        c.execute(sql)
    return c.execute("SELECT count(*) FROM t").fetchone()[0]

print(recuperar(2), recuperar(3))
```

Resultado: `2 0`. Recuperar hasta el LSN 2 deja las dos filas; hasta el 3 repite el borrado y las pierde. Es la decisión de la clase en miniatura: el punto se elige, no se descubre.

## Ejemplo profesional

La plataforma toma una copia base cada 250 transacciones y archiva cada transacción con su LSN, su marca de tiempo y su suma en un almacén distinto del servidor. Cada trimestre ensaya una recuperación: elige un LSN al azar, restaura y compara la huella con la que guardó la producción en ese punto; un ensayo que no coincide es un incidente. El procedimiento ante un error pide siempre el LSN de la última transacción buena, que se saca del registro de auditoría, y no una hora. Antes de repetir las transacciones posteriores al error, se restaura en una base aparte, se compara con producción y se decide con las personas afectadas qué filas se copian de vuelta; si los datos restaurados incluyen personas cuyo borrado se había pedido, el borrado se vuelve a aplicar (véase `SE-P29-C010`).

## Práctica guiada

1. Predice a qué estado vuelve la base al LSN 699 y cuántas transacciones válidas se pierden; ejecuta `python scripts/experiments_part29_amp.py recuperacion` y compara.
2. Cambia el LSN del accidente a 300 y a 950 y observa cómo cambian las transacciones a repetir y las perdidas.
3. Calcula la huella de la producción en tres LSN distintos y comprueba que la restauración coincide en cada uno.
4. Elimina de una copia del archivo un tramo de 50 transacciones en el medio y pide la recuperación al final; anota hasta dónde llega y el mensaje.
5. Altera un byte del archivo y comprueba que la suma de comprobación detiene la recuperación; después recalcula la suma y comprueba que ya no la detiene.
6. Repite la recuperación por marca de tiempo con desfases de -90 a +90 segundos y localiza el primer desfase positivo que incluye el borrado.
7. Entrega `recuperacion-log.md` y pide a otra persona que prediga el LSN alcanzado con un desfase de +25 segundos.

## Ejercicios

1. **Objetivo:** explica por qué restaurar al LSN 699 y repetir todo salvo la 700 dan estados distintos y cuál elegirías para un borrado accidental.
2. **Copias:** calcula la frecuencia de copias que deja menos de 100 transacciones por repetir al LSN 699 y su costo en bytes con este experimento.
3. **Segmentos:** con una tasa de 2 transacciones por segundo, calcula el tamaño de segmento que acota la pérdida a 30 segundos.
4. **Integridad:** diseña un registro del archivo que detecte, además de un corte y un hueco, que dos registros se intercambiaron de lugar.
5. **Reloj:** propón una forma de obtener el LSN del último registro bueno a partir de un incidente que solo se conoce por la hora.

## Reto verificable

Entrega `recuperacion-log.md` con la huella en el LSN 699 de la producción y de la restauración, la tabla de transacciones a repetir y de bytes por frecuencia de copia, las pérdidas por tamaño de segmento, el LSN alcanzado con el tramo ausente y con el bit alterado y con cinco desfases de reloj, más el objetivo y el punto de recuperación que elegirías para la plataforma. Se aprueba si otra persona obtiene las mismas cifras y puede decir qué configuración permitiría perder a lo sumo 15 transacciones. No se aprueba por afirmar que «se puede restaurar a cualquier punto»: debe indicar de qué copia y qué archivo.

## Caso conductor

La plataforma de entregas ya conserva copias, ensaya restauraciones y borra datos con un ciclo de vida (`SE-P29-C009` y `SE-P29-C010`), y sabe cómo se registran los cambios (`SE-P29-C011`). Ahora puede responder a un `DELETE` sin `WHERE`: vuelve a la transacción anterior, copia de vuelta lo posterior y verifica con una huella. Recupera `SE-P29-C015`, el taller: una migración peligrosa debe poder deshacerse hasta un LSN concreto, y esta clase da el procedimiento y los límites. Cambia después una decisión, la frecuencia de copias de 250 a 50 transacciones, y revisa qué cambia en tiempo de recuperación y en espacio.

## Preguntas frecuentes

### ¿Por qué no usar siempre la marca de tiempo?

Porque depende de relojes que no coinciden. Con +10 segundos de desfase, el experimento incluyó el borrado. La marca sirve para localizar el LSN, que se verifica después; el objetivo definitivo es el identificador.

### ¿Una copia diaria no basta si el archivo está completo?

El archivo permite llegar a cualquier punto desde la copia, pero cuantas más transacciones haya entre la copia y el punto, más hay que repetir: 699 con una copia en el experimento y 49 con una cada 50. La copia diaria basta en cobertura y es cara en tiempo de recuperación.

### ¿La recuperación deshace también los correos o pagos?

No. Restaura la base, no los efectos que salieron de ella. Un correo enviado o un pago hecho en las transacciones perdidas se compensan fuera, con un registro de lo que ya salió.

### ¿Hace falta ensayar si la huella coincide una vez?

Sí, y de forma periódica. Una restauración que funcionó una vez no prueba que la copia de hoy o el archivo de este mes estén completos: el experimento mostró que un tramo ausente o un bit alterado se detectan solo si se ejecuta la recuperación.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **una restauración por hora incluye el error**. Pide la recuperación con la marca de tiempo del borrado menos un segundo, pero con el reloj de quien da la hora adelantado 10 segundos. **Síntoma:** la restauración termina sin error y la tabla tiene 2 filas en lugar de 708. **Hipótesis rivales:** (a) el archivo tiene el borrado antes de lo previsto; (b) el objetivo apuntó a un punto posterior. **Prueba:** imprime el último LSN aplicado (703) y compáralo con el del borrado (700). **Causa:** el desfase de 10 segundos equivale a 3 o 4 transacciones. **Corrección:** pedir el LSN 699, obtenido del registro de auditoría. **Regresión:** una prueba que restaura con desfases de -40 a +40 segundos y exige que, si el objetivo es un LSN, el resultado no cambie, y que si es una marca de tiempo, avise cuando el último LSN supere el del incidente conocido.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| La restauración incluye el error | Objetivo por hora con desfase de reloj | Pedir el LSN o el identificador de transacción |
| Se pierde más trabajo del esperado al volver | Se restauró a antes del error sin copiar lo posterior | Restaurar en una base aparte y copiar de vuelta lo válido |
| La recuperación se detiene antes del objetivo | Hueco o suma incorrecta en el archivo | Revisar el archivo, restaurar el tramo desde otra copia o aceptar el punto alcanzado |
| La recuperación tarda más de lo previsto | Copias base muy espaciadas | Ajustar la frecuencia al tiempo de recuperación aceptado |
| Se pierde un segmento tras perder el servidor | Segmento parcial sin enviar | Plazo de envío (`archive_timeout`) o archivado por transacción |

## Entorno y archivos clave

```text
work/SE-P29-C014/
├── README.md
├── produccion.py
├── recuperar.py
└── evidence/recuperacion-log.md
```

El `README` declara plataforma, versión de Python y de SQLite, semillas (2941 y 2942) y comandos. El experimento es `scripts/experiments_part29_amp.py recuperacion`; los recuentos fueron idénticos en CPython 3.12.9 con SQLite 3.45.3 (Windows 11) y en CPython 3.12.3 con SQLite 3.45.1 (Ubuntu bajo WSL2), incluidos los tamaños de las copias en bytes. No se mide tiempo de reloj.

## Seguridad, ética y accesibilidad

- un archivo de transacciones contiene todo lo que se escribió, incluidos datos personales: protégelo con los mismos controles que la base y cifra sus copias;
- restaurar a un punto anterior puede resucitar datos que alguien pidió borrar: vuelve a aplicar los borrados del ciclo de vida después de restaurar y registra que lo hiciste;
- no restaures sobre producción sin una base aparte y una comparación: un error humano en la restauración es peor que el original;
- la suma CRC32 detecta alteraciones accidentales y no manipulaciones: si el archivo puede ser atacado, usa una firma o un registro de solo adiciones con otro control de acceso;
- describe cada figura con texto y valores rotulados, no solo con color, para que el informe de un incidente sea legible con un lector de pantalla.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «restaura la base a antes del incidente» suele aceptar una hora dicha por una persona, restaurar sobre la base viva y declarar que funcionó porque no hubo errores. Pídele que trabaje en una base aparte, que identifique el LSN del último registro bueno, que compare las huellas con las de producción antes del borrado y que diga qué transacciones posteriores se pierden y cuáles efectos externos no se deshacen. Revisa especialmente que no sustituya el objetivo por una hora de un reloj sin comprobar el desfase: es el mismo defecto que dejó la tabla con 2 filas en lugar de 708.

## Transferencia

Traslada el experimento a otro de los dominios persistentes (por ejemplo, un servicio de reservas ficticio): cambia la tabla, el accidente (una actualización masiva en lugar de un borrado) y la tasa de transacciones, y conserva el procedimiento de restaurar con huella, medir transacciones a repetir y perdidas, romper el archivo y desfasar el reloj. La transferencia está lograda cuando explicas qué dependía de las 1 000 transacciones y de los 2,97 segundos de media y qué es un principio general de la recuperación a un punto.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de por qué se necesita una copia y un archivo y de por qué el punto se elige |
| corrección | huellas, transacciones repetidas y perdidas, LSN alcanzado reproducibles con las semillas |
| diseño | frecuencia de copia, tamaño de segmento y tipo de objetivo justificados por una pérdida aceptada |
| diagnóstico | reproducción de la restauración que incluye el error con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se probó: motor real, tiempo de restauración, efectos externos y manipulación |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- [PostgreSQL: archivado continuo y recuperación a un punto en el tiempo](https://www.postgresql.org/docs/current/continuous-archiving.html) — copia base más archivo y objetivos de recuperación; autoridad: PostgreSQL Global Development Group.
- [PostgreSQL: WAL — introducción](https://www.postgresql.org/docs/current/wal-intro.html) — el registro anticipado reconstruye el estado; autoridad: PostgreSQL Global Development Group.
- [PostgreSQL: configuración del WAL](https://www.postgresql.org/docs/current/runtime-config-wal.html) — `archive_timeout` y archivado; autoridad: PostgreSQL Global Development Group.
- [SQLite: API de copia en línea](https://www.sqlite.org/backup.html) — copia consistente de una base en uso; autoridad: proyecto SQLite.
- [SQLite: registro de escritura anticipada](https://www.sqlite.org/wal.html) — marcos y puntos de control; autoridad: proyecto SQLite.
- [Litestream: cómo funciona](https://litestream.io/how-it-works/) — replicación del WAL de SQLite para restaurar; autoridad: proyecto Litestream (producto; no se ejecutó).
- [Python: sqlite3](https://docs.python.org/3/library/sqlite3.html) — `serialize` y `deserialize`; autoridad: Python Software Foundation.
- Mohan, C. et al., «ARIES: A Transaction Recovery Method Supporting Fine-Granularity Locking and Partial Rollbacks Using Write-Ahead Logging», ACM TODS 17(1), 1992 (enlace no verificado: el DOI devolvió 403 a una solicitud automatizada; búscalo por título) — base teórica de la recuperación con registro; autoridad: ACM.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real. Los enlaces con dirección se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron 200; la referencia de ACM se cita por título porque su enlace devolvió 403 y no pudo verificarse en esta ejecución.

## Límites y siguiente paso

Se ejecutaron cinco experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con recuentos idénticos. No se usó el archivado de ningún motor real, ni almacenamiento externo, ni tiempo de restauración, ni transacciones dependientes del reloj o de valores aleatorios; el archivo se simula en listas y la integridad es una suma CRC32. El bloque continúa con `SE-P29-C015`, el taller que ensaya una migración peligrosa, y con `SE-P29-C016`, el proyecto que reúne la capa de datos recuperable.

## Glosario

- **[recuperación a un punto en el tiempo (PITR)](../../../glosario/entradas/r/recuperacion-a-un-punto-en-el-tiempo.md):** restauración de una copia base y repetición de un archivo de transacciones hasta un objetivo.
- **[segmento](../../../glosario/entradas/s/segmento.md):** tramo del archivo de transacciones que se envía al almacén cuando está completo o vence un plazo.
- **[determinismo](../../../glosario/entradas/d/determinismo.md):** propiedad de una transacción de producir el mismo efecto cada vez que se repite desde el mismo estado.
- **[objetivo de recuperación](../../../glosario/entradas/o/objetivo-de-recuperacion.md):** LSN, transacción o hora hasta el que se repite el archivo.
- **[desfase de reloj](../../../glosario/entradas/d/desfase-de-reloj.md):** diferencia entre la hora que da una persona o un sistema y la que asignó la base.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Archivo de transacciones](../../../glosario/entradas/a/archivo-de-transacciones.md) · [Copia base](../../../glosario/entradas/c/copia-base.md) · [Desfase de reloj](../../../glosario/entradas/d/desfase-de-reloj.md) · [Determinismo](../../../glosario/entradas/d/determinismo.md) · [Huella](../../../glosario/entradas/h/huella.md) · [LSN](../../../glosario/entradas/l/lsn.md) · [Objetivo de punto de recuperación](../../../glosario/entradas/o/objetivo-de-punto-de-recuperacion.md) · [Objetivo de recuperación](../../../glosario/entradas/o/objetivo-de-recuperacion.md) · [Recuperación a un punto en el tiempo](../../../glosario/entradas/r/recuperacion-a-un-punto-en-el-tiempo.md) · [Segmento](../../../glosario/entradas/s/segmento.md).

---

[← SE-P29-C013 — Series temporales y búsqueda](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md) · [↑ Parte 29](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P29-C014.html) · [SE-P29-C015 — Taller: corregir una migración peligrosa →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/se-p29-c015-taller-corregir-una-migracion-peligrosa/README.md)
