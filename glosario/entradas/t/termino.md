# Término

[↑ Glosario](../../README.md) · [← Terminal](./terminal.md) · [Términos, hechos y consultas →](./terminos-hechos-y-consultas.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md)

## Definición

Número que solo crece y ordena las épocas de liderazgo; identifica un voto y a un líder.

Definición de trabajo de [SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md).

## Por qué importa

En [SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md), el tema «Términos, votos y elección» importa porque un voto por término y un reloj aleatorio evitan líderes duplicados y empates eternos.

## Cómo funciona

Según [SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md):

**Mecanismo.** Cada nodo guarda un número de término que solo crece y el candidato al que votó en ese término. Un nodo que no oye a un líder durante un tiempo de espera aumenta su término, se vota a sí mismo y pide votos. Concede su voto el nodo que no ha votado ya en ese término y cuyo registro es menos actualizado o igual que el del candidato: el último término del registro gana y, a igualdad, gana el registro más largo. Quien reúne tres votos de cinco se convierte en líder.

Según [SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md):

La plataforma guarda su configuración en un almacén coordinado con Raft de cinco nodos repartidos en tres zonas. El equipo define cuatro comprobaciones: que un reinicio no repita voto (el término y el voto se guardan antes de responder), que las pruebas de caos incluyan aislar al líder y mantener escrituras hacia él, que cada escritura se reintente con una clave de idempotencia porque «sin respuesta» no significa «no aplicada», y que se vigile el número de elecciones por hora como señal de un tiempo de espera mal ajustado. Compara con la organización inicial («tres nodos, los reiniciamos a mano») en tres casos: un reinicio simultáneo de dos nodos, una partición entre zonas y un disco que acepta escrituras sin vaciar sus búferes.

## Ejemplo

Ejemplo de [SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md) (sección «Ejemplo mínimo»):

Resultado: `False True False`. Un candidato con un registro largo pero de término viejo (2, 5) pierde frente a uno más corto de término nuevo (3, 1): importa el término, no la longitud.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Se reinician nodos y se eligen dos líderes en un término** — causa: el voto no se guardó antes de responder. Corrección: persistir término y voto antes de contestar. ([SE-P32-C011](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- **Mecanismo.** Cada nodo guarda un número de término que solo crece y el candidato al que votó en ese término. ([SE-P32-C011](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md))
- No a la vez en el tiempo, sí en un mismo término. ([SE-P32-C011](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P32-C009](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c009-replicacion-sharding-y-balanceo/README.md), [SE-P32-C010](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c010-caos-controlado-y-pruebas-de-distribucion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Época](../e/epoca.md), [Candidato](../c/candidato.md), [Coincidencia de registros](../c/coincidencia-de-registros.md), [Entrada comprometida](../e/entrada-comprometida.md), [Invariante](../i/invariante.md), [Latido](../l/latido.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P32-C011 — Raft en la práctica](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

**También se usa en** (452 clases más lo mencionan; las que más):

[SE-P17-C009](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c009-busqueda-glosarios-y-arquitectura-de-conocimiento/README.md), [SE-P29-C013](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md), [SE-P06-C006](../../../classes/part-06-paradigmas-de-programacion/se-p06-c006-programacion-logica-y-resolucion/README.md), [SE-P43-C010](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c010-economia-de-reescribir-frente-a-evolucionar/README.md), [SE-P45-C006](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c006-ddd-como-lenguaje-ubicuo-y-contexto-para-agentes/README.md), [SE-P46-C003](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c003-contexto-archivos-memoria-y-recuperacion/README.md), [SE-P13-C001](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c001-especificacion-informal-semiformal-y-formal/README.md), [SE-P16-C009](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c009-licencias-de-software-y-obligaciones-basicas/README.md).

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

[↑ Glosario](../../README.md) · [← Terminal](./terminal.md) · [Términos, hechos y consultas →](./terminos-hechos-y-consultas.md)
