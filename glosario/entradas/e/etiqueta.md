# Etiqueta

[↑ Glosario](../../README.md) · [← ETag](./etag.md) · [Etiqueta alternativa →](./etiqueta-alternativa.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

El programa usa **etiqueta** con dos sentidos distintos. En la cadena de entrega ([SE-P39-C002](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c002-artefactos-repositorios-y-promocion/README.md)), una etiqueta es un nombre legible que apunta a una huella y que normalmente se puede reasignar (por ejemplo, `api:1.4.0`). En aprendizaje automático ([SE-P50-C002](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c002-datos-de-entrenamiento-etiquetas-y-feature-stores/README.md)), la etiqueta es el valor que el modelo debe predecir, con su fuente, su ventana y su retraso. Esta entrada desarrolla ambos y avisa de que no son lo mismo.

## Por qué importa

En entrega, confundir etiqueta con huella permite que «la misma versión» sea contenido distinto en dos momentos. En aprendizaje automático, una etiqueta sin su retraso invita a calcular métricas sobre decisiones que todavía no tienen respuesta y a presentarlas como resultados ([SE-P50-C002](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c002-datos-de-entrenamiento-etiquetas-y-feature-stores/README.md)).

## Cómo funciona

**Sentido de entrega.** Un artefacto es la salida inmutable de un build; su huella es el resultado de aplicarle una función hash, de modo que un solo byte distinto produce otra huella. Un registro de contenedores permite referirse a una imagen por etiqueta (`api:1.4.0`) o por resumen (`api@sha256:…`); solo la segunda es inmutable. La etiqueta es un puntero que alguien puede mover.

**Sentido de datos.** La etiqueta tiene una fuente (de dónde sale la verdad), una ventana (en qué intervalo se observa) y un retraso (cuánto tarda en conocerse).

**Sentido de observabilidad.** En métricas, una etiqueta (o atributo) es un par clave-valor que parte una medición en series distintas. Cada combinación de valores crea una serie nueva, de modo que una etiqueta con muchos valores posibles, como un identificador de estudiante, multiplica el volumen almacenado ([SE-P41-C012](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md)). Allí se mide cuánto crece el costo al añadirla y qué incidentes dejan de verse si se la elimina para ahorrar; la decisión correcta es un presupuesto de cardinalidad, no una prohibición general.

## Ejemplo

[SE-P39-C002](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c002-artefactos-repositorios-y-promocion/README.md): el repositorio de la API de entregas acepta etiquetas de versión una sola vez; integración y preproducción prueban contra la huella, y el despliegue recibe la huella y la configuración por separado.

## Errores y confusiones comunes

- **Un defecto aparece solo en producción.** Se reconstruyó o se movió una etiqueta; corrección ([SE-P39-C002](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c002-artefactos-repositorios-y-promocion/README.md)): desplegar por huella y promover sin reconstruir.
- **Métricas sobre etiquetas que aún no existen.** Se ignora el retraso de la etiqueta.

## Límites y cuándo no aplica

Una etiqueta inmutable por política (aceptada una sola vez) reduce el riesgo, pero la garantía fuerte sigue siendo la huella. En datos, ninguna etiqueta es verdad absoluta: tiene ruido y retraso de su fuente.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C010](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md), [SE-P29-C012](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c012-optimizacion-de-consultas-y-planes-de-ejecucion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Huella](../h/huella.md), [Modelo](../m/modelo.md), [Valor](../v/valor.md), [Ventana](../v/ventana.md), [Artefacto](../a/artefacto.md), [BM25](../b/bm25.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C013 — Series temporales y búsqueda](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.
- [SE-P39-C002 — Artefactos, repositorios y promoción](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c002-artefactos-repositorios-y-promocion/README.md) — [Parte 39](../../../classes/part-39-build-release-y-cadena-de-suministro/README.md), Build, release y cadena de suministro.
- [SE-P50-C002 — Datos de entrenamiento, etiquetas y feature stores](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c002-datos-de-entrenamiento-etiquetas-y-feature-stores/README.md) — [Parte 50](../../../classes/part-50-machine-learning-en-produccion-y-mlops/README.md), Machine learning en producción y MLOps.

**También se usa en** (191 clases más lo mencionan; las que más):

[SE-P33-C011](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c011-taller-desplegar-y-destruir-un-entorno-seguro/README.md), [SE-P50-C008](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c008-monitoreo-deriva-y-reentrenamiento/README.md), [SE-P41-C003](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c003-metricas-dimensiones-y-cardinalidad/README.md), [SE-P50-C007](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c007-despliegue-seguro-de-modelos-shadow-canary-y-rollback/README.md), [SE-P41-C012](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md), [SE-P50-C001](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c001-ciclo-de-vida-de-ml-y-por-que-falla-en-produccion/README.md), [SE-P50-C011](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c011-taller-degradar-y-recuperar-un-modelo/README.md), [SE-P14-C002](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c002-arquitectura-de-informacion-y-navegacion/README.md).

**Aparece en los casos de estudio:** [WhatsApp](../../../casos/exito/whatsapp.md), [Uber](../../../casos/exito/uber.md), [Amazon](../../../casos/exito/amazon.md), [Slack](../../../casos/exito/slack.md), [Shopify](../../../casos/exito/shopify.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Prometheus: nombres de métricas y etiquetas](https://prometheus.io/docs/practices/naming/) — cada combinación de etiquetas es una serie; autoridad: proyecto Prometheus.
- [OCI Distribution Specification](https://github.com/opencontainers/distribution-spec) — referencias por etiqueta y por resumen; autoridad: Open Container Initiative.
- [Prometheus: almacenamiento](https://prometheus.io/docs/prometheus/latest/storage/) — bloques de tiempo, registro anticipado y retención; autoridad: proyecto Prometheus.
- [SQLite: FTS5](https://www.sqlite.org/fts5.html) — tablas virtuales de búsqueda de texto y tokenizador `unicode61`; autoridad: proyecto SQLite.
- [PostgreSQL: búsqueda de texto, introducción](https://www.postgresql.org/docs/current/textsearch-intro.html) — documentos como listas de lexemas normalizados; autoridad: PostgreSQL Global Development Group.

---

[↑ Glosario](../../README.md) · [← ETag](./etag.md) · [Etiqueta alternativa →](./etiqueta-alternativa.md)
