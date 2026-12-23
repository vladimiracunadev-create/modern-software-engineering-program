# Clave de lista

[↑ Glosario](../../README.md) · [← Clave de idempotencia](./clave-de-idempotencia.md) · [Clave de negocio →](./clave-de-negocio.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Identificador estable que permite emparejar un elemento nuevo con su antecesor para conservar su estado.

Definición de trabajo de [SE-P19-C004 — Estado, componentes y gestión de datos](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c004-estado-componentes-y-gestion-de-datos/README.md).

## Por qué importa

La clase donde se define, [SE-P19-C004 — Estado, componentes y gestión de datos](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c004-estado-componentes-y-gestion-de-datos/README.md), existe con este propósito: la clase existe para que decidas dónde vive cada dato de una interfaz (en un componente, compartido, en el servidor, en la URL o derivado de otro) y sepas qué falla cuando lo guardas dos veces, lo identificas mal o aceptas respuestas en el orden en que llegan, de modo que «la pantalla muestra algo raro» tenga una causa que se pueda buscar.

## Cómo funciona

[SE-P19-C004 — Estado, componentes y gestión de datos](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c004-estado-componentes-y-gestion-de-datos/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: Las definiciones son operativas para esta clase y deben contrastarse con la documentación enlazada al final.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P19-C004 — Estado, componentes y gestión de datos](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c004-estado-componentes-y-gestion-de-datos/README.md):

La lista de entregas de la plataforma usa el identificador de entrega como clave, deriva el total de adjuntos y el estado «con comentarios pendientes» de la lista, y obtiene los datos de un cliente que comparte una sola petición entre los componentes que la necesitan. El buscador asocia a cada consulta un contador y una señal de cancelación: la respuesta solo se aplica si su contador es el mayor visto. El comentario a medias vive en el estado local de la fila, que sigue al identificador.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P19-C004 — Estado, componentes y gestión de datos](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c004-estado-componentes-y-gestion-de-datos/README.md)) son:

- **El texto escrito aparece en otra fila tras reordenar** — causa: clave igual a la posición. Corrección: usar un identificador estable como clave.
- **El total de la cabecera no coincide con la lista** — causa: valor guardado aparte y una rama que no lo actualiza. Corrección: derivarlo de la lista.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P19-C004 — Estado, componentes y gestión de datos](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c004-estado-componentes-y-gestion-de-datos/README.md)) son: Las definiciones son operativas para esta clase y deben contrastarse con la documentación enlazada al final. Se ejecutaron tres experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con resultados idénticos. No se usó ningún marco real ni se midió una aplicación: el reconciliador es mínimo y las probabilidades de olvido y las latencias son construcciones del autor. La siguiente clase pregunta cómo se capturan y validan los datos que la persona escribe, y qué le decimos cuando algo falla.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C003](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c003-renderizado-cliente-servidor-estatico-e-hibrido/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Estado](../e/estado.md), [Carrera entre peticiones](./carrera-entre-peticiones.md), [Deduplicación de peticiones](../d/deduplicacion-de-peticiones.md), [Estado derivado](../e/estado-derivado.md), [Fuente de verdad](../f/fuente-de-verdad.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P19-C004 — Estado, componentes y gestión de datos](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c004-estado-componentes-y-gestion-de-datos/README.md) — [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md), Web, frontend y aplicaciones progresivas.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [React: Preserving and Resetting State](https://react.dev/learn/preserving-and-resetting-state) — estado asociado a posición y clave; autoridad: documentación de React.
- [React: Choosing the State Structure](https://react.dev/learn/choosing-the-state-structure) — evitar el estado duplicado y derivar valores; autoridad: documentación de React.
- [React: You Might Not Need an Effect](https://react.dev/learn/you-might-not-need-an-effect) — derivar en lugar de sincronizar con efectos; autoridad: documentación de React.
- [MDN: AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController) — cancelación de peticiones; autoridad: MDN.
- [Redux: Normalizing State Shape](https://redux.js.org/usage/structuring-reducers/normalizing-state-shape) — entidades por identificador; autoridad: documentación de Redux.

---

[↑ Glosario](../../README.md) · [← Clave de idempotencia](./clave-de-idempotencia.md) · [Clave de negocio →](./clave-de-negocio.md)
