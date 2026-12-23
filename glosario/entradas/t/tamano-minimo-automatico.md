# Tamaño mínimo automático

[↑ Glosario](../../README.md) · [← Tamaño del mercado](./tamano-del-mercado.md) · [Tamaño y potencia →](./tamano-y-potencia.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Ancho por debajo del cual un elemento flexible no se encoge porque su contenido no cabe.

Definición de trabajo de [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md).

## Por qué importa

La clase donde se define, [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md), existe con este propósito: la clase existe para que dejes de diseñar una página para «los tres anchos de pantalla que conozco» y la diseñes para cualquier ancho, cualquier tamaño de texto y cualquier hueco donde se coloque un componente.

## Cómo funciona

Según [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md):

Un contenedor flexible (`display: flex`) coloca a sus hijos en una fila o una columna. Si sobra espacio, `flex-grow` decide cómo se reparte en proporción; si falta, `flex-shrink` decide cómo se reduce cada hijo, en proporción a su tamaño base. Con tres hijos de base 300 píxeles en un contenedor de 750 y `flex-shrink: 1`, cada uno cede 50 y mide 250, siempre que no tenga un `min-width` mayor: el **tamaño mínimo automático** de un elemento flexible es su contenido más ancho, y por eso una palabra o una imagen larga puede impedir que se encoja y provocar desbordamiento. Flexbox es la herramienta para barras, grupos de botones y alineación en una línea; cuando la pieza necesita controlar filas **y** columnas, es la rejilla la que encaja.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md):

La plataforma de entregas usa una rejilla `auto-fit` para el listado de tareas, `max-width: 65ch` para los párrafos de ayuda, `clamp()` para el tamaño del título y consultas de contenedor en el componente de «fechas próximas», que aparece en la columna principal y en la barra lateral. Solo conserva un punto de corte, el que sustituye el menú de navegación por un botón desplegable.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md)) son:

- **Desplazamiento horizontal en pantallas estrechas** — causa: ancho fijo o elemento con tamaño mínimo mayor que el hueco. Corrección: `max-width`, `min-width: 0` en elementos flexibles, ajuste de contenido largo.
- **Tarjetas gigantes justo antes de un corte** — causa: `1fr` o 100 % sin tope entre dos puntos de corte. Corrección: rango con `minmax(min, max)` o `max-width`.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Con tres hijos de base 300 píxeles en un contenedor de 750 y `flex-shrink: 1`, cada uno cede 50 y mide 250, siempre que no tenga un `min-width` mayor: el **tamaño mínimo automático** de un elemento flexible es su contenido más ancho, y por eso una palabra o una imagen larga puede impedir que se encoja y provocar desbordamiento. ([SE-P19-C011](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C001](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c001-plataforma-web-html-semantico-y-css/README.md), [SE-P19-C007](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c007-rendimiento-web-y-presupuestos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Auto-fit](../a/auto-fit.md), [Ch](../c/ch.md), [Clamp()](../c/clamp.md), [Consulta de contenedor](../c/consulta-de-contenedor.md), [Diseño intrínseco](../d/diseno-intrinseco.md), [Flujo normal](../f/flujo-normal.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md) — [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md), Web, frontend y aplicaciones progresivas.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [CSS Flexible Box Layout Module Level 1](https://www.w3.org/TR/css-flexbox-1/) — reparto del espacio en un contenedor flexible; autoridad: W3C.
- [CSS Grid Layout Module Level 1](https://www.w3.org/TR/css-grid-1/) — pistas, `minmax()` y repetición automática; autoridad: W3C.
- [CSS Grid Layout (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_grid_layout) — guía de uso y compatibilidad; autoridad: documentación de Mozilla.
- [CSS Containment Module Level 3](https://www.w3.org/TR/css-contain-3/) — contención y consultas de contenedor; autoridad: W3C.
- [Container queries (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries) — uso y compatibilidad de las consultas de contenedor; autoridad: documentación de Mozilla.

---

[↑ Glosario](../../README.md) · [← Tamaño del mercado](./tamano-del-mercado.md) · [Tamaño y potencia →](./tamano-y-potencia.md)
