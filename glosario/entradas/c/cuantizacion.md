# Cuantización

[↑ Glosario](../../README.md) · [← Cuantificador](./cuantificador.md) · [Cuarentena →](./cuarentena.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 50](../../../classes/part-50-machine-learning-en-produccion-y-mlops/README.md)

## Definición

Representación de pesos con menos bits.

Definición de trabajo de [SE-P50-C006 — Servir modelos: latencia, lotes y GPU](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c006-servir-modelos-latencia-lotes-y-gpu/README.md).

## Por qué importa

La clase donde se define, [SE-P50-C006 — Servir modelos: latencia, lotes y GPU](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c006-servir-modelos-latencia-lotes-y-gpu/README.md), existe con este propósito: la clase existe para que dimensiones el servicio de un modelo con mediciones y no con la ficha del hardware.

## Cómo funciona

Según [SE-P50-C006 — Servir modelos: latencia, lotes y GPU](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c006-servir-modelos-latencia-lotes-y-gpu/README.md):

Reducir los bits de los pesos disminuye memoria y, en hardware adecuado, el tiempo. En el modelo lineal de *Avisos-ML* con seis pesos, pasar de 64 bits (48 bytes) a 16 bits (12 bytes) o a enteros de 8 bits con escala (6 bytes) mantuvo el AUC en 0,862 y movió la salida en promedio 0,00035 y 0,0071. En un modelo de lenguaje, la cuantización a pocos bits reduce memoria de forma importante y su efecto en la calidad se mide con la evaluación de la tarea (`SE-P46-C009`); la fuente citada reporta pérdidas pequeñas en los modelos y las tareas que estudió, y eso no se traslada sin medirlo. La decisión de precisión se toma con la misma evaluación de `SE-P50-C004`, no con la del tamaño del archivo.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P50-C006 — Servir modelos: latencia, lotes y GPU](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c006-servir-modelos-latencia-lotes-y-gpu/README.md):

*Escenario ilustrativo: las cifras y los resultados que aparecen en este ejemplo son supuestos de la narración, no mediciones.*

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- En un modelo de lenguaje, la cuantización a pocos bits reduce memoria de forma importante y su efecto en la calidad se mide con la evaluación de la tarea (`SE-P46-C009`); la fuente citada reporta pérdidas pequeñas en los modelos y las tareas que estudió, y eso no se traslada sin medirlo. ([SE-P50-C006](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c006-servir-modelos-latencia-lotes-y-gpu/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P36-C004](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c004-latencia-throughput-saturacion-y-capacidad/README.md), [SE-P36-C005](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c005-perfiles-benchmarks-y-errores-de-medicion/README.md), [SE-P36-C006](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c006-timeouts-retries-backoff-y-jitter/README.md), [SE-P36-C007](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c007-circuit-breakers-bulkheads-y-degradacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Peso](../p/peso.md), [Representación](../r/representacion.md), [Acelerador](../a/acelerador.md), [Arranque en frío](../a/arranque-en-frio.md), [Latencia](../l/latencia.md), [Lote](../l/lote.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P50-C006 — Servir modelos: latencia, lotes y GPU](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c006-servir-modelos-latencia-lotes-y-gpu/README.md) — [Parte 50](../../../classes/part-50-machine-learning-en-produccion-y-mlops/README.md), Machine learning en producción y MLOps.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P22-C002](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c002-microcontroladores-perifericos-y-buses/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Cuantificador](./cuantificador.md) · [Cuarentena →](./cuarentena.md)
