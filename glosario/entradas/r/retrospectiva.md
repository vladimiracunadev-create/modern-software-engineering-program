# Retrospectiva

[↑ Glosario](../../README.md) · [← Retroceso exponencial](./retroceso-exponencial.md) · [Retrospectiva basada en evidencia →](./retrospectiva-basada-en-evidencia.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** C — Producto, requisitos y especificación · **Primera aparición:** [Parte 15](../../../classes/part-15-procesos-planificacion-y-estimacion/README.md)

## Definición

La **retrospectiva** es una reunión periódica para examinar cómo trabajó el equipo y acordar cambios que puedan evaluarse ([SE-P15-C010](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c010-retrospectivas-y-mejora-del-sistema-de-trabajo/README.md)). Es la práctica con la que un equipo inspecciona su propio método. No debe confundirse con la retrospectiva basada en evidencia (una variante que el programa trata aparte) ni con el postmortem de un incidente, que examina un evento concreto.

## Por qué importa

Es el lugar donde el equipo decide qué probar para mejorar. Sin una pausa deliberada, los problemas de método se normalizan. El duodécimo principio del manifiesto ágil pide reflexionar a intervalos regulares sobre cómo ser más efectivos y ajustar el comportamiento. Cambia el uso de la reunión: no es un desahogo sino un mecanismo de mejora con seguimiento.

## Cómo funciona

[SE-P15-C010](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c010-retrospectivas-y-mejora-del-sistema-de-trabajo/README.md) dice que su valor no está en el formato (hay muchos) sino en **tres propiedades**:

1. **Parte de datos y hechos**, no de impresiones: el tablero de flujo, las métricas y la hoja de acciones previas.
2. **Termina con pocos cambios concretos**: uno o dos, no veinte.
3. **Revisa los cambios anteriores** antes de proponer otros: se evalúa si funcionaron.

La causa de cada propiedad es práctica. Sin datos, las impresiones recientes dominan. Con muchos cambios, ninguno se hace. Sin revisión de los previos, el equipo acumula intenciones sin saber si sirven. Y por eso la clase dice que lo que una retrospectiva produce se mide por **los cambios que ocurren después**, no por la calidad de la conversación.

Un riesgo que [SE-P15-C010](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c010-retrospectivas-y-mejora-del-sistema-de-trabajo/README.md) señala es que solo salgan causas externas, por falta de seguridad para hablar de las internas; se corrige facilitando de forma que no se busque culpables.

## Ejemplo

El equipo de la plataforma de entregas rediseña su retrospectiva ([SE-P15-C010](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c010-retrospectivas-y-mejora-del-sistema-de-trabajo/README.md)). Antes de la reunión, quien facilita prepara el tablero de la clase [SE-P15-C009](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c009-metricas-de-flujo-calidad-y-resultados/README.md) y la hoja de acciones previas con su estado. La reunión dedica diez minutos a evaluar el cambio anterior con su señal; 20 a identificar qué parte del sistema produce el plazo largo (con la cola y la ley de Little como lentes); y 15 a elegir una acción, máximo dos. Al final queda una acción con responsable, fecha y la señal con la que se evaluará.

## Errores y confusiones comunes

- **Solo salen causas externas**: falta de seguridad para hablar de las internas; corrección: facilitar sin buscar culpables.
- **Diez acciones y ninguna cumplida.**
- **No revisar las acciones anteriores.**
- **Confundir la retrospectiva con una reunión de estado.**

## Límites y cuándo no aplica

No sustituye la medición continua ni la gestión de incidentes. Si el equipo no tiene capacidad de cambiar nada (las decisiones se toman fuera), la reunión se vuelve queja. Con equipos que cambian cada ciclo, la continuidad se pierde. Y una retrospectiva excelente no garantiza mejora si las acciones no se ejecutan.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P15-C009](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c009-metricas-de-flujo-calidad-y-resultados/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Trabajo](../t/trabajo.md), [Capacidad de mejora](../c/capacidad-de-mejora.md), [Intervención sobre el sistema](../i/intervencion-sobre-el-sistema.md), [Mirada repetida](../m/mirada-repetida.md), [Potencia](../p/potencia.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P15-C010 — Retrospectivas y mejora del sistema de trabajo](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c010-retrospectivas-y-mejora-del-sistema-de-trabajo/README.md) — [Parte 15](../../../classes/part-15-procesos-planificacion-y-estimacion/README.md), Procesos, planificación y estimación.

**También se usa en** (11 clases más lo mencionan; las que más):

[SE-P42-C007](../../../classes/part-42-ingenieria-del-caos/se-p42-c007-game-days-y-ejercicios-de-respuesta-a-incidentes/README.md), [SE-P15-C011](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c011-taller-planificar-bajo-incertidumbre-explicita/README.md), [SE-P15-C002](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c002-agile-como-principios-y-no-como-ceremonia/README.md), [SE-P41-C009](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c009-postmortems-sin-culpa-y-aprendizaje/README.md), [SE-P00-C005](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c005-roles-especialidades-y-colaboracion-interdisciplinaria/README.md), [SE-P06-C011](../../../classes/part-06-paradigmas-de-programacion/se-p06-c011-taller-una-regla-de-negocio-en-cinco-paradigmas/README.md), [SE-P15-C009](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c009-metricas-de-flujo-calidad-y-resultados/README.md), [SE-P41-C015](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c015-taller-diagnosticar-con-telemetria-incompleta/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «Retrospectivas».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [The Scrum Guide](https://scrumguides.org/scrum-guide.html) — la retrospectiva como evento de inspección y adaptación; autoridad: Scrum.org y Scrum Inc. (autores de la guía).
- [Principios del Manifiesto Ágil](https://agilemanifesto.org/principles.html) — reflexión periódica sobre cómo ser más efectivos; autoridad: autores del manifiesto.
- [Edmondson, «Psychological safety and learning behavior in work teams» (Administrative Science Quarterly, 1999)](https://doi.org/10.2307/2666999) — seguridad psicológica y aprendizaje; autoridad: Administrative Science Quarterly.
- [Mann y Whitney, «On a test of whether one of two random variables is stochastically larger than the other» (Annals of Mathematical Statistics, 1947)](https://doi.org/10.1214/aoms/1177730491) — prueba de rangos; autoridad: Annals of Mathematical Statistics.
- [Little, «A proof for the queuing formula: L = λW» (Operations Research, 1961)](https://doi.org/10.1287/opre.9.3.383) — base de las intervenciones sobre el flujo; autoridad: Operations Research.

---

[↑ Glosario](../../README.md) · [← Retroceso exponencial](./retroceso-exponencial.md) · [Retrospectiva basada en evidencia →](./retrospectiva-basada-en-evidencia.md)
