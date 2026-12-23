# Auto-fit

[↑ Glosario](../../README.md) · [← Auto-actualización](./auto-actualizacion.md) · [Autocompletado →](./autocompletado.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Valor de repetición que crea tantas pistas como caben y colapsa las vacías.

Definición de trabajo de [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md).

## Por qué importa

La clase donde se define, [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md), existe con este propósito: la clase existe para que dejes de diseñar una página para «los tres anchos de pantalla que conozco» y la diseñes para cualquier ancho, cualquier tamaño de texto y cualquier hueco donde se coloque un componente.

## Cómo funciona

Según [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md):

La rejilla define **pistas** en dos dimensiones. La declaración `grid-template-columns: repeat(auto-fit, minmax(260px, 1fr))` significa: «tantas columnas como quepan con al menos 260 píxeles cada una, y que repartan el espacio que sobre». El número de columnas es `floor((ancho + hueco) / (260 + hueco))`: con 16 píxeles de hueco, cabe una columna hasta 535 píxeles de contenedor, dos desde 536, tres desde 812 y cuatro desde 1 088. El navegador recalcula esto en cada ancho, sin consultas ni puntos de corte. La contrapartida está en los bordes: justo antes de pasar a la columna siguiente, las tarjetas son lo más anchas que pueden ser (casi el doble de su mínimo con dos columnas) y, con **una sola** columna, el `1fr` la estira hasta llenar el contenedor.

Según [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md):

La plataforma de entregas usa una rejilla `auto-fit` para el listado de tareas, `max-width: 65ch` para los párrafos de ayuda, `clamp()` para el tamaño del título y consultas de contenedor en el componente de «fechas próximas», que aparece en la columna principal y en la barra lateral. Solo conserva un punto de corte, el que sustituye el menú de navegación por un botón desplegable. Antes de publicar cada cambio de interfaz se prueban tres cosas: la página a 320 píxeles, la página con el zoom del navegador al 400 % y un recorrido de anchos de 280 a 2 560 con un script que anota dónde hay desplazamiento horizontal.

## Ejemplo

Ejemplo de [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md) (sección «Ejemplo mínimo»):

Calcula cuántas columnas da una rejilla `auto-fit` con mínimo de 260 píxeles y hueco de 16 en tres anchos de contenedor. Antes de ejecutar, predice el resultado.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md)) son:

- **Desplazamiento horizontal en pantallas estrechas** — causa: ancho fijo o elemento con tamaño mínimo mayor que el hueco. Corrección: `max-width`, `min-width: 0` en elementos flexibles, ajuste de contenido largo.
- **Tarjetas gigantes justo antes de un corte** — causa: `1fr` o 100 % sin tope entre dos puntos de corte. Corrección: rango con `minmax(min, max)` o `max-width`.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- **puntos de corte** en 768 y 1 200 píxeles con una, dos o tres columnas cuyas tarjetas se estiran sin tope; y una **rejilla intrínseca** `auto-fit` con mínimo de 260 píxeles y una página de ancho máximo de 1 280. ([SE-P19-C011](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C001](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c001-plataforma-web-html-semantico-y-css/README.md), [SE-P19-C007](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c007-rendimiento-web-y-presupuestos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Pista](../p/pista.md), [Repetición](../r/repeticion.md), [Valor](../v/valor.md), [Ch](../c/ch.md), [Clamp()](../c/clamp.md), [Consulta de contenedor](../c/consulta-de-contenedor.md).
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

[↑ Glosario](../../README.md) · [← Auto-actualización](./auto-actualizacion.md) · [Autocompletado →](./autocompletado.md)
