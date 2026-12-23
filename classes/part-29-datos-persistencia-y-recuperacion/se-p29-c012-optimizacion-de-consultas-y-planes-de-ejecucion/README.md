# SE-P29-C012 — Optimización de consultas y planes de ejecución

[← SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md) · [↑ Parte 29](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P29-C012.html) · [SE-P29-C013 — Series temporales y búsqueda →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de optimizar consultas «añadiendo un índice y mirando si va más rápido» y puedas leer el plan que eligió el motor, explicar por qué lo eligió, predecir cuándo una forma de escribir el predicado lo inutiliza y comprobar el efecto con un recuento y no con una impresión. Debes poder decir qué consultas de la plataforma necesitan un índice, cuáles un índice que cubra, cuáles otra forma de paginar y cuáles solo una estadística correcta.

**Por qué aparece aquí.** `SE-P29-C005` enseñó a leer un plan sencillo y a contar lo que cobra cada índice; `SE-P29-C011` mostró las páginas que hay debajo. Esta clase junta ambas cosas y pregunta qué hace el optimizador cuando la consulta tiene funciones sobre columnas, valores desiguales, paginación o una unión. Es una ampliación del bloque: sin ella, el taller de migración (`SE-P29-C015`) no puede razonar sobre el costo de rellenar o consultar tras un cambio.

**Error conceptual que debe corregir.** Creer que si existe un índice sobre la columna, la consulta lo usa y por tanto es rápida. El motor decide con su estimación del costo, el predicado puede impedir que el índice se use aunque exista, y un plan que usa un índice puede costar casi lo mismo que recorrer la tabla si el valor buscado es mayoritario.

**Secuencia de aprendizaje.** Antes de ejecutar, predices qué predicados dejan de usar el índice y cuántos pasos más cuestan; luego mides seis formas de escribir una condición sobre 50 000 filas, un valor mayoritario y otro raro con y sin estadísticas, un índice que cubre frente a uno que no, una paginación por desplazamiento frente a una por clave y una unión con y sin índice, junto con tres algoritmos de unión contados en Python.

**Evidencia de aprendizaje.** `consultas-log.md` con el plan y los pasos de cada consulta, la lista de los predicados que anularon el índice, la comparación con y sin `ANALYZE`, la paginación en cuatro páginas y la unión con tres algoritmos, más una nota que diga qué consultas de la plataforma revisarías primero.

**Límite de la conclusión.** Las tablas son sintéticas (50 000 entregas, 5 000 estudiantes) y el motor es SQLite 3.45. Los «pasos» son instrucciones de la máquina virtual de SQLite, que cambian con la versión y no equivalen a tiempo, a páginas leídas ni a la diferencia entre acceso aleatorio y secuencial. Los planes de otros motores (PostgreSQL, MySQL) difieren: el razonamiento se transfiere, las cifras no.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [SQLite: EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html) | Documenta cómo leer el plan (`SCAN`, `SEARCH ... USING INDEX`, `COVERING INDEX`). | No dice cuál es el plan óptimo de una consulta. |
| [SQLite: planificador de consultas](https://www.sqlite.org/queryplanner.html) | Explica la búsqueda por índice, el índice que cubre y por qué cuesta menos que consultar la tabla. | No describe otros motores. |
| [SQLite: optimizador](https://www.sqlite.org/optoverview.html) | Enumera cuándo una condición puede usar un índice, incluidas las condiciones sobre `LIKE`, y cómo el planificador elige el orden de una unión. | No garantiza qué plan elegirá una consulta concreta. |
| [SQLite: ANALYZE](https://www.sqlite.org/lang_analyze.html) | Explica que `ANALYZE` guarda estadísticas por índice en `sqlite_stat1` y que una compilación con STAT4 guarda además muestras de la distribución. | No mide el efecto de estadísticas desactualizadas. |
| [SQLite: valores de fila](https://www.sqlite.org/rowvalue.html) | Documenta la comparación de varias columnas a la vez, base de la paginación por clave compuesta. | No asegura que cada comparación use el índice. |
| [Use the Index, Luke: paginar sin OFFSET](https://use-the-index-luke.com/no-offset) | Explica por qué el desplazamiento relee las filas que descarta y propone el método de la clave. | Es un texto de divulgación, no una norma, y no trata SQLite. |
| [PostgreSQL: usar EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html) | Distingue el costo estimado del medido con `EXPLAIN ANALYZE`. | Describe otro motor. |
| [Python: sqlite3](https://docs.python.org/3/library/sqlite3.html) | Documenta `set_progress_handler`, con que el experimento cuenta pasos de la máquina virtual. | No define qué es un paso en cada versión de SQLite. |

## Antes de empezar

Recupera `SE-P29-C005` y `SE-P29-C011`: un índice es otro B-tree que cobra a las escrituras, y una búsqueda cuesta tantas páginas como niveles. La pregunta activa es: **si el panel del curso tarda más cada semana, ¿qué plan eligió el motor y cuál de sus decisiones depende de cómo escribí la consulta?**

## Prerrequisitos

- Haber completado `SE-P29-C005` y `SE-P29-C011`, o poder explicar qué cobra un índice y por qué una búsqueda por árbol es logarítmica.
- Python 3.11 o posterior con `sqlite3`; el experimento usa solo la biblioteca estándar.
- Leer `SELECT` con `WHERE`, `JOIN` y `ORDER BY` y la salida de `EXPLAIN QUERY PLAN`.
- Saber que un recuento de pasos de una máquina virtual no es un tiempo.

## Problema auténtico

El panel de la profesora de MAT120 pide las entregas del curso, la entrega más reciente de un estudiante, las entregas «enviadas» sin revisar y una lista paginada. Al principio del semestre todo respondía al instante; con 50 000 entregas, el panel se arrastra. El equipo añadió índices «por si acaso» y la mitad de las consultas siguió igual de lenta. Una desarrolladora comprobó que un índice sobre `estudiante_id` existe y que aun así la consulta `WHERE estudiante_id + 0 = 1234` lo ignora; otra descubrió que la página 200 del listado cuesta cien veces más que la primera. Cada síntoma tiene un plan que lo explica.

## Objetivos observables

Al terminar podrás:

1. leer un plan de `EXPLAIN QUERY PLAN` y distinguir una búsqueda por índice de un recorrido completo;
2. reescribir un predicado que anula el índice en una forma equivalente que lo usa y comprobar que devuelve las mismas filas con muchos menos pasos;
3. explicar por qué las estadísticas por índice no distinguen un valor mayoritario de uno raro y qué hacer cuando el plan elegido es malo;
4. construir un índice que cubre una consulta y decir qué cobra a cambio;
5. paginar por clave en lugar de por desplazamiento y elegir el método de unión por el tamaño de las tablas y el índice disponible.

## Mapa conceptual

![Diagrama de flujo con 8 pasos. Recorrido: «Consulta SQL»; luego «Predicado y su forma», «Estadísticas del índice» y «Índices disponibles»; luego «Optimizador»; luego «Plan: recorrido o búsqueda, orden de unión»; luego «Costo: filas, páginas, pasos»; luego «Reescribir, indexar o actualizar estadísticas». Retornos: «Reescribir, indexar o actualizar estadísticas» lleva a «Consulta SQL».](../../../site/assets/figures/mermaid-e8e623f95d.svg)

El mapa se lee de la consulta al costo: el predicado, las estadísticas y los índices alimentan al optimizador, que produce un plan cuyo costo se mide. El retorno dice qué se hace con un plan malo: se reescribe la consulta, se cambia el índice o se corrigen las estadísticas, y se vuelve a medir. No se cambia el motor.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Lectura del plan | Es la única forma de saber qué hace el motor con la consulta. | Plan y pasos de cada variante |
| Predicados que anulan el índice | Una función sobre la columna convierte una búsqueda en un recorrido completo. | Seis predicados con el mismo resultado |
| Estadísticas y sesgo | El motor decide con una media; un valor mayoritario y uno raro reciben el mismo plan. | Pasos con y sin `ANALYZE` |
| Índice que cubre | Evita ir a la tabla por cada entrada del índice. | Pasos y plan con dos índices |
| Paginación y uniones | El desplazamiento relee lo que descarta; la unión depende del orden y del índice. | Cuatro páginas y tres algoritmos |

## Conceptos y decisiones

### 1. El plan: qué hace el motor con la consulta

Un plan es la secuencia de accesos que el motor decide para contestar una consulta: qué tablas recorre, en qué orden, y para cada una si la recorre entera (`SCAN`) o entra por un índice (`SEARCH ... USING INDEX`). El optimizador lo elige comparando costos estimados de las alternativas con la información que tiene: los índices disponibles, el tamaño de las tablas y, si se calcularon, las estadísticas. La razón de leer el plan es que el texto SQL no dice nada de esto: dos consultas con el mismo resultado pueden tener planes que difieren en casi cuatro órdenes de magnitud, como se ve enseguida. El límite es que el plan es una decisión con estimaciones, no una medida: solo ejecutar la consulta y contar dice cuánto costó realmente.

### 2. Predicados que anulan el índice

Un índice ordena las filas por el valor de la columna. Si el predicado compara la columna directamente (`estudiante_id = 1234`, o un rango), el motor baja por el árbol hasta el valor. Si el predicado calcula algo sobre la columna (`estudiante_id + 0`, `CAST(... AS TEXT)`, `substr(curso,1,3)`), el árbol está ordenado por el valor de la columna y no por el resultado del cálculo, así que no hay dónde bajar y el motor evalúa la expresión en cada entrada. En el experimento, sobre 50 000 filas con índices sobre `estudiante_id` y sobre `curso`, la igualdad directa costó 37 pasos y devolvió 8 filas; la misma condición escrita como `estudiante_id + 0 = 1234` costó 200 022 pasos y devolvió las mismas 8. `substr(curso,1,3) = 'MAT'` costó 210 018 y `curso LIKE 'MAT%'`, 210 016, mientras que el rango equivalente `curso >= 'MAT' AND curso < 'MAU'` costó 30 027. Las tres variantes con función dieron `SCAN` sobre el índice entero y la igualdad y el rango dieron `SEARCH`. El caso de `LIKE` merece una nota: la documentación del optimizador de SQLite explica que `LIKE` solo puede usar un índice cuando se cumplen condiciones de intercalación y de configuración que aquí no se cumplían; que el rango sí lo use es la salida práctica.

![Barras horizontales en escala logarítmica con los pasos de SQLite para seis predicados: 37 la igualdad directa, 200 022 sumando cero, 200 021 convirtiendo a texto, 210 018 con substr, 210 016 con LIKE y 30 027 el rango equivalente.](../../../content/part-29/figures/se-p29-c012-pasos-segun-la-forma-del-predicado.svg)

**Cómo leer la figura.** Cada barra es una forma de escribir la misma intención; la longitud está en escala logarítmica porque la primera es cinco mil veces menor que las demás. Las barras de 200 000 pasos son recorridos completos del índice (cuatro pasos por entrada de 50 000); la del rango es una búsqueda que recorre solo las 10 003 entradas de esas áreas. La brecha entre igualdad y rango (37 frente a 30 027) no es un defecto: el rango tiene muchísimos más resultados. **Dónde deja de valer:** los pasos dependen de la versión de SQLite (3.45) y de las 50 000 filas inventadas; `LIKE` puede usar un índice con intercalación sin distinción de mayúsculas o con `case_sensitive_like`, y esa variante no se midió.

### 3. Estadísticas y valores desiguales

El optimizador necesita saber cuántas filas devuelve cada condición. Para un índice, SQLite guarda tras `ANALYZE` en `sqlite_stat1` el número de filas y la media de filas por valor. Con el índice sobre `estado`, que tiene tres valores, guarda `50000 16667`: 16 667 filas por valor de media. Pero los valores no están repartidos así: 44 943 entregas están «enviadas» (90 %), 4 781 «revisadas» y 276 «anuladas» (0,5 %). El motor, con esa media, elige el mismo plan para todos: buscar por el índice. Para las anuladas es lo correcto: 1 393 pasos frente a 150 564 si se recorre la tabla. Para las enviadas no lo es: 224 728 pasos por el índice frente a 239 898 recorriendo la tabla, casi lo mismo, porque se visita el 90 % de las filas de todas formas y cada una exige además una búsqueda por rowid. `ANALYZE` no cambió el plan en ninguno de los dos casos: antes y después dio `SEARCH ... USING INDEX ix_estado`. La causa es que la estadística es un promedio y el sesgo está en la distribución; algunos motores y compilaciones guardan además muestras de la distribución (en SQLite, con STAT4, que esta clase no usó).

![Barras agrupadas con los pasos de SQLite para sumar las notas de entregas enviadas y anuladas con el plan elegido y recorriendo la tabla: 224 728 y 239 898 las enviadas, 1 393 y 150 564 las anuladas.](../../../content/part-29/figures/se-p29-c012-pasos-segun-el-sesgo-del-valor.svg)

**Cómo leer la figura.** Cada grupo es un valor de `estado`; la barra turquesa es el plan que eligió SQLite y la coral, recorrer la tabla. Para las anuladas la turquesa es 108 veces menor; para las enviadas son casi iguales, y por eso el mismo plan es una gran decisión en un caso y una decisión indiferente en el otro. Eso es lo que la media por valor no puede decir. **Dónde deja de valer:** los pasos no distinguen una lectura aleatoria de una secuencial; en un disco real, las 44 943 búsquedas por rowid del plan con índice pueden costar mucho más que un recorrido, y esa diferencia queda fuera de esta medida. Tampoco prueba que el optimizador de otro motor se equivoque en el mismo punto.

### 4. Índice que cubre

Un índice normal guarda la columna indexada y la clave de la fila; para devolver otras columnas hay que ir a la tabla una vez por fila. Un índice que contiene también las columnas que pide la consulta la resuelve sin tocar la tabla, y el plan lo dice con `COVERING INDEX`. En el experimento, `SELECT estudiante_id, nota FROM entregas WHERE curso = 'MAT120'` (210 filas) usó 1 269 pasos con un índice solo sobre `curso` y 1 059 con un índice sobre `(curso, estudiante_id, nota)`: un 17 % menos en una base que cabe en memoria. El motivo de que valga la pena es el acceso a la tabla que se evita, que en una base mayor que la memoria son lecturas de páginas dispersas. El costo es que el índice es más ancho, ocupa más y cada inserción lo actualiza, como midió `SE-P29-C005`; un índice que cubre se justifica por una consulta frecuente y de pocas columnas, no por un afán general.

### 5. Paginar: desplazamiento frente a clave

`LIMIT 20 OFFSET 3980` pide al motor que produzca las filas en orden, descarte las primeras 3 980 y devuelva 20. Esa es la causa de que el costo crezca con la página: las filas descartadas se recorren igual. Con las 4 781 entregas «revisadas», paginadas de 20 en 20, la página 1 costó 173 pasos, la 10 costó 893, la 100 costó 8 093 y la 200 costó 16 093. La alternativa es recordar el último identificador visto y pedir `id > último ORDER BY id LIMIT 20`: con el índice sobre `(estado, id)`, el plan fue `SEARCH ... (estado=? AND id>?)` y costó 156 pasos en las cuatro páginas, con exactamente las mismas filas. La razón es que la condición sobre la clave entra directamente al árbol en lugar de recorrerlo desde el principio.

![Líneas con los pasos para leer la página 1, 10, 100 y 200 de 20 filas: con OFFSET 173, 893, 8 093 y 16 093; con una condición sobre el último id, 156 en todas.](../../../content/part-29/figures/se-p29-c012-pasos-de-la-paginacion.svg)

**Cómo leer la figura.** El eje horizontal es el número de página y el vertical son los pasos. La recta coral crece en proporción a la página (casi 80 pasos por página); la turquesa es plana. Ni siquiera en la primera página gana el desplazamiento (173 pasos frente a 156): la brecha solo crece. **Dónde deja de valer:** el método de la clave exige un orden total y estable (aquí, `id`) y no permite saltar a la página 150 sin haber visto la 149; con un orden por varias columnas hay que comparar valores de fila y comprobar con el plan que el motor sigue usando el índice, lo que esta clase deja como ejercicio. La diferencia absoluta es pequeña con 4 781 filas y grande con millones.

### 6. Uniones: orden y algoritmo

Unir dos tablas puede hacerse de tres maneras básicas. Con bucles anidados, por cada fila de una tabla se recorre la otra entera: 100 estudiantes del grupo G7 contra 50 000 entregas son 5 000 000 de comparaciones. Con un índice sobre la columna de la tabla grande, cada estudiante localiza sus entregas por búsqueda binaria: 2 587 comparaciones. Con una tabla hash sobre el lado pequeño, se lee la tabla grande una vez y se sondea: 50 100 operaciones. Los tres devolvieron 987 coincidencias. En SQLite, la misma unión sin índice sobre `entregas.estudiante_id` dio el plan `SCAN g | SEARCH e USING INTEGER PRIMARY KEY (rowid=?)` y 251 001 pasos: el optimizador recorrió las 50 000 entregas y buscó cada estudiante por su clave, filtrando el grupo después. Con el índice, invirtió el orden (`SCAN e | SEARCH g USING COVERING INDEX`) y usó 18 175 pasos: empezó por la tabla pequeña filtrada. Es decir, un índice no solo acelera una búsqueda; cambia el orden de la unión.

![Barras horizontales en escala logarítmica con las operaciones de tres algoritmos de unión: 5 000 000 comparaciones con bucles anidados, 50 100 operaciones con una tabla hash y 2 587 comparaciones con índice.](../../../content/part-29/figures/se-p29-c012-operaciones-segun-el-algoritmo-de-union.svg)

**Cómo leer la figura.** Cada barra es un algoritmo contado en Python, en escala logarítmica. El de índice gana porque el lado pequeño es chico (100 filas): hace 100 búsquedas. La tabla hash cuesta lo que cuesta leer la tabla grande una vez; sin índice y con dos tablas grandes sería la mejor de las dos. **Dónde deja de valer:** son recuentos de un modelo en Python, no los de SQLite, que en estas consultas no mostró un plan con tabla hash; con 100 filas contra 50 000 la ventaja del índice es máxima, y con dos tablas de tamaño parecido y un resultado casi total se reduce o se invierte.

## Definiciones de trabajo

- **[plan de ejecución](../../../glosario/entradas/p/plan-de-ejecucion.md):** secuencia de accesos (recorridos, búsquedas por índice, orden de unión) que el motor decide para una consulta.
- **[recorrido (`SCAN`)](../../../glosario/entradas/r/recorrido.md):** acceso que visita todas las filas o entradas de una tabla o índice.
- **[búsqueda (`SEARCH`)](../../../glosario/entradas/b/busqueda.md):** acceso que entra al índice por un valor o un rango.
- **[sargable](../../../glosario/entradas/s/sargable.md):** predicado de la forma «columna operador constante» que un índice sobre la columna puede resolver.
- **[índice que cubre](../../../glosario/entradas/i/indice-que-cubre.md):** índice que contiene todas las columnas que pide la consulta.
- **[selectividad](../../../glosario/entradas/s/selectividad.md):** fracción de filas que cumple una condición; baja si la condición devuelve pocas.
- **[paginación por clave (keyset)](../../../glosario/entradas/p/paginacion-por-clave.md):** pedir la página siguiente con una condición sobre el último valor de la clave de orden.

Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El fragmento crea 5 000 filas con un índice y pregunta al motor por el plan de dos formas de la misma condición. Antes de ejecutarlo, predice cuál de las dos recorre el índice entero.

```python
import sqlite3

con = sqlite3.connect(":memory:")
con.executescript("CREATE TABLE e(id INTEGER PRIMARY KEY, est INTEGER, nota INTEGER);"
                  "CREATE INDEX ix ON e(est);")
con.executemany("INSERT INTO e(est, nota) VALUES (?,?)", [(i % 100, i % 71) for i in range(5000)])
for w in ("est = 7", "est + 0 = 7"):
    print(w, "->", con.execute("EXPLAIN QUERY PLAN SELECT count(*) FROM e WHERE " + w).fetchone()[3])
```

Resultado: `est = 7 -> SEARCH e USING COVERING INDEX ix (est=?)` y `est + 0 = 7 -> SCAN e USING COVERING INDEX ix`. Las dos devuelven 50 filas; la primera baja al valor y la segunda evalúa `est + 0` en las 5 000 entradas.

## Ejemplo profesional

La plataforma mantiene una lista de diez consultas del panel con su plan esperado (`SEARCH` en las cuatro que filtran por estudiante, curso o estado raro) y su recuento de pasos con un conjunto de datos fijo. Una prueba las ejecuta con `EXPLAIN QUERY PLAN` y falla si una cambia de `SEARCH` a `SCAN` o si los pasos se multiplican por diez. El listado paginado usa la clave `(estado, id)`; el filtro por estado mayoritario se acepta como recorrido y queda anotado que el índice no ayuda. Cada índice nuevo se justifica con una consulta del panel y con el costo de escritura medido en `SE-P29-C005`.

## Práctica guiada

1. Escribe seis formas de filtrar entregas de un estudiante y predice cuáles usan el índice; ejecuta `python scripts/experiments_part29_amp.py consultas` y compara.
2. Reescribe `substr(curso,1,3) = 'MAT'` en dos formas equivalentes y mide los pasos de cada una.
3. Ejecuta `ANALYZE` y lee `sqlite_stat1`; explica por qué `50000 16667` no distingue las tres categorías de `estado`.
4. Crea un índice que cubra la consulta del panel y compara el plan y los pasos con el índice simple.
5. Pagina por desplazamiento y por clave las páginas 1, 10, 100 y 200 y comprueba que las filas son las mismas.
6. Repite la paginación con un orden por dos columnas y observa si el plan sigue entrando por el índice.
7. Entrega `consultas-log.md` y pide a otra persona que prediga el plan de una consulta nueva antes de ejecutarla.

## Ejercicios

1. **Predicados:** reescribe `WHERE nota + 5 > 60` en una forma sargable y explica por qué es equivalente.
2. **Estadísticas:** propón dos maneras de evitar el índice sobre `estado` para las «enviadas» sin quitarlo para las «anuladas».
3. **Cobertura:** diseña el índice que cubre `SELECT curso, avg(nota) FROM entregas WHERE estudiante_id = ?` y calcula qué columnas necesita.
4. **Paginación:** explica qué pasa con la paginación por clave si entran filas nuevas con `id` menor mientras la persona navega.
5. **Unión:** calcula las operaciones de los tres algoritmos si el lado pequeño tiene 10 000 filas en lugar de 100.

## Reto verificable

Entrega `consultas-log.md` con el plan y los pasos de las seis formas del predicado, de las dos de `estado` con y sin `ANALYZE`, de los dos índices de cobertura, de las cuatro páginas y de la unión con y sin índice, más una lista de tres consultas del panel y su plan esperado. Se aprueba si otra persona obtiene las mismas cifras en su versión de SQLite (o explica por qué los pasos difieren y las proporciones no) y puede señalar qué consulta cambiaría de plan si la tabla creciera diez veces. No se aprueba por afirmar que «el índice funciona»: debe aportarse el plan.

## Caso conductor

La plataforma de entregas ya tiene índices (`SE-P29-C005`), migraciones (`SE-P29-C006`) y una base que sabe cuántos bytes escribe (`SE-P29-C011`). Ahora lee el plan de cada consulta del panel. Recupera `SE-P29-C015`, el taller: una migración que rellena una columna nueva y una consulta posterior que filtra por ella pueden cambiar de plan según las estadísticas; esta clase da el vocabulario para detectarlo. Cambia una decisión, el índice sobre `estado` por un índice sobre `(estado, id)`, y revisa qué consultas del panel cambian de plan.

## Preguntas frecuentes

### ¿Cuántos índices es razonable tener?

Los que justifica una consulta frecuente, medida en el plan, y que las escrituras puedan pagar. Un índice que ningún plan usa solo cobra. La clase no fija un número: pide una consulta y un plan por índice.

### ¿Por qué el motor no usa mi índice?

Porque el predicado no es sargable (función sobre la columna), porque la estimación dice que recorrer es más barato (valor mayoritario) o porque el índice no está en el orden de la consulta. Se comprueba con el plan, no por lectura del código; y se prueba forzando la alternativa (`NOT INDEXED`, en SQLite) para ver si la elección fue razonable.

### ¿Los pasos son tiempo?

No. Son instrucciones de la máquina virtual de SQLite: sirven para comparar dos consultas sobre los mismos datos y la misma versión, y no distinguen lecturas aleatorias de secuenciales ni memoria de disco. Para tiempo hay que medir sobre el hardware y los datos reales, y repetir.

### ¿Hay que pedirle siempre `ANALYZE`?

Es barato y conviene tras cargas grandes, pero el experimento muestra su límite: con una columna de tres valores y un reparto 90, 9,5 y 0,5 %, `ANALYZE` no cambió el plan, porque lo que falta es la distribución, no que las estadísticas estuvieran desactualizadas.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **un plan con índice que no ayuda**. Consulta `SELECT sum(nota) FROM entregas WHERE estado = 'enviada'` con el índice sobre `estado`. **Síntoma:** el plan dice `SEARCH ... USING INDEX ix_estado` y la consulta cuesta 224 728 pasos, casi lo mismo que sin índice. **Hipótesis rivales:** (a) el índice no se usa; (b) se usa pero no es selectivo. **Prueba:** ejecuta la misma consulta con `NOT INDEXED` y compara (239 898 pasos), y cuenta las filas por valor (44 943 de 50 000). **Causa:** el valor es mayoritario y el índice obliga a una búsqueda por fila; las estadísticas no distinguen la frecuencia del valor. **Corrección:** aceptar el recorrido para ese valor (por ejemplo, escribiendo la consulta de modo que no use el índice) y mantener el índice para los valores raros. **Regresión:** una prueba que ejecuta ambas consultas con datos fijos y falla si la del valor raro deja de usar `SEARCH` o si sus pasos superan un umbral.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| Existe el índice y la consulta lo ignora | Función o conversión sobre la columna | Reescribir el predicado como comparación directa o rango |
| `ANALYZE` no cambia el plan | La estadística es una media y el problema es el sesgo | Comprobar la distribución y decidir el plan para el valor mayoritario |
| El listado se vuelve lento en las páginas altas | Paginación por desplazamiento | Paginar por la última clave vista |
| La unión recorre la tabla grande entera | Falta un índice en la columna de unión | Indexar la columna de la tabla grande y revisar el orden del plan |
| Un índice nuevo no mejora nada | Ninguna consulta lo usa o la consulta no es sargable | Mirar el plan antes de crearlo y medir después |

## Entorno y archivos clave

```text
work/SE-P29-C012/
├── README.md
├── datos.py
├── planes.py
└── evidence/consultas-log.md
```

El `README` declara plataforma, versión de Python y de SQLite, semillas (2921) y comandos. El experimento es `scripts/experiments_part29_amp.py consultas`; los planes y los recuentos de pasos fueron idénticos en SQLite 3.45.3 (Windows 11) y 3.45.1 (Ubuntu bajo WSL2), pero los pasos pueden diferir en otras versiones y solo se interpretan como proporciones. No se mide tiempo de reloj.

## Seguridad, ética y accesibilidad

- construye las consultas con parámetros y no concatenes valores en el SQL: las consultas del experimento con valores fijos son seguras solo porque son literales de la clase;
- los planes y los registros de consultas lentas pueden contener datos personales: usa datos sintéticos o enmascara los valores antes de compartirlos;
- una consulta que se optimiza para un panel puede exponer más de lo debido si cambia sus filtros: conserva las condiciones de acceso al reescribir;
- no publiques los planes de una base real sin revisar nombres de tablas y columnas que revelen estructura interna;
- describe cada plan con texto, no solo con color, para que el informe sea legible con un lector de pantalla.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «optimiza esta consulta» suele sugerir «añade un índice» o reescribir con una subconsulta, y declarar que quedó más rápida sin medirla. Pídele el plan antes y después, los pasos o las filas visitadas con los mismos datos, y que diga qué predicado anulaba el índice o qué estimación fallaba. Revisa especialmente si su reescritura devuelve las mismas filas (compara los resultados, no solo los planes) y si añade un índice que ninguna consulta usa: es el mismo error que dejó el índice sobre `estado` sin ayudar a las entregas enviadas.

## Transferencia

Traslada el experimento a otro de los dominios persistentes (por ejemplo, un servicio de reservas ficticio): cambia las tablas, la distribución de los valores y las consultas, y conserva el procedimiento de comparar formas equivalentes de una condición, valores desiguales, cobertura, paginación y unión. La transferencia está lograda cuando explicas qué dependía de SQLite 3.45 y del reparto 90 / 9,5 / 0,5 y qué es un principio general de los planes.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de por qué una función sobre la columna anula el índice y por qué la media oculta el sesgo |
| corrección | planes y pasos reproducibles con la misma versión y las mismas semillas |
| diseño | índices y paginación justificados por una consulta y su plan |
| diagnóstico | reproducción del plan con índice que no ayuda con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se probó: otros motores, lecturas de disco, STAT4 y tiempo |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- [SQLite: EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html) — cómo leer el plan; autoridad: proyecto SQLite.
- [SQLite: planificador de consultas](https://www.sqlite.org/queryplanner.html) — búsquedas por índice e índices que cubren; autoridad: proyecto SQLite.
- [SQLite: optimizador de consultas](https://www.sqlite.org/optoverview.html) — cuándo una condición usa un índice, `LIKE` y orden de las uniones; autoridad: proyecto SQLite.
- [SQLite: ANALYZE](https://www.sqlite.org/lang_analyze.html) — estadísticas por índice (`sqlite_stat1`) y STAT4; autoridad: proyecto SQLite.
- [SQLite: valores de fila](https://www.sqlite.org/rowvalue.html) — comparaciones de varias columnas; autoridad: proyecto SQLite.
- [Use the Index, Luke: paginar sin OFFSET](https://use-the-index-luke.com/no-offset) — método de la clave frente a desplazamiento; autoridad: Markus Winand (texto técnico, no norma).
- [PostgreSQL: usar EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html) — costo estimado y medido en otro motor; autoridad: PostgreSQL Global Development Group.
- [Python: sqlite3](https://docs.python.org/3/library/sqlite3.html) — `set_progress_handler`; autoridad: Python Software Foundation.
- Selinger, P. G. et al., «Access Path Selection in a Relational Database Management System», ACM SIGMOD 1979 (enlace no verificado: el DOI devolvió 403 a una solicitud automatizada; búscalo por título) — origen de la elección de planes por costo estimado; autoridad: ACM.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real. Los enlaces con dirección se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron 200; la referencia de ACM se cita por título porque su enlace devolvió 403 y no pudo verificarse en esta ejecución.

## Límites y siguiente paso

Se ejecutaron cinco experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con planes y pasos idénticos entre SQLite 3.45.3 y 3.45.1. No se midió tiempo, ni lecturas de disco, ni otro motor, ni STAT4, ni `LIKE` con intercalación sin distinción de mayúsculas; la paginación con orden compuesto y los índices parciales quedan como ejercicio. El bloque continúa con `SE-P29-C013`, que sale del modelo relacional hacia dos cargas que lo estiran: series temporales y búsqueda de texto.

## Glosario

- **[optimizador](../../../glosario/entradas/o/optimizador.md):** parte del motor que elige el plan comparando costos estimados.
- **[estadística de índice](../../../glosario/entradas/e/estadistica-de-indice.md):** número de filas y media de filas por valor que el motor guarda tras `ANALYZE`.
- **[cardinalidad](../../../glosario/entradas/c/cardinalidad.md):** número de valores distintos de una columna o número de filas de un resultado.
- **[desplazamiento (`OFFSET`)](../../../glosario/entradas/d/desplazamiento.md):** cláusula que descarta las primeras filas del resultado antes de devolver la página.
- **[unión por bucles anidados](../../../glosario/entradas/u/union-por-bucles-anidados.md):** algoritmo que recorre una tabla por cada fila de la otra.
- **[tabla hash](../../../glosario/entradas/t/tabla-hash.md):** estructura que permite sondear una clave en un número casi constante de operaciones.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Búsqueda](../../../glosario/entradas/b/busqueda.md) · [Cardinalidad](../../../glosario/entradas/c/cardinalidad.md) · [Desplazamiento](../../../glosario/entradas/d/desplazamiento.md) · [Estadística de índice](../../../glosario/entradas/e/estadistica-de-indice.md) · [Índice que cubre](../../../glosario/entradas/i/indice-que-cubre.md) · [Optimizador](../../../glosario/entradas/o/optimizador.md) · [Paginación por clave](../../../glosario/entradas/p/paginacion-por-clave.md) · [Plan de ejecución](../../../glosario/entradas/p/plan-de-ejecucion.md) · [Recorrido](../../../glosario/entradas/r/recorrido.md) · [Sargable](../../../glosario/entradas/s/sargable.md) · [Selectividad](../../../glosario/entradas/s/selectividad.md) · [Tabla hash](../../../glosario/entradas/t/tabla-hash.md) · [Unión por bucles anidados](../../../glosario/entradas/u/union-por-bucles-anidados.md).

---

[← SE-P29-C011 — Almacenamiento interno: B-trees, LSM y WAL](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md) · [↑ Parte 29](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P29-C012.html) · [SE-P29-C013 — Series temporales y búsqueda →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md)
