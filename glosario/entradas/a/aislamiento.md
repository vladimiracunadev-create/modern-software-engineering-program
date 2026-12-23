# Aislamiento

[↑ Glosario](../../README.md) · [← AI-Augmented Software Engineer](./ai-augmented-software-engineer.md) · [Aislamiento de datos →](./aislamiento-de-datos.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Técnica que impide que el fallo de un complemento se propague al núcleo o a otros complementos.

Definición de trabajo de [SE-P28-C002 — Microkernel y arquitecturas de plugins](../../../classes/part-28-estilos-arquitectonicos/se-p28-c002-microkernel-y-arquitecturas-de-plugins/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P20-C017 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md): Característica de una prueba que no depende del estado dejado por otra.

## Por qué importa

En [SE-P28-C002 — Microkernel y arquitecturas de plugins](../../../classes/part-28-estilos-arquitectonicos/se-p28-c002-microkernel-y-arquitecturas-de-plugins/README.md), el tema «Aislamiento» importa porque contiene fallos y bloqueos a costos muy distintos.

## Cómo funciona

Según [SE-P28-C002 — Microkernel y arquitecturas de plugins](../../../classes/part-28-estilos-arquitectonicos/se-p28-c002-microkernel-y-arquitecturas-de-plugins/README.md):

Un complemento puede lanzar una excepción, quedarse bloqueado, consumir memoria sin límite o terminar el proceso. La defensa más barata es capturar la excepción en el despachador (`try`/`except`) y continuar con el siguiente complemento. En el experimento, con ocho complementos de los cuales uno lanza `RuntimeError`, el despachador entrega siete resultados y registra el error; sin captura, la excepción detiene la entrega a los demás. Esa defensa no ayuda con un complemento lento: uno que duerme un segundo bloquea al núcleo durante 1,00 s en el mismo hilo. Para el bloqueo hace falta ejecutar el complemento en otro hilo o proceso con un límite de tiempo: un proceso con `timeout` de 0,3 s cortó al lento a los 314 ms.

Según [SE-P28-C002 — Microkernel y arquitecturas de plugins](../../../classes/part-28-estilos-arquitectonicos/se-p28-c002-microkernel-y-arquitecturas-de-plugins/README.md):

**Diagnóstico paso a paso.** (1) Se revisa el cargador: no comprueba la versión del complemento, de modo que los cinco complementos de la versión 1 se cargaron. (2) Se despacha un evento de prueba: cada complemento devuelve una cadena y el despachador espera un diccionario; el acceso `res["status"]` lanza `TypeError`. (3) El despachador captura la excepción y la registra con un nivel que nadie vigila. (4) El aislamiento funcionó como estaba diseñado y por eso el fallo fue silencioso.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P28-C002 — Microkernel y arquitecturas de plugins](../../../classes/part-28-estilos-arquitectonicos/se-p28-c002-microkernel-y-arquitecturas-de-plugins/README.md):

*Escenario ilustrativo: las cifras y los resultados que aparecen en este ejemplo son supuestos de la narración, no mediciones.*

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Son más de cinco órdenes de magnitud de diferencia, y por eso el aislamiento por proceso se reserva para complementos de terceros no confiables o para tareas poco frecuentes. ([SE-P28-C002](../../../classes/part-28-estilos-arquitectonicos/se-p28-c002-microkernel-y-arquitecturas-de-plugins/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C004](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c004-validacion-errores-y-contratos-consistentes/README.md), [SE-P20-C005](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c005-autenticacion-autorizacion-y-contexto/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Característica](../c/caracteristica.md), [Complemento](../c/complemento.md), [Estado](../e/estado.md), [Núcleo](../n/nucleo.md), [Adaptador de compatibilidad](./adaptador-de-compatibilidad.md), [Aislamiento de datos](./aislamiento-de-datos.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C017 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.
- [SE-P28-C002 — Microkernel y arquitecturas de plugins](../../../classes/part-28-estilos-arquitectonicos/se-p28-c002-microkernel-y-arquitecturas-de-plugins/README.md) — [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md), Estilos arquitectónicos.

**También se usa en** (106 clases más lo mencionan; las que más):

[SE-P34-C002](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c002-aislamiento-multi-inquilino-y-vecino-ruidoso/README.md), [SE-P28-C006](../../../classes/part-28-estilos-arquitectonicos/se-p28-c006-multi-tenancy-y-aislamiento/README.md), [SE-P47-C005](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c005-agentes-herramientas-permisos-y-limites-de-autoridad/README.md), [SE-P29-C003](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c003-transacciones-aislamiento-y-concurrencia/README.md), [SE-P34-C001](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c001-que-hace-distinto-a-un-producto-saas/README.md), [SE-P02-C010](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c010-virtualizacion-wsl-y-aislamiento-local/README.md), [SE-P23-C011](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c011-taller-elegir-y-aislar-un-runtime-para-una-carga-no-confiable/README.md), [SE-P08-C007](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c007-entornos-virtuales-y-aislamiento-de-dependencias/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md), [WhatsApp](../../../casos/exito/whatsapp.md), [Uber](../../../casos/exito/uber.md), [Amazon](../../../casos/exito/amazon.md), [Spotify](../../../casos/exito/spotify.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Hypothesis: documentation](https://hypothesis.readthedocs.io/en/latest/) — pruebas basadas en propiedades en Python; autoridad: proyecto Hypothesis.
- [Schemathesis: documentation](https://schemathesis.readthedocs.io/en/stable/) — pruebas de una API generadas desde su esquema; autoridad: proyecto Schemathesis.
- [Pact: documentation](https://docs.pact.io/) — pruebas de contrato dirigidas por el consumidor; autoridad: proyecto Pact.
- [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) — proporción entre pruebas de distinto nivel y pruebas de contrato; autoridad: Martin Fowler (artículo técnico, no norma).
- [Eradicating Non-Determinism in Tests](https://martinfowler.com/articles/nonDeterminism.html) — causas de pruebas no deterministas; autoridad: Martin Fowler (artículo técnico, no norma).

---

[↑ Glosario](../../README.md) · [← AI-Augmented Software Engineer](./ai-augmented-software-engineer.md) · [Aislamiento de datos →](./aislamiento-de-datos.md)
