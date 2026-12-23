# Proveedor de identidad

[↑ Glosario](../../README.md) · [← Prototipo y pregunta](./prototipo-y-pregunta.md) · [Proveedor de PowerShell →](./proveedor-de-powershell.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** F — Calidad, seguridad y entrega · **Primera aparición:** [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md)

## Definición

Sistema que autentica a las personas y emite aserciones o tokens.

Definición de trabajo de [SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md).

## Por qué importa

La clase donde se define, [SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md), existe con este propósito: la clase existe para que dejes de tratar el inicio de sesión federado como una caja que «ya viene resuelta» por el proveedor de identidad y lo trates como una frontera de confianza que tu aplicación debe verificar.

## Cómo funciona

Según [SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md):

Una **aserción** es un documento del proveedor de identidad que afirma «este sujeto se autenticó» y lo acota con condiciones: quién la emite (`Issuer`), para quién (`AudienceRestriction`), a qué dirección debe entregarse (`Recipient`), entre qué instantes vale (`NotBefore`, `NotOnOrAfter`) y a qué solicitud responde (`InResponseTo`). La causa de los abusos es que cada condición es opcional para el código que verifica: si no se comprueba, el documento sigue pareciendo válido. En el laboratorio, la configuración ingenua comprueba la firma si existe y toma el sujeto de la aserción; la media añade audiencia y caducidad; la estricta comprueba todo y marca cada identificador como usado. El límite es que una aserción correcta solo afirma que hubo una autenticación; qué puede hacer la persona lo decide la autorización de `SE-P38-C003`.

## Ejemplo

Ejemplo de [SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md) (sección «Caso conductor»):

La plataforma de entregas acepta cuentas de tres instituciones y de un proveedor de identidad compartido entre inquilinos (`SE-P38-C002`). Cada comprobación del verificador estricto responde a un incidente posible: la audiencia, a la aserción de otra aplicación; el emisor, al token de otro inquilino; el cache de usados, a la reproducción. Cambia una sola decisión, aceptar flujos iniciados por el proveedor, y revisa qué comprobaciones pasan a ser la única defensa. Relaciona el resultado con la autorización por recurso de `SE-P38-C003`: una identidad correcta no concede por sí sola ningún permiso.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md)) son:

- **Entra una persona desde otra aplicación** — causa: no se comprueba la audiencia. Corrección: comparar audiencia y destinatario con la configuración.
- **Un token de otro inquilino abre sesión** — causa: no se compara `iss`. Corrección: fijar el emisor por inquilino.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con las especificaciones enlazadas al final. Se ejecutó un laboratorio sintético con salidas idénticas en Windows y Ubuntu (WSL2). No se probó ningún proveedor ni biblioteca reales, la firma es un HMAC modelado y las tres configuraciones las definió el autor; PKCE, el robo de una sesión ya creada y la canonicalización de XML quedan fuera. El bloque continúa con `SE-P38-C013`, donde las identidades federadas se convierten en permisos sobre recursos de nube.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C011](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md), [SE-P38-C002](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c002-identidad-autenticacion-y-sesiones/README.md), [SE-P38-C003](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c003-autorizacion-recursos-y-minimo-privilegio/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Aserción](../a/asercion.md), [Token](../t/token.md), [Audiencia](../a/audiencia.md), [Confusión de algoritmo](../c/confusion-de-algoritmo.md), [Envoltura de firma](../e/envoltura-de-firma.md), [Nonce](../n/nonce.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.

**También se usa en** (11 clases más lo mencionan; las que más):

[SE-P34-C003](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c003-alta-aprovisionamiento-y-configuracion-por-cliente/README.md), [SE-P40-C004](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c004-credenciales-efimeras-y-oidc/README.md), [SE-P20-C011](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md), [SE-P38-C014](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/README.md), [SE-P00-C006](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c006-evidencia-incertidumbre-y-pensamiento-critico-en-ingenieria/README.md), [SE-P15-C007](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c007-riesgos-supuestos-issues-y-decisiones/README.md), [SE-P23-C010](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c010-confianza-cero-en-la-practica/README.md), [SE-P39-C005](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c005-firmas-checksums-y-verificacion/README.md).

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

[↑ Glosario](../../README.md) · [← Prototipo y pregunta](./prototipo-y-pregunta.md) · [Proveedor de PowerShell →](./proveedor-de-powershell.md)
