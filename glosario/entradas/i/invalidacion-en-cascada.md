# Invalidación en cascada

[↑ Glosario](../../README.md) · [← Invalidación](./invalidacion.md) · [Invariante →](./invariante.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Cambio de nombre de un archivo que obliga a cambiar los de todos los que lo importan.

Definición de trabajo de [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md).

## Por qué importa

La clase donde se define, [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md), existe con este propósito: la clase existe para que dejes de tratar el empaquetado como una caja negra que «hace la página más pequeña» y lo entiendas como una transformación de un grafo de módulos con tres decisiones que puedes tomar y medir: qué código entra en cada archivo, cómo se nombran esos archivos y cuánto de lo que ya descargó una persona vuelve a descargar con cada lanzamiento.

## Cómo funciona

Según [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md):

Un archivo cuyo nombre incluye un resumen de su contenido (`app.3f9a1c.js`) puede almacenarse en la caché del navegador durante mucho tiempo, según la política de frescura que define el estándar de caché HTTP, y cualquier cambio produce un nombre nuevo. El problema aparece cuando un módulo importa a otro por su nombre con hash: si el importado cambia de nombre, el texto del importador cambia, y por tanto su propio hash, y así hacia arriba por el grafo. Esa **invalidación en cascada** hace que un cambio pequeño invalide a todos los que dependen de él. Un **mapa de importaciones** separa el nombre estable que usa el código (`'./utilidades.js'`) de la URL concreta con hash a la que apunta: el código de los importadores no cambia y solo cambia el mapa.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md):

La plataforma de entregas de la [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md) tiene seis pantallas: inicio, entregas, calificación, reportes, ajustes y ayuda. Su equipo decide empaquetar con una división por ruta y un fragmento compartido para lo que usan dos o más, importar las utilidades en profundidad, exigir `sideEffects` en las bibliotecas internas y publicar los archivos con el hash del contenido y un mapa de importaciones que se sirve sin caché larga.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md)) son:

- **Un `import` pequeño trae cientos de KB** — causa: biblioteca CommonJS o barril sin marca de efectos. Corrección: importar en profundidad o usar la versión ES marcada.
- **Un cambio mínimo invalida muchos archivos** — causa: hash en el nombre sin mapa de importaciones. Corrección: mapa de importaciones o agrupar lo que cambia junto.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Esa **invalidación en cascada** hace que un cambio pequeño invalide a todos los que dependen de él. ([SE-P19-C012](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C002](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c002-javascript-dom-y-eventos-del-navegador/README.md), [SE-P19-C007](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c007-rendimiento-web-y-presupuestos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Archivo barril](../a/archivo-barril.md), [Archivo de bloqueo](../a/archivo-de-bloqueo.md), [División de código](../d/division-de-codigo.md), [Efecto secundario](../e/efecto-secundario.md), [Eliminación de código no usado](../e/eliminacion-de-codigo-no-usado.md), [Fragmento](../f/fragmento.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md) — [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md), Web, frontend y aplicaciones progresivas.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [MDN: Módulos de JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules) — importaciones y exportaciones de módulos ES; autoridad: Mozilla Developer Network.
- [ECMAScript Language Specification](https://tc39.es/ecma262/) — gramática y semántica de los módulos; autoridad: TC39.
- [Webpack: Tree Shaking](https://webpack.js.org/guides/tree-shaking/) — eliminación de código no usado y la marca `sideEffects`; autoridad: documentación del proyecto Webpack.
- [Rollup: Introducción](https://rollupjs.org/introduction/) — empaquetado de módulos ES; autoridad: documentación del proyecto Rollup.
- [esbuild: API](https://esbuild.github.io/api/) — opciones de empaquetado, división de código y mapas de fuente; autoridad: documentación del proyecto esbuild.

---

[↑ Glosario](../../README.md) · [← Invalidación](./invalidacion.md) · [Invariante →](./invariante.md)
