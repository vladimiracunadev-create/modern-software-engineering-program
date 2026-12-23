# Conformidad

[↑ Glosario](../../README.md) · [← Conflictos entre atributos](./conflictos-entre-atributos.md) · [Conformista →](./conformista.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Proporción de estándares que cumple una aplicación.

Definición de trabajo de [SE-P51-C010 — Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P20-C012 — Proyecto: servicio contractual operable](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-proyecto-servicio-contractual-operable/README.md): Grado en que la implementación cumple lo que el contrato declara.

## Por qué importa

La clase donde se define, [SE-P51-C010 — Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md), existe con este propósito: la clase existe para que entiendas el gobierno de arquitectura como un mecanismo concreto y no como una reunión mensual: reglas escritas (estándares), quién las hace cumplir (un comité o un responsable), cómo se piden y se vencen las excepciones, cómo se mide la conformidad del portafolio de aplicaciones y cómo se decide entre **construir, comprar o reutilizar** una solución con su **costo total de propiedad** (TCO, *total cost of ownership*) y su **costo de salida**.

## Cómo funciona

Según [SE-P51-C010 — Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md):

De ocho aplicaciones evaluadas contra seis estándares, el portal ciudadano cumple 6; cobranza, 5; el CRM, 4; el gestor documental, 3; el catastro y las patentes, 2 cada uno; el sistema de permisos, 1; y la ficha social, 0. La conformidad global es 47,9 %. Los estándares menos cumplidos son el despliegue automatizado (una aplicación de ocho), el contrato documentado (dos) y la identidad central (cuatro).

Según [SE-P51-C010 — Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md):

El gobierno saca tres acciones concretas: renovar o cerrar X01 de inmediato (riesgo 3 vencido), llevar el sistema de permisos y la ficha social al plan de inversión (conformidad más baja con prioridad alta y media) y exigir un costo de salida en toda compra. El ADR de la decisión de construir, comprar o reutilizar incluye el costo de salida y el supuesto de precio.

## Ejemplo

Ejemplo de [SE-P51-C010 — Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md) (sección «Ejemplo profesional»):

El gobierno saca tres acciones concretas: renovar o cerrar X01 de inmediato (riesgo 3 vencido), llevar el sistema de permisos y la ficha social al plan de inversión (conformidad más baja con prioridad alta y media) y exigir un costo de salida en toda compra. El ADR de la decisión de construir, comprar o reutilizar incluye el costo de salida y el supuesto de precio.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **El contrato y el código divergen** — causa: no hay comprobación de conformidad. Corrección: comparador en la integración continua con esquema cerrado. ([SE-P20-C012](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-proyecto-servicio-contractual-operable/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- La conformidad no ordena por sí sola: el sistema de permisos cumple 1 de 6, pero sostiene la capacidad de prioridad 10 (`SE-P51-C002`). ([SE-P51-C010](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C011](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-taller-reparar-una-api-insegura-e-inconsistente/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Contrato](./contrato.md), [Burn rate](../b/burn-rate.md), [Comité de revisión de arquitectura](./comite-de-revision-de-arquitectura.md), [Costo de salida](./costo-de-salida.md), [Estándar interno](../e/estandar-interno.md), [Excepción](../e/excepcion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C012 — Proyecto: servicio contractual operable](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-proyecto-servicio-contractual-operable/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.
- [SE-P51-C010 — Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md) — [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md), Arquitectura empresarial y de soluciones.

**También se usa en** (22 clases más lo mencionan; las que más):

[SE-P14-C012](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c012-proyecto-prototipo-accesible-evaluado-con-usuarios/README.md), [SE-P14-C005](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c005-accesibilidad-perceptible-operable-y-comprensible/README.md), [SE-P50-C010](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c010-gobierno-de-ia-y-regulacion-eu-ai-act-iso-42001-y-nist-ai-rmf/README.md), [SE-P37-C003](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c003-automocion-iso-26262-y-niveles-asil/README.md), [SE-P37-C004](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c004-aviacion-do-178c-do-254-y-arp4754/README.md), [SE-P37-C005](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c005-dispositivos-medicos-iec-62304/README.md), [SE-P38-C010](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c010-cumplimiento-evidencia-y-limites-legales/README.md), [SE-P00-C010](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c010-como-leer-estandares-documentacion-y-literatura-tecnica/README.md).

**Aparece en los casos de estudio:** [TSB Bank](../../../casos/fallo/tsb.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Google SRE Book: Service Level Objectives](https://sre.google/sre-book/service-level-objectives/) — indicadores, objetivos y presupuesto de error; autoridad: Google.
- [Google SRE Book: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — señales y alertas sobre síntomas; autoridad: Google.
- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html) — descripción de contratos de API; autoridad: OpenAPI Initiative.
- [JSON Schema 2020-12: Validation](https://json-schema.org/draft/2020-12/json-schema-validation) — esquemas cerrados de entrada y salida; autoridad: proyecto JSON Schema.
- [HTTP Semantics (RFC 9110)](https://www.rfc-editor.org/rfc/rfc9110) — semántica de métodos y códigos de estado; autoridad: IETF.

---

[↑ Glosario](../../README.md) · [← Conflictos entre atributos](./conflictos-entre-atributos.md) · [Conformista →](./conformista.md)
