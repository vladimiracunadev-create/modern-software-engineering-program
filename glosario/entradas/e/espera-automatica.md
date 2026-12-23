# Espera automática

[↑ Glosario](../../README.md) · [← Espera](./espera.md) · [Espera exponencial con aleatoriedad →](./espera-exponencial-con-aleatoriedad.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Espera que hace la herramienta hasta que el elemento está listo para la acción.

Definición de trabajo de [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md).

## Por qué importa

La clase donde se define, [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md), existe con este propósito: la clase existe para que elijas qué prueba escribir según el defecto que quieres detectar y no según la herramienta que está de moda.

## Cómo funciona

Según [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md):

El recorrido de extremo a extremo ve defectos que dependen de la interacción entre piezas y del tiempo: pulsar dos veces, o dos búsquedas seguidas cuyas respuestas llegan en otro orden. Es también la capa donde la asincronía produce fallos que parecen aleatorios. La causa habitual es una **espera fija** («esperar 300 ms y comprobar»): como la latencia real tiene una cola larga, siempre hay un porcentaje de ejecuciones en que la respuesta llega después. La corrección es esperar **hasta que se cumpla una condición** (el texto aparece, el botón se activa) con un límite de tiempo, que es lo que hacen las aserciones con espera automática de las herramientas actuales. Martin Fowler agrupa estas causas bajo el no determinismo.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md):

La plataforma organiza las pruebas del formulario en capas: una suite de componente con consultas por rol y nombre para la lógica y los estados (límite, validación, formato, bloqueo del envío), reglas de accesibilidad automáticas en cada componente y en cada página, una instantánea visual con una tolerancia calibrada con el ruido propio del proyecto, y pocos recorridos de extremo a extremo que esperan por condición y se repiten ante una carrera. Los selectores usan rol y nombre; el identificador de prueba se reserva para elementos sin rol.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md)) son:

- **Una prueba falla «a veces»** — causa: espera fija frente a una latencia con cola larga. Corrección: esperar por condición con límite.
- **La instantánea falla sin cambios** — causa: tolerancia cero o fuentes y datos variables. Corrección: calibrar la tolerancia y fijar lo variable.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- La corrección es esperar **hasta que se cumpla una condición** (el texto aparece, el botón se activa) con un límite de tiempo, que es lo que hacen las aserciones con espera automática de las herramientas actuales. ([SE-P19-C013](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C004](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c004-estado-componentes-y-gestion-de-datos/README.md), [SE-P19-C005](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c005-formularios-validacion-y-experiencia-de-error/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Espera](./espera.md), [Herramientas](../h/herramientas.md), [Carrera](../c/carrera.md), [Espera por condición](./espera-por-condicion.md), [Instantánea visual](../i/instantanea-visual.md), [Localizador por rol](../l/localizador-por-rol.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md) — [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md), Web, frontend y aplicaciones progresivas.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Playwright: localizadores](https://playwright.dev/docs/locators) — localizadores por rol, texto y etiqueta y espera automática; autoridad: proyecto Playwright.
- [Testing Library: principios](https://testing-library.com/docs/guiding-principles/) — pruebas que se parecen al uso del software; autoridad: proyecto Testing Library.
- [Testing Library: prioridad de las consultas](https://testing-library.com/docs/queries/about/) — orden de las consultas y rol y nombre accesible; autoridad: proyecto Testing Library.
- [Playwright: buenas prácticas](https://playwright.dev/docs/best-practices) — pruebas de lo visible, localizadores y aserciones con espera; autoridad: proyecto Playwright.
- [axe-core](https://github.com/dequelabs/axe-core) — motor de reglas de accesibilidad de código abierto; autoridad: Deque Systems.

---

[↑ Glosario](../../README.md) · [← Espera](./espera.md) · [Espera exponencial con aleatoriedad →](./espera-exponencial-con-aleatoriedad.md)
