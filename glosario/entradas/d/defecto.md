# Defecto

[↑ Glosario](../../README.md) · [← Deduplicación de peticiones](./deduplicacion-de-peticiones.md) · [Defecto de forma →](./defecto-de-forma.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Diferencia entre el comportamiento del programa y su contrato.

Definición de trabajo de [SE-P05-C012 — Depuración y programación defensiva](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md).

## Por qué importa

La clase donde se define, [SE-P05-C012 — Depuración y programación defensiva](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md), existe con este propósito: la clase existe para que depurar deje de ser «probar cosas hasta que funcione» y pase a ser un método: reproducir, acotar, formular una hipótesis que pueda refutarse, comprobarla y dejar una prueba que impida el regreso.

## Cómo funciona

Según [SE-P05-C012 — Depuración y programación defensiva](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md):

Un defecto es la diferencia entre lo que el programa hace y lo que su contrato promete. Depurar es reducir esa diferencia a una causa. El método tiene cinco pasos y el orden importa. **Reproducir:** conseguir una entrada que falle siempre, y reducirla hasta quitar todo lo que no hace falta; si el fallo no se reproduce, el primer trabajo es observarlo (registro, traza), no arreglarlo. **Formular al menos dos hipótesis rivales:** «la normalización pierde el `None`» frente a «el lector entrega un valor que no esperábamos». **Diseñar una prueba que pueda refutar** la preferida: una observación que cambie de resultado según cuál sea cierta. **Cambiar una sola cosa por vez.** **Dejar una prueba de regresión** que falle antes del arreglo y pase después.

Según [SE-P05-C012 — Depuración y programación defensiva](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md):

Rara vez. Oculta defectos de programación junto con errores esperados. Se captura la excepción concreta que se sabe manejar y se deja pasar el resto con su traceback.

## Ejemplo

Ejemplo de [SE-P05-C012 — Depuración y programación defensiva](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md) (sección «Preguntas frecuentes»):

Rara vez. Oculta defectos de programación junto con errores esperados. Se captura la excepción concreta que se sabe manejar y se deja pasar el resto con su traceback.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Un `except Exception` oculta defectos** — causa: se capturó más de lo que se sabe manejar. Corrección: capturar la excepción concreta y propagar el resto. ([SE-P05-C012](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- **Dónde deja de valer:** exige un único cambio culpable, un historial lineal y una prueba determinista; con un fallo intermitente, con dos defectos o con cambios que no compilan en el medio, la bisección converge a un lugar equivocado o se detiene. ([SE-P05-C012](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md))
- **Qué no prueba:** que el resto de la tubería esté libre de otros defectos; solo cierra esta causa. ([SE-P05-C012](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md))

## Relación con otros conceptos

- **Prerrequisito:** [Contrato](../c/contrato.md), [Contrato](../c/contrato.md).
- **Ver también:** [Bisección](../b/biseccion.md), [Bitácora de depuración](../b/bitacora-de-depuracion.md), [Fallar rápido](../f/fallar-rapido.md), [Frontera](../f/frontera.md), [Hipótesis refutable](../h/hipotesis-refutable.md), [Invariante](../i/invariante.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C012 — Depuración y programación defensiva](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.

**También se usa en** (432 clases más lo mencionan; las que más):

[SE-P20-C016](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-taller-reparar-una-api-insegura-e-inconsistente/README.md), [SE-P34-C012](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c012-taller-y-proyecto-integrador-producto-saas-minimo-con-evidencia/README.md), [SE-P30-C011](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c011-taller-reparar-un-pipeline-defectuoso/README.md), [SE-P12-C012](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c012-proyecto-especificacion-de-requisitos-revisable/README.md), [SE-P19-C013](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md), [SE-P20-C015](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-pruebas-de-api/README.md), [SE-P35-C009](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c009-pruebas-exploratorias-y-sesiones/README.md), [SE-P40-C003](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c003-tests-seguridad-y-politicas-como-gates/README.md).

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

[↑ Glosario](../../README.md) · [← Deduplicación de peticiones](./deduplicacion-de-peticiones.md) · [Defecto de forma →](./defecto-de-forma.md)
