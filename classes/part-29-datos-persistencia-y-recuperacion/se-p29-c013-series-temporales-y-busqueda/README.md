# SE-P29-C013 — Series temporales y búsqueda

[← SE-P29-C012 — Optimización de consultas y planes de ejecución](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md) · [↑ Parte 29](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P29-C013.html) · [SE-P29-C014 — Recuperación a un punto en el tiempo →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que reconozcas cuándo una carga deja de encajar en tablas ordinarias con índices por valor y necesita una estructura pensada para ella: las series temporales (muchas muestras ordenadas por tiempo que casi nunca se modifican) y la búsqueda de texto (encontrar documentos por las palabras que contienen). Debes poder estimar cuánto ocupa una serie según cómo se codifique, decir qué etiquetas hacen explotar el número de series, elegir qué resumen conservar sin ocultar los incidentes y medir qué recupera y qué precisión tiene una búsqueda según cómo se normalicen las palabras.

**Por qué aparece aquí.** `SE-P29-C011` explicó cómo se guardan los datos y `SE-P29-C012` cómo se consultan; las dos suponían una consulta por valor. Esta clase sigue con dos cargas que rompen ese supuesto: una consulta por rango de tiempo sobre datos que solo se añaden, y una consulta por contenido, que ningún índice por valor resuelve. Es una ampliación del bloque, y comparte con `SE-P29-C010` la pregunta de cuánto conservar.

**Error conceptual que debe corregir.** Creer que una serie temporal es «una tabla con una columna de fecha» y una búsqueda de texto es «un `LIKE` con comodines». La primera pide codificación, retención y control del número de series; la segunda, un índice invertido, una normalización decidida y un criterio de ordenación, y cada una falla de una manera distinta que el modelo ordinario no revela.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántos bytes por punto ocupa una serie regular y una irregular; luego mides cuatro series con tres codificaciones, cuentas las series que crea cada conjunto de etiquetas, comparas cuántos picos ve cada resumen y evalúas cuatro normalizaciones de una búsqueda en tres mil comentarios y su índice invertido, con SQLite FTS5 como contraste.

**Evidencia de aprendizaje.** `series-busqueda-log.md` con la tabla de bytes por punto, las series por conjunto de etiquetas, los picos vistos por resumen, la recuperación y la precisión de las cuatro normalizaciones y una nota que diga qué resumen y qué normalización elegirías para el panel de la plataforma.

**Límite de la conclusión.** Las series (10 000 puntos), los comentarios (3 000 documentos con vocabulario inventado) y las etiquetas son sintéticos y los generó el autor. La compresión depende de la regularidad que él decidió; los 100 bytes por serie, el umbral de pico y las formas de «entrega» son supuestos. No se midió tiempo ni se usó ninguna base de series temporales ni motor de búsqueda dedicado; el único motor real fue SQLite FTS5.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| Pelkonen et al., «Gorilla: A Fast, Scalable, In-Memory Time Series Database» (VLDB 2015; enlace no verificado) | Describe la compresión de marcas de tiempo por delta de delta y de valores por diferencias, y que la mayoría de las marcas de una serie regular cuestan un solo bit. | No garantiza esas razones de compresión en otras series. |
| [Prometheus: almacenamiento](https://prometheus.io/docs/prometheus/latest/storage/) | Documenta que las muestras se agrupan en bloques de tiempo, que existe un registro anticipado y que la retención es configurable. | Describe un producto, no toda base de series temporales. |
| [Prometheus: nombres de métricas y etiquetas](https://prometheus.io/docs/practices/naming/) | Advierte de que cada combinación distinta de etiquetas crea una serie nueva y de que no deben usarse etiquetas de valores no acotados. | No fija un umbral de series admisible. |
| [SQLite: FTS5](https://www.sqlite.org/fts5.html) | Documenta tablas virtuales de búsqueda de texto, el tokenizador `unicode61` con quita de diacríticos, las consultas `MATCH` y de prefijo. | No es un motor de búsqueda con ranking por defecto equivalente a BM25 en todos los casos. |
| [PostgreSQL: introducción a la búsqueda de texto](https://www.postgresql.org/docs/current/textsearch-intro.html) | Explica documentos convertidos en listas de lexemas normalizados y consultas contra ellas. | Describe otro motor y su propia normalización. |
| [Snowball](https://snowballstem.org/) | Presenta algoritmos de reducción a raíz para varios idiomas, entre ellos el español. | No evalúa la calidad de la raíz sobre un corpus concreto. |
| Robertson y Zaragoza, «The Probabilistic Relevance Framework: BM25 and Beyond» (Foundations and Trends in IR, 2009; enlace no verificado) | Define la función de ordenación BM25 con saturación de frecuencia y normalización por longitud del documento. | No prueba que BM25 sea mejor para tus documentos. |

## Antes de empezar

Recupera `SE-P29-C010` y `SE-P29-C012`: conservar datos tiene un costo y un riesgo, y una consulta por valor entra por un índice. La pregunta activa es: **si el panel de la plataforma guarda una muestra cada 10 segundos durante dos años y permite buscar comentarios de estudiantes, ¿qué ocupa cada cosa y qué incidente o qué comentario no vería nadie?**

## Prerrequisitos

- Haber completado `SE-P29-C010` y `SE-P29-C012`, o poder explicar qué es una retención y qué es un plan de consulta.
- Python 3.11 o posterior con `sqlite3`; el experimento usa solo la biblioteca estándar.
- Saber qué es un entero con signo y una codificación de longitud variable.
- Entender de forma conceptual qué es una lista ordenada y su intersección.

## Problema auténtico

El panel mide cada 10 segundos cuántas entregas llegan y cuántas fallan, con etiquetas por endpoint, curso, estado y método. Tras dos años, el equipo calcula que guarda 6 307 200 puntos por serie y que cada nueva etiqueta multiplica las series. Un viernes, un pico de errores de una sola muestra pasa inadvertido porque el panel muestra promedios por minuto. La misma semana, un coordinador busca los comentarios que mencionan «entrega» y obtiene una fracción de los que existen, mientras que un compañero que busca «entre» obtiene casi todos. Los dos problemas son de forma, no de volumen.

## Objetivos observables

Al terminar podrás:

1. codificar una serie con deltas y deltas de delta, recuperarla exactamente y explicar de qué depende la compresión;
2. calcular las series que crea un conjunto de etiquetas y decir cuándo una etiqueta debe descartarse;
3. medir qué incidentes sobreviven a cada resumen y decidir qué valores conservar por nivel de retención;
4. construir un índice invertido y medir cuánto trabajo evita frente a recorrer el texto;
5. evaluar una normalización de búsqueda por su recuperación y su precisión y reconocer cuándo una raíz demasiado corta junta palabras que no están relacionadas.

## Mapa conceptual

![Diagrama de flujo con 9 pasos. Recorrido: «Muestras con marca de tiempo» y «Texto de los comentarios»; luego «Codificación delta», «Etiquetas: número de series» y «Normalización»; luego «Resúmenes y retención» y «Índice invertido»; luego «Ordenación por relevancia»; luego «Panel y decisiones».](../../../site/assets/figures/mermaid-76fe21594c.svg)

El mapa tiene dos ramas que se encuentran en la decisión: a la izquierda, las muestras se codifican, se reparten en series según sus etiquetas y se resumen según la retención; a la derecha, el texto se normaliza, se indexa y se ordena. Cada flecha es una decisión que oculta algo: el resumen oculta picos, la normalización oculta diferencias de forma entre palabras. El mapa no establece cuál rama pesa más.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Compresión por deltas | Una serie regular cuesta una fracción de su tamaño crudo; una irregular, mucho más. | Bytes por punto de cuatro series |
| Cardinalidad de etiquetas | Cada etiqueta de valores no acotados multiplica las series y el índice. | Series observadas por conjunto de etiquetas |
| Resúmenes y retención | El promedio oculta el pico; conservar el máximo lo mantiene. | Picos vistos por resumen |
| Índice invertido | Evita recorrer todo el texto y se construye una vez. | Entradas leídas frente a tokens recorridos |
| Normalización y ordenación | Decide qué se encuentra, qué se confunde y qué aparece primero. | Recuperación y precisión de cuatro normalizaciones |

## Conceptos y decisiones

### 1. Qué hace distinta a una serie temporal

Una serie temporal es una secuencia de pares (marca de tiempo, valor) que casi siempre se escribe en orden, rara vez se corrige y se lee por rango de tiempo y con agregación («el máximo de errores en la última hora»). Esas tres propiedades definen la carga: las escrituras son solo adiciones, así que una estructura de bloques por tiempo evita reescribir; los datos viejos se consultan menos, así que admiten resúmenes y retención escalonada; y las lecturas por rango leen vecinos, así que agruparlos por tiempo y comprimirlos ayuda. Prometheus, por ejemplo, documenta bloques de tiempo con un registro anticipado y una retención configurable. El límite es que estas propiedades son de una carga concreta: una tabla de notas, que se corrige y se lee por estudiante, no las tiene y no debe tratarse así.

### 2. Compresión: deltas y deltas de delta

Una marca de tiempo de 64 bits ocupa 8 bytes, pero la diferencia con la anterior suele ser siempre la misma. Si el intervalo es de 10 segundos, la diferencia de diferencias (delta de delta) vale cero casi siempre y puede escribirse con un bit. Un valor que varía poco respecto al anterior también se escribe como diferencia, en pocos bytes. La razón de que funcione es que se codifica la regularidad, no el dato; el costo es que la serie irregular o aleatoria pierde esa ventaja. En el experimento, con 10 000 puntos (algo menos por un 1 % de muestras ausentes), un punto crudo ocupa 16 bytes. Con diferencias de longitud variable para tiempo y valor, el contador regular y el medidor con ruido ocuparon 2,00 bytes por punto; con delta de delta en bits para el tiempo y diferencias para el valor, 1,14 y 1,15: 14 veces menos que el crudo, con el tiempo en 0,14 bytes por punto. Con ±3 segundos de variación en el intervalo, el tiempo subió a 1,05 bytes y el total a 2,05; con valores aleatorios entre 0 y un millón, el valor cuesta 2,98 bytes y el total 3,13, solo cinco veces menos que el crudo. Las cuatro series se recuperaron bit a bit.

![Barras agrupadas con los bytes por punto de cuatro series y tres formatos: crudo 16 en todas; diferencias de longitud variable 2,00, 2,00, 2,00 y 3,98; delta de delta con diferencias 1,14, 1,15, 2,05 y 3,13.](../../../content/part-29/figures/se-p29-c013-bytes-por-punto-segun-el-formato.svg)

**Cómo leer la figura.** Cada grupo es una serie y cada barra, un formato; el gris es el crudo. La altura de las barras turquesa muestra cuánto vale la regularidad: 1,14 con intervalos exactos y 2,05 con una variación de ±3 s. Lo que queda por comprimir en las series regulares es el valor, no el tiempo. **Dónde deja de valer:** son 10 000 puntos de series inventadas con enteros; los datos reales con saltos, reinicios de contadores o valores en coma flotante comprimen distinto, y la codificación de la clase no es la de ningún producto.

### 3. Cardinalidad: cuántas series crea una etiqueta

Una métrica con etiquetas no es una serie, sino una serie por cada combinación de valores. Con 20 endpoints, 50 cursos, 3 estados y 4 métodos hay hasta 12 000 series; si además se etiqueta con el estudiante (5 000 valores), hay hasta 60 millones. La razón de que importe es que cada serie paga un costo propio (su entrada de índice y su bloque) aparte de sus puntos. En el experimento, con 100 000 eventos aleatorios, las combinaciones observadas fueron 20 con solo el endpoint, 60 con el estado, 3 000 con el curso, 11 306 con el método y 99 838 al añadir el estudiante: casi cada evento creó una serie nueva. A 100 bytes de metadatos por serie (supuesto), el índice pasa de 293 KiB a 9,5 MiB, y eso sin guardar un solo valor. La documentación de Prometheus recomienda no usar etiquetas de valores no acotados, como identificadores de usuario, por esta razón.

![Barras horizontales en escala logarítmica con las series observadas: 20 por endpoint, 60 con el estado, 3 000 con el curso, 11 306 con el método y 99 838 al añadir el estudiante.](../../../content/part-29/figures/se-p29-c013-series-segun-las-etiquetas.svg)

**Cómo leer la figura.** Cada barra es un conjunto de etiquetas y su longitud, en escala logarítmica, las series que creó con 100 000 eventos; el rótulo añade el máximo posible. Las dos primeras agotan sus combinaciones (20 de 20, 60 de 60); la última no puede, porque hay menos eventos que combinaciones, y por eso se acerca a un evento por serie. **Dónde deja de valer:** los eventos son uniformes e independientes; el tráfico real repite combinaciones y crea menos series que este reparto, pero con etiquetas por usuario la tendencia es la misma. Los 100 bytes por serie son un supuesto, no una cifra de un producto.

### 4. Resúmenes y retención: qué se pierde al agregar

Guardar todo para siempre no es viable, así que los sistemas conservan los datos crudos poco tiempo y resúmenes más tiempo. El resumen más común es el promedio, y es el que oculta el pico. En el experimento, siete días de muestras cada 10 segundos (60 480 puntos) con un nivel normal de 20 y 40 picos de 200 en una sola muestra, con un umbral de 60: los datos crudos ven los 40; el máximo por minuto, los 40; el máximo por hora ve 35 ventanas con pico, porque varios picos caen en la misma hora; y el promedio por minuto o por hora no ve ninguno, ya que un pico de 200 entre cinco muestras de 20 da un promedio de 50 por debajo del umbral. Conservar el máximo (o un percentil alto) además del promedio cuesta dos valores por punto resumido. Con retención escalonada (7 días crudos, 90 días por minuto y 730 por hora), 730 días ocupan 207 600 puntos en lugar de 6 307 200, 30 veces menos, o 5 675 520 frente a 100 915 200 bytes a 16 por punto contando el doble valor de los resúmenes, 17,8 veces menos.

![Barras con las ventanas que superan el umbral de 60 con 40 picos de 200: 40 los datos crudos, 40 el máximo por minuto, 35 el máximo por hora y 0 el promedio por minuto y por hora.](../../../content/part-29/figures/se-p29-c013-picos-que-ve-cada-resumen.svg)

**Cómo leer la figura.** Cada barra cuenta las ventanas de cada resumen que superan el umbral. Las dos turquesa conservan todos los picos y la dorada pierde cinco porque agrupa varios en una hora; las dos coral, de promedios, no ven ninguno. La conclusión no es «no uses promedios» sino «un promedio solo no basta para detectar incidentes breves». **Dónde deja de valer:** picos de una sola muestra de 10 s sobre ruido pequeño; un incidente más largo o más fuerte sí lo vería el promedio, y los umbrales y picos son un supuesto del autor.

### 5. Búsqueda de texto: el índice invertido

Buscar «nota» con `LIKE '%nota%'` recorre cada comentario. Un índice invertido hace el trabajo una vez al indexar: para cada palabra guarda la lista ordenada de los documentos que la contienen, y una consulta lee las listas de sus términos y las intersecta. En el experimento, 3 000 comentarios con 63 172 palabras generaron 2 439 términos y 51 181 entradas de lista, que ocupan 61 689 bytes con diferencias de longitud variable, frente a 505 376 bytes de texto si se cuentan 8 bytes por palabra (supuesto). La consulta `nota tarde tarea` leyó 3 494 entradas (1 476, 934 y 1 084) para devolver 179 documentos, en lugar de comparar las 63 172 palabras; una consulta con un término raro («entrega», 116 documentos) y uno común («nota», 1 476) leyó 1 592. Lo que paga el índice está en la escritura: cada documento nuevo actualiza las listas de todos sus términos, el mismo patrón de amplificación que `SE-P29-C011` midió para los B-trees.

### 6. Normalización: qué se encuentra y qué se confunde

El índice solo encuentra lo que se escribe igual que la consulta. Si el comentario dice «Entrega», «entregas» o «entregó», buscar `entrega` por token exacto devolvió 42 documentos de los 291 que mencionan el concepto, el 14,4 %. Pasar a minúsculas y quitar tildes subió a 116 (39,9 %), con una precisión del 100 %: todo lo devuelto era pertinente. Reducir las palabras a una raíz de 6 letras («entreg») devolvió los 291, con precisión del 100 %. Una raíz de 5 letras («entre») también los recuperó todos, pero devolvió 2 844 documentos: precisión del 10,2 %, porque «entre» es una preposición presente en casi todos. La causa es que cortar una palabra en una longitud fija mezcla palabras sin relación; un algoritmo de raíz real (como los de Snowball) usa reglas por idioma para evitarlo, a cambio de errores propios. SQLite FTS5 con `unicode61 remove_diacritics 2` devolvió 116 documentos para `MATCH 'entrega'`, los mismos que la normalización de minúsculas y sin tildes, y 291 para el prefijo `entreg*`; un `LIKE '%entrega%'` devolvió 228 (encuentra «entregas» y «entregable» pero no «entregó») y un `LIKE '%entre%'`, 2 844.

![Barras agrupadas con la recuperación y la precisión de cuatro normalizaciones al buscar entrega en 3 000 comentarios: 14,4 y 100 el token exacto; 39,9 y 100 minúsculas y sin tildes; 100 y 100 la raíz de 6 letras; 100 y 10,2 la raíz de 5 letras.](../../../content/part-29/figures/se-p29-c013-recuperacion-y-precision-de-la-busqueda.svg)

**Cómo leer la figura.** Cada grupo es una normalización; la barra turquesa es la fracción de documentos pertinentes que se encuentran y la dorada, la fracción de lo devuelto que es pertinente. Las dos primeras tienen precisión perfecta y recuperación baja; la tercera acierta en ambas; la cuarta sube la recuperación al máximo a costa de casi toda la precisión. Ninguna cifra sola dice si una búsqueda es buena. **Dónde deja de valer:** el corpus es inventado, con un vocabulario de 2 508 palabras de reparto Zipf, y las formas de «entrega» las fijó el autor; un corpus real tiene polisemia, errores de escritura y términos compuestos que estas cifras no recogen.

### 7. Ordenar resultados: el límite del recuento

Devolver 179 documentos no es devolver los mejores. Contar cuántas veces aparece cada término favorece a los documentos largos; BM25 corrige eso con dos ideas: la contribución de un término satura al repetirse y el valor se normaliza por la longitud del documento. Con los 2 318 documentos que contienen alguno de los tres términos, los diez primeros por recuento y por BM25 coincidieron solo en 2. La función es una convención, no una verdad: sin un criterio de pertinencia definido por personas (qué comentarios necesita ver la coordinadora), la ordenación no se puede evaluar, y por eso esta clase mide la recuperación y la precisión de lo devuelto y no la calidad del orden.

## Definiciones de trabajo

- **[serie temporal](../../../glosario/entradas/s/serie-temporal.md):** secuencia de muestras (marca de tiempo, valor) ordenadas por tiempo.
- **[delta de delta](../../../glosario/entradas/d/delta-de-delta.md):** diferencia entre dos intervalos consecutivos; vale cero en una serie regular.
- **[cardinalidad](../../../glosario/entradas/c/cardinalidad.md):** número de series distintas que crea un conjunto de etiquetas.
- **[resumen (rollup)](../../../glosario/entradas/r/resumen.md):** serie de menor resolución obtenida agregando muestras (promedio, máximo, percentil).
- **[índice invertido](../../../glosario/entradas/i/indice-invertido.md):** correspondencia de cada término con la lista ordenada de documentos que lo contienen.
- **[recuperación y precisión](../../../glosario/entradas/r/recuperacion-y-precision.md):** fracción de los documentos pertinentes que se devuelven, y fracción de lo devuelto que es pertinente.
- **[raíz (stem)](../../../glosario/entradas/r/raiz.md):** forma reducida de una palabra con la que se agrupan sus variantes.

Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El primer fragmento calcula las diferencias y las diferencias de diferencias de seis marcas de tiempo con un intervalo casi regular; el segundo busca «entrega» con raíces de 6 y de 5 letras en cuatro textos. Antes de ejecutarlos, predice qué documentos devuelve cada raíz.

```python
ts = [1000, 1010, 1020, 1030, 1041, 1051]
d = [b - a for a, b in zip(ts, ts[1:])]
dod = [b - a for a, b in zip(d, d[1:])]
print(d, dod)

docs = ["Entrega tardía", "entregó la tarea", "pasó entre dos clases", "revisión de nota"]
def raiz(t, k):
    return t.lower().translate(str.maketrans("áéíóú", "aeiou"))[:k]
for k in (6, 5):
    print(k, [i for i, x in enumerate(docs) if any(raiz(t, k) == raiz("entrega", k) for t in x.split())])
```

Resultado: `[10, 10, 10, 11, 10] [0, 0, 1, -1]`, y las raíces devuelven `6 [0, 1]` y `5 [0, 1, 2]`. Las diferencias de diferencias son casi todas cero y las que no, pequeñas; la raíz de 5 letras junta «entrega» con «entre» y devuelve un documento que no habla de entregas.

## Ejemplo profesional

La plataforma conserva las muestras crudas de siete días, un resumen por minuto con promedio y máximo durante 90 días y uno por hora durante dos años. Las etiquetas del panel son endpoint, curso y estado; el identificador del estudiante nunca es una etiqueta, sino un campo de los registros. La búsqueda de comentarios usa un índice de texto con minúsculas y sin tildes y consultas de prefijo para variantes, y la coordinadora ve junto a cada resultado el número total devuelto para que sepa cuándo una consulta es demasiado amplia. Cada decisión queda con la pérdida que acepta: el promedio por hora oculta picos, y la raíz oculta diferencias de sentido.

## Práctica guiada

1. Predice los bytes por punto de la serie regular y de la irregular; ejecuta `python scripts/experiments_part29_amp.py series` y compara.
2. Cambia el intervalo de 10 a 15 segundos y comprueba que el tiempo sigue costando lo mismo por punto; explica por qué.
3. Añade una quinta serie con un reinicio de contador (el valor vuelve a cero) y mide el costo de ese punto.
4. Calcula las series de un conjunto de etiquetas distinto y decide cuál descartarías.
5. Cambia el umbral de pico a 40 y a 100 y anota qué resumen deja de ver qué picos.
6. Añade una cuarta normalización (por ejemplo, raíz de 7 letras) y calcula su recuperación y su precisión.
7. Entrega `series-busqueda-log.md` y pide a otra persona que prediga qué ve un promedio por hora de un incidente de 5 minutos.

## Ejercicios

1. **Compresión:** calcula los bytes por punto de una serie con intervalo exacto y valor constante, y explica por qué la compresión es máxima.
2. **Cardinalidad:** propón un conjunto de etiquetas para el panel que conserve la utilidad sin superar 5 000 series.
3. **Resumen:** diseña qué valores guardar por minuto para detectar picos y también el uso medio, y calcula el costo.
4. **Búsqueda:** explica por qué el recuento de documentos devueltos debe mostrarse junto al resultado cuando la precisión es baja.
5. **Ordenación:** define con tus palabras qué sería un comentario «pertinente» para la coordinadora y cómo comprobarías que una ordenación lo pone primero.

## Reto verificable

Entrega `series-busqueda-log.md` con la tabla de bytes por punto, las series por conjunto de etiquetas, los picos vistos por resumen, la recuperación y la precisión de las cuatro normalizaciones y la contrastación con FTS5, más una elección de resumen y de normalización para el panel con la pérdida aceptada. Se aprueba si otra persona obtiene las mismas cifras con las mismas semillas y puede decir qué incidente o qué comentario no vería la configuración elegida. No se aprueba por afirmar que la compresión «es de 14 veces»: debe decir con qué series y qué supuestos.

## Caso conductor

La plataforma de entregas ya conserva datos, los borra y los respalda (`SE-P29-C009` y `SE-P29-C010`). Ahora decide qué conserva de su telemetría y qué puede buscar. Recupera `SE-P29-C010`: los comentarios de estudiantes son datos personales, y un índice invertido los copia en forma de términos que el borrado de la fila no elimina. Cambia después una decisión, añadir el curso como etiqueta o el estudiante como campo, y revisa qué series y qué listas del índice cambian de tamaño.

## Preguntas frecuentes

### ¿Necesito una base de series temporales o sirve SQLite?

Para miles de puntos, SQLite con un índice por tiempo basta. Las bases dedicadas se justifican cuando el volumen, la retención escalonada o la cardinalidad pasan lo que una tabla ordinaria soporta cómodamente. La clase no mide ese punto de cruce; mide qué cambia con la codificación y las etiquetas.

### ¿Por qué no guardar solo el promedio?

Porque oculta los incidentes breves: en el experimento, el promedio por minuto vio 0 de 40 picos y el máximo por minuto, 40. Si solo se guarda un valor por ventana, conviene que sea el que responde a la pregunta del panel; si hay dos preguntas, se guardan dos valores.

### ¿La raíz de la palabra siempre mejora la búsqueda?

No. Sube la recuperación y puede bajar la precisión: la de 5 letras recuperó los 291 documentos y devolvió 2 844. La normalización se elige con una medida de recuperación y de precisión sobre ejemplos reales, no por principio.

### ¿Un índice invertido sirve para cualquier consulta?

Sirve para encontrar palabras y prefijos; no encuentra subcadenas dentro de una palabra, no entiende sinónimos y no decide el orden de relevancia por sí mismo. Para subcadenas hace falta otra estructura o aceptar el recorrido.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **un resumen oculta un incidente real**. Calcula el promedio por minuto de la serie con 40 picos de 200 sobre un nivel de 20 y busca picos por encima de 60. **Síntoma:** el panel no muestra ninguno y el equipo concluye que no hubo incidentes. **Hipótesis rivales:** (a) no hubo picos; (b) el resumen los promedió. **Prueba:** cuenta los picos en los datos crudos (40) y en el máximo por minuto (40). **Causa:** el promedio de seis muestras con un pico de 200 vale 50, por debajo del umbral. **Corrección:** guardar también el máximo por minuto. **Regresión:** una prueba que inserta un pico conocido y exige que el resumen conservado lo muestre.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| El almacenamiento de la telemetría explota | Etiqueta de valores no acotados (usuario, URL) | Quitar la etiqueta o pasarla a un registro de eventos |
| Los incidentes breves no aparecen en el panel | Solo se conserva el promedio | Guardar máximo o un percentil por ventana |
| La búsqueda devuelve casi todo | Raíz demasiado corta o término muy común | Aumentar la raíz, usar un algoritmo por idioma y filtrar términos vacíos |
| La búsqueda no encuentra variantes de una palabra | Sin minúsculas, sin tildes ni raíz | Normalizar al indexar y al consultar con el mismo procedimiento |
| El índice no coincide con los datos tras un borrado | El índice se actualiza aparte | Borrar de la tabla y del índice en la misma transacción |

## Entorno y archivos clave

```text
work/SE-P29-C013/
├── README.md
├── series.py
├── busqueda.py
└── evidence/series-busqueda-log.md
```

El `README` declara plataforma, versión de Python y de SQLite, semillas (2931 a 2934) y comandos. El experimento es `scripts/experiments_part29_amp.py series`; los recuentos y las codificaciones fueron idénticos en CPython 3.12.9 con SQLite 3.45.3 (Windows 11) y en CPython 3.12.3 con SQLite 3.45.1 (Ubuntu bajo WSL2), incluidas las cifras de FTS5. No se mide tiempo de reloj. FTS5 debe estar compilado en tu SQLite; si no lo está, el experimento lo declara y omite esa parte.

## Seguridad, ética y accesibilidad

- los comentarios de estudiantes son datos personales: indexarlos los copia, así que el borrado y la retención deben alcanzar al índice (véase `SE-P29-C010`);
- no uses como etiqueta un dato que identifique a una persona: además de multiplicar las series, lo difunde por todo el sistema de telemetría;
- una búsqueda que devuelve poco o demasiado puede ocultar comentarios que alguien necesita ver, como avisos de acoso: revisa la recuperación con ejemplos de ese tipo, no solo con el promedio;
- documenta el criterio de pertinencia y quién lo decide, porque la ordenación de resultados es una decisión sobre qué se ve primero;
- describe cada gráfico con texto y valores rotulados, no solo con color, para que el informe sea legible con un lector de pantalla.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «agrega las métricas para ahorrar espacio» o «mejora la búsqueda» suele elegir el promedio y una raíz por longitud fija, y declarar que funciona porque los ejemplos que probó pasan. Pídele que declare qué valor guarda por ventana, que cuente los picos conocidos que conserva y que mida la recuperación y la precisión de la búsqueda sobre ejemplos que incluyan palabras vecinas (como «entre» y «entrega»). Revisa especialmente si añade una etiqueta con un identificador no acotado: es el mismo defecto que multiplicó las series por 33 al pasar de 3 000 a 99 838.

## Transferencia

Traslada el experimento a otro de los dominios persistentes (por ejemplo, un servicio de reservas ficticio): cambia la métrica, las etiquetas y el idioma de los textos, y conserva el procedimiento de medir bytes por punto, series por etiquetas, picos por resumen y recuperación y precisión por normalización. La transferencia está lograda cuando explicas qué dependía de las series inventadas y del vocabulario de 2 508 palabras y qué es un principio general de estas dos cargas.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de por qué la regularidad comprime y por qué un promedio oculta un pico |
| corrección | bytes, series, picos, recuperación y precisión reproducibles con las semillas |
| diseño | elección de etiquetas, resúmenes y normalización justificada por la pérdida aceptada |
| diagnóstico | reproducción del incidente oculto por un resumen con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se probó: datos reales, bases dedicadas, tiempo y calidad de la ordenación |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- Pelkonen, T. et al., «Gorilla: A Fast, Scalable, In-Memory Time Series Database», Proceedings of the VLDB Endowment 8(12), 2015 (enlace no verificado: el DOI devolvió 403 a una solicitud automatizada; búscalo por título) — compresión por delta de delta; autoridad: VLDB Endowment.
- [Prometheus: almacenamiento](https://prometheus.io/docs/prometheus/latest/storage/) — bloques de tiempo, registro anticipado y retención; autoridad: proyecto Prometheus.
- [Prometheus: nombres de métricas y etiquetas](https://prometheus.io/docs/practices/naming/) — cada combinación de etiquetas es una serie; autoridad: proyecto Prometheus.
- [SQLite: FTS5](https://www.sqlite.org/fts5.html) — tablas virtuales de búsqueda de texto y tokenizador `unicode61`; autoridad: proyecto SQLite.
- [PostgreSQL: búsqueda de texto, introducción](https://www.postgresql.org/docs/current/textsearch-intro.html) — documentos como listas de lexemas normalizados; autoridad: PostgreSQL Global Development Group.
- [Snowball: algoritmos de raíz](https://snowballstem.org/) — reducción a raíz por idioma; autoridad: proyecto Snowball.
- Robertson, S. y Zaragoza, H., «The Probabilistic Relevance Framework: BM25 and Beyond», Foundations and Trends in Information Retrieval 3(4), 2009 (enlace no verificado: el DOI devolvió 403; búscalo por título) — función de ordenación BM25; autoridad: now Publishers.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real. Los enlaces con dirección se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron 200; las dos referencias académicas se citan por título porque su enlace devolvió 403 a la solicitud automatizada y no pudo verificarse en esta ejecución.

## Límites y siguiente paso

Se ejecutaron cuatro experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con recuentos idénticos. No se usó ninguna base de series temporales ni motor de búsqueda dedicado (solo SQLite FTS5), ni datos reales, ni tiempo de reloj; la ordenación por BM25 se calculó pero su calidad no se evaluó, y no se probaron sinónimos, corrección de errores ni otros idiomas. El bloque continúa con `SE-P29-C014`, que vuelve al problema de recuperar datos: llegar a un punto exacto en el tiempo con una copia base y un archivo de transacciones.

## Glosario

- **[muestra](../../../glosario/entradas/m/muestra.md):** par (marca de tiempo, valor) de una serie temporal.
- **[etiqueta](../../../glosario/entradas/e/etiqueta.md):** par clave-valor que distingue una serie de otra con el mismo nombre.
- **[retención escalonada](../../../glosario/entradas/r/retencion-escalonada.md):** conservar datos crudos poco tiempo y resúmenes más tiempo.
- **[token](../../../glosario/entradas/t/token.md):** palabra o fragmento en que se divide un texto para indexarlo.
- **[lista de publicación (posting list)](../../../glosario/entradas/l/lista-de-publicacion.md):** lista ordenada de documentos que contienen un término.
- **[BM25](../../../glosario/entradas/b/bm25.md):** función de ordenación que satura la frecuencia de un término y normaliza por la longitud del documento.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [BM25](../../../glosario/entradas/b/bm25.md) · [Cardinalidad](../../../glosario/entradas/c/cardinalidad.md) · [Delta de delta](../../../glosario/entradas/d/delta-de-delta.md) · [Etiqueta](../../../glosario/entradas/e/etiqueta.md) · [Índice invertido](../../../glosario/entradas/i/indice-invertido.md) · [Lista de publicación](../../../glosario/entradas/l/lista-de-publicacion.md) · [Muestra](../../../glosario/entradas/m/muestra.md) · [Raíz](../../../glosario/entradas/r/raiz.md) · [Recuperación y precisión](../../../glosario/entradas/r/recuperacion-y-precision.md) · [Resumen](../../../glosario/entradas/r/resumen.md) · [Retención escalonada](../../../glosario/entradas/r/retencion-escalonada.md) · [Serie temporal](../../../glosario/entradas/s/serie-temporal.md) · [Token](../../../glosario/entradas/t/token.md).

---

[← SE-P29-C012 — Optimización de consultas y planes de ejecución](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md) · [↑ Parte 29](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P29-C013.html) · [SE-P29-C014 — Recuperación a un punto en el tiempo →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md)
