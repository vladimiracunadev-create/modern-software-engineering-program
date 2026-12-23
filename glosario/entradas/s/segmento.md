# Segmento

[↑ Glosario](../../README.md) · [← Segmentación por necesidad](./segmentacion-por-necesidad.md) · [Segmento inicial →](./segmento-inicial.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** desarrollada · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

En monitoreo y despliegue de modelos, un **segmento** es una subpoblación definida de antemano que se vigila por separado ([SE-P50-C007](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c007-despliegue-seguro-de-modelos-shadow-canary-y-rollback/README.md)).

## Por qué importa

Un indicador global puede mejorar mientras un grupo empeora. [SE-P50-C007](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c007-despliegue-seguro-de-modelos-shadow-canary-y-rollback/README.md) lo muestra: el Brier global dice que el candidato mejora (0,163 a 0,159) mientras el AUC baja (0,837 a 0,819), y el daño se concentra en un segmento.

## Cómo funciona

El modelo vigente es una regresión logística entrenada con 8 000 filas del periodo antiguo; el candidato es un boosting entrenado con 40 000 filas del periodo reciente, en el que una anomalía de etiquetado registró como puntual el 60 % de las entregas tardías del segmento que usa móvil y entrega de noche. Al medir por segmento, el candidato empeora en el segmento móvil y nocturno aunque mejore en el total. El plan de despliegue vigila segmentos definidos antes de empezar.

## Ejemplo

[SE-P50-C007](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c007-despliegue-seguro-de-modelos-shadow-canary-y-rollback/README.md): en la etapa de sombra de 24 horas, se vigila el desacuerdo y la tasa de marcados en cuatro segmentos (dispositivo y franja horaria); la regla es pausar si alguno se aparta más de 10 puntos. La primera noche, en el segmento móvil y nocturno el candidato marca al 4 % frente al 59 % del vigente: el plan se pausa y se descubre el problema de etiquetado.

## Errores y confusiones comunes

Definir los segmentos después de ver los resultados; vigilar solo agregados.

## Límites y cuándo no aplica

Demasiados segmentos producen alarmas por azar; deben elegirse por razón de negocio o de riesgo.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C009](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c009-backups-restauracion-y-pruebas-de-recuperacion/README.md), [SE-P29-C011](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c011-almacenamiento-interno-b-trees-lsm-y-wal/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Archivo de transacciones](../a/archivo-de-transacciones.md), [Almacén](../a/almacen.md), [Plazo](../p/plazo.md), [Transacción](../t/transaccion.md), [Copia base](../c/copia-base.md), [Desfase de reloj](../d/desfase-de-reloj.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C014 — Recuperación a un punto en el tiempo](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.
- [SE-P50-C007 — Despliegue seguro de modelos: shadow, canary y rollback](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c007-despliegue-seguro-de-modelos-shadow-canary-y-rollback/README.md) — [Parte 50](../../../classes/part-50-machine-learning-en-produccion-y-mlops/README.md), Machine learning en producción y MLOps.

**También se usa en** (67 clases más lo mencionan; las que más):

[SE-P10-C006](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c006-segmentacion-mercado-y-alternativas-existentes/README.md), [SE-P11-C004](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c004-metricas-de-adopcion-retencion-y-tarea-util/README.md), [SE-P36-C010](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c010-calidad-de-experiencia-y-presupuestos/README.md), [SE-P50-C012](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c012-proyecto-sistema-de-ml-operable-con-evidencia/README.md), [SE-P47-C005](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c005-agentes-herramientas-permisos-y-limites-de-autoridad/README.md), [SE-P23-C009](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c009-criptografia-poscuantica-y-migracion/README.md), [SE-P34-C007](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c007-precios-empaquetado-y-limites-por-plan/README.md), [SE-P10-C002](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c002-usuarios-actores-trabajos-y-contextos/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md), [WhatsApp](../../../casos/exito/whatsapp.md), [Uber](../../../casos/exito/uber.md), [Mercado Libre](../../../casos/exito/mercado-libre.md), [Amazon](../../../casos/exito/amazon.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [PostgreSQL: archivado continuo y recuperación a un punto en el tiempo](https://www.postgresql.org/docs/current/continuous-archiving.html) — copia base más archivo y objetivos de recuperación; autoridad: PostgreSQL Global Development Group.
- [PostgreSQL: WAL — introducción](https://www.postgresql.org/docs/current/wal-intro.html) — el registro anticipado reconstruye el estado; autoridad: PostgreSQL Global Development Group.
- [PostgreSQL: configuración del WAL](https://www.postgresql.org/docs/current/runtime-config-wal.html) — `archive_timeout` y archivado; autoridad: PostgreSQL Global Development Group.
- [SQLite: API de copia en línea](https://www.sqlite.org/backup.html) — copia consistente de una base en uso; autoridad: proyecto SQLite.
- [SQLite: registro de escritura anticipada](https://www.sqlite.org/wal.html) — marcos y puntos de control; autoridad: proyecto SQLite.

---

[↑ Glosario](../../README.md) · [← Segmentación por necesidad](./segmentacion-por-necesidad.md) · [Segmento inicial →](./segmento-inicial.md)
