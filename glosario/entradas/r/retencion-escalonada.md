# Retención escalonada

[↑ Glosario](../../README.md) · [← Retención bruta y neta](./retencion-bruta-y-neta.md) · [Retención legal →](./retencion-legal.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

Conservar datos crudos poco tiempo y resúmenes más tiempo.

Definición de trabajo de [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md).

## Por qué importa

La clase donde se define, [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md), existe con este propósito: la clase existe para que reconozcas cuándo una carga deja de encajar en tablas ordinarias con índices por valor y necesita una estructura pensada para ella: las series temporales (muchas muestras ordenadas por tiempo que casi nunca se modifican) y la búsqueda de texto (encontrar documentos por las palabras que contienen).

## Cómo funciona

Según [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md):

Una serie temporal es una secuencia de pares (marca de tiempo, valor) que casi siempre se escribe en orden, rara vez se corrige y se lee por rango de tiempo y con agregación («el máximo de errores en la última hora»). Esas tres propiedades definen la carga: las escrituras son solo adiciones, así que una estructura de bloques por tiempo evita reescribir; los datos viejos se consultan menos, así que admiten resúmenes y retención escalonada; y las lecturas por rango leen vecinos, así que agruparlos por tiempo y comprimirlos ayuda. Prometheus, por ejemplo, documenta bloques de tiempo con un registro anticipado y una retención configurable.

Según [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md):

Para miles de puntos, SQLite con un índice por tiempo basta. Las bases dedicadas se justifican cuando el volumen, la retención escalonada o la cardinalidad pasan lo que una tabla ordinaria soporta cómodamente. La clase no mide ese punto de cruce; mide qué cambia con la codificación y las etiquetas.

## Ejemplo

Ejemplo de [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md) (sección «Preguntas frecuentes»):

Para miles de puntos, SQLite con un índice por tiempo basta. Las bases dedicadas se justifican cuando el volumen, la retención escalonada o la cardinalidad pasan lo que una tabla ordinaria soporta cómodamente. La clase no mide ese punto de cruce; mide qué cambia con la codificación y las etiquetas.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md)) son:

- **El almacenamiento de la telemetría explota** — causa: etiqueta de valores no acotados (usuario, URL). Corrección: quitar la etiqueta o pasarla a un registro de eventos.
- **Los incidentes breves no aparecen en el panel** — causa: solo se conserva el promedio. Corrección: guardar máximo o un percentil por ventana.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Esas tres propiedades definen la carga: las escrituras son solo adiciones, así que una estructura de bloques por tiempo evita reescribir; los datos viejos se consultan menos, así que admiten resúmenes y retención escalonada; y las lecturas por rango leen vecinos, así que agruparlos por tiempo y comprimirlos ayuda. ([SE-P29-C013](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C010](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md), [SE-P29-C012](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [BM25](../b/bm25.md), [Cardinalidad](../c/cardinalidad.md), [Delta de delta](../d/delta-de-delta.md), [Etiqueta](../e/etiqueta.md), [Índice invertido](../i/indice-invertido.md), [Lista de publicación](../l/lista-de-publicacion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Prometheus: almacenamiento](https://prometheus.io/docs/prometheus/latest/storage/) — bloques de tiempo, registro anticipado y retención; autoridad: proyecto Prometheus.
- [Prometheus: nombres de métricas y etiquetas](https://prometheus.io/docs/practices/naming/) — cada combinación de etiquetas es una serie; autoridad: proyecto Prometheus.
- [SQLite: FTS5](https://www.sqlite.org/fts5.html) — tablas virtuales de búsqueda de texto y tokenizador `unicode61`; autoridad: proyecto SQLite.
- [PostgreSQL: búsqueda de texto, introducción](https://www.postgresql.org/docs/current/textsearch-intro.html) — documentos como listas de lexemas normalizados; autoridad: PostgreSQL Global Development Group.
- [Snowball: algoritmos de raíz](https://snowballstem.org/) — reducción a raíz por idioma; autoridad: proyecto Snowball.

---

[↑ Glosario](../../README.md) · [← Retención bruta y neta](./retencion-bruta-y-neta.md) · [Retención legal →](./retencion-legal.md)
