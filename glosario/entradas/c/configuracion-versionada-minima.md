# Configuración versionada mínima

[↑ Glosario](../../README.md) · [← Configuración por capas](./configuracion-por-capas.md) · [Configuración y precedencia →](./configuracion-y-precedencia.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 08](../../../classes/part-08-entornos-herramientas-y-depuracion/README.md)

## Definición

La **configuración versionada mínima** es, en el proyecto de [SE-P08-C012](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c012-proyecto-entorno-de-desarrollo-autocontenido/README.md), el conjunto más pequeño de archivos de entorno que se guardan en el control de versiones para que otra persona reconstruya el entorno de trabajo: el **manifest** (qué dependencias y qué versión del lenguaje), el **lock** cuando aplica (las versiones exactas resueltas), la definición del **contenedor** y la **configuración compartible del editor**. «Mínima» es parte de la definición: lo que no es necesario para reconstruir no se versiona.

## Por qué importa

Un entorno que solo existe en la máquina de quien lo montó no se puede reproducir: el siguiente que investigue un fallo pierde tiempo averiguando qué versión, qué extensión o qué variable se usó. Versionar demasiado produce el problema contrario: tokens, rutas locales y preferencias personales terminan en el repositorio. La decisión que cambia es dónde pasa la frontera: lo que define el entorno entra; lo que describe a la persona o a la máquina, no. Con eso el diagnóstico de [SE-P08-C012](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c012-proyecto-entorno-de-desarrollo-autocontenido/README.md) (síntoma, entorno, reproducción, hipótesis, causa, corrección, regresión) puede repetirse.

## Cómo funciona

Cada archivo versionado cubre una causa distinta de irreproducibilidad:

- **Manifest:** declara lo que el proyecto necesita (dependencias y rangos, versión del lenguaje).
- **Lock** (si el ecosistema lo ofrece): fija las versiones exactas resueltas, de modo que dos instalaciones obtengan lo mismo.
- **Contenedor:** fija el sistema base y las herramientas, para que no dependan del equipo.
- **Configuración del editor** compartible (formateo, extensiones recomendadas): reduce diferencias triviales entre personas.

Se **excluyen** tokens, rutas locales y preferencias que no son necesarias. Hay además una regla de independencia: un default del editor ayuda, pero debe existir una **ruta de línea de comandos independiente del IDE**; quien use otro editor, o el servidor de integración, debe poder levantar el mismo entorno con un comando. [SE-P08-C012](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c012-proyecto-entorno-de-desarrollo-autocontenido/README.md) añade dos comprobaciones concretas: el entorno debe reconstruirse en otra máquina con un comando probado **desde cero**, y los hashes no deben cambiar entre construcciones por detalles como marcas de tiempo (se fija el archivo instalado en lugar de reconstruirlo).

## Ejemplo

En el entorno reproducible de diagnóstico de [SE-P08-C012](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c012-proyecto-entorno-de-desarrollo-autocontenido/README.md), el repositorio contiene un manifest, un lock, la definición del contenedor y un archivo con ajustes comunes del editor, y un script que lo levanta todo:

```bash
./bootstrap.sh      # crea el entorno desde cero y ejecuta la prueba de humo
```

Se descubre que «el entorno no se reconstruye en otra máquina» por pasos manuales no documentados; la corrección es un único comando probado desde cero. Un archivo `.env` con un token queda fuera del repositorio y se reemplaza por un `.env.example` sin valores.

## Errores y confusiones comunes

- **Versionar secretos.** Un token en el repositorio es una filtración; se guarda un ejemplo sin valores.
- **Versionar todo el directorio del editor.** Mezcla preferencias personales con configuración necesaria.
- **Depender del IDE.** Si el entorno solo se levanta desde un editor concreto, el servidor de integración y otras personas no lo reproducen.
- **Manifest sin lock.** Dos instalaciones en fechas distintas pueden resolver versiones diferentes.

## Límites y cuándo no aplica

El entorno reduce la variabilidad conocida, no congela hardware, red ni servicios externos ([SE-P08-C012](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c012-proyecto-entorno-de-desarrollo-autocontenido/README.md)). Un lock no es aplicable en todos los ecosistemas ni en todas las bibliotecas (una biblioteca publicada suele declarar rangos, no versiones exactas). Para un script de una sola vez, la sobrecarga de versionar entorno no se justifica. Y esta práctica no sustituye la reproducción del propio defecto.

## Relación con otros conceptos

- **Prerrequisito:** ninguno declarado en las clases.
- **Ver también:** [Bloqueo](../b/bloqueo.md), [Contenedor](./contenedor.md), [Contrato de bootstrap](./contrato-de-bootstrap.md), [Criterio de aceptación](./criterio-de-aceptacion.md), [Diagnóstico incorporado](../d/diagnostico-incorporado.md), [Limpieza y recuperación](../l/limpieza-y-recuperacion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P08-C012 — Proyecto: entorno de desarrollo autocontenido](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c012-proyecto-entorno-de-desarrollo-autocontenido/README.md) — [Parte 08](../../../classes/part-08-entornos-herramientas-y-depuracion/README.md), Entornos, herramientas y depuración.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Language Server Protocol 3.18](https://microsoft.github.io/language-server-protocol/specifications/lsp/3.18/specification/) — Mensajes, capacidades y sincronización entre editor y servidor; autoridad: Microsoft.
- [Debug Adapter Protocol](https://microsoft.github.io/debug-adapter-protocol/) — Breakpoints, frames, variables y negociación de capacidades; autoridad: Microsoft.
- [Python Debugging and Profiling](https://docs.python.org/3/library/debug.html) — Pdb, cprofile, timeit, tracemalloc y límites instrumentales; autoridad: Python Software Foundation.
- [Python venv](https://docs.python.org/3/library/venv.html) — Aislamiento de intérprete, scripts y entorno virtual; autoridad: Python Software Foundation.
- [Development Container Specification](https://containers.dev/implementors/spec/) — Configuración reproducible de herramientas y ciclo de vida del contenedor; autoridad: Dev Container Specification maintainers.

---

[↑ Glosario](../../README.md) · [← Configuración por capas](./configuracion-por-capas.md) · [Configuración y precedencia →](./configuracion-y-precedencia.md)
