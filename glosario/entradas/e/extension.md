# Extensión

[↑ Glosario](../../README.md) · [← Expresión de licencia](./expresion-de-licencia.md) · [Extracción →](./extraccion.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 23](../../../classes/part-23-runtimes-y-plataformas-modernas/README.md)

## Definición

Paquete que instala habilidades, ganchos, subagentes o herramientas y se ejecuta con la autoridad del agente.

Definición de trabajo de [SE-P47-C006 — Skills, plugins, hooks y entornos aislados](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c006-skills-plugins-hooks-y-entornos-aislados/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P23-C007 — Hardware seguro: TEE y atestación](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c007-hardware-seguro-tee-y-atestacion/README.md): Operación que acumula una medición nueva en un registro sin poder reescribir las anteriores.

## Por qué importa

En [SE-P47-C006 — Skills, plugins, hooks y entornos aislados](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c006-skills-plugins-hooks-y-entornos-aislados/README.md), el tema «Extensiones de terceros» importa porque empaquetan código y texto que se ejecutan con tu autoridad.

## Cómo funciona

Según [SE-P47-C006 — Skills, plugins, hooks y entornos aislados](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c006-skills-plugins-hooks-y-entornos-aislados/README.md):

Una extensión (en algunos ecosistemas, un *plugin*) empaqueta habilidades, ganchos, subagentes y a veces servidores de herramientas para instalarlos juntos. Spec Kit, por ejemplo, tiene extensiones, presets y catálogos de la comunidad, y advierte que los listados de los catálogos no son auditorías ni avales y que hay que revisar el código antes de instalarlo o ejecutarlo. La advertencia resume el riesgo: una extensión no es un documento sino código que se ejecuta con los permisos del agente, y los ganchos que instala corren antes y después de cada acción. Un procedimiento mínimo es leer el contenido, fijar una versión, registrar de dónde viene y quién la aprobó, y no instalar desde un catálogo por el hecho de estar en él.

## Ejemplo

Ejemplo de [SE-P23-C007 — Hardware seguro: TEE y atestación](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c007-hardware-seguro-tee-y-atestacion/README.md) (sección «Ejemplo mínimo»):

La operación de extensión y la cita con desafío en pocas líneas:

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Una extensión instalada hace algo inesperado** — causa: no se revisó su contenido. Corrección: leer, fijar versión y registrar procedencia antes de instalar. ([SE-P47-C006](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c006-skills-plugins-hooks-y-entornos-aislados/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Spec Kit, por ejemplo, tiene extensiones, presets y catálogos de la comunidad, y advierte que los listados de los catálogos no son auditorías ni avales y que hay que revisar el código antes de instalarlo o ejecutarlo. ([SE-P47-C006](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c006-skills-plugins-hooks-y-entornos-aislados/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P23-C001](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c001-webassembly-y-wasi/README.md), [SE-P23-C006](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c006-contenedores-microvm-y-sandboxes/README.md), [SE-P38-C005](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c005-criptografia-aplicada-y-gestion-de-claves/README.md), [SE-P39-C004](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c004-sbom-procedencia-y-atestaciones/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Agente](../a/agente.md), [Gancho](../g/gancho.md), [Habilidad](../h/habilidad.md), [Herramientas](../h/herramientas.md), [Confinamiento de rutas](../c/confinamiento-de-rutas.md), [Entorno aislado](./entorno-aislado.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P23-C007 — Hardware seguro: TEE y atestación](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c007-hardware-seguro-tee-y-atestacion/README.md) — [Parte 23](../../../classes/part-23-runtimes-y-plataformas-modernas/README.md), Runtimes y plataformas modernas.
- [SE-P47-C006 — Skills, plugins, hooks y entornos aislados](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c006-skills-plugins-hooks-y-entornos-aislados/README.md) — [Parte 47](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/README.md), SPEC, agentes y ciclo de vida agentic.

**También se usa en** (62 clases más lo mencionan; las que más):

[SE-P09-C007](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c007-plugins-extensiones-y-puntos-de-integracion/README.md), [SE-P28-C002](../../../classes/part-28-estilos-arquitectonicos/se-p28-c002-microkernel-y-arquitecturas-de-plugins/README.md), [SE-P38-C008](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/README.md), [SE-P12-C004](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c004-casos-de-uso-historias-y-job-stories/README.md), [SE-P20-C008](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c008-archivos-streaming-y-cargas-extensas/README.md), [SE-P28-C010](../../../classes/part-28-estilos-arquitectonicos/se-p28-c010-evolucion-y-migracion-entre-estilos/README.md), [SE-P08-C001](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c001-editores-ide-y-servidores-de-lenguaje/README.md), [SE-P28-C011](../../../classes/part-28-estilos-arquitectonicos/se-p28-c011-taller-seleccionar-un-estilo-con-escenarios-de-calidad/README.md).

**Aparece en los casos de estudio:** [Uber](../../../casos/exito/uber.md), [Spotify](../../../casos/exito/spotify.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Spec Kit — repositorio](https://github.com/github/spec-kit) — extensiones y catálogos, con la advertencia de revisar el código de la comunidad; autoridad: GitHub y mantenedores.
- [Claude Code: ganchos](https://code.claude.com/docs/en/hooks) — entrada, códigos de salida, errores que no bloquean y tiempos máximos; autoridad: documentación de Anthropic.
- [Claude Code: habilidades](https://code.claude.com/docs/en/skills) — estructura de una habilidad, carga bajo demanda y presupuesto de descripciones; autoridad: documentación de Anthropic.
- [Claude Code: subagentes](https://code.claude.com/docs/en/sub-agents) — herramientas y ganchos por subagente; autoridad: documentación de Anthropic.
- [Claude Code: aislamiento (sandbox)](https://code.claude.com/docs/en/sandboxing) — aislamiento de sistema de archivos y red; autoridad: documentación de Anthropic.

---

[↑ Glosario](../../README.md) · [← Expresión de licencia](./expresion-de-licencia.md) · [Extracción →](./extraccion.md)
