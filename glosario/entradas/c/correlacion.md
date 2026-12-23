# Correlación

[↑ Glosario](../../README.md) · [← Corrección total](./correccion-total.md) · [Correlación entre comprobaciones →](./correlacion-entre-comprobaciones.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md)

## Definición

En el programa, **correlación** es la relación explícita entre señales de una operación ([SE-P02-C009](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c009-logs-del-sistema-y-diagnostico-de-fallos/README.md)): lo que permite unir líneas de registro, métricas y trazas que pertenecen al mismo evento. [SE-P03-C010](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c010-captura-medicion-y-diagnostico-de-trafico/README.md) la matiza como el vínculo entre señales que podrían pertenecer al mismo evento. Es distinta de la correlación estadística y, sobre todo, no es causalidad.

## Por qué importa

Un sistema distribuido produce mucho registro, pero sin un identificador común nadie sabe qué líneas pertenecen a qué petición. El diagnóstico se vuelve adivinanza, y con dos ejecuciones simultáneas la ambigüedad es total ([SE-P02-C009](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c009-logs-del-sistema-y-diagnostico-de-fallos/README.md)). Cambia la decisión de qué se registra: eventos estables con un identificador de operación, no frases libres.

## Cómo funciona

Según [SE-P41-C002](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c002-logs-estructurados-y-correlacion/README.md), una petición de entrega atraviesa la pasarela, la API, la cola, un trabajador y el almacenamiento, y cada uno escribe sus líneas. Para unirlas, cada servicio debe:

1. **recibir** el identificador en la petición entrante;
2. **incluirlo** en todas las líneas que escriba;
3. **copiarlo** a toda llamada saliente (cabecera HTTP o propiedad del mensaje en la cola).

El estándar `traceparent` de W3C Trace Context fija un formato para esto y las bibliotecas de trazado lo hacen solas en HTTP; en una cola o un grupo de hilos hay que hacerlo explícitamente, y es donde se rompe. Cuando falta el identificador, [SE-P03-C010](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c010-captura-medicion-y-diagnostico-de-trafico/README.md) recuerda la trampa contraria: agrupar señales por coincidencia temporal y atribuirles causa.

## Ejemplo

Dos entregas simultáneas escriben «guardado» y «error de red». Sin identificador, no se sabe qué error corresponde a qué entrega. Con él:

```json
{"evento": "guardado", "operacion": "a1b2", "t": "12:00:01"}
{"evento": "error_red", "operacion": "c3d4", "t": "12:00:01"}
```

## Errores y confusiones comunes

- **Mucho registro sin relacionar eventos.** Causa: faltan identificadores y estructura; corrección: eventos estables y correlación por operación ([SE-P02-C009](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c009-logs-del-sistema-y-diagnostico-de-fallos/README.md)).
- **Atribuir causa por coincidencia temporal.** Causa: la correlación no es causalidad; corrección: plantear una hipótesis con predicción y una intervención ([SE-P03-C010](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c010-captura-medicion-y-diagnostico-de-trafico/README.md)).
- **Perder el identificador en el salto asíncrono.** Cola o pool de hilos que no lo propagan ([SE-P41-C002](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c002-logs-estructurados-y-correlacion/README.md)).

## Límites y cuándo no aplica

La correlación aproxima relaciones; no demuestra causalidad por sí sola ([SE-P02-C009](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c009-logs-del-sistema-y-diagnostico-de-fallos/README.md)). Un identificador único une señales de una operación, pero no explica por qué falló. En sistemas sin red ni concurrencia, un registro secuencial basta. Y el estándar `traceparent` resuelve el formato, no la disciplina de propagarlo en cada salto.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P02-C004](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md), [SE-P02-C007](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c007-variables-de-entorno-configuracion-y-secretos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Evento](../e/evento.md), [Operación](../o/operacion.md), [Relación](../r/relacion.md), [Alcance](../a/alcance.md), [Diagnóstico](../d/diagnostico.md), [Garantía](../g/garantia.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P02-C009 — Logs del sistema y diagnóstico de fallos](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c009-logs-del-sistema-y-diagnostico-de-fallos/README.md) — [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md), Sistemas operativos, terminal y automatización base.
- [SE-P03-C010 — Captura, medición y diagnóstico de tráfico](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c010-captura-medicion-y-diagnostico-de-trafico/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P38-C014 — Respuesta a incidentes de seguridad y análisis forense](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.
- [SE-P41-C002 — Logs estructurados y correlación](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c002-logs-estructurados-y-correlacion/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

**También se usa en** (58 clases más lo mencionan; las que más):

[SE-P31-C010](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c010-observabilidad-y-seguridad-de-integraciones/README.md), [SE-P15-C008](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c008-definition-of-ready-done-y-aceptacion/README.md), [SE-P35-C011](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c011-taller-demostrar-que-una-prueba-detecta-defectos/README.md), [SE-P03-C011](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c011-taller-seguir-una-peticion-de-extremo-a-extremo/README.md), [SE-P11-C002](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c002-costos-de-construccion-operacion-y-oportunidad/README.md), [SE-P26-C007](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c007-enterprise-integration-patterns-como-lenguaje-comun/README.md), [SE-P31-C002](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c002-mensajes-eventos-comandos-y-documentos/README.md), [SE-P11-C003](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c003-resultados-outputs-actividad-y-vanity-metrics/README.md).

**Aparece en los casos de estudio:** [Therac-25](../../../casos/fallo/therac-25.md), [Post Office Horizon](../../../casos/fallo/post-office-horizon.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [OpenTelemetry: modelo de datos de registros](https://opentelemetry.io/docs/specs/otel/logs/data-model/) — campos de un registro y su relación con trazas; autoridad: especificación de OpenTelemetry.
- [W3C Trace Context](https://www.w3.org/TR/trace-context/) — formato de `traceparent`; autoridad: Recomendación del W3C.
- [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339) — formato de fecha y hora; autoridad: IETF.
- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) — qué registrar y qué no; autoridad: proyecto OWASP.
- [Python: logging](https://docs.python.org/3/library/logging.html) — módulo usado en el ejemplo mínimo; autoridad: documentación de Python.

---

[↑ Glosario](../../README.md) · [← Corrección total](./correccion-total.md) · [Correlación entre comprobaciones →](./correlacion-entre-comprobaciones.md)
