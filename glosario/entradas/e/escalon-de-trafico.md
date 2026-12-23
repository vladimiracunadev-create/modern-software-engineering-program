# Escalón de tráfico

[↑ Glosario](../../README.md) · [← Escalera de herramientas](./escalera-de-herramientas.md) · [Escáner previo al envío →](./escaner-previo-al-envio.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md)

## Definición

Un **escalón de tráfico** es un despliegue de un cambio a una fracción pequeña y limitada del tráfico ([SE-P50-C007](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c007-despliegue-seguro-de-modelos-shadow-canary-y-rollback/README.md)). El programa lo usa con matices: [SE-P39-C008](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c008-canary-blue-green-y-rollback/README.md) lo describe como el despliegue de una versión nueva a una fracción pequeña del tráfico para compararla con la anterior (el *canary*); [SE-P28-C010](../../../classes/part-28-estilos-arquitectonicos/se-p28-c010-evolucion-y-migracion-entre-estilos/README.md) como la fracción creciente del tráfico dirigida a un sistema nuevo durante una migración.

## Por qué importa

Desplegar a todo el tráfico de golpe convierte cualquier defecto en un incidente completo. Un escalón limita el radio del daño y, a la vez, genera evidencia: se compara la versión nueva con la vigente en condiciones reales. La decisión que cambia es que el avance se decide con datos del escalón, no con la confianza de quien lo desarrolló.

## Cómo funciona

La idea común es servir el cambio a una fracción y comparar una métrica con la de la versión vigente. En [SE-P50-C007](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c007-despliegue-seguro-de-modelos-shadow-canary-y-rollback/README.md) (ML en producción), un *canary* sirve el candidato a una fracción del tráfico y compara una métrica de error con la del modelo vigente. Con etiquetas que tardan siete días, solo se puede medir el error de las decisiones ya etiquetadas, y la potencia depende de cuántas decisiones del segmento afectado hay en la fracción.

El plan de la clase es por etapas. Etapa 1: **sombra** durante 24 horas (el candidato recibe tráfico pero no sirve decisiones), vigilando desacuerdo y tasa de marcados en cuatro segmentos definidos de antemano; regla: pausar si algún segmento se aparta más de 10 puntos. En el ejemplo, la primera noche pausa el plan: en el segmento móvil y nocturno el candidato marca al 4 % frente al 59 % del vigente; el equipo encuentra una anomalía de etiquetado, reentrena y repite. Etapa 2: canary del 5 % durante cinco días con guardas de latencia, errores y marcados por segmento. La sombra no sirve decisiones; el canary las sirve a una fracción.

## Ejemplo

El equipo de *Avisos-ML* pasa por sombra de 24 h y canary del 5 % durante cinco días, con la regla de pausar si un segmento se aparta más de 10 puntos. La sombra detecta una discrepancia en un segmento que el promedio global habría ocultado, y el despliegue se pausa antes de afectar a nadie. Caso de [SE-P50-C007](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c007-despliegue-seguro-de-modelos-shadow-canary-y-rollback/README.md).

## Errores y confusiones comunes

- **Un canary demasiado pequeño**: [SE-P50-C007](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c007-despliegue-seguro-de-modelos-shadow-canary-y-rollback/README.md) advierte que un canary del 1 % por prudencia no tiene potencia para ver una regresión de un segmento minoritario en una semana; ofrece una sensación de seguridad.
- **Mirar solo la métrica global**: un segmento minoritario puede estar roto sin mover el promedio.
- **Confundir sombra con canary**: la sombra no sirve decisiones.
- **No definir antes el criterio de retroceso**.

## Límites y cuándo no aplica

El escalón solo detecta lo que su tamaño y duración le permiten ver: la potencia estadística depende de cuántas observaciones del caso relevante entran en la fracción. No aplica cuando el cambio no se puede servir de forma parcial (una migración de esquema irreversible) o cuando el tráfico es tan pequeño que la fracción no produce evidencia. Y no sustituye las pruebas previas al despliegue.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P27-C008](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c008-fitness-functions-y-arquitectura-evolutiva/README.md), [SE-P28-C004](../../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md), [SE-P28-C009](../../../classes/part-28-estilos-arquitectonicos/se-p28-c009-12-factor-y-aplicaciones-nativas-de-la-nube/README.md), [SE-P35-C003](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c003-integracion-componentes-y-contratos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Versión](../v/version.md), [Abstracción de rama](../a/abstraccion-de-rama.md), [Blue-green](../b/blue-green.md), [Criterio de retroceso](../c/criterio-de-retroceso.md), [Estrangulamiento](./estrangulamiento.md), [Expandir, migrar y contraer](./expandir-migrar-y-contraer.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P28-C010 — Evolución y migración entre estilos](../../../classes/part-28-estilos-arquitectonicos/se-p28-c010-evolucion-y-migracion-entre-estilos/README.md) — [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md), Estilos arquitectónicos.
- [SE-P39-C008 — Canary, blue-green y rollback](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c008-canary-blue-green-y-rollback/README.md) — [Parte 39](../../../classes/part-39-build-release-y-cadena-de-suministro/README.md), Build, release y cadena de suministro.
- [SE-P50-C007 — Despliegue seguro de modelos: shadow, canary y rollback](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c007-despliegue-seguro-de-modelos-shadow-canary-y-rollback/README.md) — [Parte 50](../../../classes/part-50-machine-learning-en-produccion-y-mlops/README.md), Machine learning en producción y MLOps.

**También se usa en** (6 clases más lo mencionan; las que más):

[SE-P50-C012](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c012-proyecto-sistema-de-ml-operable-con-evidencia/README.md), [SE-P39-C007](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c007-feature-flags-y-entrega-progresiva/README.md), [SE-P39-C009](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c009-instaladores-paquetes-y-actualizaciones/README.md), [SE-P23-C009](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c009-criptografia-poscuantica-y-migracion/README.md), [SE-P50-C006](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c006-servir-modelos-latencia-lotes-y-gpu/README.md), [SE-P50-C008](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c008-monitoreo-deriva-y-reentrenamiento/README.md).

**Aparece en los casos de estudio:** [Knight Capital](../../../casos/fallo/knight-capital.md), [HealthCare.gov](../../../casos/fallo/healthcare-gov.md), [Caída global de Meta](../../../casos/fallo/meta-2021.md), [CrowdStrike](../../../casos/fallo/crowdstrike.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «canary».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Fowler, «CanaryRelease»](https://martinfowler.com/bliki/CanaryRelease.html) — despliegue progresivo; autoridad: autor del texto.
- [Fowler, «BlueGreenDeployment»](https://martinfowler.com/bliki/BlueGreenDeployment.html) — dos entornos y cambio de tráfico; autoridad: autor del texto.
- [Google SRE Workbook: Canarying Releases](https://sre.google/workbook/canarying-releases/) — diseño de un canario; autoridad: Google, libro de ingeniería de confiabilidad.
- [Fowler, «ParallelChange»](https://martinfowler.com/bliki/ParallelChange.html) — expandir, migrar y contraer; autoridad: autor del texto.
- [Google SRE: Release Engineering](https://sre.google/sre-book/release-engineering/) — entrega y retroceso; autoridad: Google.

---

[↑ Glosario](../../README.md) · [← Escalera de herramientas](./escalera-de-herramientas.md) · [Escáner previo al envío →](./escaner-previo-al-envio.md)
