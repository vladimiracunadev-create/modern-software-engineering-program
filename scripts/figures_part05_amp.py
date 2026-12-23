"""Figuras de las clases añadidas al bloque 05 (SE-P05-C011 a SE-P05-C015).

Las cifras salen de ``scripts/experiments_part05_amp.py`` (datos sintéticos, modelos con supuestos del autor, semillas fijas, recuentos sin
tiempos). Los recuentos son idénticos en Windows (CPython 3.12.9) y en Ubuntu bajo WSL2 (CPython 3.12.3).
"""
from __future__ import annotations

from figure_kit import Fig, grouped_bars
from figures_part07_a import bars

MODELO = "Datos sintéticos y modelos con supuestos del autor (scripts/experiments_part05_amp.py); recuentos idénticos en Windows y Ubuntu (WSL2); no son mediciones de un sistema real."


# ---------------------------------------------------------------- SE-P05-C011 · Memoria, referencias y ciclo de vida
def mem_alias() -> Fig:
    return grouped_bars(
        "Celdas que cambian al escribir un 1 en una sola celda de una matriz n × n",
        "Barras agrupadas con las celdas que valen 1 tras escribir una sola: con [[0]*n]*n cambian 2, 4, 8 y 16 celdas para n de 2, 4, 8 y 16 porque hay una sola fila compartida; con una fila propia por posición cambia 1 celda en todos los casos.",
        ["n = 2", "n = 4", "n = 8", "n = 16"],
        [("[[0]*n]*n (una fila repetida)", [2, 4, 8, 16], "coral"), ("[[0]*n for _ in range(n)] (fila propia)", [1, 1, 1, 1], "teal")],
        unit="Celdas con valor 1", decimals=0, plot_h=260, width=960,
        note="La multiplicación repite la referencia a la misma lista, no la lista: la matriz tiene una sola fila distinta (id único) y la escritura aparece en las n filas. La comprensión crea n filas distintas. Dónde deja de valer: con valores inmutables (enteros, cadenas) repetir la referencia es inofensivo; el problema aparece solo cuando el elemento repetido es mutable.",
        note_kind="gold", foot=MODELO)


def mem_vivos() -> Fig:
    items = [
        ("Sin ciclo, tras soltar la referencia", 0, "teal", "0 de 1 000"),
        ("Con ciclo, recolector cíclico desactivado", 1000, "coral", "1 000 de 1 000"),
        ("Con ciclo, tras gc.collect()", 0, "teal", "0 de 1 000"),
        ("Retenidos por una lista fuerte", 1000, "coral", "1 000 de 1 000"),
        ("Tras vaciar esa lista", 0, "teal", "0 de 1 000"),
    ]
    return bars("Objetos que siguen vivos tras soltar sus nombres, según quién los retiene",
                "Barras con los objetos vivos de 1 000 en cinco situaciones: sin ciclo ninguno sigue vivo; en un ciclo con el recolector cíclico desactivado siguen vivos los 1 000; tras gc.collect() ninguno; mientras una lista los retiene siguen los 1 000 y al vaciar la lista ninguno.",
                items, 0.4, "Contar referencias basta para liberar un objeto sin ciclos, pero dos objetos que se apuntan entre sí mantienen vivos a ambos hasta que el recolector cíclico los encuentre; una lista que guarda referencias fuertes retiene tanto como un ciclo. Dónde deja de valer: es el comportamiento de CPython con recuento de referencias; otras implementaciones liberan en otros momentos.",
                label_w=470, width=1040, note_kind="gold", foot=MODELO)


def mem_copias() -> Fig:
    items = [
        ("Asignación (otro nombre para la misma lista)", 1000, "coral", "1 000"),
        ("Copia superficial dict(r)", 1000, "coral", "1 000"),
        ("Copia profunda copy.deepcopy", 0, "teal", "0"),
    ]
    return bars("Registros copiados que cambian cuando se modifica el original (de 1 000 registros con una lista anidada)",
                "Barras con los registros de 1 000 cuya copia cambió al añadir un elemento a la lista anidada del original: 1 000 con la asignación, 1 000 con la copia superficial y 0 con la copia profunda.",
                items, 0.4, "La copia superficial duplica el diccionario pero comparte la lista que contiene; solo la copia profunda separa también lo anidado. Dónde deja de valer: la copia profunda cuesta tiempo y memoria proporcionales a todo lo alcanzable y falla con objetos que no se pueden copiar (conexiones, cerrojos).",
                label_w=500, width=1060, note_kind="gold", foot=MODELO)


# ---------------------------------------------------------------- SE-P05-C012 · Depuración y programación defensiva
def dep_biseccion() -> Fig:
    return grouped_bars(
        "Pruebas necesarias para encontrar el único cambio defectuoso en un historial de n cambios (escala logarítmica)",
        "Barras agrupadas en escala logarítmica con las pruebas necesarias para n de 16, 64, 256, 1 024 y 4 096 cambios: la búsqueda lineal necesita de media 8,5, 32,5, 128,5, 512,5 y 2 048,5 y como máximo n; la bisección necesita siempre 4, 6, 8, 10 y 12.",
        ["16", "64", "256", "1 024", "4 096"],
        [("Lineal, media", [8.5, 32.5, 128.5, 512.5, 2048.5], "coral"), ("Lineal, máximo", [16, 64, 256, 1024, 4096], "gold"), ("Bisección, máximo", [4, 6, 8, 10, 12], "teal")],
        unit="Pruebas (escala logarítmica)", log=True, decimals=1, plot_h=280, width=980,
        note="Cada prueba descarta la mitad del historial, de modo que el costo crece con el logaritmo de n: cuadruplicar el historial añade solo dos pruebas. Dónde deja de valer: supone un único cambio defectuoso, un historial lineal y una prueba determinista; con un fallo intermitente o varios defectos la bisección converge a un lugar equivocado.",
        note_kind="gold", foot=MODELO)


def dep_tuberia() -> Fig:
    items = [
        ("Registros con valor inválido (nulo o fuera de rango)", 602, "grey", "602"),
        ("Silencioso: salidas erróneas sin aviso", 601, "coral", "601"),
        ("Estricto: registros rechazados con mensaje", 602, "gold", "602"),
        ("Estricto: salidas erróneas", 0, "teal", "0"),
    ]
    return bars("Qué ocurre con 2 000 registros de los que 602 tienen un valor inválido",
                "Barras con 2 000 registros sintéticos, 602 con un valor nulo o fuera de rango: la tubería silenciosa deja salir 601 resultados erróneos sin aviso; la estricta rechaza 602 con un mensaje y no produce ningún resultado erróneo.",
                items, 0.6, "Corregir en silencio convierte un dato roto en un resultado plausible y equivocado que se descubre lejos de su origen; rechazar en la frontera lo hace visible donde nació. Los 601 frente a 602 se deben a un registro cuyo valor roto coincidió por azar con el correcto. Dónde deja de valer: rechazar todo es inadmisible si el servicio debe seguir con datos parciales; entonces se aísla y se cuenta lo rechazado.",
                label_w=470, width=1040, note_kind="gold", foot=MODELO)


def dep_assert() -> Fig:
    return grouped_bars(
        "Entradas inválidas rechazadas (de 6) con assert y con raise, en ejecución normal y con python -O",
        "Barras agrupadas con las entradas inválidas rechazadas de 6: en ejecución normal tanto assert como raise rechazan las 6; con python -O assert rechaza 0 y raise sigue rechazando 6.",
        ["Ejecución normal", "python -O"],
        [("Validar con assert", [6, 0], "coral"), ("Validar con raise", [6, 6], "teal")],
        unit="Entradas rechazadas (de 6)", decimals=0, plot_h=250, width=900,
        note="Con -O Python elimina las sentencias assert: una validación escrita así desaparece en el modo optimizado. Una comprobación que protege datos de fuera va con raise; assert queda para invariantes internos del programador. Dónde deja de valer: solo se probó la bandera -O de CPython; PYTHONOPTIMIZE y otras implementaciones se documentan aparte.",
        note_kind="gold", foot=MODELO)


# ---------------------------------------------------------------- SE-P05-C013 · Texto, regex, fechas y zonas
def tex_regex() -> Fig:
    return grouped_bars(
        "Pasos de retroceso para rechazar «a»×n con (a+)+b y con a+b (escala logarítmica)",
        "Barras agrupadas en escala logarítmica con los pasos de un modelo de retroceso ingenuo: para n de 4, 8, 12, 16 y 20 el patrón anidado (a+)+b necesita 23, 383, 6 143, 98 303 y 1 572 863 pasos; el patrón a+b necesita 9, 17, 25, 33 y 41.",
        ["n = 4", "n = 8", "n = 12", "n = 16", "n = 20"],
        [("(a+)+b", [23, 383, 6143, 98303, 1572863], "coral"), ("a+b", [9, 17, 25, 33, 41], "teal")],
        unit="Pasos del modelo (escala logarítmica)", log=True, decimals=0, plot_h=280, width=980,
        note="Cada cuatro caracteres más multiplican por 16 los pasos del patrón anidado, porque hay una forma distinta de repartir las a entre grupos; el patrón plano crece en 8. Dónde deja de valer: son pasos de un modelo escrito por el autor, no tiempo ni pasos del motor re de Python, que puede optimizar algunos casos.",
        note_kind="gold", foot=MODELO)


def tex_unicode() -> Fig:
    return grouped_bars(
        "Mismas 12 palabras con acento escritas de dos maneras, antes y después de normalizar a NFC",
        "Barras agrupadas: sin normalizar, 0 de 12 pares son iguales con ==, 0 de 12 palabras se encuentran con in dentro de la otra forma y la expresión \\w+ produce 24 tokens para 12 palabras; tras normalizar a NFC son 12 iguales, 12 encontradas y 12 tokens.",
        ["Pares iguales con == (de 12)", "Palabras halladas con in (de 12)", "Tokens de \\w+ (esperados: 12)"],
        [("Formas mezcladas NFC y NFD", [0, 0, 24], "coral"), ("Tras normalizar a NFC", [12, 12, 12], "teal")],
        unit="Recuento", decimals=0, plot_h=260, width=980,
        note="Un acento puede ser un solo punto de código (72 en total para las 12 palabras en NFC) o una letra más una marca combinante (84 en NFD, 96 bytes UTF-8 frente a 84): el texto se ve igual y no compara igual. La marca no cuenta como carácter de palabra, de ahí los 24 tokens. Dónde deja de valer: NFC no resuelve todo; 'ß' y las mayúsculas (casefold) son otro problema, y el idioma o la configuración regional importan.",
        note_kind="gold", foot=MODELO)


def tex_fechas() -> Fig:
    return grouped_bars(
        "Veinte horas locales de la madrugada en Europe/Madrid en dos noches de 2026: únicas, inexistentes y ambiguas",
        "Barras agrupadas con 20 horas locales (de 00:00 a 04:45 cada 15 minutos): el 29 de marzo de 2026, 16 son únicas y 4 inexistentes; el 25 de octubre de 2026, 16 son únicas y 4 ambiguas.",
        ["29 de marzo de 2026", "25 de octubre de 2026"],
        [("Únicas", [16, 16], "teal"), ("Inexistentes", [4, 0], "coral"), ("Ambiguas", [0, 4], "gold")],
        unit="Horas locales (de 20)", decimals=0, plot_h=250, width=920,
        note="En el cambio de primavera las 02:00–02:45 no existen; en el de otoño se viven dos veces. De los 365 días de 2026, 363 duran 24 horas, uno 23 y otro 25. Dónde deja de valer: es una sola zona y un solo año con la base de zonas horarias del sistema; las reglas de otras zonas cambian por decreto y exigen mantener la base actualizada.",
        note_kind="gold", foot=MODELO)


# ---------------------------------------------------------------- SE-P05-C014 · Tipos algebraicos y genéricos
def tip_estados() -> Fig:
    return grouped_bars(
        "Estados que el tipo permite construir frente a los que tienen sentido",
        "Barras agrupadas: un pedido con cuatro banderas booleanas permite 16 combinaciones y solo 5 tienen sentido; un resultado con las banderas «ok», «hay valor» y «hay error» permite 8 combinaciones y solo 2 tienen sentido.",
        ["Pedido con 4 banderas", "Resultado con 3 banderas"],
        [("Combinaciones representables", [16, 8], "coral"), ("Combinaciones válidas", [5, 2], "teal")],
        unit="Combinaciones", decimals=0, plot_h=250, width=900,
        note="Cada bandera independiente duplica los estados posibles; las reglas del dominio dejan pocos. Un tipo suma (una de varias variantes, cada una con sus datos) solo permite construir los válidos. Dónde deja de valer: las reglas del pedido son un modelo del autor; en un dominio sin restricciones entre campos no hay estados imposibles que eliminar.",
        note_kind="gold", foot=MODELO)


def tip_exhaustividad() -> Fig:
    items = [
        ("Eventos de la variante añadida (Reembolsado)", 410, "grey", "410 de 2 000"),
        ("Cadena if: tratados mal en silencio", 410, "coral", "410"),
        ("match con assert_never: errores ruidosos", 410, "gold", "410"),
        ("match con assert_never: erróneos en silencio", 0, "teal", "0"),
    ]
    return bars("Al añadir una variante nueva a un tipo suma, qué ocurre con los eventos que la usan",
                "Barras con 2 000 eventos sintéticos de los que 410 son de la variante añadida: la cadena de if los trata como si no hicieran nada en 410 casos y el saldo sale 3 720 en lugar de −380; el match con assert_never lanza un error en esos 410 y ninguno se trata mal en silencio.",
                items, 0.9, "El if con valor por defecto acepta la variante nueva sin avisar; el match que cierra con assert_never falla en el primer evento (y un verificador estático lo señala antes de ejecutar). Dónde deja de valer: sin un verificador estático el error aparece en ejecución, no al editar; y un caso por defecto legítimo (ignorar lo desconocido) a veces es la decisión correcta.",
                label_w=480, width=1060, note_kind="gold", foot=MODELO)


def tip_genericos() -> Fig:
    items = [
        ("Valores str guardados en una lista anotada list[int]", 489, "coral", "489 de 1 000"),
        ("Errores de ejecución lanzados por esa anotación", 0, "teal", "0"),
    ]
    return bars("Una anotación genérica no se comprueba en ejecución: 1 000 valores mezclados en list[int]",
                "Barras con 1 000 valores, mitad enteros y mitad cadenas aproximadamente, añadidos a una lista anotada list[int]: 489 son cadenas y Python no lanza ningún error; la anotación solo la usa un verificador estático.",
                items, 0.7, "Los parámetros de tipo se borran: list[int] y list[str] son la misma clase en ejecución, isinstance(x, list[int]) lanza TypeError y Caja[int]('texto') se crea sin queja. Dónde deja de valer: con un verificador estático (mypy, pyright), que no se ejecutó aquí, las 489 asignaciones se marcan antes de ejecutar; los valores que llegan de fuera exigen validación explícita.",
                label_w=500, width=1060, note_kind="gold", foot=MODELO)


# ---------------------------------------------------------------- SE-P05-C015 · Concurrencia elemental
def con_entrelazados() -> Fig:
    return grouped_bars(
        "Valor final de un contador con dos hilos que hacen 2 incrementos cada uno: 70 entrelazados sin cerrojo, 6 con cerrojo",
        "Barras agrupadas con los entrelazados de 70 posibles según el valor final del contador (esperado: 4): sin cerrojo 32 terminan en 2, 32 en 3 y 6 en 4; con el incremento protegido por un cerrojo, los 6 posibles terminan en 4.",
        ["Final 2", "Final 3", "Final 4 (correcto)"],
        [("Sin cerrojo (70 entrelazados)", [32, 32, 6], "coral"), ("Con cerrojo (6 entrelazados)", [0, 0, 6], "teal")],
        unit="Entrelazados", decimals=0, plot_h=260, width=940,
        note="Leer y escribir son dos pasos: si ambos hilos leen antes de que alguno escriba, un incremento se pierde. Solo 6 de los 70 órdenes salen bien. Dónde deja de valer: es un modelo exhaustivo con pasos atómicos, no una ejecución en hilos reales; allí la probabilidad de cada orden no es uniforme y un fallo puede no aparecer en muchas ejecuciones.",
        note_kind="gold", foot=MODELO)


def con_bloqueo() -> Fig:
    return grouped_bars(
        "Ejecuciones completas y bloqueadas de dos hilos que toman dos cerrojos, según el orden en que los toman",
        "Barras agrupadas con las ejecuciones posibles de dos hilos: con órdenes opuestos hay 6 ejecuciones, 4 completas y 2 que se bloquean; con el mismo orden hay 2 ejecuciones y ninguna se bloquea.",
        ["Órdenes opuestos (A y B / B y A)", "Mismo orden (A y B / A y B)"],
        [("Completas", [4, 2], "teal"), ("Bloqueadas", [2, 0], "coral")],
        unit="Ejecuciones posibles", decimals=0, plot_h=250, width=920,
        note="El bloqueo exige que cada hilo tenga un cerrojo y espere el del otro; imponer un orden global de adquisición lo hace imposible. Dónde deja de valer: el modelo tiene dos hilos y dos cerrojos; con más piezas, cerrojos implícitos o esperas por red el orden global es más difícil de mantener.",
        note_kind="gold", foot=MODELO)


def con_asyncio() -> Fig:
    return grouped_bars(
        "Tres tareas de asyncio con cuatro pasos cada una: ceder en cada paso o no ceder nunca",
        "Barras agrupadas con la racha máxima de pasos seguidos de una misma tarea y los cambios de tarea: cediendo en cada paso la racha es 1 y hay 11 cambios; sin ceder la racha es 4 y hay 2 cambios.",
        ["Cede en cada paso (await)", "No cede (sin await)"],
        [("Racha máxima de una tarea", [1, 4], "teal"), ("Cambios de tarea (de 11 posibles)", [11, 2], "gold")],
        unit="Recuento", decimals=0, plot_h=250, width=920,
        note="asyncio es cooperativo: una tarea solo se interrumpe en un await; un bloque largo sin await retiene el hilo y las demás esperan sus cuatro pasos enteros. Dónde deja de valer: un solo hilo no protege de las esperas largas ni aprovecha varios núcleos, y el orden mostrado es el de este planificador y esta versión.",
        note_kind="gold", foot=MODELO)


def con_cola() -> Fig:
    items = [
        ("Cola sin límite: profundidad máxima", 10, "coral", "10 elementos"),
        ("Cola con límite de 2: profundidad máxima", 2, "teal", "2 elementos"),
    ]
    return bars("Cola entre un productor de 10 elementos y un consumidor que cede en cada uno",
                "Barras con la profundidad máxima de la cola: sin límite llega a 10 elementos antes de que el consumidor actúe; con un límite de 2 el productor espera y la cola no pasa de 2.",
                items, 30, "El límite hace que el productor espere cuando el consumidor no da abasto: la memoria queda acotada y la lentitud se propaga hacia atrás en lugar de acumularse. Dónde deja de valer: son 10 elementos y un consumidor; la profundidad útil depende del costo de cada elemento y del retraso que se tolere.",
                label_w=470, width=1040, note_kind="gold", foot=MODELO)


FIGURES = {
    "se-p05-c011-celdas-que-cambian-al-escribir-una.svg": mem_alias,
    "se-p05-c011-objetos-vivos-tras-soltar-las-referencias.svg": mem_vivos,
    "se-p05-c011-registros-afectados-por-tipo-de-copia.svg": mem_copias,
    "se-p05-c012-pruebas-para-encontrar-el-cambio-defectuoso.svg": dep_biseccion,
    "se-p05-c012-salidas-erroneas-segun-la-politica.svg": dep_tuberia,
    "se-p05-c012-entradas-rechazadas-con-assert-y-raise.svg": dep_assert,
    "se-p05-c013-pasos-de-retroceso-de-un-patron-anidado.svg": tex_regex,
    "se-p05-c013-palabras-iguales-antes-y-despues-de-normalizar.svg": tex_unicode,
    "se-p05-c013-horas-locales-inexistentes-y-ambiguas.svg": tex_fechas,
    "se-p05-c014-estados-representables-y-validos.svg": tip_estados,
    "se-p05-c014-eventos-tratados-mal-al-anadir-una-variante.svg": tip_exhaustividad,
    "se-p05-c014-valores-aceptados-por-una-anotacion-generica.svg": tip_genericos,
    "se-p05-c015-valor-final-segun-el-entrelazado.svg": con_entrelazados,
    "se-p05-c015-ejecuciones-bloqueadas-segun-el-orden-de-cerrojos.svg": con_bloqueo,
    "se-p05-c015-rachas-y-cambios-de-tarea-en-asyncio.svg": con_asyncio,
    "se-p05-c015-profundidad-de-la-cola-con-y-sin-limite.svg": con_cola,
}
