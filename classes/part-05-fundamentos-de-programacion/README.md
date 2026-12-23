# Parte 5 — Fundamentos de programación

<!-- visual-bloque:inicio -->
![Mapa del bloque 05: 17 clases con su tipo y sus horas.](../../site/assets/program/bloques/bloque-05.svg)
<!-- visual-bloque:fin -->

Programar no es traducir frases a sintaxis. Es construir un sistema de valores, decisiones y efectos que mantenga el contrato del problema ante entradas normales, límites y fallos. Esta parte implementa la especificación del modelo de decisión diagnóstica como una **CLI diagnóstica**, una herramienta de línea de comandos que recomienda la siguiente prueba autorizada y explica su decisión.

Python es el lenguaje principal porque permite observar rápidamente cada mecanismo con biblioteca estándar. No se presenta como lenguaje universal: la clase 71 traslada el núcleo a Rust para distinguir semántica del problema de facilidades accidentales del lenguaje.

## Pregunta rectora

> ¿Cómo convertir una especificación contrastable en comportamiento legible, probado y usable desde una terminal?

## Antes del recorrido clase por clase

Cada clase añade una capacidad al mismo programa y conserva cuatro capas:

1. **dominio:** valores y reglas que vienen del modelo de decisión diagnóstica;
2. **núcleo:** funciones y transformaciones sin I/O;
3. **fronteras:** CLI, archivos, JSON, errores y códigos de salida;
4. **evidencia:** ejemplos, pruebas, fallos y comandos reproducibles.

![Diagrama de flujo con 9 pasos. Recorrido: «Especificación el modelo de decisión diagnóstica»; luego «Valores y control»; luego «Funciones y resultados»; luego «Colecciones y transformaciones»; luego «I/O y serialización»; luego «Módulos e interfaces»; luego «Pruebas y legibilidad»; luego «Transferencia entre lenguajes»; luego «CLI diagnóstica». Retornos: «CLI diagnóstica» lleva a «Especificación el modelo de decisión diagnóstica» (regresión o caso nuevo).](../../site/assets/figures/mermaid-d893fe81b7.svg)

El flujo no autoriza una gran implementación al final. Cada paso debe ejecutar un ejemplo, fallar de forma controlada y dejar una prueba o artefacto que proteja el siguiente cambio.

## Lo que cambia al completar esta parte

Podrás predecir cómo Python evalúa expresiones y control, diseñar funciones con dependencias visibles, tratar errores sin ocultar defectos, elegir colecciones por operaciones, validar JSON, separar módulos, escribir pruebas de consumidor y entregar una CLI con streams y códigos de salida coherentes.

## Evidencia medida y límites

Las figuras y los ejemplos de esta parte salen de ejecuciones reales de Python en un mismo equipo con Windows 11 (CPython 3.12.9) y Ubuntu 24.04 bajo WSL2
(CPython 3.12.3): expresiones y tipos, tabla de verdad y cortocircuito, recursión frente a bucle y su límite de pila, argumentos por defecto y cierres,
jerarquía y costo de excepciones, costo y memoria de las colecciones, codificaciones y valores por plataforma, comportamiento de `json`, grafo de importaciones
leído con `ast`, diez mutaciones del laboratorio con las pruebas que las detectan, métricas y un refactor medido, y catorce invocaciones de la CLI con sus
códigos de salida. Las quince pruebas del laboratorio se ejecutaron en ambas plataformas (catorce aprobadas y una omitida). `rustc` no estaba instalado: el puerto
Rust no se compiló y todo lo dicho sobre Rust es lectura de su documentación. Las cinco pruebas añadidas y el refactor se verificaron en copias temporales y no
forman parte del laboratorio publicado. No se construyó ni publicó el paquete, no se probó macOS y los tiempos son de un equipo concreto. Los nombres de usuario,
equipo y rutas locales se omiten. Cada clase termina con un puente hacia el trabajo con agentes.

Las clases `SE-P05-C011` a `SE-P05-C015` añaden experimentos propios en `scripts/experiments_part05_amp.py` (`python scripts/experiments_part05_amp.py {memoria|depuracion|texto|tipos|concurrencia|todo}`): datos sintéticos, semillas fijas y recuentos lógicos idénticos en Windows (CPython 3.12.9) y en Ubuntu bajo WSL (CPython 3.12.3); las cifras de cada clase se copian de esa ejecución y sus supuestos son del autor, no mediciones de sistemas reales.

## Guía razonada clase por clase

La CLI diagnóstica materializa la especificación del modelo de decisión diagnóstica sin reducir programación a sintaxis. En
cada clase aparece una decisión concreta de representación, control o frontera; se
explica el mecanismo, se prueba un fallo y se deja un componente que la siguiente clase
debe usar o proteger.

### Bloque 1 — Expresar valores, decisiones y repetición

#### SE-P05-C001 — Valores, expresiones, tipos y variables

El programa empieza por decidir qué representa cada valor. La clase separa valor,
representación, expresión, nombre y tipo; muestra que una variable no es una caja
universal y que conversiones implícitas pueden ocultar pérdida o estados inválidos.

La CLI diagnóstica define tipos y validaciones para observaciones, prioridad y autorización. El
estudiante predice expresiones, prueba fronteras y evita usar cadenas como sustituto de
todo el dominio. Esos valores alimentan decisiones que `SE-P05-C002` hará explícitas.

#### SE-P05-C002 — Control de flujo y decisiones

Una condición selecciona caminos bajo una regla; su orden puede cambiar el resultado
cuando los casos se solapan. La clase trabaja booleanos, cortocircuito, guard clauses,
ramas exhaustivas y tablas de decisión, distinguiendo «no coincide» de entrada inválida.

El estudiante implementa la política de la CLI diagnóstica y demuestra qué regla ganó en límites y
empates. La evidencia incluye una tabla que precede al código. Cuando la misma decisión
debe aplicarse a muchas observaciones o a una estructura anidada, `SE-P05-C003` introduce
iteración, recursión y progreso.

#### SE-P05-C003 — Iteración, recursión y recorridos

Repetir exige invariante, progreso y condición de salida. La clase compara bucles,
iteradores y recursión, explica por qué modificar una colección durante el recorrido
puede omitir elementos y por qué un grafo necesita visitados aunque la función parezca
correcta sobre un árbol.

La CLI diagnóstica recorre observaciones y dependencias hasta encontrar la primera divergencia. El
estudiante traza estado, reproduce no terminación y establece límites. La regla repetida
necesita una unidad con entradas, salida y efectos claros; `SE-P05-C004` la encapsula en
funciones.

#### SE-P05-C004 — Funciones, parámetros, retorno y alcance

Una función no es reutilizable por tener nombre: debe declarar contrato, dependencias y
efectos. La clase distingue parámetros de argumentos, retorno de impresión, alcance de
vida útil y cierre de captura accidental. Valores predeterminados mutables muestran cómo
una decisión pequeña conserva estado entre llamadas.

El estudiante separa cálculo puro de observación e I/O y prueba la función de selección
sin terminal. La CLI diagnóstica obtiene una interfaz que permite sustituir datos y registrar
errores. `SE-P05-C005` diseña esos fallos como resultados comprensibles en lugar de capturar
cualquier excepción.

### Bloque 2 — Diseñar fronteras de datos y efectos

#### SE-P05-C005 — Errores, excepciones y resultados explícitos

Un error de entrada esperable, una dependencia no disponible y un defecto interno no
requieren la misma respuesta. La clase explica propagación, captura específica, causa,
limpieza y resultados tipados. Atrapar todo y continuar puede convertir corrupción en
aparente éxito.

La CLI diagnóstica clasifica sus fallos, conserva contexto seguro y decide qué puede recuperar. El
estudiante prueba ruta feliz, entrada inválida y fallo de I/O, verificando mensaje y
código de salida. Esos resultados operan sobre conjuntos de datos que `SE-P05-C006` organiza
según sus operaciones dominantes.

#### SE-P05-C006 — Colecciones y transformación de datos

Lista, tupla, conjunto y diccionario ofrecen contratos diferentes de orden, unicidad,
identidad y búsqueda. La clase evita elegir por costumbre: parte de operaciones,
invariantes y tamaño. También separa transformar de mutar para poder razonar sobre
aliasing y orden.

El estudiante modela observaciones de la CLI diagnóstica, elimina duplicados sin perder procedencia
y construye un pipeline que conserva errores. Pruebas de orden, empate y ausencia hacen
visible la elección. `SE-P05-C007` lleva esas colecciones a través de archivos y JSON, donde
la representación deja de ser un objeto en memoria.

#### SE-P05-C007 — Entrada, salida y serialización

Leer y escribir cruza una frontera falible: encoding, formato, esquema, tamaño,
permisos y escritura parcial importan. La clase distingue serialización de significado,
valida antes de usar y explica escritura atómica mediante archivo temporal y reemplazo
cuando el sistema lo permite.

La CLI diagnóstica acepta `stdin` o archivo y emite JSON estable separado de diagnósticos. El
estudiante reproduce texto inválido, campo ausente y salida interrumpida, y limpia
temporales. `SE-P05-C008` evita que estas decisiones contaminen la lógica al separar módulos,
interfaces y adaptadores.

#### SE-P05-C008 — Módulos, interfaces y separación de responsabilidades

Dividir por cantidad de líneas no crea arquitectura. La clase separa dominio, puertos y
adaptadores; analiza importaciones, dependencias y superficie pública, y muestra cómo un
módulo «utilidades» puede convertirse en acoplamiento sin propietario.

El estudiante organiza la CLI diagnóstica para que la política no conozca terminal ni sistema de
archivos. Una prueba sustituye el adaptador y confirma dirección de dependencia. Con
fronteras estables, `SE-P05-C009` puede diseñar ejemplos antes del cambio y convertirlos en
protección contra regresiones.

### Bloque 3 — Ampliación profesional

#### SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores

La clase existe para que dejes de pensar que una variable «contiene» un valor y empieces a pensar que un nombre *apunta* a un objeto que otros nombres, listas y funciones también pueden alcanzar. Debes poder predecir cuándo un cambio hecho por un nombre aparece por otro, cuándo una copia es independiente y cuándo no, y por qué un objeto sigue ocupando memoria cuando ya «lo borraste». `SE-P05-C012` continúa con **Depuración y programación defensiva**.

#### SE-P05-C012 — Depuración y programación defensiva

La clase existe para que depurar deje de ser «probar cosas hasta que funcione» y pase a ser un método: reproducir, acotar, formular una hipótesis que pueda refutarse, comprobarla y dejar una prueba que impida el regreso. `SE-P05-C013` continúa con **Texto, expresiones regulares, fechas y zonas horarias**.

#### SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias

La clase existe para que trates el texto y el tiempo como datos con reglas propias y no como cadenas y números sin más. Debes poder explicar por qué dos textos que se ven idénticos no son iguales, escribir una expresión regular cuyo costo no explote con una entrada hostil, y representar un instante de modo que nadie tenga que adivinar su zona horaria. `SE-P05-C014` continúa con **Tipos algebraicos y genéricos**.

#### SE-P05-C014 — Tipos algebraicos y genéricos

La clase existe para que diseñes tipos que no puedan representar estados imposibles. Debes poder distinguir un tipo producto («esto y esto y esto») de un tipo suma («esto o esto o esto»), modelar con una suma lo que hoy modelas con banderas, usar `match` de forma exhaustiva y entender qué garantizan y qué no garantizan las anotaciones genéricas de Python, que no se comprueban al ejecutar. `SE-P05-C015` continúa con **Concurrencia elemental**.

#### SE-P05-C015 — Concurrencia elemental

La clase existe para que razones sobre programas con varias líneas de ejecución sin depender de «lo probé y funcionó». `SE-P05-C016` continúa con **Taller: transferir una solución entre lenguajes**.

### Bloque 4 — Proteger cambio y transferir comprensión

#### SE-P05-C009 — Pruebas tempranas y diseño por ejemplos

Una prueba no demuestra ausencia de defectos; concreta un comportamiento bajo datos y
entorno. La clase construye ejemplos normales, límite, inválidos y de regresión,
distingue unidad de integración y evita verificar detalles internos que impidan
refactorizar.

La CLI diagnóstica obtiene una suite que cubre reglas, errores y CLI. El estudiante observa fallar
la prueba por la razón esperada antes de corregir. `SE-P05-C010` usa esa red para mejorar
nombres y estructura sin cambiar la conducta visible.

#### SE-P05-C010 — Legibilidad, nombres y mantenimiento básico

Legibilidad es reducción de ambigüedad para quien debe cambiar el sistema, no una
preferencia estética universal. La clase relaciona nombres, tamaño, cohesión,
duplicación, comentarios y complejidad; un comentario que repite código no compensa una
regla oculta.

El estudiante refactoriza la CLI diagnóstica en pasos pequeños, ejecuta pruebas y registra por qué
cada cambio mejora una tarea futura. También conserva una versión donde el refactor
rompe semántica para explicar el límite. `SE-P05-C011` comprueba si la comprensión sobrevive
al cambiar de lenguaje.

#### SE-P05-C016 — Taller: transferir una solución entre lenguajes

Traducir palabra por palabra conserva sintaxis aparente y puede cambiar ownership,
errores, enteros o colecciones. El taller fija primero el contrato observable de
la CLI diagnóstica, implementa una porción en Python y Rust y compara representaciones, fallos y
costos de adaptación.

Las mismas fixtures deben producir resultados equivalentes, pero no se exige arquitectura
idéntica. El estudiante explica cada diferencia y evita benchmarks sin control. La
experiencia revela qué decisiones pertenecen al problema y cuáles al lenguaje;
`SE-P05-C017` reúne esas decisiones en una CLI entregable.

#### SE-P05-C017 — Proyecto: herramienta de línea de comandos probada

El proyecto integra dominio, adaptadores, configuración, serialización, errores y
pruebas en una CLI que otra persona puede instalar y comprender. Salida de datos y
diagnóstico permanecen separados; ayuda, códigos y limpieza forman parte del contrato,
no de la decoración final.

La aceptación parte de un checkout limpio y prueba éxito, entrada inválida, dependencia
fallida y repetición. El informe declara plataformas verificadas y límites. La CLI diagnóstica deja
una regla estable que la [Parte 6](../part-06-paradigmas-de-programacion/README.md) expresará mediante paradigmas distintos para comparar
semántica, no familiaridad.

## Resumen operativo del recorrido

| Clase | Núcleo profesional | Aporte acumulativo a la CLI diagnóstica |
|---|---|---|
| [SE-P05-C001](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c001-valores-expresiones-tipos-y-variables/) | Valores, expresiones, tipos y variables | Fija significado de valores y tipos |
| [SE-P05-C002](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c002-control-de-flujo-y-decisiones/) | Control de flujo y decisiones | Cubre decisiones y fronteras |
| [SE-P05-C003](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c003-iteracion-recursion-y-recorridos/) | Iteración, recursión y recorridos | Recorre sin perder progreso |
| [SE-P05-C004](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c004-funciones-parametros-retorno-y-alcance/) | Funciones, parámetros, retorno y alcance | Encapsula reglas y efectos |
| [SE-P05-C005](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c005-errores-excepciones-y-resultados-explicitos/) | Errores, excepciones y resultados explícitos | Modela fallos recuperables |
| [SE-P05-C006](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/) | Colecciones y transformación de datos | Elige colecciones por operaciones |
| [SE-P05-C007](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c007-entrada-salida-y-serializacion/) | Entrada, salida y serialización | Cruza archivos y JSON con límites |
| [SE-P05-C008](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c008-modulos-interfaces-y-separacion-de-responsabilidades/) | Módulos, interfaces y separación de responsabilidades | Separa dominio, adaptadores y CLI |
| [SE-P05-C009](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c009-pruebas-tempranas-y-diseno-por-ejemplos/) | Pruebas tempranas y diseño por ejemplos | Diseña por ejemplos y regresiones |
| [SE-P05-C010](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c010-legibilidad-nombres-y-mantenimiento-basico/) | Legibilidad, nombres y mantenimiento básico | Refactoriza conservando intención |
| [SE-P05-C011](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/) | Memoria, referencias y ciclo de vida de los valores | Entrega `memoria-log.md` con las predicciones, la salida del experimento, los diagramas y una regla de copia para la CLI diagnóstica |
| [SE-P05-C012](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/) | Depuración y programación defensiva | Entrega `depuracion-log.md` con una depuración reproducida de principio a fin, la tabla de pasos de bisección, las dos tuberías con sus recuentos, la política de cada frontera y una prueba de regresión que falla antes de tu corrección |
| [SE-P05-C013](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/) | Texto, expresiones regulares, fechas y zonas horarias | Entrega `texto-fechas-log.md` con las predicciones, la tabla de pasos con el modelo propio, la regla de normalización, los patrones revisados con su peor caso, la política de fechas y las pruebas de las dos madrugadas |
| [SE-P05-C014](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/) | Tipos algebraicos y genéricos | Entrega `tipos-log.md` con la enumeración de estados, la reescritura como suma, el `match` exhaustivo, la comparación de eventos mal tratados con `if` y con `match`, y una nota sobre lo que comprobaría un verificador estático |
| [SE-P05-C015](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c015-concurrencia-elemental/) | Concurrencia elemental | Entrega `concurrencia-log.md` con las predicciones, la enumeración de órdenes con y sin cerrojo, el modelo de bloqueo con los dos órdenes de tomas, la traza de `asyncio` y la profundidad de la cola, y la política de concurrencia de la CLI diagnóstica |
| [SE-P05-C016](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c016-taller-transferir-una-solucion-entre-lenguajes/) | Taller: transferir una solución entre lenguajes | Contrasta semántica Python/Rust |
| [SE-P05-C017](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c017-proyecto-herramienta-de-linea-de-comandos-probada/) | Proyecto: herramienta de línea de comandos probada | Entrega una CLI probada y explicable |

## Hilo pedagógico

Las clases 61 a 64 construyen el núcleo del lenguaje: valores, decisiones, recorridos y funciones. Las clases 65 a 68 definen fronteras y estructura: errores, datos, I/O y módulos. Las clases 69 y 70 protegen cambio mediante pruebas y legibilidad. El taller 71 verifica transferencia; el proyecto 72 integra la CLI.

## Evidencias acumulativas

1. ejemplos ejecutables con predicción y salida;
2. núcleo `choose_next` separado de terminal y archivos;
3. validadores de entrada y resultados de error explícitos;
4. adaptador JSON con límites y escritura recuperable;
5. suite de dominio y CLI con regresiones;
6. comparación Python/Rust basada en fixtures comunes;
7. La CLI diagnóstica operable desde `python -m diagnostic_cli`, con README y matriz de códigos.

## Criterios de aprobación del proyecto

- la CLI implementa el contrato del modelo de decisión diagnóstica y no inventa reglas;
- ayuda, stdout, stderr y códigos de salida son coherentes;
- el núcleo no realiza I/O y puede probarse en aislamiento;
- entrada externa se limita, parsea y valida antes del dominio;
- pruebas cubren normal, vacío, empate, inválido y fallo de frontera;
- el caso degradado se recupera sin archivos parciales;
- otra persona ejecuta la guía desde checkout limpio;
- la entrega declara plataformas realmente probadas y límites.

## Preguntas de control

¿Qué valor y tipo existe?, ¿qué rama falta?, ¿qué progresa?, ¿qué función posee la regla?, ¿quién recupera el error?, ¿qué colección expresa la invariante?, ¿qué bytes cruzan la frontera?, ¿qué módulo puede cambiar solo?, ¿qué prueba protege el contrato?, ¿qué nombre revela intención?, ¿qué cambia en otro lenguaje?

## Fuentes base

- [Python Tutorial](https://docs.python.org/3/tutorial/)
- [Python Language Reference](https://docs.python.org/3/reference/)
- [Python Standard Library](https://docs.python.org/3/library/)
- [The Rust Programming Language](https://doc.rust-lang.org/stable/book/)
- [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

La documentación define mecanismos y APIs. Los snippets de las clases siguen siendo material guiado; el proyecto solo adquiere estados superiores cuando sus artefactos y ejecuciones queden versionados y validados.
