# Preocupación

[↑ Glosario](../../README.md) · [← Preguntas sobre el pasado](./preguntas-sobre-el-pasado.md) · [Prerelease y metadata →](./prerelease-y-metadata.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md)

## Definición

Interés de una parte interesada que la arquitectura debe atender.

Definición de trabajo de [SE-616 — Marcos y estándares comparados: Zachman, FEAF, ISO 42010, 4+1 y ATAM](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-616-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md).

## Por qué importa

La clase donde se define, [SE-616 — Marcos y estándares comparados: Zachman, FEAF, ISO 42010, 4+1 y ATAM](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-616-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md), existe con este propósito: la clase existe para que dejes de mezclar cinco cosas distintas bajo la palabra «marco»: un **estándar** (una norma con requisitos), un **marco** o *framework* (una estructura para organizar el trabajo), un **método** (pasos para llegar a un resultado), una **notación** (un lenguaje para dibujar) y una **herramienta** (un programa).

## Cómo funciona

Según [SE-616 — Marcos y estándares comparados: Zachman, FEAF, ISO 42010, 4+1 y ATAM](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-616-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md):

Una descripción de arquitectura debe identificar las partes interesadas, sus preocupaciones, los puntos de vista que las enmarcan y las vistas que los materializan. Un **punto de vista** es una convención para construir vistas sobre ciertas preocupaciones; una **vista** es lo que resulta de aplicar el punto de vista al sistema concreto. La regla útil: toda preocupación debe estar enmarcada por al menos un punto de vista, y todo punto de vista debería tener una vista construida.

Según [SE-616 — Marcos y estándares comparados: Zachman, FEAF, ISO 42010, 4+1 y ATAM](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-616-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md):

Las tres preocupaciones sin punto de vista son rendición de cuentas (la del alcalde y la contraloría), accesibilidad (la de la ciudadanía) y acceso mínimo (la de seguridad): justo las que tienen componente ético o de control. Falta además la vista de escenarios, que es la única que cubre privacidad. De los ocho escenarios, cuatro están en riesgo alto, y dos de ellos (disponibilidad y recuperación) son los primeros que ATAM examinaría. La acción no es elegir otro marco: es añadir dos puntos de vista y construir una vista.

## Ejemplo

Ejemplo de [SE-616 — Marcos y estándares comparados: Zachman, FEAF, ISO 42010, 4+1 y ATAM](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-616-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md) (sección «Ejemplo mínimo»):

Dos partes interesadas y tres preocupaciones:

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Las que cubran las preocupaciones declaradas; si una preocupación no tiene vista, falta una o sobra la preocupación. ([SE-616](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-616-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md))
- Lista las preocupaciones sin punto de vista y decide, para cada una, si crear el punto de vista o descartarla con una razón escrita. ([SE-616](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-616-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-613](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-613-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md), [SE-615](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-615-togaf-adm-repositorio-bloques-de-arquitectura-y-contratos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Parte interesada](./parte-interesada.md), [Arquitectura](../a/arquitectura.md), [Interés](../i/interes.md), [Árbol de utilidad](../a/arbol-de-utilidad.md), [Estándar](../e/estandar.md), [Marco](../m/marco.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-616 — Marcos y estándares comparados: Zachman, FEAF, ISO 42010, 4+1 y ATAM](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-616-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md) — [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md), Arquitectura empresarial y de soluciones.

**También se usa en** (8 clases más lo mencionan; las que más):

[SE-623](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-623-taller-evaluar-una-institucion-de-punta-a-punta/README.md), [SE-326](../../../classes/part-27-arquitectura-de-software-y-dominio/se-326-vistas-logica-runtime-datos-y-despliegue/README.md), [SE-529](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-529-liderazgo-tecnico-sin-autoridad-formal/README.md), [SE-187](../../../classes/part-15-procesos-planificacion-y-estimacion/se-187-riesgos-supuestos-issues-y-decisiones/README.md), [SE-308](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-308-diseno-para-cambio-prueba-y-operacion/README.md), [SE-009](../../../classes/part-00-ingenieria-de-software-como-profesion/se-009-sostenibilidad-inclusion-y-responsabilidad-social/README.md), [SE-531](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-531-comunicacion-facilitacion-y-conflicto/README.md), [SE-534](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-534-gestion-de-riesgos-y-decisiones-ejecutivas/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Preguntas sobre el pasado](./preguntas-sobre-el-pasado.md) · [Prerelease y metadata →](./prerelease-y-metadata.md)
