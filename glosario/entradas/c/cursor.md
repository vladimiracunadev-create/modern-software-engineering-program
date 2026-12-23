# Cursor

[↑ Glosario](../../README.md) · [← Cuota](./cuota.md) · [Custodia →](./custodia.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md)

## Definición

Valor que identifica el punto del que continúa un recorrido.

Definición de trabajo de [SE-P20-C014 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P03-C009 — Sockets, conexiones persistentes y tiempo real](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c009-sockets-conexiones-persistentes-y-tiempo-real/README.md): Posición reanudable dentro de una secuencia de eventos.

## Por qué importa

En [SE-P20-C014 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md), el tema «Clave única del cursor» importa porque con empates, un cursor que compara solo el valor de orden salta filas.

## Cómo funciona

Según [SE-P20-C014 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md):

`LIMIT 50 OFFSET 199950` pide las filas 199 951 a 200 000, pero la base de datos no puede saltar directamente a la fila 199 951: debe recorrer y descartar las 199 950 anteriores. El trabajo por página crece de forma lineal con la profundidad, y se paga por filas que el cliente nunca recibe. Un cursor por clave evita ese descarte: la condición `WHERE (creada, id) > (?, ?)` usa un índice para situarse directamente después de la última fila entregada y lee solo las 50 siguientes. Su costo no depende de la profundidad.

Según [SE-P20-C014 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md):

La plataforma ofrece `GET /entregas?curso=&estado=&orden=creada&limite=50&cursor=`. El servidor valida `orden` contra `creada`, rechaza el resto con un 400 que enumera los valores válidos, limita `limite` a 100, construye `ORDER BY creada DESC, id DESC` y devuelve el cursor como un token firmado que incluye el filtro y el orden. El panel nunca pide el total (un `COUNT(*)` con filtro puede costar tanto como recorrer los resultados; no se midió en esta clase) y usa «hay más» como señal. Compara este diseño con el original en tres casos: una página profunda, un cursor reutilizado con otro curso y una petición con `limite=100000`.

## Ejemplo

Ejemplo de [SE-P20-C014 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md) (sección «Ejemplo profesional»):

La plataforma ofrece `GET /entregas?curso=&estado=&orden=creada&limite=50&cursor=`. El servidor valida `orden` contra `creada`, rechaza el resto con un 400 que enumera los valores válidos, limita `limite` a 100, construye `ORDER BY creada DESC, id DESC` y devuelve el cursor como un token firmado que incluye el filtro y el orden. El panel nunca pide el total (un `COUNT(*)` con filtro puede costar tanto como recorrer los resultados; no se midió en esta clase) y usa «hay más» como señal. Compara este diseño con el original en tres casos: una página profunda, un cursor reutilizado con otro curso y una petición con `limite=100000`.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Las últimas páginas tardan cada vez más** — causa: `offset` sobre tablas grandes. Corrección: cursor por clave con un índice que sirva al orden. ([SE-P20-C014](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md))
- **Una fila aparece dos veces** — causa: altas durante un recorrido por `offset`. Corrección: cursor por clave, o instantánea si se exige. ([SE-P20-C014](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md))
- **Faltan filas sin error** — causa: cursor con clave de orden con empates. Corrección: desempate con una columna única. ([SE-P20-C014](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Un cursor por clave evita ese descarte: la condición `WHERE (creada, id) > (?, ?)` usa un índice para situarse directamente después de la última fila entregada y lee solo las 50 siguientes. ([SE-P20-C014](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md))
- Con 12 000 filas y cuatro fechas distintas, recorre la lista con un cursor que compara solo la fecha. ([SE-P20-C014](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P03-C008](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c008-proxies-balanceadores-gateways-y-cdn/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Evento](../e/evento.md), [Secuencia](../s/secuencia.md), [Valor](../v/valor.md), [Alcance](../a/alcance.md), [Backpressure](../b/backpressure.md), [Desempate](../d/desempate.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P03-C009 — Sockets, conexiones persistentes y tiempo real](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c009-sockets-conexiones-persistentes-y-tiempo-real/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P20-C014 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

**También se usa en** (7 clases más lo mencionan; las que más):

[SE-P18-C005](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c005-tui-terminales-y-accesibilidad/README.md), [SE-P21-C002](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c002-ciclo-de-vida-suspension-y-reanudacion/README.md), [SE-P30-C001](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c001-del-dato-operacional-al-analitico/README.md), [SE-P20-C016](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md), [SE-P31-C007](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c007-webhooks-polling-y-suscripciones/README.md), [SE-P05-C003](../../../classes/part-05-fundamentos-de-programacion/se-p05-c003-iteracion-recursion-y-recorridos/README.md), [SE-P20-C015](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md).

**Aparece en los casos de estudio:** [Therac-25](../../../casos/fallo/therac-25.md).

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

[↑ Glosario](../../README.md) · [← Cuota](./cuota.md) · [Custodia →](./custodia.md)
