# Evento relevante

[↑ Glosario](../../README.md) · [← Evento privilegiado](./evento-privilegiado.md) · [Evento tardío →](./evento-tardio.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** G — Operación, evolución y liderazgo · **Primera aparición:** [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md)

## Definición

Evento que prueba un incidente concreto y que hace falta para detectarlo.

Definición de trabajo de [SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md).

## Por qué importa

La clase donde se define, [SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md), existe con este propósito: la clase existe para que dejes de tratar la telemetría como un bien gratuito que siempre conviene aumentar y la trates como un presupuesto: series, bytes, retención y muestreo se pueden calcular antes de desplegar, y cada recorte tiene un precio en incidentes que dejan de ser detectables.

## Cómo funciona

Según [SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md):

Un registro por incidente suele costar más que una muestra de métrica, y los registros dominan la factura. El muestreo **uniforme** descarta cada evento con la misma probabilidad, y por eso un incidente que genera pocos eventos relevantes (un cliente pequeño, un error raro) deja menos evidencia que el mínimo que hace falta para detectarlo. El muestreo **selectivo** decide por la clase del evento: conserva todos los errores y todas las lentitudes, y muestrea el resto con una fracción pequeña. Cuesta algo más y conserva lo que un diagnóstico necesita. La causa de la diferencia es que los eventos relevantes para un incidente son una fracción mínima del total, y el muestreo uniforme los reduce con la misma proporción que al ruido.

Según [SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md):

Reproduce el fallo de la clase: **un recorte que ahorra y deja ciego**. Activa el muestreo uniforme al 1 % y reproduce la falla de un cliente pequeño. **Síntoma:** el cliente reporta fallos sostenidos y los registros guardados no tienen suficientes eventos para comprobarlo (0 de 100 incidentes detectados en el modelo). **Hipótesis rivales:** (a) el cliente se equivoca; (b) los registros que lo probarían se descartaron. **Prueba:** cuenta los eventos de su cuenta antes y después del muestreo; con 800 eventos relevantes y una probabilidad del 1 % quedan unos 8, menos de los 20 necesarios. **Causa:** el muestreo trata igual un error que un éxito. **Corrección:** conservar todos los errores.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md):

La plataforma fija una regla: toda métrica nueva declara sus etiquetas y su número máximo de series, y una revisión rechaza las que superan 10 000. Los identificadores de estudiante y de entrega van a los registros y a las trazas, no a las métricas. Las métricas guardan media, máximo y p99 por minuto durante 15 días y solo medias por hora después.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md)) son:

- **La factura se triplica sin más tráfico** — causa: etiqueta de alta cardinalidad. Corrección: quitar la etiqueta de la métrica y llevar el valor al registro o a la traza.
- **Los picos cortos ya no disparan alertas** — causa: agregación por media con ventana larga. Corrección: guardar el máximo y percentiles, y alertar sobre ellos.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Se simulan **100 incidentes** de cada uno de cinco tipos, cada uno de 200 000 eventos, y se considera detectable el que deja al menos 20 eventos relevantes guardados. ([SE-P41-C012](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P41-C003](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c003-metricas-dimensiones-y-cardinalidad/README.md), [SE-P41-C011](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Evento](./evento.md), [Incidente](../i/incidente.md), [Agregación](../a/agregacion.md), [Cardinalidad](../c/cardinalidad.md), [Muestreo selectivo](../m/muestreo-selectivo.md), [Retención](../r/retencion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P00-C007](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c007-calidad-interna-externa-y-calidad-en-uso/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Prometheus: prácticas de instrumentación](https://prometheus.io/docs/practices/instrumentation/) — etiquetas y cardinalidad; autoridad: proyecto Prometheus (CNCF).
- [Prometheus: nombres y etiquetas](https://prometheus.io/docs/practices/naming/) — cada combinación de etiquetas es una serie; autoridad: proyecto Prometheus.
- [Google SRE Book: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — pocas señales útiles y costo de mantenimiento; autoridad: Google (libro técnico, no norma).
- [Google SRE Workbook: Implementing SLOs](https://sre.google/workbook/implementing-slos/) — agregación y ventanas; autoridad: Google (libro técnico, no norma).
- [OpenTelemetry: muestreo](https://opentelemetry.io/docs/concepts/sampling/) — reducir volumen conservando lo valioso; autoridad: proyecto OpenTelemetry.

---

[↑ Glosario](../../README.md) · [← Evento privilegiado](./evento-privilegiado.md) · [Evento tardío →](./evento-tardio.md)
