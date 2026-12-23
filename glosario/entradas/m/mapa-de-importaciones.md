# Mapa de importaciones

[↑ Glosario](../../README.md) · [← Mapa de fuente](./mapa-de-fuente.md) · [Mapa y conjunto →](./mapa-y-conjunto.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Tabla que asocia nombres de módulo con las URL concretas desde las que se cargan.

Definición de trabajo de [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md).

## Por qué importa

En [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md), el tema «Nombres con hash y mapas de importaciones» importa porque deciden cuánto vuelve a descargar quien ya visitó el sitio.

## Cómo funciona

Según [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md):

Un archivo cuyo nombre incluye un resumen de su contenido (`app.3f9a1c.js`) puede almacenarse en la caché del navegador durante mucho tiempo, según la política de frescura que define el estándar de caché HTTP, y cualquier cambio produce un nombre nuevo. El problema aparece cuando un módulo importa a otro por su nombre con hash: si el importado cambia de nombre, el texto del importador cambia, y por tanto su propio hash, y así hacia arriba por el grafo. Esa **invalidación en cascada** hace que un cambio pequeño invalide a todos los que dependen de él. Un **mapa de importaciones** separa el nombre estable que usa el código (`'./utilidades.js'`) de la URL concreta con hash a la que apunta: el código de los importadores no cambia y solo cambia el mapa.

Según [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md):

La plataforma de entregas de la [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md) tiene seis pantallas: inicio, entregas, calificación, reportes, ajustes y ayuda. Su equipo decide empaquetar con una división por ruta y un fragmento compartido para lo que usan dos o más, importar las utilidades en profundidad, exigir `sideEffects` en las bibliotecas internas y publicar los archivos con el hash del contenido y un mapa de importaciones que se sirve sin caché larga. Cada cambio de una pantalla invalida solo su fragmento; el presupuesto de `SE-P19-C007` (por ejemplo, un máximo de bytes por ruta) se comprueba en la integración continua con el tamaño de cada fragmento.

## Ejemplo

Ejemplo de [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md) (sección «Ejemplo profesional»):

La plataforma de entregas de la [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md) tiene seis pantallas: inicio, entregas, calificación, reportes, ajustes y ayuda. Su equipo decide empaquetar con una división por ruta y un fragmento compartido para lo que usan dos o más, importar las utilidades en profundidad, exigir `sideEffects` en las bibliotecas internas y publicar los archivos con el hash del contenido y un mapa de importaciones que se sirve sin caché larga. Cada cambio de una pantalla invalida solo su fragmento; el presupuesto de `SE-P19-C007` (por ejemplo, un máximo de bytes por ruta) se comprueba en la integración continua con el tamaño de cada fragmento.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Un cambio mínimo invalida muchos archivos** — causa: hash en el nombre sin mapa de importaciones. Corrección: mapa de importaciones o agrupar lo que cambia junto. ([SE-P19-C012](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Un **mapa de importaciones** separa el nombre estable que usa el código (`'./utilidades.js'`) de la URL concreta con hash a la que apunta: el código de los importadores no cambia y solo cambia el mapa. ([SE-P19-C012](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C002](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c002-javascript-dom-y-eventos-del-navegador/README.md), [SE-P19-C007](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c007-rendimiento-web-y-presupuestos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Módulo](./modulo.md), [Archivo barril](../a/archivo-barril.md), [Archivo de bloqueo](../a/archivo-de-bloqueo.md), [División de código](../d/division-de-codigo.md), [Efecto secundario](../e/efecto-secundario.md), [Eliminación de código no usado](../e/eliminacion-de-codigo-no-usado.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md) — [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md), Web, frontend y aplicaciones progresivas.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [MDN: `<script type="importmap">`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script/type/importmap) — mapas de importaciones; autoridad: Mozilla Developer Network.
- [MDN: Módulos de JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules) — importaciones y exportaciones de módulos ES; autoridad: Mozilla Developer Network.
- [ECMAScript Language Specification](https://tc39.es/ecma262/) — gramática y semántica de los módulos; autoridad: TC39.
- [Webpack: Tree Shaking](https://webpack.js.org/guides/tree-shaking/) — eliminación de código no usado y la marca `sideEffects`; autoridad: documentación del proyecto Webpack.
- [Rollup: Introducción](https://rollupjs.org/introduction/) — empaquetado de módulos ES; autoridad: documentación del proyecto Rollup.

---

[↑ Glosario](../../README.md) · [← Mapa de fuente](./mapa-de-fuente.md) · [Mapa y conjunto →](./mapa-y-conjunto.md)
