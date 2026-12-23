# SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo

[← SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md) · [↑ Parte 19](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P19-C013.html) · [SE-P19-C014 — Web Components, microfrontends y límites →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que elijas qué prueba escribir según el defecto que quieres detectar y no según la herramienta que está de moda. Debes poder decir qué clase de defecto de una interfaz ve una prueba de componente, cuál una regla automática de accesibilidad, cuál una instantánea visual y cuál un recorrido de extremo a extremo, y diseñar esas pruebas para que fallen por una razón real y no por el reloj, el ruido de dibujo o un cambio de marcado irrelevante.

**Por qué aparece aquí.** Las clases `SE-P19-C001` a `SE-P19-C012` enseñaron a construir una interfaz con documento semántico, estado, formularios, rutas, rendimiento, seguridad, trabajo sin conexión y empaquetado. Todas dejaron «una prueba que reproduce el fallo»; esta clase pregunta qué protege el conjunto y prepara el taller de `SE-P19-C015`, que reúne un flujo web resiliente. Es la contraparte de `SE-P20-C015` (pruebas de API) para la capa que ve la persona usuaria: allí el defecto se introducía en un manejador; aquí se introduce en un formulario y se mira qué prueba lo nota.

**Error conceptual que debe corregir.** Creer que una sola capa de pruebas cubre la interfaz: «con pruebas de extremo a extremo ya está todo» o «con una instantánea visual vemos si algo cambió». Cada capa tiene puntos ciegos propios, y el costo de una prueba (lentitud, falsos fallos, mantenimiento) también depende de cómo se escribe, no solo de su tipo.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántos de catorce defectos introducidos en un formulario detecta cada una de cuatro suites; luego mides la matriz defecto por suite y explicas cada celda; después varías la tolerancia de la comparación visual, la espera de una prueba de extremo a extremo y la forma de los selectores, y comparas falsos fallos y roturas; por último recuperas, sin mirar, qué suite añadirías primero a tu propio componente y por qué. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación tras una demora; y [Education for Life and Work](https://nap.nationalacademies.org/resource/13398/dbasse_084153.pdf) exige devolución que explique la causa del error.

**Evidencia de aprendizaje.** `frontend-pruebas-log.md` con la matriz de catorce defectos por suite, la unión de suites, el barrido de tolerancia visual, la comparación de esperas fijas y por condición, la tabla de selectores rotos y una nota que diga qué prueba añadirías primero a un componente tuyo y qué defecto dejarías sin cubrir a sabiendas.

**Límite de la conclusión.** Todo lo que mide esta clase es un **modelo**: el formulario se representa como cajas con estilo calculado y comportamiento, la «imagen» de la prueba visual es una rejilla de 100 × 60 celdas, la latencia es una distribución lognormal con supuestos del autor y las tasas de cambio de la refactorización las eligió el autor. No se ejecutó un navegador, ni Playwright, ni Testing Library, ni axe-core. Las cifras muestran un mecanismo, no la frecuencia de esos defectos ni de esos fallos en un producto real.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [Testing Library: principios](https://testing-library.com/docs/guiding-principles/) | Propone que las pruebas se parezcan a cómo se usa el software, de modo que dependan lo menos posible de detalles de implementación. | No mide cuánto mantenimiento ahorra en un proyecto concreto. |
| [Testing Library: prioridad de las consultas](https://testing-library.com/docs/queries/about/) | Ordena las consultas empezando por las accesibles a todas las personas (por rol y nombre) y deja el identificador de prueba como último recurso. | No dice que el identificador de prueba sea un mal selector, solo que no comprueba accesibilidad. |
| [Playwright: buenas prácticas](https://playwright.dev/docs/best-practices) | Recomienda probar lo que ve la persona usuaria, usar localizadores resistentes y aserciones que esperan hasta cumplirse. | No garantiza que las pruebas de extremo a extremo no fallen por causas externas. |
| [Playwright: localizadores](https://playwright.dev/docs/locators) | Describe localizadores por rol, texto y etiqueta, y la espera automática de elementos accionables. | No sustituye el diseño de qué se prueba. |
| [axe-core](https://github.com/dequelabs/axe-core) | Es un motor de código abierto que comprueba automáticamente reglas de accesibilidad sobre una página. | No cubre todos los criterios de accesibilidad ni sustituye la revisión manual. |
| [WCAG 2.2: contraste mínimo](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) | Define la relación de contraste mínima (4,5:1 para texto normal) entre texto y fondo y cómo se calcula. | No dice si un diseño es legible para toda persona. |
| [The Practical Test Pyramid (Martin Fowler)](https://martinfowler.com/articles/practical-test-pyramid.html) | Propone muchas pruebas rápidas de bajo nivel y pocas de extremo a extremo. | No fija proporciones numéricas válidas para cualquier producto. |
| [Eradicating Non-Determinism in Tests (Martin Fowler)](https://martinfowler.com/articles/nonDeterminism.html) | Describe las causas de pruebas que a veces pasan y a veces fallan: asincronía, estado compartido, tiempo. | No mide su frecuencia. |

## Antes de empezar

Recupera `SE-P19-C004` y `SE-P19-C005`: el estado de un componente determina qué se ve, y un formulario valida, bloquea el envío y comunica el error. La pregunta activa es: **si alguien cambia hoy un margen, quita una etiqueta o permite pulsar «enviar» dos veces, ¿qué prueba falla y cuál sigue en verde?** Como lectura relacionada, `SE-P20-C015` plantea la misma pregunta para el manejador de una API.

## Prerrequisitos

- Haber completado `SE-P19-C004` y `SE-P19-C005`, o poder explicar qué estado guarda un componente y cómo un formulario comunica un error.
- Saber qué es el nombre accesible de un elemento (la etiqueta que lee un lector de pantalla) y qué es un rol (botón, campo de texto, enlace).
- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar (`random`, `math`, `statistics`).
- Saber escribir una aserción: una comprobación que falla si lo observado no es lo esperado.

## Problema auténtico

El formulario de transferencia de la plataforma tiene una suite que pasa siempre. Un martes, una refactorización cambia el margen de 16 a 14 px; el jueves, un ajuste de diseño aclara el texto de ayuda a un gris claro; el viernes, el botón de enviar deja de bloquearse mientras espera la respuesta y alguien lo pulsa dos veces. La suite de componente sigue en verde en dos de los tres casos y las pruebas de extremo a extremo fallan «a veces» sin que nadie sepa por qué. El equipo concluye que «las pruebas de interfaz no sirven» y las apaga. Lo que falla es que cada capa se usa para lo que no ve y se escribe de forma que falla por motivos ajenos al defecto.

## Objetivos observables

Al terminar podrás:

1. introducir defectos en un componente y medir cuáles detecta cada capa de pruebas;
2. explicar, para cada celda de la matriz defecto por suite, por qué una capa lo ve y otra no;
3. elegir la tolerancia de una comparación visual con una medida de falsos fallos y de defectos detectados;
4. sustituir esperas fijas por esperas por condición y explicar por qué las fijas fallan de forma aparentemente aleatoria;
5. escribir selectores que sobreviven a una refactorización y justificar la prioridad por rol y nombre accesible.

## Mapa conceptual

![Diagrama de flujo con 8 pasos. Recorrido: «Componente con defectos» y «Selectores y esperas»; luego «Prueba de componente», «Reglas de accesibilidad», «Instantánea visual» y «Extremo a extremo»; luego «Matriz defecto por suite»; luego «Qué capa añadir y qué dejar sin cubrir».](../../../site/assets/figures/mermaid-f0cf2fb2a4.svg)

El mapa se lee de los defectos a la decisión: se introducen defectos en el componente, cada capa intenta detectarlos y la matriz indica qué falta. Los selectores y las esperas no son una capa, sino la forma de escribir la prueba de extremo a extremo (y, con la tolerancia, de la visual): determinan si la capa falla por un defecto o por ruido.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Matriz defecto por suite | Dice qué capa detecta qué y cuál no ve nada | 14 defectos por 4 suites |
| Prueba de componente | Comprueba lógica y estados rápido y sin red | Defectos de lógica y de etiqueta detectados |
| Reglas de accesibilidad | Detectan contraste, nombre, foco y tamaño de forma mecánica | Defectos de accesibilidad detectados |
| Instantánea visual y tolerancia | Detecta cambios de aspecto, con un compromiso entre ruido y sensibilidad | Barrido de tolerancia |
| Extremo a extremo, esperas y carreras | Es la única capa que ve la interacción entre piezas, y la más frágil | Fallos por espera y captura de la carrera |
| Selectores | Deciden cuánto mantenimiento cuesta cada refactorización | Selectores rotos por estrategia |

## Conceptos y decisiones

### 1. La pirámide y su motivo

Las pruebas pequeñas y rápidas (de una función o de un componente, sin red ni navegador completo) se pueden ejecutar miles de veces y localizan el fallo; las de extremo a extremo recorren el producto entero, ven integraciones que las otras no ven, pero son lentas y se rompen por causas ajenas al defecto. Por eso se propone muchas de las primeras y pocas de las últimas. La forma no es una ley: depende de cuánto cuesta cada tipo en tu producto. La decisión se toma con datos, como en esta clase: qué defectos escapan a cada capa.

### 2. Prueba de componente: lo que ve una persona, no la implementación

Una prueba de componente monta la pieza con un estado y comprueba lo que una persona percibe: que el botón de enviar esté desactivado hasta que el formulario sea válido, que un monto fuera de rango muestre un error, que el importe se formatee con céntimos. El principio que recoge Testing Library es que cuanto más se parece la prueba a cómo se usa el software, más confianza da y menos se rompe al refactorizar. Por eso se consulta por **rol y nombre accesible** (`botón «Enviar»`, `campo «Monto»`) y no por una clase o la posición en el árbol. Una consecuencia útil: si el campo no tiene etiqueta, la consulta por etiqueta falla, y la prueba detecta de paso un defecto de accesibilidad.

### 3. Reglas automáticas de accesibilidad

Un motor como axe-core aplica reglas mecánicas a una página: que cada campo tenga nombre accesible, que el contraste del texto alcance 4,5:1, que los objetivos táctiles tengan tamaño suficiente, que el orden de foco sea el de lectura. Son baratas y detectan sin falta lo que son capaces de medir. Su límite es de principio: solo comprueban criterios que se pueden decidir con una regla (hay etiqueta, la relación de contraste vale X), no si la etiqueta es comprensible, si el orden de foco tiene sentido para la tarea o si un mensaje de error se entiende. Una suite verde de reglas automáticas no demuestra que la interfaz sea accesible; la revisión manual con teclado y lector de pantalla sigue siendo necesaria.

### 4. Instantánea visual y tolerancia

Una prueba de regresión visual compara la imagen actual con una de referencia. Con tolerancia cero, cualquier diferencia de un píxel (suavizado de bordes, otra versión de la fuente, otra tarjeta gráfica) hace fallar la prueba aunque nada haya cambiado; con una tolerancia alta, un cambio pequeño pasa. La tolerancia es un parámetro que se elige midiendo dos cosas a la vez: cuántas repeticiones sin defecto fallan y cuántos defectos reales se detectan. Además hay que fijar lo que hace variar la imagen sin ser un cambio (fuentes, animaciones, fechas, datos) para que la diferencia sea atribuible.

### 5. Extremo a extremo: lo que solo ve el recorrido completo, y su fragilidad

El recorrido de extremo a extremo ve defectos que dependen de la interacción entre piezas y del tiempo: pulsar dos veces, o dos búsquedas seguidas cuyas respuestas llegan en otro orden. Es también la capa donde la asincronía produce fallos que parecen aleatorios. La causa habitual es una **espera fija** («esperar 300 ms y comprobar»): como la latencia real tiene una cola larga, siempre hay un porcentaje de ejecuciones en que la respuesta llega después. La corrección es esperar **hasta que se cumpla una condición** (el texto aparece, el botón se activa) con un límite de tiempo, que es lo que hacen las aserciones con espera automática de las herramientas actuales. Martin Fowler agrupa estas causas bajo el no determinismo.

### 6. Selectores: la estructura frente a lo que se percibe

Una prueba localiza el elemento con un selector. Si ese selector usa la estructura (la ruta `/div[2]/button[1]` o una clase de estilo), se rompe cuando la estructura cambia aunque el comportamiento no. Si usa lo que la persona percibe (rol y nombre accesible), se rompe solo cuando cambia eso. El identificador de prueba (`data-testid`) no se rompe nunca por un cambio de estilo, pero tampoco comprueba que el elemento sea accesible: no tiene rol ni nombre de verdad. La guía de Testing Library lo deja como último recurso por esa razón.

### 7. Simulación de red, relojes falsos y carreras

Una prueba de componente puede sustituir la red por respuestas fabricadas y el reloj por uno controlado; así es rápida y determinista, pero a cambio **fija el orden en que llegan las respuestas**, y una carrera (la respuesta vieja que llega tarde y sobrescribe la nueva) solo aparece si la prueba la construye a propósito, haciendo llegar las respuestas al revés. Una prueba de extremo a extremo con latencia real puede verla, pero solo en una fracción de las ejecuciones. Por eso las carreras se prueban dos veces: con un orden forzado en la prueba pequeña y con repeticiones en la grande.

### Catorce defectos y cuatro suites

El experimento define un formulario de transferencia (monto, destino y botón de enviar) como un árbol de cajas con estilo calculado, y catorce defectos que se activan de uno en uno: un límite de monto equivocado, aceptar el envío con datos inválidos, redondear a entero en lugar de céntimos, quitar la etiqueta del campo, bajar el contraste del texto de ayuda, quitar la región de aviso de errores (`aria-live`), cambiar el orden de foco, un margen de 14 en lugar de 16 px, un color de marca ligeramente distinto, una fuente de 15 en lugar de 16 px, no colapsar el diseño en 320 px, permitir el doble envío, no descartar la respuesta obsoleta de una búsqueda y un botón de 20 px en lugar de 44. Cuatro suites intentan detectarlos. La **prueba de componente** detecta **5 de 14**; las **reglas de accesibilidad**, **6**; la **instantánea visual** con tolerancia del 1 %, **5**; y el **extremo a extremo** en una ejecución, **5**. La unión de componente y accesibilidad llega a **10** y, con la visual, a **13**.

```python
# una regla de accesibilidad mecánica: el texto de ayuda debe alcanzar 4,5:1
if contraste(texto_ayuda, FONDO) < 4.5:
    return True   # defecto detectado
```

![Barras con los catorce defectos detectados por cada suite: cinco la prueba de componente, seis las reglas de accesibilidad, cinco la instantánea visual y cinco el extremo a extremo; diez la unión de componente y accesibilidad y trece con la visual.](../../../content/part-19/figures/se-p19-c013-defectos-detectados-por-suite.svg)

**Cómo leer la figura.** Cada barra es una suite o una combinación y su longitud, los defectos detectados de catorce. Leer la matriz por filas es más útil que por columnas: el límite de monto, el envío con datos inválidos, el redondeo y el doble envío los ven el componente y el extremo a extremo; la etiqueta ausente, el componente y las reglas de accesibilidad; el contraste, el aviso de errores y el foco, solo las reglas; el margen, el color y la fuente, solo la visual; el diseño que no colapsa y el botón pequeño, las reglas y la visual; y la respuesta obsoleta, solo el extremo a extremo. Ese último es el único defecto que sobrevive a las tres primeras suites. **Dónde deja de valer:** catorce defectos escritos por el autor sobre un formulario modelado no son una muestra de los defectos reales, y la ordenación de las suites depende de ellos.

### Una carrera que solo ve una capa

El defecto «no descartar la respuesta obsoleta» consiste en que, si se lanzan dos búsquedas seguidas, la pantalla muestra la respuesta de la primera si llega después de la segunda. En el modelo, con latencia lognormal (mediana de 180 ms) y 40 ms entre las dos búsquedas, una ejecución de extremo a extremo lo captura en el **38,6 %** de los casos (10 000 ejecuciones). La prueba de componente con orden de respuesta fijo no lo ve, y la visual tampoco. La consecuencia práctica es repetir la prueba o forzar el orden inverso en la de componente.

### Tolerancia de la comparación visual

Se compara la imagen de referencia con 400 repeticiones sin defecto a las que se aplica ruido de suavizado (el 8 % de los bordes cambia de celda, mediana de diferencia del 0,35 %) y con los cuatro defectos visuales (margen, color, fuente y botón pequeño, con diferencias del 13,8 %, 4,6 %, 23,0 % y 2,3 % de las celdas). Con tolerancia **0 %** falla el **100 %** de las repeticiones sin defecto; con **0,5 %**, el **2,5 %**; desde el **1 %**, ninguna. Los cuatro defectos se detectan hasta el 2 % de tolerancia, tres con el 4 % y dos con el 8 %.

![Barras agrupadas por tolerancia con el porcentaje de repeticiones sin defecto que fallan y el de defectos visuales detectados: 100 y 100 por ciento con tolerancia cero, 2,5 y 100 con 0,5, cero y 100 con 1 y 2, cero y 75 con 4 y cero y 50 con 8.](../../../content/part-19/figures/se-p19-c013-tolerancia-de-la-instantanea-visual.svg)

**Cómo leer la figura.** Cada grupo corresponde a una tolerancia; la barra roja es el porcentaje de repeticiones sin defecto que fallan (falsos fallos) y la verde, el de defectos visuales detectados. Interesa el tramo donde la roja ya es cero y la verde sigue en cien: entre el 1 y el 2 % en este modelo. **Dónde deja de valer:** el ruido modelado y las diferencias de cada defecto dependen de la imagen sintética de 100 × 60 celdas; en un navegador real la tolerancia útil se mide con las capturas del propio proyecto, y una captura puede variar por fuentes, animaciones o datos.

### Esperas fijas frente a esperas por condición

Se simulan 20 000 ejecuciones de una prueba de extremo a extremo con latencia lognormal (mediana de 180 ms) y un 2 % de respuestas lentas (1,5 s más). Una espera fija de **200 ms** falla en el **44,6 %** de las ejecuciones; de **300 ms**, en el **21,45 %**; de **500 ms**, en el **6,53 %**; de **1 000 ms**, en el **2,25 %**. Esperar hasta que se cumpla la condición con un límite de 5 s falla en el **0 %**.

![Barras con el porcentaje de veinte mil ejecuciones en que falla la prueba por la espera: 44,6 con 200 milisegundos, 21,5 con 300, 6,5 con 500 y 2,3 con 1 000; esperar por la condición con límite de cinco segundos, cero.](../../../content/part-19/figures/se-p19-c013-fallos-por-esperas-fijas.svg)

**Cómo leer la figura.** Cada barra es una estrategia de espera y su longitud, el porcentaje de ejecuciones que fallan porque la respuesta llegó después. Subir la espera fija reduce los fallos pero nunca los elimina (la cola de respuestas lentas siempre cae fuera) y alarga todas las pruebas, incluidas las rápidas; la espera por condición paga solo lo que tarda la respuesta. **Dónde deja de valer:** la mediana de 180 ms, la dispersión y el 2 % de respuestas lentas son supuestos del autor; con un límite de 5 s también fallaría un servicio que de verdad no responde, y eso es lo que se desea.

### Selectores tras una refactorización

Se generan 40 páginas sintéticas de 60 elementos y se les aplica una refactorización (envolver elementos en contenedores nuevos, reordenar hermanos, renombrar clases y retocar textos). Se cuentan solo los selectores que identificaban un único elemento antes del cambio. La **ruta posicional** se rompe en el **66,4 %** de 896; la **clase CSS**, en el **27,6 %** (solo 29 selectores eran únicos; 867 eran ambiguos antes del cambio y no se cuentan); el **texto exacto**, en el **8,6 %** de 582; el **rol y nombre accesible**, en el **5,6 %** de 896; y el **identificador de prueba**, en el **0 %**.

![Barras con el porcentaje de selectores que dejan de encontrar su elemento tras una refactorización: 66,4 la ruta posicional, 27,6 la clase CSS, 8,6 el texto exacto, 5,6 el rol con nombre accesible y 0 el identificador de prueba.](../../../content/part-19/figures/se-p19-c013-selectores-rotos-tras-refactorizar.svg)

**Cómo leer la figura.** Cada barra es una estrategia de selector y su longitud, el porcentaje que se rompe tras la refactorización. La estructura (ruta y clase) se rompe por cosas que no cambian el comportamiento; lo que la persona percibe se rompe solo cuando cambia el texto o el rol. El identificador de prueba no se rompe, pero no comprueba nada de accesibilidad. **Dónde deja de valer:** las probabilidades de envolver, reordenar, renombrar y retocar textos las eligió el autor; en un proyecto real la tasa depende de cómo cambia su marcado.

## Definiciones de trabajo

- **[prueba de componente](../../../glosario/entradas/p/prueba-de-componente.md):** prueba que monta una pieza de interfaz con un estado y comprueba lo que una persona percibe de ella.
- **[nombre accesible](../../../glosario/entradas/n/nombre-accesible.md):** texto con que una tecnología de apoyo identifica un elemento.
- **[instantánea visual](../../../glosario/entradas/i/instantanea-visual.md):** imagen de referencia con la que se compara la interfaz actual dentro de una tolerancia.
- **[espera por condición](../../../glosario/entradas/e/espera-por-condicion.md):** espera que termina cuando se cumple una condición observable o se agota un límite de tiempo.
- **[selector](../../../glosario/entradas/s/selector.md):** expresión con la que una prueba localiza un elemento de la página.

Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El fragmento calcula la relación de contraste de dos textos de ayuda y decide si una regla los acepta. Antes de ejecutarlo, predice cuál falla.

```python
def luminancia(c):
    def f(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])

def contraste(a, b):
    la, lb = sorted((luminancia(a), luminancia(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)

BLANCO = (255, 255, 255)
for nombre, gris in (("ayuda actual", (96, 96, 96)), ("ayuda aclarada", (170, 170, 170))):
    print(nombre, round(contraste(gris, BLANCO), 2), contraste(gris, BLANCO) >= 4.5)
```

Resultado: el gris `#606060` tiene una relación de 6,29 (cumple) y el `#AAAAAA`, de 2,32 (no cumple). Un cambio de diseño «casi igual» baja el contraste por debajo del mínimo sin que ninguna prueba de comportamiento lo note; solo una regla de contraste, o una revisión visual muy atenta, lo ve.

## Ejemplo profesional

La plataforma organiza las pruebas del formulario en capas: una suite de componente con consultas por rol y nombre para la lógica y los estados (límite, validación, formato, bloqueo del envío), reglas de accesibilidad automáticas en cada componente y en cada página, una instantánea visual con una tolerancia calibrada con el ruido propio del proyecto, y pocos recorridos de extremo a extremo que esperan por condición y se repiten ante una carrera. Los selectores usan rol y nombre; el identificador de prueba se reserva para elementos sin rol. Compara esta organización con la original en tres casos: un margen que cambia de 16 a 14 px, un texto de ayuda más claro y una respuesta obsoleta que sobrescribe la nueva.

## Práctica guiada

1. Predice en una tabla cuántos de los catorce defectos detecta cada suite; ejecuta `python scripts/experiments_part19_ext.py pruebas` y compara.
2. Para cada defecto, explica con una frase por qué una suite lo ve y las otras no.
3. Identifica el defecto que sobrevive a componente, accesibilidad y visual, y explica qué prueba lo captura y con qué frecuencia.
4. Varía la tolerancia visual del experimento y elige la tuya con una justificación basada en los falsos fallos y los defectos detectados.
5. Cambia las esperas fijas por condiciones en una prueba tuya y compara cuántas veces falla en cien ejecuciones antes y después.
6. Reescribe cinco selectores de una prueba tuya por rol y nombre y refactoriza el marcado: cuenta cuáles se rompen.
7. Entrega `frontend-pruebas-log.md` y pide a otra persona que introduzca un defecto nuevo y diga qué suite lo detecta.

## Ejercicios

1. **Matriz:** añade un decimoquinto defecto (por ejemplo, un enlace sin texto) y predice qué suite lo detecta; compruébalo.
2. **Contraste:** calcula la relación de contraste de tres combinaciones de color de tu interfaz y decide si cumplen 4,5:1 para texto normal.
3. **Tolerancia:** explica qué ocurriría con una tolerancia del 4 % para el botón de 44 a 20 px y por qué.
4. **Esperas:** reescribe «esperar 500 ms y comprobar» como una espera por condición, con límite, y escribe qué mensaje debe dar al agotarse.
5. **Selectores:** ordena por fragilidad cinco selectores de tu proyecto y justifica el orden con un cambio de marcado concreto.

## Reto verificable

Entrega `frontend-pruebas-log.md` con la matriz de catorce defectos por suite, el barrido de tolerancia, la comparación de esperas, la tabla de selectores y la lista de defectos que quedan sin cubrir. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede señalar qué defecto nuevo escaparía a las cuatro suites. No se aprueba por mostrar muchas pruebas: debe mostrarse qué defecto detecta cada una y por qué no falla sin motivo.

## Caso conductor

La plataforma de entregas ya tiene un formulario con estado, validación, rutas, seguridad y trabajo sin conexión (`SE-P19-C004` a `SE-P19-C009`). Ahora comprueba que sus pruebas protegen lo que dicen proteger. Recupera `SE-P19-C015`: el taller reúne un flujo web resiliente y se apoya en estas capas. Cambia después una sola decisión, añadir un campo obligatorio, y revisa qué pruebas deben cambiar: las de lógica, la etiqueta accesible, la instantánea de referencia y el recorrido completo.

## Preguntas frecuentes

### ¿Cuántas pruebas de extremo a extremo hacen falta?

Las necesarias para comprobar los recorridos que dan valor al producto, y pocas: son lentas y se rompen por causas ajenas. Lo que un componente puede comprobar se comprueba en el componente.

### ¿Las reglas automáticas de accesibilidad bastan?

No. Detectan lo que una regla puede decidir y no si el orden de foco tiene sentido para la tarea ni si un mensaje de error se entiende. Complementan, no sustituyen, la revisión manual con teclado y lector de pantalla.

### ¿Conviene usar siempre `data-testid`?

Es estable, pero no comprueba que el elemento tenga rol ni nombre accesibles. Se usa cuando no hay una alternativa con rol y nombre, no como primera opción.

### ¿Se puede evitar toda prueba intermitente?

No del todo, pero se reduce mucho esperando condiciones en lugar de tiempos, aislando datos entre pruebas y controlando relojes y red. Una prueba intermitente que se ignora pierde su valor: se corrige o se elimina.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **una suite en verde deja pasar un defecto visible**. Activa `m08_margen` (el margen pasa de 16 a 14 px) y ejecuta la prueba de componente y las reglas de accesibilidad. **Síntoma:** ambas pasan. **Hipótesis rivales:** (a) el defecto no cambia nada observable; (b) ninguna de esas suites mira el aspecto. **Prueba:** compara la imagen con la de referencia y observa que difiere en un 13,8 % de las celdas. **Causa:** ninguna capa de comportamiento comprueba el aspecto. **Corrección:** añadir la instantánea visual con una tolerancia calibrada. **Regresión:** esa instantánea, que ahora falla si el margen cambia.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| Una prueba falla «a veces» | Espera fija frente a una latencia con cola larga | Esperar por condición con límite |
| La instantánea falla sin cambios | Tolerancia cero o fuentes y datos variables | Calibrar la tolerancia y fijar lo variable |
| Se rompen muchas pruebas al refactorizar | Selectores por estructura o clase | Selectores por rol y nombre accesible |
| La suite está en verde y la interfaz no es accesible | Se confía solo en reglas automáticas | Revisión manual con teclado y lector de pantalla |
| Una respuesta vieja sobrescribe una nueva | Falta descartar la respuesta obsoleta y ninguna prueba fuerza el orden | Prueba de componente con orden inverso y repeticiones en la grande |

## Entorno y archivos clave

```text
work/SE-P19-C013/
├── README.md
├── componente/
│   ├── formulario.py
│   └── defectos.py
├── tests/
│   ├── test_componente.py
│   ├── test_accesibilidad.py
│   ├── test_visual.py
│   └── test_extremo_a_extremo.py
└── evidence/frontend-pruebas-log.md
```

El `README` declara plataforma, versión de Python, semillas y comandos. El experimento es `scripts/experiments_part19_ext.py pruebas` y usa solo `random`, `math` y `statistics`; los recuentos fueron idénticos en CPython 3.12.9 (Windows 11) y 3.12.3 (Ubuntu bajo WSL2), y no se midió ningún tiempo de ejecución.

## Seguridad, ética y accesibilidad

- usa datos sintéticos en las pruebas y en las capturas: una instantánea puede contener datos personales si se toma de un entorno real;
- no incluyas credenciales ni tokens reales en los recorridos de extremo a extremo ni en las variables de la integración continua;
- una suite que solo pasa con un mouse excluye a quien usa teclado: incluye pruebas de foco y de operación con teclado;
- escribe los mensajes de fallo para que una persona nueva entienda qué comportamiento se rompió;
- documenta los informes de pruebas con texto y no solo con color, para que sean legibles con un lector de pantalla.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «escribe pruebas de interfaz para este formulario» suele producir recorridos de extremo a extremo con esperas fijas, selectores por clase o por posición y comprobaciones débiles. Pídele que introduzca defectos en el componente y muestre qué capa detecta cada uno, que use consultas por rol y nombre y esperas por condición, y que declare qué defectos quedan sin cubrir. Revisa especialmente si las pruebas comprueban lo que ve la persona o solo que no hubo excepción, y si alguna espera es un número fijo.

## Transferencia

Traslada el experimento a otro componente de la plataforma (por ejemplo, una lista con filtros): cambia el componente y los catorce defectos y conserva el procedimiento de medir la matriz, el barrido de tolerancia, las esperas y los selectores. La transferencia está lograda cuando explicas qué dependía de los defectos elegidos y qué es un principio general de las pruebas de interfaz.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de qué capa ve cada clase de defecto y por qué |
| corrección | matriz, tolerancia, esperas y selectores reproducibles |
| diseño | mezcla de pruebas justificada por los defectos que detecta cada capa |
| diagnóstico | reproducción de un defecto que la suite no ve con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se probó: navegador real, herramientas reales y defectos reales |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- [Testing Library: principios](https://testing-library.com/docs/guiding-principles/) — pruebas que se parecen al uso del software; autoridad: proyecto Testing Library.
- [Testing Library: prioridad de las consultas](https://testing-library.com/docs/queries/about/) — orden de las consultas y rol y nombre accesible; autoridad: proyecto Testing Library.
- [Playwright: buenas prácticas](https://playwright.dev/docs/best-practices) — pruebas de lo visible, localizadores y aserciones con espera; autoridad: proyecto Playwright.
- [Playwright: localizadores](https://playwright.dev/docs/locators) — localizadores por rol, texto y etiqueta y espera automática; autoridad: proyecto Playwright.
- [axe-core](https://github.com/dequelabs/axe-core) — motor de reglas de accesibilidad de código abierto; autoridad: Deque Systems.
- [WCAG 2.2: contraste mínimo](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) — relación de contraste y su cálculo; autoridad: W3C.
- [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) — proporción entre pruebas de distinto nivel; autoridad: Martin Fowler (artículo técnico, no norma).
- [Eradicating Non-Determinism in Tests](https://martinfowler.com/articles/nonDeterminism.html) — causas de pruebas no deterministas; autoridad: Martin Fowler (artículo técnico, no norma).

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras del modelo de esta clase describan un producto real. Los enlaces se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron; esa comprobación no verifica las afirmaciones.

## Límites y siguiente paso

Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con recuentos idénticos. No se ejecutó ningún navegador, ni Playwright, ni Testing Library, ni axe-core; el formulario, la imagen, la latencia y las tasas de refactorización son modelos del autor. El bloque continúa con `SE-P19-C014`, que trata los límites entre piezas de interfaz (Web Components y microfrontends), y con el taller `SE-P19-C015`.

## Glosario

- **[regresión visual](../../../glosario/entradas/r/regresion-visual.md):** cambio de aspecto no deseado detectado al comparar con una imagen de referencia.
- **[tolerancia](../../../glosario/entradas/t/tolerancia.md):** diferencia máxima aceptada entre la imagen actual y la de referencia.
- **[espera automática](../../../glosario/entradas/e/espera-automatica.md):** espera que hace la herramienta hasta que el elemento está listo para la acción.
- **[localizador por rol](../../../glosario/entradas/l/localizador-por-rol.md):** forma de encontrar un elemento por su rol y su nombre accesible.
- **[carrera](../../../glosario/entradas/c/carrera.md):** resultado que depende del orden en que llegan dos eventos o respuestas.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Carrera](../../../glosario/entradas/c/carrera.md) · [Espera automática](../../../glosario/entradas/e/espera-automatica.md) · [Espera por condición](../../../glosario/entradas/e/espera-por-condicion.md) · [Instantánea visual](../../../glosario/entradas/i/instantanea-visual.md) · [Localizador por rol](../../../glosario/entradas/l/localizador-por-rol.md) · [Nombre accesible](../../../glosario/entradas/n/nombre-accesible.md) · [Prueba de componente](../../../glosario/entradas/p/prueba-de-componente.md) · [Regresión visual](../../../glosario/entradas/r/regresion-visual.md) · [Selector](../../../glosario/entradas/s/selector.md) · [Tolerancia](../../../glosario/entradas/t/tolerancia.md).

---

[← SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md) · [↑ Parte 19](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P19-C013.html) · [SE-P19-C014 — Web Components, microfrontends y límites →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md)
