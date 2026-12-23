# Archivo generado

[↑ Glosario](../../README.md) · [← Archivo de transacciones](./archivo-de-transacciones.md) · [Archivo huérfano →](./archivo-huerfano.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 45](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md)

## Definición

Código producido desde la especificación que no se edita a mano.

Definición de trabajo de [SE-P45-C008 — SDD: spec-first, spec-anchored y spec-as-source](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c008-sdd-spec-first-spec-anchored-y-spec-as-source/README.md).

## Por qué importa

En [SE-P45-C008 — SDD: spec-first, spec-anchored y spec-as-source](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c008-sdd-spec-first-spec-anchored-y-spec-as-source/README.md), el tema «Archivo generado editado a mano» importa porque sin una marca y una huella, se pierde en la siguiente regeneración.

## Cómo funciona

Según [SE-P45-C008 — SDD: spec-first, spec-anchored y spec-as-source](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c008-sdd-spec-first-spec-anchored-y-spec-as-source/README.md):

Hay cuatro familias de comprobación posibles. La **estructura**: cada regla de la especificación tiene código y prueba que la citan, y nadie cita una regla que no existe. Los **valores declarados**: si la especificación dice que los umbrales son 72, 24 y 1, el código tiene exactamente esos valores. La **procedencia del cambio**: si el código cambió y la especificación no, alguien debe explicarlo. Y la **frescura de lo generado**: el archivo generado coincide con lo que produce hoy la especificación. Las cuatro son baratas y exactas, y no hablan del significado.

Según [SE-P45-C008 — SDD: spec-first, spec-anchored y spec-as-source](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c008-sdd-spec-first-spec-anchored-y-spec-as-source/README.md):

El equipo elige el nivel por componente. Para las reglas de avisos, que fija un acuerdo con la plataforma y cambia poco, opta por spec-anchored: cada regla tiene identificador, el código y las pruebas lo citan, los umbrales viven en la especificación y se leen de ella, y la integración continua ejecuta el comprobador. Para el cliente web, que cambia cada semana, se queda en spec-first: una especificación breve por funcionalidad que se archiva al terminar. Para una tabla de textos traducidos, usa spec-as-source: un archivo de especificación y un generador, con la regla de que el archivo generado no se edita. Registra la decisión por componente y la revisa cada trimestre con los casos de deriva que encontró.

## Ejemplo

Ejemplo de [SE-P45-C008 — SDD: spec-first, spec-anchored y spec-as-source](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c008-sdd-spec-first-spec-anchored-y-spec-as-source/README.md) (sección «Ejemplo profesional»):

El equipo elige el nivel por componente. Para las reglas de avisos, que fija un acuerdo con la plataforma y cambia poco, opta por spec-anchored: cada regla tiene identificador, el código y las pruebas lo citan, los umbrales viven en la especificación y se leen de ella, y la integración continua ejecuta el comprobador. Para el cliente web, que cambia cada semana, se queda en spec-first: una especificación breve por funcionalidad que se archiva al terminar. Para una tabla de textos traducidos, usa spec-as-source: un archivo de especificación y un generador, con la regla de que el archivo generado no se edita.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Tampoco se comprueba que el texto de una regla haya cambiado de significado: el comprobador ve que el archivo generado quedó viejo (porque la huella cambió) pero no que la regla dice ahora lo contrario. ([SE-P45-C008](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c008-sdd-spec-first-spec-anchored-y-spec-as-source/README.md))

## Relación con otros conceptos

- **Prerrequisito:** [Especificación](../e/especificacion.md).
- **Ver también:** [Anclaje](./anclaje.md), [Deriva](../d/deriva.md), [Huella](../h/huella.md), [SDD](../s/sdd.md), [Spec-anchored](../s/spec-anchored.md), [Spec-as-source](../s/spec-as-source.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P45-C008 — SDD: spec-first, spec-anchored y spec-as-source](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c008-sdd-spec-first-spec-anchored-y-spec-as-source/README.md) — [Parte 45](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md), Metodologías de desarrollo: de TDD a ODD.

**También se usa en** (8 clases más lo mencionan; las que más):

[SE-P09-C008](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c008-generacion-de-codigo-y-metaprogramacion/README.md), [SE-P13-C009](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c009-spec-first-spec-anchored-y-spec-as-source/README.md), [SE-P46-C004](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c004-autocompletado-chat-edicion-y-generacion/README.md), [SE-P02-C001](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c001-windows-linux-macos-y-sus-modelos-operativos/README.md), [SE-P08-C008](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c008-dev-containers-y-entornos-desechables/README.md), [SE-P16-C011](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c011-taller-rescatar-una-integracion-conflictiva/README.md), [SE-P39-C001](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c001-build-reproducible-y-hermetico/README.md), [SE-P45-C010](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c010-odd-desarrollo-organico-y-su-contraste-con-sdd/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Archivo de transacciones](./archivo-de-transacciones.md) · [Archivo huérfano →](./archivo-huerfano.md)
