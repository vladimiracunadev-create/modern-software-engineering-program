# Minimización

[↑ Glosario](../../README.md) · [← Minificación](./minificacion.md) · [Minimización de datos →](./minimizacion-de-datos.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md)

## Definición

La **minimización** (de datos) es el principio de recoger y conservar solo los datos necesarios para una finalidad declarada ([SE-P29-C010](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md)). [SE-P11-C005](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c005-telemetria-de-producto-y-consentimiento/README.md) lo aplica a la analítica de producto: recoger solo los datos, el tiempo y la granularidad que una decisión necesita. Depende de una **finalidad** escrita: sin ella no se puede decir qué es «necesario».

## Por qué importa

El dato que no se recoge no se puede filtrar, no hay que protegerlo, borrarlo ni responder por él ([SE-P29-C010](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md)). Reduce superficie de ataque, costo de cumplimiento y riesgo de uso indebido. Cambia una decisión de diseño de esquema: cada campo nuevo debe llegar con su razón.

## Cómo funciona

[SE-P29-C010](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md) parte de un **inventario** de datos personales: qué datos hay, para qué se recogen (finalidad), quién accede, cuánto tiempo se conservan y dónde viven: base, índices, cachés, respaldos, registros, exportaciones. Sobre ese inventario se pregunta si hace falta cada dato. La minimización opera en varias dimensiones:

- **qué** se recoge (¿fecha de nacimiento completa o un rango de edad?);
- **cuánto tiempo** se conserva (retención);
- **con qué granularidad** (agregado en lugar de evento individual, [SE-P11-C005](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c005-telemetria-de-producto-y-consentimiento/README.md));
- **dónde** se copia (cada copia es otro lugar que proteger).

El inventario es un artefacto vivo: se actualiza cada vez que cambia el esquema. En la plataforma de entregas, el correo es necesario para el acceso; la fecha de nacimiento completa quizá no, y un rango de edad podría bastar.

## Ejemplo

Antes: `usuarios(id, correo, fecha_nacimiento, direccion, telefono)`. Tras preguntar por la finalidad de cada campo, queda `usuarios(id, correo, rango_edad)` porque dirección y teléfono no tienen finalidad. Ilustración de un registro de finalidad:

```yaml
correo: { finalidad: acceso, retencion_dias: 365, acceso: [auth] }
rango_edad: { finalidad: segmentar avisos, retencion_dias: 180, acceso: [producto] }
```

## Errores y confusiones comunes

- **Recoger «por si acaso».** Sin finalidad no hay forma de justificar el dato; el costo de guardarlo existe aunque no se use.
- **Minimizar la tabla y olvidar las copias.** Cachés, respaldos, registros y exportaciones conservan el dato ([SE-P29-C010](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md)).
- **Confundir minimización con anonimización.** Minimizar es recoger menos; anonimizar es transformar lo recogido.

## Límites y cuándo no aplica

La minimización exige una finalidad concreta, y algunas obligaciones legales exigen conservar más de lo que el producto necesita; esas decisiones requieren asesoría. No es una regla «menos es siempre mejor»: recoger lo necesario para detectar abuso o auditar puede ser una finalidad legítima. Y reducir la granularidad puede impedir análisis posteriores: hay que decidirlo conscientemente.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P02-C004](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md), [SE-P02-C007](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c007-variables-de-entorno-configuracion-y-secretos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Granularidad](../g/granularidad.md), [Consentimiento](../c/consentimiento.md), [Correlación](../c/correlacion.md), [Defectos introducidos](../d/defectos-introducidos.md), [Evento](../e/evento.md), [Evento de telemetría](../e/evento-de-telemetria.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P02-C009 — Logs del sistema y diagnóstico de fallos](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c009-logs-del-sistema-y-diagnostico-de-fallos/README.md) — [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md), Sistemas operativos, terminal y automatización base.
- [SE-P11-C005 — Telemetría de producto y consentimiento](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c005-telemetria-de-producto-y-consentimiento/README.md) — [Parte 11](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/README.md), Economía, métricas y decisiones de producto.
- [SE-P29-C010 — Privacidad, retención y ciclo de vida del dato](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.

**También se usa en** (28 clases más lo mencionan; las que más):

[SE-P10-C009](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c009-etica-del-descubrimiento-y-proteccion-de-participantes/README.md), [SE-P38-C007](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c007-privacidad-por-diseno-y-minimizacion/README.md), [SE-P46-C010](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c010-privacidad-propiedad-intelectual-y-codigo-inseguro/README.md), [SE-P03-C010](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c010-captura-medicion-y-diagnostico-de-trafico/README.md), [SE-P11-C004](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c004-metricas-de-adopcion-retencion-y-tarea-util/README.md), [SE-P38-C008](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/README.md), [SE-P02-C012](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c012-proyecto-kit-de-diagnostico-multiplataforma/README.md), [SE-P24-C007](../../../classes/part-24-software-especializado-y-dominios/se-p24-c007-salud-datos-sensibles-y-sistemas-regulados/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Reglamento (UE) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj) — principios de minimización, limitación del plazo y supresión; autoridad: texto oficial de la Unión Europea.
- [Microsoft Learn — Event Logging](https://learn.microsoft.com/windows/win32/eventlog/event-logging) — documenta el comportamiento de Windows o PowerShell que se compara con el contrato POSIX.
- [systemd — journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html) — define ciclo de vida, supervisión o consulta de eventos en systemd.
- [Apple Developer — Logging](https://developer.apple.com/documentation/os/logging) — delimita el contrato técnico que debe cumplirse al usar logs como observaciones parciales que deben correlacionarse con reloj, contexto y causalidad.
- [OpenTelemetry — Logs data model](https://opentelemetry.io/docs/specs/otel/logs/data-model/) — delimita el contrato técnico que debe cumplirse al usar logs como observaciones parciales que deben correlacionarse con reloj, contexto y causalidad.

---

[↑ Glosario](../../README.md) · [← Minificación](./minificacion.md) · [Minimización de datos →](./minimizacion-de-datos.md)
