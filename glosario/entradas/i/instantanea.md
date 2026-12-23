# Instantánea

[↑ Glosario](../../README.md) · [← Instancia por petición](./instancia-por-peticion.md) · [Instantánea visual →](./instantanea-visual.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Una **instantánea** es, en el sentido principal del programa ([SE-P35-C004](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c004-end-to-end-aceptacion-y-recorridos-criticos/README.md)), una copia de una salida contra la que se compara exactamente en cada ejecución (*snapshot testing*). El término tiene otros sentidos en el programa, con el núcleo común de «copia de un estado en un momento»:

- En [SE-P27-C006](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c006-event-driven-cqrs-y-event-sourcing/README.md): copia del estado de un agregado en un punto de la historia, que evita reaplicar todos los eventos anteriores.
- En [SE-P31-C006](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c006-cdc-etl-elt-y-sincronizacion/README.md): copia consistente del estado en un momento dado, punto de partida de un flujo de cambios.
- En [SE-P45-C007](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c007-diseno-por-contrato-y-pruebas-de-contrato-como-oraculo/README.md) y [SE-P48-C006](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c006-sandboxes-reversibilidad-y-control-de-dano/README.md): respuesta completa guardada para comparar, o copia/commit que permite restaurar un estado.

Esta entrada desarrolla el de pruebas y resume los demás.

## Por qué importa

Una instantánea promete detectar cualquier cambio sin escribir aserciones una por una. Esa promesa es también su riesgo: detecta todo y no distingue lo que importa de lo que no. La decisión que cambia es qué se afirma en una prueba de salida: lo que percibe el usuario (aserción semántica) o la salida entera.

## Cómo funciona

En [SE-P35-C004](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c004-end-to-end-aceptacion-y-recorridos-criticos/README.md), la instantánea guarda la salida (por ejemplo, el HTML) y la prueba falla ante cualquier diferencia. Un espacio, el orden de los atributos o una fecha nueva rompen la prueba igual que un botón que desaparece. Cuando la mayoría de las diferencias son ruido, el equipo aprende a aprobarlas sin leerlas, y la instantánea deja de proteger: la protección depende de la atención humana, y la atención se agota.

La alternativa es la **aserción semántica**: afirma lo que el usuario percibe (el título, la nota de la entrega, la presencia del botón) y es insensible al resto. Su costo es que solo ve lo que se le pidió mirar. La clase propone medir la **inestabilidad** de cada recorrido (con qué frecuencia cambia sin que importe) para decidir cuál usar.

En arquitectura ([SE-P27-C006](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c006-event-driven-cqrs-y-event-sourcing/README.md)), la instantánea de un agregado evita reconstruirlo desde todos sus eventos: sin ellas, reconstruir tarda cada vez más a medida que la historia crece. En integración ([SE-P31-C006](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c006-cdc-etl-elt-y-sincronizacion/README.md)), una instantánea consistente es el punto de partida de un flujo de cambios: se copia el estado y luego se aplican los cambios posteriores.

## Ejemplo

Una página de entrega incluye la fecha actual. Una instantánea del HTML falla cada día aunque nada importante cambió. El equipo aprueba las diferencias sin leerlas y un día deja pasar un botón que desapareció. Con una aserción semántica («el botón Entregar existe y el título es X») la prueba solo falla cuando algo relevante cambia. Contraste de [SE-P35-C004](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c004-end-to-end-aceptacion-y-recorridos-criticos/README.md).

## Errores y confusiones comunes

- **Las instantáneas se aprueban sin leerlas**: casi todas las diferencias son ruido; se corrige con aserciones semánticas y una instantánea solo para salidas pequeñas.
- **Reconstruir un agregado tarda cada vez más**: historia creciente sin instantáneas; se corrige con instantáneas periódicas o un agregado más pequeño ([SE-P27-C006](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c006-event-driven-cqrs-y-event-sourcing/README.md)).
- **Mezclar sentidos**: una instantánea de pruebas no es una copia de seguridad.
- **Tomar una instantánea no consistente** como punto de partida de un flujo.

## Límites y cuándo no aplica

La instantánea de pruebas sirve para salidas pequeñas y estables; para salidas grandes o con partes variables genera ruido. No sustituye comprobar el comportamiento. La instantánea de estado necesita que la copia sea consistente con un instante confirmado, o el flujo posterior parte de un estado inexistente.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C002](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c002-rest-y-semantica-de-recursos/README.md), [SE-P20-C003](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c003-rpc-graphql-y-seleccion-de-interfaz/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Copia consistente](../c/copia-consistente.md), [Estado](../e/estado.md), [Evento](../e/evento.md), [Flujo](../f/flujo.md), [Consumidor idempotente](../c/consumidor-idempotente.md), [Cursor](../c/cursor.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C012 — Paginación, filtros y diseño de consultas](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-paginacion-filtros-y-diseno-de-consultas/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.
- [SE-P27-C006 — Event-driven, CQRS y event sourcing](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c006-event-driven-cqrs-y-event-sourcing/README.md) — [Parte 27](../../../classes/part-27-arquitectura-de-software-y-dominio/README.md), Arquitectura de software y dominio.
- [SE-P31-C006 — CDC, ETL, ELT y sincronización](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c006-cdc-etl-elt-y-sincronizacion/README.md) — [Parte 31](../../../classes/part-31-integracion-eventos-y-mensajeria/README.md), Integración, eventos y mensajería.
- [SE-P35-C004 — End-to-end, aceptación y recorridos críticos](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c004-end-to-end-aceptacion-y-recorridos-criticos/README.md) — [Parte 35](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/README.md), Estrategia y técnicas de prueba.
- [SE-P45-C007 — Diseño por contrato y pruebas de contrato como oráculo](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c007-diseno-por-contrato-y-pruebas-de-contrato-como-oraculo/README.md) — [Parte 45](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md), Metodologías de desarrollo: de TDD a ODD.
- [SE-P48-C006 — Sandboxes, reversibilidad y control de daño](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c006-sandboxes-reversibilidad-y-control-de-dano/README.md) — [Parte 48](../../../classes/part-48-harness-y-agentic-engineering/README.md), Harness y agentic engineering.

**También se usa en** (27 clases más lo mencionan; las que más):

[SE-P19-C013](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md), [SE-P29-C003](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c003-transacciones-aislamiento-y-concurrencia/README.md), [SE-P02-C010](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c010-virtualizacion-wsl-y-aislamiento-local/README.md), [SE-P16-C001](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c001-modelo-de-objetos-y-areas-de-git/README.md), [SE-P01-C009](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c009-runtimes-maquinas-virtuales-y-recoleccion-de-basura/README.md), [SE-P07-C001](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c001-arreglos-listas-y-secuencias/README.md), [SE-P46-C006](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c006-generacion-de-pruebas-documentacion-y-migraciones/README.md), [SE-P07-C009](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c009-indices-probabilisticas-y-estructuras-persistentes/README.md).

**Aparece en los casos de estudio:** [Stripe](../../../casos/exito/stripe.md), [Slack](../../../casos/exito/slack.md), [Incidente de base de datos de GitLab](../../../casos/fallo/gitlab-2017.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «snapshot».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Jest: pruebas de instantáneas](https://jestjs.io/docs/snapshot-testing) — instantáneas; autoridad: documentación oficial.
- [Martin Fowler, «BroadStackTest»](https://martinfowler.com/bliki/BroadStackTest.html) — pruebas de banda ancha; autoridad: autor del texto.
- [Google Testing Blog: Just Say No to More End-to-End Tests](https://testing.googleblog.com/2015/04/just-say-no-to-more-end-to-end-tests.html) — costo de las pruebas de extremo a extremo; autoridad: equipo de pruebas de Google.
- [Martin Fowler, «TestPyramid»](https://martinfowler.com/bliki/TestPyramid.html) — reparto por nivel; autoridad: autor del texto.
- [Playwright: buenas prácticas](https://playwright.dev/docs/best-practices) — pruebas centradas en el usuario; autoridad: documentación oficial.

---

[↑ Glosario](../../README.md) · [← Instancia por petición](./instancia-por-peticion.md) · [Instantánea visual →](./instantanea-visual.md)
