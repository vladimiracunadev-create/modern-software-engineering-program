# Operabilidad

[↑ Glosario](../../README.md) · [← OpenAPI](./openapi.md) · [Operación →](./operacion.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 22](../../../classes/part-22-embedded-iot-y-tiempo-real/README.md)

## Definición

La **operabilidad** es la capacidad de un dispositivo de ser mantenido durante su vida útil por personas que no lo construyeron. Es el sentido de [SE-P22-C012](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c012-proyecto-dispositivo-simulado-operable-y-actualizable/README.md) (proyecto: dispositivo simulado operable y actualizable). Aquí se aplica a un dispositivo; la idea general (que un sistema pueda operarse con seguridad por otros) la comparten otros textos del programa, pero esta entrada sigue la definición de la clase.

## Por qué importa

Un dispositivo desplegado vive años. Si cada incidente exige a quien lo construyó, el sistema solo funciona mientras esa persona esté. [SE-P22-C012](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c012-proyecto-dispositivo-simulado-operable-y-actualizable/README.md) lo plantea así: un dispositivo operable tolera cortes, cuelgues y actualizaciones sin visita.

## Cómo funciona

Un dispositivo es operable si una persona que no lo construyó puede mantenerlo vivo durante años. [SE-P22-C012](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c012-proyecto-dispositivo-simulado-operable-y-actualizable/README.md) lista lo que esa persona debe saber hacer:

- **Actualizarlo** (y volver atrás si falla).
- **Saber qué pasa cuando falla.**
- **Retirar una clave.**
- **Detectar que dejó de enviar.**

La clase define la operabilidad como el conjunto de las defensas de la parte visto desde quien las usa: la actualización con ranuras, el temporizador de vigilancia, la rotación de claves y revocación, la telemetría. Se hace explícita en el **paquete del dispositivo**, un documento de nueve secciones que hace revisable lo decidido.

## Ejemplo

El equipo de la plataforma en [SE-P22-C012](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c012-proyecto-dispositivo-simulado-operable-y-actualizable/README.md) entrega el paquete de los 200 nodos: la identidad es una clave derivada por dispositivo desde un secreto maestro que nunca está en el nodo; el firmware tiene dos ranuras con reversión a los 60 s; las claves se rotan cada doce meses con una lista de revocación; los umbrales son de 5 a 40 °C con variación máxima de 3 °C por muestra y una referencia independiente de CO₂.

## Errores y confusiones comunes

- **El paquete pasa el validador y falla en la flota:** el validador comprobaba forma, no sentido. Corrección: reglas de sentido y revisión humana ([SE-P22-C012](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c012-proyecto-dispositivo-simulado-operable-y-actualizable/README.md)).
- **Nadie sabe qué hacer ante un nodo mudo:** falta el procedimiento y la responsabilidad.
- **Confundirla con facilidad de uso:** se mide por lo que un tercero puede hacer sin ayuda del autor.
- **Documentar sin probar:** operar exige haber ensayado la actualización y el retroceso.

## Límites y cuándo no aplica

La clase usa un dispositivo simulado: no prueba que un dispositivo físico sea operable. La operabilidad no sustituye la seguridad ni el diseño del producto; es una propiedad sobre cómo se mantiene. Y depende de que alguien asuma la responsabilidad que el paquete declara.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P22-C011](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c011-taller-modelar-fallos-fisicos-y-digitales/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Capacidad](../c/capacidad.md), [Dispositivo](../d/dispositivo.md), [Gemelo simulado](../g/gemelo-simulado.md), [Paquete del dispositivo](../p/paquete-del-dispositivo.md), [Reversión automática](../r/reversion-automatica.md), [Validador de forma](../v/validador-de-forma.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P22-C012 — Proyecto: dispositivo simulado operable y actualizable](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c012-proyecto-dispositivo-simulado-operable-y-actualizable/README.md) — [Parte 22](../../../classes/part-22-embedded-iot-y-tiempo-real/README.md), Embedded, IoT y tiempo real.

**También se usa en** (6 clases más lo mencionan; las que más):

[SE-P18-C012](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c012-proyecto-herramienta-operable-multiplataforma/README.md), [SE-P14-C005](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c005-accesibilidad-perceptible-operable-y-comprensible/README.md), [SE-P20-C017](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-proyecto-servicio-contractual-operable/README.md), [SE-P21-C006](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c006-interaccion-tactil-teclado-mouse-y-accesibilidad/README.md), [SE-P25-C008](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c008-diseno-para-cambio-prueba-y-operacion/README.md), [SE-P50-C012](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c012-proyecto-sistema-de-ml-operable-con-evidencia/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Moran et al., RFC 9019: A Firmware Update Architecture for Internet of Things](https://www.rfc-editor.org/rfc/rfc9019) — requisitos de una arquitectura de actualización; autoridad: IETF.
- [NISTIR 8259A: IoT Device Cybersecurity Capability Core Baseline](https://csrc.nist.gov/pubs/ir/8259/a/final) — capacidades de un dispositivo IoT; autoridad: NIST.
- [ETSI EN 303 645](https://www.etsi.org/deliver/etsi_en/303600_303699/303645/) — requisitos básicos de ciberseguridad para IoT de consumo; autoridad: ETSI.
- [Nygard, «Documenting architecture decisions» (2011)](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) — registros breves de decisiones; autoridad: autor de la práctica.
- [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) — áreas de conocimiento de ingeniería de software; autoridad: IEEE Computer Society.

---

[↑ Glosario](../../README.md) · [← OpenAPI](./openapi.md) · [Operación →](./operacion.md)
