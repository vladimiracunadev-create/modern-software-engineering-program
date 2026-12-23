# Muestreo selectivo

[↑ Glosario](../../README.md) · [← Muestreo de cola](./muestreo-de-cola.md) · [Muestreo y saturación →](./muestreo-y-saturacion.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** G — Operación, evolución y liderazgo · **Primera aparición:** [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md)

## Definición

Descartar eventos con una probabilidad que depende de su clase (error, lenta, normal).

Definición de trabajo de [SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md).

## Por qué importa

La clase donde se define, [SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md), existe con este propósito: la clase existe para que dejes de tratar la telemetría como un bien gratuito que siempre conviene aumentar y la trates como un presupuesto: series, bytes, retención y muestreo se pueden calcular antes de desplegar, y cada recorte tiene un precio en incidentes que dejan de ser detectables.

## Cómo funciona

Según [SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md):

Un registro por incidente suele costar más que una muestra de métrica, y los registros dominan la factura. El muestreo **uniforme** descarta cada evento con la misma probabilidad, y por eso un incidente que genera pocos eventos relevantes (un cliente pequeño, un error raro) deja menos evidencia que el mínimo que hace falta para detectarlo. El muestreo **selectivo** decide por la clase del evento: conserva todos los errores y todas las lentitudes, y muestrea el resto con una fracción pequeña. Cuesta algo más y conserva lo que un diagnóstico necesita. La causa de la diferencia es que los eventos relevantes para un incidente son una fracción mínima del total, y el muestreo uniforme los reduce con la misma proporción que al ruido.

Según [SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md):

La plataforma fija una regla: toda métrica nueva declara sus etiquetas y su número máximo de series, y una revisión rechaza las que superan 10 000. Los identificadores de estudiante y de entrega van a los registros y a las trazas, no a las métricas. Las métricas guardan media, máximo y p99 por minuto durante 15 días y solo medias por hora después. Los registros usan muestreo selectivo (todo error, toda petición de más de un segundo y el 0,1 % del resto) y una comprobación de coherencia periódica de las calificaciones cubre los resultados incorrectos que ningún registro ve. Compara esta organización con la original en tres casos: un cliente pequeño que falla, un pico de dos minutos y una nueva etiqueta pedida por soporte.

## Ejemplo

Ejemplo de [SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md) (sección «Ejemplo profesional»):

La plataforma fija una regla: toda métrica nueva declara sus etiquetas y su número máximo de series, y una revisión rechaza las que superan 10 000. Los identificadores de estudiante y de entrega van a los registros y a las trazas, no a las métricas. Las métricas guardan media, máximo y p99 por minuto durante 15 días y solo medias por hora después. Los registros usan muestreo selectivo (todo error, toda petición de más de un segundo y el 0,1 % del resto) y una comprobación de coherencia periódica de las calificaciones cubre los resultados incorrectos que ningún registro ve.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md)) son:

- **La factura se triplica sin más tráfico** — causa: etiqueta de alta cardinalidad. Corrección: quitar la etiqueta de la métrica y llevar el valor al registro o a la traza.
- **Los picos cortos ya no disparan alertas** — causa: agregación por media con ventana larga. Corrección: guardar el máximo y percentiles, y alertar sobre ellos.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md)) son: Las definiciones son operativas para la API de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió ningún almacén ni ninguna factura reales; los bytes, los tamaños de incidente y los umbrales son supuestos del autor. El bloque continúa con `SE-P41-C013`, que pasa del costo de los datos al costo del tiempo de las personas, y después con el taller `SE-P41-C015`.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P41-C003](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c003-metricas-dimensiones-y-cardinalidad/README.md), [SE-P41-C011](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Evento](../e/evento.md), [Agregación](../a/agregacion.md), [Cardinalidad](../c/cardinalidad.md), [Evento relevante](../e/evento-relevante.md), [Retención](../r/retencion.md), [Serie temporal](../s/serie-temporal.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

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

[↑ Glosario](../../README.md) · [← Muestreo de cola](./muestreo-de-cola.md) · [Muestreo y saturación →](./muestreo-y-saturacion.md)
