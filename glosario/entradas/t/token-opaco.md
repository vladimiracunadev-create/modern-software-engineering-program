# Token opaco

[↑ Glosario](../../README.md) · [← Token ligado a la sesión](./token-ligado-a-la-sesion.md) · [Token restringido al emisor →](./token-restringido-al-emisor.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Valor que el cliente reenvía sin interpretarlo y que el servidor puede firmar y ligar a su solicitud.

Definición de trabajo de [SE-P20-C012 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md).

## Por qué importa

La clase donde se define, [SE-P20-C012 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md), existe con este propósito: la clase existe para que diseñes cómo una API entrega listas grandes: qué filtros y qué órdenes ofrece, cómo recuerda dónde iba el cliente y qué consulta ejecuta cada combinación.

## Cómo funciona

Según [SE-P20-C012 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md):

El cursor se devuelve como un **token opaco**: el cliente no lo construye ni lo interpreta, solo lo reenvía. Eso permite cambiar su contenido sin romper a nadie, y permite al servidor firmarlo y atarlo al filtro y al orden con que se creó, de modo que un cursor reutilizado con otro filtro o alterado se rechace. El tamaño de página tiene un valor por defecto y un máximo: una petición de 100 000 filas es una forma de agotar memoria, y el servidor puede devolver menos filas de las pedidas. Para anunciar la página siguiente se puede usar la cabecera `Link` con la relación `next` (RFC 8288) o un campo en el cuerpo; el contrato lo documenta y es el mismo en todos los recursos.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P20-C012 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md):

La plataforma ofrece `GET /entregas?curso=&estado=&orden=creada&limite=50&cursor=`. El servidor valida `orden` contra `creada`, rechaza el resto con un 400 que enumera los valores válidos, limita `limite` a 100, construye `ORDER BY creada DESC, id DESC` y devuelve el cursor como un token firmado que incluye el filtro y el orden. El panel nunca pide el total (un `COUNT(*)` con filtro puede costar tanto como recorrer los resultados; no se midió en esta clase) y usa «hay más» como señal.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P20-C012 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md)) son:

- **Las últimas páginas tardan cada vez más** — causa: `offset` sobre tablas grandes. Corrección: cursor por clave con un índice que sirva al orden.
- **Una fila aparece dos veces** — causa: altas durante un recorrido por `offset`. Corrección: cursor por clave, o instantánea si se exige.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- El cursor se devuelve como un **token opaco**: el cliente no lo construye ni lo interpreta, solo lo reenvía. ([SE-P20-C012](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C002](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c002-rest-y-semantica-de-recursos/README.md), [SE-P20-C003](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c003-rpc-graphql-y-seleccion-de-interfaz/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Valor](../v/valor.md), [Cursor](../c/cursor.md), [Desempate](../d/desempate.md), [Índice compuesto](../i/indice-compuesto.md), [Instantánea](../i/instantanea.md), [Paginación por clave](../p/paginacion-por-clave.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C012 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [SQLite: The SQLite Query Planner](https://www.sqlite.org/queryplanner.html) — búsqueda por índice, recorrido y orden aparte; autoridad: SQLite.
- [SQLite: Query Optimizer Overview](https://www.sqlite.org/optoverview.html) — uso de índices y de `ORDER BY`; autoridad: SQLite.
- [SQLite: Row Values](https://www.sqlite.org/rowvalue.html) — comparación `(a, b) > (?, ?)`; autoridad: SQLite.
- [Use The Index, Luke: paginar sin offset](https://use-the-index-luke.com/no-offset) — método de búsqueda por clave frente al `offset`; autoridad: Markus Winand (material didáctico de referencia, no una norma).
- [Google AIP-158: Pagination](https://google.aip.dev/158) — token de página opaco, tamaño máximo y respuestas con menos filas; autoridad: Google (guía de diseño de API, no un estándar).

---

[↑ Glosario](../../README.md) · [← Token ligado a la sesión](./token-ligado-a-la-sesion.md) · [Token restringido al emisor →](./token-restringido-al-emisor.md)
