# Rotación con detección de reutilización

[↑ Glosario](../../README.md) · [← Rotación](./rotacion.md) · [Rotación declarada →](./rotacion-declarada.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Política que emite un refresh token nuevo en cada uso y revoca la familia si se presenta uno ya usado.

Definición de trabajo de [SE-P20-C013 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-oauth-2-y-openid-connect-a-fondo/README.md).

## Por qué importa

La clase donde se define, [SE-P20-C013 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-oauth-2-y-openid-connect-a-fondo/README.md), existe con este propósito: la clase existe para que dejes de tratar OAuth 2 como «un token que llega» y lo trates como un protocolo con cuatro actores, un conjunto de ataques conocidos y un control para cada uno.

## Cómo funciona

Según [SE-P20-C013 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-oauth-2-y-openid-connect-a-fondo/README.md):

El access token vive minutos; el **refresh token**, días o meses, porque su función es obtener otro sin volver a pedir la contraseña. Por eso su robo es más grave. Hay tres políticas posibles. **Sin rotación:** el mismo refresh token sirve hasta que expire; quien lo copia lo usa hasta entonces. **Rotación sin detección:** cada uso emite uno nuevo e invalida el anterior, pero si el atacante renueva primero, el token de la víctima queda inválido y la cadena del atacante sigue; la víctima solo ve un cierre de sesión. **Rotación con detección de reutilización:** si se presenta un token ya usado, el servidor entiende que hay dos poseedores y revoca toda la familia de tokens; el atacante pierde el acceso en cuanto la víctima renueva.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P20-C013 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-oauth-2-y-openid-connect-a-fondo/README.md):

La plataforma de entregas adopta el flujo de código con PKCE para la aplicación móvil y la de una sola página, redirects registrados que se comparan por cadena exacta, `state` por sesión, `nonce` en el `id_token` y una API que solo acepta access tokens con su audiencia y el alcance necesario. Los refresh tokens se rotan con detección de reutilización y se revocan al cerrar sesión.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P20-C013 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-oauth-2-y-openid-connect-a-fondo/README.md)) son:

- **El código llega a un dominio ajeno** — causa: redirect comparado por prefijo. Corrección: comparar la cadena completa con las registradas.
- **Una persona queda conectada como otra** — causa: falta `state` o no se comprueba al volver. Corrección: generar `state` por sesión y exigirlo.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P20-C013 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-oauth-2-y-openid-connect-a-fondo/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron tres experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se auditó ningún proveedor de identidad ni biblioteca de OAuth, no se midió a ninguna persona y las probabilidades de interceptación y de renovación son supuestos del autor.

## Relación con otros conceptos

- **Prerrequisito:** [Token](../t/token.md).
- **Ver también:** [Refresh token](./refresh-token.md), [Audiencia](../a/audiencia.md), [Cliente público](../c/cliente-publico.md), [Flujo de código de autorización](../f/flujo-de-codigo-de-autorizacion.md), [Id_token](../i/id-token.md), [Nonce](../n/nonce.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C013 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-oauth-2-y-openid-connect-a-fondo/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [The OAuth 2.0 Authorization Framework (RFC 6749)](https://www.rfc-editor.org/rfc/rfc6749) — roles, flujo de código y parámetro `state`; autoridad: IETF.
- [Proof Key for Code Exchange (RFC 7636)](https://www.rfc-editor.org/rfc/rfc7636) — verificador, desafío y método `S256`; autoridad: IETF.
- [Best Current Practice for OAuth 2.0 Security (RFC 9700)](https://www.rfc-editor.org/rfc/rfc9700) — redirects exactos, PKCE y refresh tokens de clientes públicos; autoridad: IETF.
- [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) — `id_token` y su validación; autoridad: OpenID Foundation.
- [OAuth 2.0 for Native Apps (RFC 8252)](https://www.rfc-editor.org/rfc/rfc8252) — clientes nativos y redirecciones de bucle local; autoridad: IETF.

---

[↑ Glosario](../../README.md) · [← Rotación](./rotacion.md) · [Rotación declarada →](./rotacion-declarada.md)
