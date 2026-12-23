# Orden de volatilidad

[↑ Glosario](../../README.md) · [← Orden de resolución de métodos](./orden-de-resolucion-de-metodos.md) · [Orden e iteración →](./orden-e-iteracion.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** F — Calidad, seguridad y entrega · **Primera aparición:** [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md)

## Definición

Orden de recolección de evidencia, de lo que se pierde antes a lo que dura más.

Definición de trabajo de [SE-P38-C014 — Respuesta a incidentes de seguridad y análisis forense](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/README.md).

## Por qué importa

En [SE-P38-C014 — Respuesta a incidentes de seguridad y análisis forense](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/README.md), el tema «Orden de volatilidad» importa porque lo que se pierde primero se recoge primero.

## Cómo funciona

Según [SE-P38-C014 — Respuesta a incidentes de seguridad y análisis forense](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/README.md), en la sección «Orden de volatilidad»:

RFC 3227 recomienda recolectar primero lo que desaparece antes: registros de CPU y caché, tabla de procesos y de conexiones, memoria, archivos temporales, disco y, al final, registros remotos y copias. El mecanismo es que cada fuente tiene una vida útil: la tabla ARP se renueva en minutos, la memoria cambia con cada operación, los registros locales rotan, el disco dura. El experimento define 12 fuentes con vidas de 15 minutos a 7 días y tiempos de captura de 2 a 45 minutos.

**Cómo leer la figura.** Cada grupo es un retraso en empezar y cada barra un orden de recolección; la altura es cuántas de las doce fuentes se capturaron antes de perderse. El orden importa más cuanto antes se empieza. **Dónde deja de valer:** las vidas y los tiempos son supuestos; en la nube la memoria o el disco se capturan con una instantánea, y los tiempos son otros.

## Ejemplo

Caso medido en la sección «Orden de volatilidad» de [SE-P38-C014 — Respuesta a incidentes de seguridad y análisis forense](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/README.md):

RFC 3227 recomienda recolectar primero lo que desaparece antes: registros de CPU y caché, tabla de procesos y de conexiones, memoria, archivos temporales, disco y, al final, registros remotos y copias. El mecanismo es que cada fuente tiene una vida útil: la tabla ARP se renueva en minutos, la memoria cambia con cada operación, los registros locales rotan, el disco dura. El experimento define 12 fuentes con vidas de 15 minutos a 7 días y tiempos de captura de 2 a 45 minutos.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P38-C014 — Respuesta a incidentes de seguridad y análisis forense](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/README.md)) son:

- **Eventos en un orden imposible** — causa: relojes sin sincronizar. Corrección: sincronizar y estimar desfases; anotar el error.
- **Se reinicia el servidor y no queda evidencia** — causa: contención sin decisión de preservar. Corrección: aislar la red y capturar lo volátil primero.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P38-C014 — Respuesta a incidentes de seguridad y análisis forense](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica o jurídica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron cuatro experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con recuentos idénticos. No se analizó ningún incidente ni ningún registro reales, los minutos son simulados y las reglas, los desfases y las vidas de la evidencia los fijó el autor. La clase no sustituye el asesoramiento jurídico sobre notificación ni sobre admisibilidad de una prueba. El bloque continúa con el taller:

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P38-C002](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c002-identidad-autenticacion-y-sesiones/README.md), [SE-P38-C003](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c003-autorizacion-recursos-y-minimo-privilegio/README.md), [SE-P38-C009](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c009-vulnerabilidades-divulgacion-y-respuesta/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Evidencia](../e/evidencia.md), [Análisis posterior](../a/analisis-posterior.md), [Ancla de la cadena](../a/ancla-de-la-cadena.md), [Cadena de custodia](../c/cadena-de-custodia.md), [Contención](../c/contencion.md), [Correlación](../c/correlacion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P38-C014 — Respuesta a incidentes de seguridad y análisis forense](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [RFC 3227: Guidelines for Evidence Collection and Archiving](https://www.rfc-editor.org/rfc/rfc3227) — orden de volatilidad y custodia; autoridad: IETF (directrices informativas).
- [NIST SP 800-61 Rev. 3: Incident Response Recommendations and Considerations for Cybersecurity Risk Management](https://csrc.nist.gov/pubs/sp/800/61/r3/final) — ciclo de respuesta integrado en la gestión de riesgos; autoridad: NIST.
- [NIST SP 800-61 Rev. 2: Computer Security Incident Handling Guide](https://csrc.nist.gov/pubs/sp/800/61/r2/final) — fases clásicas de la respuesta; autoridad: NIST (edición anterior, útil como referencia histórica).
- [NIST SP 800-86: Guide to Integrating Forensic Techniques into Incident Response](https://csrc.nist.gov/pubs/sp/800/86/final) — recolección, examen, análisis e informe; autoridad: NIST.
- [NIST SP 800-92: Guide to Computer Security Log Management](https://csrc.nist.gov/pubs/sp/800/92/final) — gestión de registros y sincronización de relojes; autoridad: NIST.

---

[↑ Glosario](../../README.md) · [← Orden de resolución de métodos](./orden-de-resolucion-de-metodos.md) · [Orden e iteración →](./orden-e-iteracion.md)
