# Hilo

[↑ Glosario](../../README.md) · [← HIL](./hil.md) · [Hipervisor →](./hipervisor.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md)

## Definición

Un **hilo** (*thread*) es una secuencia de ejecución planificable dentro de un proceso ([SE-P01-C007](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md), [SE-P02-C004](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md)). Los hilos de un proceso comparten memoria y recursos, pero cada uno mantiene su pila y su estado de ejecución propios. Es la unidad que el planificador del sistema reparte entre los núcleos.

## Por qué importa

Permite hacer varias cosas dentro de un mismo programa sin copiar memoria, pero introduce el problema central de la programación concurrente: varios flujos tocando los mismos datos. La idea de que «más hilos son más velocidad» es un error clásico: [SE-P01-C007](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md) recuerda que más hilos agregan *overhead* y no crean núcleos. La decisión que cambia es cuándo usar hilos, procesos o entrada/salida asíncrona.

## Cómo funciona

Compartir memoria reduce copia y permite trabajo concurrente, pero introduce **carreras**, dependencia del orden y necesidad de sincronización ([SE-P01-C007](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md)). Comparado con un proceso: un proceso tiene memoria virtual propia; un hilo comparte la del proceso. El sistema operativo interrumpe y cambia de hilo; cada cambio tiene costo. La causa de que muchos hilos no ayuden es que la CPU solo ejecuta tantos hilos a la vez como núcleos tiene, y el resto espera turno.

La alternativa depende de dónde está el cuello: si el programa espera entrada/salida (muchas conexiones), un servidor atiende con E/S asíncrona para evitar un hilo bloqueado por conexión; si el cuello es cálculo, se consideran procesos o trabajo vectorizado, siempre midiendo costos de coordinación ([SE-P01-C007](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md)).

## Ejemplo

```python
n = 0
def inc():
    global n
    for _ in range(100_000): n += 1     # lectura-modificación-escritura sin exclusión

hilos = [threading.Thread(target=inc) for _ in range(4)]
```

El resultado puede ser menor que 400 000 porque las actualizaciones se pisan: es el contador compartido sin contrato que [SE-P01-C007](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md) usa para mostrar una carrera.

## Errores y confusiones comunes

- **«Los hilos duplican la velocidad».** Causa: concurrencia igualada a paralelismo; corrección: identificar carga, núcleos y runtime ([SE-P01-C007](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md)).
- **Compartir estado mutable sin sincronización.** Produce resultados distintos en cada ejecución.
- **Confundir hilo con proceso.** El proceso aísla memoria; el hilo la comparte.

## Límites y cuándo no aplica

Los hilos no ayudan cuando el cuello es un solo recurso secuencial, y en algunos runtimes un bloqueo global del intérprete limita el paralelismo de cálculo en hilos. La sincronización excesiva puede anular el beneficio. Y para aislar fallos o código no confiable, los hilos no sirven: un fallo en un hilo puede derribar el proceso entero.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P01-C005](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c005-cpu-instrucciones-registros-y-ciclos-de-ejecucion/README.md), [SE-P01-C006](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c006-memoria-caches-almacenamiento-y-jerarquias/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Flujo](../f/flujo.md), [Proceso](../p/proceso.md), [Secuencia](../s/secuencia.md), [Código de salida](../c/codigo-de-salida.md), [Concurrencia](../c/concurrencia.md), [Daemon/servicio](../d/daemon-servicio.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P01-C007 — Procesos, hilos, interrupciones y entrada/salida](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.
- [SE-P02-C004 — Procesos, señales, servicios y tareas programadas](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md) — [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md), Sistemas operativos, terminal y automatización base.

**También se usa en** (80 clases más lo mencionan; las que más):

[SE-P23-C004](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c004-gpu-y-aceleradores-modelo-de-ejecucion/README.md), [SE-P32-C002](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c002-memoria-compartida-locks-y-condiciones-de-carrera/README.md), [SE-P25-C005](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c005-patrones-funcionales-reactivos-y-concurrentes/README.md), [SE-P18-C007](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c007-schedulers-workers-y-trabajos-por-lotes/README.md), [SE-P32-C001](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c001-concurrencia-paralelismo-y-asincronia/README.md), [SE-P06-C009](../../../classes/part-06-paradigmas-de-programacion/se-p06-c009-programacion-concurrente-y-actores/README.md), [SE-P35-C010](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c010-flakiness-diagnostico-y-mantenimiento/README.md), [SE-P26-C009](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c009-resiliencia-bulkhead-sidecar-ambassador-y-degradacion/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md), [Slack](../../../casos/exito/slack.md), [Cloudflare](../../../casos/exito/cloudflare.md), [HealthCare.gov](../../../casos/fallo/healthcare-gov.md), [Therac-25](../../../casos/fallo/therac-25.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [The Open Group — Process Concepts](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html) — define el contrato portable de procesos, rutas, entorno o shell que se contrasta entre sistemas.
- [Microsoft Learn — Processes and Threads](https://learn.microsoft.com/windows/win32/procthread/processes-and-threads) — documenta el comportamiento de Windows o PowerShell que se compara con el contrato POSIX.
- [systemd.service](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) — define ciclo de vida, supervisión o consulta de eventos en systemd.
- [Microsoft Learn — Services](https://learn.microsoft.com/windows/win32/services/services) — documenta el comportamiento de Windows o PowerShell que se compara con el contrato POSIX.

---

[↑ Glosario](../../README.md) · [← HIL](./hil.md) · [Hipervisor →](./hipervisor.md)
