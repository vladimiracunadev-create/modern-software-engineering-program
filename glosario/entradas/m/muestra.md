# Muestra

[↑ Glosario](../../README.md) · [← Muerte por excepción](./muerte-por-excepcion.md) · [Muestreo →](./muestreo.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

Par (marca de tiempo, valor) de una serie temporal.

Definición de trabajo de [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md).

## Por qué importa

La clase donde se define, [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md), existe con este propósito: la clase existe para que reconozcas cuándo una carga deja de encajar en tablas ordinarias con índices por valor y necesita una estructura pensada para ella: las series temporales (muchas muestras ordenadas por tiempo que casi nunca se modifican) y la búsqueda de texto (encontrar documentos por las palabras que contienen).

## Cómo funciona

Según [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md):

Una marca de tiempo de 64 bits ocupa 8 bytes, pero la diferencia con la anterior suele ser siempre la misma. Si el intervalo es de 10 segundos, la diferencia de diferencias (delta de delta) vale cero casi siempre y puede escribirse con un bit. Un valor que varía poco respecto al anterior también se escribe como diferencia, en pocos bytes. La razón de que funcione es que se codifica la regularidad, no el dato; el costo es que la serie irregular o aleatoria pierde esa ventaja. En el experimento, con 10 000 puntos (algo menos por un 1 % de muestras ausentes), un punto crudo ocupa 16 bytes.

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

Lo que las clases dicen sobre dónde deja de valer este término:

- **Dónde deja de valer:** picos de una sola muestra de 10 s sobre ruido pequeño; un incidente más largo o más fuerte sí lo vería el promedio, y los umbrales y picos son un supuesto del autor. ([SE-P29-C013](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md))
- **Síntoma:** el panel no muestra ninguno y el equipo concluye que no hubo incidentes. ([SE-P29-C013](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C010](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md), [SE-P29-C012](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Serie temporal](../s/serie-temporal.md), [Valor](../v/valor.md), [BM25](../b/bm25.md), [Cardinalidad](../c/cardinalidad.md), [Delta de delta](../d/delta-de-delta.md), [Etiqueta](../e/etiqueta.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

**También se usa en** (539 clases más lo mencionan; las que más):

[SE-P27-C008](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c008-fitness-functions-y-arquitectura-evolutiva/README.md), [SE-P15-C009](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c009-metricas-de-flujo-calidad-y-resultados/README.md), [SE-P22-C009](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c009-edge-gateways-y-procesamiento-local/README.md), [SE-P38-C010](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c010-cumplimiento-evidencia-y-limites-legales/README.md), [SE-P46-C001](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c001-capacidades-y-limites-de-los-modelos-generativos/README.md), [SE-P24-C005](../../../classes/part-24-software-especializado-y-dominios/se-p24-c005-graficos-audio-xr-y-experiencias-inmersivas/README.md), [SE-P50-C004](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c004-evaluacion-sesgos-y-validacion-de-modelos/README.md), [SE-P29-C015](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c015-taller-corregir-una-migracion-peligrosa/README.md).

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

[↑ Glosario](../../README.md) · [← Muerte por excepción](./muerte-por-excepcion.md) · [Muestreo →](./muestreo.md)
