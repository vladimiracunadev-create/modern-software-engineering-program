# Hipótesis refutable

[↑ Glosario](../../README.md) · [← Hipótesis inductiva](./hipotesis-inductiva.md) · [Hipótesis rival →](./hipotesis-rival.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Explicación que predice un resultado concreto al cambiar una pieza.

Definición de trabajo de [SE-P48-C011 — Taller: diagnosticar el fallo de un harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c011-taller-diagnosticar-el-fallo-de-un-harness/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P05-C012 — Depuración y programación defensiva](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md): Explicación acompañada de una observación que, si ocurre, la descarta.

## Por qué importa

La clase donde se define, [SE-P48-C011 — Taller: diagnosticar el fallo de un harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c011-taller-diagnosticar-el-fallo-de-un-harness/README.md), existe con este propósito: el taller existe para que practiques el diagnóstico que `SE-P48-C001` prometió: pasar de «el agente falló» a «esta pieza del harness falló, por esta razón, y este cambio lo arregla».

## Cómo funciona

[SE-P48-C011 — Taller: diagnosticar el fallo de un harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c011-taller-diagnosticar-el-fallo-de-un-harness/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: consulta la clase para el mecanismo completo.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P48-C011 — Taller: diagnosticar el fallo de un harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c011-taller-diagnosticar-el-fallo-de-un-harness/README.md):

*Escenario ilustrativo: las cifras y los resultados que aparecen en este ejemplo son supuestos de la narración, no mediciones.*

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P48-C011 — Taller: diagnosticar el fallo de un harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c011-taller-diagnosticar-el-fallo-de-un-harness/README.md)) son: Se inyectaron seis fallos del autor en un harness mínimo con política guionizada y se diagnosticaron 30 ejecuciones, en Windows 11 con CPython 3.12.9. El 30 de 30 es un resultado sobre un conjunto cerrado, conocido por quien escribió el diagnosticador. No se diagnosticó ningún fallo real ni se midió el diagnóstico de una persona. El siguiente paso, `SE-P48-C012`, construye el harness mínimo gobernado y lo evalúa contra escenarios adversos.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C005](../../../classes/part-05-fundamentos-de-programacion/se-p05-c005-errores-excepciones-y-resultados-explicitos/README.md), [SE-P05-C009](../../../classes/part-05-fundamentos-de-programacion/se-p05-c009-pruebas-tempranas-y-diseno-por-ejemplos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Explicación](../e/explicacion.md), [Observación](../o/observacion.md), [Resultado](../r/resultado.md), [Bisección](../b/biseccion.md), [Bitácora de depuración](../b/bitacora-de-depuracion.md), [Defecto](../d/defecto.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C012 — Depuración y programación defensiva](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P48-C011 — Taller: diagnosticar el fallo de un harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c011-taller-diagnosticar-el-fallo-de-un-harness/README.md) — [Parte 48](../../../classes/part-48-harness-y-agentic-engineering/README.md), Harness y agentic engineering.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Git: git-bisect](https://git-scm.com/docs/git-bisect) — búsqueda del primer cambio defectuoso por bisección; autoridad: proyecto Git.
- [Python: pdb](https://docs.python.org/3/library/pdb.html) — depurador interactivo y `breakpoint()`; autoridad: Python Software Foundation.
- [Python: traceback](https://docs.python.org/3/library/traceback.html) — lectura y formato del rastro de una excepción; autoridad: Python Software Foundation.
- [Python: logging](https://docs.python.org/3/library/logging.html) — niveles, registradores y manejadores; autoridad: Python Software Foundation.
- [Python: sentencias simples (assert)](https://docs.python.org/3/reference/simple_stmts.html) — semántica de `assert`; autoridad: Python Software Foundation.

---

[↑ Glosario](../../README.md) · [← Hipótesis inductiva](./hipotesis-inductiva.md) · [Hipótesis rival →](./hipotesis-rival.md)
