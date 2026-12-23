# Refresh token

[↑ Glosario](../../README.md) · [← Refresco incremental](./refresco-incremental.md) · [Regeneración incremental →](./regeneracion-incremental.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Credencial de larga duración que permite obtener nuevos access tokens.

Definición de trabajo de [SE-P20-C011 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md).

## Por qué importa

En [SE-P20-C011 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md), el tema «Vida y rotación del refresh token» importa porque es la credencial más larga: su robo decide cuánto dura el daño.

## Cómo funciona

Según [SE-P20-C011 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md):

El access token vive minutos; el **refresh token**, días o meses, porque su función es obtener otro sin volver a pedir la contraseña. Por eso su robo es más grave. Hay tres políticas posibles. **Sin rotación:** el mismo refresh token sirve hasta que expire; quien lo copia lo usa hasta entonces. **Rotación sin detección:** cada uso emite uno nuevo e invalida el anterior, pero si el atacante renueva primero, el token de la víctima queda inválido y la cadena del atacante sigue; la víctima solo ve un cierre de sesión. **Rotación con detección de reutilización:** si se presenta un token ya usado, el servidor entiende que hay dos poseedores y revoca toda la familia de tokens; el atacante pierde el acceso en cuanto la víctima renueva.

Según [SE-P20-C011 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md):

La plataforma de entregas adopta el flujo de código con PKCE para la aplicación móvil y la de una sola página, redirects registrados que se comparan por cadena exacta, `state` por sesión, `nonce` en el `id_token` y una API que solo acepta access tokens con su audiencia y el alcance necesario. Los refresh tokens se rotan con detección de reutilización y se revocan al cerrar sesión. Compara este diseño con el original en tres casos: el enlace de un correo que inicia un flujo con el código de otra persona, un integrador que registra una dirección con otro dominio parecido y un access token de la aplicación web usado contra la API de notas.

## Ejemplo

Ejemplo de [SE-P20-C011 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md) (sección «Ejemplo profesional»):

La plataforma de entregas adopta el flujo de código con PKCE para la aplicación móvil y la de una sola página, redirects registrados que se comparan por cadena exacta, `state` por sesión, `nonce` en el `id_token` y una API que solo acepta access tokens con su audiencia y el alcance necesario. Los refresh tokens se rotan con detección de reutilización y se revocan al cerrar sesión.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P20-C011 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md)) son:

- **El código llega a un dominio ajeno** — causa: redirect comparado por prefijo. Corrección: comparar la cadena completa con las registradas.
- **Una persona queda conectada como otra** — causa: falta `state` o no se comprueba al volver. Corrección: generar `state` por sesión y exigirlo.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- El access token vive minutos; el **refresh token**, días o meses, porque su función es obtener otro sin volver a pedir la contraseña. ([SE-P20-C011](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md))

## Relación con otros conceptos

- **Prerrequisito:** [Token](../t/token.md).
- **Ver también:** [Audiencia](../a/audiencia.md), [Cliente público](../c/cliente-publico.md), [Flujo de código de autorización](../f/flujo-de-codigo-de-autorizacion.md), [Id_token](../i/id-token.md), [Nonce](../n/nonce.md), [PKCE](../p/pkce.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C011 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Best Current Practice for OAuth 2.0 Security (RFC 9700)](https://www.rfc-editor.org/rfc/rfc9700) — redirects exactos, PKCE y refresh tokens de clientes públicos; autoridad: IETF.
- [The OAuth 2.0 Authorization Framework (RFC 6749)](https://www.rfc-editor.org/rfc/rfc6749) — roles, flujo de código y parámetro `state`; autoridad: IETF.
- [Proof Key for Code Exchange (RFC 7636)](https://www.rfc-editor.org/rfc/rfc7636) — verificador, desafío y método `S256`; autoridad: IETF.
- [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) — `id_token` y su validación; autoridad: OpenID Foundation.
- [OAuth 2.0 for Native Apps (RFC 8252)](https://www.rfc-editor.org/rfc/rfc8252) — clientes nativos y redirecciones de bucle local; autoridad: IETF.

---

[↑ Glosario](../../README.md) · [← Refresco incremental](./refresco-incremental.md) · [Regeneración incremental →](./regeneracion-incremental.md)
