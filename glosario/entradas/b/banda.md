# Banda

[↑ Glosario](../../README.md) · [← Balanceo de carga](./balanceo-de-carga.md) · [Banda muerta →](./banda-muerta.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** G — Operación, evolución y liderazgo · **Primera aparición:** [Parte 42](../../../classes/part-42-ingenieria-del-caos/README.md)

## Definición

Intervalo de valores que el indicador toma por azar en un sistema sano en la ventana elegida.

Definición de trabajo de [SE-P42-C001 — Principios de la ingeniería del caos: estado estable e hipótesis](../../../classes/part-42-ingenieria-del-caos/se-p42-c001-principios-de-la-ingenieria-del-caos-estado-estable-e-hipotesis/README.md).

## Por qué importa

En [SE-P42-C001 — Principios de la ingeniería del caos: estado estable e hipótesis](../../../classes/part-42-ingenieria-del-caos/se-p42-c001-principios-de-la-ingenieria-del-caos-estado-estable-e-hipotesis/README.md), el tema «Ruido y ventana» importa porque el ancho de la banda depende del tiempo que se mide.

## Cómo funciona

Según [SE-P42-C001 — Principios de la ingeniería del caos: estado estable e hipótesis](../../../classes/part-42-ingenieria-del-caos/se-p42-c001-principios-de-la-ingenieria-del-caos-estado-estable-e-hipotesis/README.md):

La consecuencia práctica es que el estado estable no es un número sino una **banda** (por ejemplo, media menos tres desviaciones medidas con la ventana del experimento). El estado estable de una hipótesis se escribe con la métrica, la ventana y la banda: «proporción de entregas correctas en menos de 120 ms, ventana de 60 s, dentro de 96,5 % ± 0,7 puntos».

Según [SE-P42-C001 — Principios de la ingeniería del caos: estado estable e hipótesis](../../../classes/part-42-ingenieria-del-caos/se-p42-c001-principios-de-la-ingenieria-del-caos-estado-estable-e-hipotesis/README.md):

Reproduce el fallo clásico de la clase: **refutar una hipótesis con una regla sin banda**. Aplica la regla «menor que la media» a ventanas de 60 s de un sistema sano y cuenta las refutaciones.

## Ejemplo

Caso medido en la sección «Ruido y ventana: la banda del estado estable» de [SE-P42-C001 — Principios de la ingeniería del caos: estado estable e hipótesis](../../../classes/part-42-ingenieria-del-caos/se-p42-c001-principios-de-la-ingenieria-del-caos-estado-estable-e-hipotesis/README.md):

Un indicador calculado sobre una ventana de pocas peticiones oscila por azar. Si la proporción verdadera de peticiones rápidas es 96,5 % y la ventana contiene n peticiones independientes, la desviación típica es `sqrt(p(1-p)/n)`. Con 90 peticiones por segundo, una ventana de 5 s tiene unas 450 peticiones y una desviación de 0,9 puntos; una de 120 s tiene 10 800 y 0,17. En la práctica es algo mayor porque las peticiones no son independientes (las colas las correlacionan), y por eso se mide en lugar de calcularse.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **La hipótesis se refuta con el sistema sano** — causa: regla sin banda. Corrección: medir la línea base y usar media menos tres desviaciones. ([SE-P42-C001](../../../classes/part-42-ingenieria-del-caos/se-p42-c001-principios-de-la-ingenieria-del-caos-estado-estable-e-hipotesis/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- La consecuencia práctica es que el estado estable no es un número sino una **banda** (por ejemplo, media menos tres desviaciones medidas con la ventana del experimento). ([SE-P42-C001](../../../classes/part-42-ingenieria-del-caos/se-p42-c001-principios-de-la-ingenieria-del-caos-estado-estable-e-hipotesis/README.md))
- **refutar una hipótesis con una regla sin banda**. ([SE-P42-C001](../../../classes/part-42-ingenieria-del-caos/se-p42-c001-principios-de-la-ingenieria-del-caos-estado-estable-e-hipotesis/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P36-C004](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c004-latencia-throughput-saturacion-y-capacidad/README.md), [SE-P36-C006](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c006-timeouts-retries-backoff-y-jitter/README.md), [SE-P36-C007](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c007-circuit-breakers-bulkheads-y-degradacion/README.md), [SE-P41-C005](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c005-sli-slo-sla-y-presupuestos-de-error/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Indicador](../i/indicador.md), [Intervalo](../i/intervalo.md), [Valor](../v/valor.md), [Ventana](../v/ventana.md), [Estado estable](../e/estado-estable.md), [Experimento A/A](../e/experimento-a-a.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P42-C001 — Principios de la ingeniería del caos: estado estable e hipótesis](../../../classes/part-42-ingenieria-del-caos/se-p42-c001-principios-de-la-ingenieria-del-caos-estado-estable-e-hipotesis/README.md) — [Parte 42](../../../classes/part-42-ingenieria-del-caos/README.md), Ingeniería del caos.

**También se usa en** (36 clases más lo mencionan; las que más):

[SE-P37-C002](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c002-iec-61508-y-niveles-de-integridad-de-seguridad/README.md), [SE-P22-C009](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c009-edge-gateways-y-procesamiento-local/README.md), [SE-P25-C009](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c009-complejidad-accidental-y-esencial/README.md), [SE-P38-C009](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c009-vulnerabilidades-divulgacion-y-respuesta/README.md), [SE-P23-C004](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c004-gpu-y-aceleradores-modelo-de-ejecucion/README.md), [SE-P14-C001](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c001-diseno-centrado-en-personas-y-tareas/README.md), [SE-P33-C009](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c009-multi-cloud-hibrido-y-portabilidad-real/README.md), [SE-P42-C002](../../../classes/part-42-ingenieria-del-caos/se-p42-c002-disenar-experimentos-de-fallo-alcance-y-radio-de-impacto/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md), [WhatsApp](../../../casos/exito/whatsapp.md), [Uber](../../../casos/exito/uber.md), [Spotify](../../../casos/exito/spotify.md), [Cloudflare](../../../casos/exito/cloudflare.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Principles of Chaos Engineering](https://principlesofchaos.org/) — estado estable, hipótesis y salida medible; autoridad: documento vivo de la comunidad de ingeniería del caos.
- [Netflix: «Chaos Engineering Upgraded»](https://netflixtechblog.com/chaos-engineering-upgraded-878d341f15fa) — ejemplo de experimento con estado estable, hipótesis y grupo de control; autoridad: blog de ingeniería de Netflix.
- [Google SRE: Service Level Objectives](https://sre.google/sre-book/service-level-objectives/) — indicadores, ventanas y percentiles; autoridad: libro de ingeniería de confiabilidad de Google.
- [Google SRE: Embracing Risk](https://sre.google/sre-book/embracing-risk/) — presupuesto de error; autoridad: libro de ingeniería de confiabilidad de Google.
- [Python: statistics](https://docs.python.org/3/library/statistics.html) — desviación típica usada en los experimentos; autoridad: documentación de Python.

---

[↑ Glosario](../../README.md) · [← Balanceo de carga](./balanceo-de-carga.md) · [Banda muerta →](./banda-muerta.md)
