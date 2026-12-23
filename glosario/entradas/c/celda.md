# Celda

[↑ Glosario](../../README.md) · [← CDN](./cdn.md) · [Censura →](./censura.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md)

## Definición

Copia completa e independiente de la pila que atiende a un subconjunto de inquilinos.

Definición de trabajo de [SE-P28-C008 — Arquitectura celular y radio de impacto](../../../classes/part-28-estilos-arquitectonicos/se-p28-c008-arquitectura-celular-y-radio-de-impacto/README.md).

## Por qué importa

En [SE-P28-C008 — Arquitectura celular y radio de impacto](../../../classes/part-28-estilos-arquitectonicos/se-p28-c008-arquitectura-celular-y-radio-de-impacto/README.md), el tema «Celda» importa porque unidad independiente con pila completa.

## Cómo funciona

Según [SE-P28-C008 — Arquitectura celular y radio de impacto](../../../classes/part-28-estilos-arquitectonicos/se-p28-c008-arquitectura-celular-y-radio-de-impacto/README.md):

La disponibilidad habitual es un promedio sobre el tiempo; no dice cuántos clientes se ven afectados cuando algo falla. El radio de impacto es la fracción de clientes que quedan sin servicio por un único fallo. En una flota compartida, cualquier fallo que se propague por la flota alcanza al 100 %. El objetivo de las celdas es poner un techo: si hay ocho celdas con un reparto uniforme, un fallo contenido en una celda afecta a una octava parte, el 12,5 %. Ese techo es un escenario de calidad medible en el sentido de `SE-P28-C001` («un fallo de cualquier inquilino afecta como máximo al 15 % de los inquilinos»), y se puede comprobar inyectando el fallo.

Según [SE-P28-C008 — Arquitectura celular y radio de impacto](../../../classes/part-28-estilos-arquitectonicos/se-p28-c008-arquitectura-celular-y-radio-de-impacto/README.md):

Tras el incidente del martes, el equipo de *Avisos* calcula el radio de impacto de cada opción. Con ocho celdas, el 12,5 %; con fragmentación aleatoria sobre la flota existente, un 3,6 % caído del todo con un venenoso. El equipo descarta empezar con celdas completas porque el costo de capacidad del 20 % y la operación de ocho copias superan lo que puede asumir este año, y elige un camino por etapas: primero un tope de reintentos por inquilino y un cortacircuitos (para que el cliente que reintenta no tumbe trabajadores), después fragmentación aleatoria de dos trabajadores de ocho para los envíos, y celdas solo para el cliente más grande, que se aísla en una celda propia.

## Ejemplo

Ejemplo de [SE-P28-C008 — Arquitectura celular y radio de impacto](../../../classes/part-28-estilos-arquitectonicos/se-p28-c008-arquitectura-celular-y-radio-de-impacto/README.md) (sección «Ejemplo mínimo»):

Cada inquilino elige la celda donde su puntaje es máximo. Añadir `c8` solo roba los inquilinos para quienes `c8` gana, y el resto conserva su celda.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Lo esencial es que no comparte estado con otras celdas. ([SE-P28-C008](../../../classes/part-28-estilos-arquitectonicos/se-p28-c008-arquitectura-celular-y-radio-de-impacto/README.md))
- **Fallo.** Con las celdas ya en producción, un despliegue defectuoso de la capa de enrutamiento deja sin servicio a todas las universidades durante veinte minutos. ([SE-P28-C008](../../../classes/part-28-estilos-arquitectonicos/se-p28-c008-arquitectura-celular-y-radio-de-impacto/README.md))

## Relación con otros conceptos

- **Prerrequisito:** [Inquilino](../i/inquilino.md).
- **Ver también:** [Enrutador](../e/enrutador.md), [Enrutador de celdas](../e/enrutador-de-celdas.md), [Fragmentación aleatoria](../f/fragmentacion-aleatoria.md), [Hash por encuentro](../h/hash-por-encuentro.md), [Inquilino venenoso](../i/inquilino-venenoso.md), [Multiplexación estadística](../m/multiplexacion-estadistica.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P28-C008 — Arquitectura celular y radio de impacto](../../../classes/part-28-estilos-arquitectonicos/se-p28-c008-arquitectura-celular-y-radio-de-impacto/README.md) — [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md), Estilos arquitectónicos.

**También se usa en** (133 clases más lo mencionan; las que más):

[SE-P08-C005](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c005-repl-notebooks-y-desarrollo-exploratorio/README.md), [SE-P24-C009](../../../classes/part-24-software-especializado-y-dominios/se-p24-c009-sistemas-geoespaciales-y-temporales/README.md), [SE-P33-C001](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c001-iaas-paas-saas-y-responsabilidad-compartida/README.md), [SE-P12-C010](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c010-ambiguedad-contradiccion-e-incompletitud/README.md), [SE-P28-C001](../../../classes/part-28-estilos-arquitectonicos/se-p28-c001-estilos-como-respuestas-a-fuerzas-de-calidad/README.md), [SE-P23-C011](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c011-taller-elegir-y-aislar-un-runtime-para-una-carga-no-confiable/README.md), [SE-P28-C011](../../../classes/part-28-estilos-arquitectonicos/se-p28-c011-taller-seleccionar-un-estilo-con-escenarios-de-calidad/README.md), [SE-P21-C005](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c005-permisos-sensores-y-capacidades-del-dispositivo/README.md).

**Aparece en los casos de estudio:** [Uber](../../../casos/exito/uber.md), [Mercado Libre](../../../casos/exito/mercado-libre.md), [Amazon](../../../casos/exito/amazon.md), [Slack](../../../casos/exito/slack.md), [Discord](../../../casos/exito/discord.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← CDN](./cdn.md) · [Censura →](./censura.md)
