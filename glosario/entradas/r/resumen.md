# Resumen

[↑ Glosario](../../README.md) · [← Resultados deseados](./resultados-deseados.md) · [Resumen con pérdida →](./resumen-con-perdida.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

Serie de menor resolución obtenida agregando muestras (promedio, máximo, percentil).

Definición de trabajo de [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md).

## Por qué importa

La clase donde se define, [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md), existe con este propósito: la clase existe para que reconozcas cuándo una carga deja de encajar en tablas ordinarias con índices por valor y necesita una estructura pensada para ella: las series temporales (muchas muestras ordenadas por tiempo que casi nunca se modifican) y la búsqueda de texto (encontrar documentos por las palabras que contienen).

## Cómo funciona

Según [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md):

Guardar todo para siempre no es viable, así que los sistemas conservan los datos crudos poco tiempo y resúmenes más tiempo. El resumen más común es el promedio, y es el que oculta el pico. En el experimento, siete días de muestras cada 10 segundos (60 480 puntos) con un nivel normal de 20 y 40 picos de 200 en una sola muestra, con un umbral de 60: los datos crudos ven los 40; el máximo por minuto, los 40; el máximo por hora ve 35 ventanas con pico, porque varios picos caen en la misma hora; y el promedio por minuto o por hora no ve ninguno, ya que un pico de 200 entre cinco muestras de 20 da un promedio de 50 por debajo del umbral.

Según [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md):

La plataforma conserva las muestras crudas de siete días, un resumen por minuto con promedio y máximo durante 90 días y uno por hora durante dos años. Las etiquetas del panel son endpoint, curso y estado; el identificador del estudiante nunca es una etiqueta, sino un campo de los registros. La búsqueda de comentarios usa un índice de texto con minúsculas y sin tildes y consultas de prefijo para variantes, y la coordinadora ve junto a cada resultado el número total devuelto para que sepa cuándo una consulta es demasiado amplia. Cada decisión queda con la pérdida que acepta: el promedio por hora oculta picos, y la raíz oculta diferencias de sentido.

## Ejemplo

Ejemplo de [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md) (sección «Ejemplo profesional»):

La plataforma conserva las muestras crudas de siete días, un resumen por minuto con promedio y máximo durante 90 días y uno por hora durante dos años. Las etiquetas del panel son endpoint, curso y estado; el identificador del estudiante nunca es una etiqueta, sino un campo de los registros. La búsqueda de comentarios usa un índice de texto con minúsculas y sin tildes y consultas de prefijo para variantes, y la coordinadora ve junto a cada resultado el número total devuelto para que sepa cuándo una consulta es demasiado amplia.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md)) son:

- **El almacenamiento de la telemetría explota** — causa: etiqueta de valores no acotados (usuario, URL). Corrección: quitar la etiqueta o pasarla a un registro de eventos.
- **Los incidentes breves no aparecen en el panel** — causa: solo se conserva el promedio. Corrección: guardar máximo o un percentil por ventana.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron cuatro experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con recuentos idénticos. No se usó ninguna base de series temporales ni motor de búsqueda dedicado (solo SQLite FTS5), ni datos reales, ni tiempo de reloj; la ordenación por BM25 se calculó pero su calidad no se evaluó, y no se probaron sinónimos, corrección de errores ni otros idiomas.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C010](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md), [SE-P29-C012](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Muestra](../m/muestra.md), [Percentil](../p/percentil.md), [Resolución](./resolucion.md), [BM25](../b/bm25.md), [Cardinalidad](../c/cardinalidad.md), [Delta de delta](../d/delta-de-delta.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

**También se usa en** (97 clases más lo mencionan; las que más):

[SE-P47-C008](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c008-delegacion-subagentes-y-sistemas-multiagente/README.md), [SE-P46-C012](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c012-proyecto-cambio-real-con-trazabilidad-y-revision-humana/README.md), [SE-P49-C005](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c005-memoria-y-gestion-de-estado-de-agentes/README.md), [SE-P18-C009](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c009-distribucion-de-binarios-y-actualizaciones/README.md), [SE-P23-C009](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c009-criptografia-poscuantica-y-migracion/README.md), [SE-P23-C012](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c012-proyecto-plataforma-de-ejecucion-aislada-con-evidencia/README.md), [SE-P41-C003](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c003-metricas-dimensiones-y-cardinalidad/README.md), [SE-P19-C012](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «rollup».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Prometheus: almacenamiento](https://prometheus.io/docs/prometheus/latest/storage/) — bloques de tiempo, registro anticipado y retención; autoridad: proyecto Prometheus.
- [Prometheus: nombres de métricas y etiquetas](https://prometheus.io/docs/practices/naming/) — cada combinación de etiquetas es una serie; autoridad: proyecto Prometheus.
- [SQLite: FTS5](https://www.sqlite.org/fts5.html) — tablas virtuales de búsqueda de texto y tokenizador `unicode61`; autoridad: proyecto SQLite.
- [PostgreSQL: búsqueda de texto, introducción](https://www.postgresql.org/docs/current/textsearch-intro.html) — documentos como listas de lexemas normalizados; autoridad: PostgreSQL Global Development Group.
- [Snowball: algoritmos de raíz](https://snowballstem.org/) — reducción a raíz por idioma; autoridad: proyecto Snowball.

---

[↑ Glosario](../../README.md) · [← Resultados deseados](./resultados-deseados.md) · [Resumen con pérdida →](./resumen-con-perdida.md)
