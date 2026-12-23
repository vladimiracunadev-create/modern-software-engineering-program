# Debugger, adapter y runtime

[↑ Glosario](../../README.md) · [← Debounce](./debounce.md) · [Decidibilidad →](./decidibilidad.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 08](../../../classes/part-08-entornos-herramientas-y-depuracion/README.md)

## Definición

La ui habla con un adaptador mediante dap y este traduce al debugger o runtime.

Definición de trabajo de [SE-P08-C002 — Depuradores, breakpoints y observación de estado](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c002-depuradores-breakpoints-y-observacion-de-estado/README.md).

## Por qué importa

En [SE-P08-C002 — Depuradores, breakpoints y observación de estado](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c002-depuradores-breakpoints-y-observacion-de-estado/README.md), el tema «Debugger, adapter y runtime» importa porque la UI habla con un adaptador mediante DAP y este traduce al debugger o runtime.

## Cómo funciona

Según [SE-P08-C002 — Depuradores, breakpoints y observación de estado](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c002-depuradores-breakpoints-y-observacion-de-estado/README.md), en la sección «Debugger, adapter y runtime»:

La UI habla con un adaptador mediante DAP y este traduce al debugger o runtime. Capacidades como breakpoints condicionales o procesos múltiples se negocian. Que la UI muestre un control no implica que el adaptador lo implemente.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P08-C002 — Depuradores, breakpoints y observación de estado](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c002-depuradores-breakpoints-y-observacion-de-estado/README.md):

En el entorno reproducible de diagnóstico, una investigación conserva síntoma, entorno, reproducción, hipótesis, observaciones, causa, corrección y regresión. La implementación de esta clase debe conservar ese contrato aunque cambie la forma interna. El caso profesional no pregunta únicamente si produce una salida: pregunta quién puede producirla, qué estado observa, cómo falla y qué rastro permite disputar una decisión incorrecta.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P08-C002 — Depuradores, breakpoints y observación de estado](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c002-depuradores-breakpoints-y-observacion-de-estado/README.md)) son:

- **El fallo desaparece al depurar** — causa: el depurador altera los tiempos. Corrección: observar con registros o `sys.monitoring` y comparar.
- **Un proceso queda colgado en producción** — causa: `breakpoint()` olvidado. Corrección: regla de revisión y `PYTHONBREAKPOINT=0`.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P08-C002 — Depuradores, breakpoints y observación de estado](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c002-depuradores-breakpoints-y-observacion-de-estado/README.md)) son: Las definiciones son operativas para el entorno reproducible de diagnóstico. No convierten términos con historia más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. El debugger explica una ejecución, no dónde se consume tiempo o memoria en una carga. La siguiente clase usa perfiles dirigidos por pregunta.

## Relación con otros conceptos

- **Prerrequisito:** ninguno declarado en las clases.
- **Ver también:** [Adaptador](../a/adaptador.md), [Runtime](../r/runtime.md), [Breakpoint y condición](../b/breakpoint-y-condicion.md), [Heisenbug y costo de pausa](../h/heisenbug-y-costo-de-pausa.md), [Stack frame y alcance](../s/stack-frame-y-alcance.md), [Step, continue y watch](../s/step-continue-y-watch.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P08-C002 — Depuradores, breakpoints y observación de estado](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c002-depuradores-breakpoints-y-observacion-de-estado/README.md) — [Parte 08](../../../classes/part-08-entornos-herramientas-y-depuracion/README.md), Entornos, herramientas y depuración.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Language Server Protocol 3.18](https://microsoft.github.io/language-server-protocol/specifications/lsp/3.18/specification/) — Mensajes, capacidades y sincronización entre editor y servidor; autoridad: Microsoft.
- [Debug Adapter Protocol](https://microsoft.github.io/debug-adapter-protocol/) — Breakpoints, frames, variables y negociación de capacidades; autoridad: Microsoft.
- [Python Debugging and Profiling](https://docs.python.org/3/library/debug.html) — Pdb, cprofile, timeit, tracemalloc y límites instrumentales; autoridad: Python Software Foundation.
- [Python venv](https://docs.python.org/3/library/venv.html) — Aislamiento de intérprete, scripts y entorno virtual; autoridad: Python Software Foundation.
- [Development Container Specification](https://containers.dev/implementors/spec/) — Configuración reproducible de herramientas y ciclo de vida del contenedor; autoridad: Dev Container Specification maintainers.

---

[↑ Glosario](../../README.md) · [← Debounce](./debounce.md) · [Decidibilidad →](./decidibilidad.md)
