# Noche interrumpida

[↑ Glosario](../../README.md) · [← No-code](./no-code.md) · [Nodo completo →](./nodo-completo.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** G — Operación, evolución y liderazgo · **Primera aparición:** [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md)

## Definición

Noche (22:00 a 07:00) con al menos una página atendida.

Definición de trabajo de [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md).

## Por qué importa

En [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md), el tema «Tasa de páginas y noches» importa porque la probabilidad de una noche interrumpida sale de la tasa y no de la intuición.

## Cómo funciona

Según [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md):

Si las páginas llegan al azar con una tasa media de λ por semana, la probabilidad de que una noche de nueve horas (de 22:00 a 07:00) reciba al menos una es 1 − e^(−λ·9/168). Con 4 accionables por semana, es el 19,3 %; con 14 páginas (4 más 10 ruidosas), el 52,8 %; con 6 (4 más 2), el 27,5 %. Multiplicado por las siete noches, 14 páginas dejan unas 3,7 noches interrumpidas por semana de guardia. La causa es aritmética: el ruido triplica casi las noches porque se reparte igual de día y de noche. El límite: la distribución uniforme es una simplificación; en la práctica las páginas se concentran en la hora punta y en los despliegues, y las noches pueden ser más tranquilas.

Según [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md):

La plataforma fija criterios escritos: no más de dos páginas por turno de 12 horas, no más de dos noches interrumpidas por semana de guardia y una semana de guardia como máximo cada seis. Revisa mensualmente cada página: si no fue accionable, se elimina, se baja a un aviso sin despertar o se deriva del consumo del presupuesto. Tiene un secundario para las semanas de despliegues grandes, no todo el año. Exige una nota de relevo con tres campos (qué ocurre, qué se probó, qué falta) para todo incidente abierto. Compara esta organización con la original en tres casos: una madrugada con dos páginas solapadas, una semana de despliegue grande y un incidente que cruza el cambio de guardia.

## Ejemplo

Ejemplo de [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md) (sección «Ejemplo profesional»):

La plataforma fija criterios escritos: no más de dos páginas por turno de 12 horas, no más de dos noches interrumpidas por semana de guardia y una semana de guardia como máximo cada seis. Revisa mensualmente cada página: si no fue accionable, se elimina, se baja a un aviso sin despertar o se deriva del consumo del presupuesto. Tiene un secundario para las semanas de despliegues grandes, no todo el año. Exige una nota de relevo con tres campos (qué ocurre, qué se probó, qué falta) para todo incidente abierto.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md)) son:

- **La guardia sigue agotadora tras ampliar el equipo** — causa: se midió por persona y año, no por semana. Corrección: medir las dos y actuar sobre las páginas.
- **Despiertan alertas que no piden acción** — causa: páginas sin criterio de accionable. Corrección: revisar cada página y bajar o eliminar las que no lo son.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Pero las páginas totales no cambian, y las noches interrumpidas por persona suben un poco porque la secundaria también se despierta. ([SE-P41-C014](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md))

## Relación con otros conceptos

- **Prerrequisito:** [Página](../p/pagina.md).
- **Ver también:** [Alerta ruidosa](../a/alerta-ruidosa.md), [Página](../p/pagina.md), [Página accionable](../p/pagina-accionable.md), [Relevo](../r/relevo.md), [Rotación](../r/rotacion.md), [Secundario](../s/secundario.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P41-C007](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c007-runbooks-on-call-y-escalamiento/README.md).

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

[↑ Glosario](../../README.md) · [← No-code](./no-code.md) · [Nodo completo →](./nodo-completo.md)
