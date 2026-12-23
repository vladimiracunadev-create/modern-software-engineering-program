# Entrada comprometida

[↑ Glosario](../../README.md) · [← Entorno virtual](./entorno-virtual.md) · [Entrada de directorio →](./entrada-de-directorio.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md)

## Definición

Entrada que una mayoría guardó y que el líder sabe segura; es la única que se reconoce y se aplica.

Definición de trabajo de [SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md).

## Por qué importa

La clase donde se define, [SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md), existe con este propósito: la clase existe para que dejes de usar el consenso como una caja negra («lo resuelve etcd») y entiendas qué promete y qué no un algoritmo como Raft cuando la red pierde, duplica y retrasa mensajes y los nodos caen.

## Cómo funciona

Según [SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md):

**Mecanismo.** El simulador anota en cada ejecución: los líderes de cada término (un conjunto de tamaño uno), cada entrada comprometida (si dos nodos comprometen entradas distintas en el mismo índice, es una violación), si cada líder nuevo contiene todas las entradas comprometidas y, cada 4 pasos, si dos registros que coinciden en un índice y un término coinciden en todo lo anterior.

## Ejemplo

Ejemplo de [SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md) (sección «Ejemplo mínimo»):

Resultado de la ejecución real: el Raft correcto da `{'viol': {}, 'elecciones': 4, 'terminos': 8, 'comprometidas': 16, 'aceptadas': 12, 'reconocidas': 12, 'aceptadas_sin_reconocer': 0}`; con el quórum de 2, la misma semilla da `{'lider_sin_entrada_comprometida': 1, 'commit_divergente': 43}`. Mismos mensajes, mismos fallos: lo único que cambió es una constante.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md)) son:

- **Se reinician nodos y se eligen dos líderes en un término** — causa: el voto no se guardó antes de responder. Corrección: persistir término y voto antes de contestar.
- **Una orden aceptada desaparece** — causa: se reconoció antes de comprometer. Corrección: reconocer solo tras la mayoría.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md)) son: Las definiciones son operativas para el simulador de la clase. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con el artículo de Raft enlazado al final. Se ejecutaron cuatro experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con recuentos idénticos. No se midió ninguna implementación real de Raft, no se cubrieron cambios de membresía, compactación del registro ni discos que mienten, y dos defectos introducidos no fueron detectados. El bloque continúa con `SE-P32-C012`, que pregunta qué se puede replicar sin consenso, y `SE-P32-C013`, que lo usa para decidir un compromiso.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P32-C009](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c009-replicacion-sharding-y-balanceo/README.md), [SE-P32-C010](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c010-caos-controlado-y-pruebas-de-distribucion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Candidato](../c/candidato.md), [Coincidencia de registros](../c/coincidencia-de-registros.md), [Invariante](../i/invariante.md), [Latido](../l/latido.md), [Líder obsoleto](../l/lider-obsoleto.md), [Máquina de estados replicada](../m/maquina-de-estados-replicada.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P32-C007](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c007-consenso-eleccion-y-coordinacion/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Ongaro y Ousterhout, «In Search of an Understandable Consensus Algorithm»](https://raft.github.io/raft.pdf) — algoritmo Raft: términos, elección, replicación y seguridad; autoridad: autores del algoritmo (USENIX ATC 2014).
- [The Raft Consensus Algorithm](https://raft.github.io/) — página del proyecto con material, visualización e implementaciones; autoridad: autores del algoritmo.
- [Ongaro, «Consensus: Bridging Theory and Practice» (repositorio de la tesis)](https://github.com/ongardie/dissertation) — desarrollo completo del protocolo y sus extensiones; autoridad: autor del algoritmo.
- [`raft.tla` (especificación TLA+ de Raft)](https://github.com/ongardie/raft.tla) — formalización del protocolo para comprobarlo con un verificador de modelos; autoridad: autor del algoritmo.
- [`etcd-io/raft`](https://github.com/etcd-io/raft) — biblioteca Raft usada por etcd; autoridad: proyecto etcd.

---

[↑ Glosario](../../README.md) · [← Entorno virtual](./entorno-virtual.md) · [Entrada de directorio →](./entrada-de-directorio.md)
