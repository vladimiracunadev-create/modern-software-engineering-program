# Criterio de parada

[↑ Glosario](../../README.md) · [← Criterio de éxito](./criterio-de-exito.md) · [Criterio de retroceso →](./criterio-de-retroceso.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 22](../../../classes/part-22-embedded-iot-y-tiempo-real/README.md)

## Definición

Condición que termina el bucle.

Definición de trabajo de [SE-P48-C005 — Loops de agentes y criterios de parada](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c005-loops-de-agentes-y-criterios-de-parada/README.md).

## Por qué importa

En [SE-P22-C007 — Actualizaciones OTA y recuperación](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c007-actualizaciones-ota-y-recuperacion/README.md), el tema «Criterios de parada» importa porque sin una regla previa, nadie detiene un despliegue a tiempo.

## Cómo funciona

Según [SE-P22-C007 — Actualizaciones OTA y recuperación](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c007-actualizaciones-ota-y-recuperacion/README.md), en la sección «Criterios de parada»:

Un criterio de parada se fija antes de empezar: «detener si tres dispositivos informan fallo en la etapa», «detener si el porcentaje de arranques fallidos supera el 1 %». Sin él, la decisión se toma bajo presión, con información parcial. Un criterio útil tiene umbral, ventana y responsable, igual que un disparador de replanificación (`SE-P15-C012`), y se acompaña de la capacidad de revertir a los dispositivos ya actualizados, que es lo que convierte una parada en una recuperación.

## Ejemplo

Ejemplo de [SE-P22-C007 — Actualizaciones OTA y recuperación](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c007-actualizaciones-ota-y-recuperacion/README.md) (sección «Ejemplo profesional»):

El equipo de la plataforma define el plan para sus 200 nodos. El firmware tiene dos ranuras de 256 KiB con un indicador de un byte atómico y un cargador que arranca la nueva en modo de prueba y vuelve a la anterior si no confirma en 60 s. La actualización es diferencial por bloques de 256 B con búsqueda en cualquier posición, con un tamaño típico de unos pocos kilobytes.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Nadie detiene un despliegue defectuoso** — causa: sin criterio de parada previo. Corrección: fijar umbral, ventana y responsable antes de empezar. ([SE-P22-C007](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c007-actualizaciones-ota-y-recuperacion/README.md))

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P22-C007 — Actualizaciones OTA y recuperación](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c007-actualizaciones-ota-y-recuperacion/README.md)) son: Las definiciones son operativas para el nodo de la sala. No convierten términos con una historia más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron tres simulaciones con datos sintéticos en Windows y Ubuntu (WSL2) con resultados idénticos. No se actualizó ningún dispositivo ni se usó un cargador de arranque: los pasos de la actualización, las imágenes sintéticas, el 0,9 de informe y los fallos independientes son construcciones del autor. La siguiente clase pregunta cómo el nodo sabe que la actualización que recibe es legítima.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P22-C006](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c006-protocolos-iot-y-conectividad-intermitente/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Condición](./condicion.md), [Actualización diferencial](../a/actualizacion-diferencial.md), [Actualización inalámbrica](../a/actualizacion-inalambrica.md), [Cambio de plan](./cambio-de-plan.md), [Despliegue por etapas](../d/despliegue-por-etapas.md), [Escalada](../e/escalada.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P22-C007 — Actualizaciones OTA y recuperación](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c007-actualizaciones-ota-y-recuperacion/README.md) — [Parte 22](../../../classes/part-22-embedded-iot-y-tiempo-real/README.md), Embedded, IoT y tiempo real.
- [SE-P48-C005 — Loops de agentes y criterios de parada](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c005-loops-de-agentes-y-criterios-de-parada/README.md) — [Parte 48](../../../classes/part-48-harness-y-agentic-engineering/README.md), Harness y agentic engineering.

**También se usa en** (12 clases más lo mencionan; las que más):

[SE-P36-C003](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c003-carga-estres-picos-y-endurance/README.md), [SE-P50-C007](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c007-despliegue-seguro-de-modelos-shadow-canary-y-rollback/README.md), [SE-P21-C007](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c007-actualizaciones-tiendas-y-distribucion-empresarial/README.md), [SE-P22-C012](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c012-proyecto-dispositivo-simulado-operable-y-actualizable/README.md), [SE-P48-C001](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c001-anatomia-de-un-harness-modelo-contexto-herramientas-y-bucles/README.md), [SE-P10-C007](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c007-prototipos-experimentos-y-reduccion-de-incertidumbre/README.md), [SE-P10-C010](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c010-criterios-de-no-exito-y-decisiones-de-abandono/README.md), [SE-P19-C001](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c001-plataforma-web-html-semantico-y-css/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «Criterios de parada».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Moran et al., RFC 9019: A Firmware Update Architecture for Internet of Things](https://www.rfc-editor.org/rfc/rfc9019) — arquitectura de actualización de firmware; autoridad: IETF.
- [Moran et al., RFC 9124: A Manifest Information Model for Firmware Updates in IoT Devices](https://www.rfc-editor.org/rfc/rfc9124) — modelo de información del manifiesto; autoridad: IETF.
- [The Update Framework (TUF)](https://theupdateframework.io/) — distribución segura de actualizaciones; autoridad: proyecto TUF (CNCF).
- [Uptane](https://uptane.org/) — marco de actualización segura de software para vehículos; autoridad: proyecto Uptane.
- [Tridgell y Mackerras, «The rsync algorithm»](https://rsync.samba.org/tech_report/) — diferencia de archivos con sumas de comprobación móviles; autoridad: proyecto rsync.

---

[↑ Glosario](../../README.md) · [← Criterio de éxito](./criterio-de-exito.md) · [Criterio de retroceso →](./criterio-de-retroceso.md)
