# Especialidad

[↑ Glosario](../../README.md) · [← Espacio de usuario](./espacio-de-usuario.md) · [Especificación →](./especificacion.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 00](../../../classes/part-00-ingenieria-de-software-como-profesion/README.md)

## Definición

Conjunto de decisiones que una función de arquitectura toma como propias.

Definición de trabajo de [SE-P51-C001 — Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P00-C005 — Roles, especialidades y colaboración interdisciplinaria](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c005-roles-especialidades-y-colaboracion-interdisciplinaria/README.md): Profundidad para emitir juicio en un dominio.

## Por qué importa

La clase donde se define, [SE-P51-C001 — Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md), existe con este propósito: la clase existe para que dejes de usar «arquitecto» como un título genérico y lo uses como un conjunto de especialidades con decisiones distintas: quién decide qué capacidades necesita una institución, quién diseña una solución que las cumple, quién fija las tecnologías aprobadas, quién responde por los datos y quién por la seguridad.

## Cómo funciona

Según [SE-P51-C001 — Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md):

Dos personas con el mismo título pueden decidir cosas distintas, y dos con títulos distintos pueden decidir lo mismo. La unidad de análisis es la decisión: *elegir el motor de base de datos*, *fijar las zonas de red*, *aprobar una excepción de estándar*. La matriz de esta clase lista 16 decisiones del proyecto de permisos y asigna una letra por especialidad.

Según [SE-P51-C001 — Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md):

El caso completo de Valle Claro tiene 16 decisiones (desde «priorizar capacidades donde invertir» hasta «definir las interfaces del sistema de emergencias») y 15 especialidades. El programa lo valida en milisegundos:

## Ejemplo

Ejemplo de [SE-P51-C001 — Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md) (sección «Ejemplo profesional»):

El caso completo de Valle Claro tiene 16 decisiones (desde «priorizar capacidades donde invertir» hasta «definir las interfaces del sistema de emergencias») y 15 especialidades. El programa lo valida en milisegundos:

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **seguridad o accesibilidad revisan al final** — causa: se usan especialidades como gate tardío. Corrección: incorpora su evidencia antes de fijar decisiones costosas. ([SE-P00-C005](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c005-roles-especialidades-y-colaboracion-interdisciplinaria/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Contar cuántas decisiones decide o ejecuta cada especialidad frente a cuántas solo comenta muestra los cuellos de botella. ([SE-P51-C001](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P00-C003](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md), [SE-P00-C004](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c004-etica-interes-publico-y-consecuencias-de-las-decisiones-tecnicas/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Arquitectura](../a/arquitectura.md), [Conjunto](../c/conjunto.md), [Dominio](../d/dominio.md), [Función](../f/funcion.md), [Arquitectura empresarial](../a/arquitectura-empresarial.md), [Capacidad](../c/capacidad.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P00-C005 — Roles, especialidades y colaboración interdisciplinaria](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c005-roles-especialidades-y-colaboracion-interdisciplinaria/README.md) — [Parte 00](../../../classes/part-00-ingenieria-de-software-como-profesion/README.md), Ingeniería de software como profesión.
- [SE-P51-C001 — Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md) — [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md), Arquitectura empresarial y de soluciones.

**También se usa en** (3 clases más lo mencionan; las que más):

[SE-P27-C011](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c011-taller-revisar-una-arquitectura-contra-escenarios/README.md), [SE-P51-C002](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c002-estrategia-capacidades-y-cadena-de-valor/README.md), [SE-P00-C012](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c012-proyecto-mapa-profesional-y-contrato-personal-de-aprendizaje/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Espacio de usuario](./espacio-de-usuario.md) · [Especificación →](./especificacion.md)
