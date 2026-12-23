# Archivo barril

[↑ Glosario](../../README.md) · [← ArchiMate](./archimate.md) · [Archivo de bloqueo →](./archivo-de-bloqueo.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Módulo que reexporta las exportaciones de muchos otros desde un solo punto.

Definición de trabajo de [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md).

## Por qué importa

En [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md), el tema «Efectos secundarios y archivos barril» importa porque un `import` puede traer una biblioteca entera aunque se use una función.

## Cómo funciona

Según [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md), en la sección «Archivos barril»:

Un archivo barril reexporta muchos módulos desde un solo punto (`export * from './a'; export * from './b'; …`). Facilita escribir `import { f } from 'biblioteca'`, pero obliga al análisis a resolver todo lo que reexporta; si falta la marca de efectos o el formato no es ES, todo se conserva. Importar en profundidad (`from 'biblioteca/f'`) evita depender del análisis. La decisión no es estética: en el experimento, la misma biblioteca de 300 funciones aporta 349 247 bytes por un barril sin marca y 5 336 por una importación profunda o con la marca.

## Ejemplo

Ejemplo de [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md) (sección «Preguntas frecuentes»):

No. Quita lo que puede demostrar que es seguro quitar. Un módulo sin marca de efectos, un formato CommonJS o un archivo barril sin análisis hacen que se conserve casi todo.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md)) son:

- **Un `import` pequeño trae cientos de KB** — causa: biblioteca CommonJS o barril sin marca de efectos. Corrección: importar en profundidad o usar la versión ES marcada.
- **Un cambio mínimo invalida muchos archivos** — causa: hash en el nombre sin mapa de importaciones. Corrección: mapa de importaciones o agrupar lo que cambia junto.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Un archivo barril reexporta muchos módulos desde un solo punto (`export * from './a'; export * from './b'; …`). ([SE-P19-C012](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md))
- (b) el archivo barril no tiene la marca de efectos; ([SE-P19-C012](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C002](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c002-javascript-dom-y-eventos-del-navegador/README.md), [SE-P19-C007](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c007-rendimiento-web-y-presupuestos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Módulo](../m/modulo.md), [Archivo de bloqueo](./archivo-de-bloqueo.md), [División de código](../d/division-de-codigo.md), [Efecto secundario](../e/efecto-secundario.md), [Eliminación de código no usado](../e/eliminacion-de-codigo-no-usado.md), [Fragmento](../f/fragmento.md).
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

[↑ Glosario](../../README.md) · [← ArchiMate](./archimate.md) · [Archivo de bloqueo →](./archivo-de-bloqueo.md)
