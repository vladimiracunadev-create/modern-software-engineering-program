# Criterio de desempate

[↑ Glosario](../../README.md) · [← Criterio de aceptación](./criterio-de-aceptacion.md) · [Criterio de éxito →](./criterio-de-exito.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md)

## Definición

Regla escrita que dice quién decide cuando dos especialidades coinciden.

Definición de trabajo de [SE-P51-C001 — Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md).

## Por qué importa

La clase donde se define, [SE-P51-C001 — Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md), existe con este propósito: la clase existe para que dejes de usar «arquitecto» como un título genérico y lo uses como un conjunto de especialidades con decisiones distintas: quién decide qué capacidades necesita una institución, quién diseña una solución que las cumple, quién fija las tecnologías aprobadas, quién responde por los datos y quién por la seguridad.

## Cómo funciona

Según [SE-P51-C001 — Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md):

Los pares que comparten más decisiones son los que más necesitan un criterio de desempate escrito. En el caso, seguridad y nube comparten 5 de 16 decisiones; datos y seguridad, empresarial y soluciones, empresarial y tecnología, infraestructura y nube, infraestructura y seguridad comparten 4 cada uno. Un par que coincide mucho no es un error: es un lugar donde conviene una regla.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P51-C001 — Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md):

El caso completo de Valle Claro tiene 16 decisiones (desde «priorizar capacidades donde invertir» hasta «definir las interfaces del sistema de emergencias») y 15 especialidades. El programa lo valida en milisegundos:

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P51-C001 — Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md)) son: Las 15 especialidades, las 16 decisiones y las letras son una propuesta del autor para una institución ficticia; no describen la práctica de ninguna organización ni un reparto normativo. No se evaluó ningún marco de gobierno de TI. El siguiente paso, `SE-P51-C002`, define qué es una capacidad y cómo priorizarlas, que es la decisión que esta matriz asigna a la arquitectura empresarial.

## Relación con otros conceptos

- **Prerrequisito:** ninguno declarado en las clases.
- **Ver también:** [Especialidad](../e/especialidad.md), [Regla](../r/regla.md), [Arquitectura empresarial](../a/arquitectura-empresarial.md), [Capacidad](./capacidad.md), [Decisión de arquitectura](../d/decision-de-arquitectura.md), [RACI](../r/raci.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P51-C001 — Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md) — [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md), Arquitectura empresarial y de soluciones.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P05-C016](../../../classes/part-05-fundamentos-de-programacion/se-p05-c016-taller-transferir-una-solucion-entre-lenguajes/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Criterio de aceptación](./criterio-de-aceptacion.md) · [Criterio de éxito →](./criterio-de-exito.md)
