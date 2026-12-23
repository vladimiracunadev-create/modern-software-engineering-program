# Caché

[↑ Glosario](../../README.md) · [← CAC (costo de adquisición de cliente)](./cac-costo-de-adquisicion-de-cliente.md) · [Caché de prefijo →](./cache-de-prefijo.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Almacén de resultados reutilizables que conviene acotar.

Definición de trabajo de [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md).

## Por qué importa

En [SE-P40-C002 — Pipelines, jobs, matrices y cachés](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c002-pipelines-jobs-matrices-y-caches/README.md), el tema «Cachés» importa porque una clave define qué se considera «la misma entrada»; equivocarse devuelve resultados falsos.

## Cómo funciona

Según [SE-P40-C002 — Pipelines, jobs, matrices y cachés](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c002-pipelines-jobs-matrices-y-caches/README.md):

Un **job** es una unidad de trabajo que se ejecuta en un ejecutor aislado, con su propio sistema de archivos, de modo que nada de lo que un job deja en disco está disponible para otro salvo que se transmita de forma explícita. Un **paso** es una instrucción dentro de un job y comparte con sus hermanos el mismo entorno. Las dependencias entre jobs (`needs` en la sintaxis de GitHub Actions) forman un **grafo dirigido sin ciclos**: un job empieza cuando han terminado todos los que necesita. Esa estructura es la que determina qué puede ejecutarse a la vez y qué debe esperar.

Según [SE-P40-C002 — Pipelines, jobs, matrices y cachés](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c002-pipelines-jobs-matrices-y-caches/README.md):

El equipo de la API de entregas dibuja su canalización con las duraciones reales de los últimos treinta días. El camino crítico pasa por compilar y por las pruebas e2e: los 22 minutos no bajarán comprando ejecutores. Deciden dividir e2e en tres grupos que corren a la vez (con lo que el camino se acorta a unos 14 minutos, a costa de tres arranques más) y mover la documentación a una etapa posterior que no bloquea. Para la matriz, la compatibilidad declarada es Linux, Windows y macOS, Python 3.10 a 3.13 y tres bases de datos; el producto completo son 36 jobs, y optan por doce combinaciones que cubren todas las parejas más la configuración de producción completa en cada ejecución nocturna.

## Ejemplo

Ejemplo de [SE-P40-C002 — Pipelines, jobs, matrices y cachés](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c002-pipelines-jobs-matrices-y-caches/README.md) (sección «Ejemplo profesional»):

El equipo de la API de entregas dibuja su canalización con las duraciones reales de los últimos treinta días. El camino crítico pasa por compilar y por las pruebas e2e: los 22 minutos no bajarán comprando ejecutores. Deciden dividir e2e en tres grupos que corren a la vez (con lo que el camino se acorta a unos 14 minutos, a costa de tres arranques más) y mover la documentación a una etapa posterior que no bloquea.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Funciona con caché y falla desde cero** — causa: la caché oculta una dependencia no declarada. Corrección: ejecutar periódicamente sin caché. ([SE-P40-C002](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c002-pipelines-jobs-matrices-y-caches/README.md))
- **La memoria crece sin fin con una caché** — causa: la caché retiene cada valor. Corrección: límite de tamaño o `WeakValueDictionary`. ([SE-P05-C011](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Diseñar la canalización es decidir dónde cortar: un job grande es simple y lento; muchos jobs pequeños son rápidos y pagan un arranque cada uno (descarga de imagen, preparación del entorno, restauración de caché). ([SE-P40-C002](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c002-pipelines-jobs-matrices-y-caches/README.md))
- **una prueba que falla en la troncal pero no en las ramas por una caché de clave fija**. ([SE-P40-C002](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c002-pipelines-jobs-matrices-y-caches/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C004](../../../classes/part-05-fundamentos-de-programacion/se-p05-c004-funciones-parametros-retorno-y-alcance/README.md), [SE-P05-C006](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Acotar](../a/acotar.md), [Almacén](../a/almacen.md), [Resultado](../r/resultado.md), [Alias](../a/alias.md), [Camino crítico](./camino-critico.md), [Centinela](./centinela.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P40-C002 — Pipelines, jobs, matrices y cachés](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c002-pipelines-jobs-matrices-y-caches/README.md) — [Parte 40](../../../classes/part-40-ci-cd-iac-y-platform-engineering/README.md), CI/CD, IaC y platform engineering.

**También se usa en** (138 clases más lo mencionan; las que más):

[SE-P29-C008](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c008-caches-y-consistencia-entre-capas/README.md), [SE-P19-C009](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c009-pwa-cache-offline-y-sincronizacion/README.md), [SE-P20-C009](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c009-caching-rate-limiting-y-proteccion/README.md), [SE-P21-C009](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c009-rendimiento-bateria-y-recursos-limitados/README.md), [SE-P03-C005](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c005-dns-nombres-resolucion-y-fallos/README.md), [SE-P03-C006](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c006-http-semantica-cache-y-negociacion/README.md), [SE-P36-C005](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c005-perfiles-benchmarks-y-errores-de-medicion/README.md), [SE-P01-C006](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c006-memoria-caches-almacenamiento-y-jerarquias/README.md).

## Sinónimos y traducción

**Sinónimos, siglas y variantes que usa el programa:** «Cachés».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [GitHub Actions: dependencias en caché](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching) — claves, respaldos y restricciones de la caché; autoridad: documentación de GitHub.
- [GitHub Actions: sintaxis de flujos de trabajo](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) — jobs, dependencias y matrices; autoridad: documentación de GitHub.
- [GitHub Actions: variaciones de un job](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/run-job-variations) — matrices de combinaciones; autoridad: documentación de GitHub.
- [NIST SP 800-142: Practical Combinatorial Testing](https://csrc.nist.gov/pubs/sp/800/142/final) — pruebas combinatorias y cobertura de parejas; autoridad: NIST.
- [Graham, «Bounds on Multiprocessing Timing Anomalies»](https://doi.org/10.1137/0117039) — anomalías de planificación con precedencias (SIAM Journal on Applied Mathematics, 1969); autoridad: artículo con DOI verificado en Crossref.

---

[↑ Glosario](../../README.md) · [← CAC (costo de adquisición de cliente)](./cac-costo-de-adquisicion-de-cliente.md) · [Caché de prefijo →](./cache-de-prefijo.md)
