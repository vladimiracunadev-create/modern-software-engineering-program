# Requisito

[↑ Glosario](../../README.md) · [← Requirements Engineer / Business Systems Analyst](./requirements-engineer-business-systems-analyst.md) · [Requisito comprobable →](./requisito-comprobable.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md)

## Definición

Necesidad que la arquitectura debe satisfacer.

Definición de trabajo de [SE-624 — Proyecto: dossier de arquitectura empresarial trazable](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-624-proyecto-dossier-de-arquitectura-empresarial-trazable/README.md).

## Por qué importa

La clase donde se define, [SE-624 — Proyecto: dossier de arquitectura empresarial trazable](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-624-proyecto-dossier-de-arquitectura-empresarial-trazable/README.md), existe con este propósito: el proyecto existe para que entregues una arquitectura que se pueda auditar: un **dossier** corto, en que cada capacidad, requisito, decisión, brecha, paquete de trabajo y riesgo se conecta con los demás, y un programa que comprueba esas conexiones.

## Cómo funciona

Según [SE-624 — Proyecto: dossier de arquitectura empresarial trazable](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-624-proyecto-dossier-de-arquitectura-empresarial-trazable/README.md):

Un dossier mínimo tiene: **capacidades** dentro del alcance (3 en el caso), **requisitos** (4), **ADR** (2), **brechas** (3), **paquetes de trabajo** de la hoja de ruta (3) y **riesgos** con su control (2). Suman 17 elementos. El verificador comprueba 11 de ellos por trazabilidad (requisitos, ADR, paquetes y riesgos).

## Ejemplo

Ejemplo de [SE-624 — Proyecto: dossier de arquitectura empresarial trazable](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-624-proyecto-dossier-de-arquitectura-empresarial-trazable/README.md) (sección «Caso conductor»):

Valle Claro entregó a la contraloría un dossier de 11 páginas y la salida del verificador con cero hallazgos. La contraloría eligió al azar el riesgo de datos personales y siguió la cadena hasta el requisito en dos minutos. Pidió además ver la variante defectuosa para convencerse de que el verificador detecta errores; el hecho de que la entregaran fue la parte más persuasiva.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Para probar el verificador se construye una variante con seis violaciones sembradas: un requisito (R5) que apunta a una capacidad fuera de alcance (C09), un ADR (ADR-03) que cita un requisito inexistente y tiene una sola alternativa, un paquete (P4) cuya brecha no existe, una brecha (G4) sin paquete y un riesgo (Datos personales) sin control. ([SE-624](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-624-proyecto-dossier-de-arquitectura-empresarial-trazable/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-613](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-613-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md), [SE-620](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-620-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md), [SE-621](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-621-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md), [SE-623](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-623-taller-evaluar-una-institucion-de-punta-a-punta/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Arquitectura](../a/arquitectura.md), [Necesidades](../n/necesidades.md), [Control](../c/control.md), [Dossier de arquitectura](../d/dossier-de-arquitectura.md), [Paquete de trabajo](../p/paquete-de-trabajo.md), [Trazabilidad](../t/trazabilidad.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-624 — Proyecto: dossier de arquitectura empresarial trazable](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-624-proyecto-dossier-de-arquitectura-empresarial-trazable/README.md) — [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md), Arquitectura empresarial y de soluciones.

**También se usa en** (185 clases más lo mencionan; las que más):

[SE-576](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-576-proyecto-final-producto-operable-construido-desde-spec/README.md), [SE-151](../../../classes/part-12-ingenieria-de-requisitos/se-151-trazabilidad-desde-necesidad-hasta-evidencia/README.md), [SE-448](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-448-aviacion-do-178c-do-254-y-arp4754/README.md), [SE-565](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-565-de-la-intencion-a-la-especificacion-durable/README.md), [SE-145](../../../classes/part-12-ingenieria-de-requisitos/se-145-elicitacion-analisis-especificacion-y-validacion/README.md), [SE-154](../../../classes/part-12-ingenieria-de-requisitos/se-154-ambiguedad-contradiccion-e-incompletitud/README.md), [SE-152](../../../classes/part-12-ingenieria-de-requisitos/se-152-requisitos-regulatorios-de-datos-y-seguridad/README.md), [SE-155](../../../classes/part-12-ingenieria-de-requisitos/se-155-taller-reparar-requisitos-no-verificables/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Requirements Engineer / Business Systems Analyst](./requirements-engineer-business-systems-analyst.md) · [Requisito comprobable →](./requisito-comprobable.md)
