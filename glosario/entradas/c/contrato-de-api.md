# Contrato de API

[↑ Glosario](../../README.md) · [← Contrato compatible](./contrato-compatible.md) · [Contrato de arquitectura →](./contrato-de-arquitectura.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Descripción de qué se puede pedir y qué se devuelve, con sus formas y errores.

Definición de trabajo de [SE-P20-C013 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-versionado-y-retiro-de-apis/README.md).

## Por qué importa

La clase donde se define, [SE-P20-C013 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-versionado-y-retiro-de-apis/README.md), existe con este propósito: la clase existe para que cambies una API sin romper a quienes ya la usan, y para que retires una versión sin sorprender a nadie.

## Cómo funciona

[SE-P20-C013 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-versionado-y-retiro-de-apis/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P20-C013 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-versionado-y-retiro-de-apis/README.md):

La plataforma publica la versión 2 en `/v2/entregas` con `ponderacion`, el estado `devuelta` y `curso` obligatorio, y mantiene la 1 con soporte de doce meses. Todo lo que se añade en la 1 se limita a campos opcionales y está documentado como «los clientes deben ignorar lo desconocido». Las respuestas de la 1 llevan `Deprecation`, `Sunset` y el enlace a la guía; un panel muestra el volumen por cliente; los tres clientes que más tráfico generan reciben contacto directo; hay dos apagados temporales anunciados.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P20-C013 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-versionado-y-retiro-de-apis/README.md)) son:

- **Un cliente se cae con un campo nuevo** — causa: lector estricto sin tolerancia. Corrección: contrato con campos abiertos y prueba con campos extra.
- **La app falla con un valor nuevo de enumeración** — causa: enumeración tratada como cerrada. Corrección: valor por defecto para lo desconocido.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P20-C013 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-versionado-y-retiro-de-apis/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron tres experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió ninguna API real, ni clientes reales ni su respuesta a un aviso: las probabilidades de migrar son supuestos del autor.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C004](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c004-validacion-errores-y-contratos-consistentes/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Cambio aditivo](./cambio-aditivo.md), [Cambio compatible](./cambio-compatible.md), [Lector tolerante](../l/lector-tolerante.md), [Soporte tras la sucesora](../s/soporte-tras-la-sucesora.md), [Telemetría de versión](../t/telemetria-de-version.md), [Versión mayor](../v/version-mayor.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C013 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-versionado-y-retiro-de-apis/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

**También se usa en** (6 clases más lo mencionan; las que más):

[SE-P45-C007](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c007-diseno-por-contrato-y-pruebas-de-contrato-como-oraculo/README.md), [SE-P49-C007](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c007-interoperabilidad-entre-agentes-mcp-y-a2a/README.md), [SE-P00-C011](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c011-taller-anatomia-verificable-de-un-producto-real/README.md), [SE-P20-C017](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-proyecto-servicio-contractual-operable/README.md), [SE-P35-C003](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c003-integracion-componentes-y-contratos/README.md), [SE-P51-C010](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html) — descripción formal de un contrato de API; autoridad: OpenAPI Initiative.
- [Semantic Versioning 2.0.0](https://semver.org/) — significado de los números de versión y de los cambios incompatibles; autoridad: proyecto Semantic Versioning (convención, no norma).
- [Google AIP-185: API Versioning](https://google.aip.dev/185) — versiones mayores en la ruta; autoridad: Google (guía de diseño).
- [Google AIP-180: Backwards compatibility](https://google.aip.dev/180) — cambios compatibles e incompatibles; autoridad: Google (guía de diseño).
- [The Sunset HTTP Header Field (RFC 8594)](https://www.rfc-editor.org/rfc/rfc8594) — fecha de retiro de un recurso; autoridad: IETF.

---

[↑ Glosario](../../README.md) · [← Contrato compatible](./contrato-compatible.md) · [Contrato de arquitectura →](./contrato-de-arquitectura.md)
