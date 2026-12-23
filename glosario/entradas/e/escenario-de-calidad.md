# Escenario de calidad

[↑ Glosario](../../README.md) · [← Escenario adverso](./escenario-adverso.md) · [Escenario de integración →](./escenario-de-integracion.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 00](../../../classes/part-00-ingenieria-de-software-como-profesion/README.md)

## Definición

Un **escenario de calidad** es la formulación estructurada de un atributo de calidad con seis partes: **fuente** del estímulo, **estímulo**, **artefacto**, **entorno**, **respuesta** y **medida de la respuesta** ([SE-P12-C003](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c003-atributos-de-calidad-y-restricciones/README.md), [SE-P36-C001](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c001-modelos-de-calidad-y-atributos-medibles/README.md), [SE-P27-C001](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c001-drivers-restricciones-y-atributos-de-arquitectura/README.md), [SE-P28-C001](../../../classes/part-28-estilos-arquitectonicos/se-p28-c001-estilos-como-respuestas-a-fuerzas-de-calidad/README.md)). [SE-P00-C007](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c007-calidad-interna-externa-y-calidad-en-uso/README.md) lo resume como situación y respuesta medible. Convierte un adjetivo («rápido», «seguro») en una frase que puede probarse.

## Por qué importa

Un requisito como «el sistema debe ser seguro» no se puede probar ([SE-P36-C001](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c001-modelos-de-calidad-y-atributos-medibles/README.md)). Sin escenario, dos personas creen cumplir lo mismo con sistemas distintos, y las decisiones de arquitectura se toman sin saber qué atributo importa y cuánto. Con escenarios, el equipo ordena qué atributos dominan el diseño y qué pruebas lo verifican ([SE-P27-C001](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c001-drivers-restricciones-y-atributos-de-arquitectura/README.md), [SE-P28-C001](../../../classes/part-28-estilos-arquitectonicos/se-p28-c001-estilos-como-respuestas-a-fuerzas-de-calidad/README.md)).

## Cómo funciona

Cada parte elimina una ambigüedad ([SE-P12-C003](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c003-atributos-de-calidad-y-restricciones/README.md), [SE-P36-C001](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c001-modelos-de-calidad-y-atributos-medibles/README.md)):

- **fuente:** una persona, otro sistema, un fallo;
- **estímulo:** qué ocurre;
- **artefacto:** qué parte del sistema se ve afectada;
- **entorno:** en qué condiciones (carga, datos, modo de operación);
- **respuesta:** qué hace el sistema;
- **medida:** el estadístico, el umbral y la unidad que permiten decidir.

Sin entorno, «p95 ≤ 300 ms» se cumple con un usuario y se rompe con doscientos; sin estadístico, «300 ms» puede ser media o máximo; sin unidad, puede ser milisegundos o segundos. La medida es lo que hace al escenario falsable: si no se puede medir, aún no es un escenario.

## Ejemplo

[SE-P12-C003](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c003-atributos-de-calidad-y-restricciones/README.md): «Cuando una estudiante (fuente) abre su borrador (estímulo) en la aplicación web (artefacto) con 200 usuarios activos (entorno), el sistema lo muestra (respuesta) en menos de 1,5 s en el percentil 95 de las aperturas diarias (medida)». Se puede convertir directamente en una prueba de carga con ese entorno y ese umbral.

## Errores y confusiones comunes

- **El tablero está verde y la gente se queja.** Causa: el objetivo usa la media y la cola concentra el daño; corrección: fijar percentil y fracción de peticiones, y vigilar la cola ([SE-P12-C003](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c003-atributos-de-calidad-y-restricciones/README.md)).
- **Se cumple el 99,9 % anual con un mes catastrófico.** Causa: la ventana anual diluye una caída larga; corrección: declarar la ventana (mensual) o añadir un tope de caída continua ([SE-P12-C003](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c003-atributos-de-calidad-y-restricciones/README.md)).
- **Escribir seis partes de relleno.** Una medida vaga («rápido») invalida el escenario.

## Límites y cuándo no aplica

El formato de seis partes es una convención del programa, tomada del trabajo sobre arquitectura; no es la única forma de expresar atributos. Los números de [SE-P12-C003](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c003-atributos-de-calidad-y-restricciones/README.md) son de la plataforma de entregas (datos sintéticos): no se midió ningún sistema real. Un escenario sin entorno realista puede dar falsa seguridad, y demasiados escenarios sin prioridad paralizan el diseño.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P00-C006](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c006-evidencia-incertidumbre-y-pensamiento-critico-en-ingenieria/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Medida de la respuesta](../m/medida-de-la-respuesta.md), [Artefacto](../a/artefacto.md), [Atributo](../a/atributo.md), [Entorno](./entorno.md), [Atributos de calidad](../a/atributos-de-calidad.md), [Calidad del producto](../c/calidad-del-producto.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P00-C007 — Calidad interna, externa y calidad en uso](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c007-calidad-interna-externa-y-calidad-en-uso/README.md) — [Parte 00](../../../classes/part-00-ingenieria-de-software-como-profesion/README.md), Ingeniería de software como profesión.
- [SE-P12-C003 — Atributos de calidad y restricciones](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c003-atributos-de-calidad-y-restricciones/README.md) — [Parte 12](../../../classes/part-12-ingenieria-de-requisitos/README.md), Ingeniería de requisitos.
- [SE-P27-C001 — Drivers, restricciones y atributos de arquitectura](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c001-drivers-restricciones-y-atributos-de-arquitectura/README.md) — [Parte 27](../../../classes/part-27-arquitectura-de-software-y-dominio/README.md), Arquitectura de software y dominio.
- [SE-P28-C001 — Estilos como respuestas a fuerzas de calidad](../../../classes/part-28-estilos-arquitectonicos/se-p28-c001-estilos-como-respuestas-a-fuerzas-de-calidad/README.md) — [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md), Estilos arquitectónicos.
- [SE-P36-C001 — Modelos de calidad y atributos medibles](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c001-modelos-de-calidad-y-atributos-medibles/README.md) — [Parte 36](../../../classes/part-36-calidad-rendimiento-y-resiliencia/README.md), Calidad, rendimiento y resiliencia.

**También se usa en** (20 clases más lo mencionan; las que más):

[SE-P51-C004](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c004-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md), [SE-P12-C004](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c004-casos-de-uso-historias-y-job-stories/README.md), [SE-P28-C010](../../../classes/part-28-estilos-arquitectonicos/se-p28-c010-evolucion-y-migracion-entre-estilos/README.md), [SE-P28-C011](../../../classes/part-28-estilos-arquitectonicos/se-p28-c011-taller-seleccionar-un-estilo-con-escenarios-de-calidad/README.md), [SE-P27-C002](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c002-vistas-logica-runtime-datos-y-despliegue/README.md), [SE-P28-C002](../../../classes/part-28-estilos-arquitectonicos/se-p28-c002-microkernel-y-arquitecturas-de-plugins/README.md), [SE-P36-C002](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c002-revision-analisis-estatico-y-quality-gates/README.md), [SE-P36-C003](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c003-carga-estres-picos-y-endurance/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «Escenarios de calidad», «escenarios de calidad».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Bass, Clements y Kazman, «Software Architecture in Practice»](https://www.sei.cmu.edu/library/software-architecture-in-practice-fourth-edition/) — escenarios de calidad y árbol de utilidad; autoridad: Software Engineering Institute.
- [SEI, «The Architecture Tradeoff Analysis Method»](https://www.sei.cmu.edu/library/the-architecture-tradeoff-analysis-method/) — escenarios de calidad y árbol de utilidad; autoridad: Software Engineering Institute (Carnegie Mellon).
- [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html) — modelo de calidad del producto; autoridad: ISO e IEC.
- [Google SRE: Service Level Objectives](https://sre.google/sre-book/service-level-objectives/) — indicadores, objetivos, percentiles y ventanas; autoridad: Google.
- [Google SRE: Embracing Risk](https://sre.google/sre-book/embracing-risk/) — relación entre disponibilidad, riesgo y costo; autoridad: Google.

---

[↑ Glosario](../../README.md) · [← Escenario adverso](./escenario-adverso.md) · [Escenario de integración →](./escenario-de-integracion.md)
