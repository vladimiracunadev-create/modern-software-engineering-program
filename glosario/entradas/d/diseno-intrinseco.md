# Diseño intrínseco

[↑ Glosario](../../README.md) · [← Diseño desde consumidor](./diseno-desde-consumidor.md) · [Diseño pareado →](./diseno-pareado.md)

> **Tipo:** práctica o técnica · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Diseño que deja que el tamaño del contenido y las reglas de reparto determinen el ancho, sin una lista de anchos de pantalla.

Definición de trabajo de [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md).

## Por qué importa

En [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md), el tema «Puntos de corte frente a diseño intrínseco» importa porque elegir por pantalla o por contenido cambia dónde falla el diseño.

## Cómo funciona

Según [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md):

Un punto de corte es una consulta de medios (`@media (min-width: 768px)`) que cambia el diseño al cruzar un ancho de ventana. Funciona, pero decide por la pantalla y por unos números elegidos de antemano; entre dos puntos de corte, el diseño se estira o se encoge sin control. Un diseño **intrínseco** deja que el contenido (su tamaño mínimo y máximo) y las propiedades de reparto decidan, y usa los puntos de corte solo para cambios de estructura que el contenido no puede resolver solo (por ejemplo, mover una barra de navegación a un menú). Las unidades relativas y la función `clamp(mín, preferido, máx)` ayudan: `font-size: clamp(1rem, 0.9rem + 0.5vw, 1.25rem)` crece con la ventana, pero nunca baja de 16 píxeles ni sube de 20.

## Ejemplo

Caso medido en la sección «Puntos de corte frente a diseño intrínseco» de [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md):

Un punto de corte es una consulta de medios (`@media (min-width: 768px)`) que cambia el diseño al cruzar un ancho de ventana. Funciona, pero decide por la pantalla y por unos números elegidos de antemano; entre dos puntos de corte, el diseño se estira o se encoge sin control. Un diseño **intrínseco** deja que el contenido (su tamaño mínimo y máximo) y las propiedades de reparto decidan, y usa los puntos de corte solo para cambios de estructura que el contenido no puede resolver solo (por ejemplo, mover una barra de navegación a un menú).

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md)) son:

- **Desplazamiento horizontal en pantallas estrechas** — causa: ancho fijo o elemento con tamaño mínimo mayor que el hueco. Corrección: `max-width`, `min-width: 0` en elementos flexibles, ajuste de contenido largo.
- **Tarjetas gigantes justo antes de un corte** — causa: `1fr` o 100 % sin tope entre dos puntos de corte. Corrección: rango con `minmax(min, max)` o `max-width`.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Un diseño **intrínseco** deja que el contenido (su tamaño mínimo y máximo) y las propiedades de reparto decidan, y usa los puntos de corte solo para cambios de estructura que el contenido no puede resolver solo (por ejemplo, mover una barra de navegación a un menú). ([SE-P19-C011](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C001](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c001-plataforma-web-html-semantico-y-css/README.md), [SE-P19-C007](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c007-rendimiento-web-y-presupuestos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Regla](../r/regla.md), [Auto-fit](../a/auto-fit.md), [Ch](../c/ch.md), [Clamp()](../c/clamp.md), [Consulta de contenedor](../c/consulta-de-contenedor.md), [Flujo normal](../f/flujo-normal.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md) — [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md), Web, frontend y aplicaciones progresivas.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P14-C008](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c008-responsive-adaptativo-y-preferencias-del-usuario/README.md).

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

[↑ Glosario](../../README.md) · [← Diseño desde consumidor](./diseno-desde-consumidor.md) · [Diseño pareado →](./diseno-pareado.md)
