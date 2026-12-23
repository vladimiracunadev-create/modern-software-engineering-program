# SE-P05-C015 — Concurrencia elemental

[← SE-P05-C014 — Tipos algebraicos y genéricos](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md) · [↑ Parte 05](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P05-C015.html) · [SE-P05-C016 — Taller: transferir una solución entre lenguajes →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c016-taller-transferir-una-solucion-entre-lenguajes/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que razones sobre programas con varias líneas de ejecución sin depender de «lo probé y funcionó». Debes poder explicar por qué un contador compartido pierde incrementos, enumerar los órdenes posibles de un fragmento pequeño, reconocer cuándo dos cerrojos pueden bloquearse entre sí y elegir entre hilos, tareas cooperativas y procesos según el tipo de espera, sabiendo que cada modelo reparte la responsabilidad de forma distinta.

**Por qué aparece aquí.** `SE-P05-C011` mostró qué ocurre cuando dos nombres comparten un objeto mutable; `SE-P05-C014` redujo los estados imposibles de un tipo. La concurrencia añade un tercer factor, el orden en que se ejecutan los pasos, y es donde el estado compartido se vuelve peligroso. Esta clase la presenta de forma elemental, con modelos pequeños que se pueden enumerar por completo, y cierra los fundamentos antes del taller `SE-P05-C016`.

**Error conceptual que debe corregir.** Creer que una operación corta como `contador += 1` es indivisible, que si una prueba pasa mil veces el programa es correcto y que `asyncio` hace «más rápido» un programa. Un incremento son al menos dos pasos (leer, escribir); una prueba que no falla no demuestra la ausencia de un orden que falla; y las tareas cooperativas ceden el control solo en un `await`.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántos órdenes posibles tienen dos hilos que incrementan un contador dos veces cada uno y cuántos terminan en el valor correcto. Luego enumeras todos los órdenes con y sin cerrojo, cuentas las ejecuciones que se bloquean cuando dos hilos toman dos cerrojos en orden opuesto y repites con el mismo orden; por último observas el orden de tres tareas de `asyncio` que ceden en cada paso o nunca, y la profundidad de una cola con y sin límite. Cada predicción se escribe antes de la ejecución.

**Evidencia de aprendizaje.** `concurrencia-log.md` con las predicciones, la salida de `python scripts/experiments_part05_amp.py concurrencia`, la enumeración de órdenes de un fragmento propio, la política de cerrojos de la CLI diagnóstica (qué se comparte, quién lo protege y en qué orden se toman) y una nota que diga qué pruebas son deterministas y cuáles no.

**Límite de la conclusión.** Los modelos usan pasos atómicos que el autor definió (leer, escribir, tomar, soltar) y enumeran todos los órdenes posibles de dos hilos; no representan la planificación real del sistema operativo ni la probabilidad de cada orden. El experimento con hilos reales cuenta solo un resultado que no depende del reloj. No se midió el rendimiento de hilos, procesos ni `asyncio`, no se probó el intérprete sin bloqueo global y no se trató la memoria compartida entre procesos.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [Python: threading](https://docs.python.org/3/library/threading.html) | Define `Thread`, `Lock`, el uso de `with lock` y las primitivas de sincronización. | No dice cuándo conviene usar hilos. |
| [Python: FAQ de la biblioteca, mutación de valores globales](https://docs.python.org/3/faq/library.html) | Aclara que operaciones como `n += 1` sobre una variable compartida no son seguras entre hilos y recomienda un cerrojo. | No enumera los órdenes concretos de cada caso. |
| [Python: glosario, bloqueo global del intérprete](https://docs.python.org/3/glossary.html) | Describe el GIL: en CPython, un solo hilo ejecuta bytecode a la vez, lo que no vuelve atómicas las operaciones compuestas. | No dice cuánto rendimiento pierde un programa concreto. |
| [PEP 703: CPython sin el GIL](https://peps.python.org/pep-0703/) | Documenta la propuesta de una compilación opcional sin bloqueo global y sus consecuencias para el código con hilos. | No dice cuándo ni dónde se usará en producción. |
| [Python: asyncio, tareas y corrutinas](https://docs.python.org/3/library/asyncio-task.html) | Explica que las corrutinas son cooperativas: ceden el control en un `await` y `asyncio.sleep(0)` es una forma explícita de ceder. | No compara el rendimiento con hilos. |
| [Python: asyncio, colas](https://docs.python.org/3/library/asyncio-queue.html) | Define `Queue(maxsize)`: con límite, `put` espera cuando la cola está llena. | No fija qué límite elegir. |
| [Python: desarrollo con asyncio](https://docs.python.org/3/library/asyncio-dev.html) | Advierte que una llamada bloqueante dentro de una corrutina detiene el bucle de eventos. | No cubre todos los bloqueos posibles. |
| [Python: concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html) | Ofrece ejecutores de hilos y de procesos con una interfaz común. | No enseña a elegir entre ambos. |

## Antes de empezar

Recupera `SE-P05-C011` (alias y estado compartido) y `SE-P05-C014` (estados imposibles). La pregunta activa es: **si dos hilos de la CLI diagnóstica actualizan el mismo contador de pruebas completadas, ¿qué valores finales pueden aparecer y cuántos órdenes producen cada uno?**

## Prerrequisitos

- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar (`asyncio`, `itertools`, `threading`).
- Saber definir y llamar funciones y manejar listas y diccionarios (`SE-P05-C004` y `SE-P05-C006`).
- Haber visto el alias y el estado compartido (`SE-P05-C011`).

## Problema auténtico

La CLI diagnóstica ejecuta ocho pruebas de red en paralelo para ahorrar tiempo y cuenta cuántas terminaron con un `contador += 1` en cada hilo. En la máquina del desarrollador el resultado es siempre 8; en el servidor de integración, con una carga distinta, a veces es 7. Un compañero añade un segundo cerrojo para proteger el informe, y una tarde la CLI se queda parada sin error ni consumo de procesador: cada hilo espera un cerrojo que tiene el otro. Una tercera persona pasa la CLI a `asyncio` y comprueba que un cálculo largo sin `await` detiene todas las demás pruebas.

## Objetivos observables

Al terminar podrás:

1. enumerar los órdenes posibles de dos hilos con pasos pequeños y contar cuáles producen el valor correcto;
2. proteger un recurso compartido con un cerrojo y explicar qué orden de tomas evita el bloqueo mutuo;
3. distinguir hilo, tarea cooperativa y proceso, y elegir uno según la espera sea de red, de disco o de cálculo;
4. usar una cola con límite para que un productor rápido no acumule trabajo sin tope;
5. escribir pruebas que no dependan del reloj y declarar lo que una prueba que pasa no demuestra.

## Mapa conceptual

![Diagrama de flujo con 10 pasos. Recorrido: «Pasos pequeños» y «Tareas cooperativas»; luego «Órdenes posibles», «Ceden solo en await» y «Cola con límite»; luego «Carrera de datos» y «Presión hacia atrás»; luego «Cerrojo»; luego «Bloqueo mutuo»; luego «Orden global de tomas».](../../../site/assets/figures/mermaid-6634075f97.svg)

El mapa se lee de los pasos al cuidado: los pasos pequeños se entrelazan en muchos órdenes, algunos pierden datos (carrera), el cerrojo los elimina pero introduce la posibilidad de un bloqueo mutuo, que un orden global de tomas evita. Las tareas cooperativas cambian la pregunta: no se interrumpen salvo en un `await`, y una cola con límite aplica presión hacia atrás. No dice cuál modelo es mejor; cada uno reparte la responsabilidad de forma distinta.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Concurrencia y paralelismo | Esperar a la red y calcular en paralelo piden herramientas distintas. | Tabla de modelos y su espera típica |
| Carreras de datos | Una operación compuesta puede perder actualizaciones sin dar error. | Órdenes con resultado correcto frente a los posibles |
| Cerrojos | Eliminan la carrera pero cuestan espera y riesgo de bloqueo. | Órdenes correctos con cerrojo |
| Bloqueo mutuo | Dos cerrojos en orden opuesto pueden detener el programa. | Ejecuciones bloqueadas por orden |
| Tareas cooperativas | Ceden solo en `await`: una llamada larga detiene a todas. | Rachas y cambios de tarea |
| Colas y presión hacia atrás | Un productor sin límite acumula trabajo y memoria. | Profundidad máxima con y sin límite |

## Conceptos y decisiones

### 1. Concurrencia, paralelismo y tipo de espera

**Concurrencia** es tener varias tareas en curso que se entrelazan; **paralelismo** es ejecutarlas a la vez en varios núcleos. Un programa concurrente puede no ser paralelo. La elección del modelo depende de en qué se gasta el tiempo. Si la tarea **espera** (red, disco, un temporizador), los hilos o las tareas cooperativas bastan: mientras una espera, otra avanza. Si la tarea **calcula**, en CPython el bloqueo global del intérprete (GIL) permite que un solo hilo ejecute bytecode a la vez, así que más hilos no aceleran el cálculo de Python puro; se usan procesos (`concurrent.futures.ProcessPoolExecutor`) o extensiones que liberan el GIL. PEP 703 describe una compilación opcional sin GIL; no se usó aquí.

| Modelo | Cuándo se interrumpe una tarea | Adecuado para | Riesgo principal |
|---|---|---|---|
| Hilos (`threading`) | En cualquier punto entre pasos de bytecode | Esperas de red o de disco con código bloqueante | Carreras de datos y bloqueos mutuos |
| Tareas (`asyncio`) | Solo en un `await` | Muchas esperas de red con bibliotecas asíncronas | Una llamada larga detiene a todas |
| Procesos | El sistema operativo las planifica | Cálculo intensivo | Costo de comunicar datos y de arrancar |

### 2. La carrera de datos

El incremento `contador += 1` son tres pasos: leer el valor, sumar uno y escribir. Si dos hilos leen el mismo valor antes de que alguno escriba, uno de los incrementos se pierde. La FAQ de la biblioteca de Python lo advierte: las operaciones compuestas sobre una variable compartida no son seguras sin sincronización, y que el GIL exista no las vuelve atómicas.

Como los órdenes reales dependen de la planificación del sistema, el experimento los **enumera todos** en un modelo: dos hilos, cada uno con *k* incrementos, y cada incremento dividido en dos pasos (leer, escribir). Se generaron todos los entrelazados posibles de los pasos y se ejecutó cada uno. Con *k* = 1 hay 6 órdenes: 2 terminan en 2 (correcto) y 4 en 1. Con *k* = 2 hay **70**: **6** terminan en 4 (correcto), **32** en 3 y **32** en 2. Con *k* = 3 hay 924 órdenes: 20 terminan en 6 (correcto), y el resto en valores de 2 a 5 (8 en 2, 300 en 3, 416 en 4, 180 en 5). Con el incremento protegido por un cerrojo, cada incremento es indivisible, y todos los órdenes (2, 6 y 20) terminan en el valor correcto.

![Barras agrupadas con los entrelazados de 70 posibles según el valor final del contador, esperado 4: sin cerrojo 32 terminan en 2, 32 en 3 y 6 en 4; con el incremento protegido por un cerrojo, los 6 posibles terminan en 4.](../../../content/part-05/figures/se-p05-c015-valor-final-segun-el-entrelazado.svg)

**Cómo leer la figura.** Cada grupo es un valor final posible del contador con *k* = 2; la barra coral cuenta los órdenes sin cerrojo que terminan ahí y la verde, los de la versión protegida. Solo 6 de 70 órdenes sin protección dan 4: una prueba que corra el programa unas cuantas veces vería casi siempre un valor incorrecto en este modelo, y en un sistema real puede no verlo nunca si el planificador no produce los órdenes malos. **Dónde deja de valer:** es un modelo exhaustivo con pasos atómicos definidos por el autor, no una ejecución real, y los órdenes de un sistema real no son equiprobables; por eso «la probé 1 000 veces y funcionó» no demuestra nada.

```python
import threading

contador, cerrojo = [0], threading.Lock()

def trabajo():
    for _ in range(1000):
        with cerrojo:
            contador[0] += 1

hilos = [threading.Thread(target=trabajo) for _ in range(8)]
for h in hilos: h.start()
for h in hilos: h.join()
print(contador[0])      # 8000
```

El experimento ejecutó este fragmento con hilos reales, 8 hilos de 1 000 incrementos, 20 veces: **20 de 20** terminaron en 8 000. Es un resultado que no depende del reloj porque el cerrojo lo garantiza; el mismo experimento sin cerrojo no se usó como evidencia, porque su resultado depende del planificador y de la versión del intérprete.

### 3. Cerrojos y bloqueo mutuo

Un **cerrojo** (`Lock`) permite que un solo hilo ejecute una sección crítica; los demás esperan. Se usa con `with` para que se libere aunque haya una excepción. Cuando un hilo necesita dos cerrojos puede ocurrir un **bloqueo mutuo** (*deadlock*): el hilo A tiene el cerrojo 1 y espera el 2, el hilo B tiene el 2 y espera el 1. Ninguno avanza y el programa no falla ni consume procesador: se queda parado.

El experimento modeló dos hilos con cuatro pasos cada uno (tomar, tomar, soltar, soltar) y exploró todas las ejecuciones posibles hasta que ambos terminan o ninguno puede avanzar. Si A toma los cerrojos en el orden (1, 2) y B en el orden opuesto (2, 1), hay 6 ejecuciones: **4** completas y **2** bloqueadas. Si ambos usan el mismo orden (1, 2), hay 2 ejecuciones y **0** bloqueadas.

![Barras agrupadas con las ejecuciones posibles de dos hilos que toman dos cerrojos: con órdenes opuestos hay 6, 4 completas y 2 bloqueadas; con el mismo orden hay 2 y ninguna se bloquea.](../../../content/part-05/figures/se-p05-c015-ejecuciones-bloqueadas-segun-el-orden-de-cerrojos.svg)

**Cómo leer la figura.** Cada grupo es una política de tomas; las barras cuentan las ejecuciones completas (verde) y las bloqueadas (coral). La diferencia entre los dos grupos es solo el orden en que B toma los cerrojos: un orden global elimina el bloqueo. **Dónde deja de valer:** el modelo tiene dos hilos y dos cerrojos; con más piezas, con cerrojos que se toman dentro de bibliotecas o con esperas por red, mantener un orden global es más difícil, y un tiempo máximo de espera (`acquire(timeout=...)`) convierte el bloqueo en un error visible pero no lo evita.

Reglas prácticas: compartir lo mínimo; mantener las secciones críticas cortas y sin entrada y salida dentro; tomar los cerrojos siempre en un orden documentado; y preferir pasar mensajes (una `queue.Queue`) a compartir estado, porque un único hilo propietario del estado no necesita cerrojos.

### 4. Tareas cooperativas con `asyncio`

En `asyncio`, un solo hilo ejecuta muchas corrutinas, y una corrutina solo cede el control cuando espera algo con `await`. Esto elimina las carreras en el medio de una sección sin `await` (nadie la interrumpe), pero traslada la responsabilidad: un cálculo largo o una llamada bloqueante dentro de una corrutina detiene todas las demás.

El experimento lanzó tres tareas con cuatro pasos cada una. Si cada paso cede (`await asyncio.sleep(0)`), la traza fue `ABCABCABCABC`: la racha máxima de una misma tarea fue **1** y hubo **11** cambios de tarea. Si ninguna cede, la traza fue `AAAABBBBCCCC`: racha máxima **4** y **2** cambios.

![Barras agrupadas con la racha máxima de pasos seguidos de una misma tarea y los cambios de tarea: cediendo en cada paso la racha es 1 y hay 11 cambios; sin ceder la racha es 4 y hay 2 cambios.](../../../content/part-05/figures/se-p05-c015-rachas-y-cambios-de-tarea-en-asyncio.svg)

**Cómo leer la figura.** Cada grupo es una política de cesión; la barra verde es la racha más larga de una tarea y la dorada, cuántas veces cambió la tarea en ejecución. Una racha de 4 significa que las otras dos tareas esperaron sin avanzar mientras una terminaba. **Dónde deja de valer:** un solo hilo no aprovecha varios núcleos ni protege de las esperas largas; el orden mostrado es el del planificador de esta versión de `asyncio` y no es una garantía del lenguaje, y la cesión explícita con `sleep(0)` es una herramienta de laboratorio, no un patrón de producción.

### 5. Colas y presión hacia atrás

Cuando un productor genera trabajo más rápido que un consumidor lo procesa, la cola entre ambos crece. Una cola **sin límite** acepta todo y la memoria absorbe la diferencia; una cola **con límite** hace esperar al productor cuando está llena (en `asyncio.Queue(maxsize=n)`, `put` espera): la lentitud del consumidor se propaga hacia atrás en lugar de acumularse. En el experimento, un productor de 10 elementos y un consumidor que cede en cada uno: sin límite la profundidad máxima llegó a **10** elementos, con límite 2 llegó a **2**.

![Barras con la profundidad máxima de una cola entre un productor de 10 elementos y un consumidor que cede en cada uno: sin límite llega a 10 y con límite de 2 llega a 2.](../../../content/part-05/figures/se-p05-c015-profundidad-de-la-cola-con-y-sin-limite.svg)

**Cómo leer la figura.** Cada barra es la mayor cantidad de elementos que esperaron a la vez en la cola. Con límite, el productor se detiene cuando hay 2 esperando. **Dónde deja de valer:** son 10 elementos y un consumidor; la profundidad útil de una cola real depende del costo de cada elemento y de la latencia que se tolere, y un límite demasiado pequeño pierde rendimiento mientras que uno demasiado grande reintroduce la acumulación.

### 6. Decidir con el dominio

Para la CLI diagnóstica: las ocho pruebas de red esperan respuestas, así que se ejecutan con hilos o con `asyncio`, no con procesos; el contador de completadas lo guarda un solo propietario (el hilo principal) que recibe los resultados por una `queue.Queue`, y no hay estado compartido que proteger; el informe se escribe una vez al final; si un cerrojo es inevitable, se documenta su orden de toma. Las pruebas del programa no usan `sleep` para sincronizar: usan eventos y colas, y las enumeraciones del tipo de las de esta clase para razonar sobre los órdenes.

## Definiciones de trabajo

- **[carrera de datos](../../../glosario/entradas/c/carrera-de-datos.md):** resultado que depende del orden de pasos de dos hilos que acceden al mismo dato.
- **[sección crítica](../../../glosario/entradas/s/seccion-critica.md):** fragmento de código que solo un hilo puede ejecutar a la vez.
- **[bloqueo mutuo](../../../glosario/entradas/b/bloqueo-mutuo.md):** situación en que dos o más hilos esperan cada uno un recurso que otro tiene.
- **[presión hacia atrás](../../../glosario/entradas/p/presion-hacia-atras.md):** mecanismo que hace esperar al productor cuando el consumidor no da abasto.
- **[planificador](../../../glosario/entradas/p/planificador.md):** componente que decide qué hilo o tarea ejecuta a continuación.

Las definiciones son operativas para la CLI diagnóstica. La documentación de `threading` y de `asyncio` enlazada al final fija el comportamiento exacto de cada primitiva.

## Ejemplo mínimo

Predice cuántos de los órdenes posibles terminan en 2 antes de ejecutar.

```python
import itertools

correctos = 0
for pos in itertools.combinations(range(4), 2):          # qué pasos son del hilo 1
    quien = [1 if i in pos else 0 for i in range(4)]
    mem, pc, reg = 0, [0, 0], [0, 0]
    for h in quien:
        if pc[h] == 0:
            reg[h] = mem            # leer
        else:
            mem = reg[h] + 1        # escribir
        pc[h] += 1
    correctos += mem == 2
print(correctos, "de 6")
```

Resultado: `2 de 6`. Solo los órdenes en que un hilo completa leer y escribir antes de que el otro empiece dan el valor correcto. Es el defecto del contador que a veces vale 7, reducido a una enumeración.

## Ejemplo profesional

La CLI diagnóstica ejecuta sus ocho pruebas de red en un `ThreadPoolExecutor` y recoge los resultados con `as_completed` en el hilo principal, que es el único que modifica el informe; no hay contador compartido ni cerrojo. Para la caché de resultados DNS se usa un único cerrojo con la sección crítica de dos líneas, y la regla del equipo dice que nunca se toma otro cerrojo mientras se tiene este. Una variante con `asyncio` usa una `asyncio.Queue(maxsize=16)` entre el lector del plan y los ejecutores, de modo que un plan de miles de objetivos no se carga entero en memoria. Las pruebas esperan eventos (`threading.Event`) y no `time.sleep`, y una enumeración de órdenes de las dos secciones críticas documenta por qué son suficientes.

## Práctica guiada

1. Escribe tu predicción de los órdenes correctos para *k* = 2 y ejecuta `python scripts/experiments_part05_amp.py concurrencia`; corrige el razonamiento, no solo el número.
2. Implementa la enumeración del ejemplo mínimo para *k* = 2 y comprueba que obtienes 70 órdenes y 6 correctos.
3. Añade el cerrojo al modelo (incrementos indivisibles) y comprueba que todos los órdenes son correctos.
4. Modela dos hilos con dos cerrojos en orden opuesto, cuenta las ejecuciones bloqueadas y corrige el orden.
5. Reproduce el experimento de `asyncio` con tres tareas y observa la traza con y sin cesión.
6. Escribe un productor y un consumidor con `asyncio.Queue` con y sin límite y mide la profundidad máxima.
7. Entrega `concurrencia-log.md` y pide a otra persona que prediga el resultado de un fragmento nuevo.

## Ejercicios

1. **Enumeración:** calcula a mano los órdenes posibles de dos hilos con pasos (leer, escribir) y un solo incremento, y cuántos terminan en 2.
2. **Cerrojo:** decide qué recurso de la CLI diagnóstica necesita un cerrojo, cuál se puede pasar por una cola y por qué.
3. **Bloqueo:** escribe tres hilos con tres cerrojos y define un orden global que lo evite.
4. **Modelo:** elige entre hilos, `asyncio` y procesos para tres tareas (descargar 100 páginas, comprimir un archivo, esperar un temporizador) y justifica con el tipo de espera.
5. **Prueba:** reescribe una prueba que usa `time.sleep(1)` para esperar a otro hilo con un evento.

## Reto verificable

Entrega `concurrencia-log.md` con las predicciones, la enumeración de órdenes con y sin cerrojo, el modelo de bloqueo con los dos órdenes de tomas, la traza de `asyncio` y la profundidad de la cola, y la política de concurrencia de la CLI diagnóstica. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede señalar qué orden rompería tu diseño. No se aprueba por una prueba que pasa «casi siempre» ni por un `sleep` que hace que parezca funcionar.

## Caso conductor

La CLI diagnóstica ya tiene tipos que no admiten estados imposibles (`SE-P05-C014`). Ahora decide quién es dueño de cada estado cuando hay varias líneas de ejecución. Recupera `SE-P05-C016`: el taller traslada la solución entre lenguajes y obliga a distinguir qué parte del diseño era del lenguaje y cuál del problema, y esta clase deja la regla de propiedad del estado que debe sobrevivir al traslado. Cambia después una sola decisión (de cerrojo a cola, o de hilos a `asyncio`) y vuelve a razonar sobre los órdenes.

## Preguntas frecuentes

### ¿Si Python tiene GIL, no hacen falta cerrojos?

Sí hacen falta. El GIL impide que dos hilos ejecuten bytecode a la vez, pero un hilo puede ser interrumpido entre los pasos de una operación compuesta, como el `+=`. Y la compilación sin GIL de PEP 703 hace más evidente esa necesidad.

### ¿Cuándo uso hilos y cuándo `asyncio`?

Con bibliotecas bloqueantes y pocas esperas, hilos; con muchas esperas de red y bibliotecas asíncronas, `asyncio`. En ambos casos el cálculo intensivo pide procesos.

### ¿Por qué no basta con probar muchas veces?

Porque el orden depende de la planificación y los órdenes malos pueden ser raros. Enumerar los órdenes de un modelo pequeño o forzar el entrelazado con eventos es más fiable que repetir.

### ¿Qué es mejor, cerrojo o cola?

Si un solo hilo puede ser dueño del estado y recibir mensajes, la cola evita los cerrojos y sus bloqueos. El cerrojo es adecuado para secciones críticas cortas sobre un recurso que no se puede encapsular.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **un contador compartido pierde incrementos**. **Síntoma:** la CLI informa 7 pruebas completadas de 8 con carga alta y 8 en el equipo del desarrollador. **Hipótesis rivales:** (a) una prueba falló y no se contó; (b) dos hilos leyeron el mismo valor antes de escribir. **Prueba:** cuenta los resultados recibidos por una cola en paralelo con el contador; si la cola tiene 8 y el contador 7, (b) se confirma. **Corrección:** proteger el incremento con un cerrojo o, mejor, hacer que el hilo principal sea el único dueño del contador y reciba los resultados por la cola. **Regresión:** una prueba que lanza 8 hilos con un evento de arranque común 1 000 veces y falla si el contador difiere de 8 (no demuestra ausencia de carreras, solo reduce la posibilidad). **Qué no prueba:** que no haya otros estados compartidos; solo cierra este.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| Un contador compartido pierde actualizaciones | Operación compuesta sin sincronización | Cerrojo, o un solo dueño con cola |
| El programa se queda parado sin error ni procesador | Bloqueo mutuo por cerrojos en orden opuesto | Orden global de tomas y `timeout` en `acquire` |
| Todas las tareas de `asyncio` se detienen | Una llamada bloqueante o un cálculo largo sin `await` | Ejecutarla en un hilo o proceso y esperar el resultado |
| La memoria crece con un productor rápido | Cola sin límite | `maxsize` y presión hacia atrás |
| Una prueba pasa a veces y falla otras | Espera con `sleep` o dependencia del orden | Eventos, colas y datos propios por prueba |

## Entorno y archivos clave

```text
work/SE-P05-C015/
├── README.md
├── concurrencia/
│   ├── entrelazados.py
│   ├── cerrojos.py
│   └── tareas.py
├── tests/
│   └── test_contador.py
└── evidence/concurrencia-log.md
```

El `README` declara plataforma, versión de Python y comandos. El experimento es `scripts/experiments_part05_amp.py concurrencia` y usa `asyncio`, `itertools` y `threading`; los recuentos (órdenes, ejecuciones bloqueadas, trazas, profundidades y el resultado con cerrojo) fueron idénticos en CPython 3.12.9 (Windows 11) y 3.12.3 (Ubuntu bajo WSL2); no se usan tiempos como resultado. Para recuperarte de un proceso colgado, termina el proceso por su identificador y comprueba que no deje archivos temporales.

## Seguridad, ética y accesibilidad

- una carrera de datos sobre permisos, saldos o cuotas es una vulnerabilidad (comprobar y usar en dos pasos): protege la comprobación y la acción juntas;
- un bloqueo mutuo en un servicio es una caída que un atacante puede provocar con peticiones bien elegidas: usa tiempos máximos de espera y registra las esperas largas;
- los datos de las pruebas son sintéticos; no uses datos de personas para reproducir una carrera;
- no registres el contenido protegido por un cerrojo en los mensajes de depuración;
- describe las trazas y los diagramas de órdenes con texto (qué tarea hace qué paso), no solo con color, para que sean legibles con un lector de pantalla.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «hazlo más rápido» suele introducir hilos o `asyncio` sin enumerar el estado compartido, añade un cerrojo global o un `sleep` para que una prueba pase, y declara que «ya funciona» porque la ejecutó varias veces. Pídele que liste el estado compartido, quién lo posee y en qué orden se toman los cerrojos, que use una cola cuando un hilo pueda ser el dueño y que escriba la prueba con eventos y no con `sleep`. Revisa especialmente cualquier `+=` sobre un valor compartido y cualquier llamada bloqueante dentro de una corrutina.

## Transferencia

Traslada el análisis a otro dominio sintético (por ejemplo, una cuota de descargas en un servicio de archivos): cambia el estado compartido y conserva el procedimiento de enumerar órdenes, proteger con un cerrojo o una cola y comprobar el bloqueo. La transferencia está lograda cuando explicas qué dependía de los dos hilos y del tamaño del modelo y qué es un principio general (compartir lo mínimo, un orden global, un solo dueño).

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de por qué un incremento compartido pierde actualizaciones |
| corrección | enumeraciones y trazas reproducibles |
| diseño | política de propiedad del estado y de orden de tomas justificada |
| diagnóstico | reproducción del contador que pierde datos con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que el modelo no representa (planificador real, probabilidad de cada orden) |
| reproducibilidad | versiones, comandos, salida y límites declarados |

## Fuentes

- [Python: threading](https://docs.python.org/3/library/threading.html) — hilos, cerrojos y primitivas de sincronización; autoridad: Python Software Foundation.
- [Python: preguntas frecuentes de la biblioteca](https://docs.python.org/3/faq/library.html) — qué mutaciones de valores compartidos son seguras entre hilos; autoridad: Python Software Foundation.
- [Python: glosario (bloqueo global del intérprete)](https://docs.python.org/3/glossary.html) — qué es el GIL y qué implica; autoridad: Python Software Foundation.
- [PEP 703: Making the Global Interpreter Lock Optional in CPython](https://peps.python.org/pep-0703/) — compilación opcional sin GIL y sus consecuencias; autoridad: Python Software Foundation.
- [Python: asyncio, corrutinas y tareas](https://docs.python.org/3/library/asyncio-task.html) — ejecución cooperativa y `sleep(0)`; autoridad: Python Software Foundation.
- [Python: asyncio, colas](https://docs.python.org/3/library/asyncio-queue.html) — `Queue(maxsize)` y su espera cuando se llena; autoridad: Python Software Foundation.
- [Python: asyncio, desarrollo](https://docs.python.org/3/library/asyncio-dev.html) — llamadas bloqueantes en el bucle de eventos; autoridad: Python Software Foundation.
- [Python: concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html) — ejecutores de hilos y de procesos; autoridad: Python Software Foundation.
- [Python: queue](https://docs.python.org/3/library/queue.html) — cola segura entre hilos; autoridad: Python Software Foundation.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real. Los enlaces se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron.

## Límites y siguiente paso

Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió el rendimiento de ningún modelo de concurrencia, no se probaron procesos, memoria compartida ni CPython sin GIL, y los modelos de órdenes y de bloqueo usan dos hilos y pasos definidos por el autor. El bloque continúa con `SE-P05-C016`, el taller que traslada una solución entre lenguajes, y `SE-P05-C017`, el proyecto de la herramienta de línea de comandos probada.

## Glosario

- **[concurrencia](../../../glosario/entradas/c/concurrencia.md):** tener varias tareas en curso que se entrelazan.
- **[paralelismo](../../../glosario/entradas/p/paralelismo.md):** ejecutar varias tareas a la vez en distintos núcleos.
- **[cerrojo](../../../glosario/entradas/c/cerrojo.md):** objeto que permite que un solo hilo entre a una sección crítica.
- **[corrutina](../../../glosario/entradas/c/corrutina.md):** función que puede suspenderse en un `await` y reanudarse después.
- **[GIL](../../../glosario/entradas/g/gil.md):** bloqueo global de CPython que deja que un solo hilo ejecute bytecode a la vez.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Bloqueo mutuo](../../../glosario/entradas/b/bloqueo-mutuo.md) · [Carrera de datos](../../../glosario/entradas/c/carrera-de-datos.md) · [Cerrojo](../../../glosario/entradas/c/cerrojo.md) · [Concurrencia](../../../glosario/entradas/c/concurrencia.md) · [Corrutina](../../../glosario/entradas/c/corrutina.md) · [GIL](../../../glosario/entradas/g/gil.md) · [Paralelismo](../../../glosario/entradas/p/paralelismo.md) · [Planificador](../../../glosario/entradas/p/planificador.md) · [Presión hacia atrás](../../../glosario/entradas/p/presion-hacia-atras.md) · [Sección crítica](../../../glosario/entradas/s/seccion-critica.md).

---

[← SE-P05-C014 — Tipos algebraicos y genéricos](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md) · [↑ Parte 05](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P05-C015.html) · [SE-P05-C016 — Taller: transferir una solución entre lenguajes →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c016-taller-transferir-una-solucion-entre-lenguajes/README.md)
