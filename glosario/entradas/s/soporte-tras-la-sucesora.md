# Soporte tras la sucesora

[↑ Glosario](../../README.md) · [← Sondeo de vida](./sondeo-de-vida.md) · [Sorpresa →](./sorpresa.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Plazo durante el cual una versión recibe parches después de publicarse la siguiente.

Definición de trabajo de [SE-P20-C013 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-versionado-y-retiro-de-apis/README.md).

## Por qué importa

La clase donde se define, [SE-P20-C013 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-versionado-y-retiro-de-apis/README.md), existe con este propósito: la clase existe para que cambies una API sin romper a quienes ya la usan, y para que retires una versión sin sorprender a nadie.

## Cómo funciona

Según [SE-P20-C013 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-versionado-y-retiro-de-apis/README.md):

Cada versión viva exige parches de seguridad, una matriz de pruebas, documentación y conocimiento en el equipo. Sin política de retiro, las versiones se acumulan; con una política explícita (por ejemplo, un plazo de soporte tras la sucesora), el número de versiones simultáneas se acota. La política también es una promesa a los clientes: tienen un plazo conocido para migrar.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P20-C013 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-versionado-y-retiro-de-apis/README.md):

La plataforma publica la versión 2 en `/v2/entregas` con `ponderacion`, el estado `devuelta` y `curso` obligatorio, y mantiene la 1 con soporte de doce meses. Todo lo que se añade en la 1 se limita a campos opcionales y está documentado como «los clientes deben ignorar lo desconocido». Las respuestas de la 1 llevan `Deprecation`, `Sunset` y el enlace a la guía; un panel muestra el volumen por cliente; los tres clientes que más tráfico generan reciben contacto directo; hay dos apagados temporales anunciados.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Hay siete versiones vivas** — causa: sin política de retiro. Corrección: plazo de soporte tras la sucesora, publicado. ([SE-P20-C013](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-versionado-y-retiro-de-apis/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Sin política de retiro, las versiones se acumulan; con una política explícita (por ejemplo, un plazo de soporte tras la sucesora), el número de versiones simultáneas se acota. ([SE-P20-C013](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-versionado-y-retiro-de-apis/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C004](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c004-validacion-errores-y-contratos-consistentes/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Plazo](../p/plazo.md), [Versión](../v/version.md), [Cambio aditivo](../c/cambio-aditivo.md), [Cambio compatible](../c/cambio-compatible.md), [Contrato de API](../c/contrato-de-api.md), [Lector tolerante](../l/lector-tolerante.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C013 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-versionado-y-retiro-de-apis/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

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

[↑ Glosario](../../README.md) · [← Sondeo de vida](./sondeo-de-vida.md) · [Sorpresa →](./sorpresa.md)
