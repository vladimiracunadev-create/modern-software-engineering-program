# Caso de abuso

[↑ Glosario](../../README.md) · [← Caso coherente](./caso-coherente.md) · [Caso de seguridad →](./caso-de-seguridad.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** F — Calidad, seguridad y entrega · **Primera aparición:** [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md)

## Definición

Entrada o secuencia de acciones que debería ser rechazada y que se escribe para comprobar un control.

Definición de trabajo de [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P38-C008 — Secure SDLC, abuso y pruebas negativas](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/README.md): Descripción de cómo alguien con mala intención podría usar una funcionalidad prevista para dañar el sistema o a otras personas.

## Por qué importa

La clase donde se define, [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md), existe con este propósito: la clase existe para que dejes de usar la lista OWASP Top 10 como un cartel de diez nombres y la uses como un instrumento: para cada categoría debes poder escribir los casos de abuso concretos, ejecutarlos contra la versión vulnerable y contra la corregida, y contar cuántos acepta cada una.

## Cómo funciona

Según [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md):

Los casos del experimento son todos los pares persona-documento ajenos (36 por cada una de tres operaciones), tres rutas de administración probadas por cuatro personas sin rol (12) y dos campos peligrosos por persona (8): 128 casos de abuso. El límite: la regla «dueño o administrador» es la más simple posible; los permisos compartidos, delegados y por organización crean casos que este modelo no tiene (`SE-P38-C003`).

Según [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md):

La plataforma convierte su informe de auditoría en una tabla de casos: por cada categoría, la lista de casos de abuso, el recuento aceptado por la versión que corre y la fecha de la última ejecución. Los casos de control de acceso se generan a partir de la tabla de dueños (todos los pares persona-recurso ajenos), los de inyección recorren los puntos de la aplicación que construyen consultas, los de configuración son una comprobación diaria contra la plantilla, los de componentes salen de un SBOM contra los avisos y los de SSRF son una lista fija de direcciones que todo cambio en el módulo de descargas debe rechazar. La fila «cumple» solo se marca cuando el recuento de la versión que corre es cero y el residuo está escrito.

## Ejemplo

Ejemplo de [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md) (sección «Ejemplo profesional»):

La plataforma convierte su informe de auditoría en una tabla de casos: por cada categoría, la lista de casos de abuso, el recuento aceptado por la versión que corre y la fecha de la última ejecución. Los casos de control de acceso se generan a partir de la tabla de dueños (todos los pares persona-recurso ajenos), los de inyección recorren los puntos de la aplicación que construyen consultas, los de configuración son una comprobación diaria contra la plantilla, los de componentes salen de un SBOM contra los avisos y los de SSRF son una lista fija de direcciones que todo cambio en el módulo de descargas debe rechazar.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Los incidentes se repiten** — causa: el aprendizaje no vuelve al catálogo. Corrección: cada incidente añade un caso de abuso y una prueba. ([SE-P38-C008](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Los casos del experimento son todos los pares persona-documento ajenos (36 por cada una de tres operaciones), tres rutas de administración probadas por cuatro personas sin rol (12) y dos campos peligrosos por persona (8): 128 casos de abuso. ([SE-P38-C011](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P38-C007](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c007-privacidad-por-diseno-y-minimizacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Control](./control.md), [Intención](../i/intencion.md), [Secuencia](../s/secuencia.md), [Alcanzabilidad](../a/alcanzabilidad.md), [Análisis estático](../a/analisis-estatico.md), [Archivo de bloqueo](../a/archivo-de-bloqueo.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P38-C008 — Secure SDLC, abuso y pruebas negativas](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.
- [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.

**También se usa en** (4 clases más lo mencionan; las que más):

[SE-P38-C009](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c009-vulnerabilidades-divulgacion-y-respuesta/README.md), [SE-P20-C015](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-pruebas-de-api/README.md), [SE-P38-C015](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c015-taller-explotar-y-reparar-un-control-aparente/README.md), [SE-P38-C001](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c001-principios-de-seguridad-y-modelos-de-amenaza/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [OWASP Abuse Case Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Abuse_Case_Cheat_Sheet.html) — casos de abuso; autoridad: OWASP.
- [OWASP Top 10:2021](https://owasp.org/Top10/) — lista de diez categorías de riesgo de aplicaciones web y su metodología; autoridad: OWASP.
- [A01:2021 Broken Access Control](https://owasp.org/Top10/A01_2021-Broken_Access_Control/) — control de acceso roto: descripción, ejemplos y prevención; autoridad: OWASP.
- [A03:2021 Injection](https://owasp.org/Top10/A03_2021-Injection/) — inyección y consultas parametrizadas; autoridad: OWASP.
- [A05:2021 Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/) — configuración insegura; autoridad: OWASP.

---

[↑ Glosario](../../README.md) · [← Caso coherente](./caso-coherente.md) · [Caso de seguridad →](./caso-de-seguridad.md)
