# Asociativa

[↑ Glosario](../../README.md) · [← ASIL](./asil.md) · [AST →](./ast.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md)

## Definición

El agrupamiento de tres argumentos no cambia el resultado.

Definición de trabajo de [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md).

## Por qué importa

La clase donde se define, [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md), existe con este propósito: la clase existe para que dejes de resolver los conflictos de réplicas escribiendo «gana el último» por reflejo, y puedas elegir con evidencia entre coordinar (consenso, como en Raft), sobrescribir (último escritor gana) o diseñar el dato para que cualquier orden de mensajes converja (tipos de datos replicados sin conflicto, CRDT).

## Cómo funciona

Según [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md):

Un CRDT basado en estado define un conjunto de estados con una unión `merge(a, b)` que debe cumplir tres leyes: conmutativa (`merge(a,b) = merge(b,a)`), asociativa (`merge(merge(a,b),c) = merge(a,merge(b,c))`) e idempotente (`merge(a,a) = a`). La causa de pedirlas es la red: el desorden exige la conmutatividad y la asociatividad, los reenvíos exigen la idempotencia. Con ellas, cualquier orden y cualquier cantidad de copias de los mismos estados dan el mismo resultado. Un ejemplo de lo que falla: sumar los estados como unión no es idempotente, porque recibir el mismo estado dos veces lo cuenta dos veces. El límite: comprobar las leyes con muestras aleatorias detecta defectos, no demuestra su ausencia.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md):

La plataforma separa sus datos replicados en tres grupos: contadores de uso (entregas recibidas, visitas) como contadores G; etiquetas y listas de seguimiento como OR-Set, con una poda programada cuando todas las réplicas confirman haber visto una baja; y las notas y el saldo de créditos, que tienen invariantes no locales, como datos coordinados con un registro por consenso (`SE-P32-C011`). Cada tipo declara su `merge`, sus tres pruebas de leyes y qué intención protege.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md)) son:

- **Faltan incrementos aunque las réplicas coinciden** — causa: se confunde convergencia con conservación. Corrección: un componente por réplica y unión por máximo.
- **Un contador crece al reenviar mensajes** — causa: unión no idempotente (suma). Corrección: máximo por componente o deduplicación por identificador.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió ninguna base de datos real, no se probaron CRDT de secuencias para texto colaborativo ni la poda de metadatos, y los supuestos de red son del autor. La clase siguiente, `SE-P32-C013`, vuelve a coordinar con compromiso en dos fases y lo compara con las sagas.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P32-C009](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c009-replicacion-sharding-y-balanceo/README.md), [SE-P32-C011](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Argumento](./argumento.md), [Resultado](../r/resultado.md), [Conmutativa](../c/conmutativa.md), [Convergencia](../c/convergencia.md), [Convergencia fuerte eventual](../c/convergencia-fuerte-eventual.md), [CRDT](../c/crdt.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

**También se usa en** (6 clases más lo mencionan; las que más):

[SE-P24-C001](../../../classes/part-24-software-especializado-y-dominios/se-p24-c001-software-cientifico-y-reproducibilidad/README.md), [SE-P01-C004](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c004-enteros-coma-flotante-precision-y-errores-numericos/README.md), [SE-P06-C004](../../../classes/part-06-paradigmas-de-programacion/se-p06-c004-programacion-funcional-composicion-e-inmutabilidad/README.md), [SE-P23-C004](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c004-gpu-y-aceleradores-modelo-de-ejecucion/README.md), [SE-P24-C002](../../../classes/part-24-software-especializado-y-dominios/se-p24-c002-ingenieria-de-datos-y-procesamiento-analitico/README.md), [SE-P32-C006](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c006-consistencia-disponibilidad-y-particiones/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Shapiro, M., Preguiça, N., Baquero, C. y Zawirski, M., «Conflict-free Replicated Data Types» (informe de investigación RR-7687, 2011, en HAL)](https://inria.hal.science/inria-00555588) — definición de CRDT, convergencia fuerte eventual, variantes por estado y por operaciones; autoridad: autores del concepto, repositorio HAL de Inria.
- [crdt.tech](https://crdt.tech/) — bibliografía e implementaciones sobre CRDT; autoridad: sitio de la comunidad (no es una norma).
- [Jepsen: Consistency Models](https://jepsen.io/consistency) — mapa de modelos de consistencia; autoridad: proyecto Jepsen.
- [Python: random](https://docs.python.org/3/library/random.html) — generador con semilla usado en el experimento; autoridad: Python Software Foundation.

---

[↑ Glosario](../../README.md) · [← ASIL](./asil.md) · [AST →](./ast.md)
