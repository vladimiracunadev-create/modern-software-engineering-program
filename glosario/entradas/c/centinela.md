# Centinela

[↑ Glosario](../../README.md) · [← Censura](./censura.md) · [Ceremonia ritual →](./ceremonia-ritual.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Objeto único que marca una condición y se compara por identidad.

Definición de trabajo de [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md).

## Por qué importa

La clase donde se define, [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md), existe con este propósito: la clase existe para que dejes de pensar que una variable «contiene» un valor y empieces a pensar que un nombre *apunta* a un objeto que otros nombres, listas y funciones también pueden alcanzar.

## Cómo funciona

Según [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md):

`is` pregunta si dos nombres apuntan al mismo objeto; `==` pregunta si sus valores son iguales. El modelo de datos permite que, para inmutables, el intérprete reutilice objetos. CPython reutiliza los enteros pequeños; en el experimento, de los 311 enteros de −10 a 300 construidos con `int(str(n))`, fueron idénticos al literal **262**, del **−5** al **256**. Dos cadenas de 41 a 43 caracteres construidas por separado resultaron iguales pero no idénticas en las 1 000 comparaciones (0 idénticas). Por eso `if x is 1000` es un error sin importar que a veces dé `True`: depende de qué optimizó la implementación. `is` se reserva para `None` (`x is None`), para centinelas y para comprobar identidad a propósito.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md):

La CLI diagnóstica adopta una regla escrita: las funciones del núcleo **no modifican sus argumentos**; reciben registros y devuelven registros nuevos, y los datos del dominio se representan con tuplas o dataclasses congeladas (`@dataclass(frozen=True)`) para que compartir estructura sea seguro. Solo la frontera que lee el archivo construye listas mutables y se encarga de copiarlas con `copy.deepcopy` cuando hay que conservar el plan original. La caché de resultados usa `functools.lru_cache(maxsize=256)` con un límite explícito en lugar de un diccionario sin tope.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **`x is 1000` da resultados distintos** — causa: se comparó identidad de enteros. Corrección: `==`; `is` solo con `None` o centinelas. ([SE-P05-C011](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md))

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md)) son: Las definiciones describen el uso en la CLI diagnóstica y en CPython. El modelo de datos del lenguaje deja a la implementación el momento de liberar y la reutilización de inmutables; consúltalo en la documentación enlazada al final. Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió el consumo de memoria del proceso, no se probó PyPy ni CPython sin bloqueo global y los comportamientos de recolección son los de CPython 3.12. El bloque continúa con `SE-P05-C012`, que usa esta regla de estado compartido para depurar con método y validar en las fronteras.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C004](../../../classes/part-05-fundamentos-de-programacion/se-p05-c004-funciones-parametros-retorno-y-alcance/README.md), [SE-P05-C006](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Condición](./condicion.md), [Identidad](../i/identidad.md), [Objeto](../o/objeto.md), [Alias](../a/alias.md), [Caché](./cache.md), [Contador de referencias](./contador-de-referencias.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.

**También se usa en** (6 clases más lo mencionan; las que más):

[SE-P02-C007](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c007-variables-de-entorno-configuracion-y-secretos/README.md), [SE-P02-C009](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c009-logs-del-sistema-y-diagnostico-de-fallos/README.md), [SE-P02-C012](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c012-proyecto-kit-de-diagnostico-multiplataforma/README.md), [SE-P05-C004](../../../classes/part-05-fundamentos-de-programacion/se-p05-c004-funciones-parametros-retorno-y-alcance/README.md), [SE-P02-C011](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c011-taller-preparar-y-reparar-un-entorno-reproducible/README.md), [SE-P05-C001](../../../classes/part-05-fundamentos-de-programacion/se-p05-c001-valores-expresiones-tipos-y-variables/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Python: modelo de datos (objetos, valores y tipos)](https://docs.python.org/3/reference/datamodel.html) — identidad, tipo y valor; reutilización de inmutables; liberación dependiente de la implementación; autoridad: Python Software Foundation.
- [Python: módulo gc](https://docs.python.org/3/library/gc.html) — recolector de ciclos, activación y recolección manual; autoridad: Python Software Foundation.
- [Python: módulo weakref](https://docs.python.org/3/library/weakref.html) — referencias débiles y `WeakValueDictionary`; autoridad: Python Software Foundation.
- [Python: módulo copy](https://docs.python.org/3/library/copy.html) — copia superficial y profunda y su tratamiento de ciclos; autoridad: Python Software Foundation.
- [Python: preguntas frecuentes de programación](https://docs.python.org/3/faq/programming.html) — alias, argumentos mutables por defecto y listas multiplicadas; autoridad: Python Software Foundation.

---

[↑ Glosario](../../README.md) · [← Censura](./censura.md) · [Ceremonia ritual →](./ceremonia-ritual.md)
