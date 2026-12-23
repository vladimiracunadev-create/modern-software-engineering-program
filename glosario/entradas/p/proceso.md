# Proceso

[↑ Glosario](../../README.md) · [← Procedimientos de verificación](./procedimientos-de-verificacion.md) · [Proceso sin estado →](./proceso-sin-estado.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md)

## Definición

Un **proceso** es una instancia en ejecución de un programa, con espacio de direcciones propio, identificador, credenciales, descriptores o manejadores, entorno y estado planificable ([SE-P01-C007](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md), [SE-P02-C004](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md)). [SE-P21-C001](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c001-modelos-de-aplicacion-movil-y-de-escritorio/README.md) lo precisa para aplicaciones móviles y de escritorio: la unidad de ejecución que el sistema operativo crea y puede terminar; contiene la memoria de la aplicación y no equivale a una ventana. Un *programa* es la descripción en un archivo; el proceso es su ejecución.

## Por qué importa

Es la unidad de aislamiento y de administración del sistema operativo: se lanza, se mide, se limita, se señala y se termina. Entenderlo evita errores concretos, como creer que cerrar una ventana cierra la aplicación o que guardar estado solo en memoria sobrevive a que el sistema termine el proceso. También es la base de contenedores, servicios y concurrencia.

## Cómo funciona

Un archivo de programa puede originar múltiples procesos. Cada uno posee espacio de direcciones virtual, identificador, recursos y estado administrado por el sistema ([SE-P01-C007](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md)). El aislamiento limita el acceso accidental a la memoria de otro, pero no es una frontera de seguridad absoluta sin permisos y controles. Un proceso puede contener varios hilos que comparten su memoria. Termina con un código de salida que comunica el resultado al proceso padre ([SE-P02-C004](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md)).

En plataformas móviles ([SE-P21-C001](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c001-modelos-de-aplicacion-movil-y-de-escritorio/README.md)), el sistema puede terminar procesos en segundo plano para recuperar memoria sin aviso. Por eso lo que importa debe guardarse en disco al pasar a segundo plano y restaurarse en el arranque.

## Ejemplo

```python
import subprocess, sys
r = subprocess.run([sys.executable, "-c", "print('hola')"], capture_output=True, text=True)
print(r.returncode, r.stdout)   # proceso hijo con su propia memoria y su propio código de salida
```

En [SE-P21-C001](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c001-modelos-de-aplicacion-movil-y-de-escritorio/README.md), el texto de un borrador desaparece al volver a la aplicación porque el estado vivía solo en memoria y el sistema terminó el proceso.

## Errores y confusiones comunes

- **Programa igual a proceso.** Causa: se confunde archivo con ejecución; corrección: distinguir descripción e instancia ([SE-P01-C007](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md)).
- **El texto del borrador desaparece al volver a la aplicación.** Causa: el estado vivía solo en memoria; corrección: guardar en disco al pasar a segundo plano y restaurar al arrancar ([SE-P21-C001](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c001-modelos-de-aplicacion-movil-y-de-escritorio/README.md)).
- **Medir CPU como si fuera espera.** El tiempo de CPU aproxima el trabajo ejecutado por el proceso, no la espera externa ([SE-P01-C007](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md)).

## Límites y cuándo no aplica

El aislamiento entre procesos no equivale a seguridad: un proceso con los mismos permisos puede afectar a otro. Los procesos son más costosos que los hilos y su comunicación requiere mecanismos explícitos. Y en entornos con contenedores o máquinas virtuales, lo que «parece» un proceso aislado depende de la configuración del anfitrión.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P01-C005](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c005-cpu-instrucciones-registros-y-ciclos-de-ejecucion/README.md), [SE-P01-C006](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c006-memoria-caches-almacenamiento-y-jerarquias/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Sistema operativo](../s/sistema-operativo.md), [Contextos](../c/contextos.md), [Instancia](../i/instancia.md), [Recurso](../r/recurso.md), [Código de salida](../c/codigo-de-salida.md), [Concurrencia](../c/concurrencia.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P01-C007 — Procesos, hilos, interrupciones y entrada/salida](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.
- [SE-P02-C004 — Procesos, señales, servicios y tareas programadas](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md) — [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md), Sistemas operativos, terminal y automatización base.
- [SE-P21-C001 — Modelos de aplicación móvil y de escritorio](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c001-modelos-de-aplicacion-movil-y-de-escritorio/README.md) — [Parte 21](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/README.md), Software móvil, escritorio y multiplataforma.

**También se usa en** (319 clases más lo mencionan; las que más):

[SE-P33-C002](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c002-maquinas-virtuales-contenedores-y-aislamiento/README.md), [SE-P23-C006](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c006-contenedores-microvm-y-sandboxes/README.md), [SE-P28-C009](../../../classes/part-28-estilos-arquitectonicos/se-p28-c009-12-factor-y-aplicaciones-nativas-de-la-nube/README.md), [SE-P36-C005](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c005-perfiles-benchmarks-y-errores-de-medicion/README.md), [SE-P18-C007](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c007-schedulers-workers-y-trabajos-por-lotes/README.md), [SE-P51-C007](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c007-archimate-y-la-comparacion-de-notaciones/README.md), [SE-P23-C011](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c011-taller-elegir-y-aislar-un-runtime-para-una-carga-no-confiable/README.md), [SE-P02-C010](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c010-virtualizacion-wsl-y-aislamiento-local/README.md).

**Aparece en los casos de estudio:** [WhatsApp](../../../casos/exito/whatsapp.md), [Uber](../../../casos/exito/uber.md), [Mercado Libre](../../../casos/exito/mercado-libre.md), [Amazon](../../../casos/exito/amazon.md), [Airbnb](../../../casos/exito/airbnb.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [The Open Group — Process Concepts](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html) — define el contrato portable de procesos, rutas, entorno o shell que se contrasta entre sistemas.
- [Android Developers, «Application fundamentals»](https://developer.android.com/guide/components/fundamentals) — procesos, sandbox y componentes de una aplicación Android; autoridad: Google.
- [Electron, «Process Model»](https://www.electronjs.org/docs/latest/tutorial/process-model) — proceso principal y procesos de interfaz de una aplicación de escritorio; autoridad: OpenJS Foundation.
- [Microsoft Learn — Processes and Threads](https://learn.microsoft.com/windows/win32/procthread/processes-and-threads) — documenta el comportamiento de Windows o PowerShell que se compara con el contrato POSIX.
- [systemd.service](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) — define ciclo de vida, supervisión o consulta de eventos en systemd.

---

[↑ Glosario](../../README.md) · [← Procedimientos de verificación](./procedimientos-de-verificacion.md) · [Proceso sin estado →](./proceso-sin-estado.md)
