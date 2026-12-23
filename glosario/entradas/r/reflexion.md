# Reflexión

[↑ Glosario](../../README.md) · [← Referencia independiente](./referencia-independiente.md) · [Reflog →](./reflog.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** desarrollada · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 49](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/README.md)

## Definición

La **reflexión** (Shinn et al.) es un texto de retroalimentación sobre un intento fallido que se usa en el siguiente ([SE-P49-C004](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c004-react-plan-and-execute-y-reflexion/README.md)).

## Por qué importa

Es una forma de que un agente aprenda dentro de una tarea sin reentrenar. Pero solo ayuda si hay una señal de fallo externa; sin ella, el modelo evalúa su propio resultado con los mismos sesgos con que lo produjo.

## Cómo funciona

El resultado de un intento fallido se convierte en un texto («falló porque el estudiante 3 no tenía contacto; comprueba el contacto antes de enviar») que se añade al contexto del siguiente intento. Cuesta al menos dos llamadas más (reflexionar y volver a planificar) y solo ayuda si hay una **señal de fallo externa**: un código de error, un verificador, una prueba. Con un verificador, la reflexión recibe una falla concreta y puede mejorar.

## Ejemplo

Un agente de envíos recibe de la herramienta el error «contacto vacío» para un estudiante; la reflexión añade esa regla al siguiente intento.

## Errores y confusiones comunes

Pedir reflexión sin verificador externo: sirve poco, porque el modelo valida su propio resultado con sus sesgos.

## Límites y cuándo no aplica

El costo extra de llamadas debe justificarse por la mejora medida; combinar con condiciones de parada para no reflexionar indefinidamente.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P49-C001](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c001-workflows-frente-a-agentes-cuando-no-usar-un-agente/README.md), [SE-P49-C003](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c003-orquestador-trabajadores-y-evaluador-optimizador/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Retroalimentación](./retroalimentacion.md), [Sobre](../s/sobre.md), [Plan-and-execute](../p/plan-and-execute.md), [ReAct](./react.md), [Replanificación](./replanificacion.md), [Señal de fallo](../s/senal-de-fallo.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P49-C004 — ReAct, plan-and-execute y reflexión](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c004-react-plan-and-execute-y-reflexion/README.md) — [Parte 49](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/README.md), Patrones agénticos y sistemas con LLM.

**También se usa en** (11 clases más lo mencionan; las que más):

[SE-P09-C008](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c008-generacion-de-codigo-y-metaprogramacion/README.md), [SE-P49-C003](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c003-orquestador-trabajadores-y-evaluador-optimizador/README.md), [SE-P01-C008](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c008-compilacion-interpretacion-bytecode-y-jit/README.md), [SE-P08-C004](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c004-compiladores-linters-formatters-y-analisis-estatico/README.md), [SE-P09-C002](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c002-semver-compatibilidad-y-contratos-publicos/README.md), [SE-P15-C010](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c010-retrospectivas-y-mejora-del-sistema-de-trabajo/README.md), [SE-P28-C012](../../../classes/part-28-estilos-arquitectonicos/se-p28-c012-proyecto-decision-arquitectonica-defendida-con-adr/README.md), [SE-P43-C002](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c002-arqueologia-de-codigo-y-recuperacion-de-conocimiento/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Referencia independiente](./referencia-independiente.md) · [Reflog →](./reflog.md)
