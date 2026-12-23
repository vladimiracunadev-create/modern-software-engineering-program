# Traducción

[↑ Glosario](../../README.md) · [← Trade-off](./trade-off.md) · [Traducción con pérdida →](./traduccion-con-perdida.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md)

## Definición

Una **capa anticorrupción** es un componente cuya única tarea es traducir entre el modelo externo y el propio, y es el único lugar que conoce ambos. Traduce cuatro cosas: **nombres** (`cod_alumno` a `estudiante_id`), **formatos y unidades** (coma decimal, escala de 0 a 100, formatos de fecha), **vocabulario** (nueve códigos de estado a los cuatro conceptos de la plataforma) y **estructura** (un registro plano a un agregado).

Explicación de la sección «Traducción» de [SE-P31-C009 — Anti-corruption layers y traducción de modelos](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c009-anti-corruption-layers-y-traduccion-de-modelos/README.md).

## Por qué importa

En [SE-P31-C009 — Anti-corruption layers y traducción de modelos](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c009-anti-corruption-layers-y-traduccion-de-modelos/README.md), el tema «Traducción» importa porque convertir formato, unidad y vocabulario en un solo lugar.

En [SE-P01-C011 — Taller: observar un programa desde el código hasta la máquina](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c011-taller-observar-un-programa-desde-el-codigo-hasta-la-maquina/README.md), el tema «Traducción» importa porque fuente, AST y bytecode

## Cómo funciona

Según [SE-P31-C009 — Anti-corruption layers y traducción de modelos](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c009-anti-corruption-layers-y-traduccion-de-modelos/README.md), en la sección «Traducción»:

Una **capa anticorrupción** es un componente cuya única tarea es traducir entre el modelo externo y el propio, y es el único lugar que conoce ambos. Traduce cuatro cosas: **nombres** (`cod_alumno` a `estudiante_id`), **formatos y unidades** (coma decimal, escala de 0 a 100, formatos de fecha), **vocabulario** (nueve códigos de estado a los cuatro conceptos de la plataforma) y **estructura** (un registro plano a un agregado). Todo lo que sale de ella ya es lenguaje del dominio propio y valida sus invariantes: una nota fuera de 1,0 a 7,0 no cruza la frontera. El resto del código no importa el módulo externo ni usa sus nombres.

## Ejemplo

Ejemplo de [SE-P31-C009 — Anti-corruption layers y traducción de modelos](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c009-anti-corruption-layers-y-traduccion-de-modelos/README.md) (sección «Ejemplo mínimo»):

El fragmento convierte una nota con coma y una en escala de 0 a 100. Antes de ejecutarlo, predice el resultado de `float` directo sobre cada una y el de la traducción.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **El sistema falla en muchas funciones cuando el proveedor cambia** — causa: el nombre externo se usa en todo el código. Corrección: capa de traducción como único lugar que conoce el modelo externo. ([SE-P31-C009](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c009-anti-corruption-layers-y-traduccion-de-modelos/README.md))
- **No se puede devolver el dato al proveedor** — causa: la traducción resumió varios valores en uno. Corrección: conservar el original o ampliar la precisión. ([SE-P31-C009](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c009-anti-corruption-layers-y-traduccion-de-modelos/README.md))
- **La capa crece sin control** — causa: hace más de traducir. Corrección: mantener solo traducción, validación y cuarentena. ([SE-P31-C009](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c009-anti-corruption-layers-y-traduccion-de-modelos/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- **Cómo leer la figura.** Cada barra es una traducción y su segmento coral es la parte de los 5 000 registros que no se recupera al volver; el verde azulado es la que sí. ([SE-P31-C009](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c009-anti-corruption-layers-y-traduccion-de-modelos/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P01-C001](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c001-arquitectura-basica-de-un-computador-moderno/README.md), [SE-P01-C010](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c010-rendimiento-consumo-energetico-y-limites-fisicos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Capa anticorrupción](../c/capa-anticorrupcion.md), [Conformista](../c/conformista.md), [Contexto delimitado](../c/contexto-delimitado.md), [Cuarentena](../c/cuarentena.md), [Fixture](../f/fixture.md), [Instrumento](../i/instrumento.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P01-C011 — Taller: observar un programa desde el código hasta la máquina](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c011-taller-observar-un-programa-desde-el-codigo-hasta-la-maquina/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.
- [SE-P31-C009 — Anti-corruption layers y traducción de modelos](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c009-anti-corruption-layers-y-traduccion-de-modelos/README.md) — [Parte 31](../../../classes/part-31-integracion-eventos-y-mensajeria/README.md), Integración, eventos y mensajería.

**También se usa en** (41 clases más lo mencionan; las que más):

[SE-P45-C006](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c006-ddd-como-lenguaje-ubicuo-y-contexto-para-agentes/README.md), [SE-P14-C009](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c009-internacionalizacion-localizacion-y-formatos-culturales/README.md), [SE-P43-C005](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c005-strangler-branch-by-abstraction-y-anticorruption/README.md), [SE-P01-C008](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c008-compilacion-interpretacion-bytecode-y-jit/README.md), [SE-P03-C003](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c003-ipv4-ipv6-subredes-rutas-y-nat/README.md), [SE-P31-C010](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c010-observabilidad-y-seguridad-de-integraciones/README.md), [SE-P18-C002](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c002-entrada-estandar-salida-y-composicion-por-pipes/README.md), [SE-P01-C006](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c006-memoria-caches-almacenamiento-y-jerarquias/README.md).

**Aparece en los casos de estudio:** [Airbnb](../../../casos/exito/airbnb.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Microsoft: patrón Anti-Corruption Layer](https://learn.microsoft.com/en-us/azure/architecture/patterns/anti-corruption-layer) — capa que traduce entre subsistemas con semánticas distintas; autoridad: documentación de Microsoft.
- [Evans, «Domain-Driven Design Reference»](https://www.domainlanguage.com/ddd/reference/) — capa anticorrupción y otras relaciones entre contextos; autoridad: autor del libro.
- [Fowler, «Bounded Context»](https://martinfowler.com/bliki/BoundedContext.html) — cada contexto con su modelo y vocabulario; autoridad: autor del texto.
- [EIP: Message Translator](https://www.enterpriseintegrationpatterns.com/patterns/messaging/MessageTranslator.html) — conversión entre formatos de mensaje; autoridad: autores del libro.
- [RFC 3339: fechas y horas en Internet](https://www.rfc-editor.org/rfc/rfc3339) — formato de fecha sin ambigüedad; autoridad: IETF.

---

[↑ Glosario](../../README.md) · [← Trade-off](./trade-off.md) · [Traducción con pérdida →](./traduccion-con-perdida.md)
