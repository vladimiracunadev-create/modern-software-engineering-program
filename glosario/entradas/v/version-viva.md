# Versión viva

[↑ Glosario](../../README.md) · [← Versión optimista](./version-optimista.md) · [Versionado →](./versionado.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Versión de una pieza que sigue sirviéndose a usuarios en un momento dado.

Definición de trabajo de [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md).

## Por qué importa

La clase donde se define, [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md), existe con este propósito: la clase existe para que decidas con números si una interfaz debe partirse en piezas que construyen y despliegan equipos distintos, y con qué técnica.

## Cómo funciona

Según [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md):

Si cada pieza empaqueta su marco, la página lo descarga seis veces; si las piezas lo comparten, se descarga una, pero todas deben aceptar **la misma versión** (o una compatible) y quien actualice el marco primero puede romper al resto. Esa elección convierte un problema de bytes en un problema de **versiones vivas a la vez**: como cada equipo despliega por su cuenta, en producción conviven la versión nueva de una pieza con la antigua de otra durante horas o días. El número de combinaciones posibles crece como las versiones elevadas al número de equipos.

Según [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md):

Traslada el modelo a otra pantalla de otro dominio ficticio (por ejemplo, un panel de reservas con cuatro equipos): cambia los tamaños, las versiones vivas y las tasas de fallo, y conserva el procedimiento. La transferencia está lograda cuando explicas qué parte de la conclusión depende de tus supuestos y qué es un principio general de composición.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md):

La tienda decide: la cabecera y el carrito son elementos personalizados con Shadow DOM y variables CSS (`--color-marca`, `--radio`) como único canal de personalización; el catálogo, la búsqueda y el perfil los entrega un contenedor que carga módulos de tres compilaciones y comparte el marco como singleton con una versión mayor fija; la ayuda, de menor criticidad, va en una región con límite de error y un plazo de 800 ms con un marcador que enlaza a la página de ayuda.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md)) son:

- **El estilo de un equipo cambia la pieza de otro** — causa: nombres de clase globales repetidos. Corrección: prefijo, hash o Shadow DOM.
- **La página pesa tres veces más tras partirla** — causa: cada pieza empaqueta sus dependencias. Corrección: compartir como singleton con una versión acordada.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- **Dónde deja de valer:** los defectos que exigen tres o más piezas a la vez quedan sin cubrir; el voraz no garantiza el mínimo de casos (el número es del algoritmo y la muestra usados); y las tres versiones vivas son un supuesto. ([SE-P19-C014](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C004](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c004-estado-componentes-y-gestion-de-datos/README.md), [SE-P19-C008](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c008-seguridad-del-navegador-y-politicas-de-contenido/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Versión](./version.md), [Dependencia compartida](../d/dependencia-compartida.md), [Elemento personalizado](../e/elemento-personalizado.md), [Límite de error](../l/limite-de-error.md), [Marcador de sustitución](../m/marcador-de-sustitucion.md), [Microfrontend](../m/microfrontend.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md) — [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md), Web, frontend y aplicaciones progresivas.

**También se usa en** (3 clases más lo mencionan; las que más):

[SE-P20-C013](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-versionado-y-retiro-de-apis/README.md), [SE-P16-C005](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c005-trunk-based-gitflow-y-estrategias-hibridas/README.md), [SE-P07-C009](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c009-indices-probabilisticas-y-estructuras-persistentes/README.md).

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

[↑ Glosario](../../README.md) · [← Versión optimista](./version-optimista.md) · [Versionado →](./versionado.md)
