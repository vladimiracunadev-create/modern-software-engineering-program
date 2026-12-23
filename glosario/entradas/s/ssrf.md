# SSRF

[↑ Glosario](../../README.md) · [← Srcset](./srcset.md) · [Stack frame y alcance →](./stack-frame-y-alcance.md)

> **Tipo:** sigla · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md)

## Definición

Falsificación de solicitudes del lado del servidor; hacer que el servidor emita una petición a un destino que quien la pide no podría alcanzar.

Definición de trabajo de [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P03-C012 — Proyecto: servicio observable y tolerante a fallos de red](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c012-proyecto-servicio-observable-y-tolerante-a-fallos-de-red/README.md): Abuso que induce a un servidor a solicitar destinos no autorizados.

## Por qué importa

En [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md), el tema «SSRF (A10)» importa porque una validación de cadenas se evade con la misma dirección escrita de otra forma.

## Cómo funciona

Según [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md):

La lección práctica es declarar el alcance: una tabla que diga «A01, A03, A05, A06 y A10 medidas con casos; las demás por revisión» es más honesta que una columna de diez «cumple».

Según [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md):

La plataforma convierte su informe de auditoría en una tabla de casos: por cada categoría, la lista de casos de abuso, el recuento aceptado por la versión que corre y la fecha de la última ejecución. Los casos de control de acceso se generan a partir de la tabla de dueños (todos los pares persona-recurso ajenos), los de inyección recorren los puntos de la aplicación que construyen consultas, los de configuración son una comprobación diaria contra la plantilla, los de componentes salen de un SBOM contra los avisos y los de SSRF son una lista fija de direcciones que todo cambio en el módulo de descargas debe rechazar. La fila «cumple» solo se marca cuando el recuento de la versión que corre es cero y el residuo está escrito.

## Ejemplo

Ejemplo de [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md) (sección «Ejemplo profesional»):

La plataforma convierte su informe de auditoría en una tabla de casos: por cada categoría, la lista de casos de abuso, el recuento aceptado por la versión que corre y la fecha de la última ejecución. Los casos de control de acceso se generan a partir de la tabla de dueños (todos los pares persona-recurso ajenos), los de inyección recorren los puntos de la aplicación que construyen consultas, los de configuración son una comprobación diaria contra la plantilla, los de componentes salen de un SBOM contra los avisos y los de SSRF son una lista fija de direcciones que todo cambio en el módulo de descargas debe rechazar.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md)) son:

- **El informe dice «cumple» y el abuso funciona** — causa: se marca la categoría, no los casos. Corrección: una casilla por recuento de casos aceptados.
- **El documento de otra persona se lee con solo cambiar el número** — causa: se comprueba la sesión, no el dueño. Corrección: autorizar en el servidor por par persona-recurso.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron cuatro experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se probó ninguna aplicación ni servicio reales, los casos de abuso los escribió el autor y cinco de las diez categorías no se miden. La clase siguiente, `SE-P38-C012`, aplica el mismo método a la identidad federada, donde el abuso es una aserción manipulada;

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P03-C011](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c011-taller-seguir-una-peticion-de-extremo-a-extremo/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Alcance](../a/alcance.md), [Alcanzabilidad](../a/alcanzabilidad.md), [Archivo de bloqueo](../a/archivo-de-bloqueo.md), [Asignación masiva](../a/asignacion-masiva.md), [Backoff](../b/backoff.md), [Caso de abuso](../c/caso-de-abuso.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P03-C012 — Proyecto: servicio observable y tolerante a fallos de red](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c012-proyecto-servicio-observable-y-tolerante-a-fallos-de-red/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.

**También se usa en** (3 clases más lo mencionan; las que más):

[SE-P03-C003](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c003-ipv4-ipv6-subredes-rutas-y-nat/README.md), [SE-P38-C013](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c013-seguridad-en-la-nube/README.md), [SE-P47-C007](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c007-mcp-recursos-prompts-tools-y-confianza/README.md).

## Sinónimos y traducción

**Sinónimos, siglas y variantes que usa el programa:** «A10».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [A10:2021 Server-Side Request Forgery (SSRF)](https://owasp.org/Top10/A10_2021-Server-Side_Request_Forgery_%28SSRF%29/) — falsificación de solicitudes del lado del servidor; autoridad: OWASP.
- [OWASP API Security Top 10 (2023)](https://owasp.org/API-Security/editions/2023/en/0x11-t10/) — riesgos de API: objeto, propiedad, función y SSRF; autoridad: OWASP.
- [OWASP Top 10:2021](https://owasp.org/Top10/) — lista de diez categorías de riesgo de aplicaciones web y su metodología; autoridad: OWASP.
- [A01:2021 Broken Access Control](https://owasp.org/Top10/A01_2021-Broken_Access_Control/) — control de acceso roto: descripción, ejemplos y prevención; autoridad: OWASP.
- [A03:2021 Injection](https://owasp.org/Top10/A03_2021-Injection/) — inyección y consultas parametrizadas; autoridad: OWASP.

---

[↑ Glosario](../../README.md) · [← Srcset](./srcset.md) · [Stack frame y alcance →](./stack-frame-y-alcance.md)
