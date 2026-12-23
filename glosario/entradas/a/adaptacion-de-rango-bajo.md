# Adaptación de rango bajo

[↑ Glosario](../../README.md) · [← Acuse](./acuse.md) · [Adaptador →](./adaptador.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 50](../../../classes/part-50-machine-learning-en-produccion-y-mlops/README.md)

## Definición

Ajuste que congela los pesos y entrena matrices de rango bajo añadidas a las capas.

Definición de trabajo de [SE-P50-C005 — Ajuste fino, adaptación y costo](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c005-ajuste-fino-adaptacion-y-costo/README.md).

## Por qué importa

En [SE-P50-C005 — Ajuste fino, adaptación y costo](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c005-ajuste-fino-adaptacion-y-costo/README.md), el tema «Adaptación de rango bajo» importa porque reduce parámetros entrenables y almacenamiento por variante.

## Cómo funciona

Según [SE-P50-C005 — Ajuste fino, adaptación y costo](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c005-ajuste-fino-adaptacion-y-costo/README.md):

Ajustar todos los parámetros de un modelo grande exige guardar un gradiente y un estado del optimizador por cada uno y una copia del modelo por variante. La adaptación de rango bajo (LoRA) congela los pesos y entrena, para una capa de dimensiones d por k, dos matrices de rango r: una de d por r y otra de r por k, con r mucho menor que d y k. Para una capa de 4 096 por 4 096 (16 777 216 parámetros), el rango 4 entrena 32 768 (0,20 %), el 8 entrena 65 536 (0,39 %), el 16 entrena 131 072 (0,78 %) y el 64 entrena 524 288 (3,12 %). Cada variante necesita guardar solo esas matrices, no una copia del modelo.

## Ejemplo

Ejemplo de [SE-P50-C005 — Ajuste fino, adaptación y costo](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c005-ajuste-fino-adaptacion-y-costo/README.md) (sección «Ejemplo mínimo»):

El conteo de parámetros de una adaptación de rango bajo en tres líneas:

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P50-C005 — Ajuste fino, adaptación y costo](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c005-ajuste-fino-adaptacion-y-costo/README.md)) son: El modelo base, las dos poblaciones y las cantidades de datos son construcciones del autor sobre un modelo lineal; las cifras de parámetros y de cómputo para modelos grandes son aritmética con una regla publicada y un rendimiento supuesto, no mediciones. No se ajustó ningún modelo de lenguaje ni se usó acelerador. El siguiente paso, `SE-P50-C006`, se ocupa de servir el modelo elegido: latencia, lotes y aceleradores.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P46-C001](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c001-capacidades-y-limites-de-los-modelos-generativos/README.md), [SE-P46-C009](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c009-evals-de-exactitud-utilidad-costo-y-latencia/README.md), [SE-P50-C003](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c003-experimentos-y-entrenamiento-reproducible/README.md), [SE-P50-C004](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c004-evaluacion-sesgos-y-validacion-de-modelos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Ajuste](./ajuste.md), [Capa](../c/capa.md), [Matriz](../m/matriz.md), [Peso](../p/peso.md), [Ajuste fino](./ajuste-fino.md), [Cómputo de entrenamiento](../c/computo-de-entrenamiento.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P50-C005 — Ajuste fino, adaptación y costo](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c005-ajuste-fino-adaptacion-y-costo/README.md) — [Parte 50](../../../classes/part-50-machine-learning-en-produccion-y-mlops/README.md), Machine learning en producción y MLOps.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P49-C009](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c009-evals-y-llmops-de-sistemas-con-llm/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «LoRA».

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Acuse](./acuse.md) · [Adaptador →](./adaptador.md)
