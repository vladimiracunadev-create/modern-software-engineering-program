# Exhaustividad

[↑ Glosario](../../README.md) · [← Exfiltración](./exfiltracion.md) · [Éxito y no éxito →](./exito-y-no-exito.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Fracción de los patrones reales que la regla detecta.

Definición de trabajo de [SE-P26-C012 — Proyecto: catálogo de patrones de un sistema real](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c012-proyecto-catalogo-de-patrones-de-un-sistema-real/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md): Propiedad de un `match` que trata todas las variantes del tipo.
- En [SE-P40-C003 — Tests, seguridad y políticas como gates](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c003-tests-seguridad-y-politicas-como-gates/README.md): Fracción de los problemas reales que una regla avisa.

## Por qué importa

La clase donde se define, [SE-P26-C012 — Proyecto: catálogo de patrones de un sistema real](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c012-proyecto-catalogo-de-patrones-de-un-sistema-real/README.md), existe con este propósito: el proyecto integra la parte en un entregable que un equipo puede mantener: un **catálogo de los patrones de un sistema** donde cada entrada responde por la fuerza que resuelve, dónde vive en el código, qué evidencia la sostiene, cuánto cuesta y bajo qué condición se retira.

## Cómo funciona

Según [SE-P26-C012 — Proyecto: catálogo de patrones de un sistema real](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c012-proyecto-catalogo-de-patrones-de-un-sistema-real/README.md):

El **detector por nombre** busca las palabras `Strategy`, `Observer`, `Decorator`, `Factory` y `Singleton` en los nombres de clase: obtiene 2 verdaderos positivos, **5 falsos positivos** y 6 falsos negativos, con **29 % de precisión** y **25 % de exhaustividad**. El **detector estructural** busca la forma con `ast`: una clase abstracta con al menos dos subclases, una subclase que guarda una instancia de su propia base, una lista de llamables con métodos que añaden y recorren, un diccionario de clases y un `__new__` que consulta un atributo de clase. Obtiene 6 verdaderos positivos, 1 falso positivo (el acumulador) y 2 falsos negativos (los dos patrones con diccionarios), con **86 % de precisión** y **75 % de exhaustividad**.

Según [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md):

La sentencia `match` compara un valor con patrones, entre ellos patrones de clase que extraen campos (`case Pagado(monto=m):`). Python no obliga a cubrir todas las variantes: la exhaustividad la comprueba un verificador estático si el último caso es `case _: assert_never(e)`, función de `typing` (3.11) que el verificador acepta solo si no queda ninguna variante sin tratar, y que en ejecución lanza `AssertionError` si llega a ejecutarse.

## Ejemplo

Ejemplo de [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md) (sección «Preguntas frecuentes»):

No como construcción propia: se simulan con una unión de clases y `match`. La exhaustividad la comprueba un verificador estático, no el intérprete.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- **Dónde deja de valer:** el corpus es pequeño, escrito por el autor, y el detector estructural se escribió conociéndolo; con código real, los patrones tienen más variantes y la precisión y la exhaustividad bajarían. ([SE-P26-C012](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c012-proyecto-catalogo-de-patrones-de-un-sistema-real/README.md))
- La exhaustividad la comprueba un verificador estático, no el intérprete. ([SE-P05-C014](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C005](../../../classes/part-05-fundamentos-de-programacion/se-p05-c005-errores-excepciones-y-resultados-explicitos/README.md), [SE-P05-C012](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Problemas](../p/problemas.md), [Propiedad](../p/propiedad.md), [Regla](../r/regla.md), [Tipo](../t/tipo.md), [ADR](../a/adr.md), [Borrado de tipos](../b/borrado-de-tipos.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C014 — Tipos algebraicos y genéricos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P26-C012 — Proyecto: catálogo de patrones de un sistema real](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c012-proyecto-catalogo-de-patrones-de-un-sistema-real/README.md) — [Parte 26](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/README.md), Patrones de diseño, empresariales y de resiliencia.
- [SE-P40-C003 — Tests, seguridad y políticas como gates](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c003-tests-seguridad-y-politicas-como-gates/README.md) — [Parte 40](../../../classes/part-40-ci-cd-iac-y-platform-engineering/README.md), CI/CD, IaC y platform engineering.

**También se usa en** (7 clases más lo mencionan; las que más):

[SE-P10-C009](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c009-etica-del-descubrimiento-y-proteccion-de-participantes/README.md), [SE-P38-C006](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c006-secretos-configuracion-y-separacion-de-ambientes/README.md), [SE-P04-C004](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c004-invariantes-precondiciones-y-poscondiciones/README.md), [SE-P33-C005](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c005-redes-identidad-y-secretos-en-cloud/README.md), [SE-P12-C004](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c004-casos-de-uso-historias-y-job-stories/README.md), [SE-P12-C008](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c008-requisitos-regulatorios-de-datos-y-seguridad/README.md), [SE-P12-C010](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c010-ambiguedad-contradiccion-e-incompletitud/README.md).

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

[↑ Glosario](../../README.md) · [← Exfiltración](./exfiltracion.md) · [Éxito y no éxito →](./exito-y-no-exito.md)
