# Dataclass congelada

[↑ Glosario](../../README.md) · [← Database Reliability Engineer](./database-reliability-engineer.md) · [Datagrama →](./datagrama.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Registro cuyos campos no pueden reasignarse después de crearse.

Definición de trabajo de [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md).

## Por qué importa

La clase donde se define, [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md), existe con este propósito: la clase existe para que diseñes tipos que no puedan representar estados imposibles.

## Cómo funciona

[SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: Las definiciones son operativas para la CLI diagnóstica. La documentación de `typing` y los PEP enlazados al final detallan la semántica de cada herramienta.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md):

La CLI diagnóstica reemplaza el diccionario `{ok, valor, error}` por `Resultado = Ok | Err | Omitido`, con tres dataclasses congeladas, y por una función `informar` con `match` que termina en `assert_never`. La frontera lee el archivo, valida con las reglas de `SE-P05-C012` y construye la variante; el núcleo solo recibe variantes.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md)) son:

- **Un estado imposible aparece en producción** — causa: banderas independientes en el tipo. Corrección: suma con una variante por estado.
- **Una variante nueva se ignora sin error** — causa: cadena de `if` con valor por defecto. Corrección: `match` con `assert_never` y verificador estático.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md)) son: Las definiciones son operativas para la CLI diagnóstica. La documentación de `typing` y los PEP enlazados al final detallan la semántica de cada herramienta. Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se ejecutó ningún verificador estático ni se midió su efecto en un proyecto real, y las reglas del pedido son un modelo del autor. El bloque continúa con `SE-P05-C015`, que aplica el mismo cuidado con los estados imposibles a programas con varios hilos de ejecución.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C005](../../../classes/part-05-fundamentos-de-programacion/se-p05-c005-errores-excepciones-y-resultados-explicitos/README.md), [SE-P05-C012](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Registro](../r/registro.md), [Borrado de tipos](../b/borrado-de-tipos.md), [Estado imposible](../e/estado-imposible.md), [Exhaustividad](../e/exhaustividad.md), [Genérico](../g/generico.md), [Tipo producto](../t/tipo-producto.md).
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

[↑ Glosario](../../README.md) · [← Database Reliability Engineer](./database-reliability-engineer.md) · [Datagrama →](./datagrama.md)
