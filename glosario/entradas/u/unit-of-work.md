# Unit of Work

[↑ Glosario](../../README.md) · [← Unión puntual en el tiempo](./union-puntual-en-el-tiempo.md) · [URL canónica →](./url-canonica.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 26](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/README.md)

## Definición

Agrupación de los cambios de una operación de negocio en una transacción.

Definición de trabajo de [SE-P26-C006 — Repository, Unit of Work y Active Record](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c006-repository-unit-of-work-y-active-record/README.md).

## Por qué importa

En [SE-P26-C006 — Repository, Unit of Work y Active Record](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c006-repository-unit-of-work-y-active-record/README.md), el tema «Unit of Work y seguimiento de cambios» importa porque evita escribir lo que no cambió

## Cómo funciona

Según [SE-P26-C006 — Repository, Unit of Work y Active Record](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c006-repository-unit-of-work-y-active-record/README.md):

Una Unit of Work mantiene los objetos afectados por una operación de negocio y coordina su escritura. Dos propiedades interesan. La primera es el **seguimiento de cambios**: de 100 entregas cargadas y 3 modificadas, guardar todo ejecuta **100** UPDATE y guardar solo lo que cambió ejecuta **3**; el seguimiento compara el estado cargado con el actual. La segunda es la **atomicidad**: una operación de dos pasos que falla a mitad deja, sin transacción, el primer paso persistido (el estado de la entrega queda «entregada»); dentro de una transacción (`with conexion:` en `sqlite3`), el fallo la revierte y el estado vuelve a «pendiente». La unidad de trabajo es la disciplina de abrir la transacción **en un lugar** (el caso de uso) y no en cada método del repositorio.

## Ejemplo

Caso medido en la sección «Unit of Work: agrupar lo que cambia junto» de [SE-P26-C006 — Repository, Unit of Work y Active Record](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c006-repository-unit-of-work-y-active-record/README.md):

Una Unit of Work mantiene los objetos afectados por una operación de negocio y coordina su escritura. Dos propiedades interesan. La primera es el **seguimiento de cambios**: de 100 entregas cargadas y 3 modificadas, guardar todo ejecuta **100** UPDATE y guardar solo lo que cambió ejecuta **3**; el seguimiento compara el estado cargado con el actual.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P26-C006 — Repository, Unit of Work y Active Record](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c006-repository-unit-of-work-y-active-record/README.md)) son: La base es `sqlite3` en memoria, sin red ni concurrencia, y no se midió ningún ORM; los tiempos son de un equipo. El siguiente paso, `SE-P26-C007`, lleva el cambio de estado por un canal de mensajes, donde la atomicidad de una base deja de bastar y la garantía de entrega pasa a ser parte del diseño.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P26-C005](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c005-grasp-y-asignacion-de-responsabilidades/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Agrupación](../a/agrupacion.md), [Operación](../o/operacion.md), [Transacción](../t/transaccion.md), [Active Record](../a/active-record.md), [Atomicidad](../a/atomicidad.md), [N+1](../n/n-mas-1.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P26-C006 — Repository, Unit of Work y Active Record](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c006-repository-unit-of-work-y-active-record/README.md) — [Parte 26](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/README.md), Patrones de diseño, empresariales y de resiliencia.

**También se usa en** (2 clases más lo mencionan; las que más):

[SE-P26-C005](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c005-grasp-y-asignacion-de-responsabilidades/README.md), [SE-P26-C007](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c007-enterprise-integration-patterns-como-lenguaje-comun/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Unión puntual en el tiempo](./union-puntual-en-el-tiempo.md) · [URL canónica →](./url-canonica.md)
