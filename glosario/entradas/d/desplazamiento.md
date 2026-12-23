# Desplazamiento

[↑ Glosario](../../README.md) · [← Desktop Engineer](./desktop-engineer.md) · [Despliegue continuo →](./despliegue-continuo.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Cláusula que descarta las primeras filas del resultado antes de devolver la página.

Definición de trabajo de [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P20-C008 — Archivos, streaming y cargas extensas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c008-archivos-streaming-y-cargas-extensas/README.md): Número de bytes de una subida que el servidor ya ha confirmado.

## Por qué importa

En [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md), el tema «Paginación y uniones» importa porque el desplazamiento relee lo que descarta; la unión depende del orden y del índice.

## Cómo funciona

Según [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md):

`LIMIT 20 OFFSET 3980` pide al motor que produzca las filas en orden, descarte las primeras 3 980 y devuelva 20. Esa es la causa de que el costo crezca con la página: las filas descartadas se recorren igual. Con las 4 781 entregas «revisadas», paginadas de 20 en 20, la página 1 costó 173 pasos, la 10 costó 893, la 100 costó 8 093 y la 200 costó 16 093. La alternativa es recordar el último identificador visto y pedir `id > último ORDER BY id LIMIT 20`: con el índice sobre `(estado, id)`, el plan fue `SEARCH ... (estado=? AND id>?)` y costó 156 pasos en las cuatro páginas, con exactamente las mismas filas.

Según [SE-P20-C008 — Archivos, streaming y cargas extensas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c008-archivos-streaming-y-cargas-extensas/README.md):

Si la conexión cae al 80 %, reiniciar descarta 80 MiB ya enviados. En una subida **reanudable** el cliente divide el archivo en trozos y el servidor recuerda cuántos bytes recibió; tras un corte, el cliente pregunta el desplazamiento y continúa. Lo que se repite es, como máximo, el trozo en curso. Un trozo grande repite más; uno pequeño exige más confirmaciones. El protocolo tus es un ejemplo publicado de este diseño.

## Ejemplo

Ejemplo de [SE-P20-C008 — Archivos, streaming y cargas extensas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c008-archivos-streaming-y-cargas-extensas/README.md) (sección «Ejemplo profesional»):

La plataforma recibe archivos de hasta 500 MiB por trozos de 5 MiB. Cada subida tiene un identificador, un desplazamiento consultable y un plazo de 24 horas; el cliente envía la huella al empezar. El servidor escribe en un directorio temporal, calcula la huella en flujo, rechaza la subida si el tamaño o la huella no coinciden, genera el nombre definitivo, comprueba el tipo por contenido y no por extensión, y encola el análisis. Los archivos comprimidos se descomprimen en el trabajo diferido con tope de salida. Compara con el original en tres casos: una conexión que cae, 50 subidas simultáneas y un nombre con `..`.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **El listado se vuelve lento en las páginas altas** — causa: paginación por desplazamiento. Corrección: paginar por la última clave vista. ([SE-P29-C012](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md))
- **Una caída obliga a empezar de cero** — causa: subida sin reanudación. Corrección: trozos confirmados y consulta del desplazamiento. ([SE-P20-C008](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c008-archivos-streaming-y-cargas-extensas/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Ni siquiera en la primera página gana el desplazamiento (173 pasos frente a 156): la brecha solo crece. ([SE-P29-C012](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C007](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c007-jobs-colas-y-procesamiento-diferido/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Byte](../b/byte.md), [Página](../p/pagina.md), [Resultado](../r/resultado.md), [Almacenamiento temporal](../a/almacenamiento-temporal.md), [Bloque en memoria](../b/bloque-en-memoria.md), [Bomba de descompresión](../b/bomba-de-descompresion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C008 — Archivos, streaming y cargas extensas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c008-archivos-streaming-y-cargas-extensas/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.
- [SE-P29-C012 — Optimización de consultas y planes de ejecución](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

**También se usa en** (31 clases más lo mencionan; las que más):

[SE-P20-C012](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md), [SE-P20-C002](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c002-rest-y-semantica-de-recursos/README.md), [SE-P19-C011](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md), [SE-P31-C003](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c003-brokers-colas-topics-y-logs-distribuidos/README.md), [SE-P14-C007](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c007-diseno-visual-tipografia-color-y-contraste/README.md), [SE-P24-C003](../../../classes/part-24-software-especializado-y-dominios/se-p24-c003-machine-learning-como-componente-de-producto/README.md), [SE-P24-C009](../../../classes/part-24-software-especializado-y-dominios/se-p24-c009-sistemas-geoespaciales-y-temporales/README.md), [SE-P31-C004](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c004-entrega-orden-duplicacion-y-semanticas/README.md).

## Sinónimos y traducción

**Sinónimos, siglas y variantes que usa el programa:** «OFFSET».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Use the Index, Luke: paginar sin OFFSET](https://use-the-index-luke.com/no-offset) — método de la clave frente a desplazamiento; autoridad: Markus Winand (texto técnico, no norma).
- [SQLite: EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html) — cómo leer el plan; autoridad: proyecto SQLite.
- [SQLite: planificador de consultas](https://www.sqlite.org/queryplanner.html) — búsquedas por índice e índices que cubren; autoridad: proyecto SQLite.
- [SQLite: optimizador de consultas](https://www.sqlite.org/optoverview.html) — cuándo una condición usa un índice, `LIKE` y orden de las uniones; autoridad: proyecto SQLite.
- [SQLite: ANALYZE](https://www.sqlite.org/lang_analyze.html) — estadísticas por índice (`sqlite_stat1`) y STAT4; autoridad: proyecto SQLite.

---

[↑ Glosario](../../README.md) · [← Desktop Engineer](./desktop-engineer.md) · [Despliegue continuo →](./despliegue-continuo.md)
