# Filtro

[↑ Glosario](../../README.md) · [← Fijar por SHA](./fijar-por-sha.md) · [Filtro con estado →](./filtro-con-estado.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md)

## Definición

Paso que transforma, descarta o enriquece elementos de un flujo.

Definición de trabajo de [SE-P28-C003 — Pipes and filters y arquitecturas de flujo](../../../classes/part-28-estilos-arquitectonicos/se-p28-c003-pipes-and-filters-y-arquitecturas-de-flujo/README.md).

## Por qué importa

En [SE-P28-C003 — Pipes and filters y arquitecturas de flujo](../../../classes/part-28-estilos-arquitectonicos/se-p28-c003-pipes-and-filters-y-arquitecturas-de-flujo/README.md), el tema «Filtro y tubería» importa porque un contrato uniforme permite recombinar y probar cada paso por separado.

## Cómo funciona

Según [SE-P28-C003 — Pipes and filters y arquitecturas de flujo](../../../classes/part-28-estilos-arquitectonicos/se-p28-c003-pipes-and-filters-y-arquitecturas-de-flujo/README.md):

Un filtro recibe un flujo de elementos y emite otro. Si todos los filtros comparten esa forma, se conectan en cualquier orden que tenga sentido y cada uno se prueba con una lista pequeña. En el laboratorio, cada filtro es un generador de Python: `f_validate` deja pasar las filas válidas, `f_due` las que vencen en 72 horas o menos, `f_enrich` añade una etiqueta y `f_format` produce el texto del aviso. La cadena completa es la composición `f_format(f_enrich(f_due(f_validate(filas))))`. El contrato uniforme es la propiedad que el estilo compra: reuso y sustitución de pasos sin editar los vecinos.

Según [SE-P28-C003 — Pipes and filters y arquitecturas de flujo](../../../classes/part-28-estilos-arquitectonicos/se-p28-c003-pipes-and-filters-y-arquitecturas-de-flujo/README.md):

El equipo de *Avisos* migra el volcado nocturno a una cadena de filtros. Al ponerla en producción descubre dos cosas. La primera: el paso de ordenar los avisos por urgencia, que alguien añadió al final «para que salgan ordenados», retiene todo el lote y es el único que escala con el volumen. Tras discutirlo se decide ordenar solo dentro de cada curso (un filtro con estado, pero de tamaño acotado por el número de entregas de un curso) y entregar el orden global como una consulta aparte. La segunda: una fila con un código de curso nulo detenía la cadena entera a las tres de la mañana.

## Ejemplo

Ejemplo de [SE-P28-C003 — Pipes and filters y arquitecturas de flujo](../../../classes/part-28-estilos-arquitectonicos/se-p28-c003-pipes-and-filters-y-arquitecturas-de-flujo/README.md) (sección «Ejemplo mínimo»):

Dos filtros y un consumidor, con el número de llamadas contado:

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Si todos los filtros comparten esa forma, se conectan en cualquier orden que tenga sentido y cada uno se prueba con una lista pequeña. ([SE-P28-C003](../../../classes/part-28-estilos-arquitectonicos/se-p28-c003-pipes-and-filters-y-arquitecturas-de-flujo/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P28-C001](../../../classes/part-28-estilos-arquitectonicos/se-p28-c001-estilos-como-respuestas-a-fuerzas-de-calidad/README.md), [SE-P28-C002](../../../classes/part-28-estilos-arquitectonicos/se-p28-c002-microkernel-y-arquitecturas-de-plugins/README.md), [SE-P36-C004](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c004-latencia-throughput-saturacion-y-capacidad/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Flujo](./flujo.md), [Cola de rechazos](../c/cola-de-rechazos.md), [Contrapresión](../c/contrapresion.md), [Filtro con estado](./filtro-con-estado.md), [Selectividad](../s/selectividad.md), [Tubería](../t/tuberia.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P28-C003 — Pipes and filters y arquitecturas de flujo](../../../classes/part-28-estilos-arquitectonicos/se-p28-c003-pipes-and-filters-y-arquitecturas-de-flujo/README.md) — [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md), Estilos arquitectónicos.

**También se usa en** (74 clases más lo mencionan; las que más):

[SE-P47-C010](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c010-seguridad-agentic-prompt-injection-y-auditoria/README.md), [SE-P20-C012](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md), [SE-P19-C010](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c010-seo-metadatos-y-descubribilidad/README.md), [SE-P17-C010](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c010-documentacion-para-humanos-maquinas-y-llm/README.md), [SE-P22-C003](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c003-restricciones-de-memoria-energia-y-computo/README.md), [SE-P28-C006](../../../classes/part-28-estilos-arquitectonicos/se-p28-c006-multi-tenancy-y-aislamiento/README.md), [SE-P38-C011](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-taller-explotar-y-reparar-un-control-aparente/README.md), [SE-P24-C005](../../../classes/part-24-software-especializado-y-dominios/se-p24-c005-graficos-audio-xr-y-experiencias-inmersivas/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md), [Instagram](../../../casos/exito/instagram.md), [CrowdStrike](../../../casos/fallo/crowdstrike.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Fijar por SHA](./fijar-por-sha.md) · [Filtro con estado →](./filtro-con-estado.md)
