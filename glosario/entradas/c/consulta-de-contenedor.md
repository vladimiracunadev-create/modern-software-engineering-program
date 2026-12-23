# Consulta de contenedor

[↑ Glosario](../../README.md) · [← Constructor de datos](./constructor-de-datos.md) · [Consulta parametrizada →](./consulta-parametrizada.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Regla de estilo que depende del tamaño del elemento contenedor y no de la ventana.

Definición de trabajo de [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md).

## Por qué importa

En [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md), el tema «Consultas de contenedor» importa porque un componente reutilizado debe decidir por su hueco.

## Cómo funciona

Según [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md):

Un componente se reutiliza en lugares con tamaños muy distintos: la columna principal, una de dos columnas, una barra lateral. Una consulta de ventana no sabe nada de eso; una consulta de contenedor (`container-type: inline-size` en el padre y `@container (max-width: 400px)` en el componente) sí. Esto desacopla el componente de la página: el mismo código elige la variante compacta en 300 píxeles y la amplia en 700, en cualquier pantalla. Su límite es que el contenedor debe declararse como tal y que el soporte depende del navegador: se verifica antes de depender de él.

Según [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md):

La plataforma de entregas usa una rejilla `auto-fit` para el listado de tareas, `max-width: 65ch` para los párrafos de ayuda, `clamp()` para el tamaño del título y consultas de contenedor en el componente de «fechas próximas», que aparece en la columna principal y en la barra lateral. Solo conserva un punto de corte, el que sustituye el menú de navegación por un botón desplegable. Antes de publicar cada cambio de interfaz se prueban tres cosas: la página a 320 píxeles, la página con el zoom del navegador al 400 % y un recorrido de anchos de 280 a 2 560 con un script que anota dónde hay desplazamiento horizontal.

## Ejemplo

Ejemplo de [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md) (sección «Ejemplo profesional»):

La plataforma de entregas usa una rejilla `auto-fit` para el listado de tareas, `max-width: 65ch` para los párrafos de ayuda, `clamp()` para el tamaño del título y consultas de contenedor en el componente de «fechas próximas», que aparece en la columna principal y en la barra lateral. Solo conserva un punto de corte, el que sustituye el menú de navegación por un botón desplegable. Antes de publicar cada cambio de interfaz se prueban tres cosas: la página a 320 píxeles, la página con el zoom del navegador al 400 % y un recorrido de anchos de 280 a 2 560 con un script que anota dónde hay desplazamiento horizontal.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Componente mal elegido en una barra lateral** — causa: consulta de ventana para una decisión de componente. Corrección: consulta de contenedor. ([SE-P19-C011](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Una consulta de ventana no sabe nada de eso; una consulta de contenedor (`container-type: inline-size` en el padre y `@container (max-width: 400px)` en el componente) sí. ([SE-P19-C011](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C001](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c001-plataforma-web-html-semantico-y-css/README.md), [SE-P19-C007](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c007-rendimiento-web-y-presupuestos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Contenedor](./contenedor.md), [Regla](../r/regla.md), [Ventana](../v/ventana.md), [Auto-fit](../a/auto-fit.md), [Ch](./ch.md), [Clamp()](./clamp.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md) — [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md), Web, frontend y aplicaciones progresivas.

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «Consultas de contenedor».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [CSS Containment Module Level 3](https://www.w3.org/TR/css-contain-3/) — contención y consultas de contenedor; autoridad: W3C.
- [Container queries (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries) — uso y compatibilidad de las consultas de contenedor; autoridad: documentación de Mozilla.
- [CSS Flexible Box Layout Module Level 1](https://www.w3.org/TR/css-flexbox-1/) — reparto del espacio en un contenedor flexible; autoridad: W3C.
- [CSS Grid Layout Module Level 1](https://www.w3.org/TR/css-grid-1/) — pistas, `minmax()` y repetición automática; autoridad: W3C.
- [CSS Grid Layout (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_grid_layout) — guía de uso y compatibilidad; autoridad: documentación de Mozilla.

---

[↑ Glosario](../../README.md) · [← Constructor de datos](./constructor-de-datos.md) · [Consulta parametrizada →](./consulta-parametrizada.md)
