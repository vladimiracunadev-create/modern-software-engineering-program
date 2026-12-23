# Copia profunda

[↑ Glosario](../../README.md) · [← Copia consistente](./copia-consistente.md) · [Copia superficial →](./copia-superficial.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Copia recursiva que también duplica lo anidado y recuerda lo ya copiado.

Definición de trabajo de [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P26-C002 — GoF creacionales: Factory, Builder, Singleton y Prototype](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c002-gof-creacionales-factory-builder-singleton-y-prototype/README.md): Copia recursiva que no comparte componentes mutables.

## Por qué importa

La clase donde se define, [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md), existe con este propósito: la clase existe para que dejes de pensar que una variable «contiene» un valor y empieces a pensar que un nombre *apunta* a un objeto que otros nombres, listas y funciones también pueden alcanzar.

## Cómo funciona

Según [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md):

Hay tres cosas que un programador llama «copiar». La **asignación** no copia: añade un nombre. La **copia superficial** (`list(x)`, `x[:]`, `dict(x)`, `x.copy()`, `copy.copy(x)`) crea un contenedor nuevo cuyos elementos son *las mismas referencias*; por eso separa los elementos de primer nivel pero comparte todo lo que estos contienen. La **copia profunda** (`copy.deepcopy(x)`) copia recursivamente y recuerda lo ya copiado (un `memo`), de modo que maneja ciclos y no duplica un objeto alcanzado por dos caminos.

Según [SE-P26-C002 — GoF creacionales: Factory, Builder, Singleton y Prototype](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c002-gof-creacionales-factory-builder-singleton-y-prototype/README.md):

El Prototype crea objetos copiando uno configurado; en Python, `copy.copy` y `copy.deepcopy`. El defecto es la **copia superficial**: copia el objeto pero comparte las referencias a sus componentes mutables. En el experimento, una plantilla de aviso tiene una lista de destinatarios; se crean 1000 clones con `copy.copy`, se añade «ana» a la lista de uno y **1000 de 1000** la tienen, porque comparten la misma lista. Con `copy.deepcopy`, la tiene 1 de 1000. La copia profunda tiene un costo: unos 11 µs frente a unos 0,6 µs de construir el objeto (cerca de 17 veces más).

## Ejemplo

Ejemplo de [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md) (sección «Ejemplo mínimo»):

Resultado: `3 3 2`. El diccionario `superficial` es otro objeto, pero su clave `"pruebas"` apunta a la misma lista que la de `plan`; solo la copia profunda tiene su propia lista. Es el defecto del informe de diferencias vacío, reducido a seis líneas.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md)) son:

- **Todas las filas de una matriz cambian a la vez** — causa: `[[0]*n]*n` repite una referencia. Corrección: comprensión con una fila nueva por vuelta.
- **La copia cambia cuando cambia el original** — causa: copia superficial con lista anidada. Corrección: `copy.deepcopy` o estructuras inmutables.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- La **copia profunda** (`copy.deepcopy(x)`) copia recursivamente y recuerda lo ya copiado (un `memo`), de modo que maneja ciclos y no duplica un objeto alcanzado por dos caminos. ([SE-P05-C011](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C004](../../../classes/part-05-fundamentos-de-programacion/se-p05-c004-funciones-parametros-retorno-y-alcance/README.md), [SE-P05-C006](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Componente](./componente.md), [Alias](../a/alias.md), [Builder](../b/builder.md), [Caché](./cache.md), [Centinela](./centinela.md), [Contador de referencias](./contador-de-referencias.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P26-C002 — GoF creacionales: Factory, Builder, Singleton y Prototype](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c002-gof-creacionales-factory-builder-singleton-y-prototype/README.md) — [Parte 26](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/README.md), Patrones de diseño, empresariales y de resiliencia.

**También se usa en** (6 clases más lo mencionan; las que más):

[SE-P06-C001](../../../classes/part-06-paradigmas-de-programacion/se-p06-c001-programacion-imperativa-y-estado-mutable/README.md), [SE-P09-C012](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c012-proyecto-sdk-y-cli-con-compatibilidad-verificada/README.md), [SE-P10-C012](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c012-proyecto-product-brief-respaldado-por-evidencia/README.md), [SE-P13-C008](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c008-compatibilidad-versionado-y-evolucion-de-contratos/README.md), [SE-P27-C011](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c011-taller-revisar-una-arquitectura-contra-escenarios/README.md), [SE-P27-C012](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c012-proyecto-arquitectura-defendible-y-verificable/README.md).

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

[↑ Glosario](../../README.md) · [← Copia consistente](./copia-consistente.md) · [Copia superficial →](./copia-superficial.md)
