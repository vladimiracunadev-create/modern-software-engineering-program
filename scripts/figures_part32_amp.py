"""Figuras de las clases añadidas al bloque 32 (SE-P32-C011 a SE-P32-C014).

Las cifras salen de ``scripts/experiments_part32_amp.py`` (modelos sintéticos con semillas fijas, sin red real ni sistemas reales). Los recuentos
son idénticos en Windows y en Ubuntu bajo WSL2. Los tiempos se expresan en pasos de simulación, nunca en segundos.
"""
from __future__ import annotations

from figure_kit import Fig, grouped_bars
from figures_part07_a import bars

MODELO = "Modelo con supuestos del autor y semillas fijas (scripts/experiments_part32_amp.py); idéntico en Windows y Ubuntu (WSL2); no mide un sistema real."


# ---------------------------------------------------------------- SE-P32-C011 · Raft en la práctica
def raft_defectos() -> Fig:
    cats = ["Quórum de 2 en lugar de 3", "Sin comprobar el registro previo", "Voto sin comparar registros", "Acepta mensajes de un término viejo",
            "Voto sin persistir tras reiniciar", "Compromete entradas de un término viejo", "Raft correcto (sin defecto)"]
    return grouped_bars(
        "Ejecuciones de 100 en que una invariante de Raft se rompe, según el defecto introducido",
        "Barras agrupadas: con fallos normales, el quórum de 2 rompe una invariante en 78 de 100 ejecuciones, no comprobar el registro previo en 82, votar sin comparar registros en 65, aceptar mensajes de un término viejo en 9, y ni olvidar el voto tras reiniciar ni comprometer entradas de un término viejo en ninguna; con fallos de estrés las cifras son 75, 88, 67, 2, 0 y 0; el Raft correcto no rompe ninguna en ninguna de las dos configuraciones.",
        cats, [("Fallos normales", [78, 82, 65, 9, 0, 0, 0], "teal"), ("Fallos de estrés", [75, 88, 67, 2, 0, 0, 0], "coral")],
        unit="Ejecuciones con una violación (de 100)", horizontal=True, decimals=0, label_w=330, width=1060,
        note="Cuatro defectos se detectan casi siempre; los dos últimos (olvidar el voto y comprometer entradas de términos viejos) no se detectaron en 200 ejecuciones aleatorias porque exigen un calendario muy concreto de caídas y elecciones. Dónde deja de valer: un cero no prueba que el defecto sea inocuo, solo que estas 200 ejecuciones no lo alcanzaron; las invariantes comprobadas son cuatro y el modelo es del autor.",
        note_kind="gold", foot=MODELO)


def raft_ventana() -> Fig:
    items = [
        ("Ventana fija de 20 pasos", 200, "coral", "ninguna de 200 ejecuciones elige líder · 10 términos"),
        ("Ventana de 15 a 19 pasos", 52, "gold", "p95 de 52 pasos · mediana 21 · 1,38 términos"),
        ("Ventana de 15 a 29 pasos", 27, "teal", "p95 de 27 pasos · mediana 22 · 1,03 términos"),
        ("Ventana de 15 a 59 pasos", 38, "teal", "p95 de 38 pasos · mediana 26 · 1,00 términos"),
    ]
    return bars("Pasos hasta tener el primer líder, según la anchura de la ventana del tiempo de espera de elección (200 ejecuciones sin fallos)",
                "Barras con los pasos hasta el primer líder en 200 ejecuciones sin fallos: con una ventana fija de 20 pasos los cinco nodos se presentan a la vez, se reparten los votos y ninguna ejecución elige líder en 200 pasos (diez términos); con 15 a 19 pasos el percentil 95 es 52; con 15 a 29, 27; con 15 a 59, 38 pasos.",
                items, 0.9, "Si todos los nodos esperan lo mismo, se presentan a la vez y votan por sí mismos: ninguno alcanza mayoría y el proceso se repite cada término. Una ventana estrecha repite elecciones con frecuencia; una muy ancha retrasa la mediana (26 pasos). Dónde deja de valer: sin pérdida de mensajes y con relojes que arrancan a la vez, caso extremo a propósito; en un sistema real los relojes derivan.",
                label_w=250, width=1100, note_kind="gold", foot=MODELO)


def raft_ordenes() -> Fig:
    items = [
        ("Órdenes enviadas a un nodo que no era líder", 7287, "grey", "7 287 · redirigidas"),
        ("Órdenes enviadas a un nodo caído", 471, "grey", "471 · sin respuesta"),
        ("Órdenes aceptadas por un nodo que creía ser líder", 1242, "navy", "1 242"),
        ("… comprometidas y reconocidas al cliente", 1140, "teal", "1 140 · 91,8 %"),
        ("… aceptadas y nunca reconocidas", 102, "coral", "102 · 8,2 %"),
    ]
    return bars("Qué pasó con las órdenes de 100 ejecuciones con particiones, caídas y mensajes perdidos",
                "Barras: de las órdenes enviadas, 7 287 llegaron a un nodo que no era líder y fueron redirigidas y 471 a un nodo caído; 1 242 fueron aceptadas por un nodo que creía ser líder, de las cuales 1 140 se comprometieron y se reconocieron al cliente y 102 (8,2 por ciento) no se reconocieron nunca porque un líder obsoleto las aceptó sin poder comprometerlas.",
                items, 0.06, "Raft no promete que toda orden aceptada se comprometa: promete que lo reconocido no se pierde. Las 102 órdenes sin reconocer son lo que un cliente debe tratar como «desconocido» y reintentar con una clave de idempotencia. Dónde deja de valer: la proporción depende de la frecuencia de particiones del modelo (probabilidad de 0,012 por paso) y de enviar una orden cada 4 pasos a un nodo al azar.",
                label_w=420, width=1100, note_kind="teal", foot=MODELO)


def raft_lideres() -> Fig:
    items = [
        ("Pasos sin ningún líder vivo (de 36 000)", 11095, "coral", "11 095 · 30,8 %"),
        ("Pasos con un líder de término viejo (de 36 000)", 2978, "gold", "2 978 · 8,3 %"),
        ("Ejecuciones con un líder obsoleto (de 100)", 90, "gold", "90 de 100"),
        ("Ejecuciones con alguna violación (de 100)", 0, "teal", "0 de 100"),
    ]
    return bars("Disponibilidad y líderes obsoletos en 100 ejecuciones de 360 pasos con fallos",
                "Barras: en 100 ejecuciones de 360 pasos hubo 11 095 pasos sin ningún líder vivo (30,8 por ciento) y 2 978 pasos con un líder de término viejo (8,3 por ciento); 90 de las 100 ejecuciones tuvieron un líder obsoleto en algún momento y ninguna violó una invariante.",
                items, 0.03, "Hay momentos con dos nodos que se creen líderes (uno obsoleto) y el sistema sigue siendo seguro: el obsoleto no puede comprometer nada porque no reúne mayoría. La seguridad no se paga con ausencia de líderes obsoletos sino con que sean inofensivos. Dónde deja de valer: el 30,8 % mezcla caídas, particiones y elecciones del modelo; no es una disponibilidad medida de un producto.",
                label_w=420, width=1100, note_kind="gold", foot=MODELO)


# ---------------------------------------------------------------- SE-P32-C012 · CRDT y replicación sin coordinación
def crdt_perdidos() -> Fig:
    items = [
        ("Contador con último-escritor-gana, mensajes con pérdida y duplicados", 53.93, "coral", "53,93 % · 16 179 de 30 000"),
        ("El mismo contador sin pérdida ni duplicados de mensajes", 51.69, "coral", "51,69 %"),
        ("Contador G (un componente por réplica)", 0, "teal", "0 % · exacto en 300 de 300"),
    ]
    return bars("Incrementos perdidos al replicar un contador de 5 réplicas, de 30 000 incrementos en 300 ejecuciones",
                "Barras con el porcentaje de incrementos perdidos tras sincronizar del todo: un contador que guarda el valor con la marca de tiempo más alta pierde el 53,93 por ciento (16 179 de 30 000), el 51,69 por ciento incluso sin pérdida ni duplicados de mensajes; un contador G con un componente por réplica no pierde ninguno y acierta el total en las 300 ejecuciones.",
                items, 7.0, "Leer el valor, sumar uno y escribir hace que dos réplicas concurrentes escriban «el mismo siguiente número» y gane solo una. El contador G no sobrescribe: cada réplica solo aumenta su componente y la unión toma el máximo. Dónde deja de valer: el porcentaje depende de cuántas operaciones concurren entre sincronizaciones (3 por ronda y 5 réplicas); con una sola réplica que escribe, LWW no pierde nada.",
                label_w=570, width=1250, note_kind="teal", foot=MODELO)


def crdt_leyes() -> Fig:
    cats = ["Contador G (máximo por réplica)", "Contador con suma como unión", "LWW con empate por orden de llegada", "LWW con empate por mayor valor", "OR-Set (unión de etiquetas)"]
    return grouped_bars(
        "Estados aleatorios, de 2 000 por unión, en que se incumple una ley de la unión",
        "Barras agrupadas: la unión por máximo del contador G y la unión de etiquetas del OR-Set no incumplen ninguna ley en 2 000 pruebas; la suma como unión no es idempotente en 1 991 de 2 000; el último-escritor-gana que resuelve los empates por orden de llegada no es conmutativo en 390 de 2 000, y el que los resuelve por mayor valor no incumple ninguna.",
        cats, [("No conmutativa", [0, 0, 390, 0, 0], "teal"), ("No asociativa", [0, 0, 0, 0, 0], "gold"), ("No idempotente", [0, 1991, 0, 0, 0], "coral")],
        unit="Pruebas que fallan (de 2 000)", horizontal=True, decimals=0, label_w=330, width=1060,
        note="Conmutar, asociar y repetir son las tres leyes que hacen que el orden y los duplicados de los mensajes no importen. Una suma no es idempotente: recibir dos veces el mismo estado lo cuenta dos veces. Dónde deja de valer: se comprueban estados aleatorios pequeños; una prueba de leyes no es una demostración, y estas 2 000 muestras podrían no tocar un caso raro.",
        note_kind="gold", foot=MODELO)


def crdt_conjunto() -> Fig:
    items = [
        ("Ejecuciones en que LWW pierde un alta que el OR-Set conserva (de 500)", 349, "coral", "349 · 566 elementos"),
        ("Ejecuciones en que LWW ignora una baja que el OR-Set respeta (de 500)", 0, "teal", "0"),
        ("Ejecuciones en que las réplicas no convergen (LWW u OR-Set, de 500)", 0, "teal", "0"),
        ("Etiquetas eliminadas que el OR-Set conserva (acumuladas)", 5143, "gold", "5 143"),
        ("Etiquetas vivas del OR-Set (acumuladas)", 6788, "navy", "6 788"),
    ]
    return bars("Conjunto replicado de 3 réplicas: último-escritor-gana por elemento frente a un conjunto de observado-y-eliminado (OR-Set)",
                "Barras: en 500 ejecuciones de 40 operaciones, el último-escritor-gana por elemento pierde un alta que el OR-Set conserva en 349 ejecuciones (566 elementos) y nunca ignora una baja; ninguna de las dos estructuras deja de converger; para ello el OR-Set guarda 5 143 etiquetas eliminadas junto a 6 788 vivas.",
                items, 0.045, "El OR-Set quita solo las altas que la baja había visto, así que un alta concurrente sobrevive; LWW deja que gane la marca más alta. Ambos convergen: el desacuerdo no es de convergencia sino de intención. El OR-Set paga con metadatos que crecen. Dónde deja de valer: «alta perdida» se mide contra la semántica del OR-Set, que es una elección, no la verdad; la poda de etiquetas exige saber qué vieron todas las réplicas.",
                label_w=570, width=1200, note_kind="gold", foot=MODELO)


def crdt_saldo() -> Fig:
    items = [
        ("Contador PN: ejecuciones con saldo final negativo (de 1 000)", 587, "coral", "587"),
        ("Cupos locales: ejecuciones con saldo final negativo (de 1 000)", 0, "teal", "0"),
        ("Contador PN: retiros aceptados", 3023, "navy", "3 023"),
        ("Cupos locales: retiros aceptados", 1219, "navy", "1 219"),
        ("Cupos locales: retiros rechazados aunque el saldo global alcanzaba", 3114, "gold", "3 114"),
    ]
    return bars("Invariante «el saldo no es negativo» con un contador PN y con cupos locales, en 1 000 ejecuciones",
                "Barras: con un contador PN y 100 unidades de saldo repartidas entre tres réplicas, 587 de 1 000 ejecuciones terminan con saldo negativo y se aceptan 3 023 retiros; con un cupo local fijo por réplica ninguna termina negativa, pero se aceptan solo 1 219 retiros y se rechazan 3 114 que el saldo global habría cubierto.",
                items, 0.1, "Un CRDT converge pero no impide que dos réplicas acepten, cada una por su lado, retiros que juntos sobrepasan el saldo. Repartir cupos devuelve la invariante a cambio de rechazar peticiones legítimas: es coordinación por adelantado. Dónde deja de valer: los montos (20 a 60) y las frecuencias de sincronización son supuestos; un cupo se puede reasignar entre réplicas, lo que reduce los rechazos pero reintroduce coordinación.",
                label_w=550, width=1150, note_kind="gold", foot=MODELO)


# ---------------------------------------------------------------- SE-P32-C013 · Transacciones distribuidas y 2PC
def tpc_puntos() -> Fig:
    cats = ["Antes de enviar «preparar»", "Tras preparar a uno", "Tras preparar a dos", "Tras preparar a todos", "Votos recogidos, sin decisión", "Decisión registrada, sin enviar",
            "Decisión enviada a uno", "… y ese participante también cae", "Decisión enviada a dos", "… y uno de ellos también cae"]
    duda = [0, 4, 6, 7, 7, 7, 6, 6, 4, 4]
    bloq = [0, 0, 0, 1, 1, 1, 0, 2, 0, 4]
    return grouped_bars(
        "Combinaciones de votos, de 8, en que algún participante queda en duda o bloqueado, según dónde cae el coordinador",
        "Barras agrupadas con las combinaciones de votos de tres participantes (de 8) en que alguno queda en duda sin cooperar y en que alguno sigue bloqueado tras preguntar a los demás: cero antes de preparar; entre cuatro y siete en duda entre la preparación y el envío de la decisión; uno bloqueado cuando todos votaron sí y el coordinador cae antes de enviar la decisión; y hasta cuatro cuando además cae un participante que ya conocía la decisión.",
        cats, [("En duda (sin cooperar)", duda, "gold"), ("Bloqueado tras cooperar", bloq, "coral")],
        unit="Combinaciones de votos (de 8)", horizontal=True, decimals=0, label_w=340, width=1080,
        note="Ningún escenario deja el resultado no atómico (0 de 88): 2PC mantiene la atomicidad a costa de bloquear. Con todos los votos en sí y el coordinador caído antes de enviar la decisión, los participantes preparados no pueden decidir solos ni entre ellos. Dónde deja de valer: se enumeran las caídas de un solo coordinador y, en dos puntos, de un participante; con particiones de red o varios fallos simultáneos hay más casos.",
        note_kind="gold", foot=MODELO)


def tpc_cerrojos() -> Fig:
    items = [
        ("2PC: pasos de cerrojo en tres participantes", 380384, "coral", "380 384"),
        ("Saga: pasos de cerrojo (una transacción local por paso)", 60000, "teal", "60 000"),
        ("2PC: cerrojo más largo sobre una fila", 1000, "coral", "1 000 pasos"),
        ("Saga: cerrojo más largo sobre una fila", 1, "teal", "1 paso"),
    ]
    return bars("Pasos durante los que se retiene un cerrojo en 20 000 transacciones de tres participantes",
                "Barras: con 2PC, 20 000 transacciones retienen cerrojos 380 384 pasos en total y el cerrojo más largo sobre una fila dura 1 000 pasos cuando el coordinador cae; con sagas, donde cada paso confirma localmente, son 60 000 pasos y como mucho 1 paso por fila.",
                items, 0.0011, "Un 2PC sano retiene un cerrojo 4 pasos por participante, pero el 1 % de caídas del coordinador deja a 90 transacciones bloqueadas hasta 1 000 pasos. La saga no retiene cerrojos entre pasos: lo que cambia es la visibilidad (figura siguiente). Dónde deja de valer: 4 pasos por ronda, recuperación de 100 a 1 000 pasos y caída del 1 % son supuestos; la escala de la barra de 1 paso es simbólica.",
                label_w=460, width=1150, note_kind="gold", foot=MODELO)


def tpc_saga() -> Fig:
    items = [
        ("2PC: transacciones con algún participante en duda (de 20 000)", 186, "gold", "186"),
        ("2PC: transacciones bloqueadas tras cooperar", 90, "coral", "90"),
        ("2PC: transacciones nuevas que esperaron por un cerrojo ajeno", 984, "coral", "984"),
        ("Saga: lecturas que vieron un estado intermedio", 4703, "gold", "4 703"),
        ("Saga: compensaciones ejecutadas", 1232, "navy", "1 232"),
        ("Saga: compensaciones agotadas (requieren una persona)", 11, "coral", "11"),
    ]
    return bars("Qué cuesta cada enfoque: esperas con 2PC, estado intermedio visible y compensaciones con sagas",
                "Barras: con 2PC, 186 de 20 000 transacciones tienen algún participante en duda, 90 siguen bloqueadas tras preguntar a los demás y 984 transacciones nuevas esperan por un cerrojo; con sagas no hay esperas, pero 4 703 lecturas ven un estado intermedio, se ejecutan 1 232 compensaciones y 11 agotan sus tres intentos y requieren a una persona.",
                items, 0.1, "2PC convierte el fallo en espera; la saga lo convierte en estados intermedios visibles y en código de compensación que puede fallar. Ninguno da aislamiento gratis. Dónde deja de valer: los fallos de negocio del 3 %, la compensación que falla el 20 % y el 10 % de lecturas conflictivas son supuestos del autor; el resultado compara mecanismos, no productos.",
                label_w=510, width=1200, note_kind="gold", foot=MODELO)


def tpc_sin_preparar() -> Fig:
    items = [
        ("Aplicar «confirmar» sin fase de preparación: combinaciones de votos no atómicas", 75, "coral", "6 de 8 · 75 %"),
        ("2PC: escenarios no atómicos, caídas incluidas", 0, "teal", "0 de 88 · 0 %"),
    ]
    return bars("Porcentaje de casos con confirmaciones parciales: confirmar sin preparar frente a 2PC",
                "Barras: si el coordinador manda confirmar a tres participantes sin preguntarles antes si pueden, 6 de las 8 combinaciones de éxito y fallo local (75 por ciento) dejan a unos confirmados y a otros no; con 2PC ninguno de los 88 escenarios enumerados, caídas del coordinador incluidas, deja un resultado no atómico.",
                items, 5.0, "La fase de preparación existe para que nadie confirme hasta que todos hayan prometido poder hacerlo; el precio es la espera de la figura de cerrojos. Dónde deja de valer: la enumeración supone participantes que cumplen su promesa de preparar y registros duraderos; un participante que miente o pierde su registro rompe la atomicidad.",
                label_w=650, width=1250, note_kind="teal", foot=MODELO)


# ---------------------------------------------------------------- SE-P32-C014 · Linealizabilidad
def lin_historias() -> Fig:
    return grouped_bars(
        "Historias de 1 500 por almacén que el verificador declara no linealizables y que detecta una comprobación débil",
        "Barras agrupadas: en 1 500 historias por almacén, el almacén correcto produce 0 no linealizables; las lecturas viejas, 962; las escrituras perdidas, 21; y el cerebro dividido, 404; una comprobación débil que solo mira si cada lectura devuelve algún valor escrito no detecta ninguna en ningún almacén.",
        ["Almacén correcto", "Lecturas viejas (20 %)", "Escrituras perdidas (4 %)", "Cerebro dividido"],
        [("Verificador de linealizabilidad", [0, 962, 21, 404], "teal"), ("Comprobación débil (valor escrito alguna vez)", [0, 0, 0, 0], "coral")],
        unit="Historias no linealizables detectadas (de 1 500)", decimals=0, plot_h=280, width=1000,
        note="Todos los valores leídos fueron escritos alguna vez, de modo que la comprobación débil lo acepta todo; lo que falla es el orden. El almacén correcto da 0 en 1 500: es la prueba de que el verificador no inventa fallos. Dónde deja de valer: las historias son sintéticas (5 clientes, 6 operaciones) y los almacenes defectuosos son modelos propios, no un sistema real.",
        note_kind="gold", foot=MODELO)


def lin_efectivos() -> Fig:
    return grouped_bars(
        "Historias con una anomalía realmente ocurrida y las que el verificador declara no linealizables",
        "Barras agrupadas: con lecturas viejas, 1 406 de 1 500 historias contienen una lectura que devolvió un valor distinto del actual y 962 se declaran no linealizables; con escrituras perdidas, 580 contienen una escritura perdida y solo 21 se declaran no linealizables; con cerebro dividido, 1 494 usaron la copia separada y 404 se declaran no linealizables.",
        ["Lecturas viejas", "Escrituras perdidas", "Cerebro dividido"],
        [("Historias con la anomalía ocurrida", [1406, 580, 1494], "gold"), ("Declaradas no linealizables", [962, 21, 404], "coral")],
        unit="Historias (de 1 500)", decimals=0, plot_h=280, width=960,
        note="Una anomalía ocurrida no siempre es observable: una escritura perdida que otra escritura posterior tapa, o un valor viejo que coincide con el actual, no deja huella en la historia. Por eso un verificador que no encuentra nada tras pocas historias no demuestra nada. Dónde deja de valer: la proporción depende del volumen de escrituras, de cuántas lecturas siguen y de la duración de cada operación del modelo.",
        note_kind="gold", foot=MODELO)


def lin_coste() -> Fig:
    return grouped_bars(
        "Nodos explorados por historia según el número de clientes concurrentes, con y sin memoria de estados visitados (media de 100 historias)",
        "Barras agrupadas en escala logarítmica con los nodos explorados de media: con 2 clientes (8 operaciones) 9,4 con y sin memoria; con 4, 24,4 y 27,8; con 6, 116,1 y 827,9; con 8, 845,2 y 5 776,9; con 10 clientes (40 operaciones), 2 770,1 con memoria y 10 759,4 sin memoria, que además agota el tope de 20 000 nodos en 46 de 100 historias.",
        ["2 clientes (8 ops)", "4 (16 ops)", "6 (24 ops)", "8 (32 ops)", "10 (40 ops)"],
        [("Con memoria de estados visitados", [9.4, 24.4, 116.1, 845.2, 2770.1], "teal"), ("Sin memoria (tope de 20 000)", [9.4, 27.8, 827.9, 5776.9, 10759.4], "coral")],
        unit="Nodos explorados de media", log=True, decimals=1, plot_h=280, width=1000,
        note="El costo crece de forma exponencial con la concurrencia, no con la longitud: 8 operaciones por 5 clientes cuestan mucho menos que 4 por 10. La memoria de (operaciones ya colocadas, valor del registro) lo reduce hasta 7,1 veces con 6 clientes y evita el tope en 46 historias de 100. Dónde deja de valer: la media sin memoria está truncada en 20 000 nodos, así que subestima el costo real; y son nodos de esta implementación, no tiempo.",
        note_kind="gold", foot=MODELO)


def lin_sin_respuesta() -> Fig:
    return grouped_bars(
        "Nodos explorados según la proporción de operaciones sin respuesta (300 historias de 6 clientes y 5 operaciones)",
        "Barras agrupadas con los nodos explorados de media y máximos para 0, 5, 15 y 30 por ciento de operaciones sin respuesta: medias de 132,2, 158,3, 129,6 y 97,2; máximos de 950, 1 530, 2 841 y 1 437; no crecen de forma sistemática porque las lecturas sin respuesta se descartan y quedan menos operaciones.",
        ["0 %", "5 %", "15 %", "30 %"],
        [("Nodos medios", [132.2, 158.3, 129.6, 97.2], "teal"), ("Nodos máximos", [950, 1530, 2841, 1437], "coral")],
        unit="Nodos explorados", decimals=1, plot_h=260, width=960,
        note="Una escritura sin respuesta puede haberse aplicado o no, y el verificador debe probar ambas posibilidades; pero el modelo también descarta las lecturas que no respondieron, y los dos efectos se compensan. Dónde deja de valer: con más escrituras sin respuesta y más operaciones por cliente el costo sube; esta figura no prueba que las operaciones indeterminadas sean baratas.",
        note_kind="gold", foot=MODELO)


FIGURES = {
    "se-p32-c011-ejecuciones-con-violacion-por-defecto.svg": raft_defectos,
    "se-p32-c011-pasos-hasta-el-primer-lider-segun-la-ventana.svg": raft_ventana,
    "se-p32-c011-ordenes-aceptadas-reconocidas-y-redirigidas.svg": raft_ordenes,
    "se-p32-c011-pasos-sin-lider-y-con-lider-obsoleto.svg": raft_lideres,
    "se-p32-c012-incrementos-perdidos-con-lww-y-contador-g.svg": crdt_perdidos,
    "se-p32-c012-leyes-de-la-union-incumplidas.svg": crdt_leyes,
    "se-p32-c012-conjunto-lww-frente-a-or-set.svg": crdt_conjunto,
    "se-p32-c012-saldo-negativo-con-contador-pn-y-cupos.svg": crdt_saldo,
    "se-p32-c013-participantes-en-duda-segun-el-punto-de-caida.svg": tpc_puntos,
    "se-p32-c013-pasos-de-cerrojo-con-2pc-y-con-saga.svg": tpc_cerrojos,
    "se-p32-c013-esperas-frente-a-estados-intermedios.svg": tpc_saga,
    "se-p32-c013-confirmar-sin-preparar-frente-a-2pc.svg": tpc_sin_preparar,
    "se-p32-c014-historias-no-linealizables-por-almacen.svg": lin_historias,
    "se-p32-c014-anomalias-ocurridas-y-detectadas.svg": lin_efectivos,
    "se-p32-c014-nodos-explorados-segun-los-clientes.svg": lin_coste,
    "se-p32-c014-nodos-segun-las-operaciones-sin-respuesta.svg": lin_sin_respuesta,
}
