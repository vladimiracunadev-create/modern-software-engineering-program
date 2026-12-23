# Serie temporal

[↑ Glosario](../../README.md) · [← Serialización](./serializacion.md) · [Serverless →](./serverless.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

Secuencia de muestras (marca de tiempo, valor) ordenadas por tiempo.

Definición de trabajo de [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md): Secuencia de muestras de una métrica para una combinación concreta de etiquetas.
- En [SE-P41-C003 — Métricas, dimensiones y cardinalidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c003-metricas-dimensiones-y-cardinalidad/README.md): Secuencia de valores de una métrica con un nombre y un conjunto único de etiquetas.

## Por qué importa

La clase donde se define, [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md), existe con este propósito: la clase existe para que reconozcas cuándo una carga deja de encajar en tablas ordinarias con índices por valor y necesita una estructura pensada para ella: las series temporales (muchas muestras ordenadas por tiempo que casi nunca se modifican) y la búsqueda de texto (encontrar documentos por las palabras que contienen).

## Cómo funciona

Según [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md):

Una serie temporal es una secuencia de pares (marca de tiempo, valor) que casi siempre se escribe en orden, rara vez se corrige y se lee por rango de tiempo y con agregación («el máximo de errores en la última hora»). Esas tres propiedades definen la carga: las escrituras son solo adiciones, así que una estructura de bloques por tiempo evita reescribir; los datos viejos se consultan menos, así que admiten resúmenes y retención escalonada; y las lecturas por rango leen vecinos, así que agruparlos por tiempo y comprimirlos ayuda. Prometheus, por ejemplo, documenta bloques de tiempo con un registro anticipado y una retención configurable.

Según [SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md):

Una métrica con etiquetas no es una serie, es una familia de ellas: cada combinación distinta de valores crea una serie temporal con sus propias muestras. Por eso el costo se calcula multiplicando las cardinalidades (12 rutas por 4 métodos por 5 estados son 240 series) y no sumándolas. Añadir una etiqueta de 40 valores multiplica por 40. La causa es que el almacén guarda cada serie con su propio índice y sus propias muestras. El límite: este cálculo es el máximo; no todas las combinaciones aparecen en el tráfico real, y una etiqueta que depende de otra (el pod depende del servicio) multiplica menos.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md):

La plataforma conserva las muestras crudas de siete días, un resumen por minuto con promedio y máximo durante 90 días y uno por hora durante dos años. Las etiquetas del panel son endpoint, curso y estado; el identificador del estudiante nunca es una etiqueta, sino un campo de los registros.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md)) son:

- **El almacenamiento de la telemetría explota** — causa: etiqueta de valores no acotados (usuario, URL). Corrección: quitar la etiqueta o pasarla a un registro de eventos.
- **Los incidentes breves no aparecen en el panel** — causa: solo se conserva el promedio. Corrección: guardar máximo o un percentil por ventana.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Una métrica con etiquetas no es una serie, es una familia de ellas: cada combinación distinta de valores crea una serie temporal con sus propias muestras. ([SE-P41-C012](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C010](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md), [SE-P29-C012](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Combinación](../c/combinacion.md), [Conjunto](../c/conjunto.md), [Etiqueta](../e/etiqueta.md), [Métrica](../m/metrica.md), [BM25](../b/bm25.md), [Cardinalidad](../c/cardinalidad.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.
- [SE-P41-C003 — Métricas, dimensiones y cardinalidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c003-metricas-dimensiones-y-cardinalidad/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.
- [SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

**También se usa en** (2 clases más lo mencionan; las que más):

[SE-P42-C003](../../../classes/part-42-ingenieria-del-caos/se-p42-c003-inyeccion-de-fallos-de-red-latencia-y-dependencias/README.md), [SE-P29-C002](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c002-relacional-documental-clave-valor-grafos-y-series/README.md).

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

[↑ Glosario](../../README.md) · [← Serialización](./serializacion.md) · [Serverless →](./serverless.md)
