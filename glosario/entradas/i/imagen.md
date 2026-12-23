# Imagen

[↑ Glosario](../../README.md) · [← Igualdad y estabilidad](./igualdad-y-estabilidad.md) · [Imagen, tag y digest →](./imagen-tag-y-digest.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md)

## Definición

Plantilla de sistema de archivos y metadatos para crear instancias.

Definición de trabajo de [SE-P02-C010 — Virtualización, WSL y aislamiento local](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c010-virtualizacion-wsl-y-aislamiento-local/README.md).

## Por qué importa

La clase donde se define, [SE-P02-C010 — Virtualización, WSL y aislamiento local](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c010-virtualizacion-wsl-y-aislamiento-local/README.md), existe con este propósito: la clase existe para distinguir virtualización, namespaces, cgroups, WSL y contenedores por la frontera que aíslan.

## Cómo funciona

Según [SE-P02-C010 — Virtualización, WSL y aislamiento local](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c010-virtualizacion-wsl-y-aislamiento-local/README.md):

En el modelo común de Linux, namespaces ofrecen vistas separadas de procesos, red, montajes y otras identidades; cgroups contabilizan y limitan recursos. La imagen aporta espacio de usuario, no otro kernel. Por eso una imagen Linux no ejecuta directamente sobre cualquier kernel sin una capa intermedia.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P02-C010 — Virtualización, WSL y aislamiento local](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c010-virtualizacion-wsl-y-aislamiento-local/README.md):

Un repositorio se compila en WSL sobre `/mnt/c` y las operaciones de muchos archivos son lentas. Una prueba equivalente dentro del sistema de archivos Linux mejora. El equipo mueve el árbol activo y conserva interoperabilidad solo para artefactos necesarios, documentando el costo de frontera.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P02-C010 — Virtualización, WSL y aislamiento local](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c010-virtualizacion-wsl-y-aislamiento-local/README.md)) son:

- **“Está aislado porque está en un contenedor”** — causa: se ignoraron kernel, montajes y privilegios compartidos. Corrección: enumerar fronteras y capacidades efectivas.
- **Los datos desaparecen al recrear** — causa: se confundió capa escribible con almacenamiento persistente. Corrección: definir volumen y probar ciclo de vida.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- La imagen aporta espacio de usuario, no otro kernel. ([SE-P02-C010](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c010-virtualizacion-wsl-y-aislamiento-local/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P02-C001](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c001-windows-linux-macos-y-sus-modelos-operativos/README.md), [SE-P02-C009](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c009-logs-del-sistema-y-diagnostico-de-fallos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Instancia](./instancia.md), [Metadatos](../m/metadatos.md), [Anfitrión](../a/anfitrion.md), [Bind mount](../b/bind-mount.md), [Contenedor](../c/contenedor.md), [Frontera](../f/frontera.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P02-C010 — Virtualización, WSL y aislamiento local](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c010-virtualizacion-wsl-y-aislamiento-local/README.md) — [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md), Sistemas operativos, terminal y automatización base.

**También se usa en** (48 clases más lo mencionan; las que más):

[SE-P22-C007](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c007-actualizaciones-ota-y-recuperacion/README.md), [SE-P08-C008](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c008-dev-containers-y-entornos-desechables/README.md), [SE-P14-C008](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c008-responsive-adaptativo-y-preferencias-del-usuario/README.md), [SE-P19-C013](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c013-pruebas-de-frontend-componente-visual-y-de-extremo-a-extremo/README.md), [SE-P14-C005](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c005-accesibilidad-perceptible-operable-y-comprensible/README.md), [SE-P24-C005](../../../classes/part-24-software-especializado-y-dominios/se-p24-c005-graficos-audio-xr-y-experiencias-inmersivas/README.md), [SE-P33-C010](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c010-plataformas-internas-y-golden-paths/README.md), [SE-P39-C002](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c002-artefactos-repositorios-y-promocion/README.md).

**Aparece en los casos de estudio:** [Spotify](../../../casos/exito/spotify.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Microsoft Learn — WSL documentation](https://learn.microsoft.com/windows/wsl/) — documenta el comportamiento de Windows o PowerShell que se compara con el contrato POSIX.
- [Linux kernel — namespaces](https://man7.org/linux/man-pages/man7/namespaces.7.html) — delimita el contrato técnico que debe cumplirse al distinguir virtualización, namespaces, cgroups, WSL y contenedores por la frontera que aíslan.
- [Linux kernel — cgroup v2](https://docs.kernel.org/admin-guide/cgroup-v2.html) — delimita el contrato técnico que debe cumplirse al distinguir virtualización, namespaces, cgroups, WSL y contenedores por la frontera que aíslan.
- [Docker documentation — storage](https://docs.docker.com/engine/storage/) — delimita el contrato técnico que debe cumplirse al distinguir virtualización, namespaces, cgroups, WSL y contenedores por la frontera que aíslan.

---

[↑ Glosario](../../README.md) · [← Igualdad y estabilidad](./igualdad-y-estabilidad.md) · [Imagen, tag y digest →](./imagen-tag-y-digest.md)
