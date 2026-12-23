# Paridad demográfica

[↑ Glosario](../../README.md) · [← Paridad de entornos](./paridad-de-entornos.md) · [Paridad entre ambientes →](./paridad-entre-ambientes.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 50](../../../classes/part-50-machine-learning-en-produccion-y-mlops/README.md)

## Definición

Igualdad de la tasa de marcados entre grupos.

Definición de trabajo de [SE-P50-C004 — Evaluación, sesgos y validación de modelos](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c004-evaluacion-sesgos-y-validacion-de-modelos/README.md).

## Por qué importa

La clase donde se define, [SE-P50-C004 — Evaluación, sesgos y validación de modelos](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c004-evaluacion-sesgos-y-validacion-de-modelos/README.md), existe con este propósito: la clase existe para que evalúes un modelo con la pregunta correcta, que no es «¿qué puntuación saca?» sino «¿qué decisiones tomará, a quién afectan y cuánto cuesta equivocarse en cada sentido?».

## Cómo funciona

Según [SE-P50-C004 — Evaluación, sesgos y validación de modelos](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c004-evaluacion-sesgos-y-validacion-de-modelos/README.md):

Hay varias definiciones: igualar la tasa de marcados (paridad demográfica), igualar el recall (igualdad de oportunidad, de Hardt y colegas), igualar recall y falsas alarmas, o que las probabilidades signifiquen lo mismo en cada grupo (calibración por grupo). Kleinberg y colegas demostraron que, cuando las prevalencias difieren, no se pueden cumplir a la vez la calibración y la igualdad de las tasas de error, salvo en casos triviales. En el laboratorio de `SE-P50-C010`, que usa el mismo generador con una brecha de grupo mayor, igualar la tasa de marcados con un umbral distinto por grupo (0,400 y 0,408) dejó el recall en 0,655 para el grupo 0 y 0,583 para el grupo 1, y la precisión en 0,600 y 0,733: igualar una cosa no iguala las otras.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P50-C004 — Evaluación, sesgos y validación de modelos](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c004-evaluacion-sesgos-y-validacion-de-modelos/README.md):

*Escenario ilustrativo: las cifras y los resultados que aparecen en este ejemplo son supuestos de la narración, no mediciones.*

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P50-C004 — Evaluación, sesgos y validación de modelos](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c004-evaluacion-sesgos-y-validacion-de-modelos/README.md)) son: El modelo, el grupo, la prevalencia y los costos son construcciones del autor sobre datos sintéticos; las cifras muestran mecanismos (la exactitud engaña, el umbral depende del costo, la calibración se rompe, las definiciones de equidad compiten, el intervalo depende de la muestra) y no el desempeño de ningún sistema real. No se evaluó ninguna biblioteca de equidad.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P35-C001](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c001-calidad-por-riesgo-y-proposito-de-las-pruebas/README.md), [SE-P36-C001](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c001-modelos-de-calidad-y-atributos-medibles/README.md), [SE-P50-C003](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c003-experimentos-y-entrenamiento-reproducible/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [AUC](../a/auc.md), [Calibración](../c/calibracion.md), [ECE](../e/ece.md), [FPR](../f/fpr.md), [Igualdad de oportunidad](../i/igualdad-de-oportunidad.md), [Incertidumbre](../i/incertidumbre.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P50-C004 — Evaluación, sesgos y validación de modelos](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c004-evaluacion-sesgos-y-validacion-de-modelos/README.md) — [Parte 50](../../../classes/part-50-machine-learning-en-produccion-y-mlops/README.md), Machine learning en producción y MLOps.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Paridad de entornos](./paridad-de-entornos.md) · [Paridad entre ambientes →](./paridad-entre-ambientes.md)
