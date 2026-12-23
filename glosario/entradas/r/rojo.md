# Rojo

[↑ Glosario](../../README.md) · [← RMA](./rma.md) · [Rojo y verde →](./rojo-y-verde.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** H — Ingeniería de software nativa con IA · **Primera aparición:** [Parte 45](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md)

## Definición

Estado en que una prueba nueva falla por la razón esperada.

Definición de trabajo de [SE-P45-C002 — TDD: ciclo rojo-verde-refactor y diseño emergente](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c002-tdd-ciclo-rojo-verde-refactor-y-diseno-emergente/README.md).

## Por qué importa

En [SE-P45-C002 — TDD: ciclo rojo-verde-refactor y diseño emergente](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c002-tdd-ciclo-rojo-verde-refactor-y-diseno-emergente/README.md), el tema «Rojo por la razón correcta» importa porque una prueba que falla por un error de sintaxis no demuestra nada.

## Cómo funciona

Según [SE-P45-C002 — TDD: ciclo rojo-verde-refactor y diseño emergente](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c002-tdd-ciclo-rojo-verde-refactor-y-diseno-emergente/README.md):

**Diagnóstico paso a paso.** (1) La prueba nunca vio un rojo, así que no hay evidencia de que detecte algo. (2) Se siembra el mutante «silencia a la persona en todos los cursos»: sobrevive. (3) La causa es que ningún ejemplo tenía dos cursos para una persona. (4) Se añade el escenario a la lista.

## Ejemplo

Ejemplo de [SE-P45-C002 — TDD: ciclo rojo-verde-refactor y diseño emergente](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c002-tdd-ciclo-rojo-verde-refactor-y-diseno-emergente/README.md) (sección «Ejemplo mínimo»):

Con una función que devuelve siempre `[]`, la prueba pasa de inmediato: es un caso del que no se puede extraer nada, y el ciclo lo reconoce porque no hubo rojo. La segunda prueba es la que hace falta: «a las 72 horas hay aviso». Falla con la función vacía, con el mensaje `assert [] == [('a', 72)]`, y esa es la razón correcta. La versión mínima que la pasa es el bucle de la versión 1.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- **Diagnóstico paso a paso.** (1) La prueba nunca vio un rojo, así que no hay evidencia de que detecte algo. ([SE-P45-C002](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c002-tdd-ciclo-rojo-verde-refactor-y-diseno-emergente/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P45-C001](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c001-mapa-de-metodologias-que-decide-cada-una-y-como-elegir/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Estado](../e/estado.md), [Lista de escenarios](../l/lista-de-escenarios.md), [Prueba que pasa de inmediato](../p/prueba-que-pasa-de-inmediato.md), [Refactor](./refactor.md), [Triangulación](../t/triangulacion.md), [Verde](../v/verde.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P45-C002 — TDD: ciclo rojo-verde-refactor y diseño emergente](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c002-tdd-ciclo-rojo-verde-refactor-y-diseno-emergente/README.md) — [Parte 45](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md), Metodologías de desarrollo: de TDD a ODD.

**También se usa en** (83 clases más lo mencionan; las que más):

[SE-P40-C001](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c001-integracion-continua-y-feedback-temprano/README.md), [SE-P43-C011](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c011-taller-estabilizar-antes-de-modernizar/README.md), [SE-P40-C003](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c003-tests-seguridad-y-politicas-como-gates/README.md), [SE-P45-C010](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c010-odd-desarrollo-organico-y-su-contraste-con-sdd/README.md), [SE-P35-C011](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c011-taller-demostrar-que-una-prueba-detecta-defectos/README.md), [SE-P14-C007](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c007-diseno-visual-tipografia-color-y-contraste/README.md), [SE-P19-C012](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md), [SE-P19-C001](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c001-plataforma-web-html-semantico-y-css/README.md).

**Aparece en los casos de estudio:** [Knight Capital](../../../casos/fallo/knight-capital.md), [Caída global de Meta](../../../casos/fallo/meta-2021.md), [CrowdStrike](../../../casos/fallo/crowdstrike.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← RMA](./rma.md) · [Rojo y verde →](./rojo-y-verde.md)
