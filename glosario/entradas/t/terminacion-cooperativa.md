# Terminación cooperativa

[↑ Glosario](../../README.md) · [← Terminación](./terminacion.md) · [Terminación en falso →](./terminacion-en-falso.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md)

## Definición

Solicitud que permite al programa cerrar ordenadamente.

Definición de trabajo de [SE-P02-C004 — Procesos, señales, servicios y tareas programadas](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md): Consulta entre participantes para resolver un estado en duda sin el coordinador.

## Por qué importa

La clase donde se define, [SE-P02-C004 — Procesos, señales, servicios y tareas programadas](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md), existe con este propósito: la clase existe para modelar ciclo de vida, señales, supervisión y reinicio de procesos y servicios.

## Cómo funciona

Según [SE-P02-C004 — Procesos, señales, servicios y tareas programadas](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md):

La terminación cooperativa permite dejar de aceptar trabajo, finalizar operaciones y liberar recursos. La terminación forzada reduce esa oportunidad. El código de salida comunica una categoría de resultado al proceso padre; no sustituye un diagnóstico detallado, pero forma parte del contrato.

Según [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md):

Un participante preparado que no oye al coordinador está **en duda**: no puede abortar (quizá otro ya confirmó) ni confirmar (quizá otro votó «no»). Puede preguntar a los demás participantes (**terminación cooperativa**): si alguno no recibió «preparar», o votó «no», o ya conoce la decisión, el resto se resuelve. Si todos están preparados y nadie conoce la decisión, solo el coordinador puede resolverlo, y los cerrojos siguen retenidos hasta que vuelva. Es el motivo de que 2PC se llame *bloqueante*. Cuando el coordinador no tiene decisión registrada al recuperarse, la **presunción de aborto** permite abortar sin más; cuando la tiene, debe reenviarla.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P02-C004 — Procesos, señales, servicios y tareas programadas](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md):

Un servicio reinicia cada segundo porque la configuración es inválida. Limitar reintentos y conservar el primer error evita saturación; corregir la configuración resuelve la causa. Aumentar prioridad o matar instancias repetidamente no lo hace.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P02-C004 — Procesos, señales, servicios y tareas programadas](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md)) son:

- **Se mata un PID copiado minutos antes** — causa: el PID se trató como identidad permanente. Corrección: revalidar ejecutable, propietario e inicio antes de actuar.
- **CPU baja se interpreta como bloqueo** — causa: se ignoró espera útil. Corrección: correlacionar estado, tiempo, E/S y progreso funcional.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Puede preguntar a los demás participantes (**terminación cooperativa**): si alguno no recibió «preparar», o votó «no», o ya conoce la decisión, el resto se resuelve. ([SE-P32-C013](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P01-C007](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md), [SE-P02-C003](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c003-usuarios-grupos-permisos-y-elevacion-de-privilegios/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [En duda](../e/en-duda.md), [Estado](../e/estado.md), [Resolver](../r/resolver.md), [Acuerdo de compromiso](../a/acuerdo-de-compromiso.md), [Atomicidad](../a/atomicidad.md), [Código de salida](../c/codigo-de-salida.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P02-C004 — Procesos, señales, servicios y tareas programadas](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md) — [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md), Sistemas operativos, terminal y automatización base.
- [SE-P32-C013 — Transacciones distribuidas y 2PC](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [The Open Group — Process Concepts](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html) — define el contrato portable de procesos, rutas, entorno o shell que se contrasta entre sistemas.
- [Microsoft Learn — Processes and Threads](https://learn.microsoft.com/windows/win32/procthread/processes-and-threads) — documenta el comportamiento de Windows o PowerShell que se compara con el contrato POSIX.
- [systemd.service](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) — define ciclo de vida, supervisión o consulta de eventos en systemd.
- [Microsoft Learn — Services](https://learn.microsoft.com/windows/win32/services/services) — documenta el comportamiento de Windows o PowerShell que se compara con el contrato POSIX.
- [PostgreSQL: PREPARE TRANSACTION](https://www.postgresql.org/docs/current/sql-prepare-transaction.html) — primitiva de compromiso en dos fases y sus avisos de uso; autoridad: proyecto PostgreSQL.

---

[↑ Glosario](../../README.md) · [← Terminación](./terminacion.md) · [Terminación en falso →](./terminacion-en-falso.md)
