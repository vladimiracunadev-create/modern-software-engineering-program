# State

[↑ Glosario](../../README.md) · [← Starvation y envejecimiento](./starvation-y-envejecimiento.md) · [Stderr →](./stderr.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Valor aleatorio que el cliente envía y comprueba al volver, para vincular la respuesta a su propia solicitud.

Definición de trabajo de [SE-P20-C011 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P26-C004 — GoF conductuales: Strategy, Observer, Command, State y Template Method](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c004-gof-conductuales-strategy-observer-command-state-y-template-method/README.md): Comportamiento que depende de un estado nombrado y de transiciones explícitas.

## Por qué importa

En [SE-P20-C011 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md), el tema «Redirect, `state` y código de un solo uso» importa porque son las comprobaciones que impiden entregar el código a otro destino o a otra sesión.

## Cómo funciona

Según [SE-P20-C011 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md):

OAuth 2 reparte el trabajo entre cuatro actores: el **propietario del recurso** (la persona), el **cliente** (la aplicación que quiere acceder), el **servidor de autorización** (que autentica a la persona y emite tokens) y el **servidor del recurso** (la API que los acepta). En el flujo de código, el cliente envía a la persona al servidor de autorización con una solicitud (`client_id`, `redirect_uri`, `scope`, `state` y, hoy, un desafío PKCE); si la persona acepta, el servidor la devuelve al cliente con un **código** de corta vida en la dirección de redirección. El código solo es un recibo: el cliente lo canjea con una llamada directa al servidor y recibe los tokens.

Según [SE-P20-C011 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md):

La plataforma de entregas adopta el flujo de código con PKCE para la aplicación móvil y la de una sola página, redirects registrados que se comparan por cadena exacta, `state` por sesión, `nonce` en el `id_token` y una API que solo acepta access tokens con su audiencia y el alcance necesario. Los refresh tokens se rotan con detección de reutilización y se revocan al cerrar sesión. Compara este diseño con el original en tres casos: el enlace de un correo que inicia un flujo con el código de otra persona, un integrador que registra una dirección con otro dominio parecido y un access token de la aplicación web usado contra la API de notas.

## Ejemplo

Ejemplo de [SE-P20-C011 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md) (sección «Ejemplo profesional»):

La plataforma de entregas adopta el flujo de código con PKCE para la aplicación móvil y la de una sola página, redirects registrados que se comparan por cadena exacta, `state` por sesión, `nonce` en el `id_token` y una API que solo acepta access tokens con su audiencia y el alcance necesario. Los refresh tokens se rotan con detección de reutilización y se revocan al cerrar sesión.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Una persona queda conectada como otra** — causa: falta `state` o no se comprueba al volver. Corrección: generar `state` por sesión y exigirlo. ([SE-P20-C011](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- `redirect_uri` por prefijo; código interceptado; inyección de un código ajeno (sin `state`); reutilizar un código; ampliar el alcance; ([SE-P20-C011](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C005](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c005-autenticacion-autorizacion-y-contexto/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Estado](../e/estado.md), [Transición](../t/transicion.md), [Valor](../v/valor.md), [Audiencia](../a/audiencia.md), [Cliente público](../c/cliente-publico.md), [Command](../c/command.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C011 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.
- [SE-P26-C004 — GoF conductuales: Strategy, Observer, Command, State y Template Method](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c004-gof-conductuales-strategy-observer-command-state-y-template-method/README.md) — [Parte 26](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/README.md), Patrones de diseño, empresariales y de resiliencia.

**También se usa en** (19 clases más lo mencionan; las que más):

[SE-P19-C004](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c004-estado-componentes-y-gestion-de-datos/README.md), [SE-P06-C001](../../../classes/part-06-paradigmas-de-programacion/se-p06-c001-programacion-imperativa-y-estado-mutable/README.md), [SE-P13-C005](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c005-maquinas-de-estado-y-model-checking-introductorio/README.md), [SE-P14-C004](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c004-estados-vacios-carga-error-y-recuperacion/README.md), [SE-P25-C005](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c005-patrones-funcionales-reactivos-y-concurrentes/README.md), [SE-P03-C009](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c009-sockets-conexiones-persistentes-y-tiempo-real/README.md), [SE-P05-C004](../../../classes/part-05-fundamentos-de-programacion/se-p05-c004-funciones-parametros-retorno-y-alcance/README.md), [SE-P05-C009](../../../classes/part-05-fundamentos-de-programacion/se-p05-c009-pruebas-tempranas-y-diseno-por-ejemplos/README.md).

**Aparece en los casos de estudio:** [Discord](../../../casos/exito/discord.md).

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

[↑ Glosario](../../README.md) · [← Starvation y envejecimiento](./starvation-y-envejecimiento.md) · [Stderr →](./stderr.md)
