# Cambio aditivo

[↑ Glosario](../../README.md) · [← Callbacks, promesas y corrutinas](./callbacks-promesas-y-corrutinas.md) · [Cambio compatible →](./cambio-compatible.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Cambio que solo añade; compatible o no según el lector.

Definición de trabajo de [SE-P20-C015 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md).

## Por qué importa

La clase donde se define, [SE-P20-C015 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md), existe con este propósito: la clase existe para que cambies una API sin romper a quienes ya la usan, y para que retires una versión sin sorprender a nadie.

## Cómo funciona

Según [SE-P20-C015 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md):

Ayuda, pero no obliga: un cliente que valida contra un esquema cerrado seguirá rompiéndose. Por eso conviene ofrecer esquemas con campos abiertos, probar la API con lectores estrictos en un entorno de prueba y avisar de los cambios aditivos antes de aplicarlos.

Según [SE-P20-C015 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md):

Reproduce el fallo de la clase: **un cambio aditivo rompe a un cliente que no tocó nada**. Añade el estado `devuelta` a la respuesta y ejecuta el lector con la enumeración cerrada. **Síntoma:** el panel de docentes muestra una pantalla en blanco al recibir una entrega devuelta. **Hipótesis rivales:** (a) el servidor devuelve un dato corrupto; (b) el cliente no conoce el valor nuevo. **Prueba:** captura la respuesta, compárala con el esquema que el cliente conocía y ejecuta ambos lectores. **Causa:** el valor nuevo cae fuera de una enumeración que el cliente trataba como cerrada. **Corrección:** documentar la enumeración como abierta, tratar los valores desconocidos con un comportamiento por defecto en el cliente y probar con un valor desconocido.

## Ejemplo

Ejemplo de [SE-P20-C015 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md) (sección «Preguntas frecuentes»):

Ayuda, pero no obliga: un cliente que valida contra un esquema cerrado seguirá rompiéndose. Por eso conviene ofrecer esquemas con campos abiertos, probar la API con lectores estrictos en un entorno de prueba y avisar de los cambios aditivos antes de aplicarlos.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P20-C015 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md)) son:

- **Un cliente se cae con un campo nuevo** — causa: lector estricto sin tolerancia. Corrección: contrato con campos abiertos y prueba con campos extra.
- **La app falla con un valor nuevo de enumeración** — causa: enumeración tratada como cerrada. Corrección: valor por defecto para lo desconocido.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Por eso conviene ofrecer esquemas con campos abiertos, probar la API con lectores estrictos en un entorno de prueba y avisar de los cambios aditivos antes de aplicarlos. ([SE-P20-C015](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md))
- **un cambio aditivo rompe a un cliente que no tocó nada**. ([SE-P20-C015](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C004](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c004-validacion-errores-y-contratos-consistentes/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Cambio compatible](./cambio-compatible.md), [Contrato de API](./contrato-de-api.md), [Lector tolerante](../l/lector-tolerante.md), [Soporte tras la sucesora](../s/soporte-tras-la-sucesora.md), [Telemetría de versión](../t/telemetria-de-version.md), [Versión mayor](../v/version-mayor.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C015 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P36-C009](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c009-compatibilidad-portabilidad-e-interoperabilidad/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Semantic Versioning 2.0.0](https://semver.org/) — significado de los números de versión y de los cambios incompatibles; autoridad: proyecto Semantic Versioning (convención, no norma).
- [Google AIP-185: API Versioning](https://google.aip.dev/185) — versiones mayores en la ruta; autoridad: Google (guía de diseño).
- [Google AIP-180: Backwards compatibility](https://google.aip.dev/180) — cambios compatibles e incompatibles; autoridad: Google (guía de diseño).
- [The Sunset HTTP Header Field (RFC 8594)](https://www.rfc-editor.org/rfc/rfc8594) — fecha de retiro de un recurso; autoridad: IETF.
- [The Deprecation HTTP Response Header Field (RFC 9745)](https://www.rfc-editor.org/rfc/rfc9745) — anuncio de obsolescencia; autoridad: IETF.

---

[↑ Glosario](../../README.md) · [← Callbacks, promesas y corrutinas](./callbacks-promesas-y-corrutinas.md) · [Cambio compatible →](./cambio-compatible.md)
