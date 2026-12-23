# Candidato

[↑ Glosario](../../README.md) · [← Candidata](./candidata.md) · [Candidato descartado →](./candidato-descartado.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** desarrollada · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 49](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/README.md)

## Definición

En la evaluación de sistemas con modelos, un **candidato** es una configuración del sistema que se somete a la puerta ([SE-P49-C012](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c012-proyecto-sistema-con-llm-evaluado-y-operable/README.md)).

## Por qué importa

Elegir entre configuraciones (un workflow, un agente, un híbrido) exige medir cada una con los mismos criterios y decidir con una puerta fijada antes de medir.

## Cómo funciona

Cada candidato se mide en varias columnas con su método: la **calidad** con el conjunto de casos de [SE-P49-C009](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c009-evals-y-llmops-de-sistemas-con-llm/README.md) (pareada, con repeticiones y puerta estadística); los **tokens** y la **latencia p95** con los modelos de costo y de cadena de llamadas de [SE-P49-C001](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c001-workflows-frente-a-agentes-cuando-no-usar-un-agente/README.md) y [SE-P49-C010](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c010-costo-latencia-y-seguridad-en-sistemas-con-llm/README.md); y una prueba de seguridad. En el experimento, los candidatos van de 85,0 % de calidad (workflow solo) a 99,0 % (híbrido), con 774 tokens el workflow, 1 862 el agente y 1 421 el híbrido.

## Ejemplo

[SE-P49-C012](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c012-proyecto-sistema-con-llm-evaluado-y-operable/README.md): el equipo de *Avisos* entrega un dossier a una comisión; la primera página es la puerta con umbrales, firmada antes de medir; luego cuatro candidatos medidos con 400 casos y tres repeticiones; el híbrido gobernado pasa las cinco columnas con calidad 98,1 % (intervalo 96,9 % a 99,0 %).

## Errores y confusiones comunes

Fijar umbrales después de ver los resultados; comparar candidatos en conjuntos distintos.

## Límites y cuándo no aplica

Los números son de un experimento sintético; el dossier debe declarar lo que no se midió y la condición de revisión.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P45-C009](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c009-edd-evaluaciones-como-especificacion-y-puerta-de-release/README.md), [SE-P45-C012](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c012-proyecto-politica-metodologica-de-equipo-con-evidencia/README.md), [SE-P49-C001](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c001-workflows-frente-a-agentes-cuando-no-usar-un-agente/README.md), [SE-P49-C011](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c011-taller-elegir-y-degradar-un-patron-agentico/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Puerta](../p/puerta.md), [Condición de revisión](./condicion-de-revision.md), [Documento de límites](../d/documento-de-limites.md), [Durabilidad](../d/durabilidad.md), [Gobierno](../g/gobierno.md), [Puerta de entrada a producción](../p/puerta-de-entrada-a-produccion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P49-C012 — Proyecto: sistema con LLM evaluado y operable](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c012-proyecto-sistema-con-llm-evaluado-y-operable/README.md) — [Parte 49](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/README.md), Patrones agénticos y sistemas con LLM.

**También se usa en** (62 clases más lo mencionan; las que más):

[SE-P50-C007](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c007-despliegue-seguro-de-modelos-shadow-canary-y-rollback/README.md), [SE-P23-C011](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c011-taller-elegir-y-aislar-un-runtime-para-una-carga-no-confiable/README.md), [SE-P28-C011](../../../classes/part-28-estilos-arquitectonicos/se-p28-c011-taller-seleccionar-un-estilo-con-escenarios-de-calidad/README.md), [SE-P38-C002](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c002-identidad-autenticacion-y-sesiones/README.md), [SE-P24-C009](../../../classes/part-24-software-especializado-y-dominios/se-p24-c009-sistemas-geoespaciales-y-temporales/README.md), [SE-P26-C012](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c012-proyecto-catalogo-de-patrones-de-un-sistema-real/README.md), [SE-P50-C003](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c003-experimentos-y-entrenamiento-reproducible/README.md), [SE-P27-C001](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c001-drivers-restricciones-y-atributos-de-arquitectura/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Candidata](./candidata.md) · [Candidato descartado →](./candidato-descartado.md)
