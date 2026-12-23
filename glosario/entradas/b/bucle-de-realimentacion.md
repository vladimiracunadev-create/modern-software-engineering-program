# Bucle de realimentación

[↑ Glosario](../../README.md) · [← Bucle de juego](./bucle-de-juego.md) · [Bucle de reconciliación →](./bucle-de-reconciliacion.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 50](../../../classes/part-50-machine-learning-en-produccion-y-mlops/README.md)

## Definición

Efecto por el cual las decisiones del modelo alteran los datos con que se reentrenará.

Definición de trabajo de [SE-P50-C001 — Ciclo de vida de ML y por qué falla en producción](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c001-ciclo-de-vida-de-ml-y-por-que-falla-en-produccion/README.md).

## Por qué importa

En [SE-P50-C001 — Ciclo de vida de ML y por qué falla en producción](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c001-ciclo-de-vida-de-ml-y-por-que-falla-en-produccion/README.md), el tema «Bucle de realimentación» importa porque contamina las etiquetas del próximo entrenamiento.

## Cómo funciona

[SE-P50-C001 — Ciclo de vida de ML y por qué falla en producción](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c001-ciclo-de-vida-de-ml-y-por-que-falla-en-produccion/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: consulta la clase para el mecanismo completo.

## Ejemplo

Caso medido en la sección «El bucle de realimentación» de [SE-P50-C001 — Ciclo de vida de ML y por qué falla en producción](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c001-ciclo-de-vida-de-ml-y-por-que-falla-en-produccion/README.md):

El modelo marcó al 18,0 % de los estudiantes (5 408 de 30 000) y a esos se les envió un recordatorio. Se supuso que el recordatorio reduce a la mitad la probabilidad de entregar tarde. Entre los marcados, la tasa real de entrega tardía sin recordatorio era del 68,1 %; la tasa observada después del recordatorio fue del 34,0 %. Si el equipo reentrena con las etiquetas observadas, el modelo aprende que los marcados casi nunca llegan tarde.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P50-C001 — Ciclo de vida de ML y por qué falla en producción](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c001-ciclo-de-vida-de-ml-y-por-que-falla-en-produccion/README.md)) son: Las cuatro fallas, su magnitud, el efecto del recordatorio y la regla son construcciones del autor sobre datos sintéticos; los números muestran que las causas son distintas y que el bucle existe, no su frecuencia en ningún sistema real. No se evaluó ninguna plataforma de MLOps. El siguiente paso, `SE-P50-C002`, abre el primer eslabón: cómo se construyen los datos, las etiquetas y las características para que no mientan.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P36-C001](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c001-modelos-de-calidad-y-atributos-medibles/README.md), [SE-P41-C005](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c005-sli-slo-sla-y-presupuestos-de-error/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Efecto](../e/efecto.md), [Modelo](../m/modelo.md), [Ciclo de vida](../c/ciclo-de-vida.md), [Deriva de concepto](../d/deriva-de-concepto.md), [Deriva de covariables](../d/deriva-de-covariables.md), [Grupo de control](../g/grupo-de-control.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P50-C001 — Ciclo de vida de ML y por qué falla en producción](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c001-ciclo-de-vida-de-ml-y-por-que-falla-en-produccion/README.md) — [Parte 50](../../../classes/part-50-machine-learning-en-produccion-y-mlops/README.md), Machine learning en producción y MLOps.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Bucle de juego](./bucle-de-juego.md) · [Bucle de reconciliación →](./bucle-de-reconciliacion.md)
