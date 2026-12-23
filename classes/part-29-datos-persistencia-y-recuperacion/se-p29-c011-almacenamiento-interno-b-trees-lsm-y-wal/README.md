# SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL

[← SE-P29-C010 — Privacidad, retención y ciclo de vida del dato](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md) · [↑ Parte 29](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P29-C011.html) · [SE-P29-C012 — Optimización de consultas y planes de ejecución →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de tratar «guardar un dato» como una sola operación y puedas explicar qué ocurre entre la llamada de la aplicación y los bytes en disco: qué estructura ordena los datos, cuántos bytes se escriben por cada byte que el usuario inserta, qué registro permite recuperarse de una caída y qué se pierde si ese registro no se sincroniza. Debes poder elegir entre un almacén de páginas en el sitio (B-tree) y uno que solo añade y compacta (LSM) por las preguntas que cada uno abarata, y decir qué pérdida acepta cada política de sincronización.

**Por qué aparece aquí.** Las clases `SE-P29-C005` y `SE-P29-C009` midieron lo que un índice cobra a las escrituras y lo que tarda una restauración, pero trataron el motor como una caja. Esta clase abre la caja: explica por qué un índice cobra, por qué una copia en uso puede salir inconsistente y por qué existe un registro anticipado. Es una ampliación del bloque: aporta el mecanismo que las clases siguientes (`SE-P29-C012` a `SE-P29-C014`) suponen.

**Error conceptual que debe corregir.** Creer que una inserción de 100 bytes escribe 100 bytes y que «confirmado» significa «en disco». Un B-tree reescribe una página entera por cada registro, un LSM reescribe cada entrada varias veces al compactar y una confirmación que no esperó a la sincronización puede perderse con la corriente.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántos bytes escribe un B-tree por byte insertado y cuántas páginas lee una búsqueda; luego mides el árbol con claves aleatorias y crecientes, comparas dos políticas de compactación de un LSM con y sin filtro de Bloom, simulas doscientas caídas con cuatro políticas de sincronización de un registro con bytes reales, y por último miras los marcos que escribe el WAL de SQLite con mil confirmaciones y con una.

**Evidencia de aprendizaje.** `almacenamiento-log.md` con la tabla de amplificaciones del B-tree y del LSM, la altura según el número de hijos, las pérdidas por política de sincronización, los marcos de SQLite y una nota que diga qué estructura elegirías para el registro de entregas de la plataforma y qué política de sincronización aceptarías.

**Límite de la conclusión.** El B-tree, el LSM y el registro son implementaciones mínimas del autor (unas 250 líneas) y no reproducen un motor real: no hay concurrencia, ni caché de páginas, ni borrados, ni particiones de claves. Los registros de 100 bytes y las páginas de 4 096 bytes son supuestos. Los marcos de SQLite dependen de su versión. Nada mide tiempo ni compara productos.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [SQLite: formato de archivo](https://www.sqlite.org/fileformat2.html) | Documenta que tablas e índices se guardan en árboles B de páginas de tamaño fijo y cómo se dividen las páginas. | No fija la ocupación media ni la altura de un árbol concreto. |
| Bayer y McCreight, [«Organization and Maintenance of Large Ordered Indexes»](https://doi.org/10.1007/BF00288683) (Acta Informatica 1, 1972) | Origen del árbol B: nodos de tamaño de página con un número mínimo y máximo de claves, balanceados por división. | No describe la variante B+tree con hojas enlazadas que implementa la clase. |
| O'Neil et al., [«The Log-Structured Merge-Tree (LSM-Tree)»](https://doi.org/10.1007/s002360050048) (Acta Informatica 33, 1996) | Propone acumular escrituras en memoria y fusionarlas por lotes en estructuras ordenadas para reducir el costo por escritura. | No contiene las políticas de compactación de los motores actuales. |
| [LevelDB: notas de implementación](https://github.com/google/leveldb/blob/main/doc/impl.md) | Describe una memtabla, un registro de escritura y archivos ordenados que se compactan por niveles. | Describe un producto, no una propiedad general de todo LSM. |
| [RocksDB: compactación](https://github.com/facebook/rocksdb/wiki/Compaction) | Distingue compactación por niveles y escalonada (universal) y su efecto en la amplificación de escritura, de lectura y de espacio. | No da cifras transferibles a otra carga. |
| [SQLite: registro de escritura anticipada](https://www.sqlite.org/wal.html) | Explica que el WAL añade marcos y que un punto de control los devuelve a la base. | No es el único diseño de registro posible. |
| [PostgreSQL: introducción al WAL](https://www.postgresql.org/docs/current/wal-intro.html) | Establece que los cambios se registran antes de aplicarse a las páginas de datos y que el registro basta para recuperarse tras una caída. | No describe el comportamiento de un disco que ignora la sincronización. |

## Antes de empezar

Recupera `SE-P29-C005` y `SE-P29-C009`: un índice acelera lecturas y cobra escrituras, y una copia del archivo de una base en uso puede salir inconsistente. La pregunta activa es: **si el usuario inserta 100 bytes, ¿cuántos bytes se escriben de verdad y cuáles se pierden si el servidor se apaga en este instante?**

## Prerrequisitos

- Haber completado `SE-P29-C005` y `SE-P29-C009`, o poder explicar qué es un índice y qué es una copia consistente.
- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar (`bisect`, `hashlib`, `struct`, `zlib`, `sqlite3`).
- Saber qué es una búsqueda binaria y una lista ordenada.
- Saber que una escritura confirmada por el sistema operativo puede seguir en una memoria intermedia hasta que se sincroniza (`fsync`).

## Problema auténtico

La plataforma de entregas guarda 50 000 entregas de unos 100 bytes cada una y espera crecer. Un jueves, el equipo cambia el disco por uno con menos ciclos de escritura y descubre en la hoja de datos que el contrato cubre una cantidad fija de bytes escritos. Alguien pregunta cuántos bytes escribe la base por cada entrega nueva y nadie lo sabe. Otra persona propone un almacén «solo de adiciones» que dice ser más rápido, y una tercera pregunta qué pasa con las entregas confirmadas en el último segundo si se corta la corriente. Las tres preguntas tienen respuesta numérica y ninguna es «depende».

## Objetivos observables

Al terminar podrás:

1. insertar claves en un B+tree mínimo y medir su altura, su ocupación y los bytes escritos por byte de usuario con claves aleatorias y crecientes;
2. explicar por qué una división de página mantiene el árbol balanceado y por qué cuadruplicar los hijos por nodo quita niveles solo al principio;
3. comparar dos políticas de compactación de un LSM por su amplificación de escritura y de espacio y mostrar qué ahorra un filtro de Bloom;
4. escribir un registro con longitud y suma de comprobación, recuperarlo tras un corte y explicar por qué la recuperación se detiene en el primer registro inválido;
5. cuantificar las confirmaciones perdidas con distintas políticas de sincronización y decir cuál aceptarías para una tarea concreta.

## Mapa conceptual

![Diagrama de flujo con 6 pasos. Recorrido: «Escritura de la aplicación»; luego «Registro anticipado»; luego «Memoria: páginas sucias o memtabla»; luego «B-tree: páginas en el sitio» y «LSM: corridas ordenadas»; luego «Lectura por páginas».](../../../site/assets/figures/mermaid-5c567e1090.svg)

El mapa se lee de izquierda a derecha: la escritura llega primero al registro y a la memoria, y de allí baja a disco por un camino de páginas en el sitio o de corridas que se fusionan. La flecha de recuperación vuelve del registro a la memoria porque eso es lo que hace tras una caída. El mapa no dice cuál estructura es mejor: cada una cobra en un lugar distinto.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| B-tree y B+tree | Una búsqueda cuesta tantas páginas como niveles; una inserción reescribe una página entera. | Altura, ocupación y bytes escritos por byte |
| División de páginas y ocupación | Las claves aleatorias dejan las hojas al 69 % y las crecientes al 100 %. | Ocupación con dos órdenes de inserción |
| LSM y compactación | Reescribir menos (escalonada) guarda más copias; guardar menos reescribe más. | Amplificación de escritura y de espacio |
| Filtro de Bloom | Evita consultar corridas que no contienen la clave. | Corridas consultadas con y sin filtro |
| Registro anticipado y sincronización | Decide cuánto se pierde en una caída y cuánto cuesta cada confirmación. | Pérdidas en 200 caídas simuladas |

## Conceptos y decisiones

### 1. B-tree: páginas, hijos y altura

Un B-tree guarda las claves ordenadas en nodos del tamaño de una página de disco. Un nodo interno contiene separadores y punteros a hijos; una hoja contiene los registros (en la variante B+tree que implementa la clase, las hojas se enlazan entre sí). Buscar una clave es bajar de la raíz a una hoja eligiendo en cada nodo el hijo cuyo rango la contiene, así que cuesta tantas páginas como niveles tiene el árbol. La altura crece con el logaritmo del número de claves en base el número de hijos: con 4 096 bytes por página y claves y punteros de 16 bytes caben 256 hijos por nodo interno y 40 registros de 100 bytes por hoja. Con 50 000 claves el árbol tiene 3 niveles y una búsqueda lee 3 páginas. La razón de usar nodos anchos es que leer una página de disco cuesta casi lo mismo si trae 2 claves que si trae 256; el límite es que el ancho deja de ayudar cuando la raíz ya distingue todas las hojas, como muestra la primera figura.

![Barras con las páginas leídas para localizar una clave entre 50 000 según los hijos por nodo: 8 con 4 hijos, 4 con 16 y 3 con 64, 256 y 1 024.](../../../content/part-29/figures/se-p29-c011-paginas-leidas-segun-el-numero-de-hijos.svg)

**Cómo leer la figura.** Cada barra es la altura del árbol, que es el número de páginas que lee una búsqueda. Pasar de 4 a 16 hijos por nodo quita cuatro niveles; de 16 a 64 quita uno; de 64 a 1 024 no quita ninguno, porque con 50 000 claves y hojas de 40 registros hay unas 1 800 hojas y un nodo de 64 hijos ya las reparte en dos niveles internos. **Dónde deja de valer:** con 50 000 claves; con mil millones de claves la altura sería mayor y esta medida no la verifica. Tampoco cuenta la caché: en un motor real, la raíz y los nodos internos suelen estar en memoria y una búsqueda toca disco una o dos veces.

### 2. División de páginas y ocupación

Cuando una hoja se llena, el árbol la divide en dos, sube un separador al padre y, si el padre también se llena, lo divide a su vez. Esa es la causa de que el árbol esté siempre balanceado: crece por la raíz, no por una rama. También es la causa de que las hojas no estén llenas: tras una división cada mitad queda al 50 %. Con 50 000 claves aleatorias el experimento dejó 1 799 hojas con una ocupación media del 69,5 %; con claves crecientes, donde el árbol no divide por la mitad sino que abre una hoja nueva al final, quedaron 1 250 hojas al 100 %. Un tercio de las páginas de un índice sobre claves aleatorias es espacio vacío, y esa es la razón de que un identificador que crece con el tiempo sea más económico que uno aleatorio como clave primaria. La decisión no es gratuita: las claves crecientes concentran todas las inserciones en la última hoja, lo que en un motor concurrente es un punto de contención que esta clase no mide.

### 3. Escrituras en el sitio y amplificación

Un B-tree modifica páginas donde están. Insertar un registro de 100 bytes modifica una hoja de 4 096 bytes, y si hubo división modifica además la hoja nueva y el padre. Sin agrupar, cada inserción escribió 1,07 páginas de media (43,9 bytes por byte de usuario con claves aleatorias; 43,0 con crecientes). La forma de reducirlo es no volcar la página en cada operación: un punto de control escribe una vez cada página sucia aunque se haya modificado muchas veces. Con claves crecientes basta agrupar 100 operaciones para que el costo caiga a 1,86 bytes por byte, porque todas modifican la misma hoja; con claves aleatorias cada operación toca una hoja distinta y hacen falta 10 000 operaciones por punto de control para bajar a 4,4. La contrapartida es que lo que está en memoria y no se ha volcado se pierde en una caída, y por eso el B-tree no puede prescindir del registro anticipado que se explica más abajo.

![Barras agrupadas con los bytes escritos por byte de usuario según cada cuánto se vuelcan las páginas: 43,9 con claves aleatorias y 43,0 con crecientes si se vuelca cada operación; 4,4 y 1,0 si se vuelca cada 10 000.](../../../content/part-29/figures/se-p29-c011-bytes-escritos-por-byte-de-usuario.svg)

**Cómo leer la figura.** Cada grupo es un intervalo de volcado; el coral son claves aleatorias y el turquesa, crecientes. La brecha entre las dos series en el segundo grupo (38,8 frente a 1,9) es el efecto de la localidad: las claves crecientes comparten página y las aleatorias no. Las barras del primer grupo valen unas 43 veces lo insertado porque se escribe una página de 4 096 bytes para guardar 100. **Dónde deja de valer:** no cuenta el registro anticipado (que añade unos 108 bytes por operación), ni el sistema de archivos, ni los discos que escriben por bloques mayores; y los 4 096 y 100 bytes son supuestos del autor.

### 4. LSM: memtabla, corridas y compactación

Un árbol de fusión estructurado (LSM) evita reescribir páginas: las escrituras se acumulan en una tabla ordenada en memoria (la memtabla) y, cuando está llena, se vuelcan de una vez como una corrida inmutable ordenada en disco. Cada put cuesta una inserción en memoria y, cuando le toca, una escritura secuencial. El precio se paga en las lecturas, porque una clave puede estar en cualquiera de las corridas (la más reciente gana), y en la compactación, que fusiona corridas para acotar su número y descartar versiones viejas. El experimento hizo 50 000 puts sobre 25 000 claves posibles con una memtabla de 1 000 entradas y comparó dos políticas. La escalonada fusiona cuatro corridas del mismo nivel en una del siguiente: escribió 2,60 entradas por put (3,60 contando el registro anticipado), dejó 5 corridas y guardó 36 923 entradas para 21 606 claves vivas, un 71 % de espacio de más. La de una sola corrida por nivel con factor 10 reescribe el nivel entero en cada fusión: 6,74 entradas por put (7,74 con registro), 2 corridas y 28 315 entradas guardadas, un 31 % de espacio de más.

![Barras agrupadas con la amplificación de escritura, la amplificación de escritura con registro y la amplificación de espacio de dos políticas de compactación: 2,60, 3,60 y 1,71 la escalonada; 6,74, 7,74 y 1,31 la de una corrida por nivel.](../../../content/part-29/figures/se-p29-c011-amplificacion-de-escritura-y-espacio-lsm.svg)

**Cómo leer la figura.** Cada grupo es una política y cada barra, una razón entre entradas físicas y entradas de usuario (o claves vivas, para el espacio). Ninguna política gana en las tres barras: la escalonada tiene la escritura baja y el espacio alto; la de niveles, al revés. Es la tensión que la documentación de RocksDB describe como la elección entre amplificación de escritura, de lectura y de espacio. **Dónde deja de valer:** 50 000 escrituras sobre 25 000 claves, sin borrados ni lecturas concurrentes. Con un patrón de claves nuevas (sin sobrescrituras) no hay versiones viejas que descartar y el espacio no se amplifica. Los parámetros 4 y 10 son los del autor.

### 5. Leer en un LSM: corridas y filtro de Bloom

Para leer una clave en un LSM hay que consultar las corridas de la más reciente a la más antigua hasta encontrarla, y para decir que una clave no existe hay que consultarlas todas. Con la política escalonada, una clave ausente obligó a mirar 5,0 corridas y 56 comparaciones; con una corrida por nivel, 2,0 y 29. Un filtro de Bloom por corrida (10 bits por clave y 7 funciones de dispersión) responde «seguro que no está» o «quizá esté»: con él, la búsqueda de una clave ausente consultó 0,05 corridas de media en la escalonada (0,018 en la de niveles) y la de una clave presente, 1,04 (1,006). La razón es que un filtro nunca tiene falsos negativos y sus falsos positivos son raros con 10 bits por clave; el costo es 1,25 bytes por clave guardada. El filtro no ayuda con rangos ni prefijos, porque solo responde por claves enteras.

![Barras agrupadas con las corridas consultadas por búsqueda con y sin filtro de Bloom: 5,0 y 0,05 para una clave ausente en la política escalonada, 3,53 y 1,04 para una presente; 2,0 y 0,02 y 1,62 y 1,01 en la de niveles.](../../../content/part-29/figures/se-p29-c011-corridas-consultadas-con-y-sin-filtro.svg)

**Cómo leer la figura.** Cada pareja de barras es una situación de lectura; la coral es sin filtro y la turquesa, con él. La caída más grande está en las claves ausentes de la política escalonada, que sin filtro paga el peor caso (5 corridas) y con él casi nada. Las claves presentes mejoran menos porque ya se detenían en cuanto la encontraban. **Dónde deja de valer:** la medida cuenta corridas consultadas y comparaciones, no lecturas de disco ni caché; los 10 bits por clave dan una tasa de falsos positivos baja pero no nula (0,0375 corridas de más por búsqueda presente en la escalonada), y esos casos cuestan una lectura de más.

### 6. Registro anticipado: qué se pierde y cuándo

Una caída borra la memoria. Si las páginas sucias del B-tree o la memtabla del LSM solo existen allí, lo confirmado desde el último volcado se pierde. El registro anticipado (WAL) lo evita con una regla: antes de modificar el estado, se añade al final de un archivo un registro de la operación; tras una caída, se repite el registro y el estado se reconstruye. Cada registro lleva su longitud y una suma de comprobación para distinguir el último registro entero de uno cortado por la caída: la recuperación lee mientras los registros sean válidos y se detiene en el primero que no lo sea. Esa detención es deliberada: lo que sigue a un registro dañado puede depender de él, así que no se aplica. Con 2 000 commits y 200 caídas simuladas, la recuperación produjo un prefijo válido en las 200, y con un byte alterado en el registro 1 200 se detuvo ahí y dejó sin aplicar 799 registros válidos posteriores.

![Barras agrupadas con las confirmaciones perdidas en 200 caídas de 2 000 commits: sin registro 499 de media y 991 como máximo; sincronizando cada commit 0 y 0; cada 10 commits 2,7 y 9; cada 100 commits 25,2 y 87.](../../../content/part-29/figures/se-p29-c011-confirmaciones-perdidas-segun-el-fsync.svg)

**Cómo leer la figura.** Cada grupo es una política de sincronización con su número de `fsync` entre paréntesis; las dos barras son la pérdida media y la máxima de confirmaciones que la aplicación ya había dado por buenas. Sin registro se pierde la memtabla entera de 1 000 entradas (499 de media). Sincronizar cada commit no pierde nada y cuesta 2 000 sincronizaciones; hacerlo cada 100 cuesta 20 y puede perder hasta 99. **Dónde deja de valer:** el modelo supone que el disco cumple la sincronización; un disco con caché que miente sobre ella invalida cualquier política. Si la aplicación confirma solo después de sincronizar (confirmación de grupo), la pérdida es 0 en todas las filas y el costo pasa a ser la espera, de hasta 99 commits en la última.

### 7. El WAL real de SQLite

SQLite en modo WAL no reescribe la base en cada commit: añade marcos (una página modificada con su cabecera) a un archivo aparte y un punto de control los devuelve después a la base. Con `PRAGMA wal_autocheckpoint=0` y 1 000 inserciones confirmadas una a una (SQLite 3.45.3, páginas de 4 096 bytes), el WAL acumuló 1 049 marcos; con las mismas 1 000 inserciones en una sola transacción, 27, el tamaño de la base final. Cada commit del primer caso reescribió la última página de la tabla, y esa es la forma en que un motor real paga la misma amplificación por página que midió el B-tree de la clase. Que el número exacto dependa de la versión es un aviso: lo transferible es la proporción de 39 a 1 entre confirmar una a una y agrupar, no los 1 049.

## Definiciones de trabajo

- **[página](../../../glosario/entradas/p/pagina.md):** unidad de tamaño fijo (aquí 4 096 bytes) que el almacén lee y escribe de una vez.
- **[amplificación de escritura](../../../glosario/entradas/a/amplificacion-de-escritura.md):** bytes escritos al medio dividido por bytes que el usuario entregó.
- **[memtabla](../../../glosario/entradas/m/memtabla.md):** tabla ordenada en memoria que acumula las escrituras de un LSM antes de volcarlas.
- **[corrida](../../../glosario/entradas/c/corrida.md):** archivo ordenado e inmutable que resulta de un volcado o de una compactación.
- **[compactación](../../../glosario/entradas/c/compactacion.md):** fusión de corridas que descarta versiones sobrescritas y acota su número.
- **[registro anticipado (WAL)](../../../glosario/entradas/r/registro-anticipado.md):** archivo de solo adiciones en el que cada cambio se anota antes de aplicarse al estado.
- **[punto de control](../../../glosario/entradas/p/punto-de-control.md):** momento en que las páginas sucias se vuelcan y el registro anterior deja de ser necesario.

Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El fragmento escribe cinco registros con longitud y suma de comprobación, simula un corte que deja el último a medias y lee lo que sobrevive. Antes de ejecutarlo, predice cuántos registros recupera de cada copia.

```python
import struct, zlib

def reg(n):
    c = f"{n:04d}".encode()
    return struct.pack("<II", len(c), zlib.crc32(c)) + c

log = b"".join(reg(i) for i in range(5))
cortado = log[: len(log) - 3]            # la caída deja el último registro a medias

def leer(b):
    pos, ok = 0, []
    while pos + 8 <= len(b):
        n, crc = struct.unpack_from("<II", b, pos)
        c = b[pos + 8 : pos + 8 + n]
        if len(c) < n or zlib.crc32(c) != crc:
            break                         # primer registro inválido: se detiene
        ok.append(int(c))
        pos += 8 + n
    return ok

print(len(log), leer(log), leer(cortado))
```

Resultado: `60 [0, 1, 2, 3, 4] [0, 1, 2, 3]`. El archivo de 60 bytes se lee entero; el cortado devuelve los cuatro registros completos y descarta el quinto. Sin la longitud y la suma, el quinto se leería como un valor cualquiera.

## Ejemplo profesional

La plataforma guarda sus entregas en un almacén de páginas con índice y su registro de eventos de auditoría (alta de entregas, cambios de nota) en un archivo de solo adiciones. Para las entregas elige un B-tree porque lee por clave y por rango más de lo que escribe; para auditoría, que escribe sin parar y se lee rara vez, un registro que solo añade. La sincronización se decide por tarea: la nota de un estudiante se confirma tras sincronizar, y el contador de visitas del panel puede perder los últimos segundos y se sincroniza cada 100 eventos. La decisión queda escrita con la pérdida máxima aceptada, no con un adjetivo.

## Práctica guiada

1. Predice la altura de un árbol de 50 000 claves con 256 hijos y 40 registros por hoja; ejecuta `python scripts/experiments_part29_amp.py almacenamiento` y compara.
2. Cambia el tamaño de página a 8 192 bytes (hojas de 80 y 512 hijos) y calcula de nuevo los bytes por byte de usuario sin volcado agrupado; explica por qué sube.
3. Ejecuta el LSM con memtabla de 250 y de 4 000 entradas y observa cómo cambian la amplificación y el número de corridas.
4. Cambia los bits por clave del filtro de Bloom de 10 a 4 y cuenta los falsos positivos de claves ausentes.
5. Altera un byte en el medio del registro del ejemplo mínimo y comprueba dónde se detiene la lectura.
6. Repite los marcos del WAL de SQLite con 100 y con 10 000 inserciones y calcula la proporción entre confirmar una a una y agrupar.
7. Entrega `almacenamiento-log.md` y pide a otra persona que prediga la pérdida de la política «sincronizar cada 50 commits».

## Ejercicios

1. **B-tree:** dibuja la división de una hoja de 4 claves máximo al insertar la quinta y explica qué página queda escrita además de la hoja.
2. **Amplificación:** calcula los bytes escritos por byte de usuario si cada registro mide 1 000 bytes en páginas de 4 096 y explica por qué mejora.
3. **LSM:** con memtabla de 1 000 y factor 10, calcula cuántas veces se reescribe una entrada que llega al tercer nivel y compáralo con el experimento.
4. **Registro:** diseña el formato de un registro que detecte, además de un corte, que dos registros se intercambiaron de lugar.
5. **Decisión:** para la tabla de notas, el contador de visitas y el historial de auditoría de la plataforma, elige estructura y política de sincronización y justifica la pérdida aceptada.

## Reto verificable

Entrega `almacenamiento-log.md` con la tabla de amplificaciones, la altura según el número de hijos, las pérdidas por política y los marcos de SQLite, más la elección justificada para tres tablas de la plataforma. Se aprueba si otra persona reproduce las cifras con las mismas semillas y puede decir qué cambiaría tu elección si la carga fuera de lecturas por rango. No se aprueba por afirmar que un diseño «es más rápido»: debe indicar qué amplificación reduce y cuál aumenta.

## Caso conductor

La plataforma de entregas ya tiene modelo, restricciones, índices, migraciones, réplicas, cachés, copias y ciclo de vida (`SE-P29-C001` a `SE-P29-C010`). Ahora puede explicar por qué un índice cobra a las escrituras: cada índice es otro B-tree con su propia página sucia por inserción. Recupera `SE-P29-C009`: la copia en caliente salió inconsistente porque el archivo cambiaba mientras se copiaba; con lo aprendido, sabes que lo que cambia son páginas y marcos del registro. Cambia después una decisión, el tamaño del registro de entrega de 100 a 1 000 bytes, y revisa qué amplificaciones se modifican.

## Preguntas frecuentes

### ¿Un LSM siempre escribe más rápido que un B-tree?

No. Convierte escrituras aleatorias en secuenciales, lo que ayuda en discos donde la escritura secuencial es mucho más barata, pero reescribe cada entrada varias veces al compactar: 2,60 y 6,74 entradas por put en el experimento, frente a una página por inserción del B-tree. Y paga en lecturas. La clase mide recuentos, no tiempo, y no puede afirmar cuál es más rápido en un disco concreto.

### ¿Hace falta registro anticipado si el almacén es un LSM?

Sí, si se quiere conservar lo que está en la memtabla. El experimento muestra 499 confirmaciones perdidas de media sin registro. La alternativa es aceptar esa pérdida, como hace una caché, y declararla.

### ¿Por qué no sincronizar siempre cada commit?

Porque cada sincronización espera al medio: 2 000 sincronizaciones frente a 20 en el experimento. La decisión es qué pérdida acepta cada tarea: un pago no, un contador de visitas sí. Agrupar confirmaciones y responder tras sincronizar el grupo recupera parte del rendimiento sin perder nada.

### ¿La altura de 3 significa tres lecturas de disco?

No necesariamente. Los niveles superiores caben en memoria y se leen de la caché de páginas; una búsqueda toca disco una o dos veces. La altura es el máximo de páginas distintas, no un costo medido.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **un registro cortado se interpreta como válido**. Quita del ejemplo mínimo la comprobación `len(c) < n or zlib.crc32(c) != crc` y lee el archivo cortado. **Síntoma:** con el archivo cortado a 57 bytes, la lista trae un quinto elemento falso (`[0, 1, 2, 3, 0]`) en lugar de detenerse en cuatro. **Hipótesis rivales:** (a) el corte cayó en la cabecera; (b) el corte cayó en el cuerpo. **Prueba:** corta el archivo en cada posición de 0 a 60 y cuenta cuántos cortes producen un registro falso sin la comprobación y cuántos con ella: en el ejemplo, 17 de 61 sin la comprobación y 0 con ella. **Causa:** sin longitud ni suma, un registro parcial es indistinguible de uno completo. **Corrección:** restaurar la comprobación. **Regresión:** una prueba que corta el archivo en las 61 posiciones y exige que la lectura devuelva siempre un prefijo de la secuencia original.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| El disco se desgasta más de lo previsto | Amplificación de escritura ignorada: una página por registro | Medir bytes escritos por byte de usuario y agrupar volcados |
| Un índice sobre un identificador aleatorio ocupa más de lo esperado | Hojas al 69 % tras divisiones | Preferir claves que crecen o aceptar el espacio |
| Las lecturas de claves ausentes son lentas en un LSM | Se consultan todas las corridas | Filtro de Bloom por corrida |
| Se pierden confirmaciones tras una caída | Se confirmó antes de sincronizar | Confirmar tras sincronizar el grupo o declarar la pérdida |
| La recuperación se detiene antes de lo esperado | Un registro dañado en medio del registro | Alertar y restaurar desde una copia; no saltar el registro |

## Entorno y archivos clave

```text
work/SE-P29-C011/
├── README.md
├── btree.py
├── lsm.py
├── wal.py
└── evidence/almacenamiento-log.md
```

El `README` declara plataforma, versión de Python, versión de SQLite, semillas (2911, 2912, 2913 y 2914) y comandos. El experimento es `scripts/experiments_part29_amp.py almacenamiento`; los recuentos fueron idénticos en CPython 3.12.9 con SQLite 3.45.3 (Windows 11) y en CPython 3.12.3 con SQLite 3.45.1 (Ubuntu bajo WSL2), incluidos los 1 049 y 27 marcos del WAL de SQLite. No se mide tiempo de reloj.

## Seguridad, ética y accesibilidad

- usa registros sintéticos: un registro anticipado conserva todo lo que se escribió, incluidos datos personales que luego se «borran» de la tabla (véase `SE-P29-C010`);
- protege el archivo del registro con los mismos permisos que la base y cifra la copia si contiene datos sensibles;
- no confundas una suma de comprobación con una firma: CRC32 detecta cortes y errores accidentales, no manipulaciones;
- declara la pérdida máxima aceptada de cada tabla donde las personas afectadas puedan leerla, no solo en el código;
- documenta las figuras con texto y valores rotulados, no solo con color, para que el informe sea legible con un lector de pantalla.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «hazlo más rápido» o «elige la base de datos» tiende a responder con una etiqueta («usa un LSM, escribe más rápido») sin cifras. Pídele que declare qué amplificación cambia, que cuente páginas o entradas escritas antes y después con un experimento reproducible y que diga qué pérdida acepta su política de sincronización. Revisa especialmente si propone desactivar `fsync` o aumentar el intervalo de confirmación para ganar rendimiento sin decir qué confirmaciones puede perder: es el mismo defecto que dejó 25 confirmaciones perdidas de media en la política de cada 100.

## Transferencia

Traslada el experimento a otro de los dominios persistentes (por ejemplo, un servicio de reservas ficticio): cambia el tamaño del registro, el número de claves y la proporción de sobrescrituras, y conserva el procedimiento de medir amplificación de escritura, de espacio y pérdidas por política. La transferencia está lograda cuando explicas qué dependía de los 100 bytes y las páginas de 4 096 y qué es un principio general del almacenamiento.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de por qué una inserción de 100 bytes escribe una página y de qué paga cada estructura |
| corrección | amplificaciones, alturas y pérdidas reproducibles con las semillas |
| diseño | elección de estructura y de sincronización por tabla con pérdida aceptada declarada |
| diagnóstico | reproducción del registro cortado con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se probó: concurrencia, caché, discos reales y tiempos |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- [SQLite: formato de archivo de la base de datos](https://www.sqlite.org/fileformat2.html) — árboles B de páginas de tamaño fijo; autoridad: proyecto SQLite.
- Bayer, R. y McCreight, E., [«Organization and Maintenance of Large Ordered Indexes»](https://doi.org/10.1007/BF00288683), Acta Informatica 1(3), 1972 — origen del árbol B; autoridad: Springer.
- O'Neil, P., Cheng, E., Gawlick, D. y O'Neil, E., [«The Log-Structured Merge-Tree (LSM-Tree)»](https://doi.org/10.1007/s002360050048), Acta Informatica 33, 1996 — origen del LSM; autoridad: Springer.
- Comer, D., «The Ubiquitous B-Tree», ACM Computing Surveys 11(2), 1979 (enlace no verificado: el DOI devolvió 403 a una solicitud automatizada; búscalo por título) — panorama de las variantes del árbol B, entre ellas el B+tree; autoridad: ACM.
- Bloom, B. H., «Space/Time Trade-offs in Hash Coding with Allowable Errors», Communications of the ACM 13(7), 1970 (enlace no verificado: el DOI devolvió 403; búscalo por título) — filtro de Bloom; autoridad: ACM.
- Mohan, C. et al., «ARIES: A Transaction Recovery Method Supporting Fine-Granularity Locking and Partial Rollbacks Using Write-Ahead Logging», ACM TODS 17(1), 1992 (enlace no verificado: el DOI devolvió 403; búscalo por título) — registro anticipado y recuperación; autoridad: ACM.
- [LevelDB: notas de implementación](https://github.com/google/leveldb/blob/main/doc/impl.md) — memtabla, registro, archivos ordenados y compactación; autoridad: proyecto LevelDB.
- [RocksDB: compactación](https://github.com/facebook/rocksdb/wiki/Compaction) — compactación por niveles y escalonada; autoridad: proyecto RocksDB.
- [SQLite: registro de escritura anticipada](https://www.sqlite.org/wal.html) — marcos, puntos de control y modo WAL; autoridad: proyecto SQLite.
- [SQLite: confirmación atómica](https://www.sqlite.org/atomiccommit.html) — qué debe garantizar el medio de almacenamiento para que una confirmación sea atómica y durable; autoridad: proyecto SQLite.
- [PostgreSQL: WAL — introducción](https://www.postgresql.org/docs/current/wal-intro.html) — registrar antes de aplicar y recuperar tras una caída; autoridad: PostgreSQL Global Development Group.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real. Los enlaces con dirección se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron 200; las tres referencias de ACM se citan por título porque su enlace devolvió 403 a la solicitud automatizada y no pudo verificarse en esta ejecución.

## Límites y siguiente paso

Se ejecutaron cuatro experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con recuentos idénticos. No se midió tiempo, ni concurrencia, ni caché de páginas, ni discos; el B-tree no borra y el LSM no tiene tombstones; el registro simula cortes pero no un disco que ignora la sincronización. El bloque continúa con `SE-P29-C012`, que mira qué hace el motor con una consulta: cómo elige un plan sobre estas estructuras y cuándo se equivoca.

## Glosario

- **[hoja](../../../glosario/entradas/h/hoja.md):** nodo de un árbol B+ que contiene los registros y no tiene hijos.
- **[fanout](../../../glosario/entradas/f/fanout.md):** número máximo de hijos de un nodo interno.
- **[división](../../../glosario/entradas/d/division.md):** reparto de un nodo lleno en dos con un separador que sube al padre.
- **[amplificación de espacio](../../../glosario/entradas/a/amplificacion-de-espacio.md):** bytes guardados divididos por bytes de datos vivos.
- **[filtro de Bloom](../../../glosario/entradas/f/filtro-de-bloom.md):** estructura que dice «seguro que no» o «quizá sí» sobre la pertenencia de una clave.
- **[confirmación de grupo](../../../glosario/entradas/c/confirmacion-de-grupo.md):** técnica que sincroniza una vez para varias confirmaciones y responde a todas después.
- **[suma de comprobación](../../../glosario/entradas/s/suma-de-comprobacion.md):** valor calculado sobre unos bytes que permite detectar que cambiaron o se cortaron.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Amplificación de escritura](../../../glosario/entradas/a/amplificacion-de-escritura.md) · [Amplificación de espacio](../../../glosario/entradas/a/amplificacion-de-espacio.md) · [Compactación](../../../glosario/entradas/c/compactacion.md) · [Confirmación de grupo](../../../glosario/entradas/c/confirmacion-de-grupo.md) · [Corrida](../../../glosario/entradas/c/corrida.md) · [División](../../../glosario/entradas/d/division.md) · [Fanout](../../../glosario/entradas/f/fanout.md) · [Filtro de Bloom](../../../glosario/entradas/f/filtro-de-bloom.md) · [Hoja](../../../glosario/entradas/h/hoja.md) · [Memtabla](../../../glosario/entradas/m/memtabla.md) · [Página](../../../glosario/entradas/p/pagina.md) · [Punto de control](../../../glosario/entradas/p/punto-de-control.md) · [Registro anticipado](../../../glosario/entradas/r/registro-anticipado.md) · [Suma de comprobación](../../../glosario/entradas/s/suma-de-comprobacion.md).

---

[← SE-P29-C010 — Privacidad, retención y ciclo de vida del dato](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md) · [↑ Parte 29](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P29-C011.html) · [SE-P29-C012 — Optimización de consultas y planes de ejecución →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md)
