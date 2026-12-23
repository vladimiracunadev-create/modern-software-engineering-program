# Redirección permanente

[↑ Glosario](../../README.md) · [← Redirección](./redireccion.md) · [Redondeo →](./redondeo.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Respuesta (301 o 308) que indica que un recurso cambió de dirección de forma definitiva.

Definición de trabajo de [SE-P19-C006 — Navegación, routing y URLs durables](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c006-navegacion-routing-y-urls-durables/README.md).

## Por qué importa

La clase donde se define, [SE-P19-C006 — Navegación, routing y URLs durables](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c006-navegacion-routing-y-urls-durables/README.md), existe con este propósito: la clase existe para que trates la URL como una interfaz pública y duradera: lo que otras personas, otros sistemas y tú mismo guardan, comparten y enlazan.

## Cómo funciona

Según [SE-P19-C006 — Navegación, routing y URLs durables](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c006-navegacion-routing-y-urls-durables/README.md):

Cuando una página se mueve, la URL antigua debe seguir llevando al nuevo lugar. Una redirección permanente (301 o 308) indica a clientes y buscadores que actualicen su referencia; una temporal (302 o 307) dice que el cambio no es definitivo. Las redirecciones encadenadas añaden viajes de ida y vuelta y se pierden entre versiones: se mantiene una tabla de equivalencias y se prueba contra una lista de URLs antiguas. Una URL no debería depender de la tecnología («.php»), del autor ni del estado de una reorganización.

Según [SE-P19-C006 — Navegación, routing y URLs durables](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c006-navegacion-routing-y-urls-durables/README.md):

La plataforma publica una tabla de URLs: `/entregas/:id` identifica una entrega, `/entregas?estado=tarde&curso=3&pagina=2` describe una vista de la lista, y los parámetros de la vista se leen con un esquema de tipos que ignora lo desconocido. Las rutas se declaran ordenadas por especificidad y una prueba comprueba que cada URL de una lista de ejemplos se resuelve a la vista esperada en cualquier orden de declaración. El servidor devuelve la aplicación en toda ruta válida y 404 en las demás; las URLs antiguas del rediseño tienen una tabla de redirecciones permanentes que se prueba en cada versión.

## Ejemplo

Ejemplo de [SE-P19-C006 — Navegación, routing y URLs durables](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c006-navegacion-routing-y-urls-durables/README.md) (sección «Ejemplo profesional»):

La plataforma publica una tabla de URLs: `/entregas/:id` identifica una entrega, `/entregas?estado=tarde&curso=3&pagina=2` describe una vista de la lista, y los parámetros de la vista se leen con un esquema de tipos que ignora lo desconocido. Las rutas se declaran ordenadas por especificidad y una prueba comprueba que cada URL de una lista de ejemplos se resuelve a la vista esperada en cualquier orden de declaración. El servidor devuelve la aplicación en toda ruta válida y 404 en las demás; las URLs antiguas del rediseño tienen una tabla de redirecciones permanentes que se prueba en cada versión.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P19-C006 — Navegación, routing y URLs durables](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c006-navegacion-routing-y-urls-durables/README.md)) son:

- **Los filtros se pierden al compartir el enlace** — causa: el estado vive solo en memoria. Corrección: llevar a la consulta lo que repite la vista.
- **La misma página cuenta como dos en las métricas** — causa: variantes de la URL sin normalizar (barra final, mayúsculas, utm). Corrección: elegir una forma canónica y redirigir a ella.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Una redirección permanente (301 o 308) indica a clientes y buscadores que actualicen su referencia; una temporal (302 o 307) dice que el cambio no es definitivo. ([SE-P19-C006](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c006-navegacion-routing-y-urls-durables/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C005](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c005-formularios-validacion-y-experiencia-de-error/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Recurso](./recurso.md), [Enlace profundo](../e/enlace-profundo.md), [Normalización por sintaxis](../n/normalizacion-por-sintaxis.md), [Ruta ambigua](./ruta-ambigua.md), [URL canónica](../u/url-canonica.md).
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

[↑ Glosario](../../README.md) · [← Redirección](./redireccion.md) · [Redondeo →](./redondeo.md)
