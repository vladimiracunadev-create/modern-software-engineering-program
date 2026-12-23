# Enlace profundo

[↑ Glosario](../../README.md) · [← Enlace frente a evidencia](./enlace-frente-a-evidencia.md) · [Enlace roto →](./enlace-roto.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

URL que lleva directamente a una vista interior de la aplicación, no a su portada.

Definición de trabajo de [SE-P19-C006 — Navegación, routing y URLs durables](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c006-navegacion-routing-y-urls-durables/README.md).

## Por qué importa

La clase donde se define, [SE-P19-C006 — Navegación, routing y URLs durables](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c006-navegacion-routing-y-urls-durables/README.md), existe con este propósito: la clase existe para que trates la URL como una interfaz pública y duradera: lo que otras personas, otros sistemas y tú mismo guardan, comparten y enlazan.

## Cómo funciona

[SE-P19-C006 — Navegación, routing y URLs durables](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c006-navegacion-routing-y-urls-durables/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: Las definiciones son operativas para esta clase y deben contrastarse con las especificaciones enlazadas al final.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P19-C006 — Navegación, routing y URLs durables](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c006-navegacion-routing-y-urls-durables/README.md):

La plataforma publica una tabla de URLs: `/entregas/:id` identifica una entrega, `/entregas?estado=tarde&curso=3&pagina=2` describe una vista de la lista, y los parámetros de la vista se leen con un esquema de tipos que ignora lo desconocido. Las rutas se declaran ordenadas por especificidad y una prueba comprueba que cada URL de una lista de ejemplos se resuelve a la vista esperada en cualquier orden de declaración.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P19-C006 — Navegación, routing y URLs durables](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c006-navegacion-routing-y-urls-durables/README.md)) son:

- **Los filtros se pierden al compartir el enlace** — causa: el estado vive solo en memoria. Corrección: llevar a la consulta lo que repite la vista.
- **La misma página cuenta como dos en las métricas** — causa: variantes de la URL sin normalizar (barra final, mayúsculas, utm). Corrección: elegir una forma canónica y redirigir a ella.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P19-C006 — Navegación, routing y URLs durables](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c006-navegacion-routing-y-urls-durables/README.md)) son: Las definiciones son operativas para esta clase y deben contrastarse con las especificaciones enlazadas al final. Se ejecutaron tres experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con resultados idénticos. Las URLs, las rutas y los estados son construcciones del autor, el enrutador es un algoritmo mínimo y no se probó contra un navegador, un servidor ni un buscador. La siguiente clase pregunta cuánto pesan y cuánto tardan las páginas a las que esas URLs llevan, y cómo se pone un presupuesto.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C005](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c005-formularios-validacion-y-experiencia-de-error/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Vista](../v/vista.md), [Normalización por sintaxis](../n/normalizacion-por-sintaxis.md), [Redirección permanente](../r/redireccion-permanente.md), [Ruta ambigua](../r/ruta-ambigua.md), [URL canónica](../u/url-canonica.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P19-C006 — Navegación, routing y URLs durables](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c006-navegacion-routing-y-urls-durables/README.md) — [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md), Web, frontend y aplicaciones progresivas.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [RFC 3986: URI, sintaxis genérica](https://www.rfc-editor.org/rfc/rfc3986) — sintaxis y normalización de URIs; autoridad: IETF.
- [URL Standard (WHATWG)](https://url.spec.whatwg.org/) — análisis y serialización de URLs en los navegadores; autoridad: WHATWG.
- [HTML Standard: la interfaz de historial (WHATWG)](https://html.spec.whatwg.org/multipage/nav-history-apis.html#the-history-interface) — `pushState` y `popstate`; autoridad: WHATWG.
- [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110) — códigos de redirección y longitud mínima soportada de URIs; autoridad: IETF.
- [W3C: Cool URIs don't change](https://www.w3.org/Provider/Style/URI) — por qué una URL debe perdurar; autoridad: W3C.

---

[↑ Glosario](../../README.md) · [← Enlace frente a evidencia](./enlace-frente-a-evidencia.md) · [Enlace roto →](./enlace-roto.md)
