# Ráfaga

[↑ Glosario](../../README.md) · [← Radio de una filtración](./radio-de-una-filtracion.md) · [Raíz →](./raiz.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Grupo de solicitudes concentradas en un intervalo corto.

Definición de trabajo de [SE-P20-C009 — Caching, rate limiting y protección](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c009-caching-rate-limiting-y-proteccion/README.md).

## Por qué importa

En [SE-P20-C009 — Caching, rate limiting y protección](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c009-caching-rate-limiting-y-proteccion/README.md), el tema «Limitadores de tasa» importa porque cada algoritmo deja pasar un patrón distinto en el borde y bajo ráfagas legítimas.

## Cómo funciona

Según [SE-P20-C009 — Caching, rate limiting y protección](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c009-caching-rate-limiting-y-proteccion/README.md):

Un **limitador de ventana fija** cuenta solicitudes por intervalos alineados al reloj: simple, pero permite el doble del límite si la ráfaga cae a ambos lados del cambio de ventana. La **ventana deslizante** cuenta las últimas N segundos: exacta, con más memoria y más rechazos de tráfico legítimo agrupado. La **cubeta de fichas** acumula fichas a ritmo constante hasta una capacidad: permite ráfagas acotadas y mantiene la tasa media. La elección depende de si importa más el máximo instantáneo o la tasa sostenida.

## Ejemplo

Caso medido en la sección «Cuatro limitadores ante una ráfaga en el borde y ante tráfico uniforme» de [SE-P20-C009 — Caching, rate limiting y protección](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c009-caching-rate-limiting-y-proteccion/README.md):

El límite nominal es de 100 solicitudes por 10 s. Se envían 200 solicitudes agrupadas entre t = 9 y t = 11 (100 antes y 100 después del cambio de la ventana de 10 s), y por separado 1 000 solicitudes uniformes en 100 s (semilla 249). Se comparan ventana fija, ventana deslizante y cubeta de fichas de 10 por segundo con capacidad 20 y con capacidad 100.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P20-C009 — Caching, rate limiting y protección](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c009-caching-rate-limiting-y-proteccion/README.md)) son:

- **Los docentes ven notas viejas** — causa: TTL largo en datos que cambian. Corrección: TTL corto o invalidación al cambiar; revalidación condicional.
- **La caché no mejora la carga** — causa: capacidad menor que la popularidad concentrada. Corrección: medir aciertos y dimensionar la capacidad.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Un **limitador de ventana fija** cuenta solicitudes por intervalos alineados al reloj: simple, pero permite el doble del límite si la ráfaga cae a ambos lados del cambio de ventana. ([SE-P20-C009](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c009-caching-rate-limiting-y-proteccion/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C002](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c002-rest-y-semantica-de-recursos/README.md), [SE-P20-C008](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c008-archivos-streaming-y-cargas-extensas/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Intervalo](../i/intervalo.md), [429](../0-9/429.md), [Clave de caché](../c/clave-de-cache.md), [Cubeta de fichas](../c/cubeta-de-fichas.md), [Degradación elegante](../d/degradacion-elegante.md), [Lectura obsoleta](../l/lectura-obsoleta.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C009 — Caching, rate limiting y protección](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c009-caching-rate-limiting-y-proteccion/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

**También se usa en** (31 clases más lo mencionan; las que más):

[SE-P34-C002](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c002-aislamiento-multi-inquilino-y-vecino-ruidoso/README.md), [SE-P22-C002](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c002-microcontroladores-perifericos-y-buses/README.md), [SE-P36-C004](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c004-latencia-throughput-saturacion-y-capacidad/README.md), [SE-P07-C011](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c011-taller-elegir-por-carga-y-no-por-costumbre/README.md), [SE-P19-C009](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c009-pwa-cache-offline-y-sincronizacion/README.md), [SE-P36-C003](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c003-carga-estres-picos-y-endurance/README.md), [SE-P19-C002](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c002-javascript-dom-y-eventos-del-navegador/README.md), [SE-P20-C007](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c007-jobs-colas-y-procesamiento-diferido/README.md).

**Aparece en los casos de estudio:** [Stripe](../../../casos/exito/stripe.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [HTTP Caching (RFC 9111)](https://www.rfc-editor.org/rfc/rfc9111) — frescura, almacenes de caché y revalidación; autoridad: IETF.
- [Google SRE Book: Handling Overload](https://sre.google/sre-book/handling-overload/) — limitación de tasa y degradación; autoridad: Google.
- [Dean y Barroso, «The tail at scale» (CACM, 2013)](https://doi.org/10.1145/2408776.2408794) — latencia de cola en servicios compuestos; autoridad: Communications of the ACM.
- [Python: collections](https://docs.python.org/3/library/collections.html) — `OrderedDict` usado como LRU; autoridad: Python Software Foundation.
- [Python: threading](https://docs.python.org/3/library/threading.html) — hilos y eventos del experimento; autoridad: Python Software Foundation.

---

[↑ Glosario](../../README.md) · [← Radio de una filtración](./radio-de-una-filtracion.md) · [Raíz →](./raiz.md)
