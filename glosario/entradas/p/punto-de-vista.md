# Punto de vista

[↑ Glosario](../../README.md) · [← Punto de sensibilidad](./punto-de-sensibilidad.md) · [Puntuación de Brier →](./puntuacion-de-brier.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md)

## Definición

Convención para construir vistas sobre ciertas preocupaciones.

Definición de trabajo de [SE-P51-C004 — Marcos y estándares comparados: Zachman, FEAF, ISO 42010, 4+1 y ATAM](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c004-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md).

## Por qué importa

La clase donde se define, [SE-P51-C004 — Marcos y estándares comparados: Zachman, FEAF, ISO 42010, 4+1 y ATAM](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c004-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md), existe con este propósito: la clase existe para que dejes de mezclar cinco cosas distintas bajo la palabra «marco»: un **estándar** (una norma con requisitos), un **marco** o *framework* (una estructura para organizar el trabajo), un **método** (pasos para llegar a un resultado), una **notación** (un lenguaje para dibujar) y una **herramienta** (un programa).

## Cómo funciona

Según [SE-P51-C004 — Marcos y estándares comparados: Zachman, FEAF, ISO 42010, 4+1 y ATAM](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c004-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md):

Una descripción de arquitectura debe identificar las partes interesadas, sus preocupaciones, los puntos de vista que las enmarcan y las vistas que los materializan. Un **punto de vista** es una convención para construir vistas sobre ciertas preocupaciones; una **vista** es lo que resulta de aplicar el punto de vista al sistema concreto. La regla útil: toda preocupación debe estar enmarcada por al menos un punto de vista, y todo punto de vista debería tener una vista construida.

Según [SE-P51-C004 — Marcos y estándares comparados: Zachman, FEAF, ISO 42010, 4+1 y ATAM](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c004-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md):

Las tres preocupaciones sin punto de vista son rendición de cuentas (la del alcalde y la contraloría), accesibilidad (la de la ciudadanía) y acceso mínimo (la de seguridad): justo las que tienen componente ético o de control. Falta además la vista de escenarios, que es la única que cubre privacidad. De los ocho escenarios, cuatro están en riesgo alto, y dos de ellos (disponibilidad y recuperación) son los primeros que ATAM examinaría. La acción no es elegir otro marco: es añadir dos puntos de vista y construir una vista.

## Ejemplo

Ejemplo de [SE-P51-C004 — Marcos y estándares comparados: Zachman, FEAF, ISO 42010, 4+1 y ATAM](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c004-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md) (sección «Ejemplo mínimo»):

K1 no tiene punto de vista: nadie describe cómo se rinde cuentas. K2 y K3 sí. Si el punto de vista físico no tiene una vista construida, K2 queda «enmarcada pero sin vista». Con dos listas y una comparación sale el informe.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- No. 4+1 es compatible con 42010 (sus vistas se pueden ver como puntos de vista), pero se puede usar sin declararlo. ([SE-P51-C004](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c004-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md))
- Lista las preocupaciones sin punto de vista y decide, para cada una, si crear el punto de vista o descartarla con una razón escrita. ([SE-P51-C004](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c004-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P51-C001](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md), [SE-P51-C003](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c003-togaf-adm-repositorio-bloques-de-arquitectura-y-contratos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Preocupación](./preocupacion.md), [Sobre](../s/sobre.md), [Vista](../v/vista.md), [Árbol de utilidad](../a/arbol-de-utilidad.md), [Estándar](../e/estandar.md), [Marco](../m/marco.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P51-C004 — Marcos y estándares comparados: Zachman, FEAF, ISO 42010, 4+1 y ATAM](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c004-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md) — [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md), Arquitectura empresarial y de soluciones.

**También se usa en** (11 clases más lo mencionan; las que más):

[SE-P51-C011](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c011-taller-evaluar-una-institucion-de-punta-a-punta/README.md), [SE-P03-C010](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c010-captura-medicion-y-diagnostico-de-trafico/README.md), [SE-P27-C002](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c002-vistas-logica-runtime-datos-y-despliegue/README.md), [SE-P44-C011](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c011-taller-conducir-una-revision-de-decision-dificil/README.md), [SE-P09-C002](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c002-semver-compatibilidad-y-contratos-publicos/README.md), [SE-P09-C012](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c012-proyecto-sdk-y-cli-con-compatibilidad-verificada/README.md), [SE-P12-C002](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c002-requisitos-funcionales-y-reglas-de-negocio/README.md), [SE-P32-C014](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Punto de sensibilidad](./punto-de-sensibilidad.md) · [Puntuación de Brier →](./puntuacion-de-brier.md)
