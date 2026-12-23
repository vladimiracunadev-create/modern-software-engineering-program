# Planificador

[↑ Glosario](../../README.md) · [← Planificación](./planificacion.md) · [Plano de control →](./plano-de-control.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Componente que arranca trabajos en instantes o periodos dados, sin garantizar cuándo terminan.

Definición de trabajo de [SE-P18-C007 — Schedulers, workers y trabajos por lotes](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c007-schedulers-workers-y-trabajos-por-lotes/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md): Componente que decide qué hilo o tarea ejecuta a continuación.
- En [SE-P33-C003 — Orquestación y scheduling](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c003-orquestacion-y-scheduling/README.md): Componente que decide en qué nodo se ejecuta cada unidad a partir de lo que pide y de lo que hay libre.

## Por qué importa

La clase donde se define, [SE-P18-C007 — Schedulers, workers y trabajos por lotes](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c007-schedulers-workers-y-trabajos-por-lotes/README.md), existe con este propósito: la clase existe para decidir cómo se programa, se reparte y se acota el trabajo que un servicio hace por su cuenta —una ejecución periódica, un grupo de trabajadores, una cola de lotes— de modo que un trabajo lento no se pise a sí mismo, un trabajador adecuado haga cada tarea y un trabajo imposible no bloquee a los demás.

## Cómo funciona

Según [SE-P18-C007 — Schedulers, workers y trabajos por lotes](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c007-schedulers-workers-y-trabajos-por-lotes/README.md):

Con una duración media de 40 s y un periodo de 60 s «cabe de sobra»; pero si la duración varía, una fracción de ejecuciones superará los 60 s. Lo que importa para decidir no es el promedio sino la **proporción que supera el periodo** y cuánto la supera. Medir percentiles (p95, p99) y no solo la media es la base de un planificador honesto. Cuando esa proporción crece, hay que cambiar el diseño: dividir el trabajo, ampliar el periodo o poner un límite de tiempo por ejecución.

Según [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md):

**Cómo leer la figura.** Cada grupo es un valor final posible del contador con *k* = 2; la barra coral cuenta los órdenes sin cerrojo que terminan ahí y la verde, los de la versión protegida. Solo 6 de 70 órdenes sin protección dan 4: una prueba que corra el programa unas cuantas veces vería casi siempre un valor incorrecto en este modelo, y en un sistema real puede no verlo nunca si el planificador no produce los órdenes malos. **Dónde deja de valer:** es un modelo exhaustivo con pasos atómicos definidos por el autor, no una ejecución real, y los órdenes de un sistema real no son equiprobables; por eso «la probé 1 000 veces y funcionó» no demuestra nada.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P18-C007 — Schedulers, workers y trabajos por lotes](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c007-schedulers-workers-y-trabajos-por-lotes/README.md):

`notas servir` programa tres trabajos: la sincronización cada 60 s con política de **omitir si sigue activa** y un límite de 50 s por ejecución, la exportación nocturna con un candado de archivo para que solo una instancia la ejecute, y un lote de revisiones con tamaño 200. Las consultas a la base se reparten con ocho hilos y los informes con cuatro procesos, que arrancan una vez y se reutilizan.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Dos ejecuciones escriben el mismo archivo** — causa: el planificador arranca sin comprobar la anterior. Corrección: política de solape con candado y límite de tiempo. ([SE-P18-C007](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c007-schedulers-workers-y-trabajos-por-lotes/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Medir percentiles (p95, p99) y no solo la media es la base de un planificador honesto. ([SE-P18-C007](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c007-schedulers-workers-y-trabajos-por-lotes/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C004](../../../classes/part-05-fundamentos-de-programacion/se-p05-c004-funciones-parametros-retorno-y-alcance/README.md), [SE-P05-C006](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md), [SE-P05-C011](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Componente](../c/componente.md), [Hilo](../h/hilo.md), [Instante](../i/instante.md), [Tarea](../t/tarea.md), [Bloqueo mutuo](../b/bloqueo-mutuo.md), [Carrera de datos](../c/carrera-de-datos.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C015 — Concurrencia elemental](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P18-C007 — Schedulers, workers y trabajos por lotes](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c007-schedulers-workers-y-trabajos-por-lotes/README.md) — [Parte 18](../../../classes/part-18-cli-tui-servicios-y-automatizacion/README.md), CLI, TUI, servicios y automatización.
- [SE-P33-C003 — Orquestación y scheduling](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c003-orquestacion-y-scheduling/README.md) — [Parte 33](../../../classes/part-33-cloud-plataforma-e-infraestructura/README.md), Cloud, plataforma e infraestructura.

**También se usa en** (38 clases más lo mencionan; las que más):

[SE-P32-C010](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c010-caos-controlado-y-pruebas-de-distribucion/README.md), [SE-P22-C004](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c004-sistemas-de-tiempo-real-y-deadlines/README.md), [SE-P32-C015](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c015-taller-reproducir-una-carrera-y-un-fallo-parcial/README.md), [SE-P51-C008](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md), [SE-P40-C006](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c006-infraestructura-como-codigo-en-pipeline/README.md), [SE-P18-C004](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c004-codigos-de-salida-errores-y-diagnostico/README.md), [SE-P32-C001](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c001-concurrencia-paralelismo-y-asincronia/README.md), [SE-P34-C002](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c002-aislamiento-multi-inquilino-y-vecino-ruidoso/README.md).

**Aparece en los casos de estudio:** [Spotify](../../../casos/exito/spotify.md), [Therac-25](../../../casos/fallo/therac-25.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [POSIX: crontab](https://pubs.opengroup.org/onlinepubs/9699919799/utilities/crontab.html) — formato de las entradas periódicas; autoridad: The Open Group.
- [Google SRE: Distributed Periodic Scheduling with Cron](https://sre.google/sre-book/distributed-periodic-scheduling/) — fallos de la planificación periódica; autoridad: Google.
- [Python: `concurrent.futures`](https://docs.python.org/3/library/concurrent.futures.html) — pools de hilos y procesos; autoridad: documentación de Python.
- [Python: `multiprocessing`](https://docs.python.org/3/library/multiprocessing.html#contexts-and-start-methods) — métodos de inicio de procesos; autoridad: documentación de Python.
- [Amazon SQS: colas de mensajes fallidos](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html) — patrón de cola de muertos; autoridad: documentación de AWS.

---

[↑ Glosario](../../README.md) · [← Planificación](./planificacion.md) · [Plano de control →](./plano-de-control.md)
