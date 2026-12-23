# SE-P02-C010 — Virtualización, WSL y aislamiento local

[← SE-P02-C009](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c009-logs-del-sistema-y-diagnostico-de-fallos/README.md) · [↑ Parte 02](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [SE-P02-C011 →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c011-taller-preparar-y-reparar-un-entorno-reproducible/README.md)


## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para distinguir virtualización, namespaces, cgroups, WSL y contenedores por la frontera que aíslan.

**Por qué aparece aquí.** Se sitúa después de **Logs del sistema y diagnóstico de fallos** y antes de **Taller: preparar y reparar un entorno reproducible**: convierte el conocimiento anterior en una decisión observable que la clase siguiente podrá reutilizar. La continuidad se comprueba en el artefacto, no por compartir vocabulario.

**Error conceptual que debe corregir.** Tratar contenedor como máquina virtual o aislamiento como seguridad absoluta.

**Secuencia de aprendizaje.** Antes de leer la solución, el estudiante predice el resultado del caso normal y del error conceptual anterior. Luego explica un caso resuelto paso a paso, construye un contraejemplo que cambie la decisión y, sin consultar el texto, reconstruye el mecanismo y lo aplica a una entrada nueva. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación tras una demora; y [Education for Life and Work](https://nap.nationalacademies.org/resource/13398/dbasse_084153.pdf) exige devolución que explique la causa del error.

**Evidencia de aprendizaje.** Isolation-matrix.md con kernel, filesystem, red, recursos y ruptura simulada. Debe contener predicción previa, observación, explicación causal, contraejemplo, criterio de aceptación y una nota de qué dato haría cambiar la conclusión.

**Límite de la conclusión.** Un laboratorio local no equivale a una evaluación de aislamiento hostil.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [Microsoft Learn — WSL documentation](https://learn.microsoft.com/windows/wsl/) | documenta el comportamiento de Windows o PowerShell que se compara con el contrato POSIX | No demuestra por sí sola que el artefacto del estudiante sea correcto. |
| [Linux kernel — namespaces](https://man7.org/linux/man-pages/man7/namespaces.7.html) | delimita el contrato técnico que debe cumplirse al distinguir virtualización, namespaces, cgroups, WSL y contenedores por la frontera que aíslan | No demuestra por sí sola que el artefacto del estudiante sea correcto. |
| [Linux kernel — cgroup v2](https://docs.kernel.org/admin-guide/cgroup-v2.html) | delimita el contrato técnico que debe cumplirse al distinguir virtualización, namespaces, cgroups, WSL y contenedores por la frontera que aíslan | No demuestra por sí sola que el artefacto del estudiante sea correcto. |
| [Docker documentation — storage](https://docs.docker.com/engine/storage/) | delimita el contrato técnico que debe cumplirse al distinguir virtualización, namespaces, cgroups, WSL y contenedores por la frontera que aíslan | No demuestra por sí sola que el artefacto del estudiante sea correcto. |

## Antes de empezar

El kit de diagnóstico multiplataforma puede ejecutarse dentro de una máquina virtual, un contenedor o WSL. Ver “Linux” en el informe ya no basta: el kernel, el sistema de archivos, la red y los recursos pueden pertenecer a capas diferentes. Aislamiento no significa independencia absoluta ni constituye por sí solo una frontera de seguridad suficiente.

### Resultado de aprendizaje

Al terminar podrás comparar máquinas virtuales, contenedores y WSL por lo que virtualizan, comparten y traducen, y predecir consecuencias sobre rutas, procesos, red y rendimiento.

## Prerrequisitos

`SE-P02-C001` a `SE-P02-C009`: plataforma, rutas, procesos y evidencia. La clase no requiere habilitar virtualización; puede trabajarse con un entorno ya disponible o un modelo documentado.

## Problema auténtico

El kit de diagnóstico multiplataforma informa Linux y una ruta `/mnt/c`, mientras la persona afirma usar Windows. Un archivo es lento y `localhost` no alcanza al servicio esperado. El equipo mezcla proceso, kernel, anfitrión y sistemas de archivos como si fueran una sola capa.

## Objetivos observables

Podrás dibujar fronteras de VM, contenedor y WSL; identificar kernel y recursos compartidos; explicar persistencia y montajes; probar una consecuencia de cruzar capas; y limitar afirmaciones de aislamiento.

## Temas y por qué importan

| Tema | Mecanismo | Decisión habilitada |
| --- | --- | --- |
| VM | virtualiza hardware para un kernel invitado | reproducir otro sistema con frontera fuerte distinta |
| Contenedor | aísla procesos sobre kernel compartido | empaquetar espacio de usuario con menor costo |
| WSL | integra entorno Linux administrado con Windows | ubicar rutas, red y herramientas por capa |
| Persistencia | separa instancia de volúmenes/montajes | evitar pérdida y cruces inseguros |
## Mapa conceptual

![Diagrama de flujo con 7 pasos. Recorrido: «Aplicación» y «Montajes y red»; luego «Espacio de usuario» y «Recursos externos o del anfitrión»; luego «Kernel usado»; luego «Hipervisor o VM administrada»; luego «Hardware anfitrión».](../../../site/assets/figures/mermaid-a198e390db.svg)

La aplicación puede ver un sistema distinto del anfitrión. Montajes y red cruzan fronteras; deben modelarse aparte de la etiqueta del proceso.

## Conceptos y decisiones

### Virtualizar es presentar una interfaz lógica respaldada por otra capa

Un hipervisor presenta CPU, memoria y dispositivos virtuales a un sistema invitado. El invitado ejecuta su propio kernel y gestiona sus procesos. El anfitrión conserva recursos físicos y una capa de control. Esto ofrece una frontera distinta a ejecutar otro proceso directamente, pero configuración, integraciones y vulnerabilidades todavía importan.

Una VM completa consume más recursos que un proceso aislado y puede reproducir un sistema diferente con mayor fidelidad. Una instantánea captura cierto estado de discos/memoria según la herramienta; no sustituye backup ni garantiza consistencia de aplicaciones.

### Los contenedores aíslan procesos compartiendo kernel

En el modelo común de Linux, namespaces ofrecen vistas separadas de procesos, red, montajes y otras identidades; cgroups contabilizan y limitan recursos. La imagen aporta espacio de usuario, no otro kernel. Por eso una imagen Linux no ejecuta directamente sobre cualquier kernel sin una capa intermedia.

![Diagrama de flujo con 8 pasos. Recorrido: «Aplicación», «Aplicación aislada» y «Proceso Linux»; luego «Kernel invitado», «Kernel compartido» y «Kernel Linux administrado»; luego «Integración con Windows»; luego «Hipervisor/anfitrión».](../../../site/assets/figures/mermaid-7df891cb72.svg)

El diagrama compara fronteras, no calidad. La implementación concreta puede añadir sandboxing, VM ligera o políticas adicionales.

### Una imagen es plantilla; un contenedor es instancia

La imagen agrupa capas inmutables de referencia y metadatos. Al ejecutar se agrega estado escribible y montajes. Guardar datos importantes solo en la capa efímera los ata al ciclo de vida de esa instancia. Los volúmenes y bind mounts cruzan la frontera y necesitan permisos, backup y ruta explícita.

Fijar una etiqueta como `latest` no fija identidad. Para reproducibilidad se registra digest o versión y el archivo de construcción. Aun así, servicios externos y arquitectura pueden variar.

### WSL integra dos mundos con costos y semánticas visibles

WSL permite ejecutar entornos Linux en Windows; WSL 2 usa un kernel Linux dentro de una máquina virtual administrada e integra archivos, red y lanzamiento entre sistemas. Una ruta de Windows montada en Linux atraviesa una frontera distinta a un archivo dentro del sistema de archivos Linux de WSL.

La [documentación de WSL](https://learn.microsoft.com/windows/wsl/) recomienda considerar dónde se almacenan los archivos según las herramientas usadas. Rendimiento, permisos, sensibilidad a mayúsculas y observación de cambios pueden diferir al cruzar la frontera.

### Red, tiempo y recursos deben mapearse por capa

`localhost` nombra la pila de red del contexto actual; según modo de red y versión puede requerir publicación o traducción. CPU y memoria visibles pueden ser límites, no capacidad física completa. El reloj suele provenir del anfitrión con mecanismos de sincronización, pero suspensiones y snapshots complican intervalos.

El kit de diagnóstico multiplataforma informa límites observables y evita equipararlos al hardware total.

### Aislamiento no elimina confianza ni persistencia

Montar el socket del motor, ejecutar privilegiado o compartir directorios sensibles perfora fronteras. Una imagen puede contener software malicioso; un contenedor no lo vuelve inocuo. Se usa mínimo privilegio, orígenes verificados, capacidades limitadas y datos ficticios en el laboratorio.

### WSL2 por capas: qué se observa en cada una

WSL2 es el caso real más útil para estudiar capas de aislamiento, porque mezcla dos sistemas en un mismo equipo. Desde dentro del Ubuntu 24.04 de la prueba se pueden obtener datos de cada capa (Figura 1): el usuario es `uid 1000`; el proceso 1 es `systemd`
(`ps -p 1 -o comm=`); `systemd-detect-virt` informa `wsl`; el kernel es `6.18.58.1-microsoft-standard-WSL2`, una versión que Microsoft mantiene; la máquina virtual en sí no se ve desde dentro, se *infiere* por esas señales; y debajo está Windows 11, cuyos archivos
aparecen en `/mnt/c` a través de 9p. La raíz de Linux es `ext4`. Cada frontera añade costo y cambia la semántica (las mediciones de `SE-P02-C002` y `SE-P02-C003` lo cuantifican).

![Figura 1. Pila de capas de WSL2 con la evidencia observable de cada una: usuario, systemd, kernel, máquina virtual y Windows](../../../content/part-02/figures/se-p02-c010-capas-de-wsl2.svg)

**Cómo leer la figura.** La pila va de la capa que ve el usuario (arriba) a la que ejecuta todo (abajo); a la derecha está el dato que permite afirmarla. La máquina virtual es la única capa sin evidencia directa. **Dónde deja de valer:** es una instancia concreta (versión de WSL, kernel
y distribución). WSL1, por ejemplo, tradujo llamadas del sistema sin un kernel de Linux propio, y las versiones futuras cambiarán detalles. La enseñanza es el método: pedir a cada capa un dato y marcar lo inferido.

### Espacios de nombres: aislar sin una máquina virtual

Un contenedor no es una máquina virtual: es un proceso al que el kernel le muestra una *vista restringida* mediante espacios de nombres y le limita los recursos con cgroups. Un proceso de Linux pertenece a diez espacios de nombres (`ls /proc/self/ns`: `cgroup`, `ipc`, `mnt`, `net`, `pid`,
`pid_for_children`, `time`, `time_for_children`, `user`, `uts`). Con `unshare --user --map-root-user --pid --fork --mount-proc bash` se puede crear, *sin privilegios*, un espacio de usuario y otro de PIDs. Dentro, el shell tuvo `PID 1` y `uid 0` y `ps` mostró tres procesos; fuera, el mismo usuario seguía siendo `uid 1000`
y veía su sistema. El «root» de adentro es un *mapeo* del usuario 1000: no tiene autoridad sobre el equipo. El sistema de archivos de `/sys/fs/cgroup` era `cgroup2fs`, la versión 2 de cgroups, que controla CPU, memoria y E/S.

![Figura 2. Los diez espacios de nombres de un proceso y el resultado real de unshare: dentro PID 1 y uid 0, fuera uid 1000](../../../content/part-02/figures/se-p02-c010-espacios-de-nombres.svg)

**Cómo leer la figura.** La izquierda enumera los espacios de nombres; la derecha, el contraste entre la vista de adentro y la de afuera. **Dónde deja de valer:** esto muestra el mecanismo del kernel, no un contenedor completo: faltan imágenes, red configurada, sistema de archivos propio y políticas de seguridad (perfiles `seccomp`, AppArmor). Docker Desktop estaba
instalado en este equipo, pero su motor no estaba en ejecución y no se ejecutó ningún contenedor; no se afirma nada sobre su comportamiento.

### Máquina virtual, contenedor y proceso aislado

Lo que cada mecanismo comparte determina su riesgo y su costo. Una máquina virtual tiene su propio kernel sobre hardware virtualizado: el arranque y la memoria son mayores y la frontera la media un hipervisor. Un contenedor *comparte el kernel del anfitrión*: arranca en milisegundos y consume poco, pero una falla del kernel o un escape
afecta a todos. Un proceso aislado con `unshare` es el bloque de construcción básico. «Aislamiento» no es sinónimo de «seguridad»: el anfitrión, el kernel y los volúmenes montados siguen formando parte del límite de confianza, y los datos dentro de un contenedor pueden persistir en volúmenes más allá de su vida.

![Tres pilas de capas para tres mecanismos: la máquina virtual (WSL2, Hyper-V) trae un kernel propio, mientras el contenedor (Docker, Podman) y el proceso con unshare comparten el kernel del anfitrión; cada pila indica qué aísla y qué costo o riesgo tiene.](../../../content/part-02/figures/se-p02-c010-vm-contenedor-proceso.svg)

**Cómo leer la figura.** Cada columna es una pila para un mecanismo: qué aísla (arriba), de quién es el kernel (en teal si es propio y en coral si es el del anfitrión) y qué cuesta (abajo). La caja del kernel es la clave: quién lo ejecuta. **Dónde deja de valer:** hay mecanismos intermedios (máquinas virtuales ligeras para contenedores, *sandboxes* de usuario como gVisor) que mezclan ambos modelos, y las capacidades concretas dependen de la configuración. La figura es un marco para preguntar «¿qué comparte esto con el anfitrión?».

## Definiciones de trabajo

- **[anfitrión](../../../glosario/entradas/a/anfitrion.md):** sistema que posee o administra recursos físicos;
- **[invitado](../../../glosario/entradas/i/invitado.md):** sistema operativo ejecutado sobre hardware virtualizado;
- **[contenedor](../../../glosario/entradas/c/contenedor.md):** conjunto de procesos con vistas y límites que suele compartir kernel;
- **[montaje](../../../glosario/entradas/m/montaje.md):** exposición de un sistema o ruta dentro de otro espacio de nombres;
- **[frontera](../../../glosario/entradas/f/frontera.md):** punto donde cambian autoridad, semántica, rendimiento o propiedad.

## Caso conductor: el kit de diagnóstico multiplataforma dibuja sus fronteras

El kit de diagnóstico multiplataforma detecta señales de entorno sin prometer certeza absoluta y produce un mapa:

```text
proceso: Linux
kernel: Linux bajo WSL 2 (evidencia disponible)
anfitrion: Windows (integración detectada)
ruta_objetivo: /mnt/c/... (cruza a volumen Windows)
limites: memoria visible, CPUs visibles
incertidumbre: versión/configuración del motor no accesible
```

Si el analizador local de eventos es lento sobre `/mnt/c`, el kit de diagnóstico multiplataforma compara una operación equivalente dentro del sistema Linux antes de atribuir la causa al código. Esa prueba aísla la frontera de almacenamiento; no generaliza a todas las cargas.

## Práctica guiada

1. Dibuja proceso, kernel, almacenamiento y anfitrión para ejecución nativa, VM, contenedor o WSL disponible.
2. Identifica qué recursos se comparten y cuáles se virtualizan.
3. Compara una operación pequeña a ambos lados de una frontera de archivos.
4. Detén y recrea la instancia; registra qué estado persiste.
5. Revisa montajes, publicación de puertos y privilegios antes de ejecutar.

Si no tienes virtualización disponible, trabaja con evidencia documental y manifiestos; no afirmes haber ejecutado la prueba.

## Ejemplo mínimo

Dentro de un contenedor, PID 1 no es necesariamente el PID 1 del anfitrión. La vista está aislada; el kernel subyacente puede ser el mismo. Esa pareja muestra aislamiento de espacio de nombres sin kernel invitado.

## Ejemplo profesional

Un repositorio se compila en WSL sobre `/mnt/c` y las operaciones de muchos archivos son lentas. Una prueba equivalente dentro del sistema de archivos Linux mejora. El equipo mueve el árbol activo y conserva interoperabilidad solo para artefactos necesarios, documentando el costo de frontera.

## Ejercicios

1. Dibuja proceso, kernel y almacenamiento para nativo, VM, contenedor y WSL 2.
2. Clasifica qué persiste al borrar una instancia en tres configuraciones.
3. Explica por qué publicar un puerto y usar `localhost` depende del contexto.

## Reto verificable

Construye un mapa de una ejecución real o documental con seis observaciones y tres incógnitas. Prueba una consecuencia de almacenamiento o red y evita extrapolarla a todo rendimiento.

## Preguntas frecuentes

### ¿Un contenedor es una VM pequeña?

No en el modelo común: comparte kernel y aísla procesos; algunas plataformas añaden una VM debajo.

### ¿Una snapshot reemplaza un backup?

No. Puede depender del mismo almacenamiento y capturar estado inconsistente; recuperación debe probarse por separado.

### ¿Un contenedor es una máquina virtual pequeña?

No. Una máquina virtual ejecuta su propio kernel; un contenedor es un proceso (o grupo de procesos) del anfitrión, con una vista aislada. Esa diferencia explica que el contenedor arranque más rápido y que no pueda ejecutar un kernel distinto del anfitrión.

### ¿Una instantánea (snapshot) reemplaza a una copia de seguridad?

No. Una instantánea captura un estado dentro del mismo sistema de almacenamiento y suele depender de él: si el almacenamiento falla, se pierde todo. Una copia de seguridad es independiente, verificable y restaurable en otro lugar.

### ¿Puedo usar `/mnt/c` para el código de un proyecto en WSL2?

Funciona, pero con el costo medido en `SE-P02-C002` (cientos de veces más lento en operaciones de metadatos) y con semánticas de permisos y nombres de NTFS. Para proyectos con muchos archivos, es preferible el sistema de archivos de Linux, y se accede desde Windows por la ruta de red de WSL.
## Fallo controlado y diagnóstico

Guarda un archivo solo en la capa efímera de un entorno desechable y recrea la instancia. Registra la pérdida, añade un volumen de laboratorio y repite. Explica persistencia sin afirmar que el volumen ya tiene backup.


Una segunda práctica reproduce el aislamiento con `unshare`. En un Linux de práctica sin privilegios, ejecuta `unshare --user --map-root-user --pid --fork --mount-proc bash -c 'id -u; ps -e -o pid,comm'` y compara con `id -u` fuera. **Síntoma esperado:** dentro, `uid 0` y un `ps`
con muy pocos procesos; fuera, tu usuario normal. **Hipótesis que debes refutar:** «adentro soy administrador del equipo». **Prueba:** intenta leer `/etc/shadow` desde dentro (sigue denegado) y comprueba que el espacio de usuario solo mapea tu uid. **Corrección conceptual:** el aislamiento
cambia la *vista*, no la autoridad real. Documenta qué espacios de nombres usaste y cuáles no.
## Errores comunes y cómo corregirlos

| Síntoma | Causa conceptual | Corrección |
|---|---|---|
| “Está aislado porque está en un contenedor” | Se ignoraron kernel, montajes y privilegios compartidos | Enumerar fronteras y capacidades efectivas |
| Los datos desaparecen al recrear | Se confundió capa escribible con almacenamiento persistente | Definir volumen y probar ciclo de vida |
| `localhost` apunta al lugar inesperado | No se identificó la pila de red actual | Mapear procesos y puertos por contexto |
| Una carga en WSL es lenta | Cruza repetidamente el límite de sistemas de archivos | Medir en ambas ubicaciones y elegir según herramienta |
| Una snapshot se usa como backup | Se confundió estado operativo con copia independiente | Diseñar backup y restauración verificables |

## Entorno y archivos clave

Ejecuta el [laboratorio compartido](https://github.com/vladimiracunadev-create/modern-software-engineering-program/tree/main/labs/part-02-cross-platform-diagnostic-kit) de forma nativa y, solo si tienes WSL, VM o contenedor autorizado, repite allí; la matriz debe distinguir `ejecutado`, `diseñado` y `no disponible`.

Mapa en `work/SE-P02-C010/boundaries.md`, manifiesto o configuración inspeccionada y `experiment.md`. Si ejecutas, usa imágenes y datos ficticios autorizados.

## Seguridad, ética y accesibilidad

No habilites modo privilegiado, sockets administrativos ni montajes personales. Describe los diagramas en texto y marca explícitamente qué capas son inferidas.

## Puente hacia el trabajo con agentes

Un agente que ejecuta comandos necesita un límite, y los mecanismos de esta clase son los candidatos para construirlo: una máquina virtual o un contenedor desechable, un proceso con espacios de nombres, un usuario sin privilegios y un sistema de archivos restringido a un directorio de trabajo. La pregunta de diseño es la de la
figura 3: *¿qué comparte el entorno del agente con el anfitrión?* Si comparte el kernel (contenedor), una vulnerabilidad del kernel o una configuración permisiva (montar el directorio personal o el socket del motor de contenedores) elimina el aislamiento. Un entorno aislado también debe controlar la red (qué destinos
puede contactar) y la persistencia (qué sobrevive a la ejecución). Las partes sobre sandboxes, herramientas y seguridad agentic desarrollan estos controles y su verificación.

## Transferencia

Aplica las fronteras a un runner de CI hospedado. Señala qué controla el repositorio, el proveedor y el job, y dónde persistiría un artefacto.

## Evaluación y evidencia

Se exige mapa por capas, recursos compartidos, prueba acotada, persistencia demostrada o diseñada y límites de seguridad. Decir “está aislado” sin enumerar fronteras no aprueba.

## Criterio de cierre

Puedes dibujar las capas reales de tu ejecución, explicar recursos compartidos y demostrar al menos una consecuencia observable de cruzar una frontera, sin exagerar garantías de seguridad.

## Límites y siguiente paso

No cubrimos orquestación, hardening avanzado ni escapes. Con el modelo de plataforma completo, la próxima clase integra los mecanismos en una reparación controlada de un entorno defectuoso.

## Fuentes


- [Microsoft Learn — WSL documentation](https://learn.microsoft.com/windows/wsl/) — documenta el comportamiento de Windows o PowerShell que se compara con el contrato POSIX.
- [Linux kernel — namespaces](https://man7.org/linux/man-pages/man7/namespaces.7.html) — delimita el contrato técnico que debe cumplirse al distinguir virtualización, namespaces, cgroups, WSL y contenedores por la frontera que aíslan.
- [Linux kernel — cgroup v2](https://docs.kernel.org/admin-guide/cgroup-v2.html) — delimita el contrato técnico que debe cumplirse al distinguir virtualización, namespaces, cgroups, WSL y contenedores por la frontera que aíslan.
- [Docker documentation — storage](https://docs.docker.com/engine/storage/) — delimita el contrato técnico que debe cumplirse al distinguir virtualización, namespaces, cgroups, WSL y contenedores por la frontera que aíslan.

- [namespaces(7)](https://man7.org/linux/man-pages/man7/namespaces.7.html) y [cgroups(7)](https://man7.org/linux/man-pages/man7/cgroups.7.html): espacios de nombres y grupos de control de Linux, base de los contenedores; respaldan las figuras 2 y 3.
- [WSL: arquitectura y sistemas de archivos](https://learn.microsoft.com/windows/wsl/about) y [systemd-detect-virt](https://www.freedesktop.org/software/systemd/man/latest/systemd-detect-virt.html): descripción de WSL y de la detección de virtualización usadas en la figura 1.
## Glosario

- **[Bind mount](../../../glosario/entradas/b/bind-mount.md):** exposición de una ruta del anfitrión dentro de otro contexto.
- **[Contenedor](../../../glosario/entradas/c/contenedor.md):** conjunto de procesos aislados que normalmente comparte kernel.
- **[Hipervisor](../../../glosario/entradas/h/hipervisor.md):** capa que administra máquinas virtuales y recursos virtualizados.
- **[Imagen](../../../glosario/entradas/i/imagen.md):** plantilla de sistema de archivos y metadatos para crear instancias.
- **[Namespace](../../../glosario/entradas/n/namespace.md):** mecanismo que proporciona a procesos una vista aislada de un recurso del kernel.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Anfitrión](../../../glosario/entradas/a/anfitrion.md) · [Bind mount](../../../glosario/entradas/b/bind-mount.md) · [Contenedor](../../../glosario/entradas/c/contenedor.md) · [Frontera](../../../glosario/entradas/f/frontera.md) · [Hipervisor](../../../glosario/entradas/h/hipervisor.md) · [Imagen](../../../glosario/entradas/i/imagen.md) · [Invitado](../../../glosario/entradas/i/invitado.md) · [Montaje](../../../glosario/entradas/m/montaje.md) · [Namespace](../../../glosario/entradas/n/namespace.md) · [Persistencia](../../../glosario/entradas/p/persistencia.md) · [VM](../../../glosario/entradas/v/vm.md).

---
[← SE-P02-C009](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c009-logs-del-sistema-y-diagnostico-de-fallos/README.md) · [↑ Parte 02](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [SE-P02-C011 →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c011-taller-preparar-y-reparar-un-entorno-reproducible/README.md)
