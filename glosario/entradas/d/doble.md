# Doble

[↑ Glosario](../../README.md) · [← DMN](./dmn.md) · [Doble de prueba →](./doble-de-prueba.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Objeto que sustituye a un colaborador en una prueba.

Definición de trabajo de [SE-P45-C003 — TDD en la práctica: escuelas de Londres y clásica, y sus límites](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c003-tdd-en-la-practica-escuelas-de-londres-y-clasica-y-sus-limites/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P05-C009 — Pruebas tempranas y diseño por ejemplos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c009-pruebas-tempranas-y-diseno-por-ejemplos/README.md): Sustituto controlado de un colaborador.

## Por qué importa

En [SE-P45-C003 — TDD en la práctica: escuelas de Londres y clásica, y sus límites](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c003-tdd-en-la-practica-escuelas-de-londres-y-clasica-y-sus-limites/README.md), el tema «Doble y verificación» importa porque mezclarlos produce discusiones sin objeto.

## Cómo funciona

Según [SE-P45-C003 — TDD en la práctica: escuelas de Londres y clásica, y sus límites](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c003-tdd-en-la-practica-escuelas-de-londres-y-clasica-y-sus-limites/README.md):

Un **doble** es un objeto que ocupa el lugar de un colaborador en una prueba. Fowler distingue varios: un *stub* devuelve respuestas preparadas; un *fake* tiene una implementación real pero simplificada (una base de datos en memoria); un *mock* se programa con expectativas sobre las llamadas que recibirá. En Python, `unittest.mock.Mock` sirve para los tres usos según cómo se configure. Lo importante no es el nombre sino qué se verifica después: si el estado resultante o las llamadas recibidas.

Según [SE-P45-C003 — TDD en la práctica: escuelas de Londres y clásica, y sus límites](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c003-tdd-en-la-practica-escuelas-de-londres-y-clasica-y-sus-limites/README.md):

El equipo decide la política de dobles para *Avisos*. Para el **canal**, que envía mensajes por la red, usa un doble que registra lo que recibe y puede fallar bajo demanda; la verificación de la llamada es la verificación del efecto. Para el **reloj**, un reloj fijo, porque el tiempo es una entrada y no una conversación. Para el **repositorio**, un repositorio real en memoria que implemente la misma interfaz que el de producción, porque las consultas son detalles que pueden cambiar. La suite clásica protege los refactores; un par de pruebas de contrato con el repositorio real de producción garantizan que el doble no miente.

## Ejemplo

Ejemplo de [SE-P45-C003 — TDD en la práctica: escuelas de Londres y clásica, y sus límites](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c003-tdd-en-la-practica-escuelas-de-londres-y-clasica-y-sus-limites/README.md) (sección «Ejemplo profesional»):

El equipo decide la política de dobles para *Avisos*. Para el **canal**, que envía mensajes por la red, usa un doble que registra lo que recibe y puede fallar bajo demanda; la verificación de la llamada es la verificación del efecto. Para el **reloj**, un reloj fijo, porque el tiempo es una entrada y no una conversación. Para el **repositorio**, un repositorio real en memoria que implemente la misma interfaz que el de producción, porque las consultas son detalles que pueden cambiar. La suite clásica protege los refactores; un par de pruebas de contrato con el repositorio real de producción garantizan que el doble no miente.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- La **escuela clásica** (de Detroit, por el origen de XP) usa objetos reales cuando puede y dobles cuando el real es lento, externo o no determinista, y verifica estado. ([SE-P45-C003](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c003-tdd-en-la-practica-escuelas-de-londres-y-clasica-y-sus-limites/README.md))

## Relación con otros conceptos

- **Prerrequisito:** ninguno declarado en las clases.
- **Ver también:** [Objeto](../o/objeto.md), [Cambio de contrato](../c/cambio-de-contrato.md), [Contrato](../c/contrato.md), [Control](../c/control.md), [Efecto](../e/efecto.md), [Ejemplo como especificación](../e/ejemplo-como-especificacion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C009 — Pruebas tempranas y diseño por ejemplos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c009-pruebas-tempranas-y-diseno-por-ejemplos/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P45-C003 — TDD en la práctica: escuelas de Londres y clásica, y sus límites](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c003-tdd-en-la-practica-escuelas-de-londres-y-clasica-y-sus-limites/README.md) — [Parte 45](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md), Metodologías de desarrollo: de TDD a ODD.

**También se usa en** (157 clases más lo mencionan; las que más):

[SE-P35-C007](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c007-dobles-virtualizacion-y-entornos-de-prueba/README.md), [SE-P27-C004](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c004-capas-hexagonal-clean-y-ports-and-adapters/README.md), [SE-P13-C010](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c010-especificaciones-ejecutables-y-pruebas-contractuales/README.md), [SE-P35-C003](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c003-integracion-componentes-y-contratos/README.md), [SE-P34-C009](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c009-pagos-idempotencia-y-conciliacion/README.md), [SE-P43-C008](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c008-compatibilidad-coexistencia-y-doble-escritura/README.md), [SE-P38-C006](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c006-secretos-configuracion-y-separacion-de-ambientes/README.md), [SE-P21-C011](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c011-taller-adaptar-un-producto-a-dos-plataformas/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md), [WhatsApp](../../../casos/exito/whatsapp.md), [Mercado Libre](../../../casos/exito/mercado-libre.md), [Spotify](../../../casos/exito/spotify.md), [Airbnb](../../../casos/exito/airbnb.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Python `unittest` documentation](https://docs.python.org/3/library/unittest.html) — define la semántica y los límites de la API de Python utilizada en el experimento.
- [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) — sitúa la decisión dentro de construcción, diseño, pruebas y práctica profesional de ingeniería de software.
- [Python Tutorial](https://docs.python.org/3/tutorial/) — define la semántica y los límites de la API de Python utilizada en el experimento.

---

[↑ Glosario](../../README.md) · [← DMN](./dmn.md) · [Doble de prueba →](./doble-de-prueba.md)
