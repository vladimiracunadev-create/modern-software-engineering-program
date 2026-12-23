# Carrera de datos

[↑ Glosario](../../README.md) · [← Carrera](./carrera.md) · [Carrera entre peticiones →](./carrera-entre-peticiones.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Resultado que depende del orden de pasos de dos hilos que acceden al mismo dato.

Definición de trabajo de [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P32-C002 — Memoria compartida, locks y condiciones de carrera](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c002-memoria-compartida-locks-y-condiciones-de-carrera/README.md): Acceso concurrente a una posición de memoria, con al menos una escritura y sin sincronización que ordene los accesos.

## Por qué importa

En [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md), el tema «Carreras de datos» importa porque una operación compuesta puede perder actualizaciones sin dar error.

## Cómo funciona

Según [SE-P32-C002 — Memoria compartida, locks y condiciones de carrera](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c002-memoria-compartida-locks-y-condiciones-de-carrera/README.md):

Una **carrera de datos** ocurre cuando dos tareas acceden a la misma posición de memoria, al menos una escribe y no hay sincronización que las ordene. Una **condición de carrera** es más general: el resultado depende del orden de pasos, aunque cada acceso esté protegido; por ejemplo, comprobar si queda cupo y luego descontarlo en dos pasos protegidos por separado. En `contador += 1` hay tres pasos: leer, sumar, escribir. Si dos hilos leen el mismo valor antes de que cualquiera escriba, uno de los incrementos desaparece. El GIL de CPython evita que se corrompa la estructura interna del intérprete, no que tu programa pierda un incremento: la secuencia sigue siendo de varios pasos y el intérprete puede cambiar de hilo entre ellos.

## Ejemplo

Caso medido en la sección «La carrera de datos» de [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md):

El incremento `contador += 1` son tres pasos: leer el valor, sumar uno y escribir. Si dos hilos leen el mismo valor antes de que alguno escriba, uno de los incrementos se pierde. La FAQ de la biblioteca de Python lo advierte: las operaciones compuestas sobre una variable compartida no son seguras sin sincronización, y que el GIL exista no las vuelve atómicas.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md)) son:

- **Un contador compartido pierde actualizaciones** — causa: operación compuesta sin sincronización. Corrección: cerrojo, o un solo dueño con cola.
- **El programa se queda parado sin error ni procesador** — causa: bloqueo mutuo por cerrojos en orden opuesto. Corrección: orden global de tomas y `timeout` en `acquire`.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Una **carrera de datos** ocurre cuando dos tareas acceden a la misma posición de memoria, al menos una escribe y no hay sincronización que las ordene. ([SE-P32-C002](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c002-memoria-compartida-locks-y-condiciones-de-carrera/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C004](../../../classes/part-05-fundamentos-de-programacion/se-p05-c004-funciones-parametros-retorno-y-alcance/README.md), [SE-P05-C006](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md), [SE-P05-C011](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Hilo](../h/hilo.md), [Resultado](../r/resultado.md), [Bloqueo mutuo](../b/bloqueo-mutuo.md), [Cerrojo](./cerrojo.md), [Concurrencia](./concurrencia.md), [Contención](./contencion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P32-C002 — Memoria compartida, locks y condiciones de carrera](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c002-memoria-compartida-locks-y-condiciones-de-carrera/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

**También se usa en** (14 clases más lo mencionan; las que más):

[SE-P06-C001](../../../classes/part-06-paradigmas-de-programacion/se-p06-c001-programacion-imperativa-y-estado-mutable/README.md), [SE-P06-C002](../../../classes/part-06-paradigmas-de-programacion/se-p06-c002-programacion-procedural-y-descomposicion-funcional/README.md), [SE-P06-C003](../../../classes/part-06-paradigmas-de-programacion/se-p06-c003-orientacion-a-objetos-mensajes-y-encapsulacion/README.md), [SE-P06-C004](../../../classes/part-06-paradigmas-de-programacion/se-p06-c004-programacion-funcional-composicion-e-inmutabilidad/README.md), [SE-P06-C005](../../../classes/part-06-paradigmas-de-programacion/se-p06-c005-programacion-declarativa-y-basada-en-reglas/README.md), [SE-P06-C006](../../../classes/part-06-paradigmas-de-programacion/se-p06-c006-programacion-logica-y-resolucion/README.md), [SE-P06-C007](../../../classes/part-06-paradigmas-de-programacion/se-p06-c007-programacion-orientada-a-eventos/README.md), [SE-P06-C008](../../../classes/part-06-paradigmas-de-programacion/se-p06-c008-programacion-reactiva-y-flujos/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «Carreras de datos».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Python: threading](https://docs.python.org/3/library/threading.html) — hilos, cerrojos y primitivas de sincronización; autoridad: Python Software Foundation.
- [Python: preguntas frecuentes de la biblioteca](https://docs.python.org/3/faq/library.html) — qué mutaciones de valores compartidos son seguras entre hilos; autoridad: Python Software Foundation.
- [Python: glosario (bloqueo global del intérprete)](https://docs.python.org/3/glossary.html) — qué es el GIL y qué implica; autoridad: Python Software Foundation.
- [PEP 703: Making the Global Interpreter Lock Optional in CPython](https://peps.python.org/pep-0703/) — compilación opcional sin GIL y sus consecuencias; autoridad: Python Software Foundation.
- [Python: asyncio, corrutinas y tareas](https://docs.python.org/3/library/asyncio-task.html) — ejecución cooperativa y `sleep(0)`; autoridad: Python Software Foundation.

---

[↑ Glosario](../../README.md) · [← Carrera](./carrera.md) · [Carrera entre peticiones →](./carrera-entre-peticiones.md)
