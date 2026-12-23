# Genérico

[↑ Glosario](../../README.md) · [← Generador](./generador.md) · [Gestión de postura →](./gestion-de-postura.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Tipo o función con un parámetro de tipo que se completa al usarlo.

Definición de trabajo de [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md).

## Por qué importa

En [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md), el tema «Genéricos» importa porque permiten reutilizar sin perder el tipo, pero solo para quien los comprueba.

## Cómo funciona

Según [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md):

Un **tipo genérico** se escribe con un parámetro de tipo: `list[int]`, o una clase propia `Caja[T]` con `T = TypeVar("T")` y `Generic[T]`. Para un verificador estático, `ultimo(xs: list[T]) -> T` dice que lo devuelto es del tipo de los elementos. En ejecución esa información **se borra**: `list[int]` y `list[str]` son la misma clase, `Caja[int]` creada con el argumento `"texto"` crea la caja sin error, y `isinstance(x, list[int])` lanza `TypeError` porque el intérprete no puede comprobarlo.

## Ejemplo

Caso medido en la sección «Genéricos: qué prometen y qué no» de [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md):

El experimento añadió 1 000 valores mezclados, enteros o cadenas elegidos con la semilla 505, a una lista anotada `list[int]`: **489** eran cadenas y Python no lanzó ningún error; `isinstance(xs, list[int])` lanzó `TypeError`, y `Caja[int]` creada con `"no es entero"` guardó un `str`.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **`isinstance(x, list[int])` falla** — causa: los genéricos se borran en ejecución. Corrección: comprobar `list` y validar los elementos. ([SE-P05-C014](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- La regla de diseño: usa genéricos para **reutilizar sin perder información de tipo** (un `Resultado[T]`, una caché `Cache[K, V]`), usa un verificador estático para que esa información se compruebe, y mantén la validación de la frontera (`SE-P05-C012`) para lo que no controlas. ([SE-P05-C014](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C005](../../../classes/part-05-fundamentos-de-programacion/se-p05-c005-errores-excepciones-y-resultados-explicitos/README.md), [SE-P05-C012](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Función](../f/funcion.md), [Parámetro](../p/parametro.md), [Tipo](../t/tipo.md), [Borrado de tipos](../b/borrado-de-tipos.md), [Dataclass congelada](../d/dataclass-congelada.md), [Estado imposible](../e/estado-imposible.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.

**También se usa en** (40 clases más lo mencionan; las que más):

[SE-P12-C004](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c004-casos-de-uso-historias-y-job-stories/README.md), [SE-P19-C008](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c008-seguridad-del-navegador-y-politicas-de-contenido/README.md), [SE-P14-C011](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c011-taller-auditar-y-reparar-un-flujo-excluyente/README.md), [SE-P17-C011](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c011-taller-reconstruir-conocimiento-perdido/README.md), [SE-P36-C007](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c007-circuit-breakers-bulkheads-y-degradacion/README.md), [SE-P05-C013](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md), [SE-P05-C015](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md), [SE-P14-C006](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c006-semantica-teclado-foco-y-tecnologias-de-asistencia/README.md).

## Sinónimos y traducción

**Sinónimos, siglas y variantes que usa el programa:** «Genéricos».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Python: typing](https://docs.python.org/3/library/typing.html) — `Generic`, `TypeVar`, uniones y `assert_never`; autoridad: Python Software Foundation.
- [PEP 484: Type Hints](https://peps.python.org/pep-0484/) — anotaciones como información para herramientas externas; autoridad: Python Software Foundation.
- [PEP 634: Structural Pattern Matching: Specification](https://peps.python.org/pep-0634/) — especificación de `match`; autoridad: Python Software Foundation.
- [PEP 636: Structural Pattern Matching: Tutorial](https://peps.python.org/pep-0636/) — patrones de clase, de unión y caso comodín; autoridad: Python Software Foundation.
- [Python: dataclasses](https://docs.python.org/3/library/dataclasses.html) — `frozen=True` y comparación por valor; autoridad: Python Software Foundation.

---

[↑ Glosario](../../README.md) · [← Generador](./generador.md) · [Gestión de postura →](./gestion-de-postura.md)
