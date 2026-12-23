# SE-P05-C012 — Depuración y programación defensiva

[← SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md) · [↑ Parte 05](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P05-C012.html) · [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que depurar deje de ser «probar cosas hasta que funcione» y pase a ser un método: reproducir, acotar, formular una hipótesis que pueda refutarse, comprobarla y dejar una prueba que impida el regreso. Debes poder decidir dónde validar y qué hacer con un dato roto, de modo que el defecto se descubra donde nació y no tres etapas más tarde, y distinguir una comprobación para entradas de fuera de un invariante interno.

**Por qué aparece aquí.** `SE-P05-C005` separó los errores de entrada, de I/O y de programación, y `SE-P05-C009` enseñó a convertir un caso en prueba. `SE-P05-C011` mostró que un valor puede cambiar por un alias que no se ve. Esta clase une todo: qué hacer cuando algo falla sin que se sepa por qué. Prepara la clase siguiente, donde el texto y las fechas son una fuente clásica de datos rotos que llegan de fuera.

**Error conceptual que debe corregir.** Creer que defender un programa es capturar excepciones y devolver un valor por defecto para que «no se caiga». Un programa que sigue con un dato roto produce resultados plausibles y equivocados; la defensa útil rechaza o aísla el dato en la frontera con un mensaje que permita corregirlo.

**Secuencia de aprendizaje.** Antes de ejecutar, estimas cuántas pruebas necesita una búsqueda lineal y una bisección para encontrar el único cambio defectuoso entre 1 024. Luego comparas dos tuberías de cuatro etapas que reciben 2 000 registros con 602 valores inválidos, una que corrige en silencio y otra que rechaza en la frontera, y cuentas las salidas erróneas; por último compruebas qué ocurre con una validación escrita con `assert` cuando se ejecuta con `python -O`. Cada predicción se escribe antes de la ejecución.

**Evidencia de aprendizaje.** `depuracion-log.md` con la bitácora de una depuración real (síntoma, reproducción mínima, hipótesis rivales, pruebas y causa), la salida de `python scripts/experiments_part05_amp.py depuracion`, la lista de fronteras de la CLI diagnóstica con su política de validación y una prueba de regresión.

**Límite de la conclusión.** El historial, los registros y la tubería son sintéticos y los escribió el autor. La bisección supone un único cambio defectuoso y una prueba determinista; la comparación de políticas no mide el costo de rechazar datos en un servicio real. Solo se probó la bandera `-O` de CPython 3.12.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [Git: git-bisect](https://git-scm.com/docs/git-bisect) | La bisección busca el primer cambio malo entre uno bueno y uno malo probando puntos intermedios y descartando la mitad en cada paso. | No sirve si la prueba es intermitente ni garantiza que haya un único cambio culpable. |
| [Python: pdb, depurador interactivo](https://docs.python.org/3/library/pdb.html) | Describe `breakpoint()`, la ejecución paso a paso, la inspección de variables y el análisis post mortem. | No dice qué hipótesis plantear. |
| [Python: traceback](https://docs.python.org/3/library/traceback.html) | Explica cómo leer, formatear y conservar el rastro de una excepción. | No indica dónde está el origen lógico del defecto. |
| [Python: logging](https://docs.python.org/3/library/logging.html) | Define niveles, registradores y manejadores para dejar rastro sin imprimir en la salida del programa. | No decide qué es útil registrar. |
| [Python: sentencia assert](https://docs.python.org/3/reference/simple_stmts.html) | Una sentencia `assert` equivale a una comprobación condicional que lanza `AssertionError`. | No indica cuándo usarla; esa decisión es de diseño. |
| [Python: opciones de línea de órdenes (-O)](https://docs.python.org/3/using/cmdline.html) | La opción `-O` elimina las sentencias `assert`. | No describe otras implementaciones. |
| [Python: tutorial de errores y excepciones](https://docs.python.org/3/tutorial/errors.html) | Explica `raise`, encadenado de excepciones y `try/finally`. | No fija una política de manejo de errores para un programa. |

## Antes de empezar

Recupera `SE-P05-C005` (jerarquía de errores) y `SE-P05-C011` (alias). La pregunta activa es: **cuando la CLI diagnóstica imprime un número equivocado, ¿en qué etapa nació el dato roto y cómo lo sabrías sin adivinar?**

## Prerrequisitos

- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar (`random`, `subprocess`, `sys`).
- Saber lanzar y capturar excepciones y leer un traceback (`SE-P05-C005`).
- Saber ejecutar una prueba sencilla (`SE-P05-C009`) y usar `git log` a nivel básico.

## Problema auténtico

Un informe de la CLI diagnóstica muestra una probabilidad de 1,0 para una prueba que nunca se ejecutó. El dato recorre cuatro etapas (leer, normalizar, puntuar, informar) y en la segunda una función escrita «por robustez» convierte `None` en `0` y limita todo al rango de 0 a 1. Nadie ve un error: el informe tiene buen aspecto y es falso. La persona que depura imprime variables en cada etapa, cambia dos líneas a la vez, el informe cambia de valor y concluye que lo arregló. Dos semanas después reaparece, porque lo que cambió fue el orden de los datos de entrada, no la causa.

## Objetivos observables

Al terminar podrás:

1. reproducir un defecto con una entrada mínima y registrar síntoma, hipótesis y prueba en una bitácora;
2. acotar la causa con bisección sobre el historial o sobre el flujo de datos y estimar cuántos pasos exige;
3. colocar las validaciones en las fronteras y elegir entre rechazar, aislar y corregir un dato inválido;
4. distinguir `raise` para entradas externas de `assert` para invariantes internos y explicar qué pasa con `-O`;
5. dejar una prueba de regresión y un registro útil sin exponer datos personales.

## Mapa conceptual

![Diagrama de flujo con 7 pasos. Recorrido: «Síntoma»; luego «Reproducción mínima»; luego «Hipótesis rivales»; luego «Prueba que puede refutar»; luego «Causa»; luego «Prueba de regresión»; luego «Validación en la frontera». Retornos: «Validación en la frontera» lleva a «Síntoma» (dato roto rechazado).](../../../site/assets/figures/mermaid-bfbd7de913.svg)

El mapa se lee del síntoma a la defensa: se reproduce, se plantea más de una hipótesis, se hace la prueba que podría refutar la preferida, se identifica la causa y se deja una prueba que la cierre; la defensa de la frontera evita que el mismo tipo de dato roto vuelva a viajar por el programa. El retorno final dice que el siguiente síntoma, si aparece, será un rechazo visible y no un resultado equivocado. No dice que las validaciones sustituyan a las pruebas.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Método de depuración | Impide cambiar dos cosas a la vez y confundir suerte con causa. | Bitácora con hipótesis refutables |
| Bisección y reducción | El costo de acotar crece con el logaritmo, no con el tamaño. | Pasos por tamaño de historial |
| Validar en la frontera | Un dato roto se descubre donde nace. | Salidas erróneas con dos políticas |
| `assert` frente a `raise` | Una validación que desaparece con `-O` no protege. | Rechazos con y sin `-O` |
| Registro y trazas | Dejar rastro sin filtrar datos personales ni ensuciar la salida. | Mensajes con identificador y sin datos |
| Prueba de regresión | Convierte una depuración en una protección permanente. | Prueba que falla antes y pasa después |

## Conceptos y decisiones

### 1. Depurar es refutar hipótesis

Un defecto es la diferencia entre lo que el programa hace y lo que su contrato promete. Depurar es reducir esa diferencia a una causa. El método tiene cinco pasos y el orden importa. **Reproducir:** conseguir una entrada que falle siempre, y reducirla hasta quitar todo lo que no hace falta; si el fallo no se reproduce, el primer trabajo es observarlo (registro, traza), no arreglarlo. **Formular al menos dos hipótesis rivales:** «la normalización pierde el `None`» frente a «el lector entrega un valor que no esperábamos». **Diseñar una prueba que pueda refutar** la preferida: una observación que cambie de resultado según cuál sea cierta. **Cambiar una sola cosa por vez.** **Dejar una prueba de regresión** que falle antes del arreglo y pase después.

El error típico es confirmar en vez de refutar: se mira dónde se espera ver el problema, se cambia algo, el síntoma cambia y se concluye. Un síntoma que cambia no prueba que la causa se eliminó; puede haberse movido. La disciplina de predecir antes de observar («si la hipótesis A es cierta, el dato en la etapa 2 será `None`») evita contarse una historia a posteriori.

### 2. Reducir y acotar: la bisección

Cuando el espacio de búsqueda es una línea (un historial de cambios, un archivo de entrada, una lista de pasos), se puede probar el punto medio y descartar la mitad. En un historial de n cambios con un único primer cambio defectuoso y una prueba determinista, la **bisección** necesita como máximo ⌈log₂ n⌉ pruebas; la búsqueda lineal de más antiguo a más reciente necesita, en promedio, la mitad de n. El experimento recorrió todas las posiciones posibles del cambio defectuoso para cinco tamaños.

```python
def primer_malo(n, es_malo):
    lo, hi = 0, n - 1            # hi es malo; busco el primero
    pasos = 0
    while lo < hi:
        mid = (lo + hi) // 2
        pasos += 1
        if es_malo(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo, pasos

print(primer_malo(1024, lambda i: i >= 700))   # (700, 10)
```

![Barras agrupadas en escala logarítmica con las pruebas para encontrar el cambio defectuoso en historiales de 16, 64, 256, 1 024 y 4 096 cambios: la búsqueda lineal necesita de media 8,5, 32,5, 128,5, 512,5 y 2 048,5 y la bisección 4, 6, 8, 10 y 12.](../../../content/part-05/figures/se-p05-c012-pruebas-para-encontrar-el-cambio-defectuoso.svg)

**Cómo leer la figura.** Cada grupo es un tamaño de historial en escala logarítmica; las barras muestran cuántas pruebas hacen falta con búsqueda lineal (media y peor caso) y con bisección. Con 1 024 cambios la bisección necesita 10 pruebas en todos los casos frente a 512,5 de media y 1 024 en el peor caso de la lineal: cuadruplicar el historial añade solo dos pruebas. **Dónde deja de valer:** exige un único cambio culpable, un historial lineal y una prueba determinista; con un fallo intermitente, con dos defectos o con cambios que no compilan en el medio, la bisección converge a un lugar equivocado o se detiene. `git bisect` automatiza el procedimiento pero hereda esos supuestos.

El mismo principio sirve fuera del control de versiones: reducir una entrada que falla (quitar la mitad y ver si sigue fallando) o poner una comprobación a mitad de la tubería y ver de qué lado está el dato roto.

### 3. Validar en la frontera

Una **frontera** es el lugar donde los datos entran al programa: lectura de archivos, argumentos de la línea de órdenes, respuestas de red, entradas de otro módulo que no controlas. Dentro del núcleo se asume que los datos ya cumplen el contrato; en la frontera se comprueba. La razón es de costo del diagnóstico: cada etapa que atraviesa un dato roto añade código bajo sospecha. Hay tres políticas para un dato inválido. **Rechazar** (lanzar o devolver un error con mensaje y identificador del registro): el defecto se ve donde nació. **Aislar** (apartar el registro a una lista de rechazados y seguir con los demás): útil cuando el servicio debe continuar, con la condición de contar y mostrar lo apartado. **Corregir en silencio** (poner un valor por defecto, recortar al rango): produce una salida plausible y equivocada, y solo es defendible cuando el valor por defecto es parte explícita del contrato.

El experimento usó 2 000 registros sintéticos con una probabilidad por registro; 602 tenían un valor `None` o fuera del rango de 0 a 1 (y algunos más venían como texto numérico, que ambas tuberías convertían bien). La tubería silenciosa convirtió `None` en 0 y recortó al rango; la estricta aceptó el texto numérico y rechazó lo inválido.

![Barras con 2 000 registros de los que 602 tienen un valor inválido: la tubería silenciosa deja salir 601 resultados erróneos sin aviso; la estricta rechaza 602 con un mensaje y no produce ningún resultado erróneo.](../../../content/part-05/figures/se-p05-c012-salidas-erroneas-segun-la-politica.svg)

**Cómo leer la figura.** La primera barra es la cantidad de registros inválidos (602); la segunda, los resultados erróneos que la tubería silenciosa dejó salir sin ningún aviso (601); la tercera, los registros que la estricta rechazó con mensaje (602); la cuarta, sus resultados erróneos (0). La diferencia 602 frente a 601 es un registro cuyo valor roto coincidió por azar con el correcto: la corrección silenciosa a veces acierta, y por eso nadie lo nota. **Dónde deja de valer:** rechazar todo lo dudoso es inadmisible si el servicio debe seguir con datos parciales; entonces se aísla y se mide la proporción de rechazados. Los registros y las reglas son del autor, no una medida de un sistema real.

### 4. `assert` frente a `raise`

`assert condición, mensaje` equivale a «si `__debug__` es verdadero y la condición es falsa, lanza `AssertionError`». Con la opción `-O` (o la variable `PYTHONOPTIMIZE`) Python elimina las sentencias `assert`. Por eso se usa para **invariantes internos**: condiciones que, si fallan, indican un defecto del programador (una lista ordenada que dejó de estarlo). Nunca para **validar entradas de fuera**, porque esa validación debe existir en producción. Para eso se usa `if ...: raise ValueError(...)`.

En el experimento se enviaron seis valores inválidos a una función validada con `assert` y a otra con `raise`, en ejecución normal y con `python -O`. Normal: 6 y 6 rechazados. Con `-O`: **0** con `assert` y **6** con `raise`.

![Barras agrupadas con las entradas inválidas rechazadas de 6: en ejecución normal tanto assert como raise rechazan 6; con python -O assert rechaza 0 y raise sigue rechazando 6.](../../../content/part-05/figures/se-p05-c012-entradas-rechazadas-con-assert-y-raise.svg)

**Cómo leer la figura.** Cada grupo es un modo de ejecución; la barra coral es la validación con `assert` y la verde la validada con `raise`. Con `-O` la primera desaparece. **Dónde deja de valer:** se probó la bandera `-O` de CPython 3.12; `PYTHONOPTIMIZE` y otras implementaciones se documentan aparte. Además, muchas pruebas usan `assert` a propósito (frameworks como `pytest`), y eso no es el mismo caso: allí el intérprete no se ejecuta con `-O`.

### 5. Trazas, registros y datos personales

Un `traceback` dice *dónde* falló; un registro (`logging`) dice *qué estaba pasando*. Para depurar en producción hacen falta los dos: el traceback se conserva con `logger.exception(...)` o con el encadenado `raise NuevoError(...) from error`, que mantiene la causa original. Los niveles (`DEBUG`, `INFO`, `WARNING`, `ERROR`) permiten dejar mucho detalle encendido solo cuando se necesita. Un buen mensaje de rechazo contiene el identificador del registro y la regla incumplida («registro 117: prob fuera de [0, 1]»), no el contenido completo del registro: cuando los datos son personales, el registro de depuración es otra copia que proteger.

### 6. De la depuración a la prueba

Una depuración terminada deja tres cosas: la causa en una frase, una prueba que fallaba y ahora pasa, y, si el defecto era de una clase de datos, una validación en la frontera. Si solo se arregla la línea y no se deja prueba, el siguiente cambio de orden o de formato vuelve a abrirla. La prueba más pequeña posible, el valor `None` en la etapa de normalización, es mejor documentación que el comentario «arreglado».

## Definiciones de trabajo

- **[defecto](../../../glosario/entradas/d/defecto.md):** diferencia entre el comportamiento del programa y su contrato.
- **[reproducción mínima](../../../glosario/entradas/r/reproduccion-minima.md):** entrada más pequeña que sigue produciendo el fallo.
- **[hipótesis refutable](../../../glosario/entradas/h/hipotesis-refutable.md):** explicación acompañada de una observación que, si ocurre, la descarta.
- **[frontera](../../../glosario/entradas/f/frontera.md):** punto por donde entran datos que el programa no controla.
- **[invariante](../../../glosario/entradas/i/invariante.md):** condición que el programa debe mantener y cuya violación indica un defecto interno.

Las definiciones son operativas para la CLI diagnóstica. La documentación de `logging`, `pdb` y `assert` enlazada al final detalla el comportamiento exacto de cada herramienta.

## Ejemplo mínimo

Predice qué imprime cada ejecución.

```python
def probabilidad(valor):
    if not isinstance(valor, (int, float)) or not 0 <= valor <= 1:
        raise ValueError(f"probabilidad inválida: {valor!r}")
    return float(valor)

for v in (0.4, None, 1.7):
    try:
        print(probabilidad(v))
    except ValueError as e:
        print("rechazado:", e)
```

Resultado: `0.4`, `rechazado: probabilidad inválida: None` y `rechazado: probabilidad inválida: 1.7`. La función no corrige nada: dice qué entró y por qué no sirve. Con `assert` en lugar de `if/raise`, `python -O` dejaría pasar los tres.

## Ejemplo profesional

La CLI diagnóstica define sus fronteras en una lista escrita: el archivo del plan, los argumentos, las respuestas de las pruebas y el JSON de salida. En cada una hay una función `validar_*` que lanza un `ErrorDeEntrada` con el identificador del registro y la regla; el núcleo asume datos válidos y usa `assert` solo para invariantes (la lista de pruebas ordenada). Una opción `--lenient` cambia la política de rechazar a aislar: los registros inválidos van a `rechazados.json` y el programa termina con un código de salida distinto de cero si hubo alguno. Cuando aparece un informe sospechoso, la bitácora de depuración registra síntoma, reproducción mínima, dos hipótesis, la prueba que refutó una y la prueba de regresión que quedó; el registro de producción solo guarda identificadores, no el contenido de los planes.

## Práctica guiada

1. Escribe la bitácora de depuración del informe con probabilidad falsa antes de ejecutar nada: síntoma, dos hipótesis y qué observación las distingue.
2. Ejecuta `python scripts/experiments_part05_amp.py depuracion` y compara tus estimaciones de pasos con la tabla.
3. Implementa `primer_malo` y comprueba, para n = 1 024, el máximo de pasos en todas las posiciones posibles.
4. Reduce una entrada que falla quitando la mitad en cada paso y registra cuántos pasos hicieron falta.
5. Escribe las dos tuberías del experimento y cuenta las salidas erróneas con una semilla distinta; explica por qué la corrección silenciosa a veces acierta.
6. Ejecuta tu validación con y sin `-O` y reescribe las que dependan de `assert`.
7. Entrega `depuracion-log.md` y pide a otra persona que reproduzca tu reducción.

## Ejercicios

1. **Hipótesis:** para un informe con el total mal sumado, escribe dos hipótesis rivales y la observación que las distingue.
2. **Bisección:** calcula cuántas pruebas necesita una bisección para 100 000 cambios y verifica con el código.
3. **Frontera:** lista las fronteras de la CLI diagnóstica y la política (rechazar, aislar, corregir) de cada una, con justificación.
4. **`assert`:** clasifica cinco comprobaciones de tu código en «entrada externa» e «invariante» y reescribe las que correspondan.
5. **Registro:** reescribe un mensaje de error que imprime el registro completo para que incluya solo identificador y regla.

## Reto verificable

Entrega `depuracion-log.md` con una depuración reproducida de principio a fin, la tabla de pasos de bisección, las dos tuberías con sus recuentos, la política de cada frontera y una prueba de regresión que falla antes de tu corrección. Se aprueba si otra persona obtiene las mismas cifras y reproduce el fallo con tu entrada mínima. No se aprueba por una corrección sin prueba ni por una política que oculta lo rechazado.

## Caso conductor

La CLI diagnóstica ya sabe qué comparte y qué copia (`SE-P05-C011`). Ahora decide dónde rechazar y cómo dejar rastro. Recupera `SE-P05-C013`: el texto y las fechas son las entradas que más datos rotos traen de fuera, y esta clase deja la política de frontera que la siguiente aplicará. Cambia después una sola decisión (de rechazar a aislar) y comprueba qué número de salidas erróneas y de rechazos obtienes.

## Preguntas frecuentes

### ¿Es mejor `print` o el depurador?

Depende de la pregunta. El depurador interactivo (`pdb`, `breakpoint()`) sirve para explorar un estado y avanzar paso a paso; `logging` sirve para ver el flujo sin detenerlo y para producción. Imprimir variables en cada etapa funciona, pero confunde si cambias varias cosas a la vez.

### ¿Hay que validar también dentro del núcleo?

No todo: validar en cada etapa duplica reglas y dificulta cambiarlas. Se valida en la frontera y se protege el núcleo con pocos invariantes; si una regla del dominio puede romperse desde dentro, se prueba.

### ¿Capturar `Exception` y seguir es una defensa?

Rara vez. Oculta defectos de programación junto con errores esperados. Se captura la excepción concreta que se sabe manejar y se deja pasar el resto con su traceback.

### ¿Cuándo es válido corregir un dato en silencio?

Cuando el valor por defecto forma parte del contrato (por ejemplo, «sin prioridad indicada se asume media») y se documenta y prueba. No cuando sustituye a un dato que debería haber llegado.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **un resultado plausible y falso nace en una etapa anterior**. **Síntoma:** el informe muestra probabilidad 1,0 para una prueba sin ejecutar. **Hipótesis rivales:** (a) la etapa de puntuación calcula mal; (b) la normalización sustituye un `None` por un valor válido. **Prueba:** inserta una comprobación entre las etapas 1 y 2 que imprima los valores `None` que entran y salen; si hay `None` en la entrada y ninguno en la salida, la hipótesis (b) se confirma. **Corrección:** validar en la frontera y rechazar con identificador del registro. **Regresión:** una prueba que entrega `None` y espera el error. **Qué no prueba:** que el resto de la tubería esté libre de otros defectos; solo cierra esta causa.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| El informe es plausible y falso | Una etapa corrige en silencio un dato roto | Validar en la frontera y rechazar o aislar |
| El arreglo «funciona» y el fallo vuelve | Se cambió el orden de los datos, no la causa | Hipótesis rivales y prueba que pueda refutar |
| Una validación desaparece en producción | Se usó `assert` para una entrada externa | `raise` explícito; `assert` para invariantes |
| Un `except Exception` oculta defectos | Se capturó más de lo que se sabe manejar | Capturar la excepción concreta y propagar el resto |
| El registro de depuración filtra datos personales | Se imprimió el registro completo | Identificador y regla, no contenido |

## Entorno y archivos clave

```text
work/SE-P05-C012/
├── README.md
├── cli/
│   ├── fronteras.py
│   └── bisectar.py
├── tests/
│   ├── test_fronteras.py
│   └── test_regresion_none.py
└── evidence/depuracion-log.md
```

El `README` declara plataforma, versión de Python, semilla (505) y comandos. El experimento es `scripts/experiments_part05_amp.py depuracion` y usa `random`, `subprocess` y `sys`; lanza un subproceso con `-O`. Los recuentos fueron idénticos en CPython 3.12.9 (Windows 11) y 3.12.3 (Ubuntu bajo WSL2). Para recuperarte, borra `work/SE-P05-C012/` y vuelve a crearlo desde el README.

## Seguridad, ética y accesibilidad

- no imprimas ni registres contenido personal en trazas de depuración; usa identificadores y datos sintéticos;
- una excepción que muestra rutas, claves o datos internos al usuario final es una fuga: separa el mensaje para la persona del detalle para el registro;
- no dejes `breakpoint()` ni modos de depuración activos en producción: abren una consola con acceso al estado del programa;
- escribe mensajes de error que digan qué regla falló y cómo corregir la entrada, en texto claro y sin depender del color, para que se lean con un lector de pantalla;
- documenta qué política (rechazar, aislar, corregir) se aplica a los datos de personas, porque descartar registros también afecta a quien los aportó.

## Puente hacia el trabajo con agentes

Un agente que depura suele cambiar varias líneas a la vez y declarar «arreglado» porque el síntoma desapareció, o añadir `try/except` que silencia el error. Pídele que escriba antes dos hipótesis, la observación que las distingue y la reproducción mínima, que cambie una cosa por vez y que deje una prueba que falle antes y pase después. Revisa especialmente que no haya sustituido una validación por un valor por defecto ni un `raise` por un `assert`.

## Transferencia

Traslada el procedimiento a otro dominio sintético (por ejemplo, un lector de pedidos con cantidades negativas): cambia los registros y las reglas, conserva la bisección, la comparación de políticas y la prueba con `-O`. La transferencia está lograda cuando explicas qué dependía de los 602 registros inválidos del experimento y qué principio vale para cualquier frontera.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de por qué corregir en silencio oculta el defecto |
| corrección | bisección y recuentos reproducibles |
| diseño | política por frontera justificada |
| diagnóstico | bitácora con hipótesis rivales, prueba y regresión |
| incertidumbre | declaración de supuestos: un solo defecto, prueba determinista, datos sintéticos |
| reproducibilidad | versiones, semilla, comandos, salida y límites declarados |

## Fuentes

- [Git: git-bisect](https://git-scm.com/docs/git-bisect) — búsqueda del primer cambio defectuoso por bisección; autoridad: proyecto Git.
- [Python: pdb](https://docs.python.org/3/library/pdb.html) — depurador interactivo y `breakpoint()`; autoridad: Python Software Foundation.
- [Python: traceback](https://docs.python.org/3/library/traceback.html) — lectura y formato del rastro de una excepción; autoridad: Python Software Foundation.
- [Python: logging](https://docs.python.org/3/library/logging.html) — niveles, registradores y manejadores; autoridad: Python Software Foundation.
- [Python: sentencias simples (assert)](https://docs.python.org/3/reference/simple_stmts.html) — semántica de `assert`; autoridad: Python Software Foundation.
- [Python: opciones de línea de órdenes](https://docs.python.org/3/using/cmdline.html) — la opción `-O`; autoridad: Python Software Foundation.
- [Python: tutorial de errores y excepciones](https://docs.python.org/3/tutorial/errors.html) — `raise`, encadenado y `finally`; autoridad: Python Software Foundation.
- [Python: tracemalloc](https://docs.python.org/3/library/tracemalloc.html) — rastreo de asignaciones de memoria, útil para depurar retenciones; autoridad: Python Software Foundation.
- [Python: faulthandler](https://docs.python.org/3/library/faulthandler.html) — volcado del rastro ante fallos graves; autoridad: Python Software Foundation.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real. Los enlaces se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron.

## Límites y siguiente paso

Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se depuró un programa real, no se midió el costo de rechazar datos en un servicio ni se probó la depuración de código concurrente o de memoria. El bloque continúa con `SE-P05-C013`, que aplica la política de frontera al texto, las expresiones regulares y las fechas.

## Glosario

- **[bitácora de depuración](../../../glosario/entradas/b/bitacora-de-depuracion.md):** registro de síntoma, hipótesis, pruebas y causa de un defecto.
- **[bisección](../../../glosario/entradas/b/biseccion.md):** búsqueda que descarta la mitad del espacio en cada prueba.
- **[fallar rápido](../../../glosario/entradas/f/fallar-rapido.md):** detener el procesamiento en cuanto se detecta un dato inválido.
- **[programación defensiva](../../../glosario/entradas/p/programacion-defensiva.md):** diseñar comprobaciones y rechazos para que los datos rotos se descubran donde nacen.
- **[regresión](../../../glosario/entradas/r/regresion.md):** defecto que reaparece tras haberse corregido.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Bisección](../../../glosario/entradas/b/biseccion.md) · [Bitácora de depuración](../../../glosario/entradas/b/bitacora-de-depuracion.md) · [Defecto](../../../glosario/entradas/d/defecto.md) · [Fallar rápido](../../../glosario/entradas/f/fallar-rapido.md) · [Frontera](../../../glosario/entradas/f/frontera.md) · [Hipótesis refutable](../../../glosario/entradas/h/hipotesis-refutable.md) · [Invariante](../../../glosario/entradas/i/invariante.md) · [Programación defensiva](../../../glosario/entradas/p/programacion-defensiva.md) · [Prueba de regresión](../../../glosario/entradas/p/prueba-de-regresion.md) · [Regresión](../../../glosario/entradas/r/regresion.md) · [Reproducción mínima](../../../glosario/entradas/r/reproduccion-minima.md) · [Validar en la frontera](../../../glosario/entradas/v/validar-en-la-frontera.md).

---

[← SE-P05-C011 — Memoria, referencias y ciclo de vida de los valores](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c011-memoria-referencias-y-ciclo-de-vida-de-los-valores/README.md) · [↑ Parte 05](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P05-C012.html) · [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md)
