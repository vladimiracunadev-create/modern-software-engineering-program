# Selector

[↑ Glosario](../../README.md) · [← Selectividad](./selectividad.md) · [Selector de patrón →](./selector-de-patron.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Expresión con la que una prueba localiza un elemento de la página.

Definición de trabajo de [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md).

## Por qué importa

En [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md), el tema «Selectores» importa porque deciden cuánto mantenimiento cuesta cada refactorización

En [SE-P49-C011 — Taller: elegir y degradar un patrón agéntico](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c011-taller-elegir-y-degradar-un-patron-agentico/README.md), el tema «Selector» importa porque hace la decisión repetible y revisable.

## Cómo funciona

Según [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md):

Una prueba localiza el elemento con un selector. Si ese selector usa la estructura (la ruta `/div[2]/button[1]` o una clase de estilo), se rompe cuando la estructura cambia aunque el comportamiento no. Si usa lo que la persona percibe (rol y nombre accesible), se rompe solo cuando cambia eso. El identificador de prueba (`data-testid`) no se rompe nunca por un cambio de estilo, pero tampoco comprueba que el elemento sea accesible: no tiene rol ni nombre de verdad. La guía de Testing Library lo deja como último recurso por esa razón.

Según [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md):

La plataforma organiza las pruebas del formulario en capas: una suite de componente con consultas por rol y nombre para la lógica y los estados (límite, validación, formato, bloqueo del envío), reglas de accesibilidad automáticas en cada componente y en cada página, una instantánea visual con una tolerancia calibrada con el ruido propio del proyecto, y pocos recorridos de extremo a extremo que esperan por condición y se repiten ante una carrera. Los selectores usan rol y nombre; el identificador de prueba se reserva para elementos sin rol. Compara esta organización con la original en tres casos: un margen que cambia de 16 a 14 px, un texto de ayuda más claro y una respuesta obsoleta que sobrescribe la nueva.

## Ejemplo

Ejemplo de [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md) (sección «Ejemplo profesional»):

La plataforma organiza las pruebas del formulario en capas: una suite de componente con consultas por rol y nombre para la lógica y los estados (límite, validación, formato, bloqueo del envío), reglas de accesibilidad automáticas en cada componente y en cada página, una instantánea visual con una tolerancia calibrada con el ruido propio del proyecto, y pocos recorridos de extremo a extremo que esperan por condición y se repiten ante una carrera. Los selectores usan rol y nombre; el identificador de prueba se reserva para elementos sin rol.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Se rompen muchas pruebas al refactorizar** — causa: selectores por estructura o clase. Corrección: selectores por rol y nombre accesible. ([SE-P19-C013](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Se cuentan solo los selectores que identificaban un único elemento antes del cambio. ([SE-P19-C013](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C004](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c004-estado-componentes-y-gestion-de-datos/README.md), [SE-P19-C005](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c005-formularios-validacion-y-experiencia-de-error/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Expresión](../e/expresion.md), [Página](../p/pagina.md), [Carrera](../c/carrera.md), [Cobertura de un nivel](../c/cobertura-de-un-nivel.md), [Degradación](../d/degradacion.md), [Escalera de degradación](../e/escalera-de-degradacion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md) — [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md), Web, frontend y aplicaciones progresivas.
- [SE-P49-C011 — Taller: elegir y degradar un patrón agéntico](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c011-taller-elegir-y-degradar-un-patron-agentico/README.md) — [Parte 49](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/README.md), Patrones agénticos y sistemas con LLM.

**También se usa en** (13 clases más lo mencionan; las que más):

[SE-P19-C001](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c001-plataforma-web-html-semantico-y-css/README.md), [SE-P03-C008](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c008-proxies-balanceadores-gateways-y-cdn/README.md), [SE-P14-C009](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c009-internacionalizacion-localizacion-y-formatos-culturales/README.md), [SE-P21-C005](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c005-permisos-sensores-y-capacidades-del-dispositivo/README.md), [SE-P42-C002](../../../classes/part-42-ingenieria-del-caos/se-p42-c002-disenar-experimentos-de-fallo-alcance-y-radio-de-impacto/README.md), [SE-P47-C006](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c006-skills-plugins-hooks-y-entornos-aislados/README.md), [SE-P04-C001](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c001-descomposicion-abstraccion-y-reconocimiento-de-patrones/README.md), [SE-P04-C012](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c012-proyecto-especificacion-y-solucion-contrastable/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «Selectores».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Testing Library: principios](https://testing-library.com/docs/guiding-principles/) — pruebas que se parecen al uso del software; autoridad: proyecto Testing Library.
- [Testing Library: prioridad de las consultas](https://testing-library.com/docs/queries/about/) — orden de las consultas y rol y nombre accesible; autoridad: proyecto Testing Library.
- [Playwright: buenas prácticas](https://playwright.dev/docs/best-practices) — pruebas de lo visible, localizadores y aserciones con espera; autoridad: proyecto Playwright.
- [Playwright: localizadores](https://playwright.dev/docs/locators) — localizadores por rol, texto y etiqueta y espera automática; autoridad: proyecto Playwright.
- [axe-core](https://github.com/dequelabs/axe-core) — motor de reglas de accesibilidad de código abierto; autoridad: Deque Systems.

---

[↑ Glosario](../../README.md) · [← Selectividad](./selectividad.md) · [Selector de patrón →](./selector-de-patron.md)
