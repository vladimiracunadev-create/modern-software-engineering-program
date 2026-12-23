# Verificador

[↑ Glosario](../../README.md) · [← Verificación independiente](./verificacion-independiente.md) · [Verificador independiente →](./verificador-independiente.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 23](../../../classes/part-23-runtimes-y-plataformas-modernas/README.md)

## Definición

Análisis estático que acepta o rechaza un programa antes de ejecutarlo.

Definición de trabajo de [SE-P23-C003 — eBPF: observabilidad, red y seguridad en el kernel](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c003-ebpf-observabilidad-red-y-seguridad-en-el-kernel/README.md).

## Por qué importa

En [SE-P23-C003 — eBPF: observabilidad, red y seguridad en el kernel](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c003-ebpf-observabilidad-red-y-seguridad-en-el-kernel/README.md), el tema «Verificador» importa porque es la garantía de seguridad: se comprueba antes de ejecutar.

## Cómo funciona

Según [SE-P23-C003 — eBPF: observabilidad, red y seguridad en el kernel](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c003-ebpf-observabilidad-red-y-seguridad-en-el-kernel/README.md):

Un programa eBPF es una secuencia de instrucciones de 8 bytes (con una excepción de 16 para cargar constantes de 64 bits) para una máquina de registros: diez registros de 64 bits, `r0` para el valor de retorno, `r1` a `r5` para los argumentos, `r10` como puntero de solo lectura a una pila de 512 bytes. Se carga con la llamada de sistema `bpf` y la orden `BPF_PROG_LOAD`, que recibe el tipo de programa, las instrucciones, la licencia y un búfer donde el núcleo escribe el registro del verificador. Si el verificador acepta, el núcleo compila el programa a instrucciones nativas (compilación JIT, habilitada en el núcleo del laboratorio) y devuelve un descriptor de archivo.

Según [SE-P23-C003 — eBPF: observabilidad, red y seguridad en el kernel](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c003-ebpf-observabilidad-red-y-seguridad-en-el-kernel/README.md):

El equipo de *Avisos* necesita saber cuántas conexiones salientes hacia el servidor de correo se reintentan por minuto, sin tocar el servicio. Un ingeniero de plataforma propone un programa eBPF enganchado al punto donde el núcleo inicia una conexión TCP. El equipo de seguridad pide tres condiciones antes de aprobarlo: que solo cargue programas una cuenta de servicio con capacidades mínimas, que cada programa cargado quede registrado con su huella y su autor, y que el programa solo cuente (sin leer el contenido de los paquetes, que contienen datos de estudiantes). El programa se escribe en C, se compila a bytecode, se prueba primero con el servicio de pruebas del núcleo y luego se despliega en un nodo de preproducción.

## Ejemplo

Ejemplo de [SE-P23-C003 — eBPF: observabilidad, red y seguridad en el kernel](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c003-ebpf-observabilidad-red-y-seguridad-en-el-kernel/README.md) (sección «Ejemplo mínimo»):

Las dos instrucciones ocupan 16 bytes. El verificador procesó 2 instrucciones y el núcleo, al ejecutarlo con `BPF_PROG_TEST_RUN`, devolvió 42.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Primera: los bucles sí existen en eBPF moderno, pero solo los que el verificador logra demostrar acotados con el número de iteraciones que su análisis alcance; un bucle con un contador que el verificador no puede acotar se rechaza aunque el programador sepa que termina. ([SE-P23-C003](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c003-ebpf-observabilidad-red-y-seguridad-en-el-kernel/README.md))
- No protege de que alguien con permiso de carga observe datos sensibles, ni de errores del propio verificador (que se han encontrado y corregido como en cualquier software). ([SE-P23-C003](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c003-ebpf-observabilidad-red-y-seguridad-en-el-kernel/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P01-C007](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md), [SE-P23-C001](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c001-webassembly-y-wasi/README.md), [SE-P23-C002](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c002-webassembly-en-servidor-y-borde-component-model/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Análisis estático](../a/analisis-estatico.md), [Análisis](../a/analisis.md), [BPF_PROG_TEST_RUN](../b/bpf-prog-test-run.md), [Compilación JIT](../c/compilacion-jit.md), [EBPF](../e/ebpf.md), [Mapa](../m/mapa.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P23-C003 — eBPF: observabilidad, red y seguridad en el kernel](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c003-ebpf-observabilidad-red-y-seguridad-en-el-kernel/README.md) — [Parte 23](../../../classes/part-23-runtimes-y-plataformas-modernas/README.md), Runtimes y plataformas modernas.

**También se usa en** (54 clases más lo mencionan; las que más):

[SE-P47-C003](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c003-implementacion-analisis-y-convergencia-contra-spec/README.md), [SE-P39-C011](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c011-taller-verificar-la-procedencia-de-un-release/README.md), [SE-P51-C012](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c012-proyecto-dossier-de-arquitectura-empresarial-trazable/README.md), [SE-P40-C011](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c011-taller-endurecer-un-pipeline-vulnerable/README.md), [SE-P44-C012](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c012-proyecto-dossier-profesional-defendible/README.md), [SE-P33-C010](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c010-plataformas-internas-y-golden-paths/README.md), [SE-P37-C009](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c009-verificacion-formal-y-model-checking-tla-spark-y-alloy/README.md), [SE-P15-C007](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c007-riesgos-supuestos-issues-y-decisiones/README.md).

**Aparece en los casos de estudio:** [Spotify](../../../casos/exito/spotify.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Verificación independiente](./verificacion-independiente.md) · [Verificador independiente →](./verificador-independiente.md)
