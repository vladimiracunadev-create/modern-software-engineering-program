# Dependencia

[↑ Glosario](../../README.md) · [← Denegación por defecto](./denegacion-por-defecto.md) · [Dependencia alucinada →](./dependencia-alucinada.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md)

## Definición

**Dependencia** es una palabra con varios sentidos en el programa, todos con la idea de «algo que necesita de otra cosa». Las clases distinguen:

- **De software instalable** ([SE-P02-C008](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c008-instalacion-de-software-y-gestores-de-paquetes-del-sistema/README.md)): un componente requerido bajo una relación y una restricción declaradas (por ejemplo, una versión).
- **Entre componentes** ([SE-P05-C008](../../../classes/part-05-fundamentos-de-programacion/se-p05-c008-modulos-interfaces-y-separacion-de-responsabilidades/README.md)): el conocimiento de un componente sobre otro; es el acoplamiento visto como relación.
- **De orden de trabajo** ([SE-P11-C009](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c009-portafolio-opciones-y-secuenciacion-de-inversion/README.md), [SE-P15-C006](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c006-planificacion-de-entregas-y-gestion-de-dependencias/README.md)): una relación por la cual un elemento no puede empezar o terminar hasta que otro llegue a cierto estado.
- **Entre requisitos** ([SE-P12-C006](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c006-priorizacion-dependencias-y-negociacion/README.md)): una relación por la cual un requisito no puede entregarse, probarse o usarse sin otro.

El sentido común es una relación dirigida: A depende de B. Al leer la palabra hay que confirmar qué clase de relación es.

## Por qué importa

Una dependencia ignorada produce planes que no se pueden cumplir o sistemas que se rompen al cambiar una pieza. [SE-P12-C006](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c006-priorizacion-dependencias-y-negociacion/README.md) lo muestra en la planificación: ordenar por valor sin comprobar dependencias produce planes que prometen lo que no se puede construir con lo comprometido. [SE-P15-C006](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c006-planificacion-de-entregas-y-gestion-de-dependencias/README.md) lo muestra en la entrega: si el camino crítico pasa por una dependencia externa, todo el equipo espera la misma entrega.

## Cómo funciona

[SE-P12-C006](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c006-priorizacion-dependencias-y-negociacion/README.md) modela las dependencias entre requisitos como un grafo dirigido. Si hay un ciclo, los requisitos implicados son en realidad uno solo o están mal separados. Un conjunto es **entregable** si está cerrado bajo las dependencias: si contiene un requisito, contiene también todo aquello de lo que depende; por eso se verifica el cierre antes de aprobar un plan. [SE-P15-C006](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c006-planificacion-de-entregas-y-gestion-de-dependencias/README.md) trata las dependencias externas con una práctica: acordar con cada proveedor una fecha de aviso y un doble (una alternativa o un contrato que permita avanzar sin la entrega), y revisar el diagrama de dependencias en cada ciclo con el avance real. [SE-P11-C009](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c009-portafolio-opciones-y-secuenciacion-de-inversion/README.md) lo aplica al orden: se enumera o resuelve el orden con las dependencias, y no se hace primero lo de mayor valor propio.

## Ejemplo

En [SE-P12-C006](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c006-priorizacion-dependencias-y-negociacion/README.md), un requisito de alto valor nunca se hace porque su dependencia está fuera del presupuesto; la corrección es hacer visible la dependencia y decidir si se incluye o se retira el requisito. En [SE-P15-C006](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c006-planificacion-de-entregas-y-gestion-de-dependencias/README.md), todo el equipo espera la misma entrega externa porque el camino crítico pasa por ella; se divide el trabajo para que avance sin ella, con un contrato o un doble.

## Errores y confusiones comunes

- **El plan aprobado no se puede construir.** Se ordenó por valor sin comprobar dependencias; corrección ([SE-P12-C006](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c006-priorizacion-dependencias-y-negociacion/README.md)): verificar el cierre del conjunto.
- **Una dependencia «casi lista» que llega tarde.** No se pidió fecha de aviso ni alternativa ([SE-P15-C006](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c006-planificacion-de-entregas-y-gestion-de-dependencias/README.md)).
- **Un diagrama de dependencias desactualizado.** Se dibujó una vez; hay que revisarlo cada ciclo.

## Límites y cuándo no aplica

Un grafo de dependencias solo contiene las relaciones que alguien declaró: las no declaradas aparecen como sorpresas. Las clases tratan las dependencias de requisitos ([SE-P12-C006](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c006-priorizacion-dependencias-y-negociacion/README.md)) y de plan ([SE-P15-C006](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c006-planificacion-de-entregas-y-gestion-de-dependencias/README.md)) en contextos de planificación con ejemplos sintéticos, y las de software y de componentes en otros contextos; no se pueden trasladar sus reglas de un sentido a otro sin comprobar que la relación es la misma.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P02-C007](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c007-variables-de-entorno-configuracion-y-secretos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Componente](../c/componente.md), [Estado](../e/estado.md), [Relación](../r/relacion.md), [Requisito](../r/requisito.md), [Adaptador](../a/adaptador.md), [Alcance](../a/alcance.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P02-C008 — Instalación de software y gestores de paquetes del sistema](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c008-instalacion-de-software-y-gestores-de-paquetes-del-sistema/README.md) — [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md), Sistemas operativos, terminal y automatización base.
- [SE-P05-C008 — Módulos, interfaces y separación de responsabilidades](../../../classes/part-05-fundamentos-de-programacion/se-p05-c008-modulos-interfaces-y-separacion-de-responsabilidades/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P11-C009 — Portafolio, opciones y secuenciación de inversión](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c009-portafolio-opciones-y-secuenciacion-de-inversion/README.md) — [Parte 11](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/README.md), Economía, métricas y decisiones de producto.
- [SE-P12-C006 — Priorización, dependencias y negociación](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c006-priorizacion-dependencias-y-negociacion/README.md) — [Parte 12](../../../classes/part-12-ingenieria-de-requisitos/README.md), Ingeniería de requisitos.
- [SE-P15-C006 — Planificación de entregas y gestión de dependencias](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c006-planificacion-de-entregas-y-gestion-de-dependencias/README.md) — [Parte 15](../../../classes/part-15-procesos-planificacion-y-estimacion/README.md), Procesos, planificación y estimación.

**También se usa en** (409 clases más lo mencionan; las que más):

[SE-P36-C007](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c007-circuit-breakers-bulkheads-y-degradacion/README.md), [SE-P43-C004](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c004-dependencias-obsoletas-y-riesgo-acumulado/README.md), [SE-P39-C003](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c003-dependencias-directas-transitivas-y-vendorizacion/README.md), [SE-P26-C009](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c009-resiliencia-bulkhead-sidecar-ambassador-y-degradacion/README.md), [SE-P42-C003](../../../classes/part-42-ingenieria-del-caos/se-p42-c003-inyeccion-de-fallos-de-red-latencia-y-dependencias/README.md), [SE-P42-C004](../../../classes/part-42-ingenieria-del-caos/se-p42-c004-fallos-de-recursos-e-infraestructura-cpu-memoria-disco-y-nodos/README.md), [SE-P51-C008](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md), [SE-P31-C001](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c001-integracion-sincrona-y-asincrona/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md), [Uber](../../../casos/exito/uber.md), [Mercado Libre](../../../casos/exito/mercado-libre.md), [Amazon](../../../casos/exito/amazon.md), [Spotify](../../../casos/exito/spotify.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «Dependencias», «dependencias».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Boehm, «Software risk management: principles and practices» (IEEE Software, 1991)](https://doi.org/10.1109/52.62930) — identificar y priorizar riesgos de proyecto, incluidas las dependencias; autoridad: IEEE Software.
- [Karlsson y Ryan: A cost-value approach for prioritizing requirements (1997)](https://doi.org/10.1109/52.605933) — comparación por pares de valor y costo; autoridad: IEEE Software.
- [Stanford Encyclopedia of Philosophy: Voting Methods](https://plato.stanford.edu/entries/voting-methods/) — paradoja de Condorcet y métodos de votación; autoridad: Stanford University.
- [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html) — atributos de un conjunto de requisitos, incluida la priorización; autoridad: ISO, IEC e IEEE.
- [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) — priorización y negociación de requisitos; autoridad: IEEE Computer Society.

---

[↑ Glosario](../../README.md) · [← Denegación por defecto](./denegacion-por-defecto.md) · [Dependencia alucinada →](./dependencia-alucinada.md)
