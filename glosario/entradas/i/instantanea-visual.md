# Instantánea visual

[↑ Glosario](../../README.md) · [← Instantánea](./instantanea.md) · [Instante →](./instante.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Imagen de referencia con la que se compara la interfaz actual dentro de una tolerancia.

Definición de trabajo de [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md).

## Por qué importa

En [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md), el tema «Instantánea visual y tolerancia» importa porque detecta cambios de aspecto, con un compromiso entre ruido y sensibilidad

## Cómo funciona

Según [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md):

El experimento define un formulario de transferencia (monto, destino y botón de enviar) como un árbol de cajas con estilo calculado, y catorce defectos que se activan de uno en uno: un límite de monto equivocado, aceptar el envío con datos inválidos, redondear a entero en lugar de céntimos, quitar la etiqueta del campo, bajar el contraste del texto de ayuda, quitar la región de aviso de errores (`aria-live`), cambiar el orden de foco, un margen de 14 en lugar de 16 px, un color de marca ligeramente distinto, una fuente de 15 en lugar de 16 px, no colapsar el diseño en 320 px, permitir el doble envío, no descartar la respuesta obsoleta de una búsqueda y un botón de 20 px en lugar de 44.

Según [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md):

La plataforma organiza las pruebas del formulario en capas: una suite de componente con consultas por rol y nombre para la lógica y los estados (límite, validación, formato, bloqueo del envío), reglas de accesibilidad automáticas en cada componente y en cada página, una instantánea visual con una tolerancia calibrada con el ruido propio del proyecto, y pocos recorridos de extremo a extremo que esperan por condición y se repiten ante una carrera. Los selectores usan rol y nombre; el identificador de prueba se reserva para elementos sin rol. Compara esta organización con la original en tres casos: un margen que cambia de 16 a 14 px, un texto de ayuda más claro y una respuesta obsoleta que sobrescribe la nueva.

## Ejemplo

Ejemplo de [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md) (sección «Ejemplo profesional»):

La plataforma organiza las pruebas del formulario en capas: una suite de componente con consultas por rol y nombre para la lógica y los estados (límite, validación, formato, bloqueo del envío), reglas de accesibilidad automáticas en cada componente y en cada página, una instantánea visual con una tolerancia calibrada con el ruido propio del proyecto, y pocos recorridos de extremo a extremo que esperan por condición y se repiten ante una carrera. Los selectores usan rol y nombre; el identificador de prueba se reserva para elementos sin rol.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md)) son:

- **Una prueba falla «a veces»** — causa: espera fija frente a una latencia con cola larga. Corrección: esperar por condición con límite.
- **La instantánea falla sin cambios** — causa: tolerancia cero o fuentes y datos variables. Corrección: calibrar la tolerancia y fijar lo variable.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con recuentos idénticos. No se ejecutó ningún navegador, ni Playwright, ni Testing Library, ni axe-core; el formulario, la imagen, la latencia y las tasas de refactorización son modelos del autor. El bloque continúa con `SE-P19-C014`, que trata los límites entre piezas de interfaz (Web Components y microfrontends), y con el taller `SE-P19-C015`.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C004](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c004-estado-componentes-y-gestion-de-datos/README.md), [SE-P19-C005](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c005-formularios-validacion-y-experiencia-de-error/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Imagen](./imagen.md), [Interfaz](./interfaz.md), [Referencia](../r/referencia.md), [Tolerancia](../t/tolerancia.md), [Carrera](../c/carrera.md), [Espera automática](../e/espera-automatica.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md) — [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md), Web, frontend y aplicaciones progresivas.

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

[↑ Glosario](../../README.md) · [← Instantánea](./instantanea.md) · [Instante →](./instante.md)
