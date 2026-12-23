# Fallo inyectado

[↑ Glosario](../../README.md) · [← Fallo espurio](./fallo-espurio.md) · [Fallo latente →](./fallo-latente.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 48](../../../classes/part-48-harness-y-agentic-engineering/README.md)

## Definición

Cambio deliberado de una pieza del harness para producir un fallo conocido.

Definición de trabajo de [SE-P48-C011 — Taller: diagnosticar el fallo de un harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c011-taller-diagnosticar-el-fallo-de-un-harness/README.md).

## Por qué importa

La clase donde se define, [SE-P48-C011 — Taller: diagnosticar el fallo de un harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c011-taller-diagnosticar-el-fallo-de-un-harness/README.md), existe con este propósito: el taller existe para que practiques el diagnóstico que `SE-P48-C001` prometió: pasar de «el agente falló» a «esta pieza del harness falló, por esta razón, y este cambio lo arregla».

## Cómo funciona

[SE-P48-C011 — Taller: diagnosticar el fallo de un harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c011-taller-diagnosticar-el-fallo-de-un-harness/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: consulta la clase para el mecanismo completo.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P48-C011 — Taller: diagnosticar el fallo de un harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c011-taller-diagnosticar-el-fallo-de-un-harness/README.md):

*Escenario ilustrativo: las cifras y los resultados que aparecen en este ejemplo son supuestos de la narración, no mediciones.*

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P48-C011 — Taller: diagnosticar el fallo de un harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c011-taller-diagnosticar-el-fallo-de-un-harness/README.md)) son: Se inyectaron seis fallos del autor en un harness mínimo con política guionizada y se diagnosticaron 30 ejecuciones, en Windows 11 con CPython 3.12.9. El 30 de 30 es un resultado sobre un conjunto cerrado, conocido por quien escribió el diagnosticador. No se diagnosticó ningún fallo real ni se midió el diagnóstico de una persona. El siguiente paso, `SE-P48-C012`, construye el harness mínimo gobernado y lo evalúa contra escenarios adversos.

## Relación con otros conceptos

- **Prerrequisito:** [Harness](../h/harness.md).
- **Ver también:** [Hipótesis refutable](../h/hipotesis-refutable.md), [Matriz de confusión](../m/matriz-de-confusion.md), [Patrón de traza](../p/patron-de-traza.md), [Regresión](../r/regresion.md), [Tarea de regresión](../t/tarea-de-regresion.md), [Traza enriquecida](../t/traza-enriquecida.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P48-C011 — Taller: diagnosticar el fallo de un harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c011-taller-diagnosticar-el-fallo-de-un-harness/README.md) — [Parte 48](../../../classes/part-48-harness-y-agentic-engineering/README.md), Harness y agentic engineering.

**También se usa en** (16 clases más lo mencionan; las que más):

[SE-P32-C010](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c010-caos-controlado-y-pruebas-de-distribucion/README.md), [SE-P34-C003](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c003-alta-aprovisionamiento-y-configuracion-por-cliente/README.md), [SE-P36-C011](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c011-taller-someter-un-sistema-a-presion-controlada/README.md), [SE-P18-C011](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c011-taller-endurecer-una-automatizacion-fragil/README.md), [SE-P24-C006](../../../classes/part-24-software-especializado-y-dominios/se-p24-c006-fintech-contabilidad-e-invariantes-monetarias/README.md), [SE-P24-C012](../../../classes/part-24-software-especializado-y-dominios/se-p24-c012-proyecto-diseno-profundo-de-un-dominio-elegido/README.md), [SE-P31-C004](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c004-entrega-orden-duplicacion-y-semanticas/README.md), [SE-P32-C014](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Fallo espurio](./fallo-espurio.md) · [Fallo latente →](./fallo-latente.md)
