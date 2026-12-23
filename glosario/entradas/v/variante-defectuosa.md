# Variante defectuosa

[↑ Glosario](../../README.md) · [← Variante](./variante.md) · [Vary →](./vary.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 47](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/README.md)

## Definición

Una **variante defectuosa** es una copia del código (o de un programa, de un manifiesto o de un producto) con un cambio pequeño introducido a propósito, cuyo objetivo es comprobar si las pruebas lo detectan. Es el término que el programa usa para lo que la bibliografía llama **mutante** (*mutant*): [SE-P35-C002](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c002-pruebas-unitarias-y-diseno-testable/README.md) la define como una copia con un cambio mecánico pequeño, «muerta» si alguna prueba falla y «superviviente» si todas pasan; [SE-P45-C001](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c001-mapa-de-metodologias-que-decide-cada-una-y-como-elegir/README.md) usa «muere» y «sobrevive» respecto de los oráculos; [SE-P35-C006](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md) la presenta junto con la mutación y el *fuzzing*. Quince clases la definen con variantes de redacción, siempre con el mismo núcleo: un defecto plantado para medir la capacidad de detección.

## Por qué importa

Una prueba que nunca ha fallado no demuestra que pueda fallar. La variante defectuosa responde a esa pregunta: si se rompe el código a propósito y todas las pruebas siguen pasando, la prueba no protege lo que parecía proteger. [SE-P47-C012](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c012-proyecto-final-producto-operable-construido-desde-spec/README.md) lo formula como comprobar que una prueba puede fallar. La alternativa habitual, la cobertura de líneas, responde otra pregunta: no «¿se ejecutó esta línea?», sino «si esta línea cambia, ¿falla algo?» ([SE-P35-C006](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md)).

## Cómo funciona

El mecanismo, según [SE-P35-C006](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md), se apoya en un **operador de mutación**: una regla de cambio mecánico, como sustituir `<` por `<=`, `and` por `or`, sumar uno a una constante o negar una condición. Aplicado en cada lugar posible, produce una población de variantes, cada una un error plausible en pequeño. Se ejecuta la suite sobre cada una:

- Si alguna prueba falla, la variante **muere** (la suite la detectó).
- Si todas pasan, la variante **sobrevive**, y hay que clasificarla: caso faltante, aserción débil o variante **equivalente** (un cambio que no altera ninguna salida y que ninguna prueba puede matar), con la razón escrita ([SE-P35-C006](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md)).

La **puntuación de mutación** es la fracción de variantes no equivalentes que alguna prueba mata. Se apoya en dos hipótesis con apoyo empírico parcial, no leyes: que los defectos reales son combinaciones de errores pequeños y que una batería que detecta los simples detecta la mayoría de los complejos.

## Ejemplo

En [SE-P35-C006](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md), un módulo de 21 líneas se muta con seis operadores y produce 18 variantes, ninguna equivalente. Se ejecutan cuatro baterías de pruebas. Pasar de la batería A a la B suma 22 puntos de cobertura y no mata ninguna variante más: los casos nuevos ejecutan líneas sin probar los límites. La batería D no tiene ninguna aserción, ejecuta dos tercios de las líneas y mata 6 variantes, todas porque el cambio provoca una excepción: es un detector de caídas, no de comportamientos erróneos. La C llega a 17 de 18 y su único superviviente cambia el redondeo de uno a dos decimales, porque ningún promedio probado tiene segundo decimal. Son datos de un módulo pequeño elegido por la clase.

## Errores y confusiones comunes

- **La cobertura sube y los mutantes muertos no.** Se añadieron casos que ejecutan líneas sin afirmar fronteras; corrección ([SE-P35-C006](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md)): medir la puntuación de mutación al añadir casos.
- **Un superviviente que nadie explica.** No se clasifica; hay que decidir si falta un caso, la aserción es débil o es equivalente.
- **Usar la puntuación como probabilidad de detectar defectos reales.** No lo es: es una comparación entre baterías sobre el mismo conjunto de variantes ([SE-P35-C006](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md)).

## Límites y cuándo no aplica

La puntuación solo compara baterías sobre el mismo conjunto de variantes: no mide la calidad del producto ni la probabilidad de detectar defectos reales ([SE-P35-C006](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md)). Las variantes equivalentes no se pueden matar con ninguna prueba y por eso se excluyen de la puntuación, lo que obliga a clasificar cada superviviente con una razón escrita. Y como el programa usa nombres cercanos (mutante, mutación, variante defectuosa), conviene leerlos como el mismo mecanismo con énfasis distinto: el de la técnica, el del procedimiento y el del objeto.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P47-C002](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c002-constitucion-specify-clarify-plan-y-tasks/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Defectos introducidos](../d/defectos-introducidos.md), [Defecto sembrado](../d/defecto-sembrado.md), [Defecto](../d/defecto.md), [Producto](../p/producto.md), [Cobertura del verificador](../c/cobertura-del-verificador.md), [Condición de parada](../c/condicion-de-parada.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P47-C003 — Implementación, análisis y convergencia contra SPEC](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c003-implementacion-analisis-y-convergencia-contra-spec/README.md) — [Parte 47](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/README.md), SPEC, agentes y ciclo de vida agentic.
- [SE-P47-C012 — Proyecto final: producto operable construido desde SPEC](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c012-proyecto-final-producto-operable-construido-desde-spec/README.md) — [Parte 47](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/README.md), SPEC, agentes y ciclo de vida agentic.
- [SE-P50-C012 — Proyecto: sistema de ML operable con evidencia](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c012-proyecto-sistema-de-ml-operable-con-evidencia/README.md) — [Parte 50](../../../classes/part-50-machine-learning-en-produccion-y-mlops/README.md), Machine learning en producción y MLOps.
- [SE-P51-C012 — Proyecto: dossier de arquitectura empresarial trazable](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c012-proyecto-dossier-de-arquitectura-empresarial-trazable/README.md) — [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md), Arquitectura empresarial y de soluciones.

**También se usa en** (6 clases más lo mencionan; las que más):

[SE-P13-C002](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c002-specification-by-example-y-bdd/README.md), [SE-P13-C003](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c003-contratos-invariantes-y-diseno-por-contrato/README.md), [SE-P13-C011](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c011-taller-convertir-intencion-en-contrato-comprobable/README.md), [SE-P30-C005](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c005-calidad-y-observabilidad-de-datos/README.md), [SE-P04-C006](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c006-algoritmos-correccion-y-terminacion/README.md), [SE-P18-C003](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c003-configuracion-flags-archivos-y-precedencia/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «mutante», «Variantes defectuosas».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Jia y Harman](https://doi.org/10.1109/TSE.2010.62) — prueba de mutación; autoridad: IEEE Transactions on Software Engineering.
- [Google SRE: objetivos de nivel de servicio](https://sre.google/sre-book/service-level-objectives/) — indicadores y objetivos; autoridad: libro de Google SRE.
- [Spec Kit — referencia del proceso agentic](https://github.github.io/spec-kit/reference/agentic-sdd.html) — implementar por fases y converger solo añadiendo tareas; autoridad: GitHub y mantenedores de la comunidad.
- [Anthropic: «Building effective agents»](https://www.anthropic.com/engineering/building-effective-agents) — verdad del entorno y condiciones de parada en bucles de agente; autoridad: Anthropic, artículo de ingeniería.
- [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) — medir y gestionar el riesgo de sistemas de IA; autoridad: NIST.

---

[↑ Glosario](../../README.md) · [← Variante](./variante.md) · [Vary →](./vary.md)
