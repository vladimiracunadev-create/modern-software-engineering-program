# Corrida

[↑ Glosario](../../README.md) · [← Correlación entre comprobaciones](./correlacion-entre-comprobaciones.md) · [Corriente media →](./corriente-media.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** desarrollada · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 50](../../../classes/part-50-machine-learning-en-produccion-y-mlops/README.md)

## Definición

Una **corrida** (de entrenamiento) es una ejecución de entrenamiento con datos, configuración, semilla y entorno determinados ([SE-P50-C003](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c003-experimentos-y-entrenamiento-reproducible/README.md)).

## Por qué importa

Si no se puede reconstruir una corrida, no se puede explicar por qué un modelo es como es ni comparar dos modelos con honestidad. El costo de guardar el registro es despreciable frente al de no poder reconstruirlo.

## Cómo funciona

[SE-P50-C003](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c003-experimentos-y-entrenamiento-reproducible/README.md) la describe como una función de cinco cosas: los datos (filas y orden), las etiquetas, la configuración (hiperparámetros, preprocesamiento), el generador aleatorio con su semilla y el entorno (versiones de las bibliotecas, sistema operativo, hilos). Si una cambia, el modelo puede cambiar. Reproducir significa poder fijar las cinco y comprobarlo; por eso el registro guarda una huella de los datos y las etiquetas, una huella de la configuración serializada, la semilla, las versiones y el valor de la métrica. En el laboratorio, ese registro ocupa 209 bytes.

## Ejemplo

[SE-P50-C003](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c003-experimentos-y-entrenamiento-reproducible/README.md): el equipo de *Avisos-ML* promueve un candidato solo si, sobre cinco muestras de entrenamiento y tres semillas por muestra, su AUC pareado mejora en promedio y el intervalo de las diferencias no incluye el cero. Una tarea de integración continua falla si falta el `run.json` con las huellas. Un cambio con un AUC un punto mayor en una sola corrida es rechazado: la diferencia pareada no supera el ruido.

## Errores y confusiones comunes

Comparar dos modelos con una corrida cada uno: la variación por semilla puede explicar la diferencia. No registrar el orden de las filas.

## Límites y cuándo no aplica

La reproducibilidad exacta puede romperse por hardware o bibliotecas no deterministas aunque las cinco cosas se fijen; en ese caso se compara con repeticiones y se reporta dispersión.

## Relación con otros conceptos

- **Prerrequisito:** [Semilla](../s/semilla.md).
- **Ver también:** [Entorno](../e/entorno.md), [Comparación pareada](./comparacion-pareada.md), [Dispersión](../d/dispersion.md), [Huella](../h/huella.md), [Optimismo de la selección](../o/optimismo-de-la-seleccion.md), [Registro de modelos](../r/registro-de-modelos.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P50-C003 — Experimentos y entrenamiento reproducible](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c003-experimentos-y-entrenamiento-reproducible/README.md) — [Parte 50](../../../classes/part-50-machine-learning-en-produccion-y-mlops/README.md), Machine learning en producción y MLOps.

**También se usa en** (42 clases más lo mencionan; las que más):

[SE-P45-C009](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c009-edd-evaluaciones-como-especificacion-y-puerta-de-release/README.md), [SE-P04-C010](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c010-resolucion-sistematica-y-registro-de-hipotesis/README.md), [SE-P12-C011](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c011-taller-reparar-requisitos-no-verificables/README.md), [SE-P47-C003](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c003-implementacion-analisis-y-convergencia-contra-spec/README.md), [SE-P35-C010](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c010-flakiness-diagnostico-y-mantenimiento/README.md), [SE-P24-C012](../../../classes/part-24-software-especializado-y-dominios/se-p24-c012-proyecto-diseno-profundo-de-un-dominio-elegido/README.md), [SE-P13-C003](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c003-contratos-invariantes-y-diseno-por-contrato/README.md), [SE-P32-C006](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c006-consistencia-disponibilidad-y-particiones/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Correlación entre comprobaciones](./correlacion-entre-comprobaciones.md) · [Corriente media →](./corriente-media.md)
