# Tipo suma

[↑ Glosario](../../README.md) · [← Tipo producto](./tipo-producto.md) · [Tipos de evidencia →](./tipos-de-evidencia.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Tipo cuyos valores son de una sola de varias variantes, cada una con sus datos.

Definición de trabajo de [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md).

## Por qué importa

La clase donde se define, [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md), existe con este propósito: la clase existe para que diseñes tipos que no puedan representar estados imposibles.

## Cómo funciona

Según [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md):

Un **tipo producto** combina campos: un registro `Probe(id, costo, autorizado)` tiene un valor para cada campo a la vez, y el número de valores posibles es el producto de los de cada campo (tres banderas booleanas dan 2 × 2 × 2 = 8). Un **tipo suma** (o unión etiquetada) es *una* de varias variantes, cada una con sus propios datos, y el número de valores es la suma de los de cada variante: `Ok(valor)` o `Err(mensaje)` son dos casos y nunca ambos. En Python se escribe con clases pequeñas y una unión: `Resultado = Ok | Err`, y se consulta con `match` o con `isinstance`. Los nombres «algebraicos» vienen de esa aritmética de contar valores.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md):

La CLI diagnóstica reemplaza el diccionario `{ok, valor, error}` por `Resultado = Ok | Err | Omitido`, con tres dataclasses congeladas, y por una función `informar` con `match` que termina en `assert_never`. La frontera lee el archivo, valida con las reglas de `SE-P05-C012` y construye la variante; el núcleo solo recibe variantes.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Un estado imposible aparece en producción** — causa: banderas independientes en el tipo. Corrección: suma con una variante por estado. ([SE-P05-C014](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md))

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md)) son: Las definiciones son operativas para la CLI diagnóstica. La documentación de `typing` y los PEP enlazados al final detallan la semántica de cada herramienta. Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se ejecutó ningún verificador estático ni se midió su efecto en un proyecto real, y las reglas del pedido son un modelo del autor. El bloque continúa con `SE-P05-C015`, que aplica el mismo cuidado con los estados imposibles a programas con varios hilos de ejecución.

## Relación con otros conceptos

- **Prerrequisito:** [Valor](../v/valor.md).
- **Ver también:** [Tipo](./tipo.md), [Variante](../v/variante.md), [Borrado de tipos](../b/borrado-de-tipos.md), [Dataclass congelada](../d/dataclass-congelada.md), [Estado imposible](../e/estado-imposible.md), [Exhaustividad](../e/exhaustividad.md).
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

[↑ Glosario](../../README.md) · [← Tipo producto](./tipo-producto.md) · [Tipos de evidencia →](./tipos-de-evidencia.md)
