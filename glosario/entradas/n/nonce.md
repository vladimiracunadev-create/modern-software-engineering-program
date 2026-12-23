# Nonce

[↑ Glosario](../../README.md) · [← Nombre accesible](./nombre-accesible.md) · [Normalización →](./normalizacion.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Valor que no debe repetirse con la misma clave; no es secreto.

Definición de trabajo de [SE-P38-C005 — Criptografía aplicada y gestión de claves](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c005-criptografia-aplicada-y-gestion-de-claves/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P20-C011 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md): Valor que liga un `id_token` a una sesión concreta del cliente.
- En [SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md): Valor de un solo uso que ata un ID token a la sesión del navegador que lo pidió.

## Por qué importa

En [SE-P38-C005 — Criptografía aplicada y gestión de claves](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c005-criptografia-aplicada-y-gestion-de-claves/README.md), el tema «Cifrado autenticado y nonces» importa porque el nonce repetido destruye la confidencialidad sin que haya error visible.

## Cómo funciona

Según [SE-P38-C005 — Criptografía aplicada y gestión de claves](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c005-criptografia-aplicada-y-gestion-de-claves/README.md):

Un cifrado de flujo (y los modos de contador, entre ellos GCM) produce una secuencia pseudoaleatoria a partir de la clave y un **nonce** (número usado una vez) y la combina por XOR con el mensaje. Si dos mensajes usan la misma clave y el mismo nonce, comparten la secuencia, y el XOR de los dos textos cifrados es el XOR de los dos textos en claro: quien conoce uno recupera el otro entero, y quien conoce una parte común (una plantilla, una cabecera, un formato) recupera esa parte del otro. No hay mensaje de error: todo funciona. El nonce debe ser **único por clave**, no secreto.

Según [SE-P38-C005 — Criptografía aplicada y gestión de claves](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c005-criptografia-aplicada-y-gestion-de-claves/README.md):

Reproduce el fallo clásico de la clase: **un nonce repetido que no produce ningún error**. Reinicia el contador de nonces a cero, cifra dos comentarios y calcula el XOR de los textos cifrados.

## Ejemplo

Ejemplo de [SE-P38-C005 — Criptografía aplicada y gestión de claves](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c005-criptografia-aplicada-y-gestion-de-claves/README.md) (sección «Ejemplo mínimo»):

Imprime `b'nota: 70/70 '`: el segundo mensaje, sin usar la clave. Registra versión de Python, comando y salida; después cambia el nonce de `m2` y comprueba que la salida deja de ser legible.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Un mensaje se lee sin la clave** — causa: nonce repetido con la misma clave. Corrección: nonce aleatorio de 96 bits o contador persistente y una clave nueva antes del límite. ([SE-P38-C005](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c005-criptografia-aplicada-y-gestion-de-claves/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Si dos mensajes usan la misma clave y el mismo nonce, comparten la secuencia, y el XOR de los dos textos cifrados es el XOR de los dos textos en claro: quien conoce uno recupera el otro entero, y quien conoce una parte común (una plantilla, una cabecera, un formato) recupera esa parte del otro. ([SE-P38-C005](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c005-criptografia-aplicada-y-gestion-de-claves/README.md))
- **un nonce repetido que no produce ningún error**. ([SE-P38-C005](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c005-criptografia-aplicada-y-gestion-de-claves/README.md))

## Relación con otros conceptos

- **Prerrequisito:** [Token](../t/token.md).
- **Ver también:** [Id_token](../i/id-token.md), [Secreto](../s/secreto.md), [Valor](../v/valor.md), [Audiencia](../a/audiencia.md), [Cifrado autenticado](../c/cifrado-autenticado.md), [Cifrado de sobre](../c/cifrado-de-sobre.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C011 — OAuth 2 y OpenID Connect a fondo](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-oauth-2-y-openid-connect-a-fondo/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.
- [SE-P38-C005 — Criptografía aplicada y gestión de claves](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c005-criptografia-aplicada-y-gestion-de-claves/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.
- [SE-P38-C012 — Identidad federada: SAML y OIDC](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.

**También se usa en** (3 clases más lo mencionan; las que más):

[SE-P24-C008](../../../classes/part-24-software-especializado-y-dominios/se-p24-c008-blockchain-consenso-y-contratos-inteligentes/README.md), [SE-P19-C008](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c008-seguridad-del-navegador-y-politicas-de-contenido/README.md), [SE-P23-C007](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c007-hardware-seguro-tee-y-atestacion/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [NIST SP 800-38D](https://csrc.nist.gov/pubs/sp/800/38/d/final) — GCM, IV y límite por clave; autoridad: NIST.
- [NIST SP 800-57 Parte 1 Rev. 5](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) — gestión del ciclo de vida de las claves; autoridad: NIST.
- [OWASP Cryptographic Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html) — almacenamiento criptográfico; autoridad: OWASP.
- [Crosby, Wallach y Riedi, 2009](https://doi.org/10.1145/1455526.1455530) — límites de los ataques de tiempo remotos; autoridad: ACM Transactions on Information and System Security.
- [Saltzer y Schroeder, 1975](https://doi.org/10.1109/PROC.1975.9939) — economía de mecanismo y diseño abierto; autoridad: Proceedings of the IEEE.

---

[↑ Glosario](../../README.md) · [← Nombre accesible](./nombre-accesible.md) · [Normalización →](./normalizacion.md)
