# Pirámide de pruebas

[↑ Glosario](../../README.md) · [← Pipeline](./pipeline.md) · [Pivote →](./pivote.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Idea de equilibrar muchas pruebas rápidas de bajo nivel con pocas lentas de alto nivel.

Definición de trabajo de [SE-P20-C017 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md).

## Por qué importa

La clase donde se define, [SE-P20-C017 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md), existe con este propósito: la clase existe para que dejes de medir una suite de pruebas por cuántas pruebas tiene o cuántas líneas ejecuta, y empieces a medirla por los defectos que detecta.

## Cómo funciona

Según [SE-P20-C017 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md):

Las pruebas rápidas y numerosas de bajo nivel (el manejador sin red) se combinan con pocas pruebas de integración y de extremo a extremo, más lentas y frágiles, según la idea de la pirámide de pruebas; las de contrato cubren las fronteras entre servicios sin levantar todo el sistema. La proporción depende del costo de cada tipo en el servicio concreto y se decide con datos: qué defectos escaparon a producción y qué prueba los habría detectado.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P20-C017 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md):

La plataforma organiza sus pruebas de API en cuatro capas: ejemplos que documentan el uso, bordes escritos para cada regla de validación, propiedades que comprueban que ninguna entrada inválida devuelve 2xx y que toda válida se puede repetir con 409, y una comprobación del esquema de cada respuesta contra el contrato. Una vez por trimestre, y antes de un cambio grande, se introducen defectos en el manejador y se mira cuáles sobreviven. Cada prueba construye sus datos y se ejecuta en un orden aleatorio en la integración continua.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P20-C017 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md)) son:

- **La suite pasa y el defecto llega a producción** — causa: se mide cobertura, no detección. Corrección: introducir defectos y revisar los supervivientes.
- **Un límite se desplaza sin que falle nada** — causa: faltan pruebas de borde. Corrección: probar el valor límite y el siguiente.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Las pruebas rápidas y numerosas de bajo nivel (el manejador sin red) se combinan con pocas pruebas de integración y de extremo a extremo, más lentas y frágiles, según la idea de la pirámide de pruebas; las de contrato cubren las fronteras entre servicios sin levantar todo el sistema. ([SE-P20-C017](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C004](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c004-validacion-errores-y-contratos-consistentes/README.md), [SE-P20-C005](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c005-autenticacion-autorizacion-y-contexto/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Aislamiento](../a/aislamiento.md), [Aislamiento de datos](../a/aislamiento-de-datos.md), [Defectos introducidos](../d/defectos-introducidos.md), [Invariante](../i/invariante.md), [Mutante equivalente](../m/mutante-equivalente.md), [No determinismo](../n/no-determinismo.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C017 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

**También se usa en** (2 clases más lo mencionan; las que más):

[SE-P35-C012](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c012-proyecto-estrategia-ejecutable-por-riesgo/README.md), [SE-P35-C001](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c001-calidad-por-riesgo-y-proposito-de-las-pruebas/README.md).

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

[↑ Glosario](../../README.md) · [← Pipeline](./pipeline.md) · [Pivote →](./pivote.md)
