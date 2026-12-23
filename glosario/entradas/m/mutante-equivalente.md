# Mutante equivalente

[↑ Glosario](../../README.md) · [← Mutante del silencio](./mutante-del-silencio.md) · [Mutante superviviente →](./mutante-superviviente.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** C — Producto, requisitos y especificación · **Primera aparición:** [Parte 13](../../../classes/part-13-especificaciones-contratos-y-modelos/README.md)

## Definición

Un **mutante equivalente** es una variante de un programa (o de una regla) producida por una mutación que no cambia ninguna salida observable sobre el dominio considerado, por lo que ninguna prueba puede distinguirla del original: no se puede «matar» ([SE-P45-C001](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c001-mapa-de-metodologias-que-decide-cada-una-y-como-elegir/README.md), [SE-P35-C006](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md), [SE-P38-C008](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/README.md), [SE-P13-C001](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c001-especificacion-informal-semiformal-y-formal/README.md), [SE-P22-C001](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c001-hardware-firmware-y-software-embebido/README.md)).

## Por qué importa

Corrige la lectura de una cifra de mutación. Si una suite deja sobrevivir algunos mutantes, no todos indican una prueba que falta: algunos son equivalentes y perseguirlos cuesta tiempo sin valor. [SE-P45-C001](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c001-mapa-de-metodologias-que-decide-cada-una-y-como-elegir/README.md) lo resume: cualquier cifra de mutantes muertos debe calcularse sobre los **no equivalentes**. Sin esa distinción, se castiga a una suite buena o se persigue un 100 % imposible.

## Cómo funciona

La prueba de mutación introduce defectos pequeños y deliberados (cambiar `>=` por `>`, quitar un rechazo) y cuenta cuántos detecta la suite. Un mutante sobrevive si ninguna prueba falla con él. Entonces hay dos posibilidades: la suite no tiene la prueba necesaria, o el mutante no cambia el comportamiento. En el segundo caso es equivalente. Decidir si un mutante es equivalente es, en general, un problema indecidible; en la práctica se revisa a mano.

[SE-P45-C001](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c001-mapa-de-metodologias-que-decide-cada-una-y-como-elegir/README.md) da el ejemplo de la clase: cambiar `offset != 1` por `offset > 1` no altera el comportamiento cuando los únicos umbrales posibles son 72, 24 y 1; ningún oráculo puede matarlo porque no hay diferencia observable. Los dos equivalentes del laboratorio (M19 y M20) sobreviven a los cinco oráculos, y eso es lo correcto.

[SE-P38-C008](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/README.md) añade una fuente frecuente en seguridad: la **defensa en profundidad**. Cuando dos comprobaciones rechazan lo mismo, quitar una no cambia nada visible, y el mutante resultante es equivalente. La conclusión no es borrar la comprobación redundante (la redundancia es intencional), sino anotar por qué el mutante sobrevive. Y [SE-P13-C001](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c001-especificacion-informal-semiformal-y-formal/README.md) y [SE-P22-C001](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c001-hardware-firmware-y-software-embebido/README.md) usan la misma noción para reglas: una variante que no cambia ninguna salida sobre el dominio considerado.

## Ejemplo

Una regla de plazos solo acepta desplazamientos de 72, 24 o 1 hora. El código `if offset != 1` se muta a `if offset > 1`. Con esos tres valores, ambas condiciones dan el mismo resultado en todo el dominio; ninguna prueba puede distinguirlas. De 20 mutantes, 2 son equivalentes y la suite mata los otros 18: la puntuación correcta es 18/18 (100 %), no 18/20 (90 %). (Escenario construido con los datos de la clase.)

## Errores y confusiones comunes

- **Contar equivalentes como fallos de la suite.**
- **Escribir pruebas contorsionadas para «matar» un equivalente**, lo que fija detalles internos irrelevantes.
- **Declarar equivalente un mutante que no lo es** solo porque es difícil de matar: hay que comprobarlo sobre el dominio.
- **Confundir equivalente con superviviente**: todo equivalente sobrevive, pero no todo superviviente es equivalente.

## Límites y cuándo no aplica

La equivalencia depende del dominio considerado: un mutante equivalente hoy puede dejar de serlo si el dominio se amplía (por ejemplo, aparecen nuevos umbrales). Revisar equivalentes a mano no escala en bases de código grandes; las herramientas tienen heurísticas imperfectas. Si el dominio no está bien definido, no se puede afirmar equivalencia.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P12-C012](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c012-proyecto-especificacion-de-requisitos-revisable/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Defectos introducidos](../d/defectos-introducidos.md), [Dominio](../d/dominio.md), [Regla](../r/regla.md), [Sobre](../s/sobre.md), [Aislamiento](../a/aislamiento.md), [Aislamiento de datos](../a/aislamiento-de-datos.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P13-C001 — Especificación informal, semiformal y formal](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c001-especificacion-informal-semiformal-y-formal/README.md) — [Parte 13](../../../classes/part-13-especificaciones-contratos-y-modelos/README.md), Especificaciones, contratos y modelos.
- [SE-P20-C017 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.
- [SE-P22-C001 — Hardware, firmware y software embebido](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c001-hardware-firmware-y-software-embebido/README.md) — [Parte 22](../../../classes/part-22-embedded-iot-y-tiempo-real/README.md), Embedded, IoT y tiempo real.
- [SE-P35-C002 — Pruebas unitarias y diseño testable](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c002-pruebas-unitarias-y-diseno-testable/README.md) — [Parte 35](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/README.md), Estrategia y técnicas de prueba.
- [SE-P35-C006 — Mutación, fuzzing y generación de casos](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md) — [Parte 35](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/README.md), Estrategia y técnicas de prueba.
- [SE-P38-C008 — Secure SDLC, abuso y pruebas negativas](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.
- [SE-P45-C001 — Mapa de metodologías: qué decide cada una y cómo elegir](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c001-mapa-de-metodologias-que-decide-cada-una-y-como-elegir/README.md) — [Parte 45](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md), Metodologías de desarrollo: de TDD a ODD.

**También se usa en** (11 clases más lo mencionan; las que más):

[SE-P05-C009](../../../classes/part-05-fundamentos-de-programacion/se-p05-c009-pruebas-tempranas-y-diseno-por-ejemplos/README.md), [SE-P07-C012](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c012-proyecto-biblioteca-comparada-con-casos-limite/README.md), [SE-P11-C005](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c005-telemetria-de-producto-y-consentimiento/README.md), [SE-P12-C002](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c002-requisitos-funcionales-y-reglas-de-negocio/README.md), [SE-P46-C006](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c006-generacion-de-pruebas-documentacion-y-migraciones/README.md), [SE-P13-C002](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c002-specification-by-example-y-bdd/README.md), [SE-P13-C011](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c011-taller-convertir-intencion-en-contrato-comprobable/README.md), [SE-P25-C007](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c007-refactorizacion-segura-apoyada-por-pruebas/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «Mutantes equivalentes».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Hypothesis: documentation](https://hypothesis.readthedocs.io/en/latest/) — pruebas basadas en propiedades en Python; autoridad: proyecto Hypothesis.
- [Schemathesis: documentation](https://schemathesis.readthedocs.io/en/stable/) — pruebas de una API generadas desde su esquema; autoridad: proyecto Schemathesis.
- [Pact: documentation](https://docs.pact.io/) — pruebas de contrato dirigidas por el consumidor; autoridad: proyecto Pact.
- [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) — proporción entre pruebas de distinto nivel y pruebas de contrato; autoridad: Martin Fowler (artículo técnico, no norma).
- [Eradicating Non-Determinism in Tests](https://martinfowler.com/articles/nonDeterminism.html) — causas de pruebas no deterministas; autoridad: Martin Fowler (artículo técnico, no norma).

---

[↑ Glosario](../../README.md) · [← Mutante del silencio](./mutante-del-silencio.md) · [Mutante superviviente →](./mutante-superviviente.md)
