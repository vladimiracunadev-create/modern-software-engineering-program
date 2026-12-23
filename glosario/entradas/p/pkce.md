# PKCE

[↑ Glosario](../../README.md) · [← Pivote](./pivote.md) · [Plan →](./plan.md)

> **Tipo:** sigla · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Extensión que liga el canje de un código a quien inició el flujo mediante un verificador que solo el cliente conoce.

Definición de trabajo de [SE-P20-C013 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-oauth-2-y-openid-connect-a-fondo/README.md).

## Por qué importa

En [SE-P20-C013 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-oauth-2-y-openid-connect-a-fondo/README.md), el tema «PKCE» importa porque es lo que impide canjear un código visto por un tercero en un cliente que no guarda secretos.

## Cómo funciona

Según [SE-P20-C013 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-oauth-2-y-openid-connect-a-fondo/README.md):

OAuth 2 reparte el trabajo entre cuatro actores: el **propietario del recurso** (la persona), el **cliente** (la aplicación que quiere acceder), el **servidor de autorización** (que autentica a la persona y emite tokens) y el **servidor del recurso** (la API que los acepta). En el flujo de código, el cliente envía a la persona al servidor de autorización con una solicitud (`client_id`, `redirect_uri`, `scope`, `state` y, hoy, un desafío PKCE); si la persona acepta, el servidor la devuelve al cliente con un **código** de corta vida en la dirección de redirección. El código solo es un recibo: el cliente lo canjea con una llamada directa al servidor y recibe los tokens.

Según [SE-P20-C013 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-oauth-2-y-openid-connect-a-fondo/README.md):

La plataforma de entregas adopta el flujo de código con PKCE para la aplicación móvil y la de una sola página, redirects registrados que se comparan por cadena exacta, `state` por sesión, `nonce` en el `id_token` y una API que solo acepta access tokens con su audiencia y el alcance necesario. Los refresh tokens se rotan con detección de reutilización y se revocan al cerrar sesión. Compara este diseño con el original en tres casos: el enlace de un correo que inicia un flujo con el código de otra persona, un integrador que registra una dirección con otro dominio parecido y un access token de la aplicación web usado contra la API de notas.

## Ejemplo

Ejemplo de [SE-P20-C013 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-oauth-2-y-openid-connect-a-fondo/README.md) (sección «Ejemplo mínimo»):

El fragmento calcula el desafío PKCE de un verificador. Antes de ejecutarlo, predice cuántos caracteres tendrá el desafío.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Un código robado sigue funcionando** — causa: código reutilizable o sin PKCE. Corrección: código de un solo uso y PKCE con `S256`. ([SE-P20-C013](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-oauth-2-y-openid-connect-a-fondo/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Para estos, el canje solo puede protegerse con algo que el atacante no vea, y eso es PKCE. ([SE-P20-C013](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-oauth-2-y-openid-connect-a-fondo/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C005](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c005-autenticacion-autorizacion-y-contexto/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Extensión](../e/extension.md), [Flujo](../f/flujo.md), [Verificador](../v/verificador.md), [Audiencia](../a/audiencia.md), [Cliente público](../c/cliente-publico.md), [Flujo de código de autorización](../f/flujo-de-codigo-de-autorizacion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C013 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-oauth-2-y-openid-connect-a-fondo/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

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

[↑ Glosario](../../README.md) · [← Pivote](./pivote.md) · [Plan →](./plan.md)
