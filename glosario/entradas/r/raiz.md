# Raíz

[↑ Glosario](../../README.md) · [← Ráfaga](./rafaga.md) · [Raíz de confianza →](./raiz-de-confianza.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md)

## Definición

Referencia inicial para un trazado de alcanzabilidad.

Definición de trabajo de [SE-P01-C009 — Runtimes, máquinas virtuales y recolección de basura](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c009-runtimes-maquinas-virtuales-y-recoleccion-de-basura/README.md).

## Por qué importa

La clase donde se define, [SE-P01-C009 — Runtimes, máquinas virtuales y recolección de basura](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c009-runtimes-maquinas-virtuales-y-recoleccion-de-basura/README.md), existe con este propósito: la clase existe para razonar sobre carga, memoria y recolección separando especificación de estrategia del runtime.

## Cómo funciona

Según [SE-P01-C009 — Runtimes, máquinas virtuales y recolección de basura](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c009-runtimes-maquinas-virtuales-y-recoleccion-de-basura/README.md):

Conteo de referencias recupera cuando el conteo llega a cero, pero ciclos requieren otro mecanismo. Un recolector por trazado parte de raíces y marca alcanzables; los demás pueden recuperarse. Hipótesis generacionales usan el patrón de que muchos objetos mueren jóvenes. Cada estrategia intercambia pausas, memoria, CPU y complejidad.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P01-C009 — Runtimes, máquinas virtuales y recolección de basura](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c009-runtimes-maquinas-virtuales-y-recoleccion-de-basura/README.md):

Un servicio guarda respuestas en una caché sin límite. Los objetos son alcanzables; no es fallo del GC. Se define tamaño, expiración, métrica y comportamiento al saturarse.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P01-C009 — Runtimes, máquinas virtuales y recolección de basura](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c009-runtimes-maquinas-virtuales-y-recoleccion-de-basura/README.md)) son:

- **toda memoria creciente = fuga GC** — causa: causas no separadas. Corrección: inspecciona alcanzabilidad, caché y memoria nativa.
- **`del` = liberación física** — causa: niveles confundidos. Corrección: habla de referencias y política del runtime.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- El recolector de ciclos (C) parte de las raíces, no encuentra esos objetos y los libera. ([SE-P01-C009](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c009-runtimes-maquinas-virtuales-y-recoleccion-de-basura/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P01-C007](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md), [SE-P01-C008](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c008-compilacion-interpretacion-bytecode-y-jit/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Alcanzabilidad](../a/alcanzabilidad.md), [Referencia](./referencia.md), [Finalización](../f/finalizacion.md), [Máquina virtual](../m/maquina-virtual.md), [Objeto alcanzable](../o/objeto-alcanzable.md), [Runtime](./runtime.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P01-C009 — Runtimes, máquinas virtuales y recolección de basura](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c009-runtimes-maquinas-virtuales-y-recoleccion-de-basura/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.

**También se usa en** (58 clases más lo mencionan; las que más):

[SE-P11-C011](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c011-taller-disenar-un-arbol-de-metricas/README.md), [SE-P39-C005](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c005-firmas-checksums-y-verificacion/README.md), [SE-P03-C007](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c007-tls-certificados-y-confianza-en-transito/README.md), [SE-P41-C009](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c009-postmortems-sin-culpa-y-aprendizaje/README.md), [SE-P21-C010](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c010-firma-sandbox-y-seguridad-del-cliente/README.md), [SE-P38-C011](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-taller-explotar-y-reparar-un-control-aparente/README.md), [SE-P07-C004](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c004-arboles-tries-y-estructuras-jerarquicas/README.md), [SE-P48-C006](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c006-sandboxes-reversibilidad-y-control-de-dano/README.md).

**Aparece en los casos de estudio:** [CrowdStrike](../../../casos/fallo/crowdstrike.md), [Incidente de base de datos de GitLab](../../../casos/fallo/gitlab-2017.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Ráfaga](./rafaga.md) · [Raíz de confianza →](./raiz-de-confianza.md)
