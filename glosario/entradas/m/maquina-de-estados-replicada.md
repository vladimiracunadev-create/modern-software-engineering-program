# Máquina de estados replicada

[↑ Glosario](../../README.md) · [← Máquina de estados](./maquina-de-estados.md) · [Máquina virtual →](./maquina-virtual.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md)

## Definición

Servicio determinista que aplica en el mismo orden las mismas entradas en cada réplica.

Definición de trabajo de [SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md).

## Por qué importa

La clase donde se define, [SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md), existe con este propósito: la clase existe para que dejes de usar el consenso como una caja negra («lo resuelve etcd») y entiendas qué promete y qué no un algoritmo como Raft cuando la red pierde, duplica y retrasa mensajes y los nodos caen.

## Cómo funciona

[SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: Las definiciones son operativas para el simulador de la clase. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con el artículo de Raft enlazado al final.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md):

La plataforma guarda su configuración en un almacén coordinado con Raft de cinco nodos repartidos en tres zonas. El equipo define cuatro comprobaciones: que un reinicio no repita voto (el término y el voto se guardan antes de responder), que las pruebas de caos incluyan aislar al líder y mantener escrituras hacia él, que cada escritura se reintente con una clave de idempotencia porque «sin respuesta» no significa «no aplicada», y que se vigile el número de elecciones por hora como señal de un tiempo de espera mal ajustado.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md)) son:

- **Se reinician nodos y se eligen dos líderes en un término** — causa: el voto no se guardó antes de responder. Corrección: persistir término y voto antes de contestar.
- **Una orden aceptada desaparece** — causa: se reconoció antes de comprometer. Corrección: reconocer solo tras la mayoría.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md)) son: Las definiciones son operativas para el simulador de la clase. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con el artículo de Raft enlazado al final. Se ejecutaron cuatro experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con recuentos idénticos. No se midió ninguna implementación real de Raft, no se cubrieron cambios de membresía, compactación del registro ni discos que mienten, y dos defectos introducidos no fueron detectados. El bloque continúa con `SE-P32-C012`, que pregunta qué se puede replicar sin consenso, y `SE-P32-C013`, que lo usa para decidir un compromiso.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P32-C009](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c009-replicacion-sharding-y-balanceo/README.md), [SE-P32-C010](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c010-caos-controlado-y-pruebas-de-distribucion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Réplica](../r/replica.md), [Servicio](../s/servicio.md), [Candidato](../c/candidato.md), [Coincidencia de registros](../c/coincidencia-de-registros.md), [Entrada comprometida](../e/entrada-comprometida.md), [Invariante](../i/invariante.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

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

[↑ Glosario](../../README.md) · [← Máquina de estados](./maquina-de-estados.md) · [Máquina virtual →](./maquina-virtual.md)
