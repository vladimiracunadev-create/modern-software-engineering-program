# Comisión

[↑ Glosario](../../README.md) · [← Combustible](./combustible.md) · [Comité de revisión de arquitectura →](./comite-de-revision-de-arquitectura.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 34](../../../classes/part-34-saas-y-plataformas-de-producto/README.md)

## Definición

Parte de cada venta que retiene la plataforma.

Definición de trabajo de [SE-P34-C008 — Marketplaces y plataformas de dos lados](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c008-marketplaces-y-plataformas-de-dos-lados/README.md).

## Por qué importa

En [SE-P34-C008 — Marketplaces y plataformas de dos lados](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c008-marketplaces-y-plataformas-de-dos-lados/README.md), el tema «Comisión y reparto» importa porque el costo fijo del pago pesa más en ventas pequeñas.

## Cómo funciona

Según [SE-P34-C008 — Marketplaces y plataformas de dos lados](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c008-marketplaces-y-plataformas-de-dos-lados/README.md):

Es imposible atraer a compradores sin vendedores y viceversa, por lo que las plataformas resuelven el círculo comenzando por un lado y por un segmento acotado (una ciudad, una categoría, una comunidad). Las tácticas habituales son: subvencionar al lado difícil (comisión cero, pagos garantizados, incentivos), aportar la oferta inicial (la plataforma publica los primeros productos o contrata a los primeros proveedores), concentrar la masa en un mercado pequeño hasta que funcione y luego expandir, y ofrecer valor a un lado aunque el otro aún no esté (una herramienta útil por sí sola que atrae a vendedores).

Según [SE-P34-C008 — Marketplaces y plataformas de dos lados](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c008-marketplaces-y-plataformas-de-dos-lados/README.md):

Para el dinero, el equipo delega en un proveedor de cuentas conectadas: la plataforma crea las cuentas de los autores con verificación de identidad, cobra al comprador, retiene los fondos siete días y libera descontando comisión y costo del procesador. Fija un mínimo de 5,00 por plantilla para que el costo fijo del procesador no deje al autor menos del 80 %, y muestra al autor el reparto exacto antes de publicar. Define la política de disputa (reembolso automático si la plantilla no abre; revisión humana si la causa es subjetiva), un canal para reportar copias y un registro de decisiones de moderación.

## Ejemplo

Ejemplo de [SE-P34-C008 — Marketplaces y plataformas de dos lados](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c008-marketplaces-y-plataformas-de-dos-lados/README.md) (sección «Ejemplo profesional»):

Para el dinero, el equipo delega en un proveedor de cuentas conectadas: la plataforma crea las cuentas de los autores con verificación de identidad, cobra al comprador, retiene los fondos siete días y libera descontando comisión y costo del procesador. Fija un mínimo de 5,00 por plantilla para que el costo fijo del procesador no deje al autor menos del 80 %, y muestra al autor el reparto exacto antes de publicar. Define la política de disputa (reembolso automático si la plantilla no abre; revisión humana si la causa es subjetiva), un canal para reportar copias y un registro de decisiones de moderación.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Una comisión sobre la venta (un porcentaje que paga el vendedor) tiene la ventaja de alinear el ingreso con el éxito del vendedor: no cobra si no se vende. ([SE-P34-C008](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c008-marketplaces-y-plataformas-de-dos-lados/README.md))
- **Fallo.** Tres semanas después de bajar la comisión de «Plantillas» de 15 % a 10 % para atraer autores, el ingreso de la plataforma baja un 31 % y el número de autores activos solo sube un 4 %. ([SE-P34-C008](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c008-marketplaces-y-plataformas-de-dos-lados/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P11-C001](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c001-modelos-de-negocio-y-sostenibilidad/README.md), [SE-P24-C006](../../../classes/part-24-software-especializado-y-dominios/se-p24-c006-fintech-contabilidad-e-invariantes-monetarias/README.md), [SE-P34-C001](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c001-que-hace-distinto-a-un-producto-saas/README.md), [SE-P34-C007](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c007-precios-empaquetado-y-limites-por-plan/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Plataforma](../p/plataforma.md), [Arranque en frío](../a/arranque-en-frio.md), [Custodia](./custodia.md), [Desintermediación](../d/desintermediacion.md), [Efecto de red cruzado](../e/efecto-de-red-cruzado.md), [KYC](../k/kyc.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P34-C008 — Marketplaces y plataformas de dos lados](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c008-marketplaces-y-plataformas-de-dos-lados/README.md) — [Parte 34](../../../classes/part-34-saas-y-plataformas-de-producto/README.md), SaaS y plataformas de producto.

**También se usa en** (14 clases más lo mencionan; las que más):

[SE-P34-C009](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c009-pagos-idempotencia-y-conciliacion/README.md), [SE-P24-C006](../../../classes/part-24-software-especializado-y-dominios/se-p24-c006-fintech-contabilidad-e-invariantes-monetarias/README.md), [SE-P50-C010](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c010-gobierno-de-ia-y-regulacion-eu-ai-act-iso-42001-y-nist-ai-rmf/README.md), [SE-P49-C012](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c012-proyecto-sistema-con-llm-evaluado-y-operable/README.md), [SE-P11-C001](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c001-modelos-de-negocio-y-sostenibilidad/README.md), [SE-P24-C008](../../../classes/part-24-software-especializado-y-dominios/se-p24-c008-blockchain-consenso-y-contratos-inteligentes/README.md), [SE-P24-C011](../../../classes/part-24-software-especializado-y-dominios/se-p24-c011-taller-comparar-riesgos-entre-dominios/README.md), [SE-P37-C001](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c001-riesgo-peligro-y-seguridad-funcional-hara-fmea-fta-y-stpa/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md), [WhatsApp](../../../casos/exito/whatsapp.md), [Uber](../../../casos/exito/uber.md), [Mercado Libre](../../../casos/exito/mercado-libre.md), [Amazon](../../../casos/exito/amazon.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «take rate».

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Combustible](./combustible.md) · [Comité de revisión de arquitectura →](./comite-de-revision-de-arquitectura.md)
