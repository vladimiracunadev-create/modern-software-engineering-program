# Prueba de pares

[↑ Glosario](../../README.md) · [← Prueba de integración](./prueba-de-integracion.md) · [Prueba de pico →](./prueba-de-pico.md)

> **Tipo:** práctica o técnica · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Conjunto de casos en que cada par de valores de dos factores aparece al menos una vez.

Definición de trabajo de [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md).

## Por qué importa

La clase donde se define, [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md), existe con este propósito: la clase existe para que decidas con números si una interfaz debe partirse en piezas que construyen y despliegan equipos distintos, y con qué técnica.

## Cómo funciona

Según [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md):

La tienda decide: la cabecera y el carrito son elementos personalizados con Shadow DOM y variables CSS (`--color-marca`, `--radio`) como único canal de personalización; el catálogo, la búsqueda y el perfil los entrega un contenedor que carga módulos de tres compilaciones y comparte el marco como singleton con una versión mayor fija; la ayuda, de menor criticidad, va en una región con límite de error y un plazo de 800 ms con un marcador que enlaza a la página de ayuda. Cada equipo publica su contrato (atributos, eventos, variables) y una prueba de pares verifica en cada lanzamiento las combinaciones de la versión nueva con las vivas de los demás. Compara esta decisión con la de un monolito modular para un equipo de ocho personas y argumenta cuál elegirías.

## Ejemplo

Ejemplo de [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md) (sección «Ejemplo profesional»):

La tienda decide: la cabecera y el carrito son elementos personalizados con Shadow DOM y variables CSS (`--color-marca`, `--radio`) como único canal de personalización; el catálogo, la búsqueda y el perfil los entrega un contenedor que carga módulos de tres compilaciones y comparte el marco como singleton con una versión mayor fija; la ayuda, de menor criticidad, va en una región con límite de error y un plazo de 800 ms con un marcador que enlaza a la página de ayuda. Cada equipo publica su contrato (atributos, eventos, variables) y una prueba de pares verifica en cada lanzamiento las combinaciones de la versión nueva con las vivas de los demás.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Un despliegue rompe una pieza ajena** — causa: versión compartida incompatible. Corrección: contratos versionados y pruebas de pares. ([SE-P19-C014](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md))

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md)) son: Las definiciones son operativas para esta clase. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutó un modelo con datos sintéticos en Windows y Ubuntu (WSL2) con recuentos idénticos. No se midió Module Federation, ningún navegador ni ningún producto, y el comportamiento de Shadow DOM descrito proviene de la documentación, no de una ejecución para esta clase. La clase siguiente, `SE-P19-C015`, compone un flujo web con piezas que pueden fallar y exige comprobar el aislamiento y la degradación que aquí se midieron.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C004](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c004-estado-componentes-y-gestion-de-datos/README.md), [SE-P19-C008](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c008-seguridad-del-navegador-y-politicas-de-contenido/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Al menos una vez](../a/al-menos-una-vez.md), [Conjunto](../c/conjunto.md), [Valor](../v/valor.md), [Dependencia compartida](../d/dependencia-compartida.md), [Elemento personalizado](../e/elemento-personalizado.md), [Límite de error](../l/limite-de-error.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md) — [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md), Web, frontend y aplicaciones progresivas.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P24-C010](../../../classes/part-24-software-especializado-y-dominios/se-p24-c010-low-code-no-code-y-automatizacion-visual/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [MDN: Web Components](https://developer.mozilla.org/en-US/docs/Web/API/Web_components) — elementos personalizados, Shadow DOM y plantillas; autoridad: Mozilla (documentación técnica).
- [MDN: Using shadow DOM](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM) — encapsulación de estilos y marcado y lo que atraviesa el límite; autoridad: Mozilla.
- [HTML Standard: custom elements](https://html.spec.whatwg.org/multipage/custom-elements.html) — registro, ciclo de vida y elementos asociados a formularios; autoridad: WHATWG.
- [Micro Frontends (Martin Fowler)](https://martinfowler.com/articles/micro-frontends.html) — formas de composición y costos de coordinación; autoridad: artículo técnico, no norma.
- [micro-frontends.org](https://micro-frontends.org/) — enfoque de equipos verticales e integración; autoridad: sitio de divulgación técnica, no norma.

---

[↑ Glosario](../../README.md) · [← Prueba de integración](./prueba-de-integracion.md) · [Prueba de pico →](./prueba-de-pico.md)
