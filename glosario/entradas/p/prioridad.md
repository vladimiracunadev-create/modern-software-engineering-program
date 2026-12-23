# Prioridad

[↑ Glosario](../../README.md) · [← Principio ágil](./principio-agil.md) · [Prioridad fija →](./prioridad-fija.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md)

## Definición

Importancia por brecha; una ordenación, no un valor económico.

Definición de trabajo de [SE-614 — Estrategia, capacidades y cadena de valor](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-614-estrategia-capacidades-y-cadena-de-valor/README.md).

## Por qué importa

La clase donde se define, [SE-614 — Estrategia, capacidades y cadena de valor](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-614-estrategia-capacidades-y-cadena-de-valor/README.md), existe con este propósito: la clase existe para que puedas responder, con una medida y no con una opinión, la pregunta con que empieza toda arquitectura empresarial:

## Cómo funciona

Según [SE-614 — Estrategia, capacidades y cadena de valor](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-614-estrategia-capacidades-y-cadena-de-valor/README.md):

Cada capacidad recibe una **importancia** de 1 a 5 (cuánto depende la institución de ella), una **madurez actual** y una **meta** también de 1 a 5. La brecha es meta menos actual. La **prioridad** es importancia por brecha: una capacidad muy importante y muy atrasada sube; una importante pero ya madura no. En el caso, el total es de 70 puntos y las tres primeras (atención ciudadana, permisos de edificación y emergencias) tienen 10 cada una.

Según [SE-614 — Estrategia, capacidades y cadena de valor](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-614-estrategia-capacidades-y-cadena-de-valor/README.md):

La conclusión útil no es el orden, sino el cruce: permisos de edificación tiene prioridad 10 y se apoya en cuatro aplicaciones, tres de ellas legadas o planilla; es donde invertir y donde primero hay que reducir la fragmentación. El bus de integración, aunque sin capacidad propia, es lo que une varias; por eso aparece en la hoja de ruta como habilitador, no como destino.

## Ejemplo

Ejemplo de [SE-614 — Estrategia, capacidades y cadena de valor](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-614-estrategia-capacidades-y-cadena-de-valor/README.md) (sección «Ejemplo profesional»):

La conclusión útil no es el orden, sino el cruce: permisos de edificación tiene prioridad 10 y se apoya en cuatro aplicaciones, tres de ellas legadas o planilla; es donde invertir y donde primero hay que reducir la fragmentación. El bus de integración, aunque sin capacidad propia, es lo que une varias; por eso aparece en la hoja de ruta como habilitador, no como destino.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Las cinco capacidades de mayor prioridad suman 46 de 70 puntos, 65,7 %: las tres de 10 y dos de las tres de 8 (catastro y gestión territorial, transparencia y datos abiertos, gestión documental; el corte entre las tres de 8 lo decide el orden del identificador, no un criterio de negocio). ([SE-614](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-614-estrategia-capacidades-y-cadena-de-valor/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-613](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-613-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Brecha](../b/brecha.md), [Importancia](../i/importancia.md), [Valor](../v/valor.md), [Aplicación legada](../a/aplicacion-legada.md), [Cadena de valor](../c/cadena-de-valor.md), [Capacidad](../c/capacidad.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-614 — Estrategia, capacidades y cadena de valor](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-614-estrategia-capacidades-y-cadena-de-valor/README.md) — [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md), Arquitectura empresarial y de soluciones.

**También se usa en** (102 clases más lo mencionan; las que más):

[SE-268](../../../classes/part-22-embedded-iot-y-tiempo-real/se-268-sistemas-de-tiempo-real-y-deadlines/README.md), [SE-451](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-451-rtos-y-planificacion-de-tiempo-real/README.md), [SE-086](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-086-pilas-colas-deques-y-prioridades/README.md), [SE-465](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-465-vulnerabilidades-divulgacion-y-respuesta/README.md), [SE-396](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-396-proyecto-servicio-distribuido-con-degradacion/README.md), [SE-156](../../../classes/part-12-ingenieria-de-requisitos/se-156-proyecto-especificacion-de-requisitos-revisable/README.md), [SE-620](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-620-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md), [SE-077](../../../classes/part-06-paradigmas-de-programacion/se-077-programacion-declarativa-y-basada-en-reglas/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Principio ágil](./principio-agil.md) · [Prioridad fija →](./prioridad-fija.md)
