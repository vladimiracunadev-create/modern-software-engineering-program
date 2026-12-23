# Memoria de estados visitados

[↑ Glosario](../../README.md) · [← Memoización y tabulación](./memoizacion-y-tabulacion.md) · [Memoria de largo plazo →](./memoria-de-largo-plazo.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md)

## Definición

Conjunto de pares (operaciones colocadas, valor del registro) ya explorados y descartados.

Definición de trabajo de [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md).

## Por qué importa

La clase donde se define, [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md), existe con este propósito: la clase existe para que dejes de afirmar «el almacén es consistente» por haber leído su documentación o por haber visto pasar unas pruebas, y empieces a comprobarlo: generar historias de operaciones concurrentes con fallos inyectados, registrar qué se invocó y qué se respondió, y preguntar a un verificador si existe algún orden único, compatible con el tiempo real, que explique lo observado.

## Cómo funciona

Según [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md):

Con la misma generación se mide cuántos nodos explora la búsqueda según el número de clientes, con y sin memoria de estados visitados, sobre 100 historias del almacén correcto por tamaño. Con 2 clientes (8 operaciones) la media es 9,4 nodos con y sin memoria; con 4, 24,4 y 27,8; con 6, 116,1 y 827,9; con 8, 845,2 y 5 776,9; y con 10 clientes (40 operaciones), 2 770,1 con memoria y 10 759,4 sin ella, donde además 46 de 100 historias agotan el tope de 20 000 nodos. El máximo con memoria llega a 26 346 nodos con 10 clientes.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md):

La plataforma prueba su almacén de notas con un ciclo: un generador lanza 5 clientes que escriben y leen un valor durante 30 segundos; una nemesis aísla un nodo, lo restaura y luego reinicia el líder; cada cliente registra invocaciones y respuestas, y las escrituras con tiempo agotado se marcan indeterminadas; al final un verificador revisa la historia y, si falla, extrae la ventana mínima de operaciones que no tiene orden. Antes de cada versión se repite con calendarios distintos y semillas guardadas.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md)) son:

- **El almacén «pasa» pero la lectura vieja llegó a producción** — causa: se comprueba que el valor existió, no su orden. Corrección: verificar linealizabilidad sobre la historia con tiempo real.
- **El verificador condena un almacén correcto** — causa: se registró el instante de aplicación en lugar de invocación y respuesta. Corrección: registrar solo lo que ve el cliente.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Con la misma generación se mide cuántos nodos explora la búsqueda según el número de clientes, con y sin memoria de estados visitados, sobre 100 historias del almacén correcto por tamaño. ([SE-P32-C014](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P32-C011](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md), [SE-P32-C013](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Conjunto](../c/conjunto.md), [Operación](../o/operacion.md), [Registro](../r/registro.md), [Valor](../v/valor.md), [Consistencia secuencial](../c/consistencia-secuencial.md), [Historia](../h/historia.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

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

[↑ Glosario](../../README.md) · [← Memoización y tabulación](./memoizacion-y-tabulacion.md) · [Memoria de largo plazo →](./memoria-de-largo-plazo.md)
