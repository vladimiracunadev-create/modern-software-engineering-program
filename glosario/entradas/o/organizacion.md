# Organización

[↑ Glosario](../../README.md) · [← Ordenamiento de tarjetas](./ordenamiento-de-tarjetas.md) · [Origen →](./origen.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md)

## Definición

La estructura de equipos es una fuerza más.

Es uno de los temas de [SE-P28-C001 — Estilos como respuestas a fuerzas de calidad](../../../classes/part-28-estilos-arquitectonicos/se-p28-c001-estilos-como-respuestas-a-fuerzas-de-calidad/README.md), donde se enseña como «Organización».

## Por qué importa

En [SE-P28-C001 — Estilos como respuestas a fuerzas de calidad](../../../classes/part-28-estilos-arquitectonicos/se-p28-c001-estilos-como-respuestas-a-fuerzas-de-calidad/README.md), el tema «Organización» importa porque la estructura de equipos es una fuerza más.

En [SE-P28-C004 — Microservicios y sus costes reales](../../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md), el tema «Organización» importa porque el estilo funciona si hay equipos que lo justifican.

## Cómo funciona

Según [SE-P28-C001 — Estilos como respuestas a fuerzas de calidad](../../../classes/part-28-estilos-arquitectonicos/se-p28-c001-estilos-como-respuestas-a-fuerzas-de-calidad/README.md):

Conway planteó que los sistemas copian la estructura de comunicación de quienes los construyen. Un equipo de seis personas no necesita desplegar de forma independiente porque no hay con quién coordinarse; doce equipos sí. Por eso el atributo «despliegue independiente» pesa 0,05 en el primer perfil y 0,30 en el segundo. Esta fuerza no se mide con un benchmark: se mide contando equipos y dependencias entre ellos, y se revisa cuando la organización cambia.

Según [SE-P28-C004 — Microservicios y sus costes reales](../../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md):

La descripción más citada del estilo enumera rasgos: componentes que son servicios que se despliegan solos, organización por capacidad de negocio y no por capa técnica, propiedad de los datos por servicio, infraestructura automatizada, diseño para el fallo y evolución del conjunto. Lo que compra es autonomía: un equipo cambia, prueba y despliega su servicio sin pedir permiso a los demás. Esa autonomía tiene sentido cuando hay varios equipos cuyos ciclos de cambio se estorban; con un equipo no hay a quién estorbar. Por eso `SE-P28-C001` dio pesos distintos al despliegue independiente según el contexto.

## Ejemplo

Caso medido en la sección «La organización también es una fuerza» de [SE-P28-C001 — Estilos como respuestas a fuerzas de calidad](../../../classes/part-28-estilos-arquitectonicos/se-p28-c001-estilos-como-respuestas-a-fuerzas-de-calidad/README.md):

Conway planteó que los sistemas copian la estructura de comunicación de quienes los construyen. Un equipo de seis personas no necesita desplegar de forma independiente porque no hay con quién coordinarse; doce equipos sí. Por eso el atributo «despliegue independiente» pesa 0,05 en el primer perfil y 0,30 en el segundo. Esta fuerza no se mide con un benchmark: se mide contando equipos y dependencias entre ellos, y se revisa cuando la organización cambia.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Esta fuerza no se mide con un benchmark: se mide contando equipos y dependencias entre ellos, y se revisa cuando la organización cambia. ([SE-P28-C001](../../../classes/part-28-estilos-arquitectonicos/se-p28-c001-estilos-como-respuestas-a-fuerzas-de-calidad/README.md))
- La descripción más citada del estilo enumera rasgos: componentes que son servicios que se despliegan solos, organización por capacidad de negocio y no por capa técnica, propiedad de los datos por servicio, infraestructura automatizada, diseño para el fallo y evolución del conjunto. ([SE-P28-C004](../../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P27-C001](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c001-drivers-restricciones-y-atributos-de-arquitectura/README.md), [SE-P36-C001](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c001-modelos-de-calidad-y-atributos-medibles/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Camino crítico](../c/camino-critico.md), [Contrato compatible](../c/contrato-compatible.md), [Escenario de calidad](../e/escenario-de-calidad.md), [Estilo arquitectónico](../e/estilo-arquitectonico.md), [Latencia de cola](../l/latencia-de-cola.md), [Lector tolerante](../l/lector-tolerante.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P28-C001 — Estilos como respuestas a fuerzas de calidad](../../../classes/part-28-estilos-arquitectonicos/se-p28-c001-estilos-como-respuestas-a-fuerzas-de-calidad/README.md) — [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md), Estilos arquitectónicos.
- [SE-P28-C004 — Microservicios y sus costes reales](../../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md) — [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md), Estilos arquitectónicos.

**También se usa en** (136 clases más lo mencionan; las que más):

[SE-P27-C010](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c010-arquitectura-socio-tecnica-y-limites-de-equipo/README.md), [SE-P40-C004](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c004-credenciales-efimeras-y-oidc/README.md), [SE-P34-C002](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c002-aislamiento-multi-inquilino-y-vecino-ruidoso/README.md), [SE-P51-C001](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md), [SE-P33-C007](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c007-entornos-cuentas-y-separacion-de-responsabilidades/README.md), [SE-P50-C010](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c010-gobierno-de-ia-y-regulacion-eu-ai-act-iso-42001-y-nist-ai-rmf/README.md), [SE-P24-C010](../../../classes/part-24-software-especializado-y-dominios/se-p24-c010-low-code-no-code-y-automatizacion-visual/README.md), [SE-P12-C002](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c002-requisitos-funcionales-y-reglas-de-negocio/README.md).

**Aparece en los casos de estudio:** [Uber](../../../casos/exito/uber.md), [Amazon](../../../casos/exito/amazon.md), [Airbnb](../../../casos/exito/airbnb.md), [Slack](../../../casos/exito/slack.md), [Shopify](../../../casos/exito/shopify.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Ordenamiento de tarjetas](./ordenamiento-de-tarjetas.md) · [Origen →](./origen.md)
