# Paginación por clave

[↑ Glosario](../../README.md) · [← Página mixta](./pagina-mixta.md) · [Paginación por desplazamiento →](./paginacion-por-desplazamiento.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Paginación cuyo punto de continuación es el valor de la clave de orden del último elemento visto.

Definición de trabajo de [SE-P20-C002 — REST y semántica de recursos](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c002-rest-y-semantica-de-recursos/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P20-C012 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md): Entrega las filas que siguen a una clave dada, usando un índice para situarse.
- En [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md): Pedir la página siguiente con una condición sobre el último valor de la clave de orden.

## Por qué importa

La clase donde se define, [SE-P20-C002 — REST y semántica de recursos](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c002-rest-y-semantica-de-recursos/README.md), existe con este propósito: la clase existe para que modeles la plataforma como recursos con identidad y operaciones de semántica conocida, y para que sepas qué garantiza cada método HTTP (seguro, idempotente, cacheable) y qué se rompe cuando un diseño usa un método con otro sentido.

## Cómo funciona

Según [SE-P20-C002 — REST y semántica de recursos](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c002-rest-y-semantica-de-recursos/README.md):

Una colección ordenada por fecha cambia mientras se pagina: las entregas nuevas entran por el principio. Con `offset=50` el servidor cuenta 50 filas desde el principio *actual*, de modo que cada inserción desplaza las demás y la página siguiente repite filas. Con paginación por clave (`ts < último visto`) el punto de continuación es un valor, no una posición. Costo: no se puede saltar a la página 40, y el orden debe ser total (fecha más identificador) para no perder empates.

## Ejemplo

Caso medido en la sección «Paginación por desplazamiento frente a paginación por clave» de [SE-P20-C002 — REST y semántica de recursos](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c002-rest-y-semantica-de-recursos/README.md):

Una colección de 1 000 entregas ordenada por marca de tiempo descendente se pagina de 50 en 50 mientras llegan 7 entregas nuevas antes de cada página. Se compara `limit 50 offset k` con `where ts < ultimo limit 50`, usando SQLite.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **La misma entrega en dos páginas** — causa: paginación por desplazamiento con datos entrando. Corrección: paginación por clave con orden total. ([SE-P20-C002](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c002-rest-y-semantica-de-recursos/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Con paginación por clave (`ts < último visto`) el punto de continuación es un valor, no una posición. ([SE-P20-C002](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c002-rest-y-semantica-de-recursos/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C001](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c001-responsabilidades-y-fronteras-del-backend/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Condición](../c/condicion.md), [Índice](../i/indice.md), [Página](./pagina.md), [Sobre](../s/sobre.md), [Actualización perdida](../a/actualizacion-perdida.md), [Colección](../c/coleccion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C002 — REST y semántica de recursos](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c002-rest-y-semantica-de-recursos/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.
- [SE-P20-C012 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.
- [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P20-C003](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c003-rpc-graphql-y-seleccion-de-interfaz/README.md).

## Sinónimos y traducción

**Sinónimos, siglas y variantes que usa el programa:** «keyset, cursor».

**Forma en inglés o término técnico original:** «keyset».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [HTTP Semantics (RFC 9110)](https://www.rfc-editor.org/rfc/rfc9110) — métodos seguros e idempotentes, `ETag`, 412 y 428; autoridad: IETF.
- [HTTP Caching (RFC 9111)](https://www.rfc-editor.org/rfc/rfc9111) — reutilización y revalidación de respuestas cacheadas; autoridad: IETF.
- [Python: sqlite3](https://docs.python.org/3/library/sqlite3.html) — transacciones y consultas del experimento de paginación; autoridad: Python Software Foundation.
- [SQLite: The Query Planner](https://www.sqlite.org/queryplanner.html) — cómo un índice sirve a una consulta por rango; autoridad: SQLite.
- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html) — descripción de recursos y métodos de una API; autoridad: OpenAPI Initiative.

---

[↑ Glosario](../../README.md) · [← Página mixta](./pagina-mixta.md) · [Paginación por desplazamiento →](./paginacion-por-desplazamiento.md)
