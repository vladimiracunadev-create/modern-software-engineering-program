# SE-P20-C012 — Paginación, filtros y diseño de consultas

[← SE-P20-C011 — OAuth 2 y OpenID Connect a fondo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md) · [↑ Parte 20](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P20-C012.html) · [SE-P20-C013 — Versionado y retiro de APIs →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-versionado-y-retiro-de-apis/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que diseñes cómo una API entrega listas grandes: qué filtros y qué órdenes ofrece, cómo recuerda dónde iba el cliente y qué consulta ejecuta cada combinación. Debes poder explicar por qué una página profunda cuesta más con `offset`, por qué un recorrido con `offset` duplica u omite filas cuando otros escriben, por qué un cursor necesita una clave única y por qué cada filtro que permites es una consulta que alguien tiene que poder ejecutar con índice.

**Por qué aparece aquí.** `SE-P20-C002` presentó la paginación con una comparación entre `offset` y `keyset` sobre un recurso de entregas. Esta clase la lleva al diseño de consultas: qué pasa cuando hay filtros, órdenes variables, escrituras concurrentes y empates. Es una ampliación del bloque y se apoya en `SE-P20-C003` (el costo de las consultas) y en `SE-P20-C009` (el costo que una API puede imponer a su base de datos).

**Error conceptual que debe corregir.** Creer que paginar es añadir `limit` y `offset` a una consulta y que el cliente ya recorre la lista. La consulta es la misma, pero el servidor hace más trabajo cuanto más profunda es la página, el resultado cambia mientras se recorre y el parámetro de orden o de filtro puede disparar una consulta que recorre toda la tabla.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuánto trabajo hace SQLite para entregar la página 4 000 de una tabla de 200 000 filas con `offset` y con `keyset`; luego recorres 10 000 filas mientras otro proceso inserta o borra y cuentas qué se duplica o se omite; después recorres 12 000 filas con una clave de orden que tiene empates; y por último miras el plan de ocho combinaciones de filtro y orden con y sin índices. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación tras una demora; y [Education for Life and Work](https://nap.nationalacademies.org/resource/13398/dbasse_084153.pdf) exige devolución que explique la causa del error.

**Evidencia de aprendizaje.** `paginacion-log.md` con los pasos y tiempos de cinco profundidades, las filas duplicadas y omitidas en cuatro escenarios, las filas que alcanza un cursor con y sin desempate, la tabla de planes de ocho combinaciones y una nota con la decisión sobre cuáles de ellas ofrecerá la API.

**Límite de la conclusión.** La tabla (200 000 filas) y las escrituras son sintéticas y viven en memoria con SQLite; otro motor, otro volumen o un disco real cambian las cifras, aunque no el mecanismo. Los «pasos» son unidades de 100 instrucciones de la máquina virtual de SQLite: sirven para comparar entre sí, no son tiempo. Los milisegundos son de un equipo.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| SQLite: The Query Planner y Query Optimizer Overview | Explican cuándo SQLite busca por índice, recorre un índice o recorre la tabla y cuándo ordena aparte. | No predicen el plan de otro motor. |
| SQLite: Row Values | Permite comparar `(creada, id) > (?, ?)`, que es la condición del cursor compuesto. | No garantiza que cada motor use el índice con esa comparación. |
| Use The Index, Luke: «No offset» | Describe el método de búsqueda por clave (seek) como alternativa al `offset` y por qué el `offset` descarta filas ya leídas. | No mide el efecto en la base de datos de este experimento. |
| Google AIP-158 (paginación) | Recomienda un token de página opaco, un tamaño de página con máximo y que el servidor pueda devolver menos filas. | No impone ese diseño a otras APIs. |
| Web Linking (RFC 8288) | Define cómo anunciar la página siguiente con la relación `next` en una cabecera `Link`. | No obliga a usar cabecera en lugar del cuerpo. |

## Antes de empezar

Recupera `SE-P20-C002` y `SE-P20-C003`: sabes que un recurso se lista con `GET` y que cada consulta tiene un costo. La pregunta activa es: **¿qué consulta ejecuta el servidor cuando alguien pide la página 4 000 filtrando por curso y ordenando por fecha, y qué ve el cliente si mientras tanto otros escriben?**

## Prerrequisitos

- Haber completado `SE-P20-C002` y `SE-P20-C003`, o poder explicar la paginación por `offset` y por clave.
- Python 3.11 o posterior; el experimento usa `sqlite3` de la biblioteca estándar.
- Saber qué es un índice de base de datos de forma conceptual (una estructura ordenada que permite buscar sin recorrer la tabla).
- Saber leer un `SELECT` con `WHERE`, `ORDER BY` y `LIMIT`.

## Problema auténtico

El panel de docentes lista las entregas de un curso, con filtros por estado y orden por fecha. Con 3 000 entregas funcionaba. Con 200 000 empieza a tardar en las páginas finales; un docente que recorre la lista ve la misma entrega dos veces mientras llegan entregas nuevas; otro nota que una entrega que existía nunca apareció después de que se borraran dos; un integrador que pide `?orden=titulo&limite=100000` dispara una consulta que ordena toda la tabla; y un cliente que pagina por fecha pierde filas cuando varias entregas llegan en el mismo segundo.

## Objetivos observables

Al terminar podrás:

1. explicar por qué el costo de una página con `offset` crece con la profundidad y el de una con clave no;
2. medir cuántas filas se duplican u omiten al recorrer una lista con escrituras concurrentes, con `offset` y con clave;
3. diseñar un cursor con una clave única y demostrar qué se pierde con una clave con empates;
4. decidir qué filtros y órdenes ofrece una API y comprobar con el plan de ejecución qué consulta dispara cada uno;
5. declarar qué garantiza y qué no garantiza el recorrido: vista estable, instantánea o ninguna.

## Mapa conceptual

![Diagrama de flujo con 7 pasos. Recorrido: «Solicitud con filtro, orden y cursor»; luego «Validar contra una lista permitida»; luego «400» y «Consulta con clave única y limite»; luego «Índice que sirve filtro y orden»; luego «Página y cursor siguiente»; luego «Cliente». Retornos: «Cliente» lleva a «Solicitud con filtro, orden y cursor» (cursor opaco).](../../../site/assets/figures/mermaid-72afa1f59e.svg)

El mapa se lee de la solicitud a la página: el servidor valida el filtro y el orden contra una lista permitida, construye una consulta con una clave única y un límite, la ejecuta contra un índice que sirve a ambos y devuelve la página con un cursor opaco que el cliente reenvía. Cada paso puede fallar por separado: una combinación no permitida se rechaza con un error, y una consulta sin índice es un fallo de diseño que solo se ve al crecer la tabla.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Costo del `offset` | El tiempo de una página depende de lo profunda que sea y el servidor paga por filas que nadie recibe. | Pasos y tiempos en cinco profundidades |
| Consistencia del recorrido | Quien recorre mientras otros escriben puede ver filas repetidas o no ver filas que existen. | Duplicadas y omitidas con altas y bajas |
| Clave única del cursor | Con empates, un cursor que compara solo el valor de orden salta filas. | Filas entregadas con clave simple y compuesta |
| Filtros y órdenes permitidos | Cada combinación es una consulta; las que no tienen índice recorren la tabla. | Plan y pasos de ocho combinaciones |
| Contrato del cursor | El cliente no debe interpretar el cursor, y el servidor debe poder rechazar uno ajeno o alterado. | Pruebas de cursor alterado y de otro filtro |

## Conceptos y decisiones

### 1. Por qué el `offset` cuesta más cuanto más profundo

`LIMIT 50 OFFSET 199950` pide las filas 199 951 a 200 000, pero la base de datos no puede saltar directamente a la fila 199 951: debe recorrer y descartar las 199 950 anteriores. El trabajo por página crece de forma lineal con la profundidad, y se paga por filas que el cliente nunca recibe. Un cursor por clave evita ese descarte: la condición `WHERE (creada, id) > (?, ?)` usa un índice para situarse directamente después de la última fila entregada y lee solo las 50 siguientes. Su costo no depende de la profundidad.

### 2. Un recorrido que cambia mientras se hace

Una paginación por `offset` identifica «la página 12», no «las filas que siguen a esta». Si alguien inserta 20 filas al principio mientras el cliente va por la página 12, todo se desplaza: las últimas filas de la página anterior reaparecen al principio de la siguiente (duplicadas). Si alguien borra 20 filas ya entregadas, todo sube y se salta un bloque de filas vivas (omitidas). Un cursor por clave recuerda un valor y no una posición: las filas nuevas que entran antes del cursor no se ven y las borradas no desplazan nada. A cambio, el recorrido no es una instantánea: no incluye lo que llegó después de empezar y puede ver cambios en filas que aún no entregó. Si hace falta una vista congelada hay que construirla (una transacción con aislamiento de instantánea o un tope de fecha de creación fijado en el primer cursor).

### 3. Clave única del cursor y empates

El cursor funciona si la clave de orden es **única**. Con `ORDER BY creada` y marcas de tiempo a la resolución del segundo, varias filas comparten valor. Un cursor que dice «dame las filas con `creada` mayor que la última» salta todas las que empatan con ella y no entraron en la página. El remedio es añadir una columna única al final del orden (`ORDER BY creada, id`) y comparar con la pareja completa: `(creada, id) > (?, ?)`. Es un desempate sin significado de negocio, pero obligatorio. Para ir hacia atrás se invierte el orden y la comparación y se devuelve la lista al revés.

### 4. Filtros y órdenes como lista permitida

Cada combinación de filtro y orden que acepta la API es una consulta distinta. Si el servidor acepta cualquier campo en `?orden=`, un cliente puede disparar `ORDER BY titulo` sobre toda la tabla. La decisión de diseño es declarar la lista de combinaciones permitidas (por ejemplo, filtro por curso o por estado, orden por fecha de creación), crear el índice que sirve a cada una y rechazar el resto con un 400 que lo diga. Un índice `(curso, creada, id)` sirve para «las entregas de este curso por fecha»; no sirve para ordenar por título. Un filtro por texto con `LIKE '%…%'` no usa ningún índice ordinario y exige otra herramienta (búsqueda de texto), que no se ofrece como filtro corriente.

### 5. El contrato del cursor y el tamaño de página

El cursor se devuelve como un **token opaco**: el cliente no lo construye ni lo interpreta, solo lo reenvía. Eso permite cambiar su contenido sin romper a nadie, y permite al servidor firmarlo y atarlo al filtro y al orden con que se creó, de modo que un cursor reutilizado con otro filtro o alterado se rechace. El tamaño de página tiene un valor por defecto y un máximo: una petición de 100 000 filas es una forma de agotar memoria, y el servidor puede devolver menos filas de las pedidas. Para anunciar la página siguiente se puede usar la cabecera `Link` con la relación `next` (RFC 8288) o un campo en el cuerpo; el contrato lo documenta y es el mismo en todos los recursos.

### Qué cuesta una página profunda

Se crea una tabla de 200 000 entregas (id, curso, estado, fecha y título; semilla 1414) con un índice `(creada, id)` y se mide el trabajo de SQLite con un manejador de progreso (una unidad por cada 100 instrucciones de la máquina virtual). Para páginas de 50 filas, en las páginas 1, 10, 100, 1 000 y 4 000, el `offset` necesita **5, 18, 154, 1 504 y 6 003** pasos; el cursor por `(creada, id)`, **4, 6, 7, 7 y 7**. El tiempo medido en Windows pasó de 0,14 ms a 8,54 ms con `offset` y se mantuvo entre 0,07 y 0,11 ms con cursor.

```python
# keyset: la condición se apoya en el índice (creada, id)
"select * from entregas where (creada, id) > (?, ?) order by creada, id limit ?"
```

![Líneas en escala logarítmica con los pasos de SQLite por página de 50 filas: con offset crecen de 5 a 6 003 entre la página 1 y la 4 000; con keyset se quedan entre 4 y 7.](../../../content/part-20/figures/se-p20-c012-coste-de-offset-y-keyset-segun-la-profundidad.svg)

**Cómo leer la figura.** El eje horizontal es la profundidad de la página y el vertical, en escala logarítmica, los pasos de la máquina virtual; la línea coral (`offset`) sube casi en línea recta y la teal (cursor) es plana. **Dónde deja de valer:** la tabla es sintética, vive en memoria y tiene un índice que sirve al orden; con una consulta que no pueda apoyarse en un índice, el cursor tampoco sería plano. Los pasos fueron idénticos con SQLite 3.45.3 (Windows) y 3.45.1 (Ubuntu bajo WSL2); los milisegundos son de un equipo.

### Un recorrido con escrituras concurrentes

Se recorren 10 000 filas ordenadas por fecha descendente y `id` descendente, con páginas de 50 (200 páginas). En el escenario de altas, cada 40 páginas entran 20 filas nuevas (100 en total); en el de bajas, cada 40 páginas se borran 20 filas ya entregadas. Con `offset`, las altas devuelven **10 100** filas: **100 duplicadas**; las bajas devuelven 9 920 y dejan **80 filas vivas sin entregar**. Con cursor, ni las altas ni las bajas producen duplicadas ni omitidas: **0 y 0**.

![Barras agrupadas: con offset y altas se entregan 100 filas duplicadas; con offset y bajas se omiten 80 filas vivas; con keyset no hay duplicadas ni omitidas en ninguno de los dos escenarios.](../../../content/part-20/figures/se-p20-c012-duplicadas-y-omitidas-bajo-escritura.svg)

**Cómo leer la figura.** Cada grupo es una combinación de método y tipo de escritura; la barra coral cuenta filas duplicadas y la dorada, filas vivas que nunca se entregaron. **Dónde deja de valer:** el ritmo de escritura (20 filas cada 40 páginas) lo elige el autor, y el cursor da una vista que no contiene lo nuevo, no una instantánea: una fila modificada después de empezar puede verse en su estado nuevo. Tampoco cubre el borrado de la fila donde está el cursor, que con una clave de orden se resuelve sin problema pero con un identificador de fila no.

### Un cursor con empates

Se crean 12 000 filas con solo cuatro valores distintos de fecha. Un cursor que compara **solo la fecha** entrega **400** filas, 100 por valor, y se salta las 11 600 restantes: cuando una página termina en medio de un grupo de empatadas, todas las demás de ese valor quedan atrás. Con el cursor compuesto `(fecha, id)` entrega las **12 000**.

![Barras: con 12 000 filas y cuatro fechas distintas, un cursor que compara solo la fecha entrega 400; el cursor compuesto por fecha e identificador entrega las 12 000.](../../../content/part-20/figures/se-p20-c012-cursor-con-empates.svg)

**Cómo leer la figura.** Cada barra son las filas que consigue entregar un recorrido completo; la corta es el cursor sin desempate. **Dónde deja de valer:** cuatro valores distintos es un caso extremo para hacer visible el defecto; con marcas de tiempo de milisegundos las pérdidas son pocas, pero aparecen siempre que un empate cruce el borde de una página, y ocurren en silencio.

### Qué consulta dispara cada filtro y cada orden

Con las 200 000 filas y dos índices, `(creada, id)` y `(curso, creada, id)`, se mira el plan y se miden los pasos de la primera página de ocho combinaciones. Tres **buscan por índice** (curso con orden por fecha: **5** pasos; curso y estado: **12**; curso con orden por título: **461**, porque el índice sirve al filtro pero no al orden y ordena aparte). Tres **recorren un índice** en su orden (sin filtro por fecha: **4**; estado por fecha: **9**; título que contiene «99»: **153**). Dos **recorren la tabla y ordenan**: estado por título, **10 031**, y sin filtro por título, **14 015**. Sin ningún índice, las ocho recorren la tabla y ordenan aparte.

![Barras con los pasos de SQLite para la primera página de ocho combinaciones de filtro y orden: entre 4 y 12 si un índice sirve al filtro y al orden, 153 y 461 en los casos intermedios y más de 10 000 al recorrer la tabla y ordenar.](../../../content/part-20/figures/se-p20-c012-trabajo-por-filtro-y-orden.svg)

**Cómo leer la figura.** Cada barra es la primera página de una combinación y su longitud, el trabajo de la base de datos; la etiqueta dice qué hace el plan. Las verdes son las que la API puede ofrecer sin riesgo; las coral, las que una petición cualquiera convertiría en una consulta de toda la tabla. **Dónde deja de valer:** los planes son los de SQLite 3.45.x y otro motor puede elegir distinto; «estado por fecha» es barato porque un tercio de las filas cumple el filtro y 50 se encuentran pronto, y no lo sería con un filtro muy selectivo. El punto es que cada combinación permitida es una promesa de rendimiento.

## Definiciones de trabajo

- **[paginación por desplazamiento (`offset`)](../../../glosario/entradas/p/paginacion-por-desplazamiento.md):** entrega la página N pidiendo saltar las N × tamaño filas anteriores.
- **[paginación por clave (`keyset`, cursor)](../../../glosario/entradas/p/paginacion-por-clave.md):** entrega las filas que siguen a una clave dada, usando un índice para situarse.
- **[desempate](../../../glosario/entradas/d/desempate.md):** columna única añadida al final del orden para que la clave del cursor identifique una sola fila.
- **[token opaco](../../../glosario/entradas/t/token-opaco.md):** valor que el cliente reenvía sin interpretarlo y que el servidor puede firmar y ligar a su solicitud.
- **[plan de ejecución](../../../glosario/entradas/p/plan-de-ejecucion.md):** descripción que da el motor de cómo resolverá una consulta (índice usado, recorrido, orden aparte).

Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El fragmento muestra el plan de una consulta ordenada. Antes de ejecutarlo, predice si SQLite ordenará aparte.

```python
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("create table e(id integer primary key, creada integer, titulo text)")
db.execute("create index ix on e(creada, id)")
for q in ("order by creada, id", "order by titulo, id"):
    print(q, [r[3] for r in db.execute("explain query plan select * from e " + q + " limit 50")])
```

Resultado: el primero usa el índice y no ordena aparte; el segundo recorre la tabla y usa una estructura temporal para ordenar. Repite con otra versión de SQLite y compara los textos: el plan puede variar, pero la diferencia entre ambos casos es el criterio.

## Ejemplo profesional

La plataforma ofrece `GET /entregas?curso=&estado=&orden=creada&limite=50&cursor=`. El servidor valida `orden` contra `creada`, rechaza el resto con un 400 que enumera los valores válidos, limita `limite` a 100, construye `ORDER BY creada DESC, id DESC` y devuelve el cursor como un token firmado que incluye el filtro y el orden. El panel nunca pide el total (un `COUNT(*)` con filtro puede costar tanto como recorrer los resultados; no se midió en esta clase) y usa «hay más» como señal. Compara este diseño con el original en tres casos: una página profunda, un cursor reutilizado con otro curso y una petición con `limite=100000`.

## Práctica guiada

1. Predice cuántos pasos hará el `offset` en la página 4 000 y cuántos el cursor; ejecuta `python scripts/experiments_part20_ext.py paginacion`.
2. Repite la medición con 20 000 y con 2 000 000 de filas y representa cómo cambia la relación.
3. Recorre la lista mientras otro hilo inserta y otro borra, y cuenta duplicadas y omitidas con ambos métodos.
4. Provoca el defecto de los empates con una clave simple y corrígelo con el desempate.
5. Escribe la lista de combinaciones permitidas y el índice de cada una; mira el plan de cada combinación.
6. Diseña el token opaco: qué contiene, cómo se firma y qué hace el servidor con uno alterado.
7. Entrega `paginacion-log.md` y pide a otra persona que añada un orden nuevo y que diga qué índice necesita.

## Ejercicios

1. **Costo:** estima cuántas filas descarta `OFFSET 100000` de una página de 20 y explica por qué importa si cada fila se une con otra tabla.
2. **Cursor:** escribe la consulta del cursor para orden descendente por fecha y la de «página anterior».
3. **Empates:** diseña la clave de cursor de un recurso que se ordena por puntuación (muchos empates) y justifica el desempate.
4. **Contrato:** define qué responde la API ante un cursor firmado con otro filtro, ante uno expirado y ante uno con la firma alterada.

## Reto verificable

Entrega `paginacion-log.md` con los pasos de las cinco profundidades, el recuento de duplicadas y omitidas de los cuatro escenarios, las filas entregadas con las dos claves y la tabla de ocho planes. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede señalar qué combinación de la tabla no debe ofrecerse sin un índice nuevo. No se aprueba por usar un cursor: debe mostrarse qué se pierde sin el desempate.

## Caso conductor

La plataforma de entregas ya autentica y emite tokens con cuidado (`SE-P20-C005`, `SE-P20-C011`). Ahora lista sin que las páginas finales cuesten más. Recupera `SE-P20-C009`: el límite de peticiones protege la API, pero una consulta de toda la tabla la agota con una sola; la lista permitida de filtros y órdenes y el máximo de página son el control que falta. Cambia después una sola decisión, el tamaño máximo de página de 100 a 500, y revisa qué cambia en memoria, en latencia y en la tabla de planes.

## Preguntas frecuentes

### ¿Y si el cliente necesita ir directamente a la página 500?

Entonces `offset` es el contrato correcto y hay que asumir su costo; es razonable en listas pequeñas o con profundidad máxima declarada. Para listas grandes, la API ofrece filtros más precisos o un orden que permita al cliente acotar, no un salto arbitrario.

### ¿Por qué no devolver el total de filas?

Porque contar con un filtro puede costar tanto como recorrer los resultados (no se midió aquí) y la cifra cambia mientras el cliente pagina. Un «hay más» y, si hace falta, una cifra aproximada documentada como tal, cuestan menos y dicen lo que el cliente necesita.

### ¿El cursor da una instantánea del conjunto?

No. Da un recorrido sin duplicadas ni omitidas respecto de la clave, pero no incluye lo que se inserta antes del cursor y muestra el estado actual de las filas que aún no entregó. Una instantánea exige un mecanismo adicional y su costo se declara.

### ¿Un cursor en base64 de la última fila es opaco?

Es opaco solo si el contrato prohíbe interpretarlo; un base64 de `id=42` invita a construirlo a mano. Un token firmado y ligado al filtro impide fabricarlo y permite cambiar su contenido sin avisar.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **una lista deja de entregar filas que existen**. Con 12 000 filas y cuatro fechas distintas, recorre la lista con un cursor que compara solo la fecha. **Síntoma:** el recorrido termina con 400 filas y ningún error. **Hipótesis rivales:** (a) el servidor corta la lista; (b) la clave de orden tiene empates. **Prueba:** cuenta cuántas filas tienen cada valor de la clave y repite el recorrido con `(fecha, id)`. **Causa:** el cursor identifica un valor, no una fila, y todas las filas que empatan con la última de la página se saltan. **Corrección:** añadir el identificador al orden y comparar la pareja. **Regresión:** una prueba que crea muchas filas con la misma fecha y comprueba que el recorrido entrega todas, en ambos sentidos.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| Las últimas páginas tardan cada vez más | `offset` sobre tablas grandes | Cursor por clave con un índice que sirva al orden |
| Una fila aparece dos veces | Altas durante un recorrido por `offset` | Cursor por clave, o instantánea si se exige |
| Faltan filas sin error | Cursor con clave de orden con empates | Desempate con una columna única |
| Una petición agota la memoria | Sin máximo de tamaño de página | Valor por defecto y máximo documentados |
| Un orden arbitrario recorre la tabla | `?orden=` acepta cualquier campo | Lista permitida y un índice por combinación |

## Entorno y archivos clave

```text
work/SE-P20-C012/
├── README.md
├── paginacion/
│   ├── consultas.py
│   ├── cursor.py
│   └── planes.py
├── tests/test_cursor.py
└── evidence/paginacion-log.md
```

El `README` declara plataforma, versión de Python y de SQLite, semilla (1414) y comandos. El experimento es `scripts/experiments_part20_ext.py paginacion` y usa `sqlite3`, `random` y `time`; los recuentos y los pasos fueron idénticos en CPython 3.12.9 con SQLite 3.45.3 (Windows 11) y CPython 3.12.3 con SQLite 3.45.1 (Ubuntu bajo WSL2); los tiempos son de cada equipo.

## Seguridad, ética y accesibilidad

- valida filtro, orden y tamaño de página contra listas permitidas antes de construir la consulta, y usa parámetros, nunca texto concatenado;
- firma el cursor y lígalo al filtro y al orden para que no sirva para leer otro conjunto de datos;
- aplica la autorización por objeto (`SE-P20-C005`) en cada página y no solo en la primera;
- no uses un cursor que contenga datos personales legibles;
- documenta el contrato de paginación de modo que una persona con lector de pantalla o con una herramienta de automatización pueda seguirlo sin interpretar una interfaz visual.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «añade paginación» tiende a escribir `LIMIT` y `OFFSET` y a aceptar cualquier campo de orden. Pídele la lista de combinaciones permitidas, el plan de ejecución de cada una, una prueba con filas empatadas y otra con escrituras durante el recorrido. Revisa especialmente si el orden termina en una columna única: sin ella, el cursor pierde filas sin avisar.

## Transferencia

Traslada el experimento a otro de los dominios persistentes (por ejemplo, un historial de pedidos ficticio): cambia las columnas y conserva el procedimiento de medir pasos por profundidad, contar duplicadas y omitidas, forzar empates y mirar el plan de cada combinación. La transferencia está lograda cuando explicas qué dependía de SQLite y de la tabla sintética y qué es un principio general.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de por qué el `offset` descarta filas y el cursor no |
| corrección | pasos, duplicadas, omitidas y filas entregadas reproducibles |
| diseño | lista de combinaciones permitidas con su índice y el contrato del cursor |
| diagnóstico | reproducción de la pérdida silenciosa de filas con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se probó: otro motor, un disco real y una instantánea transaccional |
| reproducibilidad | versiones, semilla, comandos, salida y límites declarados |

## Fuentes

- [SQLite: The SQLite Query Planner](https://www.sqlite.org/queryplanner.html) — búsqueda por índice, recorrido y orden aparte; autoridad: SQLite.
- [SQLite: Query Optimizer Overview](https://www.sqlite.org/optoverview.html) — uso de índices y de `ORDER BY`; autoridad: SQLite.
- [SQLite: Row Values](https://www.sqlite.org/rowvalue.html) — comparación `(a, b) > (?, ?)`; autoridad: SQLite.
- [Use The Index, Luke: paginar sin offset](https://use-the-index-luke.com/no-offset) — método de búsqueda por clave frente al `offset`; autoridad: Markus Winand (material didáctico de referencia, no una norma).
- [Google AIP-158: Pagination](https://google.aip.dev/158) — token de página opaco, tamaño máximo y respuestas con menos filas; autoridad: Google (guía de diseño de API, no un estándar).
- [Web Linking (RFC 8288)](https://www.rfc-editor.org/rfc/rfc8288) — relación `next` en la cabecera `Link`; autoridad: IETF.
- [Python: sqlite3](https://docs.python.org/3/library/sqlite3.html) — interfaz y manejador de progreso del experimento; autoridad: Python Software Foundation.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real. Los enlaces se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron; eso no verifica que cada afirmación esté en el pasaje citado.

## Límites y siguiente paso

Se ejecutaron cuatro experimentos con datos sintéticos en Windows y Ubuntu (WSL2): los recuentos y los pasos son idénticos y los tiempos de cada equipo. No se midió ninguna base de datos de producción, un motor distinto de SQLite ni una instantánea transaccional. La siguiente clase pregunta qué ocurre cuando el contrato de esta lista cambia mientras hay clientes que ya la consumen.

## Glosario

- **[cursor](../../../glosario/entradas/c/cursor.md):** valor que identifica el punto del que continúa un recorrido.
- **[índice compuesto](../../../glosario/entradas/i/indice-compuesto.md):** índice sobre varias columnas, útil para un filtro seguido de un orden.
- **[recorrido de tabla](../../../glosario/entradas/r/recorrido-de-tabla.md):** plan que lee todas las filas aunque la consulta pida solo unas pocas.
- **[selectividad](../../../glosario/entradas/s/selectividad.md):** proporción de filas que cumple un filtro; cuanto menor, más útil el índice.
- **[instantánea](../../../glosario/entradas/i/instantanea.md):** vista de los datos en un instante, que no cambia mientras se lee.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Cursor](../../../glosario/entradas/c/cursor.md) · [Desempate](../../../glosario/entradas/d/desempate.md) · [Índice compuesto](../../../glosario/entradas/i/indice-compuesto.md) · [Instantánea](../../../glosario/entradas/i/instantanea.md) · [Paginación por clave](../../../glosario/entradas/p/paginacion-por-clave.md) · [Paginación por desplazamiento](../../../glosario/entradas/p/paginacion-por-desplazamiento.md) · [Plan de ejecución](../../../glosario/entradas/p/plan-de-ejecucion.md) · [Recorrido de tabla](../../../glosario/entradas/r/recorrido-de-tabla.md) · [Selectividad](../../../glosario/entradas/s/selectividad.md) · [Token opaco](../../../glosario/entradas/t/token-opaco.md).

---

[← SE-P20-C011 — OAuth 2 y OpenID Connect a fondo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md) · [↑ Parte 20](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P20-C012.html) · [SE-P20-C013 — Versionado y retiro de APIs →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-versionado-y-retiro-de-apis/README.md)
