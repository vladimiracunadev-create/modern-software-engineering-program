# SE-P20-C013 — OAuth 2 y OpenID Connect a fondo

[← SE-P20-C010 — Health, readiness y shutdown ordenado](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c010-health-readiness-y-shutdown-ordenado/README.md) · [↑ Parte 20](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P20-C013.html) · [SE-P20-C014 — Paginación, filtros y diseño de consultas →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de tratar OAuth 2 como «un token que llega» y lo trates como un protocolo con cuatro actores, un conjunto de ataques conocidos y un control para cada uno. Debes poder decir qué cierra cada parámetro del flujo (redirect exacto, `state`, PKCE, `nonce`, audiencia), distinguir el token que prueba una identidad del que autoriza una llamada y decidir cuánto debe vivir y cómo debe rotarse una credencial de larga duración.

**Por qué aparece aquí.** `SE-P20-C005` enseñó a verificar un token ya emitido y a comprobar el dueño de cada objeto. Esa clase deja una pregunta abierta: ¿cómo llega ese token al cliente sin que lo robe quien está en medio? Esta clase abre el otro extremo de la cadena: la emisión. Es una ampliación del bloque, no un prerrequisito de `SE-P20-C006`, y vuelve a ser útil en `SE-P20-C011`, donde el taller repara una API cuya autenticación estaba incompleta.

**Error conceptual que debe corregir.** Creer que «usar OAuth» o «iniciar sesión con un proveedor» ya es seguro. OAuth 2 es un marco con decisiones que el servidor y el cliente deben tomar bien: un redirect comparado por prefijo, un `state` omitido o un código que sirve dos veces dejan el protocolo en pie y la cuenta abierta. Y un `id_token` válido no es una credencial para llamar a la API.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántos de ocho ataques logra un atacante contra un servidor que solo implementa el flujo de código; después activas los controles de uno en uno y mides qué cierra cada uno; luego estimas cuántas cuentas se toman en mil inicios de sesión cuando una aplicación maliciosa ve el código, con y sin PKCE; y por último comparas tres políticas de refresh token frente a un robo. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación tras una demora; y [Education for Life and Work](https://nap.nationalacademies.org/resource/13398/dbasse_084153.pdf) exige devolución que explique la causa del error.

**Evidencia de aprendizaje.** `oauth-log.md` con la matriz de ocho ataques por configuración, la cuenta de tomas de cuenta con y sin PKCE, la comparación de las tres políticas de refresh token y una nota que diga qué control faltaba en un flujo real que hayas leído (el tuyo o uno de documentación pública).

**Límite de la conclusión.** El servidor, el cliente y los tokens son construcciones sintéticas de laboratorio escritas para la clase: no auditan ningún proveedor de identidad ni ninguna biblioteca real. Las probabilidades (un 30 % de interceptación, la cadencia de renovación de la víctima y del atacante) son supuestos del autor.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| The OAuth 2.0 Authorization Framework (RFC 6749) | Define los cuatro roles, el flujo de código de autorización, el parámetro `state` contra la falsificación de solicitudes y los tipos de cliente. | No describe los ataques descubiertos después ni la práctica actual: eso es lo que actualiza la RFC 9700. |
| Proof Key for Code Exchange (RFC 7636) | Define el verificador y el desafío, y el método `S256` (hash SHA-256 del verificador) con que el servidor liga el canje del código a quien inició el flujo. | No protege cuando el propio atacante inicia la solicitud ni cuando puede leer el verificador. |
| Best Current Practice for OAuth 2.0 Security (RFC 9700) | Recoge la práctica vigente: comparar los redirect por cadena exacta, usar PKCE y rotar o restringir al emisor los refresh tokens de clientes públicos. | No mide con qué frecuencia ocurre cada ataque. |
| OpenID Connect Core 1.0 | Define el `id_token` como un JWT dirigido al cliente y las comprobaciones de emisor, audiencia, vigencia y `nonce`. | No dice cómo debe validar una API un access token: eso depende del perfil que adopte el servidor. |
| OAuth 2.0 for Native Apps (RFC 8252) | Recomienda usar el navegador del sistema y PKCE en aplicaciones nativas, que no pueden guardar un secreto. | No cubre las aplicaciones web con servidor propio. |

## Antes de empezar

Recupera `SE-P20-C005`: sabes comprobar la firma, el emisor, la audiencia y la vigencia de un token, y que el dueño de cada objeto se comprueba aparte. La pregunta activa es: **¿cómo consigue el cliente su token sin que alguien que vea una parte del camino pueda usarlo, y qué tiene que comprobar cada parte antes de confiar en lo que recibe?**

## Prerrequisitos

- Haber completado `SE-P20-C005` o poder explicar qué ataques detiene un verificador estricto.
- Python 3.11 o posterior; los experimentos usan `hashlib`, `hmac`, `base64`, `json` y `random`.
- Saber qué es un hash criptográfico de forma conceptual (una función que resume sin poder revertirse).
- Haber visto una redirección HTTP (una respuesta 302 con una cabecera `Location`).

## Problema auténtico

La plataforma de entregas deja que los estudiantes entren con la cuenta de su universidad. El equipo móvil activó el inicio de sesión con el proveedor institucional, y a la semana soporte recibe tres casos: una estudiante que aparece conectada como otra persona después de pulsar un enlace de un correo; un integrador que descubre que el servicio acepta como destino de la redirección cualquier dirección que empiece por el dominio de la plataforma, y un token que, copiado del navegador, sirve para llamar a la API de notas aunque se emitió para la aplicación web. Nadie ha roto una contraseña: cada caso es una comprobación que el diseño dio por hecha.

## Objetivos observables

Al terminar podrás:

1. nombrar los cuatro roles de OAuth 2 y explicar qué viaja por el navegador y qué viaja de servidor a servidor en el flujo de código;
2. implementar un servidor y un cliente mínimos con control de redirect, `state`, PKCE, `nonce` y audiencia, y atacarlos con ocho ataques;
3. medir qué ataques cierra cada control y cuáles quedan abiertos tras activarlo;
4. calcular cuántas cuentas se toman cuando un código se intercepta, con y sin PKCE;
5. comparar tres políticas de refresh token (sin rotación, rotación sin detección y rotación con detección de reutilización) por los minutos que conserva acceso quien lo roba.

## Mapa conceptual

![Diagrama de flujo con 6 pasos. Recorrido: «Persona»; luego «Cliente»; luego «Servidor de autorización» y «API»; luego «access token e id token» y «Comprobar firma, audiencia y alcance». Retornos: «Servidor de autorización» lleva a «Cliente» (código por la redirección); «access token e id token» lleva a «Cliente».](../../../site/assets/figures/mermaid-646ee87e69.svg)

El mapa se lee de izquierda a derecha: la persona autoriza al cliente ante el servidor de autorización; el código vuelve por la redirección (el tramo observable) y se canjea por un canal directo junto con el verificador PKCE (el tramo que el atacante no ve). El cliente usa el `id_token` para saber quién inició sesión y el access token para llamar a la API, que comprueba por su cuenta firma, audiencia y alcance. No es una secuencia de pantallas: cada flecha es una comprobación que puede omitirse.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Roles y flujo de código | Sin saber qué tramo es público, no se sabe qué proteger en cada uno. | Dibujo del flujo con el tramo observable señalado |
| Redirect, `state` y código de un solo uso | Son las comprobaciones que impiden entregar el código a otro destino o a otra sesión. | Matriz de ataques con y sin cada control |
| PKCE | Es lo que impide canjear un código visto por un tercero en un cliente que no guarda secretos. | Cuentas tomadas con y sin PKCE |
| OpenID Connect | Separa «quién inició sesión» (id_token, para el cliente) de «qué se puede hacer» (access token, para la API). | Ataques de id_token ajeno, repetido y usado como credencial |
| Vida y rotación del refresh token | Es la credencial más larga: su robo decide cuánto dura el daño. | Minutos de acceso del atacante en tres políticas |

## Conceptos y decisiones

### 1. Roles y flujo de código de autorización

OAuth 2 reparte el trabajo entre cuatro actores: el **propietario del recurso** (la persona), el **cliente** (la aplicación que quiere acceder), el **servidor de autorización** (que autentica a la persona y emite tokens) y el **servidor del recurso** (la API que los acepta). En el flujo de código, el cliente envía a la persona al servidor de autorización con una solicitud (`client_id`, `redirect_uri`, `scope`, `state` y, hoy, un desafío PKCE); si la persona acepta, el servidor la devuelve al cliente con un **código** de corta vida en la dirección de redirección. El código solo es un recibo: el cliente lo canjea con una llamada directa al servidor y recibe los tokens. La idea de fondo es que lo que viaja por el navegador (la redirección) es observable y por eso no lleva credenciales, y lo que viaja de servidor a servidor no lo es.

Hay dos tipos de cliente. Un cliente **confidencial** (una aplicación con servidor) puede guardar un secreto y autenticarse al canjear el código. Un cliente **público** (una aplicación móvil o de una sola página) no puede: cualquier secreto incluido en el paquete se extrae. Para estos, el canje solo puede protegerse con algo que el atacante no vea, y eso es PKCE.

### 2. Los controles del flujo y qué ataque cierra cada uno

**Redirect por comparación exacta.** El servidor solo debe entregar el código a una dirección registrada, comparada carácter a carácter. Si compara por prefijo, el atacante registra `https://app.example.evil.test/cb`, que empieza por `https://app.example`, e inicia él mismo una solicitud: el código llega a su servidor. La RFC 9700 exige la comparación exacta de cadenas (con la excepción de los puertos variables de las direcciones de bucle local en las aplicaciones nativas, que describe la RFC 8252).

**`state`.** El cliente genera un valor aleatorio, lo guarda en la sesión del navegador y lo envía; al volver la redirección comprueba que coincide. Sin él, un atacante puede entregar *su propio* código al callback de la víctima y dejarla conectada a la cuenta del atacante (falsificación de solicitud entre sitios en el inicio de sesión; es el riesgo que describe la RFC 6749 en su sección sobre CSRF).

**Código de un solo uso y de vida corta.** Si el servidor acepta el mismo código dos veces, un código filtrado en un registro o en el historial sigue sirviendo. La RFC 6749 pide que sea de un solo uso y de vida corta, y que se revoquen los tokens ya emitidos si se detecta una reutilización.

**PKCE.** El cliente genera un `code_verifier` aleatorio, envía el `code_challenge` (el SHA-256 del verificador en base64url) y, al canjear, presenta el verificador; el servidor recalcula el hash. Un atacante que solo vio la redirección tiene el código pero no el verificador, y el canje falla. La RFC 7636 la definió para clientes públicos y la RFC 9700 la recomienda para todos los clientes.

**Alcance (`scope`).** El servidor debe comparar lo pedido con lo que el cliente tiene registrado y con lo que la persona consintió; una petición alterada que pide `entregas:borrar` debe fallar en el servidor, no en la pantalla de consentimiento.

### 3. OpenID Connect: identidad frente a autorización

OAuth 2 no define cómo saber quién inició sesión: define cómo obtener permiso para llamar a una API. **OpenID Connect** añade una capa de identidad: cuando el cliente pide el alcance `openid`, recibe además un **`id_token`**, un JWT dirigido *al cliente* con `iss` (emisor), `sub` (sujeto), `aud` (el `client_id` del cliente), `exp`, `iat` y, si el cliente lo pidió, el `nonce` que envió. El cliente debe comprobar firma, emisor, audiencia, vigencia y `nonce` (el `nonce` impide repetir un token de otra sesión). La distinción práctica es esta: el `id_token` es para el cliente; la API solo debe aceptar access tokens cuya **audiencia sea ella**. Una API que acepta un `id_token` como credencial permite que un token emitido para otra aplicación abra sus recursos.

### 4. Vida, rotación y robo de los refresh tokens

El access token vive minutos; el **refresh token**, días o meses, porque su función es obtener otro sin volver a pedir la contraseña. Por eso su robo es más grave. Hay tres políticas posibles. **Sin rotación:** el mismo refresh token sirve hasta que expire; quien lo copia lo usa hasta entonces. **Rotación sin detección:** cada uso emite uno nuevo e invalida el anterior, pero si el atacante renueva primero, el token de la víctima queda inválido y la cadena del atacante sigue; la víctima solo ve un cierre de sesión. **Rotación con detección de reutilización:** si se presenta un token ya usado, el servidor entiende que hay dos poseedores y revoca toda la familia de tokens; el atacante pierde el acceso en cuanto la víctima renueva. La RFC 9700 pide que los refresh tokens de clientes públicos estén restringidos al emisor (por ejemplo con DPoP, RFC 9449) o rotados con detección. Una alternativa es ligar el token a una clave del cliente para que robarlo no baste.

### Ocho ataques y cinco configuraciones

El experimento implementa un servidor de autorización mínimo (con códigos, desafíos PKCE reales con SHA-256, tokens firmados con HMAC) y un cliente, y cada control se activa o no. Los ocho ataques: `redirect_uri` por prefijo; código interceptado; inyección de un código ajeno (sin `state`); reutilizar un código; ampliar el alcance; `id_token` de otra aplicación; repetir un `id_token` (sin `nonce`); y usar un `id_token` como credencial de la API.

```python
esperado = b64u(hashlib.sha256((verifier or "").encode()).digest())
if c["challenge"] is None or esperado != c["challenge"]:
    return None   # el código sin su verificador no se canjea
```

Resultado, idéntico en Windows y Ubuntu: con solo el flujo de código el atacante logra **8 de 8**; con redirect exacto y código de un solo uso, **6**; añadiendo `state`, **5**; añadiendo PKCE, **4**; y con control de alcance, validación del `id_token` y audiencia en la API, **0**. Cada control cierra ataques distintos: el redirect exacto cierra el desvío del código y su reutilización; `state`, la inyección de un código ajeno; PKCE, el canje de un código interceptado; y los tres últimos ataques solo los detienen el alcance, la validación del `id_token` y la audiencia.

![Barras con los ataques logrados de ocho posibles al activar controles: ocho sin ninguno, seis con redirect exacto y código de un solo uso, cinco con state, cuatro con PKCE y cero con scope, id_token y audiencia en la API.](../../../content/part-20/figures/se-p20-c013-ataques-aceptados-por-control.svg)

**Cómo leer la figura.** Cada barra es una configuración y su longitud son los ataques, de ocho, que logra el atacante; los controles se acumulan de arriba abajo. La caída no es uniforme: PKCE solo quita uno y la última fila, que parece «un paso más», quita los cuatro que quedaban porque ninguno de los controles anteriores los tocaba. **Dónde deja de valer:** el servidor y el cliente son un modelo escrito para la clase, no una implementación real; mide qué ataque depende de qué control, no la calidad de un proveedor de identidad. Los ocho ataques son los que el modelo representa y no agotan los de la RFC 9700.

### Un código interceptado, con y sin PKCE

Se simulan 1 000 inicios de sesión de un cliente público (semilla 1306). En cada uno, una aplicación maliciosa del dispositivo ve la redirección con probabilidad 0,30 (supuesto del autor): resultaron **289** sesiones interceptadas. Sin PKCE el atacante canjea el código en las **289** y toma esas cuentas; con PKCE canjea **0**, porque no conoce el verificador, que el cliente generó y guardó fuera de la redirección.

![Barras con mil inicios de sesión: 289 con el código visto por una aplicación maliciosa; 289 cuentas tomadas sin PKCE y ninguna con PKCE.](../../../content/part-20/figures/se-p20-c013-codigo-interceptado-con-y-sin-pkce.svg)

**Cómo leer la figura.** La barra gris son las sesiones totales; la dorada, en las que el atacante vio el código; la coral y la verde, las cuentas tomadas sin y con PKCE. **Dónde deja de valer:** el 30 % es un supuesto y el atacante solo observa la redirección. Si puede leer la memoria de la aplicación del cliente, ve también el verificador; y PKCE no sirve contra una solicitud que el propio atacante inicia (eso lo detiene el redirect exacto).

### El robo de un refresh token

Se simulan 1 000 robos de un refresh token común a la víctima y al atacante en una ventana de 24 horas (semilla 2406). La víctima renueva cada 20 a 60 minutos con fase aleatoria; el atacante, cada 10 minutos; el access token vive 15. **Sin rotación**, el atacante conserva acceso en media **1 435 minutos** y los **1 000** de 1 000 siguen dentro al terminar. **Con rotación sin detección**, la media es de **1 224 minutos** y **853** siguen dentro: el atacante pierde solo cuando la víctima renueva antes que él (147 casos). **Con rotación y detección de reutilización**, la media es de **28 minutos** y **0** siguen dentro: cuando la víctima presenta el token ya usado se revoca la familia.

![Barras con los minutos de acceso de quien roba un refresh token: 1 435 sin rotación, 1 224 con rotación sin detección y 28 con detección de reutilización.](../../../content/part-20/figures/se-p20-c013-robo-de-un-refresh-token.svg)

**Cómo leer la figura.** Cada barra es la media de minutos de acceso del atacante en una ventana de 24 horas; la etiqueta añade cuántos de los 1 000 siguen dentro al terminar. Rotar sin detectar apenas mejora la primera barra: la rotación solo ayuda si el servidor aprovecha el conflicto para revocar. **Dónde deja de valer:** la cadencia de renovación y los 15 minutos del access token son supuestos del autor; un atacante que renueve con más frecuencia que la víctima, o que robe el token antes de que la víctima lo use por primera vez, cambia las cifras. Los 28 minutos incluyen la vida del último access token, que ninguna revocación recupera.

## Definiciones de trabajo

- **[cliente público](../../../glosario/entradas/c/cliente-publico.md):** aplicación que no puede guardar un secreto (móvil, una sola página).
- **[PKCE](../../../glosario/entradas/p/pkce.md):** extensión que liga el canje de un código a quien inició el flujo mediante un verificador que solo el cliente conoce.
- **[`state`](../../../glosario/entradas/s/state.md):** valor aleatorio que el cliente envía y comprueba al volver, para vincular la respuesta a su propia solicitud.
- **[`nonce`](../../../glosario/entradas/n/nonce.md):** valor que liga un `id_token` a una sesión concreta del cliente.
- **[audiencia (`aud`)](../../../glosario/entradas/a/audiencia.md):** destinatario previsto del token; quien lo recibe debe comprobar que es él.
- **[rotación con detección de reutilización](../../../glosario/entradas/r/rotacion-con-deteccion-de-reutilizacion.md):** política que emite un refresh token nuevo en cada uso y revoca la familia si se presenta uno ya usado.

Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El fragmento calcula el desafío PKCE de un verificador. Antes de ejecutarlo, predice cuántos caracteres tendrá el desafío.

```python
import base64, hashlib
verificador = "v" * 43
desafio = base64.urlsafe_b64encode(hashlib.sha256(verificador.encode()).digest()).rstrip(b"=").decode()
print(len(desafio), desafio)
```

Resultado: `43` y un texto distinto en cada verificador. SHA-256 produce 32 bytes, que en base64url sin relleno son 43 caracteres. Cambia una letra del verificador y comprueba que el desafío cambia por completo; con eso entiendes por qué ver el desafío no permite reconstruir el verificador.

## Ejemplo profesional

La plataforma de entregas adopta el flujo de código con PKCE para la aplicación móvil y la de una sola página, redirects registrados que se comparan por cadena exacta, `state` por sesión, `nonce` en el `id_token` y una API que solo acepta access tokens con su audiencia y el alcance necesario. Los refresh tokens se rotan con detección de reutilización y se revocan al cerrar sesión. Compara este diseño con el original en tres casos: el enlace de un correo que inicia un flujo con el código de otra persona, un integrador que registra una dirección con otro dominio parecido y un access token de la aplicación web usado contra la API de notas.

## Práctica guiada

1. Dibuja el flujo de código y marca qué tramo ve un atacante con acceso a la red del dispositivo.
2. Predice cuántos de los ocho ataques logra el servidor «solo flujo de código» y cuántos quedan tras cada control.
3. Ejecuta `python scripts/experiments_part20_ext.py oauth` y completa la matriz; explica cada celda que cambia.
4. Cambia la probabilidad de interceptación a 0,05 y a 0,90 y observa que PKCE sigue dejando cero tomas.
5. Cambia la cadencia del atacante de 10 a 2 minutos en la simulación del refresh token y explica qué política deja de mejorar.
6. Escribe la lista de comprobaciones que haría la API ante un token y compárala con la de `SE-P20-C005`.
7. Entrega `oauth-log.md` y pide a otra persona que añada un noveno ataque y que diga qué control lo detendría.

## Ejercicios

1. **Redirect:** diseña tres direcciones de registro que una comparación por prefijo aceptaría y una exacta rechazaría, y explica la que más riesgo tiene.
2. **PKCE:** explica por qué un atacante que inicia él mismo el flujo no se detiene con PKCE y qué control sí lo detiene.
3. **id_token:** escribe la comprobación de `aud` que debe hacer el cliente y la de `aud` que debe hacer la API, y por qué no son la misma.
4. **Rotación:** propón qué debe pasar en la interfaz cuando el servidor detecta una reutilización y revoca la familia: ¿qué ve la persona legítima y cómo se evita que lo tome por un fallo?

## Reto verificable

Entrega `oauth-log.md` con la matriz de ocho ataques en cinco configuraciones, la cuenta de tomas de cuenta con y sin PKCE y la comparación de las tres políticas de refresh token. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede señalar qué ataque de la lista quedaría abierto si se retirara solo el `nonce`. No se aprueba por mencionar OAuth: debe mostrarse qué ataque detiene cada control.

## Caso conductor

La plataforma de entregas ya autentica con un verificador estricto y comprueba el dueño de cada objeto (`SE-P20-C005`). Ahora controla también cómo se emite lo que verifica. Recupera `SE-P20-C004`: los errores del flujo (`invalid_grant`, `access_denied`) deben tener la misma forma que el resto de los errores de la API y no revelar qué comprobación falló. Cambia después una sola decisión, la vida del refresh token de 30 a 7 días, y revisa qué artefactos hay que tocar: la política de rotación, la pantalla de reinicio de sesión y las alertas de reutilización.

## Preguntas frecuentes

### ¿Si uso PKCE, ya no necesito el parámetro `state`?

La RFC 9700 admite que PKCE proteja contra la inyección de un código cuando el servidor lo aplica en todas las solicitudes, pero `state` sigue siendo la protección general contra la falsificación de solicitudes y sirve además para guardar el estado de la aplicación. Mantener ambos es más barato que razonar cuándo uno basta.

### ¿Por qué no basta con un secreto de cliente en una aplicación móvil?

Porque el secreto va dentro del paquete que se distribuye y cualquiera puede extraerlo. Un secreto que todos pueden leer no autentica a nadie; PKCE sustituye el secreto por un valor que el cliente genera en cada flujo.

### ¿Puede la API aceptar el `id_token` si me ahorra una llamada?

No. El `id_token` está dirigido al cliente (su `aud` es el `client_id`) y su fin es informar de quién inició sesión. Si la API lo acepta, cualquier token emitido para otra aplicación que comparta el emisor abre sus recursos. La API valida access tokens con su propia audiencia.

### ¿Por qué rotar el refresh token si ya tiene fecha de caducidad?

Porque la caducidad limita cuánto dura un token robado, pero no avisa de que alguien lo usa. La rotación con detección convierte el uso simultáneo de dos poseedores en una señal y en una revocación inmediata.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **un código de autorización viaja a una dirección que no es la de la plataforma**. Configura el servidor con comparación por prefijo y registra `https://app.example`. **Síntoma:** una persona completa el inicio de sesión desde un enlace y el código llega a `app.example.evil.test`. **Hipótesis rivales:** (a) el cliente construyó mal la solicitud; (b) el servidor aceptó una dirección no registrada. **Prueba:** repite la solicitud con `redirect_uri=https://app.example.evil.test/cb` y observa si el servidor redirige; después con la dirección registrada exacta y con una variación de una letra. **Causa:** comparación por prefijo en lugar de cadena exacta. **Corrección:** comparar la dirección completa con las registradas y rechazar el resto sin redirigir. **Regresión:** una prueba que pide una dirección de prefijo válido y espera un error mostrado en el propio servidor, no una redirección.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| El código llega a un dominio ajeno | Redirect comparado por prefijo | Comparar la cadena completa con las registradas |
| Una persona queda conectada como otra | Falta `state` o no se comprueba al volver | Generar `state` por sesión y exigirlo |
| Un código robado sigue funcionando | Código reutilizable o sin PKCE | Código de un solo uso y PKCE con `S256` |
| Un token de otra app abre la API | La API no comprueba la audiencia o acepta `id_token` | Exigir audiencia propia y tipo de token |
| Un atacante conserva acceso tras renovar | Rotación sin detección de reutilización | Revocar la familia al detectar un token usado |

## Entorno y archivos clave

```text
work/SE-P20-C013/
├── README.md
├── oauth/
│   ├── servidor.py
│   ├── cliente.py
│   └── ataques.py
├── tests/test_ataques.py
└── evidence/oauth-log.md
```

El `README` declara plataforma, versión de Python, semillas (1306 y 2406) y comandos. El experimento es `scripts/experiments_part20_ext.py oauth` y usa `hashlib`, `hmac`, `base64`, `json` y `random`; las salidas fueron idénticas en CPython 3.12.9 (Windows 11) y 3.12.3 (Ubuntu bajo WSL2). La clave del laboratorio es una constante sintética: nunca uses claves reales en ejemplos.

## Seguridad, ética y accesibilidad

- no incluyas secretos de cliente, refresh tokens ni códigos reales en el repositorio, los registros ni la evidencia;
- registra eventos de autenticación (emisión, canje, reutilización detectada) sin guardar el token;
- los mensajes de error del flujo no deben revelar si la dirección, el código o el verificador fue la causa;
- diseña el cierre de sesión forzado por una reutilización de modo que la persona entienda qué ocurrió y cómo volver a entrar;
- el inicio de sesión debe poder completarse con teclado y lector de pantalla, y la pantalla de consentimiento debe decir en lenguaje llano qué se autoriza.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «añade inicio de sesión con OAuth» suele dejar el flujo funcionando y omitir lo que no se ve al probar a mano: la comparación exacta del redirect, el `state`, el PKCE y la audiencia. Pídele la lista de controles del flujo, una prueba por ataque de la matriz y la política de rotación del refresh token. Revisa especialmente si acepta el `id_token` en la API: es el mismo defecto que dejó abierto el último ataque de la tabla.

## Transferencia

Traslada el experimento a otro de los dominios persistentes (por ejemplo, un portal de pacientes ficticio): cambia los alcances y la audiencia y conserva el procedimiento de activar los controles de uno en uno y medir qué ataque cierra cada uno. La transferencia está lograda cuando explicas qué dependía del modelo de laboratorio y qué es un principio general del protocolo.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de los cuatro roles y de qué tramo del flujo es observable |
| corrección | matriz de ataques, tomas de cuenta y minutos de acceso reproducibles |
| diseño | lista de controles del flujo con el ataque que cierra cada uno |
| diagnóstico | reproducción del desvío del código con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se probó: un proveedor real, DPoP y los ataques fuera de la lista |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- [The OAuth 2.0 Authorization Framework (RFC 6749)](https://www.rfc-editor.org/rfc/rfc6749) — roles, flujo de código y parámetro `state`; autoridad: IETF.
- [Proof Key for Code Exchange (RFC 7636)](https://www.rfc-editor.org/rfc/rfc7636) — verificador, desafío y método `S256`; autoridad: IETF.
- [Best Current Practice for OAuth 2.0 Security (RFC 9700)](https://www.rfc-editor.org/rfc/rfc9700) — redirects exactos, PKCE y refresh tokens de clientes públicos; autoridad: IETF.
- [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) — `id_token` y su validación; autoridad: OpenID Foundation.
- [OAuth 2.0 for Native Apps (RFC 8252)](https://www.rfc-editor.org/rfc/rfc8252) — clientes nativos y redirecciones de bucle local; autoridad: IETF.
- [OAuth 2.0 Demonstrating Proof of Possession, DPoP (RFC 9449)](https://www.rfc-editor.org/rfc/rfc9449) — tokens restringidos al emisor; autoridad: IETF.
- [The OAuth 2.0 Bearer Token Usage (RFC 6750)](https://www.rfc-editor.org/rfc/rfc6750) — uso de tokens al portador en una API; autoridad: IETF.
- [JSON Web Token Best Current Practices (RFC 8725)](https://datatracker.ietf.org/doc/html/rfc8725) — verificación de tokens; autoridad: IETF.
- [Python: hashlib](https://docs.python.org/3/library/hashlib.html) — SHA-256 del experimento; autoridad: Python Software Foundation.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real. Los enlaces se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron; eso no verifica que cada afirmación esté en el pasaje citado, y la lectura de cada sección sigue siendo tarea de quien estudia la clase.

## Límites y siguiente paso

Se ejecutaron tres experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se auditó ningún proveedor de identidad ni biblioteca de OAuth, no se midió a ninguna persona y las probabilidades de interceptación y de renovación son supuestos del autor. La siguiente clase deja la identidad y pregunta cómo se devuelven listas grandes de recursos sin que el costo, ni la consistencia, dependan de lo profundo que se pagine.

## Glosario

- **[servidor de autorización](../../../glosario/entradas/s/servidor-de-autorizacion.md):** componente que autentica a la persona y emite códigos y tokens.
- **[flujo de código de autorización](../../../glosario/entradas/f/flujo-de-codigo-de-autorizacion.md):** secuencia en la que el cliente recibe un código por la redirección y lo canjea por tokens en una llamada directa.
- **[`id_token`](../../../glosario/entradas/i/id-token.md):** JWT dirigido al cliente que informa de quién inició sesión.
- **[refresh token](../../../glosario/entradas/r/refresh-token.md):** credencial de larga duración que permite obtener nuevos access tokens.
- **[token restringido al emisor](../../../glosario/entradas/t/token-restringido-al-emisor.md):** token que solo sirve a quien demuestra poseer una clave asociada, de modo que copiarlo no basta.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Audiencia](../../../glosario/entradas/a/audiencia.md) · [Cliente público](../../../glosario/entradas/c/cliente-publico.md) · [Flujo de código de autorización](../../../glosario/entradas/f/flujo-de-codigo-de-autorizacion.md) · [Id_token](../../../glosario/entradas/i/id-token.md) · [Nonce](../../../glosario/entradas/n/nonce.md) · [PKCE](../../../glosario/entradas/p/pkce.md) · [Refresh token](../../../glosario/entradas/r/refresh-token.md) · [Rotación con detección de reutilización](../../../glosario/entradas/r/rotacion-con-deteccion-de-reutilizacion.md) · [Servidor de autorización](../../../glosario/entradas/s/servidor-de-autorizacion.md) · [State](../../../glosario/entradas/s/state.md) · [Token restringido al emisor](../../../glosario/entradas/t/token-restringido-al-emisor.md).

---

[← SE-P20-C010 — Health, readiness y shutdown ordenado](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c010-health-readiness-y-shutdown-ordenado/README.md) · [↑ Parte 20](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P20-C013.html) · [SE-P20-C014 — Paginación, filtros y diseño de consultas →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md)
