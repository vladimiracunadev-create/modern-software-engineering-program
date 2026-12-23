# Desviación

[↑ Glosario](../../README.md) · [← Despliegue progresivo](./despliegue-progresivo.md) · [Detección de secretos →](./deteccion-de-secretos.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** desarrollada · **Familia:** F — Calidad, seguridad y entrega · **Primera aparición:** [Parte 37](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/README.md)

## Definición

En un estándar de codificación, una **desviación** es una excepción justificada, revisada y registrada de una regla ([SE-P37-C008](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c008-codificacion-segura-misra-y-cert/README.md)). (En estadística, «desviación» designa la dispersión de una medida; aquí es la excepción formal.)

## Por qué importa

Una regla mecánica también se equivoca. Si un aviso no se puede descartar con una justificación revisada, el equipo aprende a ignorar los avisos y la política deja de proteger.

## Cómo funciona

[SE-P37-C008](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c008-codificacion-segura-misra-y-cert/README.md): la regla de recursión marca una función `altura` que recorre un árbol llamándose a sí misma, aunque su profundidad esté acotada y sea analizable. La respuesta no es abandonar la regla sino ajustarla (permitir recursión con una cota declarada y comprobada) o permitir una desviación: una excepción por escrito, con su motivo, su alcance y quién la aprobó. Para bases existentes, la clase propone congelar los avisos conocidos en un archivo, exigir cero avisos nuevos y atacar el archivo por riesgo.

## Ejemplo

[SE-P37-C008](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c008-codificacion-segura-misra-y-cert/README.md): un equipo adopta un estándar y aparecen 4 000 avisos el primer día; en lugar de silenciar la regla más ruidosa, congela la base existente, exige cero avisos nuevos y reduce el archivo empezando por las funciones del limitador.

## Errores y confusiones comunes

Silenciar una regla ruidosa en lugar de desviarse con justificación; desviaciones sin dueño ni alcance.

## Límites y cuándo no aplica

Cuantas más desviaciones, menos vale el estándar; deben revisarse periódicamente.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P35-C006](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md), [SE-P36-C002](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c002-revision-analisis-estatico-y-quality-gates/README.md), [SE-P37-C001](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c001-riesgo-peligro-y-seguridad-funcional-hara-fmea-fta-y-stpa/README.md), [SE-P37-C007](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c007-rtos-y-planificacion-de-tiempo-real/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Excepción](../e/excepcion.md), [Regla](../r/regla.md), [Aserción](../a/asercion.md), [Cota de bucle](../c/cota-de-bucle.md), [Envoltorio de enteros](../e/envoltorio-de-enteros.md), [Estándar de codificación segura](../e/estandar-de-codificacion-segura.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P37-C008 — Codificación segura: MISRA y CERT](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c008-codificacion-segura-misra-y-cert/README.md) — [Parte 37](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/README.md), Sistemas críticos, tiempo real y normas de seguridad.

**También se usa en** (56 clases más lo mencionan; las que más):

[SE-P42-C001](../../../classes/part-42-ingenieria-del-caos/se-p42-c001-principios-de-la-ingenieria-del-caos-estado-estable-e-hipotesis/README.md), [SE-P50-C003](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c003-experimentos-y-entrenamiento-reproducible/README.md), [SE-P24-C001](../../../classes/part-24-software-especializado-y-dominios/se-p24-c001-software-cientifico-y-reproducibilidad/README.md), [SE-P45-C009](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c009-edd-evaluaciones-como-especificacion-y-puerta-de-release/README.md), [SE-P50-C009](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c009-seguridad-y-robustez-de-sistemas-de-ml/README.md), [SE-P11-C006](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c006-experimentos-sesgos-y-causalidad-basica/README.md), [SE-P10-C005](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c005-propuesta-de-valor-y-resultados-deseados/README.md), [SE-P30-C005](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c005-calidad-y-observabilidad-de-datos/README.md).

**Aparece en los casos de estudio:** [Ariane 5, vuelo 501](../../../casos/fallo/ariane-5-vuelo-501.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «Desviaciones».

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Despliegue progresivo](./despliegue-progresivo.md) · [Detección de secretos →](./deteccion-de-secretos.md)
