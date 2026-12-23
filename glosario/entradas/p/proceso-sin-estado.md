# Proceso sin estado

[↑ Glosario](../../README.md) · [← Proceso](./proceso.md) · [Producción →](./produccion.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md)

## Definición

Proceso que no guarda entre peticiones nada que no esté en un servicio de apoyo.

Definición de trabajo de [SE-P28-C009 — 12-factor y aplicaciones nativas de la nube](../../../classes/part-28-estilos-arquitectonicos/se-p28-c009-12-factor-y-aplicaciones-nativas-de-la-nube/README.md).

## Por qué importa

En [SE-P28-C009 — 12-factor y aplicaciones nativas de la nube](../../../classes/part-28-estilos-arquitectonicos/se-p28-c009-12-factor-y-aplicaciones-nativas-de-la-nube/README.md), el tema «Procesos sin estado» importa porque permite escalar y reemplazar copias.

## Cómo funciona

Según [SE-P28-C009 — 12-factor y aplicaciones nativas de la nube](../../../classes/part-28-estilos-arquitectonicos/se-p28-c009-12-factor-y-aplicaciones-nativas-de-la-nube/README.md):

Los doce factores son: una base de código con muchos despliegues; dependencias declaradas explícitamente; configuración en el entorno; servicios de apoyo tratados como recursos adjuntos; separación estricta entre construir, publicar y ejecutar; procesos sin estado; servicios exportados por vinculación de puertos; concurrencia escalando por procesos; desechabilidad (arranque rápido y parada limpia); paridad entre desarrollo y producción; registros como flujo de eventos; y procesos administrativos como tareas puntuales del mismo artefacto. Agrupados por lo que protegen, cuatro cubren la reproducibilidad (código, dependencias, construir-publicar-ejecutar, procesos administrativos), tres cubren la portabilidad entre entornos (configuración, servicios de apoyo, paridad) y cinco cubren la elasticidad y la recuperación (procesos, concurrencia, desechabilidad, vinculación de puertos, registros). La clase mide los factores de las dos últimas agrupaciones, que son los que se pueden comprobar con un experimento.

Según [SE-P28-C009 — 12-factor y aplicaciones nativas de la nube](../../../classes/part-28-estilos-arquitectonicos/se-p28-c009-12-factor-y-aplicaciones-nativas-de-la-nube/README.md):

**Corrección.** Las sesiones pasan a un almacén externo, se añade a la lista de pruebas una ejecución con tres instancias y una caída, y se incluye en la lista de revisión de diseño la pregunta «¿qué guarda este proceso que otro no vea?». La lección es que un defecto de procesos sin estado solo aparece con más de una instancia, y por eso las pruebas deben ejecutarse con más de una.

## Ejemplo

Caso medido en la sección «Procesos sin estado: la sesión en memoria» de [SE-P28-C009 — 12-factor y aplicaciones nativas de la nube](../../../classes/part-28-estilos-arquitectonicos/se-p28-c009-12-factor-y-aplicaciones-nativas-de-la-nube/README.md):

Se simularon tres instancias detrás de un balanceador con 100 usuarios que inician sesión y luego hacen peticiones, en 1 000 peticiones, con una instancia que cae en la petición 500. Con las sesiones en la memoria de cada instancia y balanceo sin afinidad, 611 de 1 000 peticiones no encontraron su sesión: una petición que llega a una instancia distinta de la del inicio de sesión no la ve, aunque no haya caído nada. Con afinidad por usuario (cada usuario siempre a la misma instancia), fallaron 140, todas de los usuarios de la instancia caída.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Una aplicación con un estado local legítimo (un motor de base de datos, un sistema de archivos distribuido, una aplicación de escritorio) no puede ser un proceso sin estado, y los factores de procesos y de desechabilidad no se aplican igual. ([SE-P28-C009](../../../classes/part-28-estilos-arquitectonicos/se-p28-c009-12-factor-y-aplicaciones-nativas-de-la-nube/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P28-C008](../../../classes/part-28-estilos-arquitectonicos/se-p28-c008-arquitectura-celular-y-radio-de-impacto/README.md), [SE-P36-C008](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c008-disponibilidad-durabilidad-y-recuperacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Servicio de apoyo](../s/servicio-de-apoyo.md), [Guarda](../g/guarda.md), [Proceso](./proceso.md), [Servicio](../s/servicio.md), [Artefacto inmutable](../a/artefacto-inmutable.md), [Concurrencia](../c/concurrencia.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P28-C009 — 12-factor y aplicaciones nativas de la nube](../../../classes/part-28-estilos-arquitectonicos/se-p28-c009-12-factor-y-aplicaciones-nativas-de-la-nube/README.md) — [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md), Estilos arquitectónicos.

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «Procesos sin estado».

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Proceso](./proceso.md) · [Producción →](./produccion.md)
