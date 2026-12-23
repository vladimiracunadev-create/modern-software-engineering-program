# División de código

[↑ Glosario](../../README.md) · [← Divide y vencerás](./divide-y-venceras.md) · [Divulgación coordinada →](./divulgacion-coordinada.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Reparto del código de una aplicación en varios archivos que se cargan cuando hacen falta.

Definición de trabajo de [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md).

## Por qué importa

En [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md), el tema «División de código» importa porque reduce la primera visita pero puede repetir módulos compartidos.

## Cómo funciona

Según [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md), en la sección «División de código»:

Un paquete único minimiza peticiones y descarga también lo que una pantalla no necesita. Dividir por ruta descarga solo lo de la ruta, pero cada paquete lleva su copia de los módulos que comparte con otras rutas. Un fragmento compartido (un archivo con lo que usan dos o más rutas) evita la repetición a cambio de una petición más y de una regla de agrupación que hay que mantener. La carga bajo demanda de una ruta (`import()` dinámico) mueve el costo a la primera navegación a esa ruta, por lo que conviene precargarla cuando se sabe que se visitará.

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
- **Ver también:** [Archivo barril](../a/archivo-barril.md), [Archivo de bloqueo](../a/archivo-de-bloqueo.md), [Efecto secundario](../e/efecto-secundario.md), [Eliminación de código no usado](../e/eliminacion-de-codigo-no-usado.md), [Fragmento](../f/fragmento.md), [Grafo de módulos](../g/grafo-de-modulos.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md) — [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md), Web, frontend y aplicaciones progresivas.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [esbuild: API](https://esbuild.github.io/api/) — opciones de empaquetado, división de código y mapas de fuente; autoridad: documentación del proyecto esbuild.
- [web.dev: Reducir las cargas de JavaScript con división de código](https://web.dev/articles/reduce-javascript-payloads-with-code-splitting) — división de código y carga bajo demanda; autoridad: documentación técnica de Google (web.dev).
- [MDN: Módulos de JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules) — importaciones y exportaciones de módulos ES; autoridad: Mozilla Developer Network.
- [ECMAScript Language Specification](https://tc39.es/ecma262/) — gramática y semántica de los módulos; autoridad: TC39.
- [Webpack: Tree Shaking](https://webpack.js.org/guides/tree-shaking/) — eliminación de código no usado y la marca `sideEffects`; autoridad: documentación del proyecto Webpack.

---

[↑ Glosario](../../README.md) · [← Divide y vencerás](./divide-y-venceras.md) · [Divulgación coordinada →](./divulgacion-coordinada.md)
