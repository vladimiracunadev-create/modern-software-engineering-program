# SE-P20-C017 — Pruebas de API

[← SE-P20-C016 — Webhooks y eventos salientes](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md) · [↑ Parte 20](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P20-C017.html) · [SE-P20-C011 — Taller: reparar una API insegura e inconsistente →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-taller-reparar-una-api-insegura-e-inconsistente/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de medir una suite de pruebas por cuántas pruebas tiene o cuántas líneas ejecuta, y empieces a medirla por los defectos que detecta. Debes poder diseñar la mezcla de pruebas de una API (ejemplos, bordes, propiedades, contrato), demostrar con defectos introducidos a propósito qué ve y qué no ve cada una, y mantener las pruebas independientes entre sí para que su resultado no dependa del orden en que se ejecutan.

**Por qué aparece aquí.** Las clases `SE-P20-C001` a `SE-P20-C016` construyeron una API con contrato, errores, identidad, idempotencia, trabajos, caché, versiones y eventos salientes. Cada una dejó «una prueba que reproduce el fallo». Esta clase pregunta si esas pruebas, juntas, protegen la API, y prepara el taller de `SE-P20-C011`, que usa tres suites contra una API defectuosa. Es una ampliación del bloque: explica *por qué* las suites del taller detectan lo que detectan.

**Error conceptual que debe corregir.** Creer que una suite con buena cobertura de líneas protege una API. Una suite puede ejecutar todas las líneas de un manejador y comprobar casi nada de lo que devuelven; la cobertura mide qué código se recorrió, no qué comportamiento se verificó.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántos de catorce defectos detecta una suite de ejemplos del camino feliz; luego mides cuatro suites contra los mismos defectos y comparas cada una con su cobertura de líneas; después combinas dos suites pequeñas y comparas con una de dos mil entradas aleatorias; y por último ejecutas cuatro pruebas en doscientos órdenes, con y sin datos compartidos. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación tras una demora; y [Education for Life and Work](https://nap.nationalacademies.org/resource/13398/dbasse_084153.pdf) exige devolución que explique la causa del error.

**Evidencia de aprendizaje.** `pruebas-log.md` con la tabla de catorce defectos por suite, la cobertura de cada suite, la lista de supervivientes con su explicación (incluido cuál es equivalente), la comparación de órdenes de ejecución y una nota que diga qué suite añadirías primero a tu propio servicio y por qué.

**Límite de la conclusión.** El manejador (38 líneas), los catorce defectos y las suites los escribió el autor para la clase: no representan los defectos de un servicio real ni la frecuencia con que aparecen. Las cifras de detección dependen de esos catorce defectos. El experimento de orden se construyó con pruebas que dependen de un estado compartido, de modo que su porcentaje es alto por diseño y muestra el mecanismo, no su frecuencia.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| Jia y Harman, «An Analysis and Survey of the Development of Mutation Testing» (IEEE TSE, 2011) | Describe la técnica de introducir defectos pequeños y comprobar si las pruebas los detectan, y la noción de mutante equivalente. | No dice qué puntuación de mutantes es suficiente para un servicio. |
| Hypothesis (documentación) | Explica la prueba basada en propiedades: se describen invariantes y la herramienta genera entradas y reduce los fallos a un ejemplo mínimo. | No garantiza que las propiedades elegidas sean las que importan. |
| Schemathesis (documentación) | Explica cómo generar casos de prueba de una API a partir de su esquema OpenAPI y comprobar sus respuestas. | No sustituye las propiedades de negocio que el esquema no expresa. |
| Pact (documentación) | Explica las pruebas de contrato dirigidas por el consumidor: el consumidor declara lo que necesita y el proveedor lo verifica. | No sustituye las pruebas de integración con el sistema completo. |
| The Practical Test Pyramid (Martin Fowler) | Propone muchas pruebas rápidas de bajo nivel y pocas de extremo a extremo, y distingue pruebas de contrato. | No fija proporciones numéricas válidas para cualquier servicio. |
| Eradicating Non-Determinism in Tests (Martin Fowler) | Describe las causas de pruebas que a veces pasan y a veces fallan, entre ellas el estado compartido y el orden. | No mide su frecuencia. |

## Antes de empezar

Recupera `SE-P20-C004` y `SE-P20-C005`: la API valida lo que entra, responde con errores de forma única y comprueba quién es cada solicitante. La pregunta activa es: **si alguien introduce hoy un defecto pequeño en el manejador de altas, ¿qué prueba falla y cuál sigue en verde?**

## Prerrequisitos

- Haber completado `SE-P20-C004` y `SE-P20-C005`, o poder explicar el contrato de errores y la comprobación de dueño.
- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar (`random`, `sys`, `time`).
- Saber escribir una prueba unitaria sencilla (una función que falla si lo esperado no ocurre).
- Saber qué es una cobertura de líneas de forma conceptual (las líneas que se ejecutaron al correr las pruebas).

## Problema auténtico

El manejador de altas de entregas tiene 38 líneas y una suite de tres pruebas que pasa siempre. Un martes, una refactorización cambia `len(titulo) > 120` por `len(titulo) > 121`; el jueves, otra deja de comprobar la matrícula de la persona. El viernes, una nota se guarda con el peso como texto y una aplicación móvil falla al leerla. La suite sigue en verde en los tres casos y la herramienta de cobertura informa de un 75 %. El equipo concluye que «las pruebas no sirven», pero lo que falla es lo que las pruebas comprueban, no que existan.

## Objetivos observables

Al terminar podrás:

1. introducir defectos pequeños (mutantes) en un manejador y medir cuáles detecta una suite;
2. distinguir qué cubre una suite (líneas ejecutadas) de qué verifica (defectos detectados) con cifras;
3. escribir pruebas de ejemplos, de bordes, de propiedades y de contrato y explicar qué clase de defecto ve cada una;
4. reconocer un mutante equivalente y explicar por qué sobrevive sin ser un hueco de la suite;
5. aislar los datos de cada prueba y demostrar con órdenes aleatorios que el resultado deja de depender del orden.

## Mapa conceptual

![Diagrama de flujo con 8 pasos. Recorrido: «Defectos introducidos»; luego «Manejador»; luego «Pruebas de ejemplos», «Pruebas de bordes», «Pruebas de propiedades» y «Pruebas de contrato»; luego «Detectados y supervivientes»; luego «Qué suite añadir».](../../../site/assets/figures/mermaid-cef081be93.svg)

El mapa se lee de los defectos a la decisión: se introducen defectos en el manejador, cada tipo de prueba intenta detectarlos y el recuento de detectados y supervivientes indica qué tipo falta. La cobertura de líneas no aparece como una flecha porque no mide ese resultado. No es una jerarquía de calidad: las cuatro clases de prueba responden preguntas distintas.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Defectos introducidos (mutantes) | Es la manera de comprobar que una prueba falla cuando debe. | Catorce defectos y su detección por suite |
| Cobertura frente a detección | Una suite puede ejecutarlo todo y comprobar poco. | Cobertura y detección de cuatro suites |
| Pruebas de propiedades | Generan entradas que nadie pensó y comprueban invariantes. | Detección con 2 000 entradas y mutante superviviente |
| Pruebas de contrato | Detectan cambios de forma entre quien produce y quien consume. | Defectos de forma que solo ve el contrato |
| Aislamiento de datos | Pruebas que comparten estado pasan o fallan según el orden. | Órdenes que fallan con y sin aislamiento |

## Conceptos y decisiones

### 1. Probar una prueba: los defectos introducidos

Una prueba que nunca ha fallado no demuestra nada: quizá no comprueba lo que parece. La técnica de **pruebas de mutación** introduce un defecto pequeño en el código (cambiar un `>` por `>=`, quitar una comprobación, devolver 200 en lugar de 201) y ejecuta la suite: si algo falla, el **mutante fue detectado**; si todo pasa, **sobrevive** y señala una comprobación que falta. La puntuación es la fracción detectada. Un mutante **equivalente** es uno que no cambia el comportamiento observable (por ejemplo, quitar una comprobación redundante) y no puede detectarse porque no hay diferencia que ver; distinguirlos de los huecos reales exige leer el código.

### 2. Cobertura de líneas: qué mide y qué no

La cobertura registra qué líneas se ejecutaron. Una prueba que llama al manejador con un caso válido ejecuta el camino feliz, pero no comprueba si el peso es entero, si el título cabe ni si la matrícula existe: esas líneas *se ejecutan* y *no se verifican*. Es una cota inferior útil (una línea sin ejecutar no está probada) y una cota superior engañosa (una línea ejecutada puede no estar comprobada). La cobertura sirve para encontrar código que ninguna prueba toca, no para concluir que lo que se toca está bien.

### 3. Las cuatro clases de prueba y qué ven

Las **pruebas de ejemplos** son casos escritos a mano con su resultado esperado; son legibles y documentan el uso, pero cubren lo que alguien imaginó. Las **pruebas de bordes** eligen los valores donde cambia el comportamiento (el título de 120 y de 121 caracteres, el peso 0 y 101) y detectan los errores de desigualdad. Las **pruebas de propiedades** describen invariantes que deben cumplirse para cualquier entrada («una petición inválida nunca devuelve 2xx», «una válida repetida devuelve 409») y una herramienta genera muchas entradas y reduce un fallo a un ejemplo mínimo; ven combinaciones que nadie escribió. Las **pruebas de contrato** comprueban la forma de lo que se devuelve (campos, tipos, código) contra un esquema; ven los cambios de forma aunque los valores sean correctos, y entre servicios permiten que el consumidor declare lo que necesita y el proveedor lo verifique.

### 4. Equilibrar la suite

Las pruebas rápidas y numerosas de bajo nivel (el manejador sin red) se combinan con pocas pruebas de integración y de extremo a extremo, más lentas y frágiles, según la idea de la pirámide de pruebas; las de contrato cubren las fronteras entre servicios sin levantar todo el sistema. La proporción depende del costo de cada tipo en el servicio concreto y se decide con datos: qué defectos escaparon a producción y qué prueba los habría detectado.

### 5. Aislamiento: que el orden no importe

Una prueba debe producir el mismo resultado sola, antes o después de cualquier otra. Cuando varias comparten una base de datos, un archivo o una variable global, el resultado depende del orden que elija el ejecutor, un filtro o el paralelismo, y los fallos aparecen y desaparecen. La corrección es que cada prueba construya sus datos desde cero o los restaure al terminar. Fowler agrupa estas causas bajo el no determinismo en las pruebas.

### Catorce defectos y cuatro suites

El experimento define el manejador de `POST /entregas` (valida forma, título, peso, curso y matrícula, rechaza duplicados y devuelve la entrega creada con 201) y catorce defectos que se activan de uno en uno: no comprobar el tipo del título, aceptar un título vacío, cambiar el límite de 120 a 121, aceptar un booleano como entero, cambiar el límite del peso, rechazar el peso cero, aceptar un curso inexistente, no comprobar la matrícula, aceptar duplicados, no guardar el autor, devolver 200 en lugar de 201, omitir el `id` de la respuesta, devolver el peso como texto y exponer campos internos. Cuatro suites intentan detectarlos (una excepción también cuenta como detección). Los **ejemplos del camino feliz** detectan **2 de 14**; la **comprobación de contrato de las respuestas**, **5**; los **casos de borde** (11 casos), **10**; y las **propiedades con 2 000 entradas** (semilla 1818), **13**. Las dos suites pequeñas juntas, bordes y contrato, detectan **13**.

```python
# una propiedad: una petición inválida nunca devuelve 2xx ni un cuerpo con otra forma que {"error": ...}
if not valido and (s < 400 or set(r) != {"error"}):
    return True   # defecto detectado
```

![Barras con los catorce defectos detectados por cada suite: dos los ejemplos del camino feliz, cinco el contrato de las respuestas, diez los casos de borde y trece las propiedades con dos mil entradas.](../../../content/part-20/figures/se-p20-c017-defectos-detectados-por-suite.svg)

**Cómo leer la figura.** Cada barra es una suite y su longitud, los defectos detectados de catorce. El único superviviente de las propiedades, aceptar un curso inexistente, es un **mutante equivalente**: la comprobación de matrícula, que va después, ya devuelve 404 para un curso que no existe, así que el comportamiento observable no cambia. Las propiedades logran 13 porque generan combinaciones que los ejemplos no escribieron, y la unión de bordes y contrato llega a la misma cifra con mucho menos trabajo de ejecución. **Dónde deja de valer:** catorce defectos escritos por el autor sobre un manejador de 38 líneas no son una muestra de los defectos reales; la ordenación de las suites es robusta a estos defectos, no a otros.

### Cobertura frente a detección

En la misma ejecución se midió con `sys.settrace` qué líneas del manejador ejecuta cada suite sin ningún defecto. Veintiocho líneas son alcanzables (las otras 10 de las 38 solo existen para activar un defecto o no se ejecutan sin él). Los **ejemplos del camino feliz** ejecutan **21 de 28** (75 %) y detectan el **14 %** de los defectos; el **contrato** ejecuta también 21 (75 %) y detecta el **36 %**; los **casos de borde** y las **propiedades** ejecutan **28 de 28** (100 %) y detectan el **71 %** y el **93 %**.

![Barras agrupadas con la cobertura de líneas y los defectos detectados por suite: 75 y 14 por ciento en los ejemplos, 75 y 36 en el contrato, 100 y 71 en los casos de borde y 100 y 93 en las propiedades.](../../../content/part-20/figures/se-p20-c017-cobertura-frente-a-deteccion.svg)

**Cómo leer la figura.** Cada grupo compara dos medidas de una misma suite: el azul oscuro son las líneas alcanzables que ejecuta y el verde, los defectos que detecta. Dos suites con el mismo 100 % ejecutado detectan el 71 % y el 93 %. **Dónde deja de valer:** las 28 líneas son las que alguna suite ejecuta sin defectos, y la cobertura de ramas o de condiciones daría otra cifra; la relación entre cobertura y detección depende del manejador y de los defectos, y no es una ley.

### Órdenes de ejecución

Se escriben cuatro pruebas sobre el mismo manejador (crear una entrega, crear dos iguales y esperar un 409, crear en otro curso y esperar el identificador 1, y comprobar que no hay entregas) y se ejecutan en 200 órdenes aleatorios (semilla 1919). Si **comparten una base**, falla alguna en **193 de 200** órdenes; si **cada prueba parte de una base nueva**, en **0**.

![Barras con doscientos órdenes aleatorios de cuatro pruebas: 193 fallan si comparten una base y ninguno si cada prueba parte de una base nueva.](../../../content/part-20/figures/se-p20-c017-ordenes-que-fallan.svg)

**Cómo leer la figura.** Cada barra cuenta, de 200 órdenes, en cuántos falla alguna prueba. Cada prueba pasa sola; lo que falla es la dependencia oculta entre ellas. **Dónde deja de valer:** las cuatro pruebas se escribieron para depender de un estado compartido y por eso el porcentaje es alto; el experimento muestra el mecanismo, no su frecuencia en una suite real.

## Definiciones de trabajo

- **[mutante](../../../glosario/entradas/d/defectos-introducidos.md):** copia del código con un defecto pequeño introducido a propósito.
- **[mutante equivalente](../../../glosario/entradas/m/mutante-equivalente.md):** mutante cuyo comportamiento observable es idéntico al original y que, por tanto, ninguna prueba puede detectar.
- **[prueba basada en propiedades](../../../glosario/entradas/p/prueba-basada-en-propiedades.md):** prueba que comprueba un invariante con muchas entradas generadas.
- **[prueba de contrato](../../../glosario/entradas/p/prueba-de-contrato.md):** prueba que comprueba la forma de las solicitudes y respuestas entre dos partes.
- **[aislamiento](../../../glosario/entradas/a/aislamiento.md):** característica de una prueba que no depende del estado dejado por otra.

Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El fragmento introduce un defecto en una comparación y ejecuta una prueba de borde. Antes de ejecutarlo, predice si la prueba lo detecta.

```python
def cabe(titulo: str, limite: int = 120) -> bool:
    return len(titulo) <= limite

def cabe_mutante(titulo: str, limite: int = 120) -> bool:
    return len(titulo) <= limite + 1      # defecto: límite desplazado

for f in (cabe, cabe_mutante):
    print(f.__name__, f("a" * 120), f("a" * 121))
```

Resultado: la función original devuelve `True` y `False`; el mutante, `True` y `True`. Una prueba que solo comprueba un título de 50 caracteres no distingue ambas; la de 121 caracteres sí. Es el defecto del problema auténtico, reducido a una línea.

## Ejemplo profesional

La plataforma organiza sus pruebas de API en cuatro capas: ejemplos que documentan el uso, bordes escritos para cada regla de validación, propiedades que comprueban que ninguna entrada inválida devuelve 2xx y que toda válida se puede repetir con 409, y una comprobación del esquema de cada respuesta contra el contrato. Una vez por trimestre, y antes de un cambio grande, se introducen defectos en el manejador y se mira cuáles sobreviven. Cada prueba construye sus datos y se ejecuta en un orden aleatorio en la integración continua. Compara esta organización con la original en tres casos: un límite desplazado, una comprobación de dueño eliminada y un campo que cambia de tipo.

## Práctica guiada

1. Escribe los catorce defectos y predice cuántos detecta cada suite; ejecuta `python scripts/experiments_part20_ext.py pruebas`.
2. Mide la cobertura de líneas con la herramienta de tu entorno y compárala con la detección.
3. Identifica el superviviente de las propiedades, explica por qué es equivalente y demuéstralo con una prueba que no puede distinguirlo.
4. Añade un defecto nuevo a tu elección y escribe la prueba más pequeña que lo detecta.
5. Escribe una propiedad adicional (por ejemplo, «el identificador de una entrega creada es mayor que el de las anteriores») y comprueba si detecta algo nuevo.
6. Ejecuta tus pruebas en orden aleatorio 200 veces y corrige cada dependencia que encuentres.
7. Entrega `pruebas-log.md` y pide a otra persona que añada un defecto y que diga qué suite lo detecta.

## Ejercicios

1. **Bordes:** lista los valores de borde de las reglas del manejador (título, peso, curso) y el resultado esperado de cada uno.
2. **Propiedades:** escribe tres invariantes del manejador que se cumplan para cualquier entrada y explica cuál detectaría el defecto de aceptar un booleano como entero.
3. **Contrato:** define el esquema de la respuesta 201 y decide si debe prohibir campos adicionales; justifica con la clase anterior de versionado.
4. **Aislamiento:** reescribe las cuatro pruebas del experimento de órdenes para que no compartan estado y explica qué costo tiene.

## Reto verificable

Entrega `pruebas-log.md` con la tabla de catorce defectos por suite, la cobertura de cada una, los supervivientes con su explicación y la comparación de órdenes. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede señalar qué defecto nuevo sobreviviría a las cuatro suites. No se aprueba por mostrar una cobertura alta: debe mostrarse qué defectos detecta cada prueba.

## Caso conductor

La plataforma de entregas ya tiene contrato, identidad, listas, versiones y eventos (`SE-P20-C004`, `SE-P20-C005` y `SE-P20-C013` a `SE-P20-C016`). Ahora comprueba que sus pruebas protegen lo que dicen proteger. Recupera `SE-P20-C011`: el taller usa tres suites contra diez defectos de seguridad y consistencia; esta clase explica con una medida por qué una detecta lo que la otra no. Cambia después una sola decisión, añadir un campo obligatorio a la respuesta, y revisa qué pruebas deben cambiar: el esquema del contrato, los ejemplos y la propiedad de la forma.

## Preguntas frecuentes

### ¿Qué puntuación de mutantes es suficiente?

No hay un número universal. La puntuación sirve para encontrar comprobaciones que faltan, no como umbral de aprobación; un servicio con riesgos altos puede exigir revisar cada superviviente y uno de bajo riesgo, aceptar varios.

### ¿Las pruebas basadas en propiedades reemplazan a las de ejemplos?

No. Los ejemplos documentan el uso y fijan casos concretos; las propiedades buscan combinaciones inesperadas. Con 2 000 entradas, las propiedades detectaron 13 de 14 defectos, pero un ejemplo legible sigue siendo la mejor documentación y la forma más rápida de reproducir un fallo.

### ¿Cuántas pruebas de extremo a extremo hacen falta?

Las necesarias para comprobar que las piezas se conectan, y pocas: son lentas y se rompen por causas ajenas al defecto. Las fronteras entre servicios se cubren mejor con pruebas de contrato que no necesitan levantar todo.

### ¿Un mutante que sobrevive siempre es un hueco?

No. Puede ser equivalente, como el curso inexistente del experimento. Se resuelve leyendo el código: si ninguna entrada produce una salida distinta, no hay nada que detectar y puede incluso indicar que la comprobación sobra.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **una suite en verde deja pasar un defecto**. Activa el defecto `m03_limite_titulo` (el límite pasa de 120 a 121) y ejecuta la suite de ejemplos del camino feliz. **Síntoma:** todas las pruebas pasan y la cobertura es del 75 %. **Hipótesis rivales:** (a) el defecto no cambia el comportamiento; (b) ninguna prueba lo ejercita. **Prueba:** envía un título de 121 caracteres directamente y observa que se acepta; ejecuta la suite de bordes. **Causa:** ninguna prueba ejercita el límite. **Corrección:** añadir el caso de 120 y el de 121 caracteres. **Regresión:** esas dos pruebas, que ahora fallan si el límite se mueve.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| La suite pasa y el defecto llega a producción | Se mide cobertura, no detección | Introducir defectos y revisar los supervivientes |
| Un límite se desplaza sin que falle nada | Faltan pruebas de borde | Probar el valor límite y el siguiente |
| Un tipo cambia y nadie lo nota | Sin prueba de forma de la respuesta | Comprobar el esquema en cada respuesta |
| Las pruebas fallan según el orden | Estado compartido entre pruebas | Datos propios por prueba y orden aleatorio |
| Se persigue un superviviente imposible | Mutante equivalente | Demostrar la equivalencia y, si procede, quitar la comprobación sobrante |

## Entorno y archivos clave

```text
work/SE-P20-C017/
├── README.md
├── api/
│   ├── manejador.py
│   └── mutantes.py
├── tests/
│   ├── test_ejemplos.py
│   ├── test_bordes.py
│   ├── test_propiedades.py
│   └── test_contrato.py
└── evidence/pruebas-log.md
```

El `README` declara plataforma, versión de Python, semillas (1818 y 1919) y comandos. El experimento es `scripts/experiments_part20_ext.py pruebas` y usa `random`, `sys` y `time`; las detecciones, las coberturas y los órdenes fueron idénticos en CPython 3.12.9 (Windows 11) y 3.12.3 (Ubuntu bajo WSL2); los tiempos de ejecución son de cada equipo y no se usan como resultado.

## Seguridad, ética y accesibilidad

- usa datos sintéticos en las pruebas y en los registros de fallo: nunca copies datos reales de estudiantes;
- no incluyas credenciales reales en los casos de prueba ni en las variables de entorno de la integración continua;
- incluye casos de abuso (identificadores ajenos, entradas enormes, tipos incorrectos) entre los ejemplos, no solo los de uso normal;
- escribe los mensajes de fallo de modo que una persona nueva entienda qué comportamiento se rompió;
- documenta las pruebas con texto, no solo con color o símbolos, para que los informes sean legibles con un lector de pantalla.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «escribe pruebas para este endpoint» suele producir ejemplos del camino feliz con una cobertura alta y comprobaciones débiles. Pídele que introduzca defectos en el manejador y muestre cuáles detecta su suite, que añada pruebas de borde y una propiedad, y que declare qué supervivientes son equivalentes. Revisa especialmente si las pruebas comprueban el cuerpo y el código de la respuesta o solo que no hubo excepción: es el mismo defecto que dejó pasar el límite desplazado.

## Transferencia

Traslada el experimento a otro de los dominios persistentes (por ejemplo, un servicio de reservas ficticio): cambia el manejador y los defectos y conserva el procedimiento de medir detección y cobertura de cuatro suites y de ejecutar en órdenes aleatorios. La transferencia está lograda cuando explicas qué dependía de los catorce defectos elegidos y qué es un principio general de las pruebas.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de la diferencia entre ejecutar una línea y comprobar su resultado |
| corrección | detección, cobertura y órdenes reproducibles |
| diseño | mezcla de pruebas justificada por los defectos que detecta cada una |
| diagnóstico | reproducción de un defecto que la suite no ve con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se probó: defectos reales, cobertura de ramas y pruebas de carga |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- Jia, Y. y Harman, M., «An Analysis and Survey of the Development of Mutation Testing», IEEE Transactions on Software Engineering 37(5), 2011 (enlace no verificado en esta ejecución; búscalo por título) — técnica de mutación y mutantes equivalentes; autoridad: IEEE.
- Claessen, K. y Hughes, J., «QuickCheck: a lightweight tool for random testing of Haskell programs», ICFP 2000 (enlace no verificado en esta ejecución; búscalo por título) — origen de las pruebas basadas en propiedades; autoridad: ACM.
- [Hypothesis: documentation](https://hypothesis.readthedocs.io/en/latest/) — pruebas basadas en propiedades en Python; autoridad: proyecto Hypothesis.
- [Schemathesis: documentation](https://schemathesis.readthedocs.io/en/stable/) — pruebas de una API generadas desde su esquema; autoridad: proyecto Schemathesis.
- [Pact: documentation](https://docs.pact.io/) — pruebas de contrato dirigidas por el consumidor; autoridad: proyecto Pact.
- [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) — proporción entre pruebas de distinto nivel y pruebas de contrato; autoridad: Martin Fowler (artículo técnico, no norma).
- [Eradicating Non-Determinism in Tests](https://martinfowler.com/articles/nonDeterminism.html) — causas de pruebas no deterministas; autoridad: Martin Fowler (artículo técnico, no norma).
- [Python: sys.settrace](https://docs.python.org/3/library/sys.html) — mecanismo con que el experimento mide las líneas ejecutadas; autoridad: Python Software Foundation.
- [OWASP API Security Top 10 (2023)](https://owasp.org/API-Security/editions/2023/en/0x11-t10/) — riesgos de API que conviene cubrir con casos de abuso; autoridad: OWASP.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real. Los enlaces con dirección se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron; las dos referencias académicas se citan por título porque su enlace no pudo verificarse en esta ejecución.

## Límites y siguiente paso

Se ejecutaron tres experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió ninguna suite ni ningún servicio reales, y los catorce defectos los escribió el autor. El bloque continúa con el taller: `SE-P20-C011` reúne estas ideas en una API defectuosa que hay que reparar, y `SE-P20-C012` las convierte en un servicio contractual operable.

## Glosario

- **[superviviente](../../../glosario/entradas/s/superviviente.md):** mutante que ninguna prueba de la suite detecta.
- **[invariante](../../../glosario/entradas/i/invariante.md):** condición que debe cumplirse para cualquier entrada válida de una operación.
- **[valor de borde](../../../glosario/entradas/v/valor-de-borde.md):** valor en el que cambia el comportamiento de una regla.
- **[pirámide de pruebas](../../../glosario/entradas/p/piramide-de-pruebas.md):** idea de equilibrar muchas pruebas rápidas de bajo nivel con pocas lentas de alto nivel.
- **[no determinismo](../../../glosario/entradas/n/no-determinismo.md):** propiedad de una prueba que a veces pasa y a veces falla sin que el código cambie.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Aislamiento](../../../glosario/entradas/a/aislamiento.md) · [Aislamiento de datos](../../../glosario/entradas/a/aislamiento-de-datos.md) · [Defectos introducidos](../../../glosario/entradas/d/defectos-introducidos.md) · [Invariante](../../../glosario/entradas/i/invariante.md) · [Mutante equivalente](../../../glosario/entradas/m/mutante-equivalente.md) · [No determinismo](../../../glosario/entradas/n/no-determinismo.md) · [Pirámide de pruebas](../../../glosario/entradas/p/piramide-de-pruebas.md) · [Prueba basada en propiedades](../../../glosario/entradas/p/prueba-basada-en-propiedades.md) · [Prueba de contrato](../../../glosario/entradas/p/prueba-de-contrato.md) · [Superviviente](../../../glosario/entradas/s/superviviente.md) · [Valor de borde](../../../glosario/entradas/v/valor-de-borde.md).

---

[← SE-P20-C016 — Webhooks y eventos salientes](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md) · [↑ Parte 20](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P20-C017.html) · [SE-P20-C011 — Taller: reparar una API insegura e inconsistente →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-taller-reparar-una-api-insegura-e-inconsistente/README.md)
