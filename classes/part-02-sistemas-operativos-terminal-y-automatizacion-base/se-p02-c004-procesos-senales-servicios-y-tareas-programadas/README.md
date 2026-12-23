# SE-P02-C004 — Procesos, señales, servicios y tareas programadas

[← SE-P02-C003](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c003-usuarios-grupos-permisos-y-elevacion-de-privilegios/README.md) · [↑ Parte 02](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [SE-P02-C005 →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c005-terminales-shells-y-composicion-de-comandos/README.md)


## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para modelar ciclo de vida, señales, supervisión y reinicio de procesos y servicios.

**Por qué aparece aquí.** Se sitúa después de **Usuarios, grupos, permisos y elevación de privilegios** y antes de **Terminales, shells y composición de comandos**: convierte el conocimiento anterior en una decisión observable que la clase siguiente podrá reutilizar. La continuidad se comprueba en el artefacto, no por compartir vocabulario.

**Error conceptual que debe corregir.** Tratar proceso, daemon, servicio y tarea programada como sinónimos.

**Secuencia de aprendizaje.** Antes de leer la solución, el estudiante predice el resultado del caso normal y del error conceptual anterior. Luego explica un caso resuelto paso a paso, construye un contraejemplo que cambie la decisión y, sin consultar el texto, reconstruye el mecanismo y lo aplica a una entrada nueva. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación tras una demora; y [Education for Life and Work](https://nap.nationalacademies.org/resource/13398/dbasse_084153.pdf) exige devolución que explique la causa del error.

**Evidencia de aprendizaje.** Lifecycle.md con estados, señal, código de salida, política de reinicio y fallo controlado. Debe contener predicción previa, observación, explicación causal, contraejemplo, criterio de aceptación y una nota de qué dato haría cambiar la conclusión.

**Límite de la conclusión.** Los administradores de servicios difieren y no se infiere disponibilidad distribuida.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [The Open Group — Process Concepts](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html) | define el contrato portable de procesos, rutas, entorno o shell que se contrasta entre sistemas | No demuestra por sí sola que el artefacto del estudiante sea correcto. |
| [systemd.service](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) | define ciclo de vida, supervisión o consulta de eventos en systemd | No demuestra por sí sola que el artefacto del estudiante sea correcto. |
| [Microsoft Learn — Services](https://learn.microsoft.com/windows/win32/services/services) | documenta el comportamiento de Windows o PowerShell que se compara con el contrato POSIX | No demuestra por sí sola que el artefacto del estudiante sea correcto. |

## Antes de empezar

Una aplicación instalada no está “corriendo” de forma permanente. El sistema crea procesos, asigna recursos, los planifica y finalmente recupera su estado. Cuando el analizador local de eventos queda bloqueado, el kit de diagnóstico multiplataforma debe distinguir espera legítima, consumo de CPU, dependencia externa y terminación defectuosa.

### Resultado de aprendizaje

Al terminar podrás describir el ciclo de vida de un proceso, interpretar relaciones padre-hijo, terminación y servicios, y diagnosticar sin asumir que matar un proceso corrige la causa.

## Prerrequisitos

`SE-P02-C003`, nociones de proceso e I/O de `SE-P01-C007`, y permiso para ejecutar únicamente procesos de laboratorio. No se requiere administrar servicios reales.

## Problema auténtico

El analizador local de eventos no responde y el equipo propone terminarlo. La CPU está casi inactiva, pero nadie sabe si espera entrada, un bloqueo o un servicio externo. El PID fue copiado hace minutos y podría identificar otra instancia.

## Objetivos observables

Podrás distinguir programa, proceso e hilo; interpretar estados de ejecución y espera; explicar terminación cooperativa y forzada; diseñar una política de servicio; y modelar tareas repetibles sin asumir “exactamente una vez”.

## Temas y por qué importan

| Tema | Mecanismo | Decisión habilitada |
| --- | --- | --- |
| Proceso | encapsula ejecución, identidad y recursos | identificar la instancia correcta |
| Planificación | alterna unidades listas y esperas | separar consumo de progreso |
| Terminación | comunica solicitud y resultado | cerrar sin corromper estado |
| Supervisión | inicia, reinicia y limita servicios | recuperar sin bucles infinitos |
## Mapa conceptual

![Diagrama de flujo con 8 pasos. Recorrido: «Programa» y «Supervisor»; luego «Proceso creado»; luego «Listo»; luego «Ejecutando»; luego «Esperando I/O o evento» y «Terminación cooperativa»; luego «Salida y recursos recuperados». Retornos: «Esperando I/O o evento» lleva a «Listo»; «Salida y recursos recuperados» lleva a «Supervisor».](../../../site/assets/figures/mermaid-03a378bfa1.svg)

El ciclo distingue “no usa CPU” de “no progresa”. El supervisor observa resultados y decide bajo una política; no debe reiniciar indefinidamente un fallo determinista.

## Conceptos y decisiones

### Programa y proceso pertenecen a niveles diferentes

Un programa es un artefacto con instrucciones y datos. Un proceso es una instancia en ejecución con espacio de direcciones, identificador, credenciales, descriptores o manejadores, entorno y estado planificable. Varias instancias pueden ejecutar el mismo programa sin compartir todo su estado.

El sistema carga el ejecutable y bibliotecas, prepara memoria y recursos iniciales, crea un hilo de ejecución y lo presenta al planificador. El identificador de proceso es temporal; reutilizarlo como identidad duradera es un error.

### Crear un proceso establece herencia y fronteras

En modelos POSIX, `fork` y `exec` explican conceptualmente la separación entre crear y reemplazar una imagen de proceso, aunque lenguajes de alto nivel ofrezcan una sola API. Windows usa su familia de creación con parámetros y objetos propios. En ambos casos se deciden argumentos, entorno, directorio, flujos estándar y manejadores heredables.

Una herencia accidental mantiene archivos o pipes abiertos y puede impedir la terminación. El kit de diagnóstico multiplataforma registra quién inició el analizador local de eventos y qué recursos relevantes permanecen abiertos, sin pretender inspeccionar memoria privada.

### El planificador distribuye tiempo, no promete orden

Los hilos listos compiten por procesadores. Prioridades, afinidad, carga y políticas influyen, pero el orden observado una vez no es un contrato. Un proceso con 0 % de CPU puede estar esperando entrada; uno con uso alto puede progresar correctamente o girar en un bucle.

Muestrear CPU, memoria y espera a lo largo del tiempo aporta más que una captura. La medición altera algo el sistema y debe interpretarse junto con trabajo solicitado y duración.

### Señales, eventos y códigos de salida comunican finalización

POSIX define señales que notifican eventos; algunas pueden capturarse para limpiar, otras no. Windows ofrece eventos, mensajes, objetos sincronizables y mecanismos de control con semánticas diferentes. “Enviar SIGTERM en Windows” no es una descripción portable.

La terminación cooperativa permite dejar de aceptar trabajo, finalizar operaciones y liberar recursos. La terminación forzada reduce esa oportunidad. El código de salida comunica una categoría de resultado al proceso padre; no sustituye un diagnóstico detallado, pero forma parte del contrato.

![Diagrama de estados con 6 estados. Recorrido: «Creado»; luego «Listo»; luego «Ejecutando»; luego «Esperando» y «Terminando»; luego «Finalizado». Retornos: «Esperando» lleva a «Listo» (evento disponible); «Ejecutando» lleva a «Listo» (replanificación).](../../../site/assets/figures/mermaid-bc777584f6.svg)

Este modelo es deliberadamente conceptual: los estados y nombres reales varían. Sirve para preguntar si el analizador local de eventos progresa, espera o terminó, no para adivinar internals del kernel.

### Un servicio añade supervisión y política de ciclo de vida

Un servicio o daemon suele ejecutarse sin una sesión interactiva y es gestionado por un supervisor como Windows Service Control Manager, `systemd` u otro sistema de inicio. El supervisor define inicio, dependencias, identidad, reinicio, límites y captura de logs.

Reiniciar siempre puede crear un bucle que oculte un fallo persistente. Una política profesional distingue fallos transitorios, limita reintentos y conserva evidencia. Las páginas de [systemd.service](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) y la documentación de [Windows Services](https://learn.microsoft.com/windows/win32/services/services) describen contratos concretos.

### Un planificador temporal no garantiza exactamente una vez

Tareas programadas pueden omitirse, duplicarse o coincidir si una ejecución dura más que el intervalo. La tarea debe definir zona horaria, comportamiento tras suspensión, concurrencia y reintentos. Cuando el efecto no tolera repetición, se diseña idempotencia o deduplicación; el calendario solo decide intentos.

### Cómo termina un proceso: códigos observados

La forma en que un proceso termina deja un rastro: su *código de salida*. Desde Python, `subprocess` lo entrega como `returncode`, y los valores observados en Windows y en Linux
(WSL2) muestran lo común y lo distinto. Salir con `sys.exit(3)` produjo `3` en ambos; una excepción sin tratar produjo `1` en ambos. La diferencia aparece al *terminar desde fuera*: `terminate()` produjo `1` en Windows
(`TerminateProcess` no deja una señal), y `-15` en Linux, donde el signo negativo significa «terminado por la señal 15 (SIGTERM)»; `SIGKILL` produjo `-9`; y un proceso con un manejador de SIGTERM que limpia y sale
terminó con `0` tras imprimir «limpiando». `subprocess.run(timeout=1)` lanzó `TimeoutExpired` en ambos, el mecanismo portable para que un proceso colgado no bloquee a quien lo espera.

![Seis formas de terminar un proceso observadas desde Python. Tres dan el mismo resultado en ambos sistemas (sys.exit(3), una excepción sin tratar y el tiempo agotado de subprocess.run) y tres divergen: terminate() da 1 en Windows y -15 en Linux, SIGKILL solo existe como señal en Linux (-9) y un manejador de SIGTERM limpia y sale con 0.](../../../content/part-02/figures/se-p02-c004-codigos-de-salida.svg)

**Cómo leer la figura.** Cada fila es una forma de terminar un proceso y de ella salen dos cajas, una por plataforma; cuando coinciden se funden en una (`sys.exit(3)`, la excepción sin tratar y el tiempo agotado). Las filas de `terminate()` y de `SIGKILL` muestran que una misma acción da códigos distintos, o ninguno, según el sistema. **Dónde deja de valer:** el valor `1` en Windows es una convención de `TerminateProcess`, no una señal; los códigos mayores a 255 o negativos dependen de cómo cada sistema los empaqueta y de cómo el lenguaje los presenta. Un contrato entre un supervisor y un programa debe definir qué códigos significan qué, y probarlo en cada plataforma.

### Apagado ordenado frente a terminación forzada

Detener un proceso son dos solicitudes distintas. `SIGTERM` es una *petición* que el proceso puede interceptar con un manejador para cerrar archivos, vaciar búferes y liberar recursos; `SIGKILL` no puede
interceptarse ni ignorarse: el núcleo termina el proceso al instante y ningún código del hijo se ejecuta. El patrón estándar de un supervisor es pedir con `SIGTERM`, esperar un plazo y solo entonces forzar con `SIGKILL`. Si el
proceso hijo sale con `0` tras limpiar, se conserva la integridad; si lo matan con `SIGKILL`, quedan archivos temporales, bloqueos y conexiones sin cerrar.

![Figura 2. Dos caminos de terminación: SIGTERM con manejador que limpia y sale con 0, y SIGKILL sin posibilidad de limpiar](../../../content/part-02/figures/se-p02-c004-apagado-ordenado.svg)

**Cómo leer la figura.** El camino superior termina con limpieza y código `0`; el inferior, con código `-9` y recursos abandonados. **Dónde deja de valer:** el manejador solo se ejecuta si el proceso
no está bloqueado de una manera que impida atender la señal, y un manejador mal escrito puede colgarse y hacer que el plazo expire. En Windows, `terminate()` usa `TerminateProcess`, que
no ejecuta manejadores del proceso destino, por lo que el apagado ordenado se diseña con otros mecanismos, como eventos de consola, mensajes de cierre o un protocolo propio.

### El costo de crear procesos

Lanzar un proceso es una operación cara y varía con la plataforma. En una medición (el promedio de diez arranques de `python -c pass`), el arranque tardó unos 140 ms en Windows y unos 26 ms en
Linux (WSL2): una relación de 5,4. Un diseño que lanza un proceso por cada tarea pequeña paga ese costo cada vez. Se reutilizan procesos (agrupaciones de trabajadores), se agrupan tareas o se usan hilos
para esperar, y se mide antes de dar por buena una estrategia.

![Figura 3. Barras con una medición real: arrancar Python tarda 140 ms en Windows y 26 ms en Linux](../../../content/part-02/figures/se-p02-c004-costo-de-arrancar-procesos.svg)

**Cómo leer la figura.** Cada barra es el promedio de diez arranques; lo que se compara es la proporción, no los milisegundos. **Dónde deja de valer:** incluye el arranque del intérprete de Python, que
domina el valor; un ejecutable pequeño nativo tendrá otro costo. Las políticas de seguridad (antivirus) en Windows también influyen. Es un resultado del equipo, no una propiedad del sistema.

### Servicios y tareas programadas: supervisión sin garantías de «exactamente una vez»

Un servicio añade supervisión: una política de reinicio (por ejemplo, `Restart=on-failure` en `systemd`), un entorno controlado y registros. Eso no vuelve segura una operación: un proceso que falla por un directorio de trabajo
inexistente puede reiniciarse indefinidamente; `systemd` lo registra como un código de salida del tipo `status=200/CHDIR` («no pudo cambiar al directorio de trabajo»), y la causa es de *configuración*, no de código. Un
planificador temporal (cron, el Programador de tareas) ejecuta «al menos una vez» en la práctica: una tarea puede perder una ejecución si el equipo está apagado y puede solaparse con la anterior si tarda más que su intervalo. Por eso
las tareas programadas deben ser idempotentes, usar un bloqueo contra el solapamiento y registrar cada ejecución con un identificador.

## Definiciones de trabajo

- **[proceso](../../../glosario/entradas/p/proceso.md):** instancia de un programa con contexto y recursos administrados;
- **[hilo](../../../glosario/entradas/h/hilo.md):** flujo de ejecución planificable dentro de un proceso;
- **[espera](../../../glosario/entradas/e/espera.md):** estado en que el progreso depende de un evento o recurso;
- **[servicio](../../../glosario/entradas/s/servicio.md):** proceso gestionado por un supervisor y una política de ciclo de vida;
- **[idempotencia](../../../glosario/entradas/i/idempotencia.md):** propiedad por la que repetir una operación no multiplica su efecto previsto.

## Caso conductor: el kit de diagnóstico multiplataforma observa el analizador local de eventos bloqueado

El kit de diagnóstico multiplataforma recibe un identificador o criterio explícito y produce una línea temporal de muestras: estado observable, CPU, memoria, tiempo de inicio, proceso padre y resultado final. Primero verifica que el proceso corresponde al esperado; nombre y PID aislados no bastan.

Si el analizador local de eventos espera un archivo bloqueado, el kit de diagnóstico multiplataforma no concluye “está colgado” por CPU baja. Correlaciona la espera con logs y recursos. La acción propuesta escala: esperar con plazo, solicitar cierre cooperativo y, solo como último recurso, terminación forzada documentando posible pérdida de estado.

## Práctica guiada

1. Ejecuta un proceso corto, uno que espere entrada y uno que consuma CPU en un laboratorio controlado.
2. Observa padre, inicio, uso y salida durante varias muestras.
3. Solicita terminación cooperativa al proceso preparado para ella.
4. Compara evidencia y efectos con una terminación forzada.
5. Diseña una unidad de servicio o tarea en pseudoconfiguración: identidad, dependencias, reintentos y logs.

No termines procesos ajenos ni servicios del sistema.

## Ejemplo mínimo

Un proceso que lee desde entrada estándar muestra CPU baja. Al proporcionar la línea, continúa y termina con cero. No estaba colgado: esperaba una precondición observable.

## Ejemplo profesional

Un servicio reinicia cada segundo porque la configuración es inválida. Limitar reintentos y conservar el primer error evita saturación; corregir la configuración resuelve la causa. Aumentar prioridad o matar instancias repetidamente no lo hace.

## Ejercicios

1. Clasifica tres procesos como listos, ejecutando o esperando a partir de evidencia temporal.
2. Diseña códigos de salida para uso inválido, dependencia ausente y fallo interno.
3. Especifica una tarea diaria que evite solapamiento y tolere repetición.

## Reto verificable

Entrega una línea temporal de un proceso de laboratorio con al menos cuatro muestras, una solicitud cooperativa y el estado final. Otra persona debe distinguir espera de consumo sin ver tu código.

## Preguntas frecuentes

### ¿Un proceso con CPU alta está necesariamente fallando?

No. Puede ejecutar trabajo útil. Se compara consumo con progreso y objetivo.

### ¿Un reinicio automático siempre mejora disponibilidad?

No. Frente a fallos persistentes puede crear un bucle, perder evidencia y aumentar impacto.

### ¿Un código de salida distinto de cero siempre es un error?

No necesariamente: algunas herramientas usan códigos distintos de cero para informar un resultado válido (por ejemplo, «no se encontraron coincidencias»). El contrato de la herramienta lo
define; por eso un script lee la documentación del comando que invoca en vez de suponer que cualquier valor distinto de cero es un fallo.

### ¿Qué es un proceso zombi?

En POSIX, es un proceso que ya terminó pero cuyo padre todavía no leyó su código de salida; ocupa una entrada en la tabla de procesos sin consumir CPU. Se resuelve cuando el padre llama a `wait` (o
termina). Un servicio que lanza hijos y nunca los espera acumula zombis, un síntoma de un ciclo de vida mal diseñado.

### ¿Reiniciar automáticamente un servicio mejora la disponibilidad?

Solo si la causa del fallo es transitoria. Si la causa es permanente (configuración, dependencia ausente), el reinicio crea un bucle que consume recursos y oculta el problema; una política razonable limita los
reintentos, espera entre ellos y alerta al agotarlos.
## Fallo controlado y diagnóstico

Ejecuta un proceso que espere entrada con plazo. Primero diagnostícalo erróneamente como “colgado”; luego usa estado, flujos y progreso para refutar esa conclusión. Solicita cierre cooperativo y registra el código final.


Una segunda práctica ejercita el apagado ordenado en Linux. Escribe un proceso hijo de Python que instale un manejador de `SIGTERM` (que imprima «limpiando» y salga con 0) y duerma; lanza el hijo desde un padre con
`subprocess.Popen`, espera a que imprima «listo», envía `terminate()` y lee la salida y el código. **Síntoma esperado:** `returncode = 0` y «limpiando». Repite con `send_signal(signal.SIGKILL)`: código `-9` y sin limpieza.
Añade un plazo: si el hijo no termina en dos segundos tras `SIGTERM`, el padre usa `kill()`. **Corrección de diseño:** el supervisor documenta el plazo y el orden (pedir, esperar, forzar). Anota qué habría hecho esa
prueba en Windows (código `1`, sin manejador) y no la ejecutes con procesos que no sean tuyos.
## Errores comunes y cómo corregirlos

| Síntoma | Causa conceptual | Corrección |
|---|---|---|
| Se mata un PID copiado minutos antes | El PID se trató como identidad permanente | Revalidar ejecutable, propietario e inicio antes de actuar |
| CPU baja se interpreta como bloqueo | Se ignoró espera útil | Correlacionar estado, tiempo, E/S y progreso funcional |
| El servicio reinicia sin límite | Se sustituyó recuperación por repetición | Clasificar fallo, aplicar espera creciente y cortar el bucle |
| El hijo no recibe EOF | Conserva un extremo del pipe heredado | Controlar herencia y cerrar descriptores no usados |
| Una tarea duplica efectos | Se asumió ejecución exactamente una vez | Diseñar idempotencia, exclusión o deduplicación |

## Entorno y archivos clave

Ejecuta el [laboratorio compartido](https://github.com/vladimiracunadev-create/modern-software-engineering-program/tree/main/labs/part-02-cross-platform-diagnostic-kit) desde su adaptador nativo y registra proceso padre, código de salida y ausencia de procesos residuales; no generalices esta observación a servicios que el ejercicio no inicia.

Scripts pequeños en `work/SE-P02-C004/`, `timeline.csv`, `service-policy.md`. Solo procesos iniciados por la práctica y sin cambios en servicios del sistema.

## Seguridad, ética y accesibilidad

No enumeres ni termines procesos de otras personas. Redacta argumentos sensibles y explica estados con texto, no solo color o animación.

## Puente hacia el trabajo con agentes

Un agente que ejecuta comandos es un supervisor de procesos, y hereda todos los problemas de esta clase. Un comando colgado detiene el flujo si no tiene plazo: cada ejecución debe llevar un `timeout`, y el
harness debe distinguir terminación ordenada de forzada y registrar el código de salida (con su significado en esa plataforma). Los procesos que el agente lanza deben tener *dueño*: si el agente termina o falla, sus
hijos no deben quedar huérfanos consumiendo recursos. Además, los códigos de salida son la señal más barata para que un agente decida si continuar; pero no deben ser lo único: un comando puede salir con `0` y producir un
resultado vacío. Las partes sobre harness, herramientas y evaluación de agentes desarrollan los límites de tiempo, la cancelación y la verificación de resultados.

## Transferencia

Aplica el ciclo a un trabajador de cola. Explica qué representa reintento, reconocimiento, deduplicación y apagado cooperativo.

## Evaluación y evidencia

Se exige línea temporal, identidad revalidada, cierre cooperativo, política de servicio/tarea y límites. Una captura del administrador de tareas no demuestra la causa.

## Criterio de cierre

Puedes explicar creación, planificación, espera y terminación; distinguir proceso interactivo, servicio y tarea; y justificar una intervención gradual con evidencia del estado real.

## Límites y siguiente paso

No hacemos depuración de kernel ni análisis forense de memoria. La observabilidad disponible depende de permisos y plataforma. La próxima clase estudia la interfaz más común para coordinar procesos: terminal, shell, flujos y códigos de salida.

## Fuentes


- [The Open Group — Process Concepts](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html) — define el contrato portable de procesos, rutas, entorno o shell que se contrasta entre sistemas.
- [Microsoft Learn — Processes and Threads](https://learn.microsoft.com/windows/win32/procthread/processes-and-threads) — documenta el comportamiento de Windows o PowerShell que se compara con el contrato POSIX.
- [systemd.service](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) — define ciclo de vida, supervisión o consulta de eventos en systemd.
- [Microsoft Learn — Services](https://learn.microsoft.com/windows/win32/services/services) — documenta el comportamiento de Windows o PowerShell que se compara con el contrato POSIX.

- [signal(7)](https://man7.org/linux/man-pages/man7/signal.7.html) y [Python `signal`](https://docs.python.org/3/library/signal.html): señales de POSIX, SIGTERM frente a SIGKILL y su disponibilidad en Windows; respaldan las figuras 1 y 2.
- [Python `subprocess`](https://docs.python.org/3/library/subprocess.html): `returncode`, `terminate`, `kill` y `timeout`; usados en las mediciones.
- [systemd.exec(5)](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html): opciones de ejecución de servicios, incluido `WorkingDirectory`, y los códigos de salida de fallos de preparación como `200/CHDIR`.
## Glosario

- **[Código de salida](../../../glosario/entradas/c/codigo-de-salida.md):** valor con el que un proceso comunica una categoría de resultado.
- **[Daemon/servicio](../../../glosario/entradas/d/daemon-servicio.md):** proceso no interactivo administrado bajo una política de ciclo de vida.
- **[Hilo](../../../glosario/entradas/h/hilo.md):** flujo planificable de ejecución dentro de un proceso.
- **[PID](../../../glosario/entradas/p/pid.md):** identificador temporal asignado a un proceso.
- **[Terminación cooperativa](../../../glosario/entradas/t/terminacion-cooperativa.md):** solicitud que permite al programa cerrar ordenadamente.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Código de salida](../../../glosario/entradas/c/codigo-de-salida.md) · [Daemon/servicio](../../../glosario/entradas/d/daemon-servicio.md) · [Espera](../../../glosario/entradas/e/espera.md) · [Hilo](../../../glosario/entradas/h/hilo.md) · [Idempotencia](../../../glosario/entradas/i/idempotencia.md) · [PID](../../../glosario/entradas/p/pid.md) · [Planificación](../../../glosario/entradas/p/planificacion.md) · [Proceso](../../../glosario/entradas/p/proceso.md) · [Servicio](../../../glosario/entradas/s/servicio.md) · [Terminación](../../../glosario/entradas/t/terminacion.md) · [Terminación cooperativa](../../../glosario/entradas/t/terminacion-cooperativa.md).

---
[← SE-P02-C003](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c003-usuarios-grupos-permisos-y-elevacion-de-privilegios/README.md) · [↑ Parte 02](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [SE-P02-C005 →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c005-terminales-shells-y-composicion-de-comandos/README.md)
