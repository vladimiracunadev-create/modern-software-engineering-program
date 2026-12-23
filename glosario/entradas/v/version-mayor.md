# Versión mayor

[↑ Glosario](../../README.md) · [← Versión etiquetada](./version-etiquetada.md) · [Versión mínima soportada →](./version-minima-soportada.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Conjunto de cambios compatibles bajo un mismo identificador; un cambio incompatible exige una nueva.

Definición de trabajo de [SE-P20-C015 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md).

## Por qué importa

La clase donde se define, [SE-P20-C015 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md), existe con este propósito: la clase existe para que cambies una API sin romper a quienes ya la usan, y para que retires una versión sin sorprender a nadie.

## Cómo funciona

Según [SE-P20-C015 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md):

Hay tres estrategias habituales. **En la ruta** (`/v2/entregas`): visible, fácil de enrutar y de cachear, pero obliga a cada cliente a cambiar la dirección. **En una cabecera o en el tipo de medio** (`Accept: application/vnd.plataforma.v2+json`): mantiene la dirección del recurso estable, pero es menos visible, complica la caché (la respuesta varía según la cabecera) y se prueba peor con un navegador. **Por fecha fijada a la cuenta** (cada cliente queda atado a la versión vigente cuando se registró y la cambia cuando decide): permite cambios frecuentes sin que nadie se rompa, a costa de mantener muchas variantes internas. Google AIP-185 recomienda solo versiones mayores en la ruta y tratar el resto como cambios compatibles. La estrategia no importa más que la disciplina: cambiar dentro de una versión solo lo compatible.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P20-C015 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md):

La plataforma publica la versión 2 en `/v2/entregas` con `ponderacion`, el estado `devuelta` y `curso` obligatorio, y mantiene la 1 con soporte de doce meses. Todo lo que se añade en la 1 se limita a campos opcionales y está documentado como «los clientes deben ignorar lo desconocido». Las respuestas de la 1 llevan `Deprecation`, `Sunset` y el enlace a la guía; un panel muestra el volumen por cliente; los tres clientes que más tráfico generan reciben contacto directo; hay dos apagados temporales anunciados.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P20-C015 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md)) son:

- **Un cliente se cae con un campo nuevo** — causa: lector estricto sin tolerancia. Corrección: contrato con campos abiertos y prueba con campos extra.
- **La app falla con un valor nuevo de enumeración** — causa: enumeración tratada como cerrada. Corrección: valor por defecto para lo desconocido.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Google AIP-185 recomienda solo versiones mayores en la ruta y tratar el resto como cambios compatibles. ([SE-P20-C015](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C004](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c004-validacion-errores-y-contratos-consistentes/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Cambio compatible](../c/cambio-compatible.md), [Cambio incompatible](../c/cambio-incompatible.md), [Conjunto](../c/conjunto.md), [Cambio aditivo](../c/cambio-aditivo.md), [Contrato de API](../c/contrato-de-api.md), [Lector tolerante](../l/lector-tolerante.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C015 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

**También se usa en** (15 clases más lo mencionan; las que más):

[SE-P13-C008](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c008-compatibilidad-versionado-y-evolucion-de-contratos/README.md), [SE-P20-C016](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md), [SE-P43-C004](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c004-dependencias-obsoletas-y-riesgo-acumulado/README.md), [SE-P43-C006](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c006-migraciones-de-runtime-lenguaje-y-framework/README.md), [SE-P09-C007](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c007-plugins-extensiones-y-puntos-de-integracion/README.md), [SE-P18-C001](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c001-diseno-de-interfaces-de-linea-de-comandos/README.md), [SE-P18-C010](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c010-telemetria-opt-in-y-privacidad-en-herramientas/README.md), [SE-P32-C006](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c006-consistencia-disponibilidad-y-particiones/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Google AIP-185: API Versioning](https://google.aip.dev/185) — versiones mayores en la ruta; autoridad: Google (guía de diseño).
- [Semantic Versioning 2.0.0](https://semver.org/) — significado de los números de versión y de los cambios incompatibles; autoridad: proyecto Semantic Versioning (convención, no norma).
- [Google AIP-180: Backwards compatibility](https://google.aip.dev/180) — cambios compatibles e incompatibles; autoridad: Google (guía de diseño).
- [The Sunset HTTP Header Field (RFC 8594)](https://www.rfc-editor.org/rfc/rfc8594) — fecha de retiro de un recurso; autoridad: IETF.
- [The Deprecation HTTP Response Header Field (RFC 9745)](https://www.rfc-editor.org/rfc/rfc9745) — anuncio de obsolescencia; autoridad: IETF.

---

[↑ Glosario](../../README.md) · [← Versión etiquetada](./version-etiquetada.md) · [Versión mínima soportada →](./version-minima-soportada.md)
