# Sondeo de vida

[↑ Glosario](../../README.md) · [← Sondeo de disponibilidad](./sondeo-de-disponibilidad.md) · [Soporte tras la sucesora →](./soporte-tras-la-sucesora.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Comprobación de que el proceso no está bloqueado; su fallo provoca un reinicio.

Definición de trabajo de [SE-P20-C010 — Health, readiness y shutdown ordenado](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c010-health-readiness-y-shutdown-ordenado/README.md).

## Por qué importa

En [SE-P20-C010 — Health, readiness y shutdown ordenado](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c010-health-readiness-y-shutdown-ordenado/README.md), el tema «Dependencias y cascadas» importa porque un sondeo de vida que consulta una dependencia convierte su caída en una caída del servicio.

## Cómo funciona

Según [SE-P20-C010 — Health, readiness y shutdown ordenado](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c010-health-readiness-y-shutdown-ordenado/README.md):

El sondeo de **vida** responde «¿está el proceso atascado?» y su fallo provoca un **reinicio**: debe depender solo del propio proceso (por ejemplo, que el bucle de eventos responda). El de **disponibilidad** responde «¿puede atender solicitudes ahora?», incluye las dependencias necesarias y su fallo **retira** la instancia del reparto sin reiniciarla. El de **arranque** da tiempo a una instancia lenta de iniciarse sin que el de vida la mate. Confundirlos produce tanto reinicios innecesarios como instancias rotas que siguen recibiendo tráfico.

Según [SE-P20-C010 — Health, readiness y shutdown ordenado](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c010-health-readiness-y-shutdown-ordenado/README.md):

Reproduce el fallo de la clase: **un sondeo de vida que depende de la base de datos**. Haz que el sondeo `/salud/viva` abra una conexión a la base de datos y apágala 120 s. **Síntoma:** todas las instancias se reinician en minutos y el servicio tarda más en volver que la propia base de datos. **Hipótesis rivales:** (a) las instancias tienen un fallo propio; (b) el sondeo falla por la dependencia. **Prueba:** ejecuta el sondeo a mano contra la instancia con la base de datos caída y contra una con la base de datos sana, y observa el mismo proceso sano con resultados distintos. **Causa:** la vida depende de algo externo. **Corrección:** vida local y disponibilidad con dependencias.

## Ejemplo

Caso medido en la sección «Un sondeo de vida que consulta la base de datos» de [SE-P20-C010 — Health, readiness y shutdown ordenado](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c010-health-readiness-y-shutdown-ordenado/README.md):

Se simulan 600 s con sondeos cada 5 s; la base de datos cae entre los 100 s y los 220 s. Una instancia se reinicia tras 3 sondeos de vida fallidos y tarda 20 s en arrancar. En el primer diseño el sondeo de vida consulta la base de datos; en el segundo es local y solo el de disponibilidad la consulta.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Todas las instancias se reinician cuando cae la base de datos** — causa: el sondeo de vida consulta una dependencia externa. Corrección: vida local; dependencias en disponibilidad. ([SE-P20-C010](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c010-health-readiness-y-shutdown-ordenado/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- El sondeo de **vida** responde «¿está el proceso atascado?» y su fallo provoca un **reinicio**: debe depender solo del propio proceso (por ejemplo, que el bucle de eventos responda). ([SE-P20-C010](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c010-health-readiness-y-shutdown-ordenado/README.md))
- **un sondeo de vida que depende de la base de datos**. ([SE-P20-C010](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c010-health-readiness-y-shutdown-ordenado/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C007](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c007-jobs-colas-y-procesamiento-diferido/README.md), [SE-P20-C009](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c009-caching-rate-limiting-y-proteccion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Proceso](../p/proceso.md), [Calentamiento](../c/calentamiento.md), [Cascada de reinicios](../c/cascada-de-reinicios.md), [Drenaje](../d/drenaje.md), [Orquestador](../o/orquestador.md), [Plazo de gracia](../p/plazo-de-gracia.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C010 — Health, readiness y shutdown ordenado](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c010-health-readiness-y-shutdown-ordenado/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Google SRE Book: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — señales de monitorización; autoridad: Google.
- [Python: http.server](https://docs.python.org/3/library/http.server.html) — servidor local del experimento; autoridad: Python Software Foundation.
- [Python: threading](https://docs.python.org/3/library/threading.html) — hilos y su espera al cerrar; autoridad: Python Software Foundation.
- [Python: signal](https://docs.python.org/3/library/signal.html) — señales del sistema en Python; autoridad: Python Software Foundation.
- [W3C Trace Context](https://www.w3.org/TR/trace-context/) — propagación de la correlación entre servicios; autoridad: W3C.

---

[↑ Glosario](../../README.md) · [← Sondeo de disponibilidad](./sondeo-de-disponibilidad.md) · [Soporte tras la sucesora →](./soporte-tras-la-sucesora.md)
