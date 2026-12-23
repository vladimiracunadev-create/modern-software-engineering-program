# SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking

[← SE-P19-C011 — Layout moderno y diseño adaptable](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md) · [↑ Parte 19](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P19-C012.html) · [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de tratar el empaquetado como una caja negra que «hace la página más pequeña» y lo entiendas como una transformación de un grafo de módulos con tres decisiones que puedes tomar y medir: qué código entra en cada archivo, cómo se nombran esos archivos y cuánto de lo que ya descargó una persona vuelve a descargar con cada lanzamiento. Debes poder explicar por qué un `import` de una función trae a veces cientos de kilobytes, qué hace falta para que el análisis estático elimine lo que no se usa y por qué cambiar una línea invalida a veces un solo archivo y a veces casi todos.

**Por qué aparece aquí.** `SE-P19-C002` enseñó cómo el navegador ejecuta JavaScript y `SE-P19-C007` fijó presupuestos de rendimiento y la idea de cadena crítica. Esta clase explica de dónde salen los bytes y las peticiones que esos presupuestos limitan, y prepara las clases siguientes: probar una interfaz (`SE-P19-C013`) exige saber qué se construyó, y dividir una aplicación entre equipos (`SE-P19-C014`) multiplica las decisiones de empaquetado. Es una ampliación del bloque: antes solo se medían los bytes finales y no el proceso que los produce.

**Error conceptual que debe corregir.** Creer que el empaquetador elimina por sí solo lo que la aplicación no usa y que empaquetar siempre acelera la carga. Lo primero solo ocurre si el análisis puede demostrar que quitar el código es seguro; lo segundo depende de si la alternativa (módulos sueltos con las importaciones conocidas de antemano) paga muchas rondas de red.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántos segundos más tarda una ruta con diecisiete niveles de importación si cada módulo se pide suelto; luego mides seis rutas con tres estrategias de carga; después comparas qué queda de la ruta más grande según el formato de módulo y la marca de efectos; a continuación comparas tres divisiones del código y por último simulas cincuenta lanzamientos para ver cuántos bytes descarga quien vuelve. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación tras una demora; y [Education for Life and Work](https://nap.nationalacademies.org/resource/13398/dbasse_084153.pdf) exige devolución que explique la causa del error.

**Evidencia de aprendizaje.** `empaquetado-log.md` con el tiempo de las seis rutas en tres estrategias, la tabla de bytes tras eliminar código no usado con la causa de cada diferencia, la comparación de las tres divisiones del código, los bytes por lanzamiento de tres políticas de nombres y una nota que diga qué decisión de empaquetado cambiarías primero en tu propia aplicación y con qué métrica comprobarías el efecto.

**Límite de la conclusión.** El grafo de 400 módulos, los tamaños, las rutas, la latencia de 80 ms, el ancho de banda de 10 Mbit/s y los cambios por lanzamiento los generó el autor con una semilla fija: es un modelo, no la medición de Webpack, Rollup, esbuild ni de un navegador, y no incluye compresión, caché del navegador, HTTP/2 con priorización ni ejecución del código. Las cifras muestran el mecanismo y el orden de magnitud en ese grafo, no lo que ocurrirá en tu aplicación.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [MDN: Módulos de JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules) | Describe `import` y `export` de módulos ES y que se cargan por URL con `<script type="module">`. | No mide cuántas peticiones o rondas cuesta un grafo concreto. |
| [ECMAScript (TC39)](https://tc39.es/ecma262/) | Define la gramática de módulos con importaciones y exportaciones estáticas y su enlazado antes de ejecutar. | No dice qué herramienta elimina qué código. |
| [Webpack: Tree Shaking](https://webpack.js.org/guides/tree-shaking/) | Explica que la eliminación de código no usado se apoya en la sintaxis estática de los módulos ES y en la marca `sideEffects` del `package.json`. | No garantiza cuánto se elimina en una aplicación real. |
| [Rollup: Introducción](https://rollupjs.org/introduction/) | Presenta el empaquetado de módulos ES en uno o varios archivos y la eliminación de código no usado. | No compara su resultado con otros empaquetadores. |
| [esbuild: API](https://esbuild.github.io/api/) | Documenta las opciones de empaquetado, división de código, formato de salida y mapas de fuente. | No mide su velocidad ni el tamaño de tu salida. |
| [MDN: `<script type="importmap">`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script/type/importmap) | Explica que un mapa de importaciones asocia nombres de módulo con URL concretas. | No dice qué navegadores o versiones lo admiten hoy. |
| [HTTP Caching (RFC 9111)](https://www.rfc-editor.org/rfc/rfc9111) | Define la frescura y la reutilización de respuestas almacenadas en caché. | No dice qué política de nombres de archivo conviene a una aplicación. |
| [web.dev: Reducir las cargas de JavaScript con división de código](https://web.dev/articles/reduce-javascript-payloads-with-code-splitting) | Explica la división de código y la carga bajo demanda de las partes que una pantalla necesita. | No fija cuántos fragmentos son demasiados. |

## Antes de empezar

Recupera `SE-P19-C007`: la cadena crítica de una página son los recursos que deben llegar en orden antes de que algo se pinte. La pregunta activa es: **si una ruta importa un módulo, que importa otro, que importa otro, ¿cuántas veces tiene que viajar el navegador a la red antes de poder ejecutar la primera línea de su código?**

## Prerrequisitos

- Haber completado `SE-P19-C002` y `SE-P19-C007`, o poder explicar cómo se carga y ejecuta un script en el navegador y qué es la cadena crítica.
- Saber leer un `import { f } from './ruta.js'` y un `export` de JavaScript.
- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar (`random`, `json`, `sys`).
- Saber qué es una latencia de ida y vuelta (RTT) y un ancho de banda de forma conceptual.

## Problema auténtico

Una aplicación de seis pantallas funciona bien en el portátil del equipo y pesa 570 KB al construirse. Una auditoría de rendimiento marca tres hallazgos: la pantalla de reportes tarda 1,5 s en estar lista aunque solo necesita 345 KB de código, una función de formato de fechas arrastra una biblioteca de 349 KB y cada lanzamiento obliga a las personas que ya habían entrado a descargar todo otra vez. Cada hallazgo parece de una herramienta distinta, pero los tres son consecuencia de decisiones sobre el grafo de módulos: cuánto se pide suelto, qué se puede eliminar y cómo se nombran los archivos.

## Objetivos observables

Al terminar podrás:

1. dibujar el grafo de módulos de una pantalla y calcular su profundidad, su número de módulos y los bytes que alcanza;
2. explicar por qué una cadena de importaciones cuesta una ronda de red por nivel si el navegador la descubre al ejecutar, y qué lo evita;
3. predecir cuánto código elimina un empaquetador según el formato de módulo, la marca `sideEffects` y el uso de archivos barril;
4. comparar un paquete único, un paquete por ruta y un fragmento compartido por bytes de primera visita, bytes totales y número de peticiones;
5. diseñar nombres de archivo y un mapa de importaciones de modo que un lanzamiento invalide solo lo que cambió.

## Mapa conceptual

![Diagrama de flujo con 8 pasos. Recorrido: «Fuentes ES y CommonJS»; luego «Grafo de módulos»; luego «Eliminación de código no usado»; luego «División en fragmentos»; luego «Nombres con hash y mapa de importaciones» y «Rondas de red por nivel»; luego «Caché del navegador»; luego «Bytes por lanzamiento».](../../../site/assets/figures/mermaid-031cf150e3.svg)

El mapa se lee de las fuentes a los bytes que viajan: las fuentes forman un grafo, el análisis quita lo que no se alcanza, la división decide los archivos, los nombres deciden qué se invalida y la caché decide cuánto vuelve a descargarse. La flecha del grafo a las rondas de red indica que, sin empaquetar, la profundidad del grafo es tiempo. No es una secuencia obligatoria: algunas aplicaciones no dividen o no usan un mapa de importaciones.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Grafo de módulos y profundidad | La profundidad, no solo los bytes, decide el tiempo si cada nivel es una ronda de red. | Módulos, profundidad y segundos de seis rutas |
| Módulos ES frente a CommonJS | Solo la sintaxis estática permite saber qué se usa sin ejecutar el código. | Bytes que quedan según el formato |
| Efectos secundarios y archivos barril | Un `import` puede traer una biblioteca entera aunque se use una función. | Bytes de una biblioteca de 300 funciones |
| División de código | Reduce la primera visita pero puede repetir módulos compartidos. | Bytes de primera visita y totales de tres divisiones |
| Nombres con hash y mapas de importaciones | Deciden cuánto vuelve a descargar quien ya visitó el sitio. | Bytes por lanzamiento de tres políticas |

## Conceptos y decisiones

### 1. Módulos y grafo de dependencias

Un módulo ES declara con `import` lo que necesita y con `export` lo que ofrece, y esas declaraciones son estáticas: se pueden leer sin ejecutar el código. Eso permite construir el **grafo de dependencias** de una pantalla: sus nodos son módulos y sus aristas, las importaciones. El navegador, sin ayuda, solo descubre un nivel del grafo cada vez que descarga y analiza un módulo; un empaquetador lee todo el grafo antes de que nadie lo pida. Tres números del grafo importan: cuántos módulos alcanza una ruta, cuántos bytes suman y qué profundidad tiene la cadena más larga.

### 2. ES frente a CommonJS

CommonJS carga con `require()`, una llamada que puede estar dentro de un `if` o recibir un nombre calculado, de modo que el análisis no puede asegurar qué parte de un módulo se usa y conserva el módulo entero. Los módulos ES declaran sus exportaciones de forma estática, y por eso son la base de la eliminación de código no usado que documentan Webpack y Rollup. Transpilar (convertir una sintaxis o una versión del lenguaje en otra) y empaquetar (reunir módulos en archivos) son pasos distintos: una herramienta puede hacer ambos, pero transpilar a CommonJS antes de empaquetar le quita al empaquetador la información que necesitaba.

### 3. Eliminación de código no usado y efectos secundarios

Para quitar una función no usada, el empaquetador debe saber que quitarla no cambia el programa. Importar un módulo ejecuta su cuerpo, y ese cuerpo puede registrar un estilo, modificar un objeto global o instalar un parche; si el módulo no está marcado como libre de efectos, quitarlo es potencialmente inseguro y se conserva entero. La marca `sideEffects: false` del `package.json` es una promesa del autor del paquete de que importar sus módulos solo define cosas. Si la promesa es falsa (un módulo que registra algo al importarse), el resultado es un error que aparece en producción y no en la construcción.

### 4. Archivos barril

Un archivo barril reexporta muchos módulos desde un solo punto (`export * from './a'; export * from './b'; …`). Facilita escribir `import { f } from 'biblioteca'`, pero obliga al análisis a resolver todo lo que reexporta; si falta la marca de efectos o el formato no es ES, todo se conserva. Importar en profundidad (`from 'biblioteca/f'`) evita depender del análisis. La decisión no es estética: en el experimento, la misma biblioteca de 300 funciones aporta 349 247 bytes por un barril sin marca y 5 336 por una importación profunda o con la marca.

### 5. División de código

Un paquete único minimiza peticiones y descarga también lo que una pantalla no necesita. Dividir por ruta descarga solo lo de la ruta, pero cada paquete lleva su copia de los módulos que comparte con otras rutas. Un fragmento compartido (un archivo con lo que usan dos o más rutas) evita la repetición a cambio de una petición más y de una regla de agrupación que hay que mantener. La carga bajo demanda de una ruta (`import()` dinámico) mueve el costo a la primera navegación a esa ruta, por lo que conviene precargarla cuando se sabe que se visitará.

### 6. Nombres con hash, invalidación y mapas de importaciones

Un archivo cuyo nombre incluye un resumen de su contenido (`app.3f9a1c.js`) puede almacenarse en la caché del navegador durante mucho tiempo, según la política de frescura que define el estándar de caché HTTP, y cualquier cambio produce un nombre nuevo. El problema aparece cuando un módulo importa a otro por su nombre con hash: si el importado cambia de nombre, el texto del importador cambia, y por tanto su propio hash, y así hacia arriba por el grafo. Esa **invalidación en cascada** hace que un cambio pequeño invalide a todos los que dependen de él. Un **mapa de importaciones** separa el nombre estable que usa el código (`'./utilidades.js'`) de la URL concreta con hash a la que apunta: el código de los importadores no cambia y solo cambia el mapa.

### 7. Mapas de fuente, versiones duplicadas y cadena de suministro

Un mapa de fuente relaciona el código generado con el original para depurar; no debe exponer código o comentarios que no se quieren publicar, y se sirve aparte. Dos copias de una misma biblioteca en versiones distintas (porque dos dependencias piden versiones incompatibles) se empaquetan las dos y suman bytes y posibles errores de identidad. Un archivo de bloqueo de dependencias (`package-lock.json` y equivalentes) con sumas de verificación fija qué se instala y permite detectar un paquete alterado; empaquetar sin él hace que el resultado dependa de lo que el registro sirva ese día.

### Seis rutas, tres maneras de cargar

El experimento genera un grafo de 400 módulos con una semilla fija y seis rutas, cada una con dos a cuatro puntos de entrada en la mitad más profunda del grafo. Con 80 ms de ida y vuelta y 10 Mbit/s, la carga de módulos sueltos descubiertos por niveles tarda entre 0,63 y 1,55 s; con el grafo conocido de antemano (una ronda para descubrir y otra para pedir todo) entre 0,22 y 0,44 s; y en un paquete único entre 0,14 y 0,36 s. La ruta4 tiene 50 módulos y profundidad 17: tarda 1,55 s por niveles, 0,35 s con precarga y 0,27 s empaquetada.

```text
python scripts/experiments_part19_ext.py empaquetado
```

![Barras con los segundos para cargar los módulos de seis rutas: entre 0,63 y 1,55 s por niveles, entre 0,22 y 0,44 s con precarga y entre 0,14 y 0,36 s en un paquete único.](../../../content/part-19/figures/se-p19-c012-tiempo-de-carga-de-modulos-por-ruta.svg)

**Cómo leer la figura.** Cada grupo de tres barras es una ruta con su número de módulos y su profundidad; el rojo es la carga por niveles, el amarillo la carga con precarga y el verde el paquete único. La diferencia entre rojo y amarillo es casi toda tiempo de espera de rondas (profundidad × 80 ms); la diferencia entre amarillo y verde es la ronda de descubrimiento extra. **Dónde deja de valer:** HTTP/2 permite pedir muchos archivos a la vez pero no evita descubrirlos nivel a nivel, la caché del navegador cambia la segunda visita, y los 80 ms y los 10 Mbit/s son supuestos del autor; el grafo es sintético y la compresión no se modela.

### Qué queda tras eliminar el código no usado

Para la ruta mayor (ruta5, 67 módulos, 345 747 bytes) se compara qué queda según cómo se escribió y se marcó el código. Con CommonJS o con módulos ES sin la marca de efectos se conservan los 345 747 bytes; con módulos ES marcados sin efectos secundarios y análisis por exportación quedan 176 822, un 48,9 % menos. En la otra mitad del experimento, una biblioteca de utilidades de 300 funciones de unos 1,1 KB se importa por un barril: la aplicación usa seis funciones y el resultado es 349 247 bytes sin análisis o sin marca, y 5 336 con ES marcado o con importación profunda.

![Barras con los bytes tras eliminar código no usado: la ruta mayor pasa de 345 747 a 176 822 con módulos ES marcados, un 48,9 por ciento menos, y una biblioteca de 300 funciones pasa de 349 247 a 5 336 bytes con ES marcado o importación profunda.](../../../content/part-19/figures/se-p19-c012-bytes-tras-eliminar-codigo-no-usado.svg)

**Cómo leer la figura.** Cada barra es un tamaño de salida: las rojas, el resultado cuando el análisis no puede eliminar nada; las verdes, cuando puede. La diferencia no depende de cuánto código haya de más sino de si el análisis puede demostrar que quitarlo es seguro. **Dónde deja de valer:** el 48,9 % sale de las funciones sin uso del grafo sintético; los módulos con efectos reales (registrar estilos, instalar parches) no se pueden quitar aunque nadie use sus exportaciones, y una biblioteca real tiene dependencias internas que reducen el ahorro.

### Tres maneras de dividir el código

Se comparan tres divisiones sobre las seis rutas, cuya unión alcanza 573 939 bytes y de las cuales 50 módulos los usan dos o más rutas. Con un **paquete único** la primera visita descarga 573 939 bytes y las seis rutas también, con una petición. Con un **paquete por ruta** la primera visita baja a 198 287 bytes, pero visitar las seis rutas descarga 1 217 259 porque los módulos compartidos se repiten en cada paquete, con seis peticiones. Con un **fragmento compartido** la primera visita también es de 198 287 bytes, las seis rutas suman 573 939 y las peticiones son siete.

![Barras agrupadas con los bytes de la primera visita y de las seis rutas: 573 939 y 573 939 con un paquete único, 198 287 y 1 217 259 con un paquete por ruta, 198 287 y 573 939 con un fragmento compartido.](../../../content/part-19/figures/se-p19-c012-bytes-segun-la-division-del-codigo.svg)

**Cómo leer la figura.** El verde es lo que descarga quien entra por la primera ruta y el rojo, lo que descarga quien acaba visitando las seis. La división por ruta mejora el verde y empeora el rojo en 2,1 veces (1 217 259 frente a 573 939); el fragmento compartido recupera el rojo a cambio de una petición más. **Dónde deja de valer:** sin compresión ni caché; con caché, el fragmento compartido se descarga una vez y reduce todavía más la segunda ruta, mientras que los paquetes por ruta repiten los módulos compartidos aunque estén en caché porque el archivo es distinto.

### Cuánto vuelve a descargar quien ya visitó el sitio

Se simulan 50 lanzamientos; en cada uno cambian de uno a tres módulos al azar. Con un **paquete único** quien vuelve descarga 573 939 bytes por lanzamiento. Con **módulos con el hash en el nombre** y las importaciones escritas con esos nombres, el cambio de un módulo cambia el nombre de todos los que lo importan, y en promedio se descargan 87 853 bytes por lanzamiento. Con un **mapa de importaciones** que separa el nombre estable de la URL con hash solo se descargan los módulos cambiados: 8 643 bytes.

![Barras con los bytes que descarga por lanzamiento quien ya visitó el sitio: 573 939 con un paquete único, 87 853 con hash en el nombre y cascada, 8 643 con mapa de importaciones.](../../../content/part-19/figures/se-p19-c012-bytes-por-lanzamiento-segun-la-cache.svg)

**Cómo leer la figura.** Cada barra es la media de bytes por lanzamiento de una política de nombres. La caída de 573 939 a 87 853 es el beneficio de cachear por contenido; la caída de 87 853 a 8 643 es el costo de la cascada que el mapa evita. **Dónde deja de valer:** los cambios (uno a tres módulos al azar) y el grafo son sintéticos; una biblioteca que cambia en cada lanzamiento invalida a todos sus importadores aunque haya mapa de importaciones, y el mapa añade un archivo que debe servirse sin caché prolongada para que los cambios se vean.

## Definiciones de trabajo

- **[grafo de módulos](../../../glosario/entradas/g/grafo-de-modulos.md):** conjunto de módulos y de las importaciones entre ellos que alcanza una pantalla.
- **[eliminación de código no usado (tree-shaking)](../../../glosario/entradas/e/eliminacion-de-codigo-no-usado.md):** análisis que quita del resultado las exportaciones que nadie importa y que no tienen efectos secundarios.
- **[efecto secundario](../../../glosario/entradas/e/efecto-secundario.md):** cambio que produce ejecutar un módulo más allá de definir sus exportaciones.
- **[archivo barril](../../../glosario/entradas/a/archivo-barril.md):** módulo que reexporta las exportaciones de muchos otros desde un solo punto.
- **[fragmento (chunk)](../../../glosario/entradas/f/fragmento.md):** archivo de salida que contiene una parte del código de la aplicación.
- **[mapa de importaciones](../../../glosario/entradas/m/mapa-de-importaciones.md):** tabla que asocia nombres de módulo con las URL concretas desde las que se cargan.

Las definiciones son operativas para esta clase. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El fragmento muestra dos formas de importar una función de formato desde una biblioteca con barril. Antes de construir, predice cuál de las dos produce un archivo mayor.

```javascript
// a) por el barril: el empaquetador debe demostrar que el resto no se usa
import { formatearFecha } from "biblioteca-utilidades";

// b) en profundidad: solo se resuelve ese módulo
import { formatearFecha } from "biblioteca-utilidades/formatearFecha";
```

```json
{
  "name": "biblioteca-utilidades",
  "sideEffects": false
}
```

Resultado en el modelo: con el barril sin marca de efectos, 349 247 bytes aunque se use una sola función; con la marca o con la importación profunda, el tamaño de las funciones usadas (5 336 bytes para seis). El ejemplo es ilustrativo: no se ejecuta con un empaquetador real en esta clase; reproduce el cálculo con `python scripts/experiments_part19_ext.py empaquetado` y compara con la salida de tu propia herramienta.

## Ejemplo profesional

La plataforma de entregas de la [Parte 19](../README.md) tiene seis pantallas: inicio, entregas, calificación, reportes, ajustes y ayuda. Su equipo decide empaquetar con una división por ruta y un fragmento compartido para lo que usan dos o más, importar las utilidades en profundidad, exigir `sideEffects` en las bibliotecas internas y publicar los archivos con el hash del contenido y un mapa de importaciones que se sirve sin caché larga. Cada cambio de una pantalla invalida solo su fragmento; el presupuesto de `SE-P19-C007` (por ejemplo, un máximo de bytes por ruta) se comprueba en la integración continua con el tamaño de cada fragmento. Compara esta organización con un paquete único en tres escenarios: un cambio en una pantalla de ajustes, una actualización de la biblioteca de fechas y la primera visita desde un móvil lento.

## Práctica guiada

1. Dibuja el grafo de una de tus pantallas (o de una de ejemplo) hasta tres niveles y calcula módulos, profundidad y bytes.
2. Predice los segundos de la ruta más profunda por niveles, con precarga y en un paquete, y ejecuta `python scripts/experiments_part19_ext.py empaquetado`.
3. Comprueba en tu empaquetador (Rollup, Webpack o esbuild) qué sobrevive cuando importas una función de una biblioteca por el barril y en profundidad; registra los tamaños.
4. Marca una biblioteca interna con `sideEffects: false` y comprueba qué módulos con efectos reales deberías excluir de esa marca.
5. Divide tu aplicación por ruta con y sin fragmento compartido y compara bytes de la primera visita, bytes totales y número de peticiones.
6. Simula tres lanzamientos con cambios pequeños con y sin hash en el nombre y cuenta los archivos que cambian de nombre.
7. Entrega `empaquetado-log.md` y pide a otra persona que reproduzca una de las tres comparaciones desde un checkout limpio.

## Ejercicios

1. **Profundidad:** explica por qué una ruta de 13 módulos con profundidad 8 tarda 0,70 s por niveles y 0,14 s en un paquete, y qué parte es latencia y qué parte transferencia.
2. **Efectos:** para un módulo que registra una hoja de estilos al importarse, decide si puede estar bajo `sideEffects: false` y qué ocurre si lo está.
3. **División:** a partir de las cifras del experimento, calcula cuántos bytes ahorra el fragmento compartido frente a un paquete por ruta si se visitan las seis rutas, y por qué no ahorra nada en la primera visita.
4. **Cascada:** dibuja un grafo de cinco módulos con hash en el nombre, cambia uno de las hojas y marca cuántos cambian de nombre.

## Reto verificable

Entrega `empaquetado-log.md` con el tiempo de las seis rutas en las tres estrategias, la tabla de bytes tras eliminar código no usado con la causa de cada diferencia, la comparación de las tres divisiones y los bytes por lanzamiento de las tres políticas de nombres. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede indicar qué decisión cambiaría el resultado en su propia aplicación. No se aprueba por informar solo del tamaño final del paquete: debe mostrarse qué decide cada diferencia.

## Caso conductor

La plataforma de entregas llegó a `SE-P19-C007` con presupuestos de rendimiento por pantalla y a `SE-P19-C011` con un diseño adaptable. Ahora comprueba que su construcción respeta esos presupuestos. Recupera `SE-P19-C009`: la aplicación instalable guarda archivos en caché sin conexión, y los nombres con hash deciden qué parte de esa caché se invalida en cada versión. Cambia después una sola decisión, importar la biblioteca de fechas por su barril, y revisa qué cambia en tamaño, qué cambia en el tiempo de la pantalla de reportes y qué presupuesto se rompe primero.

## Preguntas frecuentes

### ¿Siempre conviene empaquetar?

No. Con HTTP/2 y pocas dependencias, módulos sueltos con precarga pueden ser suficientes y simplifican la depuración; con grafos profundos, empaquetar evita rondas. La decisión se toma midiendo la profundidad y los bytes de cada ruta.

### ¿La eliminación de código no usado garantiza que el paquete quede pequeño?

No. Quita lo que puede demostrar que es seguro quitar. Un módulo sin marca de efectos, un formato CommonJS o un archivo barril sin análisis hacen que se conserve casi todo.

### ¿Es mejor dividir mucho?

No necesariamente. Más fragmentos reducen lo que se descarga por pantalla, pero añaden peticiones, reglas de agrupación y más cascadas de invalidación; el experimento mostró que dividir por ruta sin fragmento compartido multiplica por 2,1 los bytes de visitar todas las rutas.

### ¿Un mapa de importaciones reemplaza al hash en el nombre?

No: lo complementa. El hash decide qué se puede cachear mucho tiempo; el mapa evita que un cambio de nombre se propague a los archivos que importan a ese módulo. El propio mapa debe servirse con una política de caché corta para que los cambios lleguen.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **una importación de una función arrastra una biblioteca entera**. **Síntoma:** el paquete de la ruta de reportes pesa 349 247 bytes más de lo esperado y el presupuesto de la integración continua falla. **Hipótesis rivales:** (a) la biblioteca está en CommonJS; (b) el archivo barril no tiene la marca de efectos; (c) otro módulo de la aplicación importa toda la biblioteca. **Prueba:** importa la función en profundidad en una rama de prueba y compara el tamaño; revisa el `package.json` de la biblioteca y busca importaciones de la biblioteca completa. **Causa:** la marca `sideEffects` está ausente y el análisis conserva todos los módulos del barril. **Corrección:** importar en profundidad o añadir la marca si es cierta. **Regresión:** un presupuesto de bytes por ruta en la integración continua que falle si el tamaño sube más de lo acordado.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| Un `import` pequeño trae cientos de KB | Biblioteca CommonJS o barril sin marca de efectos | Importar en profundidad o usar la versión ES marcada |
| Un cambio mínimo invalida muchos archivos | Hash en el nombre sin mapa de importaciones | Mapa de importaciones o agrupar lo que cambia junto |
| Visitar varias rutas descarga más que un paquete único | Paquete por ruta sin fragmento compartido | Fragmento con los módulos usados por dos o más rutas |
| Una ruta profunda tarda mucho sin empaquetar | Cadena de importaciones descubierta nivel a nivel | Empaquetar, precargar o aplanar el grafo |
| Un estilo desaparece tras construir | Módulo con efectos marcado como libre de efectos | Excluir ese módulo de la marca `sideEffects` |

## Entorno y archivos clave

```text
work/SE-P19-C012/
├── README.md
├── grafo/
│   ├── modulos.json
│   └── rutas.json
├── construccion/
│   ├── barril-sin-marca/
│   └── importacion-profunda/
├── presupuesto/
│   └── tamanos.json
└── evidence/empaquetado-log.md
```

El `README` declara plataforma, versión de Python, semillas (1111 y 2222), supuestos del modelo (80 ms, 10 Mbit/s) y comandos. El experimento es `scripts/experiments_part19_ext.py empaquetado` y usa solo la biblioteca estándar; las cifras lógicas fueron idénticas en CPython 3.12.9 (Windows 11) y 3.12.3 (Ubuntu bajo WSL2); no se mide ningún tiempo de máquina, los segundos de la clase son del modelo.

## Seguridad, ética y accesibilidad

- una dependencia es código que ejecutan las personas que visitan tu sitio: fija versiones con un archivo de bloqueo y sumas de verificación, y revisa qué se añade al actualizar;
- los mapas de fuente pueden revelar código y comentarios internos: decide si se publican o se guardan en un sistema de errores con acceso restringido;
- un paquete pesado perjudica más a quien tiene datos limitados o un teléfono modesto: el presupuesto es también un asunto de acceso;
- un nombre de archivo con hash no es un secreto ni una forma de autenticación: no pongas en él información personal;
- los ejemplos usan un grafo sintético; no incluyas datos reales de estudiantes en los archivos de evidencia.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «reduce el tamaño del paquete» suele proponer minificar, comprimir o cambiar de empaquetador antes de mirar el grafo. Pídele que muestre la composición del paquete (qué módulos aportan cuántos bytes), que identifique las bibliotecas importadas por barril o en CommonJS, que proponga una importación en profundidad o la marca de efectos con la evidencia del módulo y que mida el tamaño antes y después. Revisa especialmente si propone `sideEffects: false` sin comprobar los efectos reales de los módulos: es la causa del estilo que desaparece en producción.

## Transferencia

Traslada el experimento a otra aplicación (por ejemplo, un sitio de documentación con muchas páginas): cambia el grafo, las rutas y los cambios por lanzamiento, y conserva el procedimiento de medir tiempo por niveles, bytes tras eliminar código, tres divisiones y bytes por lanzamiento. La transferencia está lograda cuando explicas qué dependía del grafo sintético y qué es un principio general del empaquetado.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de por qué la profundidad del grafo es tiempo y qué condiciones permiten eliminar código |
| corrección | tiempos, bytes y descargas por lanzamiento reproducibles |
| diseño | división, nombres y mapa de importaciones justificados con las cifras |
| diagnóstico | reproducción de una importación que arrastra una biblioteca con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se midió: empaquetadores reales, compresión, caché y HTTP/2 |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- [MDN: Módulos de JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules) — importaciones y exportaciones de módulos ES; autoridad: Mozilla Developer Network.
- [ECMAScript Language Specification](https://tc39.es/ecma262/) — gramática y semántica de los módulos; autoridad: TC39.
- [Webpack: Tree Shaking](https://webpack.js.org/guides/tree-shaking/) — eliminación de código no usado y la marca `sideEffects`; autoridad: documentación del proyecto Webpack.
- [Rollup: Introducción](https://rollupjs.org/introduction/) — empaquetado de módulos ES; autoridad: documentación del proyecto Rollup.
- [esbuild: API](https://esbuild.github.io/api/) — opciones de empaquetado, división de código y mapas de fuente; autoridad: documentación del proyecto esbuild.
- [MDN: `<script type="importmap">`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script/type/importmap) — mapas de importaciones; autoridad: Mozilla Developer Network.
- [HTTP Caching (RFC 9111)](https://www.rfc-editor.org/rfc/rfc9111) — frescura y reutilización de respuestas; autoridad: IETF.
- [web.dev: Reducir las cargas de JavaScript con división de código](https://web.dev/articles/reduce-javascript-payloads-with-code-splitting) — división de código y carga bajo demanda; autoridad: documentación técnica de Google (web.dev).

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan una aplicación real. Los enlaces se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron; esa comprobación no verifica las afirmaciones, que se contrastan al leer cada documento.

## Límites y siguiente paso

Se ejecutó un experimento con un grafo sintético de 400 módulos en Windows y en Ubuntu (WSL2) con salidas lógicas idénticas. No se midió ningún empaquetador, navegador ni aplicación real, y la latencia, el ancho de banda, los tamaños y los cambios por lanzamiento son supuestos del autor. La clase siguiente, `SE-P19-C013`, pregunta cómo se prueba una interfaz construida con esta cadena; `SE-P19-C015` reúne después el recorrido en un flujo web resiliente.

## Glosario

- **[ronda de red](../../../glosario/entradas/r/ronda-de-red.md):** ida y vuelta completa entre el navegador y el servidor para pedir y recibir un recurso.
- **[hash de contenido](../../../glosario/entradas/h/hash-de-contenido.md):** resumen del contenido de un archivo que se usa en su nombre para que cambie solo si cambia el contenido.
- **[invalidación en cascada](../../../glosario/entradas/i/invalidacion-en-cascada.md):** cambio de nombre de un archivo que obliga a cambiar los de todos los que lo importan.
- **[división de código](../../../glosario/entradas/d/division-de-codigo.md):** reparto del código de una aplicación en varios archivos que se cargan cuando hacen falta.
- **[mapa de fuente](../../../glosario/entradas/m/mapa-de-fuente.md):** archivo que relaciona el código generado con el original para depurar.
- **[archivo de bloqueo](../../../glosario/entradas/a/archivo-de-bloqueo.md):** archivo que fija las versiones exactas de las dependencias instaladas.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Archivo barril](../../../glosario/entradas/a/archivo-barril.md) · [Archivo de bloqueo](../../../glosario/entradas/a/archivo-de-bloqueo.md) · [División de código](../../../glosario/entradas/d/division-de-codigo.md) · [Efecto secundario](../../../glosario/entradas/e/efecto-secundario.md) · [Eliminación de código no usado](../../../glosario/entradas/e/eliminacion-de-codigo-no-usado.md) · [Fragmento](../../../glosario/entradas/f/fragmento.md) · [Grafo de módulos](../../../glosario/entradas/g/grafo-de-modulos.md) · [Hash de contenido](../../../glosario/entradas/h/hash-de-contenido.md) · [Invalidación en cascada](../../../glosario/entradas/i/invalidacion-en-cascada.md) · [Mapa de fuente](../../../glosario/entradas/m/mapa-de-fuente.md) · [Mapa de importaciones](../../../glosario/entradas/m/mapa-de-importaciones.md) · [Ronda de red](../../../glosario/entradas/r/ronda-de-red.md).

---

[← SE-P19-C011 — Layout moderno y diseño adaptable](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md) · [↑ Parte 19](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P19-C012.html) · [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md)
