# SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores

[← SE-P05-C010 — Legibilidad, nombres y mantenimiento básico](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c010-legibilidad-nombres-y-mantenimiento-basico/README.md) · [↑ Parte 05](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P05-C011.html) · [SE-P05-C012 — Depuración y programación defensiva →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de pensar que una variable «contiene» un valor y empieces a pensar que un nombre *apunta* a un objeto que otros nombres, listas y funciones también pueden alcanzar. Debes poder predecir cuándo un cambio hecho por un nombre aparece por otro, cuándo una copia es independiente y cuándo no, y por qué un objeto sigue ocupando memoria cuando ya «lo borraste».

**Por qué aparece aquí.** Las clases `SE-P05-C001` a `SE-P05-C010` fijaron valores, control, funciones, errores, colecciones, módulos y pruebas. Varias dejaron una sospecha sin cerrar: la matriz de `SE-P05-C006` cuyas filas eran la misma, el argumento por defecto mutable de `SE-P05-C004`, la copia superficial de un registro. Esta clase da el mecanismo común de todos esos casos y prepara la siguiente, `SE-P05-C012`, donde depurar exige saber *qué* objeto está cambiando.

**Error conceptual que debe corregir.** Creer que `b = a` copia el contenido de `a`, que `del x` libera la memoria del objeto, y que `is` y `==` son dos maneras de preguntar lo mismo. La asignación crea otro nombre para el mismo objeto; `del` quita un nombre; `is` compara identidad y `==` compara valor.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántas celdas cambian al escribir en una sola posición de una matriz construida con `[[0]*n]*n`. Luego mides cuántos objetos siguen vivos tras soltar sus nombres, con y sin ciclo, y qué pasa cuando una lista los retiene; después comparas tres formas de «copiar» un registro con una lista anidada; por último compruebas en qué rango los enteros son idénticos por accidente de la implementación. Cada predicción se escribe antes de la ejecución y se corrige con la causa, no con el resultado.

**Evidencia de aprendizaje.** `memoria-log.md` con las predicciones, la salida de `python scripts/experiments_part05_amp.py memoria`, un diagrama propio de nombres y objetos para cada caso, una regla de copia para la CLI diagnóstica y una nota que diga qué comportamiento es del lenguaje y cuál es un detalle de CPython.

**Límite de la conclusión.** Los objetos son sintéticos y el modelo de memoria es el de CPython 3.12 con recuento de referencias y recolector cíclico. No se midió consumo de memoria del proceso, no se probó PyPy ni una versión con el intérprete sin bloqueo global, y la identidad de enteros y cadenas es un detalle de implementación que no debe usarse como contrato.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [Python: modelo de datos, objetos, valores y tipos](https://docs.python.org/3/reference/datamodel.html) | Todo dato es un objeto con identidad, tipo y valor; los objetos no se destruyen explícitamente y su recolección depende de la implementación; para tipos inmutables una operación puede devolver una referencia a un objeto existente. | No fija cuándo se libera un objeto concreto ni qué enteros se reutilizan. |
| [Python: módulo gc](https://docs.python.org/3/library/gc.html) | El recolector cíclico complementa el recuento de referencias para encontrar grupos de objetos que se apuntan entre sí; se puede desactivar y forzar. | No dice cuándo se ejecuta de forma automática ni cuánto tarda. |
| [Python: módulo weakref](https://docs.python.org/3/library/weakref.html) | Una referencia débil no mantiene vivo al objeto y devuelve `None` cuando este se recolectó. | No garantiza el momento exacto de la liberación. |
| [Python: módulo copy](https://docs.python.org/3/library/copy.html) | La copia superficial crea un objeto nuevo que referencia lo mismo; la profunda copia recursivamente y gestiona ciclos. | No dice qué objetos del programa admiten copia profunda. |
| [Python FAQ de programación](https://docs.python.org/3/faq/programming.html) | Explica por qué los argumentos mutables por defecto y las listas multiplicadas comparten estado. | No sustituye una revisión del contrato de cada función. |

## Antes de empezar

Recupera `SE-P05-C006` (la matriz con filas compartidas) y `SE-P05-C004` (el argumento por defecto mutable). La pregunta activa es: **si una función recibe la lista de pruebas de un `Probe` y la modifica, ¿quién más lo nota?**

## Prerrequisitos

- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar (`copy`, `gc`, `weakref`).
- Haber visto listas, diccionarios y funciones con parámetros (`SE-P05-C004` y `SE-P05-C006`).
- Poder leer una asignación como «el nombre de la izquierda apunta al objeto de la derecha».

## Problema auténtico

La CLI diagnóstica carga un plan con registros `{"id": ..., "pruebas": [...]}`. Para comparar un plan antes y después de aplicar una regla, alguien guarda `antes = plan` y modifica `plan`. El informe de «diferencias» sale vacío porque `antes` y `plan` son la misma lista. Al corregirlo con `dict(r)` en cada registro, la diferencia sigue sin verse en las listas de pruebas, porque la copia duplicó el diccionario pero no la lista que contiene. Un tercer defecto aparece semanas después: una caché de resultados guarda cada plan procesado y el proceso crece hasta agotar la memoria, aunque ninguna función conserve nombres a esos planes.

## Objetivos observables

Al terminar podrás:

1. dibujar el estado de nombres y objetos de un fragmento y predecir qué nombres ven un cambio;
2. distinguir asignación, copia superficial y copia profunda y elegir la que exige un contrato;
3. explicar cuándo un objeto deja de ocupar memoria y por qué un ciclo o una lista que lo retiene lo mantiene vivo;
4. usar una referencia débil para una caché que no retiene lo que guarda;
5. justificar por qué `is` se reserva para `None` y para comprobar identidad deliberada, y no para comparar valores.

## Mapa conceptual

![Diagrama de flujo con 8 pasos. Recorrido: «Nombre» y «Lista o diccionario»; luego «Objeto con identidad y valor»; luego «Contador de referencias», «Referencia débil» y «Ciclo entre objetos»; luego «Liberado al llegar a cero» y «Recolector cíclico».](../../../site/assets/figures/mermaid-b0ea802fb8.svg)

El mapa se lee de los nombres a la liberación: todo lo que apunta a un objeto, sea un nombre, un elemento de una lista o una clave de una caché, cuenta como referencia fuerte; el objeto se libera cuando no queda ninguna, y cuando las únicas referencias forman un ciclo hace falta el recolector. La referencia débil queda fuera del recuento. El mapa no dice cuándo ocurre cada paso, solo qué lo hace posible.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Nombres, objetos e identidad | Explica por qué un cambio por un nombre se ve por otro. | Diagrama y `id()` de dos nombres |
| Alias en colecciones | Es el origen de la matriz con filas repetidas y del estado compartido entre registros. | Celdas que cambian al escribir una |
| Copia superficial y profunda | Decide si dos planes son independientes. | Registros afectados por tipo de copia |
| Ciclo de vida y recolección | Un objeto sigue vivo mientras algo lo alcance; un ciclo o una lista lo retienen. | Objetos vivos tras soltar los nombres |
| Referencias débiles y recursos | Permiten cachés que no retienen y obligan a liberar archivos con `with`. | Vivos con y sin referencia fuerte |
| Identidad frente a igualdad | `is` sobre enteros o cadenas funciona por accidente. | Enteros idénticos en un rango probado |

## Conceptos y decisiones

### 1. Nombres, objetos e identidad

En Python un nombre no es una caja con un valor dentro: es una etiqueta que apunta a un objeto. La sentencia `x = [1, 2]` crea una lista y ata el nombre `x` a ella; `y = x` ata un segundo nombre al mismo objeto, no crea otra lista. Cada objeto tiene una **identidad** (que `id(x)` expone en CPython como un número único mientras el objeto vive), un **tipo** y un **valor**. La asignación nunca copia el valor; solo mueve etiquetas. De ahí que `y.append(3)` se vea desde `x`: hay un único objeto y dos maneras de nombrarlo.

La consecuencia práctica es que preguntar «¿quién más puede cambiar esto?» es preguntar cuántas etiquetas, elementos de colecciones o campos de objetos apuntan al mismo objeto. Con tipos inmutables (enteros, cadenas, tuplas de inmutables) la pregunta pierde importancia, porque ningún cambio modifica el objeto: `n = n + 1` crea otro entero y mueve la etiqueta. Con tipos mutables (lista, diccionario, conjunto) es la pregunta central de cualquier función que reciba un argumento: si la modifica, modifica el objeto del que llama.

### 2. Alias en colecciones

Una colección guarda **referencias**. La expresión `[[0] * n] * n` evalúa `[0] * n` una vez, obtiene una lista y repite *esa referencia* n veces. La matriz tiene n posiciones y una sola fila distinta. Escribir en `m[0][0]` modifica esa fila y el cambio aparece en `m[1][0]`, `m[2][0]`, etc. La construcción correcta usa una comprensión, que evalúa `[0] * n` de nuevo en cada vuelta.

```python
m = [[0] * 3] * 3
m[0][0] = 1
print(m)              # [[1, 0, 0], [1, 0, 0], [1, 0, 0]]
print(m[0] is m[2])   # True
```

![Barras agrupadas con las celdas que valen 1 tras escribir una sola: con la fila repetida cambian 2, 4, 8 y 16 celdas para n de 2, 4, 8 y 16; con una fila propia por posición cambia 1 celda.](../../../content/part-05/figures/se-p05-c011-celdas-que-cambian-al-escribir-una.svg)

**Cómo leer la figura.** Cada grupo es un tamaño de matriz; la barra coral cuenta las celdas que valen 1 tras escribir en una sola, y la verde, lo mismo con una fila propia por posición. La coral crece como n porque hay una sola fila (el experimento comprobó, con `id`, una fila distinta frente a n filas). **Dónde deja de valer:** repetir una referencia es inofensivo si el elemento repetido es inmutable; el problema es de los mutables, y no se midió cuánto cuesta construir la matriz de una u otra forma porque el costo no es la razón de la elección.

El mismo mecanismo explica el argumento por defecto mutable de `SE-P05-C004`: el valor por defecto se evalúa una vez, al definir la función, y todas las llamadas que no pasan argumento comparten ese objeto.

### 3. Copia superficial y profunda

Hay tres cosas que un programador llama «copiar». La **asignación** no copia: añade un nombre. La **copia superficial** (`list(x)`, `x[:]`, `dict(x)`, `x.copy()`, `copy.copy(x)`) crea un contenedor nuevo cuyos elementos son *las mismas referencias*; por eso separa los elementos de primer nivel pero comparte todo lo que estos contienen. La **copia profunda** (`copy.deepcopy(x)`) copia recursivamente y recuerda lo ya copiado (un `memo`), de modo que maneja ciclos y no duplica un objeto alcanzado por dos caminos.

En el experimento se tomaron 1 000 registros sintéticos con una lista de tres pruebas cada uno, se guardaron tres versiones (asignación, `dict(r)` por registro y `deepcopy`) y se añadió un elemento a la lista anidada del original. Cambiaron **1 000 de 1 000** con la asignación, **1 000 de 1 000** con la copia superficial y **0** con la copia profunda.

![Barras con los registros de 1 000 cuya copia cambió al modificar la lista anidada del original: 1 000 con asignación, 1 000 con copia superficial y 0 con copia profunda.](../../../content/part-05/figures/se-p05-c011-registros-afectados-por-tipo-de-copia.svg)

**Cómo leer la figura.** Cada barra es el número de registros cuya copia cambió cuando se modificó el original: la longitud mide la fuga de estado compartido. La copia superficial iguala a la asignación para lo anidado, que es justo lo que suele sorprender. **Dónde deja de valer:** la copia profunda cuesta tiempo y memoria proporcionales a todo lo alcanzable y falla con objetos que no admiten copia (conexiones, cerrojos, archivos); en esos casos se copian los datos y se vuelven a crear los recursos.

La decisión de diseño no es «usar siempre `deepcopy`», sino **declarar en el contrato** si la función modifica su argumento, devuelve uno nuevo o comparte estructura. Una alternativa que evita la pregunta es usar valores inmutables (tuplas, `frozenset`, dataclasses congeladas), donde compartir es seguro por construcción.

### 4. Ciclo de vida y recolección

CPython mantiene en cada objeto un **contador de referencias**; cuando llega a cero, libera el objeto al instante y decrementa los de lo que este referenciaba. `del x` solo quita un nombre y decrementa un contador: si otro nombre, una lista o un campo apunta al objeto, sigue vivo. Hay dos situaciones donde el contador no llega a cero aunque nadie use el objeto. La primera es un **ciclo**: `a.otro = b` y `b.otro = a` dejan cada contador en 1 aunque se suelten los nombres `a` y `b`. Para eso existe el **recolector cíclico** (`gc`), que busca grupos inalcanzables desde fuera y los libera. La segunda es una **retención**: una lista, una caché o un registro global que guarda la referencia.

El experimento creó 1 000 objetos de cada tipo con el recolector cíclico desactivado a propósito. Sin ciclo, **0 de 1 000** seguían vivos tras soltar la referencia; con ciclo, **1 000 de 1 000** hasta llamar a `gc.collect()`, tras lo cual quedaron **0**. Con los objetos guardados en una lista fuerte siguieron vivos los **1 000**, y tras vaciar la lista, **0**. Se comprobó con referencias débiles, que no cuentan para el recuento.

![Barras con los objetos vivos de 1 000 en cinco situaciones: ninguno sin ciclo, 1 000 con ciclo y recolector desactivado, ninguno tras gc.collect(), 1 000 retenidos por una lista y ninguno al vaciarla.](../../../content/part-05/figures/se-p05-c011-objetos-vivos-tras-soltar-las-referencias.svg)

**Cómo leer la figura.** Las barras corales son situaciones donde algo mantiene vivo al objeto, las verdes donde ya se liberó; la comparación enseña que «soltar mi nombre» no es lo mismo que «liberar». **Dónde deja de valer:** el recolector cíclico está activado por defecto y el experimento lo apagó para aislar el mecanismo; en un programa normal los ciclos se recogen, pero en un momento que el lenguaje no promete, y la liberación inmediata por recuento es una propiedad de CPython, no del lenguaje (la documentación del modelo de datos advierte que otras implementaciones pueden diferir).

Dos consecuencias de ingeniería. Primera: un recurso externo (archivo, conexión) **no debe depender de la liberación del objeto**; se cierra con `with` o `try/finally`, porque el momento de la liberación no es parte del contrato. Segunda: un método `__del__` se ejecuta en un momento impredecible y puede resucitar objetos o fallar sin informar; se evita para liberar recursos.

### 5. Referencias débiles y cachés

Una caché que guarda planes ya procesados retiene cada plan mientras la caché viva: es la fuga del problema auténtico. Una **referencia débil** (`weakref.ref(obj)`) apunta al objeto sin aumentar su contador; cuando el objeto se libera, la referencia devuelve `None`. `weakref.WeakValueDictionary` implementa una caché cuyos valores desaparecen cuando nadie más los usa. Es la herramienta correcta cuando el valor se puede recalcular y la caché es una comodidad, no un propietario. No lo es cuando el dato debe sobrevivir a sus usuarios (entonces se acota la caché con un límite de tamaño) ni con tipos que no admiten referencias débiles, como `int` o `tuple` (sí las admiten las instancias de clases normales).

### 6. Identidad frente a igualdad

`is` pregunta si dos nombres apuntan al mismo objeto; `==` pregunta si sus valores son iguales. El modelo de datos permite que, para inmutables, el intérprete reutilice objetos. CPython reutiliza los enteros pequeños; en el experimento, de los 311 enteros de −10 a 300 construidos con `int(str(n))`, fueron idénticos al literal **262**, del **−5** al **256**. Dos cadenas de 41 a 43 caracteres construidas por separado resultaron iguales pero no idénticas en las 1 000 comparaciones (0 idénticas). Por eso `if x is 1000` es un error sin importar que a veces dé `True`: depende de qué optimizó la implementación. `is` se reserva para `None` (`x is None`), para centinelas y para comprobar identidad a propósito.

| Comparación | Pregunta | Uso correcto |
|---|---|---|
| `a is b` | ¿el mismo objeto? | `None`, centinelas, identidad deliberada |
| `a == b` | ¿el mismo valor según el tipo? | comparar datos |
| `id(a) == id(b)` | lo mismo que `is`, más torpe | diagnóstico |

## Definiciones de trabajo

- **[referencia](../../../glosario/entradas/r/referencia.md):** vínculo entre un nombre, un elemento de colección o un campo y un objeto.
- **[identidad](../../../glosario/entradas/i/identidad.md):** propiedad de ser un objeto concreto, distinta de tener el mismo valor que otro.
- **[copia superficial](../../../glosario/entradas/c/copia-superficial.md):** contenedor nuevo cuyos elementos son las mismas referencias.
- **[copia profunda](../../../glosario/entradas/c/copia-profunda.md):** copia recursiva que también duplica lo anidado y recuerda lo ya copiado.
- **[referencia débil](../../../glosario/entradas/r/referencia-debil.md):** vínculo que no mantiene vivo al objeto.

Las definiciones describen el uso en la CLI diagnóstica y en CPython. El modelo de datos del lenguaje deja a la implementación el momento de liberar y la reutilización de inmutables; consúltalo en la documentación enlazada al final.

## Ejemplo mínimo

Predice qué imprime antes de ejecutar.

```python
import copy

plan = {"id": 1, "pruebas": ["dns-check", "tcp-check"]}
asignado = plan
superficial = dict(plan)
profundo = copy.deepcopy(plan)

plan["pruebas"].append("tls-check")
print(len(asignado["pruebas"]), len(superficial["pruebas"]), len(profundo["pruebas"]))
```

Resultado: `3 3 2`. El diccionario `superficial` es otro objeto, pero su clave `"pruebas"` apunta a la misma lista que la de `plan`; solo la copia profunda tiene su propia lista. Es el defecto del informe de diferencias vacío, reducido a seis líneas.

## Ejemplo profesional

La CLI diagnóstica adopta una regla escrita: las funciones del núcleo **no modifican sus argumentos**; reciben registros y devuelven registros nuevos, y los datos del dominio se representan con tuplas o dataclasses congeladas (`@dataclass(frozen=True)`) para que compartir estructura sea seguro. Solo la frontera que lee el archivo construye listas mutables y se encarga de copiarlas con `copy.deepcopy` cuando hay que conservar el plan original. La caché de resultados usa `functools.lru_cache(maxsize=256)` con un límite explícito en lugar de un diccionario sin tope. Un fragmento de la revisión comprueba, con una prueba, que `core.aplicar(plan)` deja `plan` intacto y que dos llamadas con el mismo argumento no comparten listas internas. La decisión no es teórica: sustituye una discusión sobre «quién tocó esto» por una propiedad que una prueba puede verificar.

## Práctica guiada

1. Escribe para cada caso del experimento un diagrama de nombres y objetos y predice el resultado.
2. Ejecuta `python scripts/experiments_part05_amp.py memoria` y compara con tus predicciones; corrige el diagrama, no solo el número.
3. Construye la matriz de la figura de las dos maneras y demuestra con `id` cuántas filas distintas tiene cada una.
4. Escribe una función que reciba el plan y añada una prueba; hazla primero mutando el argumento y luego devolviendo uno nuevo, y escribe la prueba que distingue ambas.
5. Crea un ciclo entre dos instancias, suelta los nombres y comprueba con `weakref.ref` si siguen vivas con `gc.disable()` y tras `gc.collect()`; vuelve a activar `gc` al terminar.
6. Sustituye una caché de diccionario por `weakref.WeakValueDictionary` y comprueba qué entradas desaparecen al soltar los nombres.
7. Entrega `memoria-log.md` y pide a otra persona que prediga un fragmento nuevo con listas anidadas.

## Ejercicios

1. **Diagrama:** dibuja los nombres y objetos de `a = [1, [2, 3]]; b = a[:]; b[1].append(4); b[0] = 9`, y di qué valen `a` y `b`.
2. **Contrato:** escribe la docstring de una función `ordenar_pruebas(plan)` que declare si modifica su argumento; implementa las dos variantes.
3. **Copia:** decide si `dict(plan)` basta cuando el plan tiene solo cadenas y números, y cuándo deja de bastar.
4. **Ciclo:** explica por qué dos objetos que se apuntan se mantienen vivos con el recuento y qué hace el recolector para encontrarlos.
5. **Identidad:** reescribe tres comparaciones con `is` que usan enteros o cadenas y justifica la correcta.

## Reto verificable

Entrega `memoria-log.md` con las predicciones, la salida del experimento, los diagramas y una regla de copia para la CLI diagnóstica. Se aprueba si otra persona reproduce las cifras desde un checkout limpio, puede predecir un fragmento que no vio y encuentra, en tu regla, qué funciones del núcleo pueden compartir estructura y cuáles no. No se aprueba por usar `deepcopy` en todas partes sin justificarlo.

## Caso conductor

La CLI diagnóstica ya valida entradas y separa núcleo y frontera (`SE-P05-C004` a `SE-P05-C010`). Ahora fija cuándo un `Probe`, su lista de resultados y el plan cargado pueden compartirse entre funciones y cuándo se copian. Recupera la clase siguiente, `SE-P05-C012`: depurar un valor que «cambia solo» empieza por saber qué otros nombres lo alcanzan, y esta clase deja la regla y la prueba que descartan esa hipótesis. Cambia después una sola decisión (por ejemplo, congelar el registro) y vuelve a ejecutar el experimento con tu variante.

## Preguntas frecuentes

### ¿`del x` libera la memoria?

Quita el nombre `x`. El objeto se libera cuando no queda ninguna referencia y, en CPython, de inmediato si no hay ciclos. Con otra implementación, o con un ciclo, puede tardar.

### ¿Cuándo basta una copia superficial?

Cuando los elementos son inmutables o cuando la función nunca modifica lo anidado y el contrato lo dice. El problema no es la copia superficial, sino creer que es profunda.

### ¿Por qué `is` funciona con `None` pero no con números?

`None` es un único objeto garantizado por el lenguaje. La reutilización de enteros es una optimización de CPython (del −5 al 256 en el experimento) que otra implementación puede no hacer.

### ¿Hay que llamar a `gc.collect()` en un programa?

Casi nunca: el recolector funciona solo. Se llama en pruebas que miden liberación o antes de comparar consumo de memoria; en producción se arreglan las retenciones.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **un plan «guardado» cambia cuando se modifica el original**. **Síntoma:** el informe de diferencias entre `antes` y `despues` sale vacío aunque la regla modificó el plan. **Hipótesis rivales:** (a) la regla no cambió nada; (b) `antes` es el mismo objeto que `despues`; (c) la copia dejó listas compartidas. **Prueba:** imprime `antes is despues` (`True` apunta a la asignación) y `antes["pruebas"] is despues["pruebas"]` (`True` apunta a la copia superficial). **Corrección:** `antes = copy.deepcopy(plan)` en la frontera, o una función del núcleo que devuelva un plan nuevo. **Regresión:** la prueba que modifica el plan devuelto y comprueba que el original no cambió. **Qué no prueba:** que no existan otros alias en el resto del programa; solo cierra este camino.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| Todas las filas de una matriz cambian a la vez | `[[0]*n]*n` repite una referencia | Comprensión con una fila nueva por vuelta |
| La copia cambia cuando cambia el original | Copia superficial con lista anidada | `copy.deepcopy` o estructuras inmutables |
| La memoria crece sin fin con una caché | La caché retiene cada valor | Límite de tamaño o `WeakValueDictionary` |
| Un archivo queda abierto «hasta que Python quiera» | Se confió en la liberación del objeto | `with` o `try/finally` |
| `x is 1000` da resultados distintos | Se comparó identidad de enteros | `==`; `is` solo con `None` o centinelas |

## Entorno y archivos clave

```text
work/SE-P05-C011/
├── README.md
├── memoria/
│   ├── alias.py
│   ├── copias.py
│   └── ciclos.py
├── tests/
│   └── test_nucleo_no_muta.py
└── evidence/memoria-log.md
```

El `README` declara plataforma, versión de Python, semillas (505) y comandos. El experimento es `scripts/experiments_part05_amp.py memoria` y usa solo `copy`, `gc` y `weakref`; los recuentos fueron idénticos en CPython 3.12.9 (Windows 11) y 3.12.3 (Ubuntu bajo WSL2). Si desactivas `gc` en tus pruebas, vuelve a activarlo con `gc.enable()` en un `finally`.

## Seguridad, ética y accesibilidad

- una caché que retiene datos de personas los conserva más tiempo del previsto: acota su tamaño y su vida y no registres su contenido;
- no copies planes reales de pacientes o usuarios para depurar; usa datos sintéticos como los del experimento;
- un objeto que representa un secreto (una clave) debe poder borrarse del almacenamiento y no solo perder su nombre; Python no promete sobrescribir la memoria, así que no guardes secretos en estructuras largas;
- describe los diagramas de nombres y objetos también con texto (qué nombre apunta a qué objeto), no solo con color o flechas, para que sean legibles con un lector de pantalla;
- documenta con un mensaje claro cualquier función que modifique su argumento, para que quien revise el código no tenga que adivinarlo.

## Puente hacia el trabajo con agentes

Un agente que «optimiza» una función puede reutilizar una lista para evitar crear otra y, sin querer, convertir una función pura en una que modifica su argumento; también puede añadir una caché sin límite. Pídele que declare, para cada función que toque, si modifica argumentos, qué estructura comparte con quien la llama y qué retiene, y que añada una prueba que modifique el valor devuelto y compruebe que el original no cambia. Revisa los `deepcopy` que añada: demasiados suelen indicar que el contrato no está claro.

## Transferencia

Traslada el experimento a otro dominio sintético (por ejemplo, un carrito de compras con líneas anidadas): conserva el procedimiento de predecir, dibujar, medir y comprobar la independencia de las copias. La transferencia está lograda cuando explicas qué de tu modelo era específico de CPython (recuento inmediato, enteros reutilizados) y qué es principio general (referencias, alias, retención).

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | diagramas de nombres y objetos correctos para los cuatro casos |
| corrección | cifras reproducibles y predicciones corregidas con su causa |
| diseño | regla de copia con justificación por función |
| diagnóstico | reproducción del plan que cambia solo con hipótesis, prueba y regresión |
| incertidumbre | separación de lo documentado del lenguaje y lo propio de CPython |
| reproducibilidad | versiones, semilla, comandos, salida y límites declarados |

## Fuentes

- [Python: modelo de datos (objetos, valores y tipos)](https://docs.python.org/3/reference/datamodel.html) — identidad, tipo y valor; reutilización de inmutables; liberación dependiente de la implementación; autoridad: Python Software Foundation.
- [Python: módulo gc](https://docs.python.org/3/library/gc.html) — recolector de ciclos, activación y recolección manual; autoridad: Python Software Foundation.
- [Python: módulo weakref](https://docs.python.org/3/library/weakref.html) — referencias débiles y `WeakValueDictionary`; autoridad: Python Software Foundation.
- [Python: módulo copy](https://docs.python.org/3/library/copy.html) — copia superficial y profunda y su tratamiento de ciclos; autoridad: Python Software Foundation.
- [Python: preguntas frecuentes de programación](https://docs.python.org/3/faq/programming.html) — alias, argumentos mutables por defecto y listas multiplicadas; autoridad: Python Software Foundation.
- [Python: sys (getrefcount y getsizeof)](https://docs.python.org/3/library/sys.html) — herramientas de inspección del recuento y del tamaño de un objeto; autoridad: Python Software Foundation.
- [Python: dataclasses](https://docs.python.org/3/library/dataclasses.html) — registros congelados con `frozen=True`; autoridad: Python Software Foundation.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que los recuentos sintéticos de esta clase describan un sistema real. Los enlaces se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron.

## Límites y siguiente paso

Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió el consumo de memoria del proceso, no se probó PyPy ni CPython sin bloqueo global y los comportamientos de recolección son los de CPython 3.12. El bloque continúa con `SE-P05-C012`, que usa esta regla de estado compartido para depurar con método y validar en las fronteras.

## Glosario

- **[alias](../../../glosario/entradas/a/alias.md):** otro nombre, elemento o campo que apunta al mismo objeto.
- **[contador de referencias](../../../glosario/entradas/c/contador-de-referencias.md):** número de vínculos fuertes que mantienen vivo a un objeto.
- **[recolector cíclico](../../../glosario/entradas/r/recolector-ciclico.md):** mecanismo que libera grupos de objetos que solo se alcanzan entre sí.
- **[caché](../../../glosario/entradas/c/cache.md):** almacén de resultados reutilizables que conviene acotar.
- **[centinela](../../../glosario/entradas/c/centinela.md):** objeto único que marca una condición y se compara por identidad.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Alias](../../../glosario/entradas/a/alias.md) · [Caché](../../../glosario/entradas/c/cache.md) · [Centinela](../../../glosario/entradas/c/centinela.md) · [Contador de referencias](../../../glosario/entradas/c/contador-de-referencias.md) · [Copia profunda](../../../glosario/entradas/c/copia-profunda.md) · [Copia superficial](../../../glosario/entradas/c/copia-superficial.md) · [Identidad](../../../glosario/entradas/i/identidad.md) · [Recolector cíclico](../../../glosario/entradas/r/recolector-ciclico.md) · [Referencia](../../../glosario/entradas/r/referencia.md) · [Referencia débil](../../../glosario/entradas/r/referencia-debil.md).

---

[← SE-P05-C010 — Legibilidad, nombres y mantenimiento básico](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c010-legibilidad-nombres-y-mantenimiento-basico/README.md) · [↑ Parte 05](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P05-C011.html) · [SE-P05-C012 — Depuración y programación defensiva →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md)
