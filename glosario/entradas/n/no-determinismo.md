# No determinismo

[↑ Glosario](../../README.md) · [← No asociatividad](./no-asociatividad.md) · [No verificable →](./no-verificable.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Dependencia de la salida de factores distintos de la entrada, como el orden de un conjunto, el reloj o el azar.

Definición de trabajo de [SE-P43-C003 — Pruebas de caracterización y seams](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c003-pruebas-de-caracterizacion-y-seams/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P20-C015 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-pruebas-de-api/README.md): Propiedad de una prueba que a veces pasa y a veces falla sin que el código cambie.

## Por qué importa

En [SE-P43-C003 — Pruebas de caracterización y seams](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c003-pruebas-de-caracterizacion-y-seams/README.md), el tema «Fuentes de no determinismo» importa porque una salida que varía entre ejecuciones invalida la comparación.

## Cómo funciona

Según [SE-P20-C015 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-pruebas-de-api/README.md):

Una prueba debe producir el mismo resultado sola, antes o después de cualquier otra. Cuando varias comparten una base de datos, un archivo o una variable global, el resultado depende del orden que elija el ejecutor, un filtro o el paralelismo, y los fallos aparecen y desaparecen. La corrección es que cada prueba construya sus datos desde cero o los restaure al terminar. Fowler agrupa estas causas bajo el no determinismo en las pruebas.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P43-C003 — Pruebas de caracterización y seams](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c003-pruebas-de-caracterizacion-y-seams/README.md):

Escenario hipotético, construido para la clase y sin datos reales. Antes de refactorizar `nota_final`, el equipo añade un parámetro `leer_asistencia` con la consulta real como valor por defecto (costura de objeto sin cambio de comportamiento), genera 1 000 entradas con semilla fija y 14 casos de borde, guarda las salidas actuales en un archivo y escribe una prueba que las exige. Mide 18 líneas de 18 cubiertas y 12 mutantes de 12 detectados con el conjunto combinado.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P43-C003 — Pruebas de caracterización y seams](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c003-pruebas-de-caracterizacion-y-seams/README.md)) son:

- **La prueba pasa y producción cambia** — causa: los ejemplos no cubren los bordes de decisión. Corrección: añadir casos de borde y medir mutantes.
- **La prueba falla de forma intermitente** — causa: orden de un conjunto, reloj o azar. Corrección: repetir con condiciones distintas y normalizar la fuente.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Fowler agrupa estas causas bajo el no determinismo en las pruebas. ([SE-P20-C015](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-pruebas-de-api/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C004](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c004-validacion-errores-y-contratos-consistentes/README.md), [SE-P20-C005](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c005-autenticacion-autorizacion-y-contexto/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Conjunto](../c/conjunto.md), [Dependencia](../d/dependencia.md), [Propiedad](../p/propiedad.md), [Aislamiento](../a/aislamiento.md), [Aislamiento de datos](../a/aislamiento-de-datos.md), [Costura](../c/costura.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C015 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-pruebas-de-api/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.
- [SE-P43-C003 — Pruebas de caracterización y seams](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c003-pruebas-de-caracterizacion-y-seams/README.md) — [Parte 43](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/README.md), Mantenimiento y modernización legacy.

**También se usa en** (11 clases más lo mencionan; las que más):

[SE-P35-C008](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c008-datos-deterministas-y-gestion-de-fixtures/README.md), [SE-P35-C010](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c010-flakiness-diagnostico-y-mantenimiento/README.md), [SE-P06-C009](../../../classes/part-06-paradigmas-de-programacion/se-p06-c009-programacion-concurrente-y-actores/README.md), [SE-P19-C013](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md), [SE-P22-C005](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c005-interrupciones-concurrencia-y-estado-compartido/README.md), [SE-P25-C005](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c005-patrones-funcionales-reactivos-y-concurrentes/README.md), [SE-P25-C008](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c008-diseno-para-cambio-prueba-y-operacion/README.md), [SE-P28-C010](../../../classes/part-28-estilos-arquitectonicos/se-p28-c010-evolucion-y-migracion-entre-estilos/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Feathers, «Working Effectively with Legacy Code»](https://www.pearson.com/en-us/subject-catalog/p/working-effectively-with-legacy-code/P200000009466/9780131177055) — pruebas de caracterización y costuras; autoridad: libro de referencia (ISBN 9780131177055).
- [Jia y Harman, «An Analysis and Survey of the Development of Mutation Testing»](https://doi.org/10.1109/TSE.2010.62) — pruebas de mutación; autoridad: IEEE Transactions on Software Engineering, 2011.
- [Python: sys.settrace](https://docs.python.org/3/library/sys.html#sys.settrace) — medición de líneas ejecutadas; autoridad: documentación de Python.
- [Python: PYTHONHASHSEED](https://docs.python.org/3/using/cmdline.html#envvar-PYTHONHASHSEED) — origen del orden variable de los conjuntos; autoridad: documentación de Python.
- [Python: unittest.mock](https://docs.python.org/3/library/unittest.mock.html) — sustitución de dependencias en pruebas; autoridad: documentación de Python.

---

[↑ Glosario](../../README.md) · [← No asociatividad](./no-asociatividad.md) · [No verificable →](./no-verificable.md)
