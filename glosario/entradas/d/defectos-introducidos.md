# Defectos introducidos

[↑ Glosario](../../README.md) · [← Defecto sembrado](./defecto-sembrado.md) · [Defensa en profundidad →](./defensa-en-profundidad.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** C — Producto, requisitos y especificación · **Primera aparición:** [Parte 11](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/README.md)

## Definición

Copia del código con un cambio pequeño y plausible.

Definición de trabajo de [SE-P37-C010 — Verificación y cobertura: MC/DC, HIL y SIL](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c010-verificacion-y-cobertura-mc-dc-hil-y-sil/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P20-C017 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md): Copia del código con un defecto pequeño introducido a propósito.
- En [SE-P11-C005 — Telemetría de producto y consentimiento](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c005-telemetria-de-producto-y-consentimiento/README.md): Copia del código con un cambio mínimo que sirve para comprobar si las pruebas lo detectan.
- En [SE-P25-C007 — Refactorización segura apoyada por pruebas](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c007-refactorizacion-segura-apoyada-por-pruebas/README.md): Variante del programa con un cambio pequeño que sirve para evaluar cuánto detecta una suite.
- En [SE-P26-C011 — Taller: refactorizar con patrones y medir su costo](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c011-taller-refactorizar-con-patrones-y-medir-su-costo/README.md): Variante del programa con un cambio pequeño que debería ser detectado.

## Por qué importa

En [SE-P37-C010 — Verificación y cobertura: MC/DC, HIL y SIL](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c010-verificacion-y-cobertura-mc-dc-hil-y-sil/README.md), el tema «Mutantes» importa porque miden capacidad de detectar defectos.

En [SE-P20-C017 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md), el tema «Defectos introducidos (mutantes)» importa porque es la manera de comprobar que una prueba falla cuando debe.

## Cómo funciona

Según [SE-P37-C010 — Verificación y cobertura: MC/DC, HIL y SIL](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c010-verificacion-y-cobertura-mc-dc-hil-y-sil/README.md):

Un **mutante** es una copia del código con un cambio pequeño y plausible (una condición fija en verdadero, un `y` cambiado por `o`, una negación omitida). Un conjunto de pruebas «mata» un mutante si alguna prueba da un resultado distinto del original. Con 17 mutantes de la decisión, los 16 vectores matan los 17 (no hay mutantes equivalentes en este conjunto). Los 39 conjuntos mínimos de cobertura de decisión matan entre 4 y 13 (media 8,3), los de condiciones entre 3 y 8 (media 5,6) y los 4 de MC/DC, siempre 17. MC/DC garantiza la detección de las variantes de una sola condición mal escrita, que es el tipo de defecto que suele introducirse; no garantiza la detección de todos los defectos posibles.

Según [SE-P37-C010 — Verificación y cobertura: MC/DC, HIL y SIL](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c010-verificacion-y-cobertura-mc-dc-hil-y-sil/README.md):

Elige una decisión crítica de tu sistema. Enumera sus vectores, calcula los pares de independencia y encuentra un conjunto mínimo. Escribe cinco mutantes plausibles y mide cuántos matan tus pruebas actuales y el conjunto de MC/DC. Decide qué retardos o ruidos de tu entorno harías variar en una simulación, y cuál de tus supuestos de entorno solo un banco con hardware podría desmentir.

## Ejemplo

Ejemplo de [SE-P20-C017 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md) (sección «Ejemplo mínimo»):

Resultado: la función original devuelve `True` y `False`; el mutante, `True` y `True`. Una prueba que solo comprueba un título de 50 caracteres no distingue ambas; la de 121 caracteres sí. Es el defecto del problema auténtico, reducido a una línea.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Se persigue un superviviente imposible** — causa: mutante equivalente. Corrección: demostrar la equivalencia y, si procede, quitar la comprobación sobrante. ([SE-P20-C017](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md))
- **Se envían eventos de personas que rechazaron** — causa: la puerta trata «desconocido» como «concedido» o no vacía el búfer. Corrección: probar los tres estados y las transiciones con mutantes. ([SE-P11-C005](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c005-telemetria-de-producto-y-consentimiento/README.md))
- **Cobertura alta y mutantes vivos** — causa: las líneas se ejecutan, no se comprueban. Corrección: medir mutantes muertos además de cobertura. ([SE-P25-C007](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c007-refactorizacion-segura-apoyada-por-pruebas/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Con 17 mutantes de la decisión, los 16 vectores matan los 17 (no hay mutantes equivalentes en este conjunto). ([SE-P37-C010](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c010-verificacion-y-cobertura-mc-dc-hil-y-sil/README.md))
- Un mutante **equivalente** es uno que no cambia el comportamiento observable (por ejemplo, quitar una comprobación redundante) y no puede detectarse porque no hay diferencia que ver; distinguirlos de los huecos reales exige leer el código. ([SE-P20-C017](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P11-C004](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c004-metricas-de-adopcion-retencion-y-tarea-util/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Cambio mínimo](../c/cambio-minimo.md), [Manifiesto](../m/manifiesto.md), [Oráculo](../o/oraculo.md), [Superviviente](../s/superviviente.md), [Cobertura de pares](../c/cobertura-de-pares.md), [Consentimiento](../c/consentimiento.md).
- **Se confunde con:** Es la fracción de mutantes no equivalentes que alguna prueba mata.

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P11-C005 — Telemetría de producto y consentimiento](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c005-telemetria-de-producto-y-consentimiento/README.md) — [Parte 11](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/README.md), Economía, métricas y decisiones de producto.
- [SE-P13-C002 — Specification by Example y BDD](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c002-specification-by-example-y-bdd/README.md) — [Parte 13](../../../classes/part-13-especificaciones-contratos-y-modelos/README.md), Especificaciones, contratos y modelos.
- [SE-P18-C012 — Proyecto: herramienta operable multiplataforma](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c012-proyecto-herramienta-operable-multiplataforma/README.md) — [Parte 18](../../../classes/part-18-cli-tui-servicios-y-automatizacion/README.md), CLI, TUI, servicios y automatización.
- [SE-P20-C017 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.
- [SE-P25-C007 — Refactorización segura apoyada por pruebas](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c007-refactorizacion-segura-apoyada-por-pruebas/README.md) — [Parte 25](../../../classes/part-25-diseno-patrones-y-refactorizacion/README.md), Diseño, patrones y refactorización.
- [SE-P26-C011 — Taller: refactorizar con patrones y medir su costo](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c011-taller-refactorizar-con-patrones-y-medir-su-costo/README.md) — [Parte 26](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/README.md), Patrones de diseño, empresariales y de resiliencia.
- [SE-P35-C002 — Pruebas unitarias y diseño testable](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c002-pruebas-unitarias-y-diseno-testable/README.md) — [Parte 35](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/README.md), Estrategia y técnicas de prueba.
- [SE-P35-C006 — Mutación, fuzzing y generación de casos](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md) — [Parte 35](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/README.md), Estrategia y técnicas de prueba.
- [SE-P37-C010 — Verificación y cobertura: MC/DC, HIL y SIL](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c010-verificacion-y-cobertura-mc-dc-hil-y-sil/README.md) — [Parte 37](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/README.md), Sistemas críticos, tiempo real y normas de seguridad.
- [SE-P38-C003 — Autorización, recursos y mínimo privilegio](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c003-autorizacion-recursos-y-minimo-privilegio/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.
- [SE-P43-C003 — Pruebas de caracterización y seams](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c003-pruebas-de-caracterizacion-y-seams/README.md) — [Parte 43](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/README.md), Mantenimiento y modernización legacy.
- [SE-P45-C001 — Mapa de metodologías: qué decide cada una y cómo elegir](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c001-mapa-de-metodologias-que-decide-cada-una-y-como-elegir/README.md) — [Parte 45](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md), Metodologías de desarrollo: de TDD a ODD.
- [SE-P46-C006 — Generación de pruebas, documentación y migraciones](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c006-generacion-de-pruebas-documentacion-y-migraciones/README.md) — [Parte 46](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/README.md), Desarrollo de software asistido por IA.

**También se usa en** (33 clases más lo mencionan; las que más):

[SE-P35-C011](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c011-taller-demostrar-que-una-prueba-detecta-defectos/README.md), [SE-P45-C002](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c002-tdd-ciclo-rojo-verde-refactor-y-diseno-emergente/README.md), [SE-P38-C008](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/README.md), [SE-P45-C011](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c011-taller-un-mismo-cambio-con-cinco-metodologias/README.md), [SE-P45-C004](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c004-bdd-ejemplos-conversacion-y-lenguaje-compartido/README.md), [SE-P12-C005](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c005-criterios-de-aceptacion-y-ejemplos/README.md), [SE-P45-C005](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c005-atdd-y-specification-by-example-aceptacion-ejecutable/README.md), [SE-P12-C002](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c002-requisitos-funcionales-y-reglas-de-negocio/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «mutantes».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Hypothesis: documentation](https://hypothesis.readthedocs.io/en/latest/) — pruebas basadas en propiedades en Python; autoridad: proyecto Hypothesis.
- [Schemathesis: documentation](https://schemathesis.readthedocs.io/en/stable/) — pruebas de una API generadas desde su esquema; autoridad: proyecto Schemathesis.
- [Pact: documentation](https://docs.pact.io/) — pruebas de contrato dirigidas por el consumidor; autoridad: proyecto Pact.
- [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) — proporción entre pruebas de distinto nivel y pruebas de contrato; autoridad: Martin Fowler (artículo técnico, no norma).
- [Eradicating Non-Determinism in Tests](https://martinfowler.com/articles/nonDeterminism.html) — causas de pruebas no deterministas; autoridad: Martin Fowler (artículo técnico, no norma).

---

[↑ Glosario](../../README.md) · [← Defecto sembrado](./defecto-sembrado.md) · [Defensa en profundidad →](./defensa-en-profundidad.md)
