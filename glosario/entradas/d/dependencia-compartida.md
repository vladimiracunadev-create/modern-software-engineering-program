# Dependencia compartida

[↑ Glosario](../../README.md) · [← Dependencia circular](./dependencia-circular.md) · [Dependencia del orden →](./dependencia-del-orden.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Biblioteca que varias piezas usan desde una sola copia.

Definición de trabajo de [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md).

## Por qué importa

En [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md), el tema «Dependencias compartidas y versiones» importa porque compartir ahorra bytes y exige acuerdos

## Cómo funciona

Según [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md):

Se estimó, con dependencias de 45 (marco), 12 (enrutador), 80 (biblioteca de interfaz), 25 (fechas) y 30 KB (utilidades) comprimidos y 60 KB propios por equipo, la primera carga de una página con seis piezas. Un **monolito** en un solo paquete y una **federación con dependencias compartidas (singleton)** pesan **552 KB**; una **federación sin compartir** y **un iframe por equipo** pesan **1 512 KB**.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md):

La tienda decide: la cabecera y el carrito son elementos personalizados con Shadow DOM y variables CSS (`--color-marca`, `--radio`) como único canal de personalización; el catálogo, la búsqueda y el perfil los entrega un contenedor que carga módulos de tres compilaciones y comparte el marco como singleton con una versión mayor fija; la ayuda, de menor criticidad, va en una región con límite de error y un plazo de 800 ms con un marcador que enlaza a la página de ayuda.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md)) son:

- **El estilo de un equipo cambia la pieza de otro** — causa: nombres de clase globales repetidos. Corrección: prefijo, hash o Shadow DOM.
- **La página pesa tres veces más tras partirla** — causa: cada pieza empaqueta sus dependencias. Corrección: compartir como singleton con una versión acordada.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Un **monolito** en un solo paquete y una **federación con dependencias compartidas (singleton)** pesan **552 KB**; una **federación sin compartir** y **un iframe por equipo** pesan **1 512 KB**. ([SE-P19-C014](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C004](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c004-estado-componentes-y-gestion-de-datos/README.md), [SE-P19-C008](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c008-seguridad-del-navegador-y-politicas-de-contenido/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Biblioteca](../b/biblioteca.md), [Elemento personalizado](../e/elemento-personalizado.md), [Límite de error](../l/limite-de-error.md), [Marcador de sustitución](../m/marcador-de-sustitucion.md), [Microfrontend](../m/microfrontend.md), [Prueba de pares](../p/prueba-de-pares.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P19-C014 — Web Components, microfrontends y límites](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c014-web-components-microfrontends-y-limites/README.md) — [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md), Web, frontend y aplicaciones progresivas.

**También se usa en** (3 clases más lo mencionan; las que más):

[SE-P03-C008](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c008-proxies-balanceadores-gateways-y-cdn/README.md), [SE-P16-C009](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c009-licencias-de-software-y-obligaciones-basicas/README.md), [SE-P27-C001](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c001-drivers-restricciones-y-atributos-de-arquitectura/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Module Federation](https://module-federation.io/) — carga de módulos de otras compilaciones y dependencias compartidas; autoridad: proyecto Module Federation.
- [MDN: Web Components](https://developer.mozilla.org/en-US/docs/Web/API/Web_components) — elementos personalizados, Shadow DOM y plantillas; autoridad: Mozilla (documentación técnica).
- [MDN: Using shadow DOM](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM) — encapsulación de estilos y marcado y lo que atraviesa el límite; autoridad: Mozilla.
- [HTML Standard: custom elements](https://html.spec.whatwg.org/multipage/custom-elements.html) — registro, ciclo de vida y elementos asociados a formularios; autoridad: WHATWG.
- [Micro Frontends (Martin Fowler)](https://martinfowler.com/articles/micro-frontends.html) — formas de composición y costos de coordinación; autoridad: artículo técnico, no norma.

---

[↑ Glosario](../../README.md) · [← Dependencia circular](./dependencia-circular.md) · [Dependencia del orden →](./dependencia-del-orden.md)
