# Envoltura de firma

[↑ Glosario](../../README.md) · [← Envoltorio de enteros](./envoltorio-de-enteros.md) · [Envoltura de un byte →](./envoltura-de-un-byte.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** F — Calidad, seguridad y entrega · **Primera aparición:** [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md)

## Definición

Ataque que añade un elemento falso junto a uno firmado para que la firma valga y se lea el falso.

Definición de trabajo de [SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md).

## Por qué importa

En [SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md), el tema «Envoltura de firma» importa porque verificar la firma no basta si se lee otro elemento.

## Cómo funciona

Según [SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md):

La firma cubre un elemento identificado por su `ID`. La **envoltura de firma** aprovecha que el verificador comprueba la firma del elemento firmado, pero el código de negocio lee «la primera aserción» del documento: el atacante antepone una aserción propia (sujeto `root`) y conserva la original, firmada, detrás. La firma sale válida y la identidad leída es la del atacante. El mecanismo es una discrepancia entre lo que se verifica y lo que se usa; la corrección es usar únicamente el elemento cuya firma se verificó y rechazar documentos con más de una aserción o con identificadores repetidos. En el laboratorio, la ingenua y la media aceptan esa aserción y la estricta no.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md):

La plataforma centraliza la verificación en un único módulo que recibe la respuesta del proveedor y devuelve una identidad o un error tipificado. El módulo fija el emisor, la audiencia, la dirección de retorno exacta y la lista de algoritmos; comprueba la vigencia con una tolerancia de 30 s y un reloj sincronizado; guarda los identificadores usados en un almacén compartido con caducidad igual a la vida de la aserción más la tolerancia; rechaza documentos con más de una aserción.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md)) son:

- **Entra una persona desde otra aplicación** — causa: no se comprueba la audiencia. Corrección: comparar audiencia y destinatario con la configuración.
- **Un token de otro inquilino abre sesión** — causa: no se compara `iss`. Corrección: fijar el emisor por inquilino.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Esos once son los que exigen mirar el contexto: destinatario, emisor, solicitud previa, reproducción, envoltura de firma, confusión de algoritmo, `nonce` ajeno, `kid` desconocido, `azp` ajeno, callback sin `state` y código reutilizado. ([SE-P38-C012](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C011](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md), [SE-P38-C002](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c002-identidad-autenticacion-y-sesiones/README.md), [SE-P38-C003](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c003-autorizacion-recursos-y-minimo-privilegio/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Aserción](../a/asercion.md), [Audiencia](../a/audiencia.md), [Confusión de algoritmo](../c/confusion-de-algoritmo.md), [Nonce](../n/nonce.md), [PKCE](../p/pkce.md), [Proveedor de identidad](../p/proveedor-de-identidad.md).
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

[↑ Glosario](../../README.md) · [← Envoltorio de enteros](./envoltorio-de-enteros.md) · [Envoltura de un byte →](./envoltura-de-un-byte.md)
