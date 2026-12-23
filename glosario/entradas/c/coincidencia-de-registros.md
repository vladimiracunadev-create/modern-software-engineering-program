# Coincidencia de registros

[↑ Glosario](../../README.md) · [← Cohesión](./cohesion.md) · [Cola de cartas muertas →](./cola-de-cartas-muertas.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md)

## Definición

Propiedad por la que dos registros con la misma entrada en un índice son idénticos hasta él.

Definición de trabajo de [SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md).

## Por qué importa

La clase donde se define, [SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md), existe con este propósito: la clase existe para que dejes de usar el consenso como una caja negra («lo resuelve etcd») y entiendas qué promete y qué no un algoritmo como Raft cuando la red pierde, duplica y retrasa mensajes y los nodos caen.

## Cómo funciona

Según [SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md):

**Causa.** La comprobación de coherencia da la propiedad de coincidencia de registros: si dos registros tienen una entrada con el mismo índice y término, son idénticos hasta ese índice. Por inducción, cada entrada que llega pasó una comprobación sobre la anterior.

Según [SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md):

Reproduce el fallo de la clase: **un defecto de protocolo pasa desapercibido hasta que una invariante lo vigila**. Activa `sin_comprobar_previo` (el seguidor acepta entradas sin comprobar el registro previo) y ejecuta 100 semillas. **Síntoma:** 82 ejecuciones con registros incoherentes y entradas distintas comprometidas en un mismo índice, mientras la ejecución parece normal para un cliente que solo escribe y lee. **Hipótesis rivales:** (a) hay un error del simulador; (b) el defecto afecta solo con mensajes duplicados; (c) el defecto es real en el protocolo. **Prueba:** ejecuta el Raft correcto con las mismas semillas (0 violaciones) y repite con el defecto sin pérdidas ni duplicados. **Causa:** sin la comprobación, un seguidor con huecos o entradas viejas las acepta como suyas. **Corrección:** restaurar la comparación del término de la entrada anterior.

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
- **Ver también:** [Índice](../i/indice.md), [Propiedad](../p/propiedad.md), [Registro](../r/registro.md), [Candidato](./candidato.md), [Entrada comprometida](../e/entrada-comprometida.md), [Invariante](../i/invariante.md).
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

[↑ Glosario](../../README.md) · [← Cohesión](./cohesion.md) · [Cola de cartas muertas →](./cola-de-cartas-muertas.md)
