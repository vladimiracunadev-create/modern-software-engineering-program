# Reproducción mínima

[↑ Glosario](../../README.md) · [← Reproducción determinista](./reproduccion-determinista.md) · [Reproducción y revisión →](./reproduccion-y-revision.md)

> **Tipo:** práctica o técnica · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Entrada más pequeña que sigue produciendo el fallo.

Definición de trabajo de [SE-P05-C012 — Depuración y programación defensiva](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md).

## Por qué importa

La clase donde se define, [SE-P05-C012 — Depuración y programación defensiva](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md), existe con este propósito: la clase existe para que depurar deje de ser «probar cosas hasta que funcione» y pase a ser un método: reproducir, acotar, formular una hipótesis que pueda refutarse, comprobarla y dejar una prueba que impida el regreso.

## Cómo funciona

Según [SE-P05-C012 — Depuración y programación defensiva](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md):

La CLI diagnóstica define sus fronteras en una lista escrita: el archivo del plan, los argumentos, las respuestas de las pruebas y el JSON de salida. En cada una hay una función `validar_*` que lanza un `ErrorDeEntrada` con el identificador del registro y la regla; el núcleo asume datos válidos y usa `assert` solo para invariantes (la lista de pruebas ordenada). Una opción `--lenient` cambia la política de rechazar a aislar: los registros inválidos van a `rechazados.json` y el programa termina con un código de salida distinto de cero si hubo alguno.

## Ejemplo

Ejemplo de [SE-P05-C012 — Depuración y programación defensiva](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md) (sección «Ejemplo profesional»):

La CLI diagnóstica define sus fronteras en una lista escrita: el archivo del plan, los argumentos, las respuestas de las pruebas y el JSON de salida. En cada una hay una función `validar_*` que lanza un `ErrorDeEntrada` con el identificador del registro y la regla; el núcleo asume datos válidos y usa `assert` solo para invariantes (la lista de pruebas ordenada). Una opción `--lenient` cambia la política de rechazar a aislar: los registros inválidos van a `rechazados.json` y el programa termina con un código de salida distinto de cero si hubo alguno.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P05-C012 — Depuración y programación defensiva](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md)) son:

- **El informe es plausible y falso** — causa: una etapa corrige en silencio un dato roto. Corrección: validar en la frontera y rechazar o aislar.
- **El arreglo «funciona» y el fallo vuelve** — causa: se cambió el orden de los datos, no la causa. Corrección: hipótesis rivales y prueba que pueda refutar.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P05-C012 — Depuración y programación defensiva](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md)) son: Las definiciones son operativas para la CLI diagnóstica. La documentación de `logging`, `pdb` y `assert` enlazada al final detalla el comportamiento exacto de cada herramienta. Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se depuró un programa real, no se midió el costo de rechazar datos en un servicio ni se probó la depuración de código concurrente o de memoria. El bloque continúa con `SE-P05-C013`, que aplica la política de frontera al texto, las expresiones regulares y las fechas.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C005](../../../classes/part-05-fundamentos-de-programacion/se-p05-c005-errores-excepciones-y-resultados-explicitos/README.md), [SE-P05-C009](../../../classes/part-05-fundamentos-de-programacion/se-p05-c009-pruebas-tempranas-y-diseno-por-ejemplos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Bisección](../b/biseccion.md), [Bitácora de depuración](../b/bitacora-de-depuracion.md), [Defecto](../d/defecto.md), [Fallar rápido](../f/fallar-rapido.md), [Frontera](../f/frontera.md), [Hipótesis refutable](../h/hipotesis-refutable.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C012 — Depuración y programación defensiva](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P04-C010](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c010-resolucion-sistematica-y-registro-de-hipotesis/README.md).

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

[↑ Glosario](../../README.md) · [← Reproducción determinista](./reproduccion-determinista.md) · [Reproducción y revisión →](./reproduccion-y-revision.md)
