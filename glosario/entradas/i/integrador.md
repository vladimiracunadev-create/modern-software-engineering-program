# Integrador

[↑ Glosario](../../README.md) · [← Integración frecuente](./integracion-frecuente.md) · [Integridad referencial →](./integridad-referencial.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 48](../../../classes/part-48-harness-y-agentic-engineering/README.md)

## Definición

Quien fusiona las ramas y ejecuta la verificación.

Definición de trabajo de [SE-P48-C008 — Multiagente y coordinación dentro del harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c008-multiagente-y-coordinacion-dentro-del-harness/README.md).

## Por qué importa

En [SE-P48-C008 — Multiagente y coordinación dentro del harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c008-multiagente-y-coordinacion-dentro-del-harness/README.md), el tema «Integrador único» importa porque alguien decide el orden y resuelve los conflictos.

## Cómo funciona

Según [SE-P48-C008 — Multiagente y coordinación dentro del harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c008-multiagente-y-coordinacion-dentro-del-harness/README.md):

La fusión se hace de uno en uno por un integrador (una persona o un agente designado) con una regla fija: fusionar una rama, ejecutar el menú completo, y solo si pasa fusionar la siguiente. Si falla, se sabe qué rama lo rompió y el trabajo vuelve al coordinador con la traza. El integrador es también quien resuelve los conflictos, o quien decide devolver la rama a su autor: tener varios resolviendo conflictos con criterios distintos reproduce el problema original.

Según [SE-P48-C008 — Multiagente y coordinación dentro del harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c008-multiagente-y-coordinacion-dentro-del-harness/README.md):

El equipo prueba tres agentes en un refactor de módulos: uno sobre el paquete de fechas, otro sobre el de reportes y otro sobre las pruebas de integración. Define la propiedad por carpeta y un integrador. En la primera semana ocurren dos hechos. Dos veces un agente necesita un cambio en una carpeta ajena y lo pide al coordinador, que lo reparte; el costo es una espera. Una vez, la fusión de las carpetas de fechas y de reportes pasa limpia y el menú falla porque reportes usaba una función con una firma cambiada. El equipo mide que el trabajo tardó un poco menos que con un solo agente y que dedicó más tiempo a coordinar que a escribir.

## Ejemplo

Ejemplo de [SE-P48-C008 — Multiagente y coordinación dentro del harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c008-multiagente-y-coordinacion-dentro-del-harness/README.md) (sección «Ejemplo profesional»):

El equipo prueba tres agentes en un refactor de módulos: uno sobre el paquete de fechas, otro sobre el de reportes y otro sobre las pruebas de integración. Define la propiedad por carpeta y un integrador. En la primera semana ocurren dos hechos. Dos veces un agente necesita un cambio en una carpeta ajena y lo pide al coordinador, que lo reparte; el costo es una espera. Una vez, la fusión de las carpetas de fechas y de reportes pasa limpia y el menú falla porque reportes usaba una función con una firma cambiada.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- La fusión se hace de uno en uno por un integrador (una persona o un agente designado) con una regla fija: fusionar una rama, ejecutar el menú completo, y solo si pasa fusionar la siguiente. ([SE-P48-C008](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c008-multiagente-y-coordinacion-dentro-del-harness/README.md))

## Relación con otros conceptos

- **Prerrequisito:** [Verificación](../v/verificacion.md).
- **Ver también:** [Árbol de trabajo](../a/arbol-de-trabajo.md), [Canal de coordinación](../c/canal-de-coordinacion.md), [Conflicto semántico](../c/conflicto-semantico.md), [Conflicto textual](../c/conflicto-textual.md), [Propiedad de archivos](../p/propiedad-de-archivos.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P48-C008 — Multiagente y coordinación dentro del harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c008-multiagente-y-coordinacion-dentro-del-harness/README.md) — [Parte 48](../../../classes/part-48-harness-y-agentic-engineering/README.md), Harness y agentic engineering.

**También se usa en** (15 clases más lo mencionan; las que más):

[SE-P37-C004](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c004-aviacion-do-178c-do-254-y-arp4754/README.md), [SE-P10-C011](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c011-taller-convertir-una-peticion-en-un-problema-investigable/README.md), [SE-P10-C012](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c012-proyecto-product-brief-respaldado-por-evidencia/README.md), [SE-P20-C005](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c005-autenticacion-autorizacion-y-contexto/README.md), [SE-P20-C009](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c009-caching-rate-limiting-y-proteccion/README.md), [SE-P20-C011](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-taller-reparar-una-api-insegura-e-inconsistente/README.md), [SE-P24-C004](../../../classes/part-24-software-especializado-y-dominios/se-p24-c004-videojuegos-loops-entidades-y-simulacion/README.md), [SE-P28-C012](../../../classes/part-28-estilos-arquitectonicos/se-p28-c012-proyecto-decision-arquitectonica-defendida-con-adr/README.md).

**Aparece en los casos de estudio:** [HealthCare.gov](../../../casos/fallo/healthcare-gov.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Integración frecuente](./integracion-frecuente.md) · [Integridad referencial →](./integridad-referencial.md)
