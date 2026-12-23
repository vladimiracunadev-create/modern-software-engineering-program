# Paginación por clave

[↑ Glosario](../../README.md) · [← Página mixta](./pagina-mixta.md) · [Paginación por desplazamiento →](./paginacion-por-desplazamiento.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Entrega las filas que siguen a una clave dada, usando un índice para situarse.

Definición de trabajo de [SE-P20-C012 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md).

## Por qué importa

La clase donde se define, [SE-P20-C012 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md), existe con este propósito: la clase existe para que diseñes cómo una API entrega listas grandes: qué filtros y qué órdenes ofrece, cómo recuerda dónde iba el cliente y qué consulta ejecuta cada combinación.

## Cómo funciona

[SE-P20-C012 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P20-C012 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md):

La plataforma ofrece `GET /entregas?curso=&estado=&orden=creada&limite=50&cursor=`. El servidor valida `orden` contra `creada`, rechaza el resto con un 400 que enumera los valores válidos, limita `limite` a 100, construye `ORDER BY creada DESC, id DESC` y devuelve el cursor como un token firmado que incluye el filtro y el orden. El panel nunca pide el total (un `COUNT(*)` con filtro puede costar tanto como recorrer los resultados; no se midió en esta clase) y usa «hay más» como señal.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P20-C012 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md)) son:

- **Las últimas páginas tardan cada vez más** — causa: `offset` sobre tablas grandes. Corrección: cursor por clave con un índice que sirva al orden.
- **Una fila aparece dos veces** — causa: altas durante un recorrido por `offset`. Corrección: cursor por clave, o instantánea si se exige.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P20-C012 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron cuatro experimentos con datos sintéticos en Windows y Ubuntu (WSL2): los recuentos y los pasos son idénticos y los tiempos de cada equipo. No se midió ninguna base de datos de producción, un motor distinto de SQLite ni una instantánea transaccional. La siguiente clase pregunta qué ocurre cuando el contrato de esta lista cambia mientras hay clientes que ya la consumen.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C002](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c002-rest-y-semantica-de-recursos/README.md), [SE-P20-C003](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c003-rpc-graphql-y-seleccion-de-interfaz/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Índice](../i/indice.md), [Cursor](../c/cursor.md), [Desempate](../d/desempate.md), [Índice compuesto](../i/indice-compuesto.md), [Instantánea](../i/instantanea.md), [Paginación por desplazamiento](./paginacion-por-desplazamiento.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C012 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

**También se usa en** (2 clases más lo mencionan; las que más):

[SE-P20-C002](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c002-rest-y-semantica-de-recursos/README.md), [SE-P20-C003](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c003-rpc-graphql-y-seleccion-de-interfaz/README.md).

## Sinónimos y traducción

**Sinónimos, siglas y variantes que usa el programa:** «keyset, cursor».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [SQLite: The SQLite Query Planner](https://www.sqlite.org/queryplanner.html) — búsqueda por índice, recorrido y orden aparte; autoridad: SQLite.
- [SQLite: Query Optimizer Overview](https://www.sqlite.org/optoverview.html) — uso de índices y de `ORDER BY`; autoridad: SQLite.
- [SQLite: Row Values](https://www.sqlite.org/rowvalue.html) — comparación `(a, b) > (?, ?)`; autoridad: SQLite.
- [Use The Index, Luke: paginar sin offset](https://use-the-index-luke.com/no-offset) — método de búsqueda por clave frente al `offset`; autoridad: Markus Winand (material didáctico de referencia, no una norma).
- [Google AIP-158: Pagination](https://google.aip.dev/158) — token de página opaco, tamaño máximo y respuestas con menos filas; autoridad: Google (guía de diseño de API, no un estándar).

---

[↑ Glosario](../../README.md) · [← Página mixta](./pagina-mixta.md) · [Paginación por desplazamiento →](./paginacion-por-desplazamiento.md)
