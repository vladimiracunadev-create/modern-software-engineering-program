# Arranque en frío

[↑ Glosario](../../README.md) · [← Arquitectura MooN](./arquitectura-moon.md) · [Arreglo contiguo y localidad →](./arreglo-contiguo-y-localidad.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 21](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/README.md)

## Definición

**Arranque en frío** es la creación de un entorno de ejecución para atender una petición cuando no hay uno disponible. Es el sentido principal de [SE-P33-C004](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c004-serverless-y-ejecucion-gestionada/README.md) (serverless y ejecución gestionada). El programa lo usa en cuatro contextos relacionados por la misma idea («parte de cero»): en [SE-P21-C001](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c001-modelos-de-aplicacion-movil-y-de-escritorio/README.md), arranque de una aplicación sin proceso ni estado en memoria; en [SE-P27-C007](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c007-arquitecturas-serverless-edge-y-peer-to-peer/README.md), latencia añadida al crear un entorno inexistente; en [SE-P50-C006](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c006-servir-modelos-latencia-lotes-y-gpu/README.md), tiempo desde que se pide una réplica hasta que sirve; y en [SE-P34-C008](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c008-marketplaces-y-plataformas-de-dos-lados/README.md), el problema distinto de las plataformas de dos lados que no llegan sin masa en el otro lado.

## Por qué importa

La primera petición tras un silencio paga el costo de crear el entorno. Eso no es una falla: según [SE-P33-C004](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c004-serverless-y-ejecucion-gestionada/README.md), es el precio de pagar solo cuando hay uso. La decisión que cambia es si ese costo es tolerable para el escenario de latencia, y qué hacer si no lo es.

## Cómo funciona

En serverless ([SE-P33-C004](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c004-serverless-y-ejecucion-gestionada/README.md)), para atender una petición la plataforma necesita un entorno con el código cargado. Si hay uno libre y vigente lo reutiliza (arranque caliente); si no, crea uno: reserva recursos, descarga o monta el código, inicia el proceso y ejecuta la inicialización. Los entornos pueden reutilizarse, pero la documentación de Lambda no promete cuánto se conservan inactivos. Resultado: mayor latencia tras un silencio y en cada pico que supera las instancias existentes.

En aplicaciones de teléfono y escritorio ([SE-P21-C001](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c001-modelos-de-aplicacion-movil-y-de-escritorio/README.md)) el arranque en frío parte sin proceso; en caliente encuentra el proceso vivo. La fracción de arranques fríos depende de la presión de memoria y del tiempo fuera, y el equipo no la controla; por eso restaurar el estado desde disco debe ser parte normal del arranque.

En servir modelos ([SE-P50-C006](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c006-servir-modelos-latencia-lotes-y-gpu/README.md)), es el tiempo hasta que una réplica nueva sirve, lo que limita cuán rápido puede reaccionar el escalado.

## Ejemplo

[SE-P27-C007](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c007-arquitecturas-serverless-edge-y-peer-to-peer/README.md): la revisión antivirus pasa a funciones bajo demanda con 10 instancias provisionadas durante la ventana de cierre, porque el 11,1 % de arranques en frío al inicio del pico era inaceptable. Con una función de 512 MB y 0,15 s, el equilibrio de costo es de 7,8 peticiones por segundo; como el tráfico medio ronda 2,5 por segundo, gana el pago por uso. Los números son del patrón simulado de la clase.

## Errores y confusiones comunes

- **Primera petición lenta tras un silencio:** causa, inicialización pesada; corrección, reducir dependencias de arranque y medir ([SE-P33-C004](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c004-serverless-y-ejecucion-gestionada/README.md)).
- **Lentitud solo en los primeros segundos de un pico:** arranque concentrado; se aprovisionan instancias en la ventana crítica ([SE-P27-C007](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c007-arquitecturas-serverless-edge-y-peer-to-peer/README.md)).
- **Confundirlo con el calentamiento:** el arranque en frío es crear el entorno; el calentamiento es llenar cachés y conexiones de uno ya creado.

## Límites y cuándo no aplica

Con tráfico sostenido y alto el costo de arranque se amortiza y deja de ser relevante. Los tiempos de [SE-P27-C007](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c007-arquitecturas-serverless-edge-y-peer-to-peer/README.md) son construcciones del autor, no mediciones de un proveedor. Y el sentido de [SE-P34-C008](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c008-marketplaces-y-plataformas-de-dos-lados/README.md) es de mercado, no técnico: no se resuelve con instancias aprovisionadas.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C012](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-proyecto-servicio-contractual-operable/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Entorno](../e/entorno.md), [Estado](../e/estado.md), [Latencia](../l/latencia.md), [Problemas](../p/problemas.md), [Borde de la red](../b/borde-de-la-red.md), [Difusión por rumor](../d/difusion-por-rumor.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P21-C001 — Modelos de aplicación móvil y de escritorio](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c001-modelos-de-aplicacion-movil-y-de-escritorio/README.md) — [Parte 21](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/README.md), Software móvil, escritorio y multiplataforma.
- [SE-P27-C007 — Arquitecturas serverless, edge y peer-to-peer](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c007-arquitecturas-serverless-edge-y-peer-to-peer/README.md) — [Parte 27](../../../classes/part-27-arquitectura-de-software-y-dominio/README.md), Arquitectura de software y dominio.
- [SE-P33-C004 — Serverless y ejecución gestionada](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c004-serverless-y-ejecucion-gestionada/README.md) — [Parte 33](../../../classes/part-33-cloud-plataforma-e-infraestructura/README.md), Cloud, plataforma e infraestructura.
- [SE-P34-C008 — Marketplaces y plataformas de dos lados](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c008-marketplaces-y-plataformas-de-dos-lados/README.md) — [Parte 34](../../../classes/part-34-saas-y-plataformas-de-producto/README.md), SaaS y plataformas de producto.
- [SE-P50-C006 — Servir modelos: latencia, lotes y GPU](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c006-servir-modelos-latencia-lotes-y-gpu/README.md) — [Parte 50](../../../classes/part-50-machine-learning-en-produccion-y-mlops/README.md), Machine learning en producción y MLOps.

**También se usa en** (5 clases más lo mencionan; las que más):

[SE-P21-C002](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c002-ciclo-de-vida-suspension-y-reanudacion/README.md), [SE-P23-C002](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c002-webassembly-en-servidor-y-borde-component-model/README.md), [SE-P14-C004](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c004-estados-vacios-carga-error-y-recuperacion/README.md), [SE-P23-C001](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c001-webassembly-y-wasi/README.md), [SE-P29-C008](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c008-caches-y-consistencia-entre-capas/README.md).

**Aparece en los casos de estudio:** [Airbnb](../../../casos/exito/airbnb.md), [Cloudflare](../../../casos/exito/cloudflare.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [AWS Lambda: entorno de ejecución](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html) — fases de un entorno y su reutilización; autoridad: documentación del proveedor.
- [Google Cloud Run: documentación](https://cloud.google.com/run/docs) — servicio gestionado con escalado automático; autoridad: documentación del proveedor.
- [Serverless Computing: One Step Forward, Two Steps Back](https://arxiv.org/abs/1812.03651) — límites del modelo; autoridad: artículo de investigación (CIDR 2019).
- [CloudEvents](https://cloudevents.io/) — identificación de eventos y reenvíos; autoridad: proyecto de la Cloud Native Computing Foundation.
- [Python: opciones de línea de comandos](https://docs.python.org/3/using/cmdline.html) — medición del tiempo de importación; autoridad: documentación de Python.

---

[↑ Glosario](../../README.md) · [← Arquitectura MooN](./arquitectura-moon.md) · [Arreglo contiguo y localidad →](./arreglo-contiguo-y-localidad.md)
