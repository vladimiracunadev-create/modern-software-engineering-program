# Alerta ruidosa

[↑ Glosario](../../README.md) · [← Alerta de varias ventanas](./alerta-de-varias-ventanas.md) · [Alertas por consumo →](./alertas-por-consumo.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** G — Operación, evolución y liderazgo · **Primera aparición:** [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md)

## Definición

Página que no pide acción o que se resuelve sola.

Definición de trabajo de [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md).

## Por qué importa

La clase donde se define, [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md), existe con este propósito: la clase existe para que dejes de discutir la guardia con anécdotas («esta semana fue horrible») y empieces a dimensionarla con una simulación: cuántas páginas recibe cada persona, cuántas noches se interrumpen, cuántos turnos se sobrecargan y qué cambia al ampliar el equipo, recortar alertas ruidosas o añadir un secundario.

## Cómo funciona

Según [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md):

Una alerta ruidosa no pide acción, pero despierta igual. Recortar el ruido de 10 a 2 por semana baja las páginas de cada semana de 14 a 6 y, con ellas, los turnos de 12 horas con más de dos páginas del 8,1 % al 1,1 % y las semanas de guardia con tres o más noches interrumpidas del 82,7 % al 31,1 %. La causa es que cada página ruidosa es una oportunidad de despertar. Recortarlas cuesta trabajo previo (decidir qué alerta es accionable, derivarla del presupuesto como en `SE-P41-C006`) y se paga una vez. El límite: eliminar una alerta es aceptar no enterarse de ese evento, y hay que decidir cuál es la señal que lo sustituye.

Según [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md):

Reproduce el fallo de la clase: **se amplía el equipo y la semana de guardia sigue igual de mala**. Pasa del escenario A al B. **Síntoma:** las noches por persona y año bajan de 99,0 a 33,0, pero quien está de guardia sigue teniendo semanas con 3 o más noches interrumpidas en el 82,7 % de los casos. **Hipótesis rivales:** (a) el equipo nuevo no tiene la formación; (b) el cambio actúa sobre otra medida. **Prueba:** compara las medidas por semana de guardia entre A y B: son idénticas (8,1 % y 82,7 %). **Causa:** el tamaño del equipo reparte semanas, no páginas. **Corrección:** reducir las páginas recortando el ruido.

## Ejemplo

Ejemplo de [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md) (sección «Caso conductor»):

La plataforma ya tiene alertas derivadas del presupuesto (`SE-P41-C006`), runbooks y guardia (`SE-P41-C007`) y política de presupuesto (`SE-P41-C013`). Ahora comprueba qué cuesta todo eso a quien responde. Recupera `SE-P41-C015`: el taller supone una persona con la cabeza despejada; esta clase explica cuántas noches llegan sin haber dormido. Cambia después una sola decisión, eliminar cinco alertas ruidosas, y observa cuántas noches y turnos se recuperan frente a ampliar el equipo.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md)) son:

- **La guardia sigue agotadora tras ampliar el equipo** — causa: se midió por persona y año, no por semana. Corrección: medir las dos y actuar sobre las páginas.
- **Despiertan alertas que no piden acción** — causa: páginas sin criterio de accionable. Corrección: revisar cada página y bajar o eliminar las que no lo son.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Una alerta ruidosa no pide acción, pero despierta igual. ([SE-P41-C014](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md))
- **Regresión:** una prueba que ejecuta ambos escenarios con la misma semilla y falla si el porcentaje de semanas con tres noches no baja al reducir las alertas ruidosas. ([SE-P41-C014](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md))

## Relación con otros conceptos

- **Prerrequisito:** [Página](../p/pagina.md).
- **Ver también:** [Noche interrumpida](../n/noche-interrumpida.md), [Página](../p/pagina.md), [Página accionable](../p/pagina-accionable.md), [Relevo](../r/relevo.md), [Rotación](../r/rotacion.md), [Secundario](../s/secundario.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P50-C011](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c011-taller-degradar-y-recuperar-un-modelo/README.md).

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

[↑ Glosario](../../README.md) · [← Alerta de varias ventanas](./alerta-de-varias-ventanas.md) · [Alertas por consumo →](./alertas-por-consumo.md)
