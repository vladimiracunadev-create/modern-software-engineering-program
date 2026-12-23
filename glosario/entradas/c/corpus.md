# Corpus

[↑ Glosario](../../README.md) · [← Copyright y licencia](./copyright-y-licencia.md) · [Corrección hacia delante →](./correccion-hacia-delante.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** desarrollada · **Familia:** F — Calidad, seguridad y entrega · **Primera aparición:** [Parte 35](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/README.md)

## Definición

En pruebas con *fuzzing*, el **corpus** es el conjunto de entradas que un fuzzer conserva y muta ([SE-P35-C006](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md)). (En recuperación de información, «corpus» designa el conjunto de documentos indexados; aquí es el de las pruebas.)

## Por qué importa

El corpus es la memoria del fuzzer: cada entrada que descubre nuevo comportamiento se conserva y se muta, de modo que la búsqueda avanza en vez de empezar de cero.

## Cómo funciona

Un fuzzer genera variantes de las entradas del corpus y conserva las que alcanzan código nuevo o provocan fallos. Su trabajo termina en una entrada que falla; lo útil después es **reducirla**, entender la causa y fijarla como prueba. [SE-P35-C006](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md) insiste en que una entrada hallada y no convertida en prueba reaparece la próxima vez que alguien cambie el código: la entrada mínima se guarda como caso de regresión, el defecto se corrige y el fuzzer sigue con la entrada original en su corpus.

## Ejemplo

Un analizador de archivos recibe un corpus inicial de unos pocos archivos válidos; tras horas, el fuzzer encuentra una entrada que cuelga el analizador; se reduce a 12 bytes, se añade como prueba y se corrige.

## Errores y confusiones comunes

Descartar el corpus entre ejecuciones; no convertir los hallazgos en pruebas de regresión.

## Límites y cuándo no aplica

Un corpus pobre limita lo que se explora; el *fuzzing* encuentra fallos, no demuestra su ausencia.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P35-C002](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c002-pruebas-unitarias-y-diseno-testable/README.md), [SE-P35-C005](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c005-pruebas-basadas-en-propiedades-y-modelos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Conjunto](./conjunto.md), [Defectos introducidos](../d/defectos-introducidos.md), [Fuzzing](../f/fuzzing.md), [Mutante equivalente](../m/mutante-equivalente.md), [Puntuación de mutación](../p/puntuacion-de-mutacion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P35-C006 — Mutación, fuzzing y generación de casos](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md) — [Parte 35](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/README.md), Estrategia y técnicas de prueba.

**También se usa en** (17 clases más lo mencionan; las que más):

[SE-P49-C006](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c006-embeddings-recuperacion-y-agentic-rag/README.md), [SE-P19-C005](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c005-formularios-validacion-y-experiencia-de-error/README.md), [SE-P46-C010](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c010-privacidad-propiedad-intelectual-y-codigo-inseguro/README.md), [SE-P26-C012](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c012-proyecto-catalogo-de-patrones-de-un-sistema-real/README.md), [SE-P17-C008](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c008-docs-as-code-revision-y-publicacion/README.md), [SE-P17-C009](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c009-busqueda-glosarios-y-arquitectura-de-conocimiento/README.md), [SE-P06-C012](../../../classes/part-06-paradigmas-de-programacion/se-p06-c012-proyecto-comparacion-semantica-con-pruebas-comunes/README.md), [SE-P45-C006](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c006-ddd-como-lenguaje-ubicuo-y-contexto-para-agentes/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [DeMillo, Lipton y Sayward, «Hints on test data selection»](https://doi.org/10.1109/C-M.1978.218136) — origen del análisis de mutantes; autoridad: artículo original de 1978.
- [Jia y Harman, «An analysis and survey of the development of mutation testing»](https://doi.org/10.1109/TSE.2010.62) — panorama de la prueba de mutación; autoridad: artículo revisado de IEEE TSE.
- [Petrović e Ivanković, «State of Mutation Testing at Google»](https://research.google/pubs/state-of-mutation-testing-at-google/) — mutación a gran escala; autoridad: Google Research.
- [Inozemtseva y Holmes, «Coverage is not strongly correlated with test suite effectiveness»](https://doi.org/10.1145/2568225.2568271) — cobertura y eficacia; autoridad: artículo revisado de ICSE 2014.
- [Miller et al., «An empirical study of the reliability of UNIX utilities»](https://doi.org/10.1145/96267.96279) — origen del fuzzing; autoridad: artículo original de Communications of the ACM.

---

[↑ Glosario](../../README.md) · [← Copyright y licencia](./copyright-y-licencia.md) · [Corrección hacia delante →](./correccion-hacia-delante.md)
