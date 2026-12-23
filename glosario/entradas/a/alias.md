# Alias

[↑ Glosario](../../README.md) · [← Algoritmo](./algoritmo.md) · [Aliasing →](./aliasing.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Otro nombre, elemento o campo que apunta al mismo objeto.

Definición de trabajo de [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P20-C003 — RPC, GraphQL y selección de interfaz](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c003-rpc-graphql-y-seleccion-de-interfaz/README.md): Nombre alternativo que permite pedir el mismo campo varias veces en una consulta.

## Por qué importa

En [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md), el tema «Alias en colecciones» importa porque es el origen de la matriz con filas repetidas y del estado compartido entre registros.

## Cómo funciona

Según [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md):

Reproduce el fallo de la clase: **un plan «guardado» cambia cuando se modifica el original**. **Síntoma:** el informe de diferencias entre `antes` y `despues` sale vacío aunque la regla modificó el plan. **Hipótesis rivales:** (a) la regla no cambió nada; (b) `antes` es el mismo objeto que `despues`; (c) la copia dejó listas compartidas. **Prueba:** imprime `antes is despues` (`True` apunta a la asignación) y `antes["pruebas"] is despues["pruebas"]` (`True` apunta a la copia superficial). **Corrección:** `antes = copy.deepcopy(plan)` en la frontera, o una función del núcleo que devuelva un plan nuevo. **Regresión:** la prueba que modifica el plan devuelto y comprueba que el original no cambió. **Qué no prueba:** que no existan otros alias en el resto del programa; solo cierra este camino.

Según [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md):

Traslada el experimento a otro dominio sintético (por ejemplo, un carrito de compras con líneas anidadas): conserva el procedimiento de predecir, dibujar, medir y comprobar la independencia de las copias. La transferencia está lograda cuando explicas qué de tu modelo era específico de CPython (recuento inmediato, enteros reutilizados) y qué es principio general (referencias, alias, retención).

## Ejemplo

Ejemplo de [SE-P20-C003 — RPC, GraphQL y selección de interfaz](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c003-rpc-graphql-y-seleccion-de-interfaz/README.md) (sección «Preguntas frecuentes»):

Es insuficiente por sí solo: una consulta de profundidad 2 con alias repetidos o listas enormes puede ser muy costosa. Se combina con límite de nodos, paginación obligatoria y tiempo máximo.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md)) son:

- **Todas las filas de una matriz cambian a la vez** — causa: `[[0]*n]*n` repite una referencia. Corrección: comprensión con una fila nueva por vuelta.
- **La copia cambia cuando cambia el original** — causa: copia superficial con lista anidada. Corrección: `copy.deepcopy` o estructuras inmutables.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- **Qué no prueba:** que no existan otros alias en el resto del programa; solo cierra este camino. ([SE-P05-C011](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C004](../../../classes/part-05-fundamentos-de-programacion/se-p05-c004-funciones-parametros-retorno-y-alcance/README.md), [SE-P05-C006](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Objeto](../o/objeto.md), [Caché](../c/cache.md), [Carga por lotes](../c/carga-por-lotes.md), [Centinela](../c/centinela.md), [Contador de referencias](../c/contador-de-referencias.md), [Copia profunda](../c/copia-profunda.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P20-C003 — RPC, GraphQL y selección de interfaz](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c003-rpc-graphql-y-seleccion-de-interfaz/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

**También se usa en** (17 clases más lo mencionan; las que más):

[SE-P46-C010](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c010-privacidad-propiedad-intelectual-y-codigo-inseguro/README.md), [SE-P06-C001](../../../classes/part-06-paradigmas-de-programacion/se-p06-c001-programacion-imperativa-y-estado-mutable/README.md), [SE-P08-C006](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c006-gestores-de-versiones-de-runtimes/README.md), [SE-P38-C008](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/README.md), [SE-P47-C004](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c004-greenfield-brownfield-bug-fixing-e-idea-assessment/README.md), [SE-P05-C012](../../../classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md), [SE-P05-C015](../../../classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/README.md), [SE-P30-C007](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c007-linaje-catalogo-y-metadatos/README.md).

**Aparece en los casos de estudio:** [Incidente de base de datos de GitLab](../../../casos/fallo/gitlab-2017.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Python: preguntas frecuentes de programación](https://docs.python.org/3/faq/programming.html) — alias, argumentos mutables por defecto y listas multiplicadas; autoridad: Python Software Foundation.
- [Python: modelo de datos (objetos, valores y tipos)](https://docs.python.org/3/reference/datamodel.html) — identidad, tipo y valor; reutilización de inmutables; liberación dependiente de la implementación; autoridad: Python Software Foundation.
- [Python: módulo gc](https://docs.python.org/3/library/gc.html) — recolector de ciclos, activación y recolección manual; autoridad: Python Software Foundation.
- [Python: módulo weakref](https://docs.python.org/3/library/weakref.html) — referencias débiles y `WeakValueDictionary`; autoridad: Python Software Foundation.
- [Python: módulo copy](https://docs.python.org/3/library/copy.html) — copia superficial y profunda y su tratamiento de ciclos; autoridad: Python Software Foundation.

---

[↑ Glosario](../../README.md) · [← Algoritmo](./algoritmo.md) · [Aliasing →](./aliasing.md)
