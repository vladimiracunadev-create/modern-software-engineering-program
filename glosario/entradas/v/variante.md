# Variante

[↑ Glosario](../../README.md) · [← Variable respuesta](./variable-respuesta.md) · [Variante defectuosa →](./variante-defectuosa.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md)

## Definición

Uno de los casos posibles de un tipo suma, con sus propios datos.

Definición de trabajo de [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P50-C005 — Ajuste fino, adaptación y costo](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c005-ajuste-fino-adaptacion-y-costo/README.md): Modelo adaptado que se opera por separado.
- En [SE-P04-C006 — Algoritmos, corrección y terminación](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c006-algoritmos-correccion-y-terminacion/README.md): Medida bien fundada que disminuye.

## Por qué importa

En [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md), el tema «`match` y exhaustividad» importa porque una variante nueva debe romper donde no se trata.

## Cómo funciona

Según [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md):

Un **tipo producto** combina campos: un registro `Probe(id, costo, autorizado)` tiene un valor para cada campo a la vez, y el número de valores posibles es el producto de los de cada campo (tres banderas booleanas dan 2 × 2 × 2 = 8). Un **tipo suma** (o unión etiquetada) es *una* de varias variantes, cada una con sus propios datos, y el número de valores es la suma de los de cada variante: `Ok(valor)` o `Err(mensaje)` son dos casos y nunca ambos. En Python se escribe con clases pequeñas y una unión: `Resultado = Ok | Err`, y se consulta con `match` o con `isinstance`. Los nombres «algebraicos» vienen de esa aritmética de contar valores.

Según [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md):

La CLI diagnóstica reemplaza el diccionario `{ok, valor, error}` por `Resultado = Ok | Err | Omitido`, con tres dataclasses congeladas, y por una función `informar` con `match` que termina en `assert_never`. La frontera lee el archivo, valida con las reglas de `SE-P05-C012` y construye la variante; el núcleo solo recibe variantes. Una prueba añade una variante ficticia a la unión en una copia temporal y comprueba que el verificador estático (cuando existe en la integración continua) marca cada `match` incompleto, y que sin él la ejecución falla de forma visible. Las funciones genéricas de utilidad (`primero(xs: Sequence[T]) -> T | None`) llevan una anotación y una prueba, porque la anotación sola no protege nada en producción.

## Ejemplo

Ejemplo de [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md) (sección «Ejemplo profesional»):

La CLI diagnóstica reemplaza el diccionario `{ok, valor, error}` por `Resultado = Ok | Err | Omitido`, con tres dataclasses congeladas, y por una función `informar` con `match` que termina en `assert_never`. La frontera lee el archivo, valida con las reglas de `SE-P05-C012` y construye la variante; el núcleo solo recibe variantes. Una prueba añade una variante ficticia a la unión en una copia temporal y comprueba que el verificador estático (cuando existe en la integración continua) marca cada `match` incompleto, y que sin él la ejecución falla de forma visible. Las funciones genéricas de utilidad (`primero(xs:

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Un estado imposible aparece en producción** — causa: banderas independientes en el tipo. Corrección: suma con una variante por estado. ([SE-P05-C014](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md))
- **Una variante nueva se ignora sin error** — causa: cadena de `if` con valor por defecto. Corrección: `match` con `assert_never` y verificador estático. ([SE-P05-C014](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- La reescritura como suma deja una variante por estado, con solo los datos que ese estado necesita: ([SE-P05-C014](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md))
- **una variante nueva se trata como «sin efecto»**. ([SE-P05-C014](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md))

## Relación con otros conceptos

- **Prerrequisito:** ninguno declarado en las clases.
- **Ver también:** [Tipo suma](../t/tipo-suma.md), [Medida](../m/medida.md), [Modelo](../m/modelo.md), [Tipo](../t/tipo.md), [Algoritmo](../a/algoritmo.md), [Borrado de tipos](../b/borrado-de-tipos.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P04-C006 — Algoritmos, corrección y terminación](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c006-algoritmos-correccion-y-terminacion/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.
- [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P50-C005 — Ajuste fino, adaptación y costo](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c005-ajuste-fino-adaptacion-y-costo/README.md) — [Parte 50](../../../classes/part-50-machine-learning-en-produccion-y-mlops/README.md), Machine learning en producción y MLOps.

**También se usa en** (135 clases más lo mencionan; las que más):

[SE-P47-C012](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c012-proyecto-final-producto-operable-construido-desde-spec/README.md), [SE-P50-C012](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c012-proyecto-sistema-de-ml-operable-con-evidencia/README.md), [SE-P47-C003](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c003-implementacion-analisis-y-convergencia-contra-spec/README.md), [SE-P13-C002](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c002-specification-by-example-y-bdd/README.md), [SE-P26-C001](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c001-criterios-para-usar-un-catalogo-de-patrones/README.md), [SE-P12-C008](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c008-requisitos-regulatorios-de-datos-y-seguridad/README.md), [SE-P19-C011](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-layout-moderno-y-diseno-adaptable/README.md), [SE-P13-C011](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c011-taller-convertir-intencion-en-contrato-comprobable/README.md).

**Aparece en los casos de estudio:** [Quibi](../../../casos/fallo/quibi.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Python: typing](https://docs.python.org/3/library/typing.html) — `Generic`, `TypeVar`, uniones y `assert_never`; autoridad: Python Software Foundation.
- [PEP 484: Type Hints](https://peps.python.org/pep-0484/) — anotaciones como información para herramientas externas; autoridad: Python Software Foundation.
- [PEP 634: Structural Pattern Matching: Specification](https://peps.python.org/pep-0634/) — especificación de `match`; autoridad: Python Software Foundation.
- [PEP 636: Structural Pattern Matching: Tutorial](https://peps.python.org/pep-0636/) — patrones de clase, de unión y caso comodín; autoridad: Python Software Foundation.
- [Python: dataclasses](https://docs.python.org/3/library/dataclasses.html) — `frozen=True` y comparación por valor; autoridad: Python Software Foundation.

---

[↑ Glosario](../../README.md) · [← Variable respuesta](./variable-respuesta.md) · [Variante defectuosa →](./variante-defectuosa.md)
