# Secundario

[↑ Glosario](../../README.md) · [← Secuencia de escape](./secuencia-de-escape.md) · [Security Architect →](./security-architect.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** G — Operación, evolución y liderazgo · **Primera aparición:** [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md)

## Definición

Persona que recibe lo que la primaria no puede atender.

Definición de trabajo de [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md).

## Por qué importa

En [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md), el tema «Secundario» importa porque absorbe los solapes pero no reduce las páginas totales.

## Cómo funciona

Según [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md):

Un secundario es una segunda persona que recibe lo que la primaria no puede atender. En el modelo recibe las páginas que llegan mientras la primaria atiende otra. El efecto es que esas páginas dejan de esperar a una persona ocupada (de 10,4 a 0,1 por año con mucho ruido y de 3,0 a 0,1 con poco), y los turnos con más de dos páginas de la primaria bajan algo (8,1 % a 7,4 %). Pero las páginas totales no cambian, y las noches interrumpidas por persona suben un poco porque la secundaria también se despierta. La causa es que el secundario redistribuye, no elimina.

Según [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md):

La plataforma fija criterios escritos: no más de dos páginas por turno de 12 horas, no más de dos noches interrumpidas por semana de guardia y una semana de guardia como máximo cada seis. Revisa mensualmente cada página: si no fue accionable, se elimina, se baja a un aviso sin despertar o se deriva del consumo del presupuesto. Tiene un secundario para las semanas de despliegues grandes, no todo el año. Exige una nota de relevo con tres campos (qué ocurre, qué se probó, qué falta) para todo incidente abierto. Compara esta organización con la original en tres casos: una madrugada con dos páginas solapadas, una semana de despliegue grande y un incidente que cruza el cambio de guardia.

## Ejemplo

Ejemplo de [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md) (sección «Ejemplo profesional»):

La plataforma fija criterios escritos: no más de dos páginas por turno de 12 horas, no más de dos noches interrumpidas por semana de guardia y una semana de guardia como máximo cada seis. Revisa mensualmente cada página: si no fue accionable, se elimina, se baja a un aviso sin despertar o se deriva del consumo del presupuesto. Tiene un secundario para las semanas de despliegues grandes, no todo el año. Exige una nota de relevo con tres campos (qué ocurre, qué se probó, qué falta) para todo incidente abierto.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Dos páginas simultáneas con una sola persona** — causa: sin secundario ni escalamiento. Corrección: secundario para periodos de riesgo o escalamiento automático. ([SE-P41-C014](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Un secundario es una segunda persona que recibe lo que la primaria no puede atender. ([SE-P41-C014](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P41-C006](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c006-alertas-accionables-y-fatiga/README.md), [SE-P41-C007](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c007-runbooks-on-call-y-escalamiento/README.md), [SE-P41-C013](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Alerta ruidosa](../a/alerta-ruidosa.md), [Noche interrumpida](../n/noche-interrumpida.md), [Página](../p/pagina.md), [Página accionable](../p/pagina-accionable.md), [Relevo](../r/relevo.md), [Rotación](../r/rotacion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

**También se usa en** (19 clases más lo mencionan; las que más):

[SE-P29-C002](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c002-relacional-documental-clave-valor-grafos-y-series/README.md), [SE-P19-C012](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md), [SE-P21-C006](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c006-interaccion-tactil-teclado-mouse-y-accesibilidad/README.md), [SE-P36-C007](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c007-circuit-breakers-bulkheads-y-degradacion/README.md), [SE-P39-C008](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c008-canary-blue-green-y-rollback/README.md), [SE-P02-C011](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c011-taller-preparar-y-reparar-un-entorno-reproducible/README.md), [SE-P05-C002](../../../classes/part-05-fundamentos-de-programacion/se-p05-c002-control-de-flujo-y-decisiones/README.md), [SE-P07-C011](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c011-taller-elegir-por-carga-y-no-por-costumbre/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Google SRE Book: Being On-Call](https://sre.google/sre-book/being-on-call/) — carga de la guardia, incidentes por turno y tamaño del equipo; autoridad: Google (libro técnico, no norma).
- [Google SRE Workbook: On-Call](https://sre.google/workbook/on-call/) — organización y evaluación de una rotación; autoridad: Google (libro técnico, no norma).
- [Google SRE Book: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — páginas accionables y urgentes; autoridad: Google (libro técnico, no norma).
- [Google SRE Book: Eliminating Toil](https://sre.google/sre-book/eliminating-toil/) — carga operativa y tiempo de mejora; autoridad: Google (libro técnico, no norma).
- [Google SRE Workbook: Error Budget Policy](https://sre.google/workbook/error-budget-policy/) — presupuesto y presión de cambios; autoridad: Google (libro técnico, no norma).

---

[↑ Glosario](../../README.md) · [← Secuencia de escape](./secuencia-de-escape.md) · [Security Architect →](./security-architect.md)
