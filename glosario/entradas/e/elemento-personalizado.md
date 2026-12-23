# Elemento personalizado

[↑ Glosario](../../README.md) · [← Ejercicio previo al fallo](./ejercicio-previo-al-fallo.md) · [Elemento propio →](./elemento-propio.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Etiqueta nueva registrada en el navegador y asociada a una clase con ciclo de vida.

Definición de trabajo de [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md).

## Por qué importa

En [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md), el tema «Elementos personalizados y Shadow DOM» importa porque aíslan estilos y marcado, pero no todo

## Cómo funciona

Según [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md):

Un **elemento personalizado** es una etiqueta nueva (`<carrito-resumen>`) registrada con un nombre que contiene un guion y asociada a una clase JavaScript. El navegador llama a esa clase cuando el elemento se crea, se inserta, se quita o cambia un atributo, y por eso funciona con cualquier marco o sin ninguno. El HTML Standard define este registro y su ciclo de vida, y también los elementos personalizados asociados a formularios, que participan en el envío y la validación como un campo nativo. La decisión de diseño es qué parte es atributo (datos simples, observables por el navegador), qué parte es propiedad (objetos) y qué parte es evento (lo que el elemento comunica hacia fuera).

Según [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md):

La tienda decide: la cabecera y el carrito son elementos personalizados con Shadow DOM y variables CSS (`--color-marca`, `--radio`) como único canal de personalización; el catálogo, la búsqueda y el perfil los entrega un contenedor que carga módulos de tres compilaciones y comparte el marco como singleton con una versión mayor fija; la ayuda, de menor criticidad, va en una región con límite de error y un plazo de 800 ms con un marcador que enlaza a la página de ayuda. Cada equipo publica su contrato (atributos, eventos, variables) y una prueba de pares verifica en cada lanzamiento las combinaciones de la versión nueva con las vivas de los demás. Compara esta decisión con la de un monolito modular para un equipo de ocho personas y argumenta cuál elegirías.

## Ejemplo

Ejemplo de [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md) (sección «Ejemplo profesional»):

La tienda decide: la cabecera y el carrito son elementos personalizados con Shadow DOM y variables CSS (`--color-marca`, `--radio`) como único canal de personalización; el catálogo, la búsqueda y el perfil los entrega un contenedor que carga módulos de tres compilaciones y comparte el marco como singleton con una versión mayor fija; la ayuda, de menor criticidad, va en una región con límite de error y un plazo de 800 ms con un marcador que enlaza a la página de ayuda. Cada equipo publica su contrato (atributos, eventos, variables) y una prueba de pares verifica en cada lanzamiento las combinaciones de la versión nueva con las vivas de los demás.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md)) son:

- **El estilo de un equipo cambia la pieza de otro** — causa: nombres de clase globales repetidos. Corrección: prefijo, hash o Shadow DOM.
- **La página pesa tres veces más tras partirla** — causa: cada pieza empaqueta sus dependencias. Corrección: compartir como singleton con una versión acordada.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md)) son: Las definiciones son operativas para esta clase. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutó un modelo con datos sintéticos en Windows y Ubuntu (WSL2) con recuentos idénticos. No se midió Module Federation, ningún navegador ni ningún producto, y el comportamiento de Shadow DOM descrito proviene de la documentación, no de una ejecución para esta clase. La clase siguiente, `SE-P19-C015`, compone un flujo web con piezas que pueden fallar y exige comprobar el aislamiento y la degradación que aquí se midieron.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C004](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c004-estado-componentes-y-gestion-de-datos/README.md), [SE-P19-C008](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c008-seguridad-del-navegador-y-politicas-de-contenido/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Ciclo de vida](../c/ciclo-de-vida.md), [Ciclo](../c/ciclo.md), [Etiqueta](./etiqueta.md), [Dependencia compartida](../d/dependencia-compartida.md), [Límite de error](../l/limite-de-error.md), [Marcador de sustitución](../m/marcador-de-sustitucion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md) — [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md), Web, frontend y aplicaciones progresivas.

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

[↑ Glosario](../../README.md) · [← Ejercicio previo al fallo](./ejercicio-previo-al-fallo.md) · [Elemento propio →](./elemento-propio.md)
