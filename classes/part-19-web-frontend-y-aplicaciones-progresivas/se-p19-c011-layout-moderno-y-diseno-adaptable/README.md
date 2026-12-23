# SE-P19-C011 — Layout moderno y diseño adaptable

[← SE-P19-C010 — SEO, metadatos y descubribilidad](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c010-seo-metadatos-y-descubribilidad/README.md) · [↑ Parte 19](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P19-C011.html) · [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de diseñar una página para «los tres anchos de pantalla que conozco» y la diseñes para cualquier ancho, cualquier tamaño de texto y cualquier hueco donde se coloque un componente. Debes poder elegir entre flujo normal, flexbox y rejilla (grid) por lo que cada uno resuelve, escribir un diseño que se adapte sin una lista de puntos de corte, decidir cuándo una consulta de ventana es la herramienta equivocada y comprobar que la página se puede usar a 320 píxeles CSS de ancho.

**Por qué aparece aquí.** `SE-P19-C001` dejó el documento con HTML semántico y CSS básico, y `SE-P19-C007` fijó presupuestos de rendimiento. Esta clase pregunta qué pasa con esa misma página cuando el ancho cambia, cuando la persona agranda el texto o cuando el componente se reutiliza en otro hueco. Prepara el taller de `SE-P19-C015` y el proyecto de `SE-P19-C016`, que exigen una interfaz utilizable con zoom y en pantallas pequeñas.

**Error conceptual que debe corregir.** Creer que «responsive» significa elegir unos anchos de dispositivo y escribir un diseño para cada uno. Una página puede verse bien en 375, 768 y 1 440 píxeles y fallar en 520, en 1 199 o cuando el componente vive en una barra lateral: lo que se debe garantizar es el comportamiento en el continuo de anchos, no en tres puntos.

**Secuencia de aprendizaje.** Antes de ejecutar, predices en cuántos de 286 anchos de pantalla tiene un problema cada uno de tres diseños (ancho fijo, puntos de corte, rejilla intrínseca); luego mides el ancho de una tarjeta en cada diseño y localizas dónde se rompe; después colocas un mismo componente en tres huecos y comparas qué variante elige una consulta de ventana y cuál una consulta de contenedor; por último reproduces el reflujo a 320 píxeles. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación tras una demora; y [Education for Life and Work](https://nap.nationalacademies.org/resource/13398/dbasse_084153.pdf) exige devolución que explique la causa del error.

**Evidencia de aprendizaje.** `layout-log.md` con la tabla de anchos con problema por diseño, el ancho de la tarjeta en seis anchos de referencia, la lista de los anchos donde falla la rejilla con su causa, el resultado del reflujo a 320 píxeles y una nota que diga qué diseño usarías en tu propia página y por qué.

**Límite de la conclusión.** El experimento es un modelo aritmético del autor: una tarjeta con contenido mínimo de 260 píxeles, margen de 16, hueco de 16, ocho píxeles por carácter y un umbral de 400 píxeles para la variante compacta. No ejecuta un motor de diseño de navegador ni mide una página real, de modo que las cifras muestran el mecanismo y no cuántos anchos fallarían en un producto.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [CSS Flexible Box Layout Module Level 1 (W3C)](https://www.w3.org/TR/css-flexbox-1/) | Define cómo un contenedor flexible reparte el espacio libre y lo que falta con `flex-grow` y `flex-shrink`. | No dice qué valores conviene usar en una interfaz concreta. |
| [CSS Grid Layout Module Level 1 (W3C)](https://www.w3.org/TR/css-grid-1/) | Define las pistas de una rejilla, `minmax()` y el repetido con `auto-fit` y `auto-fill`. | No garantiza que el contenido de cada celda quepa. |
| [CSS Grid Layout (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_grid_layout) | Explica la rejilla con ejemplos y compatibilidad de navegadores. | No es una especificación normativa. |
| [CSS Containment Module Level 3 (W3C)](https://www.w3.org/TR/css-contain-3/) | Define las consultas de contenedor y la declaración del tipo de contenedor. | No mide su costo ni su soporte en cada navegador. |
| [Container queries (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries) | Explica cómo un componente elige estilos según el tamaño de su contenedor y no el de la ventana. | No sustituye las consultas de ventana para decisiones de página completa. |
| [Understanding Reflow (WCAG 2.2, W3C)](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) | Describe el criterio 1.4.10: el contenido se presenta sin desplazamiento en dos dimensiones a un ancho equivalente a 320 píxeles CSS. | No dice cómo diseñar cada componente para cumplirlo. |
| [Understanding Visual Presentation (WCAG 2.2, W3C)](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html) | Recoge la recomendación de limitar la longitud de línea y el espaciado de párrafo. | No fija una longitud de línea óptima para todos los idiomas. |
| [Learn CSS (web.dev)](https://web.dev/learn/css/) | Curso con explicación de flujo, flexbox, rejilla, unidades y diseño adaptable. | No mide el comportamiento de una página concreta. |

## Antes de empezar

Recupera `SE-P19-C001`: la página tiene HTML semántico y una hoja de estilos. La pregunta activa es: **si abres esa página a 520 píxeles de ancho, a 1 199 y dentro de una barra lateral de 300, ¿qué queda cortado, estirado o mal elegido?**

## Prerrequisitos

- Haber completado `SE-P19-C001` o poder explicar el modelo de caja, el flujo normal y la herencia de CSS.
- Haber completado `SE-P19-C007` o conocer el costo de bytes y de tiempo de una hoja de estilos.
- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar.
- Un navegador moderno con las herramientas de desarrollo para probar un ancho de 320 píxeles y un zoom del 400 %.

## Problema auténtico

La plataforma de entregas muestra tarjetas con el título de la tarea, la fecha límite y un botón. En el portátil del equipo se ve en tres columnas y en el móvil de la diseñadora, en una. Una estudiante abre la página en una ventana a medias de 520 píxeles y ve una sola tarjeta de más de 500 píxeles con líneas de 80 caracteres; otra la abre con el texto ampliado y el zoom al 400 % y tiene que desplazarse en horizontal para leer cada línea; un componente de «fechas próximas», reutilizado en la barra lateral, muestra su variante amplia en un hueco de 300 píxeles porque la pantalla es grande. Nadie tocó los puntos de corte: el defecto es que se diseñó para tres anchos y no para todos.

## Objetivos observables

Al terminar podrás:

1. calcular el ancho de una tarjeta a cualquier ancho de pantalla en tres diseños y localizar dónde sale de un rango útil;
2. escribir una rejilla con `repeat(auto-fit, minmax(…, 1fr))` y explicar qué decide cuántas columnas caben;
3. distinguir qué problema resuelve flexbox, cuál la rejilla y cuál el flujo normal con anchos máximos;
4. elegir entre una consulta de ventana y una consulta de contenedor y demostrar con una cuenta cuándo la primera elige mal;
5. comprobar el reflujo a 320 píxeles CSS y explicar por qué un ancho fijo lo incumple.

## Mapa conceptual

![Diagrama de flujo con 9 pasos. Recorrido: «Contenido y su tamaño mínimo», «Ancho de la pantalla» y «Hueco del componente»; luego «Diseño intrínseco», «Puntos de corte» y «Consulta de contenedor»; luego «Ancho de tarjeta y de línea» y «Variante elegida»; luego «Reflujo a 320 px y zoom».](../../../site/assets/figures/mermaid-fc295b1625.svg)

El mapa se lee de las entradas (contenido, pantalla, hueco) a las salidas que se comprueban (ancho de la tarjeta, variante elegida y reflujo). No es una jerarquía de mejor a peor: el diseño intrínseco decide el ancho a partir del contenido, los puntos de corte a partir de la pantalla y la consulta de contenedor a partir del hueco.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Flujo y modelo de caja | Es el punto de partida: casi todo el diseño se resuelve dejando que el contenido fluya. | Ancho de una caja con relleno y borde |
| Flexbox | Reparte el espacio libre o el que falta en una dimensión. | Cálculo de `flex-grow` y `flex-shrink` |
| Rejilla y `minmax()` | Decide cuántas columnas caben sin una lista de anchos. | Columnas por ancho en el experimento |
| Puntos de corte frente a diseño intrínseco | Elegir por pantalla o por contenido cambia dónde falla el diseño. | Anchos con problema por diseño |
| Consultas de contenedor | Un componente reutilizado debe decidir por su hueco. | Errores de variante con cada consulta |
| Reflujo, zoom y longitud de línea | Es la diferencia entre una página usable y una que obliga a desplazarse. | Prueba a 320 px y al 400 % |

## Conceptos y decisiones

### 1. Flujo normal y modelo de caja: lo que ya hace el navegador

Un elemento de bloque ocupa el ancho de su contenedor y crece en altura según su contenido; uno en línea se coloca en la línea de texto. Con `box-sizing: border-box` el ancho declarado incluye relleno y borde, de modo que una caja de 300 píxeles con 20 píxeles de relleno a cada lado deja 260 para el contenido; con el valor por omisión, `content-box`, mediría 340. Un diseño robusto empieza dejando que el flujo haga su trabajo y declara anchos **máximos** (`max-width`) en lugar de anchos fijos: un `max-width: 65ch` limita una columna de texto sin impedir que se encoja en una pantalla estrecha. Un `width: 1200px` en cambio garantiza el desplazamiento horizontal en cualquier ventana menor.

### 2. Flexbox: repartir en una dimensión

Un contenedor flexible (`display: flex`) coloca a sus hijos en una fila o una columna. Si sobra espacio, `flex-grow` decide cómo se reparte en proporción; si falta, `flex-shrink` decide cómo se reduce cada hijo, en proporción a su tamaño base. Con tres hijos de base 300 píxeles en un contenedor de 750 y `flex-shrink: 1`, cada uno cede 50 y mide 250, siempre que no tenga un `min-width` mayor: el **tamaño mínimo automático** de un elemento flexible es su contenido más ancho, y por eso una palabra o una imagen larga puede impedir que se encoja y provocar desbordamiento. Flexbox es la herramienta para barras, grupos de botones y alineación en una línea; cuando la pieza necesita controlar filas **y** columnas, es la rejilla la que encaja.

### 3. Rejilla: pistas, `minmax()` y `auto-fit`

La rejilla define **pistas** en dos dimensiones. La declaración `grid-template-columns: repeat(auto-fit, minmax(260px, 1fr))` significa: «tantas columnas como quepan con al menos 260 píxeles cada una, y que repartan el espacio que sobre». El número de columnas es `floor((ancho + hueco) / (260 + hueco))`: con 16 píxeles de hueco, cabe una columna hasta 535 píxeles de contenedor, dos desde 536, tres desde 812 y cuatro desde 1 088. El navegador recalcula esto en cada ancho, sin consultas ni puntos de corte. La contrapartida está en los bordes: justo antes de pasar a la columna siguiente, las tarjetas son lo más anchas que pueden ser (casi el doble de su mínimo con dos columnas) y, con **una sola** columna, el `1fr` la estira hasta llenar el contenedor.

### 4. Puntos de corte frente a diseño intrínseco

Un punto de corte es una consulta de medios (`@media (min-width: 768px)`) que cambia el diseño al cruzar un ancho de ventana. Funciona, pero decide por la pantalla y por unos números elegidos de antemano; entre dos puntos de corte, el diseño se estira o se encoge sin control. Un diseño **intrínseco** deja que el contenido (su tamaño mínimo y máximo) y las propiedades de reparto decidan, y usa los puntos de corte solo para cambios de estructura que el contenido no puede resolver solo (por ejemplo, mover una barra de navegación a un menú). Las unidades relativas y la función `clamp(mín, preferido, máx)` ayudan: `font-size: clamp(1rem, 0.9rem + 0.5vw, 1.25rem)` crece con la ventana, pero nunca baja de 16 píxeles ni sube de 20. Conviene que el tamaño del texto se exprese en `rem` y no en píxeles, para que respete el tamaño que la persona configuró.

### 5. Consultas de contenedor: decidir por el hueco

Un componente se reutiliza en lugares con tamaños muy distintos: la columna principal, una de dos columnas, una barra lateral. Una consulta de ventana no sabe nada de eso; una consulta de contenedor (`container-type: inline-size` en el padre y `@container (max-width: 400px)` en el componente) sí. Esto desacopla el componente de la página: el mismo código elige la variante compacta en 300 píxeles y la amplia en 700, en cualquier pantalla. Su límite es que el contenedor debe declararse como tal y que el soporte depende del navegador: se verifica antes de depender de él.

### 6. Reflujo, zoom y longitud de línea

El criterio 1.4.10 de WCAG 2.2 pide que el contenido se presente sin desplazamiento en dos dimensiones a un ancho de 320 píxeles CSS (lo que equivale a una ventana de 1 280 con zoom al 400 %), salvo contenido que necesita un diseño bidimensional como tablas o mapas. Una página de ancho fijo no cumple; una página que fluye, sí. Al ampliar el zoom, el diseño debe comportarse igual que en una pantalla estrecha, de ahí que ambas pruebas sean la misma. La longitud de línea afecta a la lectura: WCAG recoge como recomendación que no supere unos 80 caracteres, y con ocho píxeles por carácter una columna de 600 píxeles ya pasa de 75. Un `max-width` en `ch` limita la medida sin importar el ancho de la ventana.

### Tres diseños en 286 anchos de pantalla

El experimento evalúa tres diseños en 286 anchos de pantalla de 280 a 2 560 píxeles (pasos de 8): un **ancho fijo** de 1 200 píxeles con tres columnas; **puntos de corte** en 768 y 1 200 píxeles con una, dos o tres columnas cuyas tarjetas se estiran sin tope; y una **rejilla intrínseca** `auto-fit` con mínimo de 260 píxeles y una página de ancho máximo de 1 280. En cada ancho se miden tres problemas: desplazamiento horizontal, tarjeta fuera de 260 a 480 píxeles y líneas de texto de más de 75 caracteres. El ancho fijo obliga a desplazarse en **115** anchos (todos los menores de 1 200); los puntos de corte no desbordan, pero dejan la tarjeta fuera del rango útil en **188** anchos y la línea por encima de 75 caracteres en **241**; la rejilla intrínseca tiene **8**, ninguno con desplazamiento: dos (280 y 288 píxeles) donde la tarjeta no alcanza el mínimo y seis (520 a 560 píxeles) donde una sola columna la estira hasta 528.

```css
.tarjetas {
  display: grid;
  gap: 16px;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  max-width: 1280px;
  margin-inline: auto;
  padding-inline: 16px;
}
.tarjeta p { max-width: 65ch; }
```

![Barras agrupadas con los anchos de pantalla, de 286 probados, en que cada diseño tiene un problema: ancho fijo 115 con desplazamiento horizontal; puntos de corte 188 con la tarjeta fuera de 260 a 480 píxeles y 241 con líneas de más de 75 caracteres; rejilla intrínseca 8 con la tarjeta fuera de rango.](../../../content/part-19/figures/se-p19-c011-anchos-con-un-problema-de-diseno.svg)

**Cómo leer la figura.** Cada grupo es un diseño y cada barra, el número de anchos de pantalla (de 286) en que aparece un problema: rojo, desplazamiento horizontal; dorado, tarjeta fuera de 260 a 480 píxeles; azul oscuro, línea de más de 75 caracteres. Un diseño sin barras altas no es perfecto: la rejilla tiene 8 anchos de problema, y el ancho fijo 115 de un tipo distinto y más grave, porque obliga a desplazarse. **Dónde deja de valer:** los umbrales (260, 480, 75 caracteres a ocho píxeles cada uno) y el paso de ocho píxeles son supuestos; en una página real habría que medir con el contenido real y un motor de diseño.

### El ancho de la tarjeta en cada pantalla

Los seis anchos de referencia del experimento muestran la forma del problema. A 320 píxeles, el ancho fijo mide 379 (y la página, 1 200: hay que desplazarse), los puntos de corte 288 y la rejilla 288. A 767, justo antes del primer corte, los puntos de corte dan **735** píxeles en una sola columna, mientras la rejilla ya tiene dos columnas de 360; a 768 los puntos de corte pasan de golpe a dos columnas de 360. A 1 199 los puntos de corte dan 576 en dos columnas y la rejilla, cuatro de 280; a 1 920, tres columnas de 619 frente a cuatro de 300.

![Líneas con el ancho de una tarjeta de 280 a 2 560 píxeles de pantalla en tres diseños: constante en 379 con ancho fijo; con puntos de corte sube hasta 735 antes de 768, hasta 576 antes de 1 200 y llega a 832 en 2 560; con la rejilla intrínseca queda entre 248 y 528.](../../../content/part-19/figures/se-p19-c011-ancho-de-tarjeta-segun-la-pantalla.svg)

**Cómo leer la figura.** El eje horizontal es el ancho de la pantalla y el vertical, el de una tarjeta. Las caídas bruscas de los puntos de corte son los cortes en 768 y 1 200: antes de cada uno, la tarjeta se estira al máximo y de ahí cae a la mitad o a un tercio. La rejilla tiene caídas más pequeñas y más frecuentes, porque añade una columna cada vez que cabe. **Dónde deja de valer:** el modelo reparte el ancho útil en partes iguales y no considera el contenido de la tarjeta; una imagen o un título largo pueden obligar a una tarjeta más ancha que 260 píxeles.

### El mismo componente en tres huecos

Un componente tiene una variante compacta (menos de 400 píxeles) y otra amplia. Se coloca en la columna principal (ancho de la ventana menos los márgenes), en una de dos columnas y en una barra lateral de 300 píxeles (solo desde 700 píxeles de pantalla; antes se apila). A los 286 anchos, eso da **805** combinaciones de pantalla y hueco. Una consulta de ventana (`vw < 768`, compacta) elige la variante equivocada en **277**; una consulta de contenedor, en **0**. El fallo típico de la ventana es la barra lateral: con una pantalla de 1 400 píxeles el componente cree que tiene sitio y se pinta en su variante amplia en un hueco de 300.

![Barras con las elecciones de variante equivocadas de un componente colocado en tres huecos a 286 anchos: 277 de 805 con la consulta de ventana y 0 de 805 con la consulta de contenedor.](../../../content/part-19/figures/se-p19-c011-variante-de-componente-segun-la-consulta.svg)

**Cómo leer la figura.** Cada barra es un tipo de consulta; su longitud, las combinaciones de ancho de pantalla y hueco en que la variante elegida no es la que corresponde al espacio real (el 34 % de las 805 con la ventana). **Dónde deja de valer:** la regla «compacta por debajo de 400 píxeles» es un supuesto, y la consulta de contenedor da 0 por construcción, porque decide con el mismo dato que se usó para juzgar; no demuestra que la variante sea visualmente correcta, solo que se eligió con el dato adecuado.

## Definiciones de trabajo

- **[flujo normal](../../../glosario/entradas/f/flujo-normal.md):** forma en que el navegador coloca las cajas de bloque en vertical y las de línea en horizontal sin otras instrucciones.
- **[diseño intrínseco](../../../glosario/entradas/d/diseno-intrinseco.md):** diseño que deja que el tamaño del contenido y las reglas de reparto determinen el ancho, sin una lista de anchos de pantalla.
- **[punto de corte](../../../glosario/entradas/p/punto-de-corte.md):** ancho de ventana en que una consulta de medios cambia el diseño.
- **[consulta de contenedor](../../../glosario/entradas/c/consulta-de-contenedor.md):** regla de estilo que depende del tamaño del elemento contenedor y no de la ventana.
- **[reflujo](../../../glosario/entradas/r/reflujo.md):** capacidad de una página de reorganizarse sin desplazamiento en dos dimensiones a 320 píxeles CSS de ancho.

Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con las especificaciones enlazadas al final.

## Ejemplo mínimo

Calcula cuántas columnas da una rejilla `auto-fit` con mínimo de 260 píxeles y hueco de 16 en tres anchos de contenedor. Antes de ejecutar, predice el resultado.

```python
def columnas(ancho: float, minimo: float = 260, hueco: float = 16) -> int:
    return max(1, int((ancho + hueco) // (minimo + hueco)))

for ancho in (535, 536, 812, 1088):
    cols = columnas(ancho)
    print(ancho, cols, round((ancho - 16 * (cols - 1)) / cols, 1))
```

Resultado: a 535 píxeles hay 1 columna de 535; a 536, dos de 260; a 812, tres de 260; a 1 088, cuatro de 260. Justo antes de cada cambio, la tarjeta es la más ancha de su tramo (535 con una columna y 397,5 con dos columnas a 811, que es `(811 - 16) / 2`), y justo después, la más estrecha: es el origen de los saltos pequeños de la figura del ancho de tarjeta.

## Ejemplo profesional

La plataforma de entregas usa una rejilla `auto-fit` para el listado de tareas, `max-width: 65ch` para los párrafos de ayuda, `clamp()` para el tamaño del título y consultas de contenedor en el componente de «fechas próximas», que aparece en la columna principal y en la barra lateral. Solo conserva un punto de corte, el que sustituye el menú de navegación por un botón desplegable. Antes de publicar cada cambio de interfaz se prueban tres cosas: la página a 320 píxeles, la página con el zoom del navegador al 400 % y un recorrido de anchos de 280 a 2 560 con un script que anota dónde hay desplazamiento horizontal. Compara este enfoque con tres puntos de corte (móvil, tableta, escritorio) en dos casos: el listado a 520 píxeles y el componente en la barra lateral.

## Práctica guiada

1. Predice en cuántos de 286 anchos falla cada diseño y ejecuta `python scripts/experiments_part19_ext.py layout`.
2. Calcula a mano el ancho de la tarjeta a 767 y 768 píxeles en el diseño con puntos de corte y comprueba los 735 y 360 del experimento.
3. Localiza los ocho anchos en que falla la rejilla e indica la causa de cada grupo.
4. Escribe una rejilla `auto-fit` con mínimo de 260 píxeles y ábrela en el navegador a 320 píxeles, a 520 y con zoom del 400 %.
5. Convierte la consulta de ventana de un componente en una consulta de contenedor y comprueba en tres huecos que elige la variante correcta.
6. Añade `max-width: 65ch` a un párrafo y mide cuántos caracteres por línea quedan a 1 440 píxeles de pantalla.
7. Entrega `layout-log.md` y pide a otra persona que abra tu página a 1 199 píxeles y diga qué ve.

## Ejercicios

1. **Rejilla:** calcula cuántas columnas da `minmax(300px, 1fr)` con hueco de 24 en un contenedor de 1 000 píxeles y el ancho de cada tarjeta.
2. **Flexbox:** tres hijos de base 300 píxeles en un contenedor de 750 con `flex-shrink: 1` y uno de ellos con `min-width: 280px`; calcula el ancho final de cada uno.
3. **Contenedor:** decide qué variante de un componente con umbral de 400 píxeles corresponde a un hueco de 350 en una pantalla de 1 600 píxeles y qué elegiría una consulta de ventana a 768.
4. **Reflujo:** lista tres elementos de la plataforma que podrían impedir el reflujo a 320 píxeles (por ejemplo, una tabla, un campo de ancho fijo, una URL larga) y propón la corrección de cada uno.

## Reto verificable

Entrega `layout-log.md` con la tabla de anchos con problema por diseño, el ancho de la tarjeta en los seis anchos de referencia, la causa de los ocho fallos de la rejilla, la prueba de reflujo a 320 píxeles con captura o descripción y la comparación de las dos consultas del componente. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede señalar un ancho en que tu propio diseño falle. No se aprueba por afirmar que «se ve bien en móvil»: debe mostrarse en qué anchos se probó.

## Caso conductor

La plataforma de entregas tiene un listado de tareas (`SE-P19-C001`), un presupuesto de rendimiento (`SE-P19-C007`) y un componente de fechas próximas que se mostrará en la portada y en una barra lateral. Esta clase decide cómo se adapta cada pieza. Recupera la tabla de URLs de `SE-P19-C006`: la lista debe poder abrirse en cualquier ancho y compartirse sin depender de la pantalla de quien la creó. Cambia después una decisión, subir el mínimo de la tarjeta de 260 a 320 píxeles, y vuelve a medir: cambian las columnas por ancho, los anchos de fallo y el reflujo a 320, y conviene registrar cuál empeora.

## Preguntas frecuentes

### ¿Los puntos de corte ya no sirven?

Sirven para cambios de estructura que el contenido no resuelve solo, como pasar de una barra de navegación a un menú. Lo que no conviene es usarlos para decidir cuántas columnas tiene una lista, porque entre dos cortes el diseño se estira sin control.

### ¿Rejilla o flexbox?

Flexbox reparte en una sola dimensión y deja que el contenido decida el tamaño de cada elemento; la rejilla coloca elementos en filas y columnas alineadas. Una barra de botones es flexbox; un listado de tarjetas alineadas en dos dimensiones es una rejilla.

### ¿Qué ancho mínimo debe tener una tarjeta?

El que el contenido necesite para leerse y usarse: el mínimo de 260 píxeles del experimento es un supuesto. Se obtiene midiendo el elemento más ancho que no se puede partir (un botón con su etiqueta, una fecha) y añadiendo el relleno.

### ¿Las consultas de contenedor funcionan en todos los navegadores?

El soporte ha crecido, pero no es un dato que deba tomarse de una clase: se consulta la tabla de compatibilidad de MDN antes de depender de ellas y se define una variante por omisión que funcione sin la consulta.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **una página que se ve bien a 375, 768 y 1 440 píxeles se rompe a 520**. **Síntoma:** a 520 píxeles hay una sola tarjeta de unos 488 píxeles con líneas largas, y en otro diseño de ancho fijo aparece una barra de desplazamiento horizontal. **Hipótesis rivales:** (a) el contenido es demasiado ancho; (b) el diseño elige por pantalla y no por espacio; (c) falta un `max-width`. **Prueba:** abre las herramientas de desarrollo, fija el ancho en 520 y mide el ancho de la tarjeta y el número de caracteres por línea; ejecuta el experimento y compara con los 488 a 528 píxeles de la rejilla. **Causa:** con una sola columna, `1fr` estira la tarjeta hasta ocupar todo el contenedor y nada limita la medida del texto. **Corrección:** limitar la medida con `max-width: 65ch` y, si la tarjeta no debe estirarse, usar `minmax(260px, 420px)`. **Regresión:** el recorrido de anchos de 280 a 2 560 que anota dónde una tarjeta sale de 260 a 480 píxeles.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| Desplazamiento horizontal en pantallas estrechas | Ancho fijo o elemento con tamaño mínimo mayor que el hueco | `max-width`, `min-width: 0` en elementos flexibles, ajuste de contenido largo |
| Tarjetas gigantes justo antes de un corte | `1fr` o 100 % sin tope entre dos puntos de corte | Rango con `minmax(min, max)` o `max-width` |
| Líneas de más de 80 caracteres | Columna de texto sin límite | `max-width` en `ch` |
| Componente mal elegido en una barra lateral | Consulta de ventana para una decisión de componente | Consulta de contenedor |
| Texto que no crece al ampliarlo | Tamaños en píxeles | Unidades `rem` y `clamp()` |
| Falla a 320 píxeles | Tabla, imagen o campo de ancho fijo | Contener con desplazamiento propio solo si es contenido bidimensional |

## Entorno y archivos clave

```text
work/SE-P19-C011/
├── README.md
├── layout/
│   ├── tarjetas.css
│   └── recorrido_de_anchos.py
├── pruebas/reflujo-320.md
└── evidence/layout-log.md
```

El `README` declara el navegador y su versión, los anchos probados, los supuestos del modelo y los comandos. El experimento es `scripts/experiments_part19_ext.py layout`, usa solo la biblioteca estándar y sus recuentos fueron idénticos en CPython 3.12.9 (Windows 11) y 3.12.3 (Ubuntu bajo WSL2).

## Seguridad, ética y accesibilidad

- un diseño que obliga a desplazarse en dos dimensiones excluye a quien usa zoom o pantallas pequeñas: el reflujo es un asunto de acceso, no de estética;
- respeta el tamaño de texto que la persona configuró en el navegador: usa `rem` y no fuerces píxeles;
- no ocultes contenido en las pantallas estrechas para «ajustar» el diseño: lo que se oculta no existe para esa persona;
- verifica que el orden visual coincida con el orden del documento, porque los lectores de pantalla y el teclado siguen el segundo;
- usa datos sintéticos de tareas y fechas en las capturas y no incluyas nombres reales de estudiantes.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «hazlo responsive» suele añadir tres consultas de medios (480, 768, 1 024) y declarar el resultado revisado en tres anchos. Pídele en cambio que escriba el diseño con rejilla intrínseca, que recorra el continuo de anchos y que informe en cuáles hay desplazamiento horizontal, tarjetas fuera de rango o líneas largas; que pruebe el componente en tres huecos y que repita la prueba a 320 píxeles y con el zoom al 400 %. Revisa especialmente cualquier ancho en píxeles y cualquier consulta de ventana usada para decidir sobre un componente: son los fallos del problema auténtico.

## Transferencia

Aplica el procedimiento a otra pantalla de la plataforma, por ejemplo la lista de calificaciones con una tabla: cambia el componente y sus mínimos y conserva el recorrido de anchos, la prueba de reflujo y la comparación entre consultas. La transferencia está lograda cuando explicas qué parte del resultado depende de los supuestos de la tarjeta (260 píxeles, ocho píxeles por carácter) y qué es un principio general del diseño adaptable.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de por qué una rejilla intrínseca no necesita lista de anchos y dónde aun así falla |
| corrección | anchos con problema por diseño, ancho de tarjeta y consulta de contenedor reproducibles |
| diseño | elección justificada entre flujo, flexbox, rejilla y consulta de contenedor |
| diagnóstico | reproducción del fallo a 520 píxeles con hipótesis, prueba, causa y regresión |
| incertidumbre | declaración de lo que no se probó: contenido real, navegadores, tamaños de texto |
| reproducibilidad | versiones, comandos, salida y límites declarados |

## Fuentes

- [CSS Flexible Box Layout Module Level 1](https://www.w3.org/TR/css-flexbox-1/) — reparto del espacio en un contenedor flexible; autoridad: W3C.
- [CSS Grid Layout Module Level 1](https://www.w3.org/TR/css-grid-1/) — pistas, `minmax()` y repetición automática; autoridad: W3C.
- [CSS Grid Layout (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_grid_layout) — guía de uso y compatibilidad; autoridad: documentación de Mozilla.
- [CSS Containment Module Level 3](https://www.w3.org/TR/css-contain-3/) — contención y consultas de contenedor; autoridad: W3C.
- [Container queries (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries) — uso y compatibilidad de las consultas de contenedor; autoridad: documentación de Mozilla.
- [Understanding Reflow (WCAG 2.2)](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) — criterio de reflujo a 320 píxeles CSS; autoridad: W3C WAI.
- [Understanding Visual Presentation (WCAG 2.2)](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html) — longitud de línea y espaciado; autoridad: W3C WAI.
- [Learn CSS (web.dev)](https://web.dev/learn/css/) — curso de CSS con flujo, flexbox, rejilla y unidades; autoridad: Google (material didáctico, no norma).

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras del modelo describan una página real. Los enlaces se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron; esa comprobación no verifica las afirmaciones que se apoyan en ellos.

## Límites y siguiente paso

Se ejecutó un modelo aritmético con 286 anchos, tres diseños y 805 combinaciones de ancho y hueco, con recuentos idénticos en Windows y Ubuntu (WSL2). No se midió ninguna página ni ningún navegador, y los umbrales (260 y 480 píxeles, 75 caracteres, 400 píxeles) son supuestos del autor. La clase siguiente, `SE-P19-C012`, pasa de cómo se coloca la interfaz a cómo llega al navegador: módulos, empaquetado y eliminación de código no usado.

## Glosario

- **[tamaño mínimo automático](../../../glosario/entradas/t/tamano-minimo-automatico.md):** ancho por debajo del cual un elemento flexible no se encoge porque su contenido no cabe.
- **[pista](../../../glosario/entradas/p/pista.md):** fila o columna de una rejilla.
- **[`auto-fit`](../../../glosario/entradas/a/auto-fit.md):** valor de repetición que crea tantas pistas como caben y colapsa las vacías.
- **[`clamp()`](../../../glosario/entradas/c/clamp.md):** función CSS que acota un valor entre un mínimo y un máximo alrededor de uno preferido.
- **[`ch`](../../../glosario/entradas/c/ch.md):** unidad relativa al ancho del carácter «0» de la fuente, útil para limitar la medida de una línea.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Auto-fit](../../../glosario/entradas/a/auto-fit.md) · [Ch](../../../glosario/entradas/c/ch.md) · [Clamp()](../../../glosario/entradas/c/clamp.md) · [Consulta de contenedor](../../../glosario/entradas/c/consulta-de-contenedor.md) · [Diseño intrínseco](../../../glosario/entradas/d/diseno-intrinseco.md) · [Flujo normal](../../../glosario/entradas/f/flujo-normal.md) · [Pista](../../../glosario/entradas/p/pista.md) · [Punto de corte](../../../glosario/entradas/p/punto-de-corte.md) · [Reflujo](../../../glosario/entradas/r/reflujo.md) · [Tamaño mínimo automático](../../../glosario/entradas/t/tamano-minimo-automatico.md).

---

[← SE-P19-C010 — SEO, metadatos y descubribilidad](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c010-seo-metadatos-y-descubribilidad/README.md) · [↑ Parte 19](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P19-C011.html) · [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md)
