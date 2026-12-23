# Estado imposible

[↑ Glosario](../../README.md) · [← Estado estable](./estado-estable.md) · [Estado inalcanzable →](./estado-inalcanzable.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Combinación que el tipo permite construir y el dominio no admite.

Definición de trabajo de [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P14-C004 — Estados vacíos, carga, error y recuperación](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c004-estados-vacios-carga-error-y-recuperacion/README.md): Combinación de valores que el modelo permite representar y que no corresponde a ninguna situación del producto.

## Por qué importa

En [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md), el tema «Estados imposibles» importa porque cada bandera independiente duplica los casos que alguien debe razonar.

## Cómo funciona

Según [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md):

**Cómo leer la figura.** Cada grupo es un diseño; la barra coral es lo que el tipo permite construir y la verde, lo que tiene sentido. La distancia entre ambas es el trabajo de vigilancia que se delega en el código, en las pruebas o en la suerte. **Dónde deja de valer:** las reglas del pedido son un modelo del autor; en un dominio donde los campos son realmente independientes no hay estados imposibles que eliminar, y una suite de pruebas razonable es suficiente.

Según [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md):

Valida lo que entra, pero el núcleo puede producir estados imposibles por error de programación; un tipo que no los permite elimina esa clase de defecto.

## Ejemplo

Ejemplo de [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md) (sección «Preguntas frecuentes»):

Valida lo que entra, pero el núcleo puede producir estados imposibles por error de programación; un tipo que no los permite elimina esa clase de defecto.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Un estado imposible aparece en producción** — causa: banderas independientes en el tipo. Corrección: suma con una variante por estado. ([SE-P05-C014](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- **Dónde deja de valer:** las reglas del pedido son un modelo del autor; en un dominio donde los campos son realmente independientes no hay estados imposibles que eliminar, y una suite de pruebas razonable es suficiente. ([SE-P05-C014](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md))

## Relación con otros conceptos

- **Prerrequisito:** [Valor](../v/valor.md).
- **Ver también:** [Combinación](../c/combinacion.md), [Dominio](../d/dominio.md), [Modelo](../m/modelo.md), [Producto](../p/producto.md), [Borrado de tipos](../b/borrado-de-tipos.md), [Dataclass congelada](../d/dataclass-congelada.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P14-C004 — Estados vacíos, carga, error y recuperación](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c004-estados-vacios-carga-error-y-recuperacion/README.md) — [Parte 14](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/README.md), Experiencia, accesibilidad e internacionalización.

**También se usa en** (5 clases más lo mencionan; las que más):

[SE-P26-C004](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c004-gof-conductuales-strategy-observer-command-state-y-template-method/README.md), [SE-P05-C015](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md), [SE-P23-C008](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c008-computacion-cuantica-para-ingenieros-de-software/README.md), [SE-P26-C005](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c005-grasp-y-asignacion-de-responsabilidades/README.md), [SE-P34-C004](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c004-suscripciones-ciclos-de-facturacion-y-dunning/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «Estados imposibles».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Python: typing](https://docs.python.org/3/library/typing.html) — `Generic`, `TypeVar`, uniones y `assert_never`; autoridad: Python Software Foundation.
- [PEP 484: Type Hints](https://peps.python.org/pep-0484/) — anotaciones como información para herramientas externas; autoridad: Python Software Foundation.
- [PEP 634: Structural Pattern Matching: Specification](https://peps.python.org/pep-0634/) — especificación de `match`; autoridad: Python Software Foundation.
- [PEP 636: Structural Pattern Matching: Tutorial](https://peps.python.org/pep-0636/) — patrones de clase, de unión y caso comodín; autoridad: Python Software Foundation.
- [Python: dataclasses](https://docs.python.org/3/library/dataclasses.html) — `frozen=True` y comparación por valor; autoridad: Python Software Foundation.

---

[↑ Glosario](../../README.md) · [← Estado estable](./estado-estable.md) · [Estado inalcanzable →](./estado-inalcanzable.md)
