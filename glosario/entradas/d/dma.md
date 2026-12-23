# DMA

[↑ Glosario](../../README.md) · [← Divulgación coordinada](./divulgacion-coordinada.md) · [DMN →](./dmn.md)

> **Tipo:** sigla · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md)

## Definición

DMA permite transferencias de dispositivo a memoria con intervención acotada de CPU.

Tomado del glosario de [SE-P01-C007 — Procesos, hilos, interrupciones y entrada/salida](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md).

## Por qué importa

La clase donde se define, [SE-P01-C007 — Procesos, hilos, interrupciones y entrada/salida](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md), existe con este propósito: la clase existe para atribuir concurrencia y espera a procesos, hilos, interrupciones e I/O según su mecanismo.

## Cómo funciona

Según [SE-P01-C007 — Procesos, hilos, interrupciones y entrada/salida](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md):

El programa solicita operaciones mediante APIs que llegan a llamadas del sistema. El kernel valida y coordina controladores. Dispositivos pueden avisar completado mediante interrupciones; DMA puede mover datos sin que la CPU copie cada byte. Una llamada bloqueante suspende al hilo hasta una condición, no necesariamente ocupa CPU todo el tiempo.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P01-C007 — Procesos, hilos, interrupciones y entrada/salida](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md):

Un servidor atiende muchas conexiones con I/O asíncrono para evitar un hilo bloqueado por conexión. Si el cuello es cálculo, se consideran procesos o trabajo vectorizado, siempre midiendo costos de coordinación.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P01-C007 — Procesos, hilos, interrupciones y entrada/salida](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md)) son:

- **programa = proceso** — causa: archivo confundido con ejecución. Corrección: distingue descripción e instancia.
- **hilos duplican velocidad** — causa: concurrencia = paralelismo. Corrección: identifica carga, núcleos y runtime.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- DMA puede mover datos sin que la CPU copie cada byte. ([SE-P01-C007](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P01-C005](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c005-cpu-instrucciones-registros-y-ciclos-de-ejecucion/README.md), [SE-P01-C006](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c006-memoria-caches-almacenamiento-y-jerarquias/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Dispositivo](./dispositivo.md), [Transferencia](../t/transferencia.md), [Concurrencia](../c/concurrencia.md), [Hilo](../h/hilo.md), [I/O bloqueante](../i/i-o-bloqueante.md), [Interrupción](../i/interrupcion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P01-C007 — Procesos, hilos, interrupciones y entrada/salida](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Divulgación coordinada](./divulgacion-coordinada.md) · [DMN →](./dmn.md)
