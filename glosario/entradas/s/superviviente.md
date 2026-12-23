# Superviviente

[↑ Glosario](../../README.md) · [← Supervisión humana](./supervision-humana.md) · [Suposición →](./suposicion.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Mutante que ninguna prueba de la suite detecta.

Definición de trabajo de [SE-P20-C017 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md).

## Por qué importa

La clase donde se define, [SE-P20-C017 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md), existe con este propósito: la clase existe para que dejes de medir una suite de pruebas por cuántas pruebas tiene o cuántas líneas ejecuta, y empieces a medirla por los defectos que detecta.

## Cómo funciona

Según [SE-P20-C017 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md):

**Cómo leer la figura.** Cada barra es una suite y su longitud, los defectos detectados de catorce. El único superviviente de las propiedades, aceptar un curso inexistente, es un **mutante equivalente**: la comprobación de matrícula, que va después, ya devuelve 404 para un curso que no existe, así que el comportamiento observable no cambia. Las propiedades logran 13 porque generan combinaciones que los ejemplos no escribieron, y la unión de bordes y contrato llega a la misma cifra con mucho menos trabajo de ejecución. **Dónde deja de valer:** catorce defectos escritos por el autor sobre un manejador de 38 líneas no son una muestra de los defectos reales; la ordenación de las suites es robusta a estos defectos, no a otros.

Según [SE-P20-C017 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md):

No hay un número universal. La puntuación sirve para encontrar comprobaciones que faltan, no como umbral de aprobación; un servicio con riesgos altos puede exigir revisar cada superviviente y uno de bajo riesgo, aceptar varios.

## Ejemplo

Ejemplo de [SE-P20-C017 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md) (sección «Preguntas frecuentes»):

No hay un número universal. La puntuación sirve para encontrar comprobaciones que faltan, no como umbral de aprobación; un servicio con riesgos altos puede exigir revisar cada superviviente y uno de bajo riesgo, aceptar varios.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **La suite pasa y el defecto llega a producción** — causa: se mide cobertura, no detección. Corrección: introducir defectos y revisar los supervivientes. ([SE-P20-C017](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md))
- **Se persigue un superviviente imposible** — causa: mutante equivalente. Corrección: demostrar la equivalencia y, si procede, quitar la comprobación sobrante. ([SE-P20-C017](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- El único superviviente de las propiedades, aceptar un curso inexistente, es un **mutante equivalente**: la comprobación de matrícula, que va después, ya devuelve 404 para un curso que no existe, así que el comportamiento observable no cambia. ([SE-P20-C017](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md))
- La puntuación sirve para encontrar comprobaciones que faltan, no como umbral de aprobación; un servicio con riesgos altos puede exigir revisar cada superviviente y uno de bajo riesgo, aceptar varios. ([SE-P20-C017](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C004](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c004-validacion-errores-y-contratos-consistentes/README.md), [SE-P20-C005](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c005-autenticacion-autorizacion-y-contexto/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Defectos introducidos](../d/defectos-introducidos.md), [Aislamiento](../a/aislamiento.md), [Aislamiento de datos](../a/aislamiento-de-datos.md), [Invariante](../i/invariante.md), [Mutante equivalente](../m/mutante-equivalente.md), [No determinismo](../n/no-determinismo.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C017 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

**También se usa en** (11 clases más lo mencionan; las que más):

[SE-P35-C006](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md), [SE-P35-C002](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c002-pruebas-unitarias-y-diseno-testable/README.md), [SE-P13-C011](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c011-taller-convertir-intencion-en-contrato-comprobable/README.md), [SE-P11-C012](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c012-proyecto-caso-de-viabilidad-tecnico-economica/README.md), [SE-P11-C005](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c005-telemetria-de-producto-y-consentimiento/README.md), [SE-P11-C011](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c011-taller-disenar-un-arbol-de-metricas/README.md), [SE-P22-C001](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c001-hardware-firmware-y-software-embebido/README.md), [SE-P35-C011](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c011-taller-demostrar-que-una-prueba-detecta-defectos/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Hypothesis: documentation](https://hypothesis.readthedocs.io/en/latest/) — pruebas basadas en propiedades en Python; autoridad: proyecto Hypothesis.
- [Schemathesis: documentation](https://schemathesis.readthedocs.io/en/stable/) — pruebas de una API generadas desde su esquema; autoridad: proyecto Schemathesis.
- [Pact: documentation](https://docs.pact.io/) — pruebas de contrato dirigidas por el consumidor; autoridad: proyecto Pact.
- [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) — proporción entre pruebas de distinto nivel y pruebas de contrato; autoridad: Martin Fowler (artículo técnico, no norma).
- [Eradicating Non-Determinism in Tests](https://martinfowler.com/articles/nonDeterminism.html) — causas de pruebas no deterministas; autoridad: Martin Fowler (artículo técnico, no norma).

---

[↑ Glosario](../../README.md) · [← Supervisión humana](./supervision-humana.md) · [Suposición →](./suposicion.md)
