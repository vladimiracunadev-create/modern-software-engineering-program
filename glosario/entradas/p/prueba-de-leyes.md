# Prueba de leyes

[↑ Glosario](../../README.md) · [← Prueba de integración](./prueba-de-integracion.md) · [Prueba de pares →](./prueba-de-pares.md)

> **Tipo:** práctica o técnica · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md)

## Definición

Comprobación de una propiedad con muchos casos aleatorios, que no es una demostración.

Definición de trabajo de [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md).

## Por qué importa

La clase donde se define, [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md), existe con este propósito: la clase existe para que dejes de afirmar «el almacén es consistente» por haber leído su documentación o por haber visto pasar unas pruebas, y empieces a comprobarlo: generar historias de operaciones concurrentes con fallos inyectados, registrar qué se invocó y qué se respondió, y preguntar a un verificador si existe algún orden único, compatible con el tiempo real, que explique lo observado.

## Cómo funciona

[SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: Las definiciones son operativas para un registro de la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md):

La plataforma prueba su almacén de notas con un ciclo: un generador lanza 5 clientes que escriben y leen un valor durante 30 segundos; una nemesis aísla un nodo, lo restaura y luego reinicia el líder; cada cliente registra invocaciones y respuestas, y las escrituras con tiempo agotado se marcan indeterminadas; al final un verificador revisa la historia y, si falla, extrae la ventana mínima de operaciones que no tiene orden. Antes de cada versión se repite con calendarios distintos y semillas guardadas.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md)) son:

- **El almacén «pasa» pero la lectura vieja llegó a producción** — causa: se comprueba que el valor existió, no su orden. Corrección: verificar linealizabilidad sobre la historia con tiempo real.
- **El verificador condena un almacén correcto** — causa: se registró el instante de aplicación en lugar de invocación y respuesta. Corrección: registrar solo lo que ve el cliente.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md)) son: Las definiciones son operativas para un registro de la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron cuatro experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se verificó ningún sistema real: el registro, los almacenes defectuosos, el generador y los calendarios los escribió el autor, y el verificador trata un solo registro, sin transacciones. El bloque continúa con el taller:

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P32-C011](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md), [SE-P32-C013](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Propiedad](./propiedad.md), [Consistencia secuencial](../c/consistencia-secuencial.md), [Historia](../h/historia.md), [Historia mínima](../h/historia-minima.md), [Linealizabilidad](../l/linealizabilidad.md), [Linealizable](../l/linealizable.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P32-C012](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Herlihy, M. P. y Wing, J. M., «Linearizability: A Correctness Condition for Concurrent Objects», ACM TOPLAS 12(3), 1990](https://cs.brown.edu/~mph/HerlihyW90/p463-herlihy.pdf) — definición de linealizabilidad; autoridad: autores del concepto (copia alojada por uno de ellos).
- [Lowe, G., «Testing for linearizability»](https://www.cs.ox.ac.uk/people/gavin.lowe/LinearizabilityTesting/paper.pdf) — verificación con memoria de estados; autoridad: autor y Universidad de Oxford.
- [Jepsen: Analyses](https://jepsen.io/analyses) — análisis publicados de sistemas distribuidos con el método; autoridad: Jepsen.
- [Jepsen: Consistency Models](https://jepsen.io/consistency) — mapa de modelos de consistencia, entre ellos la linealizabilidad y la secuencial; autoridad: Jepsen.
- [Jepsen (repositorio)](https://github.com/jepsen-io/jepsen) — marco de pruebas con generadores y nemesis; autoridad: proyecto Jepsen.

---

[↑ Glosario](../../README.md) · [← Prueba de integración](./prueba-de-integracion.md) · [Prueba de pares →](./prueba-de-pares.md)
