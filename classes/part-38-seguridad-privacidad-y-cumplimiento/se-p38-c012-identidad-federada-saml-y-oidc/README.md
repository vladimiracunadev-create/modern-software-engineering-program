# SE-P38-C012 — Identidad federada: SAML y OIDC

[← SE-P38-C011 — OWASP Top 10 a fondo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md) · [↑ Parte 38](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P38-C012.html) · [SE-P38-C013 — Seguridad en la nube →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c013-seguridad-en-la-nube/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de tratar el inicio de sesión federado como una caja que «ya viene resuelta» por el proveedor de identidad y lo trates como una frontera de confianza que tu aplicación debe verificar. Debes poder enumerar qué comprueba un verificador de SAML o de OpenID Connect, qué abuso queda abierto por cada comprobación que falta y qué tolerancia de reloj aceptas a cambio de qué riesgo.

**Por qué aparece aquí.** [`SE-P38-C002`](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c002-identidad-autenticacion-y-sesiones/README.md) trató la identidad y las sesiones dentro de una aplicación y [`SE-P38-C003`](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c003-autorizacion-recursos-y-minimo-privilegio/README.md) la autorización. Aquí la identidad llega desde fuera: otro sistema afirma «esta persona es Ana» y tu aplicación decide si lo cree. La clase [`SE-P20-C011`](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md) explicó el protocolo desde el lado de la API; esta mide qué ocurre cuando el verificador acepta de más. Prepara la ampliación de nube (`SE-P38-C013`), donde las identidades federadas son la puerta de entrada habitual a la consola y a las funciones de servicio.

**Error conceptual que debe corregir.** Creer que una firma válida equivale a un inicio de sesión legítimo. La firma prueba quién emitió un documento y que no cambió; no prueba que el documento fuera para tu aplicación, que siga vigente, que no se haya usado antes ni que la persona que lo presenta sea quien lo pidió.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántas de once aserciones manipuladas de SAML acepta un verificador que solo comprueba la firma; luego mides tres configuraciones contra SAML y contra OpenID Connect; después comparas qué abusos acepta solo la configuración ingenua y cuáles también la media; y por último mides cuántos inicios de sesión legítimos rechaza cada tolerancia de reloj. La secuencia usa predicción, contraste y recuperación para que el error de «la firma basta» se corrija con una cifra propia y no con una advertencia.

**Evidencia de aprendizaje.** `federada-log.md` con la tabla de abusos por configuración, la lista de comprobaciones que cierra cada abuso, la tabla de rechazos legítimos por tolerancia y una nota que diga qué tolerancia y qué vida de aserción elegirías para tu servicio y por qué.

**Límite de la conclusión.** El verificador es un modelo del autor: la firma es un HMAC y no una firma XML ni una firma asimétrica, el reloj es un entero y las tres configuraciones (ingenua, media, estricta) las definió el autor para la clase. Los recuentos muestran qué comprobación cierra qué abuso en este modelo; no son la frecuencia de ataques ni el comportamiento de ningún producto real.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| OASIS, SAML 2.0 Core | Define la aserción, sus condiciones (`NotBefore`, `NotOnOrAfter`, `AudienceRestriction`), el destinatario y `InResponseTo`. | No dice qué verificaciones omiten las implementaciones concretas. |
| OASIS, SAML 2.0 Security and Privacy Considerations | Describe la reproducción de mensajes y la necesidad de comprobar destinatario y audiencia. | No mide la frecuencia de esos fallos. |
| OpenID Connect Core 1.0 | Define el ID token, las reclamaciones `iss`, `aud`, `azp`, `exp`, `iat`, `nonce` y las comprobaciones que debe hacer el cliente. | No fija la tolerancia de reloj. |
| RFC 8725, JSON Web Token Best Current Practices | Recomienda fijar los algoritmos permitidos, rechazar `none` y validar emisor y audiencia. | No sustituye la revisión de cada biblioteca. |
| RFC 9700, OAuth 2.0 Security Best Current Practice | Exige comparar `redirect_uri` de forma exacta y recomienda PKCE y códigos de un solo uso. | No garantiza que un proveedor concreto lo cumpla. |
| OWASP Top 10 2021, A01 Broken Access Control | Sitúa la omisión de comprobaciones de acceso entre las categorías de mayor incidencia. | No cuantifica la identidad federada en particular. |

## Antes de empezar

Recupera `SE-P38-C002` (qué es una sesión y cuándo nace) y `SE-P20-C011` (el flujo de código de OpenID Connect). La pregunta activa es: **si tu aplicación recibe una aserción firmada por un proveedor de confianza, ¿qué más debe comprobar antes de crear una sesión?**

## Prerrequisitos

- Haber completado `SE-P38-C002` y `SE-P38-C003`, o poder explicar la diferencia entre autenticar y autorizar.
- Haber leído `SE-P20-C011`, o saber qué son un código de autorización y un ID token.
- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar (`hmac`, `hashlib`, `json`, `random`).
- Saber qué es una firma o un código de autenticación de mensajes de forma conceptual.

## Problema auténtico

La plataforma de entregas deja entrar al profesorado con la cuenta de la universidad. Un viernes una persona de otra institución abre una sesión como administradora. El registro muestra que la aserción estaba firmada correctamente por el proveedor de identidad: el proveedor emitió esa aserción, pero para otra aplicación, y el servicio solo comprobaba la firma. Dos semanas antes, otra integración había aceptado un token cuyo emisor era de otro inquilino del mismo proveedor, con la misma clave. Nadie rompió una firma; el verificador creyó documentos auténticos que no eran para él.

## Objetivos observables

Al terminar podrás:

1. enumerar las comprobaciones de un verificador SAML y de uno OpenID Connect y el abuso que cierra cada una;
2. medir cuántos abusos acepta cada configuración con un laboratorio reproducible y comparar las cifras;
3. explicar por qué la envoltura de firma y la confusión de algoritmo engañan a un verificador que «verifica la firma»;
4. elegir la tolerancia de reloj y la vida de una aserción sabiendo qué rechazos legítimos y qué ventana de reproducción compras;
5. decidir cuándo conviene SAML y cuándo OpenID Connect y declarar qué no cubre el modelo.

## Mapa conceptual

![Diagrama de flujo con 8 pasos. Recorrido: «Proveedor de identidad»; luego «Verificador»; luego «Firma y algoritmo», «Contexto: audiencia, destinatario, emisor», «Tiempo: caducidad y reproducción» y «Sesión: solicitud, state, nonce»; luego «Todas pasan»; luego «Sesión de la aplicación».](../../../site/assets/figures/mermaid-36df29d657.svg)

El mapa se lee de izquierda a derecha: lo que emite el proveedor llega al verificador, que debe responder cuatro preguntas distintas (¿es auténtico?, ¿es para mí?, ¿está vigente y es nuevo?, ¿lo pedí yo?). La sesión nace solo si las cuatro se cumplen. No es una jerarquía: cada rama cierra abusos que las otras no ven.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Aserción SAML y sus condiciones | Cada condición cierra un abuso distinto. | Once aserciones manipuladas por configuración |
| Envoltura de firma | Verificar la firma no basta si se lee otro elemento. | Aserción que acepta la ingenua y la media |
| ID token y algoritmo | El token declara con qué se firmó; no debe decidirlo. | `alg=none` y confusión de algoritmo |
| Reclamaciones `iss`, `aud`, `azp`, `nonce`, `state` | Atan el token a un emisor, una aplicación y una sesión. | Dieciséis abusos de OpenID Connect |
| Código y `redirect_uri` | El código viaja por el navegador. | Cuatro URI de retorno abusivas |
| Tolerancia de reloj | Compensa relojes desajustados a costa de una ventana mayor. | Rechazos legítimos y ventana de reproducción |

## Conceptos y decisiones

### 1. La aserción SAML y lo que dice

Una **aserción** es un documento del proveedor de identidad que afirma «este sujeto se autenticó» y lo acota con condiciones: quién la emite (`Issuer`), para quién (`AudienceRestriction`), a qué dirección debe entregarse (`Recipient`), entre qué instantes vale (`NotBefore`, `NotOnOrAfter`) y a qué solicitud responde (`InResponseTo`). La causa de los abusos es que cada condición es opcional para el código que verifica: si no se comprueba, el documento sigue pareciendo válido. En el laboratorio, la configuración ingenua comprueba la firma si existe y toma el sujeto de la aserción; la media añade audiencia y caducidad; la estricta comprueba todo y marca cada identificador como usado. El límite es que una aserción correcta solo afirma que hubo una autenticación; qué puede hacer la persona lo decide la autorización de `SE-P38-C003`.

### 2. Firma, envoltura y qué elemento se lee

La firma cubre un elemento identificado por su `ID`. La **envoltura de firma** aprovecha que el verificador comprueba la firma del elemento firmado, pero el código de negocio lee «la primera aserción» del documento: el atacante antepone una aserción propia (sujeto `root`) y conserva la original, firmada, detrás. La firma sale válida y la identidad leída es la del atacante. El mecanismo es una discrepancia entre lo que se verifica y lo que se usa; la corrección es usar únicamente el elemento cuya firma se verificó y rechazar documentos con más de una aserción o con identificadores repetidos. En el laboratorio, la ingenua y la media aceptan esa aserción y la estricta no. El límite: el laboratorio modela la estructura, no el XML con sus espacios de nombres y su canonicalización, donde hay más variantes.

### 3. Audiencia, destinatario y emisor

La **audiencia** nombra a quién va dirigida la aserción; el **destinatario** es la dirección a la que debe entregarse; el **emisor** es quien la firma. Una aserción legítima emitida para otra aplicación lleva firma válida: solo la audiencia la rechaza. Un destinatario distinto indica que el mensaje fue reorientado. Un emisor distinto indica un proveedor que no es el configurado. La causa común es que la firma responde «¿quién?» y no «¿para quién?». En el laboratorio, la configuración media cierra la audiencia pero acepta destinatario y emisor ajenos porque no los mira; la estricta cierra los tres.

### 4. Tiempo, reproducción y solicitud previa

Una aserción robada vale mientras sea vigente. `NotBefore` y `NotOnOrAfter` acotan la vida; el **cache de identificadores usados** impide que la misma aserción se presente dos veces; `InResponseTo` ata la respuesta a una solicitud que la aplicación generó, lo que evita aserciones no solicitadas. Sin estas tres comprobaciones, la ventana de abuso es toda la vida de la aserción. En el laboratorio, la media rechaza la caducada y la no vigente pero acepta la reproducción y la respuesta sin solicitud; la estricta rechaza ambas. El límite: el cache de usados exige estado compartido entre las réplicas de la aplicación, y un cache que se vacía reabre la reproducción.

### 5. El ID token de OpenID Connect

El **ID token** es un JWT firmado con las reclamaciones del inicio de sesión. Debe comprobarse: la firma con el algoritmo y la clave que tú esperas, `iss` igual al emisor configurado, `aud` que contenga tu identificador de cliente (y `azp` igual al tuyo si hay varias audiencias), `exp` e `iat` con tolerancia y `nonce` igual al que enviaste. Cada reclamación ata el token a algo: el emisor, la aplicación, el instante, la sesión del navegador. En el laboratorio, la configuración ingenua solo verifica la firma; la media añade `iss`, `aud` y `exp`; la estricta añade `nonce`, `azp`, algoritmo fijo y clave por `kid`. El límite: un ID token prueba la autenticación, no autoriza accesos a una API; para eso sirve el token de acceso, que se trató en `SE-P20-C011`.

### 6. Algoritmo: `none` y confusión

El encabezado del token declara con qué algoritmo se firmó. Si el verificador obedece ese encabezado, un atacante escribe `alg=none` y no adjunta firma, o declara un algoritmo simétrico y firma con la clave pública del proveedor, que es de conocimiento general, como si fuera un secreto compartido. Es la **confusión de algoritmo**. La causa es dejar que el dato no confiable decida cómo se verifica; la corrección, recomendada en la RFC 8725, es una lista de algoritmos permitidos definida por la aplicación y una clave asociada a cada algoritmo. La configuración ingenua acepta `none` y la confusión; la media rechaza `none` pero acepta la confusión porque aún lee el algoritmo del encabezado; la estricta fija el algoritmo. El laboratorio modela las claves con un HMAC y una cadena que hace de «clave pública»; es una analogía del mecanismo, no una firma asimétrica real.

### 7. `state`, `nonce`, código y `redirect_uri`

El `state` ata la respuesta del proveedor a la solicitud que hizo este navegador: sin él, un atacante puede hacer que la víctima inicie sesión con la cuenta del atacante. El `nonce` ata el ID token a esa sesión y evita que un token capturado en otra se reutilice. El código de autorización debe ser de un solo uso. La `redirect_uri` debe compararse **exactamente** con las registradas, porque una comparación por prefijo acepta `https://app.example.evil.test/cb` y entrega el código a un tercero. En el laboratorio, la ingenua acepta las cuatro URI abusivas, la media tres (las que empiezan por el prefijo) y la estricta ninguna; solo la estricta invalida el código tras canjearlo. **PKCE** añade una prueba de posesión del código y es la defensa que cubre el robo del código en tránsito; el laboratorio no lo modela y por eso no se mide aquí.

![Barras agrupadas: de 11 aserciones SAML manipuladas, la configuración ingenua acepta 9, la media 5 y la estricta 0; de 16 abusos de OpenID Connect (11 tokens, un código reutilizado y 4 URI de retorno), la ingenua acepta 15, la media 9 y la estricta 0.](../../../content/part-38/figures/se-p38-c012-abusos-aceptados-por-configuracion.svg)

**Cómo leer la figura.** Cada grupo es un protocolo y cada barra una configuración; la altura es el número de casos manipulados que acepta. Las tres configuraciones aceptan el inicio de sesión legítimo, de modo que la diferencia no es de utilidad sino de qué se verifica. **Dónde deja de valer:** la firma es un HMAC modelado, no XML ni RSA; los 11 y 16 casos son los que escribió el autor, no un catálogo exhaustivo.

### 8. Qué abusos cierra cada comprobación

Si se cuenta, para cada abuso, cuántas de las tres configuraciones lo aceptan, aparecen veinte abusos aceptados al menos por una. Nueve los acepta solo la ingenua (falta la firma, falta la audiencia, caducidad, `alg=none`, emisor de otro inquilino, clave indicada por el propio token…); once los aceptan la ingenua y la media. Esos once son los que exigen mirar el contexto: destinatario, emisor, solicitud previa, reproducción, envoltura de firma, confusión de algoritmo, `nonce` ajeno, `kid` desconocido, `azp` ajeno, callback sin `state` y código reutilizado. Ninguno lo acepta la estricta.

![Barras con el número de configuraciones, de tres, que aceptan cada uno de los 20 abusos: nueve los acepta solo la configuración ingenua y once la ingenua y la media; ninguno lo acepta la estricta.](../../../content/part-38/figures/se-p38-c012-configuraciones-que-aceptan-cada-abuso.svg)

**Cómo leer la figura.** Cada barra es un abuso; las coral los acepta una configuración y las doradas dos. Lo importante es la segunda familia: son abusos que una revisión rápida da por cerrados porque «ya se verifica la firma, la audiencia y la caducidad». **Dónde deja de valer:** solo cuenta las configuraciones que definió el autor y los 20 abusos del laboratorio; un producto real tiene combinaciones intermedias que aceptan otros casos, y las cuatro URI de retorno no entran en esta cuenta.

### 9. Tolerancia de reloj

El proveedor y tu aplicación no comparten reloj. Con relojes bien sincronizados (desviación de 1 s) y una aserción de 60 s de vida, la tolerancia 0 rechaza el 1,4 % de inicios legítimos y con 30 s de tolerancia el 0,02 %. Con relojes desajustados (desviación de 45 s) y vida de 60 s, la tolerancia 0 rechaza el 56,4 %, 30 s todavía el 24,8 % y 120 s el 0,3 %; con vida de 300 s, el 44,4 %, el 21,7 % y el 0,3 %. La ventana en que una aserción robada sirve es la vida más el doble de la tolerancia: 300 s para vida 60 s y tolerancia 120 s, y 540 s para vida 300 s y tolerancia 120 s. La tolerancia grande tapa un reloj mal sincronizado en lugar de corregirlo; la primera medida es sincronizar los relojes y la segunda, acotar la tolerancia al desfase real.

![Líneas con el porcentaje de inicios de sesión legítimos rechazados frente a la tolerancia de reloj de 0 a 300 segundos: con relojes sincronizados se rechaza el 1,4 por ciento sin tolerancia; con relojes desajustados (45 s) el 56,4 por ciento con vida de 60 s y el 44,4 con vida de 300 s, y el 0,3 por ciento con 120 s.](../../../content/part-38/figures/se-p38-c012-tolerancia-de-reloj-y-rechazos.svg)

**Cómo leer la figura.** El eje horizontal es la tolerancia y el vertical el porcentaje de rechazos legítimos. La línea de relojes sincronizados casi no se mueve; las de relojes desajustados bajan de golpe entre 30 y 120 s. **Dónde deja de valer:** desviación normal y demora log-normal con parámetros supuestos por el autor; los productos reales traen tolerancias por defecto distintas y la demora de una persona real puede ser mayor.

### 10. SAML o OpenID Connect, y quién inicia el flujo

SAML nació para la federación entre organizaciones con aplicaciones web y sigue siendo habitual en software empresarial heredado; OpenID Connect, construido sobre OAuth 2, es más ligero, usa JSON y sirve también a aplicaciones móviles y de página única. La elección la determina lo que soporta el proveedor y el cliente, no una superioridad abstracta. En ambos, el flujo iniciado por la aplicación (SP-initiated) lleva una solicitud que la aplicación recuerda (`InResponseTo`, `state`, `nonce`), y el flujo iniciado por el proveedor (IdP-initiated) llega sin solicitud previa: por eso la configuración estricta rechaza «aserción no solicitada». Si el negocio exige el segundo, la defensa se desplaza a la audiencia, el cache de usados y una vida corta, y el riesgo aceptado debe declararse.

## Definiciones de trabajo

- **[aserción](../../../glosario/entradas/a/asercion.md):** documento firmado por un proveedor de identidad que afirma una autenticación y sus condiciones.
- **[audiencia](../../../glosario/entradas/a/audiencia.md):** destinatario previsto de una aserción o de un token, expresado como identificador de aplicación.
- **[envoltura de firma](../../../glosario/entradas/e/envoltura-de-firma.md):** ataque que añade un elemento falso junto a uno firmado para que la firma valga y se lea el falso.
- **[nonce](../../../glosario/entradas/n/nonce.md):** valor de un solo uso que ata un ID token a la sesión del navegador que lo pidió.
- **[tolerancia de reloj](../../../glosario/entradas/t/tolerancia-de-reloj.md):** margen que el verificador concede a la diferencia entre relojes al comprobar vigencia.

Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con las especificaciones enlazadas al final.

## Ejemplo mínimo

El fragmento ejecuta el laboratorio con una aserción legítima presentada dos veces y con una aserción envuelta. Antes de ejecutarlo, predice qué acepta la configuración estricta.

```python
import sys
sys.path.insert(0, "scripts")
import experiments_part38_amp as ex

estricta = ex.SPSaml("estricta")
legitima = ex.respuesta([ex.asercion()], "a-1")
print(estricta.acepta(legitima), estricta.acepta(legitima))

envuelta = ex.respuesta([ex.asercion(sujeto="root", id="a-evil"), ex.asercion()], "a-1")
print(ex.SPSaml("media").acepta(envuelta), ex.SPSaml("estricta").acepta(envuelta))
```

Resultado de la ejecución: `ana None` y `root None`. La estricta acepta la aserción legítima la primera vez y la rechaza la segunda (reproducción); ante la aserción envuelta, la media autentica a `root` y la estricta no autentica a nadie. La firma era válida en los dos casos: lo que cambia es qué elemento se lee.

## Ejemplo profesional

La plataforma centraliza la verificación en un único módulo que recibe la respuesta del proveedor y devuelve una identidad o un error tipificado. El módulo fija el emisor, la audiencia, la dirección de retorno exacta y la lista de algoritmos; comprueba la vigencia con una tolerancia de 30 s y un reloj sincronizado; guarda los identificadores usados en un almacén compartido con caducidad igual a la vida de la aserción más la tolerancia; rechaza documentos con más de una aserción. Cada rechazo se registra con el motivo, sin copiar la aserción completa. Compara este diseño con la integración original en tres casos: una aserción de otra aplicación, una repetida y una con `redirect_uri` por prefijo.

## Práctica guiada

1. Predice cuántos de los once casos de SAML acepta cada configuración y ejecuta `python scripts/experiments_part38_amp.py federada`.
2. Para cada abuso aceptado por la media, escribe la comprobación que falta y añádela al verificador.
3. Ejecuta el fragmento del ejemplo mínimo y explica por qué la segunda presentación devuelve `None`.
4. Cambia la holgura de `SPSaml("estricta", 300)` y mide qué abusos nuevos acepta.
5. Calcula con la tabla de tolerancias la ventana de reproducción de tu vida de aserción elegida.
6. Añade un caso nuevo (por ejemplo, un sujeto vacío) y comprueba qué configuración lo detiene.
7. Entrega `federada-log.md` y pide a otra persona que proponga un abuso que no esté en la lista.

## Ejercicios

1. **Condiciones:** lista las seis condiciones de una aserción y asocia a cada una el abuso que cierra.
2. **Envoltura:** explica con un diagrama de dos elementos qué verifica la firma y qué lee el código.
3. **Algoritmo:** escribe la política de algoritmos permitidos de la plataforma y qué ocurre si el encabezado declara otro.
4. **Reloj:** elige tolerancia y vida de aserción para relojes con desviación de 5 s y justifica la ventana resultante.
5. **Flujo:** decide si aceptas inicios de sesión iniciados por el proveedor y qué comprobaciones compensan la falta de solicitud previa.

## Reto verificable

Entrega `federada-log.md` con la tabla de abusos por configuración, la lista de comprobaciones que cierra cada uno y la elección de tolerancia con su ventana. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede nombrar un abuso que la configuración estricta no cubre (por ejemplo, el robo de la sesión ya creada). No se aprueba por declarar «verificamos la firma»: debe mostrarse qué más se verifica.

## Caso conductor

La plataforma de entregas acepta cuentas de tres instituciones y de un proveedor de identidad compartido entre inquilinos (`SE-P38-C002`). Cada comprobación del verificador estricto responde a un incidente posible: la audiencia, a la aserción de otra aplicación; el emisor, al token de otro inquilino; el cache de usados, a la reproducción. Cambia una sola decisión, aceptar flujos iniciados por el proveedor, y revisa qué comprobaciones pasan a ser la única defensa. Relaciona el resultado con la autorización por recurso de `SE-P38-C003`: una identidad correcta no concede por sí sola ningún permiso.

## Preguntas frecuentes

### ¿Si el proveedor de identidad es de confianza, basta con verificar la firma?

No. La confianza en el emisor no cubre a quién va dirigido el documento, si caducó, si ya se usó ni si fue solicitado. En el laboratorio, la configuración que solo verifica la firma acepta 9 de 11 aserciones manipuladas.

### ¿Por qué no basta con fijar una tolerancia grande?

Porque una tolerancia grande alarga la ventana de reproducción (540 s con vida de 300 s y tolerancia de 120 s) y oculta un reloj mal sincronizado. Se corrige primero el reloj y se elige la tolerancia según el desfase real.

### ¿PKCE sustituye al `nonce` y al `state`?

No. PKCE ata el canje del código a quien lo pidió; el `state` ata la respuesta al navegador y el `nonce` ata el token a la sesión. Cubren amenazas distintas, y el laboratorio no modela PKCE.

### ¿Qué hago si mi biblioteca ya valida todo?

Compruébalo con pruebas negativas como las del laboratorio: una biblioteca bien configurada rechaza los casos, una mal configurada no, y ninguna sustituye fijar emisor, audiencia y algoritmos en la configuración.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **una aserción con firma válida entra por un camino al que no iba dirigida**. Presenta a la configuración media una aserción firmada cuyo destinatario es `https://evil.example/acs`. **Síntoma:** autentica al sujeto sin error. **Hipótesis rivales:** (a) la firma es débil; (b) el verificador no comprueba el destinatario ni el emisor. **Prueba:** cambia el emisor y observa que la media también acepta; vuelve a ejecutar con la estricta, que rechaza ambos. **Causa:** la firma responde quién emitió, no para quién ni desde dónde. **Corrección:** comparar audiencia, destinatario y emisor con la configuración. **Regresión:** una prueba por cada abuso de la lista, que falla con la configuración media.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| Entra una persona desde otra aplicación | No se comprueba la audiencia | Comparar audiencia y destinatario con la configuración |
| Un token de otro inquilino abre sesión | No se compara `iss` | Fijar el emisor por inquilino |
| Se acepta `alg=none` o un algoritmo simétrico | El encabezado decide cómo verificar | Lista de algoritmos permitidos y clave por algoritmo |
| Inicios de sesión legítimos fallan por la mañana | Relojes desajustados | Sincronizar relojes y acotar la tolerancia |
| El código llega a un tercero | `redirect_uri` comparada por prefijo | Comparación exacta con las registradas |
| Se acepta la misma aserción dos veces | Sin cache de identificadores usados | Almacén compartido con caducidad |

## Entorno y archivos clave

```text
work/SE-P38-C012/
├── README.md
├── federada/
│   ├── verificador_saml.py
│   └── verificador_oidc.py
├── tests/
│   └── test_abusos.py
└── evidence/federada-log.md
```

El `README` declara plataforma, versión de Python y comandos. El experimento es `python scripts/experiments_part38_amp.py federada`, usa `hmac`, `hashlib`, `json` y `random` con semilla fija (3812 para la tolerancia), y sus recuentos fueron idénticos en CPython 3.12.9 (Windows 11) y 3.12.3 (Ubuntu bajo WSL2).

## Seguridad, ética y accesibilidad

- usa solo identidades y aplicaciones sintéticas en el laboratorio: no pruebes aserciones manipuladas contra un proveedor ni una aplicación que no sean tuyos;
- no registres aserciones ni tokens completos, que contienen datos personales y valen mientras sean vigentes;
- guarda las claves de verificación fuera del código y rótalas con un procedimiento ensayado;
- los mensajes de rechazo al usuario deben ser neutros («no se pudo iniciar sesión») y el motivo detallado solo en el registro interno;
- ofrece una vía alternativa de acceso para quien no pueda usar el proveedor federado y describe los errores con texto accesible.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «integra el inicio de sesión con el proveedor» suele producir un flujo que verifica la firma y crea la sesión. Pídele que enumere las comprobaciones de la lista de esta clase, que escriba una prueba negativa por cada abuso y que declare qué biblioteca decide el algoritmo. Revisa especialmente si lee del documento el algoritmo, el emisor o la clave, y si los identificadores usados sobreviven a un reinicio: es el defecto que aceptó la configuración ingenua.

## Transferencia

Traslada el laboratorio a otro dominio persistente, por ejemplo un portal de pagos ficticio con dos aplicaciones y un proveedor compartido: cambia los identificadores y la vida de la aserción, conserva el procedimiento de contar abusos por configuración y de medir rechazos por tolerancia. La transferencia está lograda cuando separas lo que depende de los once y dieciséis casos del autor de la regla general: cada comprobación ata el documento a algo.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de por qué una firma válida no basta |
| corrección | cifras de abusos y rechazos reproducibles |
| diseño | lista de comprobaciones justificada por el abuso que cierra |
| diagnóstico | reproducción de una aserción mal dirigida con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se probó: XML real, PKCE, robo de sesión |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- [OASIS: Assertions and Protocols for SAML V2.0 (Core)](https://docs.oasis-open.org/security/saml/v2.0/saml-core-2.0-os.pdf) — aserción, condiciones, destinatario e `InResponseTo`; autoridad: OASIS.
- [OASIS: Security and Privacy Considerations for SAML V2.0](https://docs.oasis-open.org/security/saml/v2.0/saml-sec-consider-2.0-os.pdf) — reproducción de mensajes y comprobación de destinatario y audiencia; autoridad: OASIS.
- [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) — ID token, reclamaciones y validación por el cliente; autoridad: OpenID Foundation.
- [RFC 8725: JSON Web Token Best Current Practices](https://www.rfc-editor.org/rfc/rfc8725) — algoritmos permitidos, `none` y validación de emisor y audiencia; autoridad: IETF.
- [RFC 9700: OAuth 2.0 Security Best Current Practice](https://www.rfc-editor.org/rfc/rfc9700) — comparación exacta de `redirect_uri`, PKCE y códigos de un solo uso; autoridad: IETF.
- [OWASP Top 10 2021: A01 Broken Access Control](https://owasp.org/Top10/A01_2021-Broken_Access_Control/) — contexto de las comprobaciones de acceso omitidas; autoridad: OWASP.
- Somorovsky, J. et al., «On Breaking SAML: Be Whoever You Want to Be», USENIX Security 2012 (enlace no verificado en esta ejecución; búscalo por título) — análisis de la envoltura de firma en implementaciones SAML; autoridad: USENIX.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas describan un producto real. Los enlaces con dirección se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron con código 200; el artículo de USENIX se cita por título porque su enlace no se verificó.

## Límites y siguiente paso

Se ejecutó un laboratorio sintético con salidas idénticas en Windows y Ubuntu (WSL2). No se probó ningún proveedor ni biblioteca reales, la firma es un HMAC modelado y las tres configuraciones las definió el autor; PKCE, el robo de una sesión ya creada y la canonicalización de XML quedan fuera. El bloque continúa con `SE-P38-C013`, donde las identidades federadas se convierten en permisos sobre recursos de nube.

## Glosario

- **[proveedor de identidad](../../../glosario/entradas/p/proveedor-de-identidad.md):** sistema que autentica a las personas y emite aserciones o tokens.
- **[audiencia (`aud`)](../../../glosario/entradas/a/audiencia.md):** identificador de la aplicación a la que se dirige una aserción o un token.
- **[confusión de algoritmo](../../../glosario/entradas/c/confusion-de-algoritmo.md):** ataque que hace verificar un token con un algoritmo y una clave distintos de los previstos.
- **[PKCE](../../../glosario/entradas/p/pkce.md):** extensión que ata el canje de un código de autorización a quien lo pidió.
- **[reproducción](../../../glosario/entradas/r/reproduccion.md):** presentación repetida de una aserción o token ya usado.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Aserción](../../../glosario/entradas/a/asercion.md) · [Audiencia](../../../glosario/entradas/a/audiencia.md) · [Confusión de algoritmo](../../../glosario/entradas/c/confusion-de-algoritmo.md) · [Envoltura de firma](../../../glosario/entradas/e/envoltura-de-firma.md) · [Nonce](../../../glosario/entradas/n/nonce.md) · [PKCE](../../../glosario/entradas/p/pkce.md) · [Proveedor de identidad](../../../glosario/entradas/p/proveedor-de-identidad.md) · [Reproducción](../../../glosario/entradas/r/reproduccion.md) · [Tolerancia de reloj](../../../glosario/entradas/t/tolerancia-de-reloj.md).

---

[← SE-P38-C011 — OWASP Top 10 a fondo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md) · [↑ Parte 38](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P38-C012.html) · [SE-P38-C013 — Seguridad en la nube →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c013-seguridad-en-la-nube/README.md)
