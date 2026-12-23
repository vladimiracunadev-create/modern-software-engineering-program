# Clamp()

[↑ Glosario](../../README.md) · [← Cita de proximidad](./cita-de-proximidad.md) · [Clarificación →](./clarificacion.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Función CSS que acota un valor entre un mínimo y un máximo alrededor de uno preferido.

Definición de trabajo de [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md).

## Por qué importa

La clase donde se define, [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md), existe con este propósito: la clase existe para que dejes de diseñar una página para «los tres anchos de pantalla que conozco» y la diseñes para cualquier ancho, cualquier tamaño de texto y cualquier hueco donde se coloque un componente.

## Cómo funciona

Según [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md):

Un punto de corte es una consulta de medios (`@media (min-width: 768px)`) que cambia el diseño al cruzar un ancho de ventana. Funciona, pero decide por la pantalla y por unos números elegidos de antemano; entre dos puntos de corte, el diseño se estira o se encoge sin control. Un diseño **intrínseco** deja que el contenido (su tamaño mínimo y máximo) y las propiedades de reparto decidan, y usa los puntos de corte solo para cambios de estructura que el contenido no puede resolver solo (por ejemplo, mover una barra de navegación a un menú). Las unidades relativas y la función `clamp(mín, preferido, máx)` ayudan: `font-size: clamp(1rem, 0.9rem + 0.5vw, 1.25rem)` crece con la ventana, pero nunca baja de 16 píxeles ni sube de 20.

Según [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md):

La plataforma de entregas usa una rejilla `auto-fit` para el listado de tareas, `max-width: 65ch` para los párrafos de ayuda, `clamp()` para el tamaño del título y consultas de contenedor en el componente de «fechas próximas», que aparece en la columna principal y en la barra lateral. Solo conserva un punto de corte, el que sustituye el menú de navegación por un botón desplegable. Antes de publicar cada cambio de interfaz se prueban tres cosas: la página a 320 píxeles, la página con el zoom del navegador al 400 % y un recorrido de anchos de 280 a 2 560 con un script que anota dónde hay desplazamiento horizontal.

## Ejemplo

Ejemplo de [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md) (sección «Ejemplo profesional»):

La plataforma de entregas usa una rejilla `auto-fit` para el listado de tareas, `max-width: 65ch` para los párrafos de ayuda, `clamp()` para el tamaño del título y consultas de contenedor en el componente de «fechas próximas», que aparece en la columna principal y en la barra lateral. Solo conserva un punto de corte, el que sustituye el menú de navegación por un botón desplegable. Antes de publicar cada cambio de interfaz se prueban tres cosas: la página a 320 píxeles, la página con el zoom del navegador al 400 % y un recorrido de anchos de 280 a 2 560 con un script que anota dónde hay desplazamiento horizontal.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Texto que no crece al ampliarlo** — causa: tamaños en píxeles. Corrección: unidades `rem` y `clamp()`. ([SE-P19-C011](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md))

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con las especificaciones enlazadas al final. Se ejecutó un modelo aritmético con 286 anchos, tres diseños y 805 combinaciones de ancho y hueco, con recuentos idénticos en Windows y Ubuntu (WSL2). No se midió ninguna página ni ningún navegador, y los umbrales (260 y 480 píxeles, 75 caracteres, 400 píxeles) son supuestos del autor.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C001](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c001-plataforma-web-html-semantico-y-css/README.md), [SE-P19-C007](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c007-rendimiento-web-y-presupuestos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Función](../f/funcion.md), [Valor](../v/valor.md), [Auto-fit](../a/auto-fit.md), [Ch](./ch.md), [Consulta de contenedor](./consulta-de-contenedor.md), [Diseño intrínseco](../d/diseno-intrinseco.md).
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

[↑ Glosario](../../README.md) · [← Cita de proximidad](./cita-de-proximidad.md) · [Clarificación →](./clarificacion.md)
