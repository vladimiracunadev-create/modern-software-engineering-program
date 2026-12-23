# Incidente de seguridad

[↑ Glosario](../../README.md) · [← Incidente](./incidente.md) · [Inclusión →](./inclusion.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** F — Calidad, seguridad y entrega · **Primera aparición:** [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md)

## Definición

Evento o conjunto de eventos que compromete o amenaza la confidencialidad, integridad o disponibilidad de un sistema o de sus datos.

Definición de trabajo de [SE-P38-C014 — Respuesta a incidentes de seguridad y análisis forense](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/README.md).

## Por qué importa

La clase donde se define, [SE-P38-C014 — Respuesta a incidentes de seguridad y análisis forense](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/README.md), existe con este propósito: la clase existe para que dejes de tratar un incidente como una emergencia que se resuelve con valentía y lo trates como un proceso con decisiones medibles: qué se detecta y cuándo, cuánto daño se acumula hasta que se contiene, qué evidencia se pierde si se actúa en un orden u otro y qué se puede afirmar después sin que nadie pueda cuestionar la cadena de la prueba.

## Cómo funciona

[SE-P38-C014 — Respuesta a incidentes de seguridad y análisis forense](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica o jurídica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P38-C014 — Respuesta a incidentes de seguridad y análisis forense](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/README.md):

La plataforma sincroniza los relojes de sus seis fuentes con un servicio de hora común y alerta si el desfase supera un segundo. Define cuatro reglas de detección (fuerza bruta con éxito, ubicación nueva, descarga masiva, cambio de privilegios), permite bloquear una cuenta automáticamente con una alerta de alta confianza y exige revisión humana dentro de la hora.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P38-C014 — Respuesta a incidentes de seguridad y análisis forense](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/README.md)) son:

- **Eventos en un orden imposible** — causa: relojes sin sincronizar. Corrección: sincronizar y estimar desfases; anotar el error.
- **Se reinicia el servidor y no queda evidencia** — causa: contención sin decisión de preservar. Corrección: aislar la red y capturar lo volátil primero.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P38-C014 — Respuesta a incidentes de seguridad y análisis forense](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica o jurídica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron cuatro experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con recuentos idénticos. No se analizó ningún incidente ni ningún registro reales, los minutos son simulados y las reglas, los desfases y las vidas de la evidencia los fijó el autor. La clase no sustituye el asesoramiento jurídico sobre notificación ni sobre admisibilidad de una prueba. El bloque continúa con el taller:

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P38-C002](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c002-identidad-autenticacion-y-sesiones/README.md), [SE-P38-C003](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c003-autorizacion-recursos-y-minimo-privilegio/README.md), [SE-P38-C009](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c009-vulnerabilidades-divulgacion-y-respuesta/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Conjunto](../c/conjunto.md), [Disponibilidad](../d/disponibilidad.md), [Evento](../e/evento.md), [Análisis posterior](../a/analisis-posterior.md), [Ancla de la cadena](../a/ancla-de-la-cadena.md), [Cadena de custodia](../c/cadena-de-custodia.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P38-C014 — Respuesta a incidentes de seguridad y análisis forense](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.

**También se usa en** (8 clases más lo mencionan; las que más):

[SE-P38-C013](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c013-seguridad-en-la-nube/README.md), [SE-P38-C015](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c015-taller-explotar-y-reparar-un-control-aparente/README.md), [SE-P17-C007](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c007-runbooks-playbooks-y-documentacion-operacional/README.md), [SE-P28-C006](../../../classes/part-28-estilos-arquitectonicos/se-p28-c006-multi-tenancy-y-aislamiento/README.md), [SE-P33-C011](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c011-taller-desplegar-y-destruir-un-entorno-seguro/README.md), [SE-P34-C001](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c001-que-hace-distinto-a-un-producto-saas/README.md), [SE-P41-C008](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c008-gestion-de-incidentes-y-comunicacion/README.md), [SE-P49-C012](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c012-proyecto-sistema-con-llm-evaluado-y-operable/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [NIST SP 800-61 Rev. 3: Incident Response Recommendations and Considerations for Cybersecurity Risk Management](https://csrc.nist.gov/pubs/sp/800/61/r3/final) — ciclo de respuesta integrado en la gestión de riesgos; autoridad: NIST.
- [NIST SP 800-61 Rev. 2: Computer Security Incident Handling Guide](https://csrc.nist.gov/pubs/sp/800/61/r2/final) — fases clásicas de la respuesta; autoridad: NIST (edición anterior, útil como referencia histórica).
- [NIST SP 800-86: Guide to Integrating Forensic Techniques into Incident Response](https://csrc.nist.gov/pubs/sp/800/86/final) — recolección, examen, análisis e informe; autoridad: NIST.
- [RFC 3227: Guidelines for Evidence Collection and Archiving](https://www.rfc-editor.org/rfc/rfc3227) — orden de volatilidad y custodia; autoridad: IETF (directrices informativas).
- [NIST SP 800-92: Guide to Computer Security Log Management](https://csrc.nist.gov/pubs/sp/800/92/final) — gestión de registros y sincronización de relojes; autoridad: NIST.

---

[↑ Glosario](../../README.md) · [← Incidente](./incidente.md) · [Inclusión →](./inclusion.md)
