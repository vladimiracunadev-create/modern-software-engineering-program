# Desempate

[↑ Glosario](../../README.md) · [← Desechabilidad y persistencia](./desechabilidad-y-persistencia.md) · [Desfase de reloj →](./desfase-de-reloj.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Columna única añadida al final del orden para que la clave del cursor identifique una sola fila.

Definición de trabajo de [SE-P20-C014 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md).

## Por qué importa

La clase donde se define, [SE-P20-C014 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md), existe con este propósito: la clase existe para que diseñes cómo una API entrega listas grandes: qué filtros y qué órdenes ofrece, cómo recuerda dónde iba el cliente y qué consulta ejecuta cada combinación.

## Cómo funciona

Según [SE-P20-C014 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md):

El cursor funciona si la clave de orden es **única**. Con `ORDER BY creada` y marcas de tiempo a la resolución del segundo, varias filas comparten valor. Un cursor que dice «dame las filas con `creada` mayor que la última» salta todas las que empatan con ella y no entraron en la página. El remedio es añadir una columna única al final del orden (`ORDER BY creada, id`) y comparar con la pareja completa: `(creada, id) > (?, ?)`. Es un desempate sin significado de negocio, pero obligatorio. Para ir hacia atrás se invierte el orden y la comparación y se devuelve la lista al revés.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P20-C014 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md):

La plataforma ofrece `GET /entregas?curso=&estado=&orden=creada&limite=50&cursor=`. El servidor valida `orden` contra `creada`, rechaza el resto con un 400 que enumera los valores válidos, limita `limite` a 100, construye `ORDER BY creada DESC, id DESC` y devuelve el cursor como un token firmado que incluye el filtro y el orden. El panel nunca pide el total (un `COUNT(*)` con filtro puede costar tanto como recorrer los resultados; no se midió en esta clase) y usa «hay más» como señal.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Faltan filas sin error** — causa: cursor con clave de orden con empates. Corrección: desempate con una columna única. ([SE-P20-C014](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Es un desempate sin significado de negocio, pero obligatorio. ([SE-P20-C014](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C002](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c002-rest-y-semantica-de-recursos/README.md), [SE-P20-C003](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c003-rpc-graphql-y-seleccion-de-interfaz/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Cursor](../c/cursor.md), [Índice compuesto](../i/indice-compuesto.md), [Instantánea](../i/instantanea.md), [Paginación por clave](../p/paginacion-por-clave.md), [Paginación por desplazamiento](../p/paginacion-por-desplazamiento.md), [Plan de ejecución](../p/plan-de-ejecucion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C014 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

**También se usa en** (12 clases más lo mencionan; las que más):

[SE-P07-C002](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c002-pilas-colas-deques-y-prioridades/README.md), [SE-P51-C001](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md), [SE-P06-C005](../../../classes/part-06-paradigmas-de-programacion/se-p06-c005-programacion-declarativa-y-basada-en-reglas/README.md), [SE-P05-C011](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-taller-transferir-una-solucion-entre-lenguajes/README.md), [SE-P06-C012](../../../classes/part-06-paradigmas-de-programacion/se-p06-c012-proyecto-comparacion-semantica-con-pruebas-comunes/README.md), [SE-P07-C003](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c003-tablas-hash-mapas-y-conjuntos/README.md), [SE-P07-C006](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c006-busqueda-ordenamiento-y-seleccion/README.md), [SE-P07-C012](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c012-proyecto-biblioteca-comparada-con-casos-limite/README.md).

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

[↑ Glosario](../../README.md) · [← Desechabilidad y persistencia](./desechabilidad-y-persistencia.md) · [Desfase de reloj →](./desfase-de-reloj.md)
