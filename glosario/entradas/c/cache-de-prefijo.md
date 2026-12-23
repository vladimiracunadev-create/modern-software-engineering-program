# Caché de prefijo

[↑ Glosario](../../README.md) · [← CAC (costo de adquisición de cliente)](./cac-costo-de-adquisicion-de-cliente.md) · [Cache hit/miss →](./cache-hit-miss.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 49](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/README.md)

## Definición

Reutilización del procesamiento de un prefijo estable del prompt entre llamadas.

Definición de trabajo de [SE-P49-C010 — Costo, latencia y seguridad en sistemas con LLM](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c010-costo-latencia-y-seguridad-en-sistemas-con-llm/README.md).

## Por qué importa

En [SE-P49-C010 — Costo, latencia y seguridad en sistemas con LLM](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c010-costo-latencia-y-seguridad-en-sistemas-con-llm/README.md), el tema «Caché de prefijo» importa porque ahorra con prefijos estables y bucles largos, y cuesta de más al escribir.

## Cómo funciona

[SE-P49-C010 — Costo, latencia y seguridad en sistemas con LLM](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c010-costo-latencia-y-seguridad-en-sistemas-con-llm/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: consulta la clase para el mecanismo completo.

## Ejemplo

Caso medido en la sección «Caché de prefijo: cuándo ahorra y cuándo no» de [SE-P49-C010 — Costo, latencia y seguridad en sistemas con LLM](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c010-costo-latencia-y-seguridad-en-sistemas-con-llm/README.md):

Algunos proveedores permiten **reutilizar el procesamiento de un prefijo estable** del prompt entre llamadas: leerlo de la caché cuesta una fracción del precio normal y escribirlo cuesta algo más. La documentación de Anthropic describe el mecanismo y sus proporciones; las de la clase (lectura 0,1, escritura 1,25) son supuestos para ilustrar. El resultado del modelo: con **un** paso la caché **cuesta de más** (4 500 frente a 3 750, un 20 % adicional por escribir sin reutilizar); con tres pasos ahorra el 40 %, con cinco el 54 % y con diez el 66 %.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P49-C010 — Costo, latencia y seguridad en sistemas con LLM](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c010-costo-latencia-y-seguridad-en-sistemas-con-llm/README.md)) son: Las unidades de costo son supuestos y no precios; la latencia es una distribución sintética; las probabilidades de obediencia, de éxito del atacante y de fatiga humana son supuestos del autor; no se atacó ningún modelo real ni se midió ningún proveedor. El siguiente paso, `SE-P49-C011`, es un taller: elegir un patrón agéntico para tareas distintas y degradarlo con un interruptor cuando el proveedor falla.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P49-C009](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c009-evals-y-llmops-de-sistemas-con-llm/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Prefijo](../p/prefijo.md), [Cola larga](./cola-larga.md), [Inyección de prompt](../i/inyeccion-de-prompt.md), [Percentil 95](../p/percentil-95.md), [Presupuesto](../p/presupuesto.md), [Regla de las tres condiciones](../r/regla-de-las-tres-condiciones.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P49-C010 — Costo, latencia y seguridad en sistemas con LLM](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c010-costo-latencia-y-seguridad-en-sistemas-con-llm/README.md) — [Parte 49](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/README.md), Patrones agénticos y sistemas con LLM.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P49-C001](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c001-workflows-frente-a-agentes-cuando-no-usar-un-agente/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← CAC (costo de adquisición de cliente)](./cac-costo-de-adquisicion-de-cliente.md) · [Cache hit/miss →](./cache-hit-miss.md)
