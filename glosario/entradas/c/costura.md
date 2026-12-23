# Costura

[↑ Glosario](../../README.md) · [← Costo por solución aceptada](./costo-por-solucion-aceptada.md) · [Cota →](./cota.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** desarrollada · **Familia:** F — Calidad, seguridad y entrega · **Primera aparición:** [Parte 35](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/README.md)

## Definición

Una **costura** (*seam*, de Feathers) es un lugar donde puede alterarse el comportamiento de un programa sin editar el código en ese lugar ([SE-P43-C003](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c003-pruebas-de-caracterizacion-y-seams/README.md)). En [SE-P35-C002](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c002-pruebas-unitarias-y-diseno-testable/README.md) se usa en un sentido práctico: el punto del código donde se puede reemplazar una dependencia sin editar la unidad.

## Por qué importa

Es lo que permite probar y refactorizar código heredado: sin costura, probar una función exige ejecutar su dependencia lenta o real. [SE-P43-C003](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c003-pruebas-de-caracterizacion-y-seams/README.md) lo muestra con un síntoma concreto: la suite tarda minutos porque cada prueba paga la dependencia lenta; la corrección es crear una costura y sustituirla.

## Cómo funciona

Feathers distingue tres clases. En una **costura de objeto**, el comportamiento depende de un objeto o función que se puede sustituir (se pasa como argumento, se hereda, se reemplaza en una prueba); es la más usada. En una **costura de enlace** se cambia lo que se enlaza (otra biblioteca o módulo con el mismo nombre en el entorno de prueba). En una **costura de preprocesamiento** se transforma el texto antes de compilar.

## Ejemplo

[SE-P43-C003](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c003-pruebas-de-caracterizacion-y-seams/README.md) (escenario hipotético): antes de refactorizar `nota_final`, el equipo añade un parámetro `leer_asistencia` con la consulta real como valor por defecto, una costura de objeto sin cambio de comportamiento. Luego genera 1 000 entradas con semilla fija y 14 casos de borde, guarda las salidas actuales y escribe una prueba que las exige.

```python
def nota_final(alumno, leer_asistencia=consultar_asistencia):
    return calcular(alumno, leer_asistencia(alumno))
```

## Errores y confusiones comunes

**La suite tarda minutos.** Cada prueba paga la dependencia lenta; crear una costura y sustituirla.

## Límites y cuándo no aplica

Una costura no mejora el diseño por sí sola: es un medio para fijar el comportamiento antes de refactorizar. Y no todos los lenguajes ofrecen las tres clases.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P35-C001](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c001-calidad-por-riesgo-y-proposito-de-las-pruebas/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Dependencia](../d/dependencia.md), [Frontera](../f/frontera.md), [Maestro dorado](../m/maestro-dorado.md), [Mutante equivalente](../m/mutante-equivalente.md), [No determinismo](../n/no-determinismo.md), [Prueba de caracterización](../p/prueba-de-caracterizacion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P35-C002 — Pruebas unitarias y diseño testable](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c002-pruebas-unitarias-y-diseno-testable/README.md) — [Parte 35](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/README.md), Estrategia y técnicas de prueba.
- [SE-P43-C003 — Pruebas de caracterización y seams](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c003-pruebas-de-caracterizacion-y-seams/README.md) — [Parte 43](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/README.md), Mantenimiento y modernización legacy.

**También se usa en** (11 clases más lo mencionan; las que más):

[SE-P10-C006](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c006-segmentacion-mercado-y-alternativas-existentes/README.md), [SE-P19-C011](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c011-taller-construir-un-flujo-web-resiliente/README.md), [SE-P43-C004](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c004-dependencias-obsoletas-y-riesgo-acumulado/README.md), [SE-P20-C001](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c001-responsabilidades-y-fronteras-del-backend/README.md), [SE-P43-C002](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c002-arqueologia-de-codigo-y-recuperacion-de-conocimiento/README.md), [SE-P20-C002](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c002-rest-y-semantica-de-recursos/README.md), [SE-P25-C007](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c007-refactorizacion-segura-apoyada-por-pruebas/README.md), [SE-P26-C001](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c001-criterios-para-usar-un-catalogo-de-patrones/README.md).

**Aparece en los casos de estudio:** [Knight Capital](../../../casos/fallo/knight-capital.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «seam».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Feathers, «Working Effectively with Legacy Code»](https://www.pearson.com/en-us/subject-catalog/p/working-effectively-with-legacy-code/P200000009466/9780131177055) — pruebas de caracterización y costuras; autoridad: libro de referencia (ISBN 9780131177055).
- [Jia y Harman, «An Analysis and Survey of the Development of Mutation Testing»](https://doi.org/10.1109/TSE.2010.62) — pruebas de mutación; autoridad: IEEE Transactions on Software Engineering, 2011.
- [Python: sys.settrace](https://docs.python.org/3/library/sys.html#sys.settrace) — medición de líneas ejecutadas; autoridad: documentación de Python.
- [Python: PYTHONHASHSEED](https://docs.python.org/3/using/cmdline.html#envvar-PYTHONHASHSEED) — origen del orden variable de los conjuntos; autoridad: documentación de Python.
- [Python: unittest.mock](https://docs.python.org/3/library/unittest.mock.html) — sustitución de dependencias en pruebas; autoridad: documentación de Python.

---

[↑ Glosario](../../README.md) · [← Costo por solución aceptada](./costo-por-solucion-aceptada.md) · [Cota →](./cota.md)
