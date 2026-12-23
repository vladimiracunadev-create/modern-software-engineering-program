# Ejemplo ejecutable

[↑ Glosario](../../README.md) · [← Ejemplo de aceptación](./ejemplo-de-aceptacion.md) · [Ejemplos concretos →](./ejemplos-concretos.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** C — Producto, requisitos y especificación · **Primera aparición:** [Parte 17](../../../classes/part-17-documentacion-y-conocimiento-tecnico/README.md)

## Definición

Ejemplo de uso cuya salida declarada se compara con la real de forma automática.

Definición de trabajo de [SE-P17-C006 — API docs, ejemplos y contratos publicados](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c006-api-docs-ejemplos-y-contratos-publicados/README.md).

## Por qué importa

En [SE-P17-C006 — API docs, ejemplos y contratos publicados](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c006-api-docs-ejemplos-y-contratos-publicados/README.md), el tema «Ejemplos ejecutables» importa porque un ejemplo que se ejecuta es una prueba; uno que no, una promesa.

## Cómo funciona

Según [SE-P17-C006 — API docs, ejemplos y contratos publicados](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c006-api-docs-ejemplos-y-contratos-publicados/README.md):

Es fácil medir que una función tiene docstring; es difícil medir que el docstring sirve. Una métrica de presencia detecta lo que falta del todo, y es útil como alarma; no dice nada sobre si el texto explica los parámetros, los errores o los casos límite. Por eso la medición de cobertura se combina con una revisión humana de una muestra y con los ejemplos ejecutables. Una documentación puede tener cobertura del 100 % y ser inútil, o del 60 % y bastar si cubre lo que se usa.

## Ejemplo

Caso medido en la sección «Diez ejemplos ejecutables frente a cinco cambios» de [SE-P17-C006 — API docs, ejemplos y contratos publicados](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c006-api-docs-ejemplos-y-contratos-publicados/README.md):

Se define una API en proceso con cuatro operaciones y diez ejemplos de uso con su estado y campos esperados (crear dos entregas, consultarlas, listar, un 404, un 400, calcular una penalización dos veces y un método no permitido). Se ejecutan contra la versión original y contra cuatro versiones: una renombra el campo `horas_retraso`, otra devuelve 200 en lugar de 201 al crear, otra convierte el `id` en texto y otra mueve la ruta de penalización. También se aplica una comprobación estática ingenua que solo compara los nombres de campo documentados con los devueltos.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P17-C006 — API docs, ejemplos y contratos publicados](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c006-api-docs-ejemplos-y-contratos-publicados/README.md)) son:

- **El ejemplo de la documentación devuelve algo distinto** — causa: se escribió a mano y no se ejecuta. Corrección: ejecutarlo en la integración continua contra el servicio de pruebas.
- **Los clientes reciben un código que la página no menciona** — causa: solo se documentó el camino feliz. Corrección: registrar los códigos observados y documentar causa y remedio.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P17-C006 — API docs, ejemplos y contratos publicados](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c006-api-docs-ejemplos-y-contratos-publicados/README.md)) son: Las definiciones son operativas para el portal; no reemplazan las de las especificaciones enlazadas abajo. Se ejecutaron tres experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con resultados idénticos tras corregir la lectura del cuerpo en el servidor. No se auditó ninguna API real ni se midió a ningún consumidor: la API es una función en proceso, el servidor es de juguete, las peticiones aleatorias exageran los errores y la cobertura de docstrings mide presencia.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P17-C005](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c005-diagramas-modelos-y-documentacion-visual/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Cobertura de documentación](../c/cobertura-de-documentacion.md), [Código de estado](../c/codigo-de-estado.md), [Contrato publicado](../c/contrato-publicado.md), [Referencia de API](../r/referencia-de-api.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P17-C006 — API docs, ejemplos y contratos publicados](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c006-api-docs-ejemplos-y-contratos-publicados/README.md) — [Parte 17](../../../classes/part-17-documentacion-y-conocimiento-tecnico/README.md), Documentación y conocimiento técnico.

**También se usa en** (7 clases más lo mencionan; las que más):

[SE-P46-C006](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c006-generacion-de-pruebas-documentacion-y-migraciones/README.md), [SE-P45-C008](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c008-sdd-spec-first-spec-anchored-y-spec-as-source/README.md), [SE-P17-C008](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c008-docs-as-code-revision-y-publicacion/README.md), [SE-P39-C006](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c006-versionado-compatibilidad-y-changelog/README.md), [SE-P05-C009](../../../classes/part-05-fundamentos-de-programacion/se-p05-c009-pruebas-tempranas-y-diseno-por-ejemplos/README.md), [SE-P13-C010](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c010-especificaciones-ejecutables-y-pruebas-contractuales/README.md), [SE-P46-C002](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c002-prompting-instrucciones-y-criterios-de-salida/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html) — descripción formal de interfaces HTTP; autoridad: OpenAPI Initiative.
- [RFC 9110, semántica de HTTP](https://www.rfc-editor.org/rfc/rfc9110) — métodos y códigos de estado; autoridad: IETF.
- [RFC 9457, detalles de problema para APIs HTTP](https://www.rfc-editor.org/rfc/rfc9457) — formato común de errores; autoridad: IETF.
- [PEP 257, convenciones de docstrings](https://peps.python.org/pep-0257/) — qué debe contener un docstring; autoridad: Python Software Foundation.
- [Python: `doctest`](https://docs.python.org/3/library/doctest.html) — ejecución de ejemplos en la documentación; autoridad: documentación de Python.

---

[↑ Glosario](../../README.md) · [← Ejemplo de aceptación](./ejemplo-de-aceptacion.md) · [Ejemplos concretos →](./ejemplos-concretos.md)
