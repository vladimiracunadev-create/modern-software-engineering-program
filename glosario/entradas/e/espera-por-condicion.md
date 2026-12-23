# Espera por condición

[↑ Glosario](../../README.md) · [← Espera exponencial con aleatoriedad](./espera-exponencial-con-aleatoriedad.md) · [Espía →](./espia.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Espera que termina cuando se cumple una condición observable o se agota un límite de tiempo.

Definición de trabajo de [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md).

## Por qué importa

La clase donde se define, [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md), existe con este propósito: la clase existe para que elijas qué prueba escribir según el defecto que quieres detectar y no según la herramienta que está de moda.

## Cómo funciona

Según [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md):

**Cómo leer la figura.** Cada barra es una estrategia de espera y su longitud, el porcentaje de ejecuciones que fallan porque la respuesta llegó después. Subir la espera fija reduce los fallos pero nunca los elimina (la cola de respuestas lentas siempre cae fuera) y alarga todas las pruebas, incluidas las rápidas; la espera por condición paga solo lo que tarda la respuesta. **Dónde deja de valer:** la mediana de 180 ms, la dispersión y el 2 % de respuestas lentas son supuestos del autor; con un límite de 5 s también fallaría un servicio que de verdad no responde, y eso es lo que se desea.

## Ejemplo

Caso medido en la sección «Esperas fijas frente a esperas por condición» de [SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md):

Se simulan 20 000 ejecuciones de una prueba de extremo a extremo con latencia lognormal (mediana de 180 ms) y un 2 % de respuestas lentas (1,5 s más). Una espera fija de **200 ms** falla en el **44,6 %** de las ejecuciones; de **300 ms**, en el **21,45 %**; de **500 ms**, en el **6,53 %**; de **1 000 ms**, en el **2,25 %**. Esperar hasta que se cumpla la condición con un límite de 5 s falla en el **0 %**.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P19-C013 — Pruebas de frontend: componente, visual y de extremo a extremo](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md)) son:

- **Una prueba falla «a veces»** — causa: espera fija frente a una latencia con cola larga. Corrección: esperar por condición con límite.
- **La instantánea falla sin cambios** — causa: tolerancia cero o fuentes y datos variables. Corrección: calibrar la tolerancia y fijar lo variable.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Subir la espera fija reduce los fallos pero nunca los elimina (la cola de respuestas lentas siempre cae fuera) y alarga todas las pruebas, incluidas las rápidas; la espera por condición paga solo lo que tarda la respuesta. ([SE-P19-C013](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C004](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c004-estado-componentes-y-gestion-de-datos/README.md), [SE-P19-C005](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c005-formularios-validacion-y-experiencia-de-error/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Condición](../c/condicion.md), [Espera](./espera.md), [Límite](../l/limite.md), [Carrera](../c/carrera.md), [Espera automática](./espera-automatica.md), [Instantánea visual](../i/instantanea-visual.md).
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

[↑ Glosario](../../README.md) · [← Espera exponencial con aleatoriedad](./espera-exponencial-con-aleatoriedad.md) · [Espía →](./espia.md)
