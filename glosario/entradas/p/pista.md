# Pista

[↑ Glosario](../../README.md) · [← Pirámide de pruebas](./piramide-de-pruebas.md) · [Pivote →](./pivote.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Fila o columna de una rejilla.

Definición de trabajo de [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md).

## Por qué importa

La clase donde se define, [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md), existe con este propósito: la clase existe para que dejes de diseñar una página para «los tres anchos de pantalla que conozco» y la diseñes para cualquier ancho, cualquier tamaño de texto y cualquier hueco donde se coloque un componente.

## Cómo funciona

Según [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md):

La rejilla define **pistas** en dos dimensiones. La declaración `grid-template-columns: repeat(auto-fit, minmax(260px, 1fr))` significa: «tantas columnas como quepan con al menos 260 píxeles cada una, y que repartan el espacio que sobre». El número de columnas es `floor((ancho + hueco) / (260 + hueco))`: con 16 píxeles de hueco, cabe una columna hasta 535 píxeles de contenedor, dos desde 536, tres desde 812 y cuatro desde 1 088. El navegador recalcula esto en cada ancho, sin consultas ni puntos de corte. La contrapartida está en los bordes: justo antes de pasar a la columna siguiente, las tarjetas son lo más anchas que pueden ser (casi el doble de su mínimo con dos columnas) y, con **una sola** columna, el `1fr` la estira hasta llenar el contenedor.

## Ejemplo

Caso medido en la sección «Rejilla: pistas, `minmax()` y `auto-fit`» de [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md):

La rejilla define **pistas** en dos dimensiones. La declaración `grid-template-columns: repeat(auto-fit, minmax(260px, 1fr))` significa: «tantas columnas como quepan con al menos 260 píxeles cada una, y que repartan el espacio que sobre». El número de columnas es `floor((ancho + hueco) / (260 + hueco))`: con 16 píxeles de hueco, cabe una columna hasta 535 píxeles de contenedor, dos desde 536, tres desde 812 y cuatro desde 1 088. El navegador recalcula esto en cada ancho, sin consultas ni puntos de corte.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md)) son:

- **Desplazamiento horizontal en pantallas estrechas** — causa: ancho fijo o elemento con tamaño mínimo mayor que el hueco. Corrección: `max-width`, `min-width: 0` en elementos flexibles, ajuste de contenido largo.
- **Tarjetas gigantes justo antes de un corte** — causa: `1fr` o 100 % sin tope entre dos puntos de corte. Corrección: rango con `minmax(min, max)` o `max-width`.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con las especificaciones enlazadas al final. Se ejecutó un modelo aritmético con 286 anchos, tres diseños y 805 combinaciones de ancho y hueco, con recuentos idénticos en Windows y Ubuntu (WSL2). No se midió ninguna página ni ningún navegador, y los umbrales (260 y 480 píxeles, 75 caracteres, 400 píxeles) son supuestos del autor.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C001](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c001-plataforma-web-html-semantico-y-css/README.md), [SE-P19-C007](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c007-rendimiento-web-y-presupuestos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Auto-fit](../a/auto-fit.md), [Ch](../c/ch.md), [Clamp()](../c/clamp.md), [Consulta de contenedor](../c/consulta-de-contenedor.md), [Diseño intrínseco](../d/diseno-intrinseco.md), [Flujo normal](../f/flujo-normal.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P19-C011 — Layout moderno y diseño adaptable](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md) — [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md), Web, frontend y aplicaciones progresivas.

**También se usa en** (25 clases más lo mencionan; las que más):

[SE-P19-C007](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c007-rendimiento-web-y-presupuestos/README.md), [SE-P03-C012](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c012-proyecto-servicio-observable-y-tolerante-a-fallos-de-red/README.md), [SE-P31-C007](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c007-webhooks-polling-y-suscripciones/README.md), [SE-P32-C009](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c009-replicacion-sharding-y-balanceo/README.md), [SE-P32-C010](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c010-caos-controlado-y-pruebas-de-distribucion/README.md), [SE-P48-C005](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c005-loops-de-agentes-y-criterios-de-parada/README.md), [SE-P02-C009](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c009-logs-del-sistema-y-diagnostico-de-fallos/README.md), [SE-P03-C006](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c006-http-semantica-cache-y-negociacion/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [CSS Grid Layout Module Level 1](https://www.w3.org/TR/css-grid-1/) — pistas, `minmax()` y repetición automática; autoridad: W3C.
- [CSS Flexible Box Layout Module Level 1](https://www.w3.org/TR/css-flexbox-1/) — reparto del espacio en un contenedor flexible; autoridad: W3C.
- [CSS Grid Layout (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_grid_layout) — guía de uso y compatibilidad; autoridad: documentación de Mozilla.
- [CSS Containment Module Level 3](https://www.w3.org/TR/css-contain-3/) — contención y consultas de contenedor; autoridad: W3C.
- [Container queries (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries) — uso y compatibilidad de las consultas de contenedor; autoridad: documentación de Mozilla.

---

[↑ Glosario](../../README.md) · [← Pirámide de pruebas](./piramide-de-pruebas.md) · [Pivote →](./pivote.md)
