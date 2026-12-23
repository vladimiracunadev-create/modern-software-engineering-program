# Frontera de aislamiento

[↑ Glosario](../../README.md) · [← Frontera](./frontera.md) · [Frontera de confianza →](./frontera-de-confianza.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 23](../../../classes/part-23-runtimes-y-plataformas-modernas/README.md)

## Definición

Mecanismo que limita lo que una carga puede ver, usar o alterar de otras.

Definición de trabajo de [SE-P23-C006 — Contenedores, microVM y sandboxes](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c006-contenedores-microvm-y-sandboxes/README.md).

## Por qué importa

La clase donde se define, [SE-P23-C006 — Contenedores, microVM y sandboxes](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c006-contenedores-microvm-y-sandboxes/README.md), existe con este propósito: la clase existe para que elijas una frontera de aislamiento con una pregunta de ingeniería y no con una marca:

## Cómo funciona

[SE-P23-C006 — Contenedores, microVM y sandboxes](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c006-contenedores-microvm-y-sandboxes/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: consulta la clase para el mecanismo completo.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P23-C006 — Contenedores, microVM y sandboxes](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c006-contenedores-microvm-y-sandboxes/README.md):

*Escenario ilustrativo: las cifras y los resultados que aparecen en este ejemplo son supuestos de la narración, no mediciones.*

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P23-C006 — Contenedores, microVM y sandboxes](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c006-contenedores-microvm-y-sandboxes/README.md)) son: Se midieron tres fronteras y se ejecutaron cuatro comprobaciones de un sandbox casero; no se ejecutó ningún contenedor, microVM ni núcleo de aplicación, y las probabilidades del modelo de capas son del autor. El siguiente paso, `SE-P23-C007`, estudia el hardware seguro: entornos de ejecución aislados cuyo estado puede demostrarse a distancia, y lo que esa demostración no prueba.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P23-C001](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c001-webassembly-y-wasi/README.md), [SE-P23-C005](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c005-rendimiento-y-costo-en-aceleradores/README.md), [SE-P33-C002](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c002-maquinas-virtuales-contenedores-y-aislamiento/README.md), [SE-P38-C001](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c001-principios-de-seguridad-y-modelos-de-amenaza/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Mecanismo](../m/mecanismo.md), [Causa común](../c/causa-comun.md), [Espacio de nombres](../e/espacio-de-nombres.md), [MicroVM](../m/microvm.md), [Núcleo de aplicación](../n/nucleo-de-aplicacion.md), [Superficie compartida](../s/superficie-compartida.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P23-C006 — Contenedores, microVM y sandboxes](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c006-contenedores-microvm-y-sandboxes/README.md) — [Parte 23](../../../classes/part-23-runtimes-y-plataformas-modernas/README.md), Runtimes y plataformas modernas.

**También se usa en** (3 clases más lo mencionan; las que más):

[SE-P23-C011](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c011-taller-elegir-y-aislar-un-runtime-para-una-carga-no-confiable/README.md), [SE-P23-C007](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c007-hardware-seguro-tee-y-atestacion/README.md), [SE-P33-C012](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c012-proyecto-plataforma-minima-reproducible/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Frontera](./frontera.md) · [Frontera de confianza →](./frontera-de-confianza.md)
