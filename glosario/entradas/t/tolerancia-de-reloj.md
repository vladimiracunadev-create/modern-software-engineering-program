# Tolerancia de reloj

[↑ Glosario](../../README.md) · [← Tolerancia](./tolerancia.md) · [Tope de concurrencia →](./tope-de-concurrencia.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** F — Calidad, seguridad y entrega · **Primera aparición:** [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md)

## Definición

Margen que el verificador concede a la diferencia entre relojes al comprobar vigencia.

Definición de trabajo de [SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md).

## Por qué importa

En [SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md), el tema «Tolerancia de reloj» importa porque compensa relojes desajustados a costa de una ventana mayor.

## Cómo funciona

Según [SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md), en la sección «Tolerancia de reloj»:

El proveedor y tu aplicación no comparten reloj. Con relojes bien sincronizados (desviación de 1 s) y una aserción de 60 s de vida, la tolerancia 0 rechaza el 1,4 % de inicios legítimos y con 30 s de tolerancia el 0,02 %. Con relojes desajustados (desviación de 45 s) y vida de 60 s, la tolerancia 0 rechaza el 56,4 %, 30 s todavía el 24,8 % y 120 s el 0,3 %; con vida de 300 s, el 44,4 %, el 21,7 % y el 0,3 %. La ventana en que una aserción robada sirve es la vida más el doble de la tolerancia: 300 s para vida 60 s y tolerancia 120 s, y 540 s para vida 300 s y tolerancia 120 s.

**Cómo leer la figura.** El eje horizontal es la tolerancia y el vertical el porcentaje de rechazos legítimos. La línea de relojes sincronizados casi no se mueve; las de relojes desajustados bajan de golpe entre 30 y 120 s. **Dónde deja de valer:** desviación normal y demora log-normal con parámetros supuestos por el autor; los productos reales traen tolerancias por defecto distintas y la demora de una persona real puede ser mayor.

## Ejemplo

Caso medido en la sección «Tolerancia de reloj» de [SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md):

El proveedor y tu aplicación no comparten reloj. Con relojes bien sincronizados (desviación de 1 s) y una aserción de 60 s de vida, la tolerancia 0 rechaza el 1,4 % de inicios legítimos y con 30 s de tolerancia el 0,02 %. Con relojes desajustados (desviación de 45 s) y vida de 60 s, la tolerancia 0 rechaza el 56,4 %, 30 s todavía el 24,8 % y 120 s el 0,3 %; con vida de 300 s, el 44,4 %, el 21,7 % y el 0,3 %.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md)) son:

- **Entra una persona desde otra aplicación** — causa: no se comprueba la audiencia. Corrección: comparar audiencia y destinatario con la configuración.
- **Un token de otro inquilino abre sesión** — causa: no se compara `iss`. Corrección: fijar el emisor por inquilino.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con las especificaciones enlazadas al final. Se ejecutó un laboratorio sintético con salidas idénticas en Windows y Ubuntu (WSL2). No se probó ningún proveedor ni biblioteca reales, la firma es un HMAC modelado y las tres configuraciones las definió el autor; PKCE, el robo de una sesión ya creada y la canonicalización de XML quedan fuera. El bloque continúa con `SE-P38-C013`, donde las identidades federadas se convierten en permisos sobre recursos de nube.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C011](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md), [SE-P38-C002](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c002-identidad-autenticacion-y-sesiones/README.md), [SE-P38-C003](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c003-autorizacion-recursos-y-minimo-privilegio/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Margen](../m/margen.md), [Verificador](../v/verificador.md), [Vigencia](../v/vigencia.md), [Aserción](../a/asercion.md), [Audiencia](../a/audiencia.md), [Confusión de algoritmo](../c/confusion-de-algoritmo.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [OASIS: Assertions and Protocols for SAML V2.0 (Core)](https://docs.oasis-open.org/security/saml/v2.0/saml-core-2.0-os.pdf) — aserción, condiciones, destinatario e `InResponseTo`; autoridad: OASIS.
- [OASIS: Security and Privacy Considerations for SAML V2.0](https://docs.oasis-open.org/security/saml/v2.0/saml-sec-consider-2.0-os.pdf) — reproducción de mensajes y comprobación de destinatario y audiencia; autoridad: OASIS.
- [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) — ID token, reclamaciones y validación por el cliente; autoridad: OpenID Foundation.
- [RFC 8725: JSON Web Token Best Current Practices](https://www.rfc-editor.org/rfc/rfc8725) — algoritmos permitidos, `none` y validación de emisor y audiencia; autoridad: IETF.
- [RFC 9700: OAuth 2.0 Security Best Current Practice](https://www.rfc-editor.org/rfc/rfc9700) — comparación exacta de `redirect_uri`, PKCE y códigos de un solo uso; autoridad: IETF.

---

[↑ Glosario](../../README.md) · [← Tolerancia](./tolerancia.md) · [Tope de concurrencia →](./tope-de-concurrencia.md)
