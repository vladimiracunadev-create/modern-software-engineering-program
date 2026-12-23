# Propiedad

[↑ Glosario](../../README.md) · [← Propagación de contexto](./propagacion-de-contexto.md) · [Propiedad de archivos →](./propiedad-de-archivos.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** C — Producto, requisitos y especificación · **Primera aparición:** [Parte 13](../../../classes/part-13-especificaciones-contratos-y-modelos/README.md)

## Definición

En pruebas, una **propiedad** es una afirmación que debe cumplirse para toda entrada del dominio de una función, y que se comprueba con muchas entradas generadas ([SE-P35-C005](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c005-pruebas-basadas-en-propiedades-y-modelos/README.md), [SE-P13-C010](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c010-especificaciones-ejecutables-y-pruebas-contractuales/README.md), [SE-P26-C004](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c004-gof-conductuales-strategy-observer-command-state-y-template-method/README.md)). Es la base de las pruebas basadas en propiedades (*property-based testing*). No debe confundirse con la «propiedad de archivos» (ownership, quién es responsable de qué) ni con una propiedad de un objeto o una clase.

## Por qué importa

Dice qué debe cumplirse sin enumerar casos. Una prueba de ejemplos comprueba lo que alguien pensó; una propiedad cubre una región entera del dominio y encuentra entradas en las que nadie pensó. Cambia cómo se diseñan las pruebas: en lugar de «para 3 y 4 devuelve 7», se afirma «la suma de las cantidades repartidas es `n`».

## Cómo funciona

[SE-P35-C005](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c005-pruebas-basadas-en-propiedades-y-modelos/README.md) da ejemplos de propiedades: la suma de las cantidades repartidas es `n`; normalizar dos veces da lo mismo que normalizar una (idempotencia); invertir una lista dos veces devuelve la original. Un generador produce entradas (por ejemplo, 200 casos aleatorios) y el marco comprueba la propiedad en cada una. Se escribe **sin repetir la implementación**: «el resultado es lo que calcula la función» no comprueba nada.

La clase enumera familias útiles de propiedades: invariantes que se conservan, idempotencia, relaciones entre entradas (si se añade un elemento, el resultado cambia así), comparación con un modelo más simple y propiedades metamórficas. Dos mecanismos hacen utilizable el método. El **generador** debe llegar a las fronteras (listas vacías, valores límite, combinaciones), con sesgo hacia ellas; si no, la propiedad pasa y el defecto sigue ahí. Y la **reducción** (*shrinking*): ante un contraejemplo de 22 elementos, el marco lo reduce a su forma mínima antes de analizarlo, porque un contraejemplo enorme no se entiende ([SE-P13-C010](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c010-especificaciones-ejecutables-y-pruebas-contractuales/README.md)).

## Ejemplo

[SE-P35-C005](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c005-pruebas-basadas-en-propiedades-y-modelos/README.md) incluye un fragmento que comprueba tres propiedades de una función de reparto con 200 casos aleatorios y pide predecir si pasa la versión que olvida el resto. Una propiedad ilustrativa:

```python
@given(st.integers(0, 1000), st.integers(1, 10))
def test_reparto_suma_n(n, k):
    assert sum(repartir(n, k)) == n
```

Si `repartir` pierde el resto de la división, el marco encuentra un contraejemplo pequeño como `n=1, k=2` tras reducir. (Código ilustrativo con la biblioteca Hypothesis; la clase usa su propio fragmento.)

## Errores y confusiones comunes

- **La propiedad pasa y la función tiene un defecto conocido**: el generador no llega a la frontera; corrección: sesgo hacia vacío, límites y combinaciones.
- **La propiedad repite la implementación**: se calcula el esperado con la misma fórmula; corrección: invariantes o un modelo distinto.
- **Contraejemplo ilegible**: no hay reducción.
- **Creer que reemplaza las pruebas de ejemplos**: se complementan; los ejemplos documentan y fijan casos concretos.

## Límites y cuándo no aplica

No toda función tiene propiedades fáciles de enunciar; a veces solo se conoce el resultado esperado para casos concretos. Con generadores mal diseñados da una falsa sensación de cobertura. Las propiedades pasan con 200 casos y pueden fallar con el 201: son pruebas probabilísticas, no demostraciones. Las operaciones lentas o con efectos externos encarecen la ejecución de cientos de casos.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P13-C009](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c009-spec-first-spec-anchored-y-spec-as-source/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Afirmación](../a/afirmacion.md), [Dominio](../d/dominio.md), [Función](../f/funcion.md), [Tipo](../t/tipo.md), [Command](../c/command.md), [Contrato de consumidor](../c/contrato-de-consumidor.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P13-C010 — Especificaciones ejecutables y pruebas contractuales](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c010-especificaciones-ejecutables-y-pruebas-contractuales/README.md) — [Parte 13](../../../classes/part-13-especificaciones-contratos-y-modelos/README.md), Especificaciones, contratos y modelos.
- [SE-P26-C004 — GoF conductuales: Strategy, Observer, Command, State y Template Method](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c004-gof-conductuales-strategy-observer-command-state-y-template-method/README.md) — [Parte 26](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/README.md), Patrones de diseño, empresariales y de resiliencia.
- [SE-P35-C005 — Pruebas basadas en propiedades y modelos](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c005-pruebas-basadas-en-propiedades-y-modelos/README.md) — [Parte 35](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/README.md), Estrategia y técnicas de prueba.

**También se usa en** (275 clases más lo mencionan; las que más):

[SE-P44-C002](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c002-diseno-de-equipos-y-ownership/README.md), [SE-P37-C009](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c009-verificacion-formal-y-model-checking-tla-spark-y-alloy/README.md), [SE-P28-C007](../../../classes/part-28-estilos-arquitectonicos/se-p28-c007-data-mesh-y-propiedad-de-los-datos/README.md), [SE-P35-C008](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c008-datos-deterministas-y-gestion-de-fixtures/README.md), [SE-P27-C008](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c008-fitness-functions-y-arquitectura-evolutiva/README.md), [SE-P47-C008](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c008-delegacion-subagentes-y-sistemas-multiagente/README.md), [SE-P45-C011](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c011-taller-un-mismo-cambio-con-cinco-metodologias/README.md), [SE-P04-C004](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c004-invariantes-precondiciones-y-poscondiciones/README.md).

**Aparece en los casos de estudio:** [WhatsApp](../../../casos/exito/whatsapp.md), [Uber](../../../casos/exito/uber.md), [Amazon](../../../casos/exito/amazon.md), [Spotify](../../../casos/exito/spotify.md), [Airbnb](../../../casos/exito/airbnb.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «Propiedades».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Claessen y Hughes, «QuickCheck: a lightweight tool for random testing of Haskell programs»](https://doi.org/10.1145/351240.351266) — pruebas por propiedades; autoridad: artículo original de ICFP 2000.
- [Documentación de Hypothesis](https://hypothesis.readthedocs.io/en/latest/) — biblioteca de propiedades para Python; autoridad: documentación oficial.
- [Hughes, «How to Specify It!»](https://doi.org/10.1007/978-3-030-47147-7_4) — estrategias para escribir propiedades; autoridad: capítulo del autor.
- [Hypothesis: pruebas con estado](https://hypothesis.readthedocs.io/en/latest/stateful.html) — comparación con modelos; autoridad: documentación oficial.
- [MacIver et al., «Hypothesis: A new approach to property-based testing»](https://joss.theoj.org/papers/10.21105/joss.01891) — diseño de la biblioteca; autoridad: artículo revisado de JOSS.

---

[↑ Glosario](../../README.md) · [← Propagación de contexto](./propagacion-de-contexto.md) · [Propiedad de archivos →](./propiedad-de-archivos.md)
