# Lista de publicación

[↑ Glosario](../../README.md) · [← Lista de permitidos](./lista-de-permitidos.md) · [Lista dinámica y capacidad →](./lista-dinamica-y-capacidad.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

Lista ordenada de documentos que contienen un término.

Definición de trabajo de [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md).

## Por qué importa

La clase donde se define, [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md), existe con este propósito: la clase existe para que reconozcas cuándo una carga deja de encajar en tablas ordinarias con índices por valor y necesita una estructura pensada para ella: las series temporales (muchas muestras ordenadas por tiempo que casi nunca se modifican) y la búsqueda de texto (encontrar documentos por las palabras que contienen).

## Cómo funciona

[SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md):

La plataforma conserva las muestras crudas de siete días, un resumen por minuto con promedio y máximo durante 90 días y uno por hora durante dos años. Las etiquetas del panel son endpoint, curso y estado; el identificador del estudiante nunca es una etiqueta, sino un campo de los registros.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md)) son:

- **El almacenamiento de la telemetría explota** — causa: etiqueta de valores no acotados (usuario, URL). Corrección: quitar la etiqueta o pasarla a un registro de eventos.
- **Los incidentes breves no aparecen en el panel** — causa: solo se conserva el promedio. Corrección: guardar máximo o un percentil por ventana.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron cuatro experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con recuentos idénticos. No se usó ninguna base de series temporales ni motor de búsqueda dedicado (solo SQLite FTS5), ni datos reales, ni tiempo de reloj; la ordenación por BM25 se calculó pero su calidad no se evaluó, y no se probaron sinónimos, corrección de errores ni otros idiomas.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C010](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md), [SE-P29-C012](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Documento](../d/documento.md), [Término](../t/termino.md), [BM25](../b/bm25.md), [Cardinalidad](../c/cardinalidad.md), [Delta de delta](../d/delta-de-delta.md), [Etiqueta](../e/etiqueta.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «posting list».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Prometheus: almacenamiento](https://prometheus.io/docs/prometheus/latest/storage/) — bloques de tiempo, registro anticipado y retención; autoridad: proyecto Prometheus.
- [Prometheus: nombres de métricas y etiquetas](https://prometheus.io/docs/practices/naming/) — cada combinación de etiquetas es una serie; autoridad: proyecto Prometheus.
- [SQLite: FTS5](https://www.sqlite.org/fts5.html) — tablas virtuales de búsqueda de texto y tokenizador `unicode61`; autoridad: proyecto SQLite.
- [PostgreSQL: búsqueda de texto, introducción](https://www.postgresql.org/docs/current/textsearch-intro.html) — documentos como listas de lexemas normalizados; autoridad: PostgreSQL Global Development Group.
- [Snowball: algoritmos de raíz](https://snowballstem.org/) — reducción a raíz por idioma; autoridad: proyecto Snowball.

---

[↑ Glosario](../../README.md) · [← Lista de permitidos](./lista-de-permitidos.md) · [Lista dinámica y capacidad →](./lista-dinamica-y-capacidad.md)
