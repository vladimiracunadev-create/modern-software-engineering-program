# Paginación por desplazamiento

[↑ Glosario](../../README.md) · [← Paginación por clave](./paginacion-por-clave.md) · [Paquete →](./paquete.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Entrega la página N pidiendo saltar las N × tamaño filas anteriores.

Definición de trabajo de [SE-P20-C014 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md).

## Por qué importa

En [SE-P20-C014 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md), el tema «Costo del `offset`» importa porque el tiempo de una página depende de lo profunda que sea y el servidor paga por filas que nadie recibe.

## Cómo funciona

Según [SE-P20-C014 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md):

`LIMIT 50 OFFSET 199950` pide las filas 199 951 a 200 000, pero la base de datos no puede saltar directamente a la fila 199 951: debe recorrer y descartar las 199 950 anteriores. El trabajo por página crece de forma lineal con la profundidad, y se paga por filas que el cliente nunca recibe. Un cursor por clave evita ese descarte: la condición `WHERE (creada, id) > (?, ?)` usa un índice para situarse directamente después de la última fila entregada y lee solo las 50 siguientes. Su costo no depende de la profundidad.

Según [SE-P20-C014 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md):

Entonces `offset` es el contrato correcto y hay que asumir su costo; es razonable en listas pequeñas o con profundidad máxima declarada. Para listas grandes, la API ofrece filtros más precisos o un orden que permita al cliente acotar, no un salto arbitrario.

## Ejemplo

Ejemplo de [SE-P20-C014 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md) (sección «Preguntas frecuentes»):

Entonces `offset` es el contrato correcto y hay que asumir su costo; es razonable en listas pequeñas o con profundidad máxima declarada. Para listas grandes, la API ofrece filtros más precisos o un orden que permita al cliente acotar, no un salto arbitrario.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Las últimas páginas tardan cada vez más** — causa: `offset` sobre tablas grandes. Corrección: cursor por clave con un índice que sirva al orden. ([SE-P20-C014](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md))
- **Una fila aparece dos veces** — causa: altas durante un recorrido por `offset`. Corrección: cursor por clave, o instantánea si se exige. ([SE-P20-C014](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- `LIMIT 50 OFFSET 199950` pide las filas 199 951 a 200 000, pero la base de datos no puede saltar directamente a la fila 199 951: debe recorrer y descartar las 199 950 anteriores. ([SE-P20-C014](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C002](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c002-rest-y-semantica-de-recursos/README.md), [SE-P20-C003](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c003-rpc-graphql-y-seleccion-de-interfaz/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Página](./pagina.md), [Cursor](../c/cursor.md), [Desempate](../d/desempate.md), [Índice compuesto](../i/indice-compuesto.md), [Instantánea](../i/instantanea.md), [Paginación por clave](./paginacion-por-clave.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C014 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

**También se usa en** (6 clases más lo mencionan; las que más):

[SE-P20-C002](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c002-rest-y-semantica-de-recursos/README.md), [SE-P45-C001](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c001-mapa-de-metodologias-que-decide-cada-una-y-como-elegir/README.md), [SE-P03-C011](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c011-taller-seguir-una-peticion-de-extremo-a-extremo/README.md), [SE-P22-C011](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c011-taller-modelar-fallos-fisicos-y-digitales/README.md), [SE-P03-C010](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c010-captura-medicion-y-diagnostico-de-trafico/README.md), [SE-P31-C003](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c003-brokers-colas-topics-y-logs-distribuidos/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «offset».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Use The Index, Luke: paginar sin offset](https://use-the-index-luke.com/no-offset) — método de búsqueda por clave frente al `offset`; autoridad: Markus Winand (material didáctico de referencia, no una norma).
- [SQLite: The SQLite Query Planner](https://www.sqlite.org/queryplanner.html) — búsqueda por índice, recorrido y orden aparte; autoridad: SQLite.
- [SQLite: Query Optimizer Overview](https://www.sqlite.org/optoverview.html) — uso de índices y de `ORDER BY`; autoridad: SQLite.
- [SQLite: Row Values](https://www.sqlite.org/rowvalue.html) — comparación `(a, b) > (?, ?)`; autoridad: SQLite.
- [Google AIP-158: Pagination](https://google.aip.dev/158) — token de página opaco, tamaño máximo y respuestas con menos filas; autoridad: Google (guía de diseño de API, no un estándar).

---

[↑ Glosario](../../README.md) · [← Paginación por clave](./paginacion-por-clave.md) · [Paquete →](./paquete.md)
