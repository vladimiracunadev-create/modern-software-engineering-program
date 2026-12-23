# Réplica

[↑ Glosario](../../README.md) · [← Replanificación](./replanificacion.md) · [Réplica asíncrona →](./replica-asincrona.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 21](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/README.md)

## Definición

Copia de un dato que acepta operaciones locales.

Definición de trabajo de [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P21-C008 — Offline-first y resolución de conflictos](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c008-offline-first-y-resolucion-de-conflictos/README.md): Copia de un dato que un dispositivo edita de forma independiente y se reconcilia después con las demás.

## Por qué importa

En [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md), el tema «Contadores G y PN» importa porque muestran cómo repartir el estado por réplica evita sobrescribir.

## Cómo funciona

Según [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md):

Las réplicas convergen cuando, al recibir los mismos mensajes, acaban en el mismo estado. Es una propiedad de acuerdo, no de contenido. Un registro con último-escritor-gana converge siempre porque la regla «gana la marca más alta» es determinista; por eso es tan popular. Su causa de pérdida es mecánica: en un contador, la operación «incrementar» se implementa como leer el valor, sumar uno y escribir el resultado con una marca nueva. Dos réplicas que parten de 7 escriben las dos 8; una gana y la otra se descarta, aunque había dos incrementos. El efecto no depende de que los mensajes se pierdan, sino de que concurran. El límite: con una sola réplica que escribe, la regla no pierde nada.

Según [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md):

La plataforma separa sus datos replicados en tres grupos: contadores de uso (entregas recibidas, visitas) como contadores G; etiquetas y listas de seguimiento como OR-Set, con una poda programada cuando todas las réplicas confirman haber visto una baja; y las notas y el saldo de créditos, que tienen invariantes no locales, como datos coordinados con un registro por consenso (`SE-P32-C011`). Cada tipo declara su `merge`, sus tres pruebas de leyes y qué intención protege. Compara esta organización con la original en tres casos: dos incrementos concurrentes, una baja concurrente con un alta y un retiro que alcanzaba en cada réplica pero no en el total.

## Ejemplo

Ejemplo de [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md) (sección «Ejemplo mínimo»):

El fragmento implementa un contador G y un OR-Set de pocas líneas. Antes de ejecutarlo, predice qué valor ve cada réplica del contador tras recibir dos veces el mismo estado y si el elemento «p» sobrevive a una baja concurrente con un alta.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Faltan incrementos aunque las réplicas coinciden** — causa: se confunde convergencia con conservación. Corrección: un componente por réplica y unión por máximo. ([SE-P32-C012](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md))
- **Dos réplicas difieren con marcas iguales** — causa: desempate que depende del orden de llegada. Corrección: desempate determinista (identificador de réplica o valor). ([SE-P32-C012](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md))
- **Un comentario añadido sin conexión desaparece** — causa: se copió el estado de la última réplica en llegar. Corrección: fusionar operaciones y usar una estructura que conserve altas. ([SE-P21-C008](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c008-offline-first-y-resolucion-de-conflictos/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- El límite: con una sola réplica que escribe, la regla no pierde nada. ([SE-P32-C012](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md))
- Resuelve los datos cuyas operaciones se pueden combinar sin importar el orden; no protege invariantes que dependan de varias réplicas, como el saldo no negativo del experimento (587 de 1 000 ejecuciones terminaron negativas con un contador PN). ([SE-P32-C012](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P21-C004](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c004-almacenamiento-local-y-sincronizacion/README.md), [SE-P21-C007](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c007-actualizaciones-tiendas-y-distribucion-empresarial/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Dispositivo](../d/dispositivo.md), [Locale](../l/locale.md), [Operación](../o/operacion.md), [Asociativa](../a/asociativa.md), [Conflicto](../c/conflicto.md), [Conmutativa](../c/conmutativa.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P21-C008 — Offline-first y resolución de conflictos](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c008-offline-first-y-resolucion-de-conflictos/README.md) — [Parte 21](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/README.md), Software móvil, escritorio y multiplataforma.
- [SE-P32-C012 — CRDT y replicación sin coordinación](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

**También se usa en** (63 clases más lo mencionan; las que más):

[SE-P36-C008](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c008-disponibilidad-durabilidad-y-recuperacion/README.md), [SE-P32-C006](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c006-consistencia-disponibilidad-y-particiones/README.md), [SE-P29-C007](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c007-replicacion-particion-y-distribucion/README.md), [SE-P42-C006](../../../classes/part-42-ingenieria-del-caos/se-p42-c006-fallos-de-datos-y-de-estado-replicas-particiones-y-corrupcion/README.md), [SE-P32-C009](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c009-replicacion-sharding-y-balanceo/README.md), [SE-P41-C010](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c010-continuidad-disaster-recovery-y-ejercicios/README.md), [SE-P33-C003](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c003-orquestacion-y-scheduling/README.md), [SE-P40-C007](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c007-gitops-y-reconciliacion/README.md).

**Aparece en los casos de estudio:** [Uber](../../../casos/exito/uber.md), [Amazon](../../../casos/exito/amazon.md), [Airbnb](../../../casos/exito/airbnb.md), [Stripe](../../../casos/exito/stripe.md), [Slack](../../../casos/exito/slack.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Shapiro, M., Preguiça, N., Baquero, C. y Zawirski, M., «Conflict-free Replicated Data Types» (informe de investigación RR-7687, 2011, en HAL)](https://inria.hal.science/inria-00555588) — definición de CRDT, convergencia fuerte eventual, variantes por estado y por operaciones; autoridad: autores del concepto, repositorio HAL de Inria.
- [crdt.tech](https://crdt.tech/) — bibliografía e implementaciones sobre CRDT; autoridad: sitio de la comunidad (no es una norma).
- [Jepsen: Consistency Models](https://jepsen.io/consistency) — mapa de modelos de consistencia; autoridad: proyecto Jepsen.
- [Python: random](https://docs.python.org/3/library/random.html) — generador con semilla usado en el experimento; autoridad: Python Software Foundation.
- [Shapiro et al., «Conflict-Free Replicated Data Types» (SSS 2011)](https://doi.org/10.1007/978-3-642-24550-3_29) — tipos de datos replicados que convergen; autoridad: Lecture Notes in Computer Science.

---

[↑ Glosario](../../README.md) · [← Replanificación](./replanificacion.md) · [Réplica asíncrona →](./replica-asincrona.md)
