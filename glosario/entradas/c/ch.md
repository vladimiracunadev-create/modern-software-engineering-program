# Ch

[↑ Glosario](../../README.md) · [← Certificado](./certificado.md) · [Chaining →](./chaining.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Unidad relativa al ancho del carácter «0» de la fuente, útil para limitar la medida de una línea.

Definición de trabajo de [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md).

## Por qué importa

La clase donde se define, [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md), existe con este propósito: la clase existe para que dejes de diseñar una página para «los tres anchos de pantalla que conozco» y la diseñes para cualquier ancho, cualquier tamaño de texto y cualquier hueco donde se coloque un componente.

## Cómo funciona

Según [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md):

El criterio 1.4.10 de WCAG 2.2 pide que el contenido se presente sin desplazamiento en dos dimensiones a un ancho de 320 píxeles CSS (lo que equivale a una ventana de 1 280 con zoom al 400 %), salvo contenido que necesita un diseño bidimensional como tablas o mapas. Una página de ancho fijo no cumple; una página que fluye, sí. Al ampliar el zoom, el diseño debe comportarse igual que en una pantalla estrecha, de ahí que ambas pruebas sean la misma. La longitud de línea afecta a la lectura: WCAG recoge como recomendación que no supere unos 80 caracteres, y con ocho píxeles por carácter una columna de 600 píxeles ya pasa de 75. Un `max-width` en `ch` limita la medida sin importar el ancho de la ventana.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md):

La plataforma de entregas usa una rejilla `auto-fit` para el listado de tareas, `max-width: 65ch` para los párrafos de ayuda, `clamp()` para el tamaño del título y consultas de contenedor en el componente de «fechas próximas», que aparece en la columna principal y en la barra lateral. Solo conserva un punto de corte, el que sustituye el menú de navegación por un botón desplegable.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Líneas de más de 80 caracteres** — causa: columna de texto sin límite. Corrección: `max-width` en `ch`. ([SE-P19-C011](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Un `max-width` en `ch` limita la medida sin importar el ancho de la ventana. ([SE-P19-C011](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C001](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c001-plataforma-web-html-semantico-y-css/README.md), [SE-P19-C007](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c007-rendimiento-web-y-presupuestos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Medida](../m/medida.md), [Auto-fit](../a/auto-fit.md), [Clamp()](./clamp.md), [Consulta de contenedor](./consulta-de-contenedor.md), [Diseño intrínseco](../d/diseno-intrinseco.md), [Flujo normal](../f/flujo-normal.md).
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

[↑ Glosario](../../README.md) · [← Certificado](./certificado.md) · [Chaining →](./chaining.md)
