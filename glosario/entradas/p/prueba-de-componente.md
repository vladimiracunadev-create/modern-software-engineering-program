# Prueba de componente

[↑ Glosario](../../README.md) · [← Prueba de carga](./prueba-de-carga.md) · [Prueba de contrato →](./prueba-de-contrato.md)

> **Tipo:** práctica o técnica · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Prueba que monta una pieza de interfaz con un estado y comprueba lo que una persona percibe de ella.

Definición de trabajo de [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md).

## Por qué importa

En [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md), el tema «Prueba de componente» importa porque comprueba lógica y estados rápido y sin red

## Cómo funciona

Según [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md):

Una prueba de componente monta la pieza con un estado y comprueba lo que una persona percibe: que el botón de enviar esté desactivado hasta que el formulario sea válido, que un monto fuera de rango muestre un error, que el importe se formatee con céntimos. El principio que recoge Testing Library es que cuanto más se parece la prueba a cómo se usa el software, más confianza da y menos se rompe al refactorizar. Por eso se consulta por **rol y nombre accesible** (`botón «Enviar»`, `campo «Monto»`) y no por una clase o la posición en el árbol. Una consecuencia útil: si el campo no tiene etiqueta, la consulta por etiqueta falla, y la prueba detecta de paso un defecto de accesibilidad.

Según [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md):

Reproduce el fallo de la clase: **una suite en verde deja pasar un defecto visible**. Activa `m08_margen` (el margen pasa de 16 a 14 px) y ejecuta la prueba de componente y las reglas de accesibilidad. **Síntoma:** ambas pasan. **Hipótesis rivales:** (a) el defecto no cambia nada observable; (b) ninguna de esas suites mira el aspecto. **Prueba:** compara la imagen con la de referencia y observa que difiere en un 13,8 % de las celdas. **Causa:** ninguna capa de comportamiento comprueba el aspecto. **Corrección:** añadir la instantánea visual con una tolerancia calibrada. **Regresión:** esa instantánea, que ahora falla si el margen cambia.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md):

La plataforma organiza las pruebas del formulario en capas: una suite de componente con consultas por rol y nombre para la lógica y los estados (límite, validación, formato, bloqueo del envío), reglas de accesibilidad automáticas en cada componente y en cada página, una instantánea visual con una tolerancia calibrada con el ruido propio del proyecto, y pocos recorridos de extremo a extremo que esperan por condición y se repiten ante una carrera. Los selectores usan rol y nombre; el identificador de prueba se reserva para elementos sin rol.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Una respuesta vieja sobrescribe una nueva** — causa: falta descartar la respuesta obsoleta y ninguna prueba fuerza el orden. Corrección: prueba de componente con orden inverso y repeticiones en la grande. ([SE-P19-C013](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- La prueba de componente con orden de respuesta fijo no lo ve, y la visual tampoco. ([SE-P19-C013](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C004](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c004-estado-componentes-y-gestion-de-datos/README.md), [SE-P19-C005](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c005-formularios-validacion-y-experiencia-de-error/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Estado](../e/estado.md), [Interfaz](../i/interfaz.md), [Carrera](../c/carrera.md), [Espera automática](../e/espera-automatica.md), [Espera por condición](../e/espera-por-condicion.md), [Instantánea visual](../i/instantanea-visual.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md) — [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md), Web, frontend y aplicaciones progresivas.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P42-C003](../../../classes/part-42-ingenieria-del-caos/se-p42-c003-inyeccion-de-fallos-de-red-latencia-y-dependencias/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Testing Library: principios](https://testing-library.com/docs/guiding-principles/) — pruebas que se parecen al uso del software; autoridad: proyecto Testing Library.
- [Testing Library: prioridad de las consultas](https://testing-library.com/docs/queries/about/) — orden de las consultas y rol y nombre accesible; autoridad: proyecto Testing Library.
- [Playwright: buenas prácticas](https://playwright.dev/docs/best-practices) — pruebas de lo visible, localizadores y aserciones con espera; autoridad: proyecto Playwright.
- [Playwright: localizadores](https://playwright.dev/docs/locators) — localizadores por rol, texto y etiqueta y espera automática; autoridad: proyecto Playwright.
- [axe-core](https://github.com/dequelabs/axe-core) — motor de reglas de accesibilidad de código abierto; autoridad: Deque Systems.

---

[↑ Glosario](../../README.md) · [← Prueba de carga](./prueba-de-carga.md) · [Prueba de contrato →](./prueba-de-contrato.md)
