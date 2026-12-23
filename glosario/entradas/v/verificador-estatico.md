# Verificador estático

[↑ Glosario](../../README.md) · [← Verificador](./verificador.md) · [Verificador independiente →](./verificador-independiente.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Herramienta que comprueba las anotaciones sin ejecutar el programa.

Definición de trabajo de [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md).

## Por qué importa

La clase donde se define, [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md), existe con este propósito: la clase existe para que diseñes tipos que no puedan representar estados imposibles.

## Cómo funciona

Según [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md):

La sentencia `match` compara un valor con patrones, entre ellos patrones de clase que extraen campos (`case Pagado(monto=m):`). Python no obliga a cubrir todas las variantes: la exhaustividad la comprueba un verificador estático si el último caso es `case _: assert_never(e)`, función de `typing` (3.11) que el verificador acepta solo si no queda ninguna variante sin tratar, y que en ejecución lanza `AssertionError` si llega a ejecutarse.

Según [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md):

La CLI diagnóstica reemplaza el diccionario `{ok, valor, error}` por `Resultado = Ok | Err | Omitido`, con tres dataclasses congeladas, y por una función `informar` con `match` que termina en `assert_never`. La frontera lee el archivo, valida con las reglas de `SE-P05-C012` y construye la variante; el núcleo solo recibe variantes. Una prueba añade una variante ficticia a la unión en una copia temporal y comprueba que el verificador estático (cuando existe en la integración continua) marca cada `match` incompleto, y que sin él la ejecución falla de forma visible. Las funciones genéricas de utilidad (`primero(xs: Sequence[T]) -> T | None`) llevan una anotación y una prueba, porque la anotación sola no protege nada en producción.

## Ejemplo

Ejemplo de [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md) (sección «Ejemplo profesional»):

La CLI diagnóstica reemplaza el diccionario `{ok, valor, error}` por `Resultado = Ok | Err | Omitido`, con tres dataclasses congeladas, y por una función `informar` con `match` que termina en `assert_never`. La frontera lee el archivo, valida con las reglas de `SE-P05-C012` y construye la variante; el núcleo solo recibe variantes. Una prueba añade una variante ficticia a la unión en una copia temporal y comprueba que el verificador estático (cuando existe en la integración continua) marca cada `match` incompleto, y que sin él la ejecución falla de forma visible. Las funciones genéricas de utilidad (`primero(xs:

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Una variante nueva se ignora sin error** — causa: cadena de `if` con valor por defecto. Corrección: `match` con `assert_never` y verificador estático. ([SE-P05-C014](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md))
- **Una lista «de enteros» contiene cadenas** — causa: la anotación no se comprueba al ejecutar. Corrección: validar en la frontera; verificador estático. ([SE-P05-C014](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Python no obliga a cubrir todas las variantes: la exhaustividad la comprueba un verificador estático si el último caso es `case _: assert_never(e)`, función de `typing` (3.11) que el verificador acepta solo si no queda ninguna variante sin tratar, y que en ejecución lanza `AssertionError` si llega a ejecutarse. ([SE-P05-C014](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md))
- La exhaustividad la comprueba un verificador estático, no el intérprete. ([SE-P05-C014](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C005](../../../classes/part-05-fundamentos-de-programacion/se-p05-c005-errores-excepciones-y-resultados-explicitos/README.md), [SE-P05-C012](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Herramientas](../h/herramientas.md), [Borrado de tipos](../b/borrado-de-tipos.md), [Dataclass congelada](../d/dataclass-congelada.md), [Estado imposible](../e/estado-imposible.md), [Exhaustividad](../e/exhaustividad.md), [Genérico](../g/generico.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.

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

[↑ Glosario](../../README.md) · [← Verificador](./verificador.md) · [Verificador independiente →](./verificador-independiente.md)
