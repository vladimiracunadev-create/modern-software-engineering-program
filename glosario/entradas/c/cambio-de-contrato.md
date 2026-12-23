# Cambio de contrato

[↑ Glosario](../../README.md) · [← Cambio compatible](./cambio-compatible.md) · [Cambio de plan →](./cambio-de-plan.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 45](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md)

## Definición

Alteración de la interfaz de un colaborador; no es un refactor.

Definición de trabajo de [SE-P45-C003 — TDD en la práctica: escuelas de Londres y clásica, y sus límites](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c003-tdd-en-la-practica-escuelas-de-londres-y-clasica-y-sus-limites/README.md).

## Por qué importa

En [SE-P45-C003 — TDD en la práctica: escuelas de Londres y clásica, y sus límites](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c003-tdd-en-la-practica-escuelas-de-londres-y-clasica-y-sus-limites/README.md), el tema «Cambio de contrato» importa porque renombrar un puerto no es un refactor; rompe ambos estilos.

## Cómo funciona

Según [SE-P45-C003 — TDD en la práctica: escuelas de Londres y clásica, y sus límites](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c003-tdd-en-la-practica-escuelas-de-londres-y-clasica-y-sus-limites/README.md):

Un **refactor** cambia la estructura interna y conserva el comportamiento observable. Un **cambio de contrato** altera la interfaz de un colaborador: renombrar un puerto, añadir un parámetro obligatorio. Rompe cualquier prueba que use esa interfaz, con independencia del estilo. Es importante clasificar bien: cuando una prueba se rompe tras un cambio de contrato no hay nada que corregir en la prueba salvo adaptarla, y quien lo llama «refactor» induce a error en la revisión.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P45-C003 — TDD en la práctica: escuelas de Londres y clásica, y sus límites](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c003-tdd-en-la-practica-escuelas-de-londres-y-clasica-y-sus-limites/README.md):

*Escenario ilustrativo: las cifras y los resultados que aparecen en este ejemplo son supuestos de la narración, no mediciones.*

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Es importante clasificar bien: cuando una prueba se rompe tras un cambio de contrato no hay nada que corregir en la prueba salvo adaptarla, y quien lo llama «refactor» induce a error en la revisión. ([SE-P45-C003](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c003-tdd-en-la-practica-escuelas-de-londres-y-clasica-y-sus-limites/README.md))

## Relación con otros conceptos

- **Prerrequisito:** [Refactor](../r/refactor.md).
- **Ver también:** [Interfaz](../i/interfaz.md), [Doble](../d/doble.md), [Fake / doble con estado](../f/fake-doble-con-estado.md), [Simulado](../s/simulado.md), [Verificación de comportamiento](../v/verificacion-de-comportamiento.md), [Verificación de estado](../v/verificacion-de-estado.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P45-C003 — TDD en la práctica: escuelas de Londres y clásica, y sus límites](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c003-tdd-en-la-practica-escuelas-de-londres-y-clasica-y-sus-limites/README.md) — [Parte 45](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md), Metodologías de desarrollo: de TDD a ODD.

**También se usa en** (6 clases más lo mencionan; las que más):

[SE-P28-C002](../../../classes/part-28-estilos-arquitectonicos/se-p28-c002-microkernel-y-arquitecturas-de-plugins/README.md), [SE-P20-C015](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md), [SE-P28-C004](../../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md), [SE-P00-C002](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c002-historia-de-la-crisis-del-software-a-la-ingenieria-continua/README.md), [SE-P13-C003](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c003-contratos-invariantes-y-diseno-por-contrato/README.md), [SE-P34-C007](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c007-precios-empaquetado-y-limites-por-plan/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Cambio compatible](./cambio-compatible.md) · [Cambio de plan →](./cambio-de-plan.md)
