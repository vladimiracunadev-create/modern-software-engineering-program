# Página accionable

[↑ Glosario](../../README.md) · [← Página](./pagina.md) · [Página huérfana →](./pagina-huerfana.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** G — Operación, evolución y liderazgo · **Primera aparición:** [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md)

## Definición

Página que pide una acción humana urgente que ningún sistema hace solo.

Definición de trabajo de [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md).

## Por qué importa

La clase donde se define, [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md), existe con este propósito: la clase existe para que dejes de discutir la guardia con anécdotas («esta semana fue horrible») y empieces a dimensionarla con una simulación: cuántas páginas recibe cada persona, cuántas noches se interrumpen, cuántos turnos se sobrecargan y qué cambia al ampliar el equipo, recortar alertas ruidosas o añadir un secundario.

## Cómo funciona

Según [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md):

**Cómo leer la figura.** Cada barra es la suma de la atención de las páginas y media hora por cada noche interrumpida, por persona y año; la etiqueta añade cuántas páginas por año llegan a una persona ya ocupada. El secundario baja las esperas de 10,4 a 0,1 sin cambiar las horas perdidas. **Dónde deja de valer:** media hora para volver a dormirse y una mediana de 20 minutos por página accionable son supuestos; el cansancio acumulado y el impacto sobre la vida de las personas no se modelan.

Según [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md):

Traslada el experimento a otro de los dominios persistentes (por ejemplo, un servicio de reservas ficticio): cambia la tasa de páginas accionables, el ruido y el tamaño del equipo y conserva el procedimiento de medir noches, turnos, semanas de guardia y esperas. La transferencia está lograda cuando explicas qué dependía de la uniformidad de las páginas y qué es un principio general sobre reparto y reducción de páginas.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md):

La plataforma fija criterios escritos: no más de dos páginas por turno de 12 horas, no más de dos noches interrumpidas por semana de guardia y una semana de guardia como máximo cada seis. Revisa mensualmente cada página: si no fue accionable, se elimina, se baja a un aviso sin despertar o se deriva del consumo del presupuesto. Tiene un secundario para las semanas de despliegues grandes, no todo el año. Exige una nota de relevo con tres campos (qué ocurre, qué se probó, qué falta) para todo incidente abierto.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md)) son:

- **La guardia sigue agotadora tras ampliar el equipo** — causa: se midió por persona y año, no por semana. Corrección: medir las dos y actuar sobre las páginas.
- **Despiertan alertas que no piden acción** — causa: páginas sin criterio de accionable. Corrección: revisar cada página y bajar o eliminar las que no lo son.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- **Dónde deja de valer:** media hora para volver a dormirse y una mediana de 20 minutos por página accionable son supuestos; el cansancio acumulado y el impacto sobre la vida de las personas no se modelan. ([SE-P41-C014](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md))

## Relación con otros conceptos

- **Prerrequisito:** [Página](./pagina.md).
- **Ver también:** [Alerta ruidosa](../a/alerta-ruidosa.md), [Noche interrumpida](../n/noche-interrumpida.md), [Página](./pagina.md), [Relevo](../r/relevo.md), [Rotación](../r/rotacion.md), [Secundario](../s/secundario.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P41-C014 — Guardias y salud del equipo](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Google SRE Book: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — páginas accionables y urgentes; autoridad: Google (libro técnico, no norma).
- [Google SRE Book: Being On-Call](https://sre.google/sre-book/being-on-call/) — carga de la guardia, incidentes por turno y tamaño del equipo; autoridad: Google (libro técnico, no norma).
- [Google SRE Workbook: On-Call](https://sre.google/workbook/on-call/) — organización y evaluación de una rotación; autoridad: Google (libro técnico, no norma).
- [Google SRE Book: Eliminating Toil](https://sre.google/sre-book/eliminating-toil/) — carga operativa y tiempo de mejora; autoridad: Google (libro técnico, no norma).
- [Google SRE Workbook: Error Budget Policy](https://sre.google/workbook/error-budget-policy/) — presupuesto y presión de cambios; autoridad: Google (libro técnico, no norma).

---

[↑ Glosario](../../README.md) · [← Página](./pagina.md) · [Página huérfana →](./pagina-huerfana.md)
