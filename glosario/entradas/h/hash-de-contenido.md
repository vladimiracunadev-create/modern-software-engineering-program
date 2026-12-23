# Hash de contenido

[↑ Glosario](../../README.md) · [← Hash consistente](./hash-consistente.md) · [Hash por encuentro →](./hash-por-encuentro.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Resumen del contenido de un archivo que se usa en su nombre para que cambie solo si cambia el contenido.

Definición de trabajo de [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md).

## Por qué importa

La clase donde se define, [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md), existe con este propósito: la clase existe para que dejes de tratar el empaquetado como una caja negra que «hace la página más pequeña» y lo entiendas como una transformación de un grafo de módulos con tres decisiones que puedes tomar y medir: qué código entra en cada archivo, cómo se nombran esos archivos y cuánto de lo que ya descargó una persona vuelve a descargar con cada lanzamiento.

## Cómo funciona

[SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: Las definiciones son operativas para esta clase. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md):

La plataforma de entregas de la [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md) tiene seis pantallas: inicio, entregas, calificación, reportes, ajustes y ayuda. Su equipo decide empaquetar con una división por ruta y un fragmento compartido para lo que usan dos o más, importar las utilidades en profundidad, exigir `sideEffects` en las bibliotecas internas y publicar los archivos con el hash del contenido y un mapa de importaciones que se sirve sin caché larga.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md)) son:

- **Un `import` pequeño trae cientos de KB** — causa: biblioteca CommonJS o barril sin marca de efectos. Corrección: importar en profundidad o usar la versión ES marcada.
- **Un cambio mínimo invalida muchos archivos** — causa: hash en el nombre sin mapa de importaciones. Corrección: mapa de importaciones o agrupar lo que cambia junto.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md)) son: Las definiciones son operativas para esta clase. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutó un experimento con un grafo sintético de 400 módulos en Windows y en Ubuntu (WSL2) con salidas lógicas idénticas. No se midió ningún empaquetador, navegador ni aplicación real, y la latencia, el ancho de banda, los tamaños y los cambios por lanzamiento son supuestos del autor. La clase siguiente, `SE-P19-C013`, pregunta cómo se prueba una interfaz construida con esta cadena;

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

[↑ Glosario](../../README.md) · [← Hash consistente](./hash-consistente.md) · [Hash por encuentro →](./hash-por-encuentro.md)
