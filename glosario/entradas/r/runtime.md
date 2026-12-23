# Runtime

[↑ Glosario](../../README.md) · [← Runbook](./runbook.md) · [Runtime & Systems Engineer →](./runtime-systems-engineer.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md)

## Definición

El **runtime** (entorno de ejecución) es el conjunto de servicios que ejecutan o sostienen un programa durante su ejecución: memoria, carga de código, recolección de basura (*garbage collection*), bucle de eventos o biblioteca estándar ([SE-P09-C001](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c001-biblioteca-framework-runtime-plataforma-y-sdk/README.md)). [SE-P01-C009](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c009-runtimes-maquinas-virtuales-y-recoleccion-de-basura/README.md) lo define como los servicios que implementan la ejecución de un lenguaje y [SE-P01-C001](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c001-arquitectura-basica-de-un-computador-moderno/README.md) como los servicios que sostienen un programa durante la ejecución. No es el programa ni el sistema operativo: es la capa entre ambos.

## Por qué importa

Es una dependencia operacional distinta del paquete: dos máquinas con el mismo código pueden comportarse distinto por tener runtimes distintos. Muchas explicaciones erróneas del tipo «una línea equivale a una instrucción» o «`del` libera memoria» ignoran esta capa. Cambia qué se declara al publicar o desplegar: la versión del runtime y, si afecta, la implementación y la plataforma.

## Cómo funciona

El runtime media entre el código y la máquina. Entre otras funciones:

- **memoria y referencias:** `del` elimina una referencia; el efecto depende de las referencias restantes, del runtime y del asignador, no de una liberación física inmediata ([SE-P01-C009](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c009-runtimes-maquinas-virtuales-y-recoleccion-de-basura/README.md));
- **carga:** resuelve e importa módulos; un SDK que importa un runtime pesado para una sola función penaliza el arranque de todos sus usuarios ([SE-P09-C001](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c001-biblioteca-framework-runtime-plataforma-y-sdk/README.md));
- **ejecución:** entre la línea de código y la instrucción de máquina hay compilador y runtime, con representaciones intermedias ([SE-P01-C001](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c001-arquitectura-basica-de-un-computador-moderno/README.md)).

[SE-P09-C001](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c001-biblioteca-framework-runtime-plataforma-y-sdk/README.md) pide que las versiones compatibles incluyan implementación y plataforma cuando afectan a la interfaz binaria o al comportamiento. En la práctica, un paquete declara qué versiones del runtime soporta y se prueba en cada una.

## Ejemplo

[SE-P09-C001](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c001-biblioteca-framework-runtime-plataforma-y-sdk/README.md): `import mi_sdk` tarda 300 ms y carga más de 100 módulos porque el `__init__` importa un runtime completo aunque se use una función. Corrección: importar de forma perezosa dentro de la función o dividir en extras. Ilustración:

```python
def convertir(x):
    import pesado          # se carga solo si se usa esta función
    return pesado.convierte(x)
```

## Errores y confusiones comunes

- **`del` equivale a liberación física.** Causa: niveles confundidos; corrección: hablar de referencias y política del runtime ([SE-P01-C009](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c009-runtimes-maquinas-virtuales-y-recoleccion-de-basura/README.md)).
- **Una línea equivale a una instrucción.** Causa: se saltaron compilador y runtime; corrección: trazar representaciones intermedias ([SE-P01-C001](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c001-arquitectura-basica-de-un-computador-moderno/README.md)).
- **Un import pesado en el arranque** ([SE-P09-C001](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c001-biblioteca-framework-runtime-plataforma-y-sdk/README.md)).

## Límites y cuándo no aplica

El término se usa con matices (de lenguaje, de contenedores, de WebAssembly): conviene decir de cuál se habla. Las cifras de importación de [SE-P09-C001](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c001-biblioteca-framework-runtime-plataforma-y-sdk/README.md) son de un intérprete y un sistema concretos. Y el comportamiento del runtime puede cambiar entre versiones menores: declararlo y probar en cada una evita sorpresas.

## Relación con otros conceptos

- **Prerrequisito:** ninguno declarado en las clases.
- **Ver también:** [Servicio](../s/servicio.md), [ABI](../a/abi.md), [Arquitectura](../a/arquitectura.md), [Dispositivo](../d/dispositivo.md), [Estado](../e/estado.md), [Finalización](../f/finalizacion.md).
- **Se confunde con:** **Límite de la conclusión.** Los resultados de CPython no generalizan a otros runtimes y RSS no equivale a memoria rastreada.

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P01-C001 — Arquitectura básica de un computador moderno](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c001-arquitectura-basica-de-un-computador-moderno/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.
- [SE-P01-C009 — Runtimes, máquinas virtuales y recolección de basura](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c009-runtimes-maquinas-virtuales-y-recoleccion-de-basura/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.
- [SE-P09-C001 — Biblioteca, framework, runtime, plataforma y SDK](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c001-biblioteca-framework-runtime-plataforma-y-sdk/README.md) — [Parte 09](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/README.md), Bibliotecas, paquetes, SDK y automatización.

**También se usa en** (77 clases más lo mencionan; las que más):

[SE-P08-C006](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c006-gestores-de-versiones-de-runtimes/README.md), [SE-P08-C002](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c002-depuradores-breakpoints-y-observacion-de-estado/README.md), [SE-P08-C007](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c007-entornos-virtuales-y-aislamiento-de-dependencias/README.md), [SE-P23-C001](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c001-webassembly-y-wasi/README.md), [SE-P23-C011](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c011-taller-elegir-y-aislar-un-runtime-para-una-carga-no-confiable/README.md), [SE-P43-C006](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c006-migraciones-de-runtime-lenguaje-y-framework/README.md), [SE-P08-C005](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c005-repl-notebooks-y-desarrollo-exploratorio/README.md), [SE-P08-C012](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c012-proyecto-entorno-de-desarrollo-autocontenido/README.md).

**Aparece en los casos de estudio:** [Instagram](../../../casos/exito/instagram.md), [Cloudflare](../../../casos/exito/cloudflare.md), [Caída global de Meta](../../../casos/fallo/meta-2021.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html) — Api pública, versiones, prereleases y compatibilidad declarada; autoridad: Semantic Versioning project.
- [Python Packaging User Guide: Specifications](https://packaging.python.org/en/latest/specifications/) — Metadata, nombres, versiones, dependencias y artefactos de distribución; autoridad: Python Packaging Authority.
- [pylock.toml Specification](https://packaging.python.org/en/latest/specifications/pylock-toml/) — Lock files para instalaciones reproducibles y selección por entorno; autoridad: Python Packaging Authority.
- [Python Standard Library](https://docs.python.org/3/library/index.html) — Argparse, importlib.metadata, subprocess y apis de automatización; autoridad: Python Software Foundation.
- [SPDX Specification 3.0](https://spdx.dev/use/specifications/) — Identificadores, sbom y procedencia legible por máquinas; autoridad: Linux Foundation.

---

[↑ Glosario](../../README.md) · [← Runbook](./runbook.md) · [Runtime & Systems Engineer →](./runtime-systems-engineer.md)
