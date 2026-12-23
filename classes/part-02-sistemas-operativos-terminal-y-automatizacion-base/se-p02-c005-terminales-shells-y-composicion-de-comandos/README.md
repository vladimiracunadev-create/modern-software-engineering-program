# SE-P02-C005 — Terminales, shells y composición de comandos

[← SE-P02-C004](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md) · [↑ Parte 02](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [SE-P02-C006 →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c006-powershell-bash-y-portabilidad-de-scripts/README.md)


## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para predecir cómo el shell analiza texto, expande argumentos y conecta flujos.

**Por qué aparece aquí.** Se sitúa después de **Procesos, señales, servicios y tareas programadas** y antes de **PowerShell, Bash y portabilidad de scripts**: convierte el conocimiento anterior en una decisión observable que la clase siguiente podrá reutilizar. La continuidad se comprueba en el artefacto, no por compartir vocabulario.

**Error conceptual que debe corregir.** Pensar que una tubería pasa objetos en todos los shells o que citar es decorativo.

**Secuencia de aprendizaje.** Antes de leer la solución, el estudiante predice el resultado del caso normal y del error conceptual anterior. Luego explica un caso resuelto paso a paso, construye un contraejemplo que cambie la decisión y, sin consultar el texto, reconstruye el mecanismo y lo aplica a una entrada nueva. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación tras una demora; y [Education for Life and Work](https://nap.nationalacademies.org/resource/13398/dbasse_084153.pdf) exige devolución que explique la causa del error.

**Evidencia de aprendizaje.** Shell-trace.md con tokens, stdin/stdout/stderr, quoting y resultado en dos shells. Debe contener predicción previa, observación, explicación causal, contraejemplo, criterio de aceptación y una nota de qué dato haría cambiar la conclusión.

**Límite de la conclusión.** La portabilidad exige declarar shell y versión.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [GNU Bash Reference Manual 5.3](https://www.gnu.org/software/bash/manual/) | documenta parsing, expansión, quoting, pipelines y estado de salida en Bash | No demuestra por sí sola que el artefacto del estudiante sea correcto. |
| [Microsoft Learn — PowerShell documentation](https://learn.microsoft.com/powershell/) | documenta el comportamiento de Windows o PowerShell que se compara con el contrato POSIX | No demuestra por sí sola que el artefacto del estudiante sea correcto. |
| [The Open Group — Shell Command Language](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html) | define el contrato portable de procesos, rutas, entorno o shell que se contrasta entre sistemas | No demuestra por sí sola que el artefacto del estudiante sea correcto. |

## Antes de empezar

Hasta ahora usamos comandos como instrumentos de observación. Pero una línea de terminal contiene varias capas: la terminal transporta interacción; el shell analiza sintaxis, expande valores y conecta procesos; cada programa interpreta sus propios argumentos. Confundirlas produce errores de comillas, tuberías y manejo de fallos.

### Resultado de aprendizaje

Al terminar podrás construir un pipeline con contratos explícitos de entrada, salida, error y estado, y explicar qué parte interpreta cada carácter.

## Prerrequisitos

`SE-P02-C004`, manejo básico de una terminal y capacidad para crear procesos de laboratorio. Recupera la diferencia entre texto, bytes y codificación de `SE-P01-C003`.

## Problema auténtico

Una automatización genera JSON, pero el archivo contiene mensajes de progreso y el pipeline informa éxito aunque la primera etapa falló. La consola “se veía bien”; sus canales y estados no tenían contrato.

## Objetivos observables

Podrás distinguir terminal, shell y programa; seguir análisis y expansión de argumentos; separar stdin/stdout/stderr; conservar fallos en pipelines; y diseñar una CLI componible con códigos documentados.

## Temas y por qué importan

| Tema | Mecanismo | Decisión habilitada |
| --- | --- | --- |
| Análisis del shell | convierte texto en invocaciones y redirecciones | proteger argumentos y evitar reevaluación |
| Flujos estándar | separan datos y diagnóstico | componer sin contaminar resultados |
| Pipeline | conecta productor y consumidor | procesar en streaming y propagar fallos |
| Código de salida | resume resultado para el padre | automatizar decisiones explícitas |
## Mapa conceptual

![Diagrama de flujo con 7 pasos. Recorrido: «Persona o script»; luego «Terminal»; luego «Shell analiza y expande»; luego «Proceso A»; luego «Proceso B» y «Diagnóstico»; luego «Resultado». Retornos: «Proceso A» lleva a «Shell analiza y expande» (estado); «Proceso B» lleva a «Shell analiza y expande» (estado).](../../../site/assets/figures/mermaid-dd6a14105a.svg)

La terminal transporta interacción; el shell crea la topología; los programas interpretan argumentos. Los flujos llevan datos, mientras los estados gobiernan decisiones.

## Conceptos y decisiones

### Terminal y shell no son sinónimos

La terminal es una interfaz de entrada/salida —hoy normalmente un emulador— conectada a una sesión. El shell es un intérprete y lenguaje que lee órdenes, realiza expansiones y lanza comandos. Dentro de Windows Terminal pueden ejecutarse PowerShell, `cmd` o un shell de WSL; cambiar la ventana no cambia automáticamente la semántica del lenguaje.

Cuando el kit de diagnóstico multiplataforma documenta una orden, registra shell y versión. `>` o `$variable` no tienen una interpretación universal.

### El análisis ocurre antes de que el programa reciba argumentos

El shell separa tokens, procesa comillas, variables, comodines y redirecciones según sus reglas. El programa recibe una colección de argumentos ya construida —con diferencias de plataforma en cómo se materializa— y no ve necesariamente el texto original.

Las comillas no “viajan” siempre al programa: protegen espacios o inhiben expansiones durante el análisis. Construir una orden completa como una cadena y evaluarla de nuevo crea una segunda interpretación y aumenta errores e inyección. Las API de procesos que reciben lista de argumentos evitan esa ambigüedad.

### Entrada, salida y error son canales con propósitos distintos

Un proceso suele recibir entrada estándar y producir salida estándar y error estándar. La salida puede reservarse para datos componibles; el error, para diagnóstico humano. Redirigir o combinar canales cambia quién los consume.

![Diagrama de flujo con 6 pasos. Recorrido: «stdin: datos»; luego «Comando A»; luego «Comando B»; luego «Diagnóstico», «Resultado» y «Decisión del shell».](../../../site/assets/figures/mermaid-efb68bae79.svg)

Si un programa mezcla advertencias con JSON en stdout, rompe al siguiente consumidor. El kit de diagnóstico multiplataforma separa informe estructurado y mensajes operativos.

### Un pipeline conecta procesos pero puede ocultar el fallo inicial

La salida de un proceso alimenta la entrada del siguiente. Cada etapa puede almacenar, transformar o filtrar, y la presión de retorno limita a un productor rápido cuando el consumidor no alcanza. Leer toda la salida antes de consumir puede agotar memoria; no leer un pipe lleno puede bloquear procesos.

El estado final del pipeline depende del shell y su configuración. En Bash, `pipefail` modifica qué fallos se propagan; en PowerShell, el pipeline transporta objetos dentro del entorno PowerShell y texto al cruzar a procesos nativos. Por eso debe verificarse la semántica, no extrapolarla.

### Los códigos de salida son una interfaz pequeña pero crítica

Por convención, cero representa éxito y otros valores categorías de fallo, aunque el significado preciso pertenece al programa. Un mensaje “ERROR” no cambia por sí solo el código. Una automatización robusta comprueba el estado inmediatamente, conserva contexto y decide si reintenta, degrada o detiene.

El kit de diagnóstico multiplataforma define: `0` diagnóstico completo sin hallazgos bloqueantes; `2` uso inválido; `3` precondición ausente; `4` diagnóstico parcial; `5` fallo interno. El texto puede traducirse, pero los significados permanecen documentados.

### Composición segura requiere contratos de datos

Texto delimitado por espacios es frágil ante nombres con espacios, saltos de línea o codificaciones distintas. Para datos estructurados se elige un formato y codificación, se valida el esquema y se limita tamaño. JSON no soluciona autenticidad ni secreto; solo representa estructura.

El [Bash Reference Manual](https://www.gnu.org/software/bash/manual/) y la documentación de [PowerShell](https://learn.microsoft.com/powershell/) son fuentes de sus respectivas semánticas. POSIX cubre una base compartida de utilidades y shell, pero no convierte extensiones en portables.

### Quién interpreta los argumentos antes de que el programa los reciba

Un programa nunca ve la orden que escribiste: ve una *lista de argumentos* que el shell construyó. La expansión ocurre antes. En una prueba con Bash, `prog /tmp/p02*.txt`
(con dos archivos coincidentes) entregó dos argumentos, `['/tmp/p02a.txt', '/tmp/p02b.txt']`, mientras que `prog "/tmp/p02*.txt"` entregó uno solo y literal, `['/tmp/p02*.txt']`: las comillas
impidieron la expansión. Con una variable `x="un archivo.txt"`, `prog $x` entregó *dos* argumentos (`un` y `archivo.txt`) por la separación de palabras y `prog "$x"` entregó uno. En PowerShell 5.1, un comodín sin
coincidencias llegó *literal* a un programa nativo (`['*.nada']`), y una variable con espacio llegó como un solo argumento. El mismo texto produce listas distintas según el shell.

![Seis órdenes con su shell y la lista de argumentos que recibe el programa, dibujada como fichas: en Bash, un comodín sin comillas se expande a dos archivos y entre comillas llega literal; una variable con espacio sin comillas se divide en dos argumentos y entre comillas es uno; en PowerShell un comodín sin coincidencias llega literal.](../../../content/part-02/figures/se-p02-c005-expansion-de-argumentos.svg)

**Cómo leer la figura.** Cada fila va de la orden escrita al shell que la interpreta y a las fichas que recibe el programa; debajo de las fichas se cuenta cuántos argumentos son y por qué. Las filas 3 y 4 muestran el error más común del shell: olvidar las comillas alrededor de una variable parte un nombre en dos fichas. **Dónde deja de valer:** las reglas dependen del shell y de su configuración (`nullglob`, `noglob`), y los programas de Windows analizan su línea de comandos por su cuenta, lo que añade otra capa. Cuando un nombre puede contener espacios o comodines, hay que citar siempre y preferir pasar listas de argumentos desde un lenguaje (una lista en `subprocess`, sin shell) y no cadenas.

### Pipelines y códigos de salida

Un pipeline conecta procesos, pero su código de salida por defecto es el del *último* comando. `false | true` dio código `0` en Bash: el fallo del primero quedó oculto. Con `set -o pipefail`, el mismo
pipeline dio `1`. Un `cd /noexiste` fallido sin `set -e` dejó al script operando en el directorio anterior (la prueba imprimió `sigue en: ...`), con el riesgo de que los comandos siguientes actuaran sobre archivos que no
eran; con `set -e`, el subshell terminó con código `1`. Y `ls /noexiste` devolvió `2`: los códigos son una interfaz que cada herramienta documenta.

![Cinco situaciones de Bash con su resultado: false | true da código 0 por defecto y 1 con pipefail; un cd fallido sin set -e deja al script operando en el directorio anterior y con set -e detiene el subshell con código 1; ls de un directorio inexistente da 2.](../../../content/part-02/figures/se-p02-c005-codigo-de-un-pipeline.svg)

**Cómo leer la figura.** Cada fila va de una orden a su resultado y a su lectura. Las dos primeras filas muestran cómo `pipefail` cambia la semántica del pipeline; las dos siguientes, por qué un script debe decidir cómo tratar los fallos (en coral, el fallo ignorado que deja al script en otro directorio). **Dónde deja de valer:** `set -e` tiene excepciones documentadas (por ejemplo, dentro de condiciones y listas con `&&`), así que no es una garantía universal; los scripts críticos comprueban explícitamente los comandos que importan. `pipefail` nació en Bash y otros shells y se incorporó al estándar POSIX en su edición de 2024; en sistemas con shells más antiguos puede no existir, de modo que un script portable lo declara y lo prueba.

### Tres canales: entrada, salida y error

Cada proceso tiene tres canales: entrada estándar (0), salida estándar (1) y error estándar (2). Un comando que escribe «salida» por stdout y «error» por stderr, con ambos redirigidos a archivos distintos, dejó 7 bytes en uno y 6 en
el otro; descartar stderr dejó solo la salida visible. Separar los canales permite que un pipeline transmita datos por stdout sin mezclarlos con diagnósticos por stderr. Que stderr contenga texto no implica un fallo fatal: muchas herramientas
escriben allí mensajes de progreso, y lo que informa el resultado es el código de salida.

![Figura 3. Un comando con dos canales de salida redirigidos a archivos distintos, de 7 y 6 bytes](../../../content/part-02/figures/se-p02-c005-tres-canales.svg)

**Cómo leer la figura.** El comando produce dos flujos; la redirección `>` captura el canal 1 y `2>` el canal 2, y cada archivo recibe solo lo suyo. **Dónde deja de valer:** en PowerShell existen más flujos
(advertencia, verbose, información) y la redirección de errores tiene reglas propias; la idea de separar datos y diagnósticos se conserva, pero los nombres y operadores cambian.

### Composición segura: datos, no código

La composición es poderosa y peligrosa cuando un dato se convierte en código. Construir una orden concatenando texto de un usuario y ejecutarla con `eval` o con `shell=True` abre la puerta a la inyección. Las defensas son
las de siempre: pasar argumentos como lista (no como cadena), usar `--` para marcar el fin de las opciones cuando un nombre podría empezar con `-`, no analizar la salida de `ls` y preferir herramientas con salida estructurada.

## Definiciones de trabajo

- **[terminal](../../../glosario/entradas/t/terminal.md):** interfaz que transporta entrada y salida de una sesión;
- **[shell](../../../glosario/entradas/s/shell.md):** lenguaje que analiza órdenes y coordina procesos;
- **[argumento](../../../glosario/entradas/a/argumento.md):** valor entregado a un programa tras la interpretación correspondiente;
- **[pipeline](../../../glosario/entradas/p/pipeline.md):** conexión de salida de una etapa con entrada de otra;
- **[código de salida](../../../glosario/entradas/c/codigo-de-salida.md):** valor discreto con significado documentado para el proceso padre.

## Caso conductor: el kit de diagnóstico multiplataforma ofrece un contrato de línea de comandos

El kit de diagnóstico multiplataforma acepta opciones explícitas, escribe el informe JSON en stdout, envía progreso y advertencias a stderr y termina con códigos documentados. La opción `--human` cambia la representación de salida, no el significado.

Una prueba ejecuta el kit de diagnóstico multiplataforma con una ruta que contiene espacios y caracteres no ASCII. Otra induce diagnóstico parcial. El consumidor debe guardar JSON solo si el código y la validación lo permiten. Así se evita un archivo “válido” que en realidad contiene mensajes mezclados.

## Práctica guiada

1. Escribe un productor que emita tres registros y una advertencia separada.
2. Conecta un consumidor que valide y cuente registros.
3. Induce un fallo en la primera etapa y observa estado con y sin política de propagación.
4. Prueba argumento vacío, espacio, comodín literal y texto Unicode.
5. Documenta quién interpreta cada elemento y cuál es el contrato observable.

La práctica debe tener pruebas negativas; un único ejemplo feliz no demuestra un contrato.

## Ejemplo mínimo

Un productor escribe `42` en stdout, una advertencia en stderr y termina con cero. Redirigir stdout conserva un archivo limpio; redirigir ambos mezcla propósitos. El consumidor valida `42` y no analiza la advertencia.

## Ejemplo profesional

Un pipeline de exportación transforma miles de registros. La etapa inicial falla tras diez, pero la última herramienta termina correctamente con entrada parcial. La política de propagación detiene la entrega y conserva stderr correlacionado; éxito visual del último comando deja de ser el criterio.

## Ejercicios

1. Indica qué componente interpreta comillas, comodines y una opción del programa.
2. Diseña códigos para éxito, uso inválido, parcial y fallo interno.
3. Explica cómo un pipe lleno puede bloquear al productor.

## Reto verificable

Construye productor y consumidor que soporten espacios, texto Unicode y un fallo inducido en la primera etapa. El archivo de datos debe seguir siendo válido y el estado final no puede indicar éxito falso.

## Preguntas frecuentes

### ¿stderr significa siempre error fatal?

No. Es un canal de diagnóstico; la severidad y el resultado los define el contrato junto con el código.

### ¿Citar una cadena la vuelve segura en todos los shells?

No. Las reglas varían y evaluar otra vez reabre interpretación. Es preferible pasar colecciones de argumentos mediante APIs.

### ¿Por qué `ls | grep` falla con nombres con espacios o saltos de línea?

Porque el pipeline transporta texto y separa registros por saltos de línea; un nombre que contiene un salto de línea o un espacio rompe el supuesto. La alternativa robusta usa separadores nulos (`find -print0 | xargs -0`) o un lenguaje
que itere sobre una lista real de entradas.

### ¿Citar con comillas simples protege siempre?

Protege de la expansión del shell, pero no del programa que reciba el texto: si una herramienta interpreta su argumento como patrón, expresión regular o código (por ejemplo, `sed` o `find -exec`), el contenido sigue
siendo peligroso. Y las comillas cambian entre shells: las simples de Bash y las de PowerShell no son idénticas.

### ¿Un script de Bash corre igual en PowerShell?

No. Las construcciones (`$(...)`, `&&`, `[[ ]]`, redirecciones) y los modelos de datos difieren. Un script se escribe para un shell concreto y se declara con su shebang, o se reemplaza por un núcleo en un lenguaje y adaptadores finos (tema de `SE-P02-C006`).
## Fallo controlado y diagnóstico

Haz que el productor falle después de emitir un registro. Observa qué archivo y estado deja el pipeline, activa la política adecuada y repite. Documenta qué cambió y qué shell lo interpretó.


Una segunda práctica reproduce el error de las comillas. En Bash crea dos archivos, uno de ellos con espacio en el nombre (`un archivo.txt` y `otro.txt`), y escribe un script que cuente los argumentos que recibe un
programa de Python (`len(sys.argv) - 1`) con y sin comillas alrededor de la variable. **Síntoma:** sin comillas el programa recibe más argumentos que archivos. **Causa:** separación de palabras tras la expansión. **Corrección:**
citar la expansión (`"$archivo"`) y recorrer una lista (un arreglo) en vez de una cadena. Añade una prueba con un nombre que empiece por `-` y comprueba que `--` lo trata como dato. Verifica el resultado en un segundo shell o declara
que no lo ejecutaste.
## Errores comunes y cómo corregirlos

| Síntoma | Causa conceptual | Corrección |
|---|---|---|
| Un archivo JSON contiene mensajes de progreso | stdout y stderr no tienen roles definidos | Reservar stdout para datos y stderr para diagnóstico |
| Una ruta con espacios se divide | El shell interpretó una cadena sin protección | Pasar argumentos como colección o citar según el shell |
| Falla la primera etapa y el script sigue | Solo se observó el último estado | Activar/comprobar la política apropiada y probar cada etapa crítica |
| Se invoca `eval` para montar comandos | Se introdujo una segunda interpretación | Usar funciones y listas de argumentos |
| Un pipeline grande se bloquea | No se consumen ambos flujos o se almacena todo | Procesar en streaming y drenar canales |

## Entorno y archivos clave

Usa una ruta de workspace con espacios al invocar el [laboratorio compartido](https://github.com/vladimiracunadev-create/modern-software-engineering-program/tree/main/labs/part-02-cross-platform-diagnostic-kit); conserva por separado el JSON de datos y el código de salida para demostrar que quoting y estado son partes distintas del contrato.

`work/SE-P02-C005/producer`, `consumer`, `result.jsonl`, `diagnostic.log` y `contract.md`. Usa solo datos ficticios y límites pequeños.

## Seguridad, ética y accesibilidad

No conviertas entradas en código ni incluyas secretos en argumentos. Mensajes y estados deben ser comprensibles sin color y stdout debe ofrecer formato documentado.

## Puente hacia el trabajo con agentes

Los errores de esta clase son los que más a menudo introduce un asistente al escribir un comando: variables sin comillas, redirecciones olvidadas y pipelines que ocultan fallos. Además, un agente que construye comandos a partir
de texto (un nombre de archivo leído de un documento, una cadena devuelta por una herramienta) corre el riesgo de la *inyección de comandos*: un dato malicioso o descuidado se convierte en una orden. La defensa es estructural: el agente
llama a herramientas con argumentos tipados (listas, no cadenas), el harness ejecuta sin un shell intermedio cuando es posible, y las operaciones peligrosas requieren aprobación. Y como los códigos de salida de un pipeline pueden mentir, un
agente debe comprobar el resultado esperado además del código. Las partes de herramientas, seguridad agentic y evaluación de agentes desarrollan esas defensas.

## Transferencia

Traslada el contrato a una API HTTP: cuerpo, canal de diagnóstico, estado y reintento. Señala qué analogías dejan de funcionar.

## Evaluación y evidencia

Se exige topología explicada, separación de canales, cinco casos adversos y propagación comprobada. Una línea de shell que solo funciona con un nombre simple no aprueba.

## Criterio de cierre

Puedes señalar qué hace la terminal, qué hace el shell y qué recibe el proceso; construir un pipeline que conserva errores; y demostrar el contrato CLI del kit de diagnóstico multiplataforma con casos adversos.

## Límites y siguiente paso

No cubrimos interfaces interactivas complejas, pseudo-terminales ni todas las reglas de cada shell. La siguiente clase compara PowerShell y Bash para decidir qué lógica puede compartirse y qué necesita adaptadores explícitos.

## Fuentes


- [GNU Bash Reference Manual 5.3](https://www.gnu.org/software/bash/manual/) — documenta parsing, expansión, quoting, pipelines y estado de salida en Bash.
- [Microsoft Learn — PowerShell documentation](https://learn.microsoft.com/powershell/) — documenta el comportamiento de Windows o PowerShell que se compara con el contrato POSIX.
- [The Open Group — Shell Command Language](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html) — define el contrato portable de procesos, rutas, entorno o shell que se contrasta entre sistemas.
- [Microsoft Learn — about_Pipelines](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_pipelines) — documenta el comportamiento de Windows o PowerShell que se compara con el contrato POSIX.

- [POSIX.1-2024, Shell Command Language](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html): expansiones, citas, redirecciones y estado de salida especificados; respalda las figuras 1 a 3.
- [bash(1)](https://man7.org/linux/man-pages/man1/bash.1.html): `pipefail`, `set -e` y sus excepciones en Bash.
- [about_Automatic_Variables (PowerShell)](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_automatic_variables): `$?`, `$LASTEXITCODE` y variables relacionadas.
## Glosario

- **[Pipeline](../../../glosario/entradas/p/pipeline.md):** composición donde la salida de una etapa alimenta la entrada de otra.
- **[Redirección](../../../glosario/entradas/r/redireccion.md):** cambio del origen o destino de un flujo.
- **[Shell](../../../glosario/entradas/s/shell.md):** intérprete y lenguaje para lanzar y coordinar procesos.
- **[stderr](../../../glosario/entradas/s/stderr.md):** canal convencional de diagnóstico.
- **[stdout](../../../glosario/entradas/s/stdout.md):** canal convencional de resultados o datos.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Argumento](../../../glosario/entradas/a/argumento.md) · [Código de salida](../../../glosario/entradas/c/codigo-de-salida.md) · [Flujos estándar](../../../glosario/entradas/f/flujos-estandar.md) · [Pipeline](../../../glosario/entradas/p/pipeline.md) · [Redirección](../../../glosario/entradas/r/redireccion.md) · [Shell](../../../glosario/entradas/s/shell.md) · [Stderr](../../../glosario/entradas/s/stderr.md) · [Stdout](../../../glosario/entradas/s/stdout.md) · [Terminal](../../../glosario/entradas/t/terminal.md).

---
[← SE-P02-C004](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md) · [↑ Parte 02](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [SE-P02-C006 →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c006-powershell-bash-y-portabilidad-de-scripts/README.md)
