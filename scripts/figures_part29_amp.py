"""Figuras de las clases añadidas al bloque 29 (SE-P29-C011 a SE-P29-C014).

Las cifras salen de ``scripts/experiments_part29_amp.py`` (modelos y datos sintéticos con semillas fijas). Los recuentos lógicos son idénticos
en Windows (CPython 3.12.9, SQLite 3.45.3) y en Ubuntu bajo WSL2 (CPython 3.12.3, SQLite 3.45.1).
"""
from __future__ import annotations

from functools import lru_cache

from figure_kit import Fig, fmt_es, grouped_bars, line_chart
from figures_part07_a import bars

import experiments_part29_amp as ex

MODELO = "Datos sintéticos con semilla fija (scripts/experiments_part29_amp.py); recuentos idénticos en Windows y Ubuntu (WSL2); no son tiempos de reloj."


@lru_cache(maxsize=None)
def _almacenamiento():
    return {"btree": ex.exp_btree(), "lsm": ex.exp_lsm(), "wal": ex.exp_wal()}


@lru_cache(maxsize=None)
def _consultas():
    return {d["experimento"]: d for d in ex.exp_consultas()}


@lru_cache(maxsize=None)
def _series():
    return {d["experimento"]: d for d in ex.exp_series()}


@lru_cache(maxsize=None)
def _recuperacion():
    return {d["experimento"]: d for d in ex.exp_recuperacion()}


def _escala(valores, label_w: float, width: int) -> float:
    return (width - label_w - 150) / max(valores)


def _n(v: float) -> str:
    return fmt_es(v, 0) if float(v).is_integer() else fmt_es(v)


# ---------------------------------------------------------------- SE-P29-C011 · almacenamiento interno
def alm_escritura_btree() -> Fig:
    b = _almacenamiento()["btree"]["resultados"]
    cats = ["Cada operación", "Cada 100 operaciones", "Cada 1 000 operaciones", "Cada 10 000 operaciones"]
    claves = ["1", "100", "1000", "10000"]
    return grouped_bars(
        "Bytes escritos a disco por cada byte que el usuario inserta en un B+tree, según cada cuánto se vuelcan las páginas",
        "Barras agrupadas con los bytes escritos por byte de usuario al insertar 50 000 registros de 100 bytes en páginas de 4 096 bytes: con inserciones en orden aleatorio, 43,9 si cada operación vuelca sus páginas, 38,8 cada 100, 22,7 cada 1 000 y 4,4 cada 10 000; con claves crecientes, 43,0, 1,9, 1,1 y 1,0.",
        cats,
        [("Claves en orden aleatorio", [b["aleatorio"]["con_punto_de_control"][c] for c in claves], "coral"),
         ("Claves crecientes", [b["creciente"]["con_punto_de_control"][c] for c in claves], "teal")],
        unit="Bytes escritos por byte de usuario", decimals=1, plot_h=260, width=960,
        note="Volcar la página en cada operación cuesta 4 096 bytes por cada 100 que se insertan (43,9 y 43,0). Agrupar operaciones ayuda poco con claves aleatorias, porque cada una toca una hoja distinta (4,4 con 10 000), y mucho con claves crecientes, porque todas caen en la misma hoja (1,9 con 100). Dónde deja de valer: no cuenta el registro de escritura anticipada ni el sistema de archivos, y el tamaño de página (4 096 B) y de registro (100 B) son supuestos.",
        note_kind="gold", foot=MODELO)


def alm_altura() -> Fig:
    a = _almacenamiento()["btree"]["altura_segun_fanout_n50000"]
    items = [(f"Hasta {k} hijos por nodo interno", v, "teal" if v <= 3 else "coral", f"{v} páginas por búsqueda") for k, v in a.items()]
    return bars("Páginas leídas para localizar una clave entre 50 000, según cuántos hijos caben en un nodo interno",
                "Barras con la altura del árbol, que es el número de páginas que lee una búsqueda: 8 con 4 hijos por nodo, 4 con 16 y 3 con 64, 256 y 1 024 hijos.",
                items, _escala([8], 300, 960), "Cuadruplicar el número de hijos por nodo quita niveles solo al principio: de 4 a 16 se pasa de 8 a 4 páginas, y de 64 en adelante la altura se queda en 3 porque la raíz ya distingue todas las hojas. Dónde deja de valer: con hojas de 40 registros y 50 000 claves; con mil millones de claves la altura de un árbol de 256 hijos sería 5 o 6, cifra que esta medida no verifica.",
                label_w=300, width=960, note_kind="teal", foot=MODELO)


def alm_lsm_amplificacion() -> Fig:
    l = _almacenamiento()["lsm"]["resultados"]
    p = ["escalonada", "por_niveles"]
    return grouped_bars(
        "Entradas escritas y guardadas por cada entrada que el usuario escribe, con dos políticas de compactación de un LSM",
        "Barras agrupadas: con compactación escalonada, cada put escribe 2,60 entradas a disco (3,60 con registro de escritura) y se guardan 1,71 entradas por clave viva; con una sola corrida por nivel, 6,74 (7,74 con registro) y 1,31.",
        ["Compactación escalonada (4 corridas por nivel)", "Una corrida por nivel (factor 10)"],
        [("Amplificación de escritura", [l[x]["amplificacion_de_escritura"] for x in p], "coral"),
         ("Amplificación de escritura con registro (WAL)", [l[x]["con_wal"] for x in p], "gold"),
         ("Amplificación de espacio", [l[x]["amplificacion_de_espacio"] for x in p], "teal")],
        unit="Entradas por entrada de usuario (o por clave viva)", decimals=2, plot_h=260, width=980,
        note="La política que reescribe menos (escalonada) deja más copias viejas sin fusionar: guarda 36 923 entradas para 21 606 claves vivas. La que mantiene una corrida por nivel ahorra espacio (28 315) y lecturas, pero reescribe cada entrada unas 6,7 veces. Dónde deja de valer: 50 000 escrituras sobre 25 000 claves, sin borrados ni lecturas concurrentes; con otro patrón de claves el reparto cambia.",
        note_kind="gold", foot=MODELO)


def alm_lsm_lecturas() -> Fig:
    l = _almacenamiento()["lsm"]["resultados"]
    cats = ["Escalonada, clave ausente", "Escalonada, clave presente", "Por niveles, clave ausente", "Por niveles, clave presente"]
    ks = [("escalonada", "ausentes"), ("escalonada", "presentes"), ("por_niveles", "ausentes"), ("por_niveles", "presentes")]
    return grouped_bars(
        "Corridas consultadas por búsqueda en un LSM, con y sin filtro de Bloom",
        "Barras agrupadas: buscar una clave ausente consulta 5,0 corridas sin filtro y 0,05 con filtro de Bloom en la política escalonada, y 2,0 y 0,02 con una corrida por nivel; buscar una clave presente consulta 3,53 y 1,04 en la escalonada y 1,62 y 1,01 por niveles.",
        cats,
        [("Sin filtro", [l[a][f"{b}_sin_filtro"]["corridas_por_busqueda"] for a, b in ks], "coral"),
         ("Con filtro de Bloom (10 bits por clave)", [l[a][f"{b}_con_filtro"]["corridas_por_busqueda"] for a, b in ks], "teal")],
        unit="Corridas consultadas por búsqueda", decimals=2, horizontal=True, label_w=270, width=1000,
        note="Sin filtro, una clave ausente obliga a mirar todas las corridas (5 y 2); con un filtro de 10 bits por clave casi ninguna se consulta, a cambio de 1,25 bytes por clave guardada. Una clave presente cuesta una corrida con el filtro. Dónde deja de valer: el filtro mide falsos positivos con claves distintas y repartidas; sobre rangos o prefijos no ayuda, y su memoria crece con el número de claves.",
        note_kind="teal", foot=MODELO)


def alm_wal() -> Fig:
    p = _almacenamiento()["wal"]["politicas"]
    n = ["sin_wal", "fsync_cada_commit", "fsync_cada_10", "fsync_cada_100"]
    cats = [f"Sin registro ({p[n[0]]['fsync_totales']} sincronizaciones)", f"Cada commit ({_n(p[n[1]]['fsync_totales'])} sincronizaciones)",
            f"Cada 10 ({p[n[2]]['fsync_totales']})", f"Cada 100 ({p[n[3]]['fsync_totales']})"]
    return grouped_bars(
        "Confirmaciones perdidas tras 200 caídas simuladas de 2 000 commits, según cuándo se sincroniza el registro",
        "Barras agrupadas con las confirmaciones perdidas en 200 caídas: sin registro, 499 de media y 991 como máximo; con sincronización en cada commit, 0 y 0; cada 10 commits, 2,7 y 9; cada 100, 25,2 y 87. Si se confirma solo después de sincronizar, la pérdida es 0 en todos.",
        cats,
        [("Pérdida media", [p[x]["perdidas_con_ack_al_apendizar_media"] for x in n], "gold"),
         ("Pérdida máxima", [p[x]["perdidas_con_ack_al_apendizar_max"] for x in n], "coral")],
        unit="Confirmaciones perdidas por caída", decimals=1, plot_h=260, width=980,
        note="Agrupar sincronizaciones reduce su número (2 000, 200, 20) a cambio de poder perder, como máximo, los commits confirmados desde la última; si la aplicación confirma solo tras sincronizar (confirmación de grupo), no pierde ninguno y el costo es que algunos esperan hasta 99 commits. Dónde deja de valer: el modelo supone que el disco respeta la sincronización; un disco que miente sobre ella invalida la garantía.",
        note_kind="gold", foot=MODELO)


# ---------------------------------------------------------------- SE-P29-C012 · consultas y planes
def con_predicados() -> Fig:
    f = _consultas()["sargable"]["filas_por_consulta"]
    items = []
    etiquetas = ["estudiante_id = 1234", "estudiante_id + 0 = 1234", "CAST(estudiante_id AS TEXT) = '1234'",
                 "substr(curso,1,3) = 'MAT'", "curso LIKE 'MAT%'", "curso >= 'MAT' AND curso < 'MAU'"]
    for e, r in zip(etiquetas, f):
        items.append((e, r["pasos"], "teal" if r["plan"].startswith("SEARCH") else "coral", f"{_n(r['pasos'])} · {r['plan'].split(' ')[0]}"))
    return grouped_bars(
        "Pasos de la máquina virtual de SQLite para contar filas con seis formas de escribir un predicado, sobre 50 000 filas indexadas",
        "Barras horizontales en escala logarítmica con los pasos de SQLite: 37 para una igualdad directa, 200 022 si se suma cero a la columna, 200 021 si se convierte a texto, 210 018 con substr, 210 016 con LIKE 'MAT%' y 30 027 con un rango equivalente; las cuatro formas que aplican una función o LIKE recorren el índice entero.",
        [i[0] for i in items], [("Pasos (escala logarítmica)", [i[1] for i in items], "navy")],
        unit="Pasos de la máquina virtual", horizontal=True, log=True, decimals=0, label_w=300, width=1040,
        note="Los seis predicados devuelven lo mismo, pero solo la igualdad y el rango permiten buscar en el índice (SEARCH); los demás lo recorren entero (SCAN). La diferencia entre 37 y 200 022 pasos es de más de cinco mil veces. Dónde deja de valer: los pasos dependen de la versión de SQLite (3.45); LIKE puede usar un índice si la columna se declara con COLLATE NOCASE o case_sensitive_like está activa, lo que esta medida no probó.",
        note_kind="gold", foot=MODELO)


def con_sesgo() -> Fig:
    d = _consultas()["estadisticas"]
    return grouped_bars(
        "Pasos de SQLite para sumar las notas de las entregas «enviadas» (90 %) y de las «anuladas» (0,5 %) con y sin usar el índice",
        "Barras agrupadas: para las enviadas, el índice usa 224 728 pasos (con y sin ANALYZE) y recorrer la tabla, 239 898; para las anuladas, el índice usa 1 393 pasos y recorrer la tabla, 150 564. El plan no cambió después de ANALYZE.",
        ["estado = 'enviada' (44 943 filas)", "estado = 'anulada' (276 filas)"],
        [("Plan elegido por SQLite (con índice, antes y después de ANALYZE)", [d["con_analyze"][0]["pasos"], d["con_analyze"][1]["pasos"]], "teal"),
         ("Recorrer la tabla (NOT INDEXED)", [d["sin_usar_el_indice"][0]["pasos"], d["sin_usar_el_indice"][1]["pasos"]], "coral")],
        unit="Pasos de la máquina virtual", decimals=0, plot_h=260, width=1000,
        note="El índice sobre estado es decisivo para el 0,5 % y casi indiferente para el 90 %, pero el planificador elige el mismo plan para ambos: sqlite_stat1 guarda «50000 16667», una media de 16 667 filas por valor que no distingue un valor frecuente de uno raro. Dónde deja de valer: los pasos no distinguen lecturas aleatorias de secuenciales, que es lo que más separa un plan de otro en un disco; ANALYZE con STAT4 (otra compilación) sí guarda la distribución y no se probó.",
        note_kind="gold", foot=MODELO)


def con_paginacion() -> Fig:
    p = _consultas()["paginacion"]["paginas"]
    return line_chart(
        "Pasos de SQLite para leer una página de 20 filas, con OFFSET y con el último identificador visto",
        "Líneas con los pasos para leer la página 1, 10, 100 y 200: con OFFSET crecen de 173 a 893, 8 093 y 16 093; con una condición sobre el último identificador se mantienen en 156.",
        [("OFFSET", [(x["pagina"], x["pasos_offset"]) for x in p], "coral"), ("Condición sobre el último id (keyset)", [(x["pagina"], x["pasos_keyset"]) for x in p], "teal")],
        x_label="Número de página (20 filas por página)", y_label="Pasos de la máquina virtual", x_ticks=[(1, "1"), (10, "10"), (100, "100"), (200, "200")],
        y_ticks=[0, 4000, 8000, 12000, 16000], point_labels="all", decimals=0, plot_h=300,
        note="OFFSET descarta filas leyéndolas: la página 200 cuesta unas 93 veces la primera. La condición sobre el último id entra en el índice por (estado, id) y cuesta lo mismo en cualquier página. Dónde deja de valer: la paginación por clave no permite saltar a la página 150 sin haber visto la 149 y exige un orden total y estable; con 4 781 filas «revisadas» la diferencia es pequeña frente a la que habría con millones.",
        note_kind="teal", foot=MODELO)


def con_uniones() -> Fig:
    a = _consultas()["uniones"]["algoritmos"]
    items = [("Bucles anidados, sin índice", a["bucles_anidados_comparaciones"], "coral", f"{_n(a['bucles_anidados_comparaciones'])} comparaciones"),
             ("Tabla hash (construir con 100 y sondear 50 000)", a["tabla_hash_operaciones"], "gold", f"{_n(a['tabla_hash_operaciones'])} operaciones"),
             ("Bucle con búsqueda en un índice ordenado", a["bucle_con_indice_comparaciones"], "teal", f"{_n(a['bucle_con_indice_comparaciones'])} comparaciones")]
    return grouped_bars(
        "Operaciones para unir 100 estudiantes con 50 000 entregas con tres algoritmos, en escala logarítmica",
        "Barras horizontales en escala logarítmica: 5 000 000 comparaciones con bucles anidados, 50 100 operaciones con una tabla hash y 2 587 comparaciones con búsqueda en un índice ordenado; los tres devuelven 987 coincidencias.",
        [i[0] for i in items], [("Operaciones lógicas (escala logarítmica)", [i[1] for i in items], "navy")],
        unit="Operaciones", horizontal=True, log=True, decimals=0, label_w=330, width=1040,
        note="Con pocas filas de un lado y un índice del otro, el algoritmo con índice gana por dos órdenes de magnitud; sin índice, la tabla hash cuesta lo que cuesta leer la tabla grande una vez. SQLite con índice en entregas.estudiante_id usó 18 175 pasos y sin él 251 001. Dónde deja de valer: son recuentos de operaciones en Python, no los de SQLite, y con 100 filas contra 50 000 la ventaja del índice es máxima; si ambos lados fueran grandes y el resultado casi total, la tabla hash o una ordenación ganarían.",
        note_kind="gold", foot=MODELO)


# ---------------------------------------------------------------- SE-P29-C013 · series temporales y búsqueda
def ser_compresion() -> Fig:
    s = _series()["compresion"]["series"]
    tipos = [("contador", "Contador regular"), ("medidor", "Medidor con ruido"), ("irregular", "Tiempos irregulares (±3 s)"), ("aleatorio", "Valores aleatorios")]
    return grouped_bars(
        "Bytes por punto de una serie temporal según el formato y la regularidad de los datos",
        "Barras agrupadas con los bytes por punto: sin comprimir 16 en las cuatro series; con deltas en bytes de longitud variable, 2,00 en el contador, 2,00 en el medidor, 2,00 con tiempos irregulares y 3,98 con valores aleatorios; con deltas de deltas en el tiempo, 1,14, 1,15, 2,05 y 3,13.",
        [t[1] for t in tipos],
        [("Crudo (marca de tiempo y valor de 8 bytes)", [s[t[0]]["crudo_bytes_por_punto"] for t in tipos], "grey"),
         ("Deltas en bytes de longitud variable", [s[t[0]]["delta_varint_bytes_por_punto"] for t in tipos], "gold"),
         ("Delta de delta en bits para el tiempo y delta para el valor", [s[t[0]]["delta_de_delta_bits_mas_valores_delta"] for t in tipos], "teal")],
        unit="Bytes por punto", decimals=2, plot_h=270, width=1000,
        note="La compresión por deltas vive de la regularidad: con tiempos exactos cada 10 s, el delta de delta es cero y el tiempo cuesta 0,14 bytes por punto; con ±3 s de jitter cuesta 1,05; con valores aleatorios el valor domina (2,98). Todas las series se recuperaron bit a bit. Dónde deja de valer: son 10 000 puntos de series inventadas; los datos reales con saltos, reinicios de contador o valores en coma flotante comprimen distinto.",
        note_kind="gold", foot=MODELO)


def ser_cardinalidad() -> Fig:
    c = _series()["cardinalidad"]["series"]
    items = [(k, v["series_observadas"], "teal" if v["series_observadas"] < 5000 else "coral", f"{_n(v['series_observadas'])} de {_n(v['series_posibles'])} posibles") for k, v in c.items()]
    return grouped_bars(
        "Series temporales distintas que crean 100 000 eventos según las etiquetas que se usen, en escala logarítmica",
        "Barras horizontales en escala logarítmica con las series observadas: 20 por endpoint, 60 con el estado, 3 000 con el curso, 11 306 con el método y 99 838 al añadir el estudiante, de 60 000 000 posibles.",
        [i[0] for i in items], [("Series observadas (escala logarítmica)", [i[1] for i in items], "navy")],
        unit="Series distintas", horizontal=True, log=True, decimals=0, label_w=300, width=1040,
        note="Cada etiqueta multiplica el número posible de series por sus valores distintos; al añadir el estudiante (5 000 valores) casi cada evento crea una serie nueva: con 100 bytes por serie, el índice pasa de 293 KiB a casi 10 MiB solo en metadatos. Dónde deja de valer: los 100 bytes por serie son un supuesto, y los eventos son uniformes; el tráfico real repite combinaciones y crea menos series que este reparto.",
        note_kind="gold", foot=MODELO)


def ser_picos() -> Fig:
    v = _series()["resumenes"]["picos_vistos"]
    items = [("Datos crudos cada 10 s", v["crudo"], "teal", "40 de 40"), ("Resumen de 1 min: máximo", v["minuto_maximo"], "teal", "40 de 40"),
             ("Resumen de 1 h: máximo", v["hora_maximo"], "gold", "35 ventanas"), ("Resumen de 1 min: promedio", v["minuto_promedio"], "coral", "0 de 40"),
             ("Resumen de 1 h: promedio", v["hora_promedio"], "coral", "0 de 40")]
    return bars("Picos de 10 veces el nivel normal que sigue viendo cada resumen, de 40 planteados en siete días",
                "Barras con las ventanas que superan el umbral de 60 cuando hay 40 picos de 200 sobre un nivel de 20: los datos crudos y el máximo por minuto ven 40, el máximo por hora ve 35 ventanas (algunos picos comparten hora) y el promedio por minuto o por hora no ve ninguno.",
                items, _escala([40], 300, 960), "Un promedio por minuto de seis muestras convierte un pico de 200 en 50 y queda por debajo del umbral de 60: el resumen más común es el que oculta el incidente. Conservar también el máximo (o un percentil) lo mantiene visible. Dónde deja de valer: picos de una sola muestra de 10 s sobre ruido pequeño; un incidente más largo o más fuerte sí lo vería el promedio.",
                label_w=300, width=960, note_kind="gold", foot=MODELO)


def ser_busqueda() -> Fig:
    e = _series()["busqueda"]["estrategias"]
    ks = [("token_exacto", "Token exacto"), ("minusculas_sin_tildes", "Minúsculas y sin tildes"), ("raiz_de_6_letras", "Raíz de 6 letras"), ("raiz_de_5_letras", "Raíz de 5 letras")]
    return grouped_bars(
        "Recuperación y precisión al buscar «entrega» en 3 000 comentarios con cuatro normalizaciones",
        "Barras agrupadas en porcentaje: el token exacto recupera el 14,4 % de los 291 documentos con precisión del 100 %; minúsculas y sin tildes, el 39,9 % con el 100 %; la raíz de 6 letras, el 100 % con el 100 %; la raíz de 5 letras recupera el 100 % pero con una precisión del 10,2 %, porque devuelve 2 844 documentos.",
        [k[1] for k in ks],
        [("Recuperación (documentos pertinentes hallados)", [round(e[k[0]]["recuperacion"] * 100, 1) for k in ks], "teal"),
         ("Precisión (devueltos que son pertinentes)", [round(e[k[0]]["precision"] * 100, 1) for k in ks], "gold")],
        unit="Porcentaje", decimals=1, plot_h=260, width=980,
        note="Normalizar más recupera más, hasta que el corte de la raíz junta «entrega» con «entre», una preposición presente en casi todos los comentarios: la recuperación sube al 100 % y la precisión cae al 10,2 %. Dónde deja de valer: el corpus es inventado y las formas de «entrega» las fijó el autor; un lematizador real y un corpus real darían otras cifras.",
        note_kind="gold", foot=MODELO)


# ---------------------------------------------------------------- SE-P29-C014 · recuperación a un punto en el tiempo
def rec_copias() -> Fig:
    v = _recuperacion()["pitr_frecuencia_de_copias"]["variantes"]
    etiquetas = {1000: "Solo la copia inicial", 250: "Una copia cada 250 transacciones", 50: "Una copia cada 50 transacciones"}
    items = [(f"{etiquetas[x['copia_base_cada']]} ({x['copias_hasta_el_lsn_999']} copias, {_n(x['bytes_de_copias'])} B)", x["transacciones_a_repetir"],
              "coral" if x["transacciones_a_repetir"] > 500 else ("gold" if x["transacciones_a_repetir"] > 100 else "teal"), f"{x['transacciones_a_repetir']} a repetir") for x in v]
    return bars("Transacciones que hay que repetir para llegar al LSN 699 según la frecuencia de las copias base",
                "Barras con las transacciones a repetir sobre la copia base más reciente: 699 con solo la copia inicial (1 copia, 8 192 bytes), 199 con una copia cada 250 (4 copias, 69 632 bytes) y 49 con una cada 50 (20 copias, 413 696 bytes).",
                items, _escala([699], 470, 1100), "Cada copia más cuesta almacenamiento y acorta la repetición: pasar de 699 a 49 transacciones multiplica los bytes de copias por unos 50. La elección depende de cuánto tiempo puede tardar la recuperación frente a cuánto cuesta guardar copias. Dónde deja de valer: es una base de 200 a 900 filas; el tiempo de repetir una transacción en una base real depende de su tamaño y no se midió.",
                label_w=470, width=1100, note_kind="gold", foot=MODELO)


def rec_segmentos() -> Fig:
    s = _recuperacion()["pitr_segmentos"]["segmento_de_k_transacciones"]
    cats = ["Cada transacción (segmentos de 1)", "Segmentos de 16 transacciones", "Segmentos de 128 transacciones"]
    return grouped_bars(
        "Transacciones confirmadas que no llegan al archivo si el servidor y su disco se pierden, según el tamaño del segmento archivado",
        "Barras agrupadas con las transacciones perdidas en 200 caídas simuladas: 0 de media y 0 como máximo con segmentos de 1; 8,0 y 15 con segmentos de 16; 65,1 y 126 con segmentos de 128.",
        cats, [("Pérdida media", [s[k]["transacciones_perdidas_media"] for k in ("1", "16", "128")], "gold"), ("Pérdida máxima", [s[k]["maximo"] for k in ("1", "16", "128")], "coral")],
        unit="Transacciones perdidas", decimals=1, plot_h=260, width=980,
        note="Un archivo que envía solo segmentos completos pierde, en el peor caso, un segmento menos una transacción: el objetivo de punto de recuperación es el tamaño del segmento (o el plazo tras el que se fuerza el envío). Dónde deja de valer: modela una caída uniforme; un archivo en un disco que falla junto con el principal, o un envío continuo, cambia el resultado.",
        note_kind="gold", foot=MODELO)


def rec_archivo_roto() -> Fig:
    r = _recuperacion()["pitr_archivo_roto"]
    items = [("Archivo íntegro", 699, "teal", "llega al 699 (objetivo)"),
             ("Bit alterado en la transacción 450", r["bit_alterado_en_la_450"]["llega_hasta"], "gold", f"llega al {r['bit_alterado_en_la_450']['llega_hasta']}"),
             ("Falta el tramo 301 a 400", r["falta_el_tramo_301_a_400"]["llega_hasta"], "coral", f"llega al {r['falta_el_tramo_301_a_400']['llega_hasta']}")]
    return bars("Último LSN al que llega la recuperación si el archivo de transacciones tiene un bit alterado o un tramo ausente (objetivo: 699)",
                "Barras con el último LSN alcanzado: 699 con el archivo íntegro, 449 con un bit alterado en la transacción 450 y 300 si falta el tramo del 301 al 400.",
                items, _escala([699], 330, 1000), "La repetición se detiene en la primera transacción dudosa (suma de comprobación incorrecta o número que no continúa) porque lo que viene después puede depender de ella: se pierden 250 y 399 transacciones válidas, y el sistema lo dice en vez de aplicar un estado a medias. Dónde deja de valer: la suma CRC32 detecta alteraciones accidentales, no manipulaciones intencionadas; un archivo completo pero con transacciones forjadas pasaría.",
                label_w=330, width=1000, note_kind="gold", foot=MODELO)


def rec_reloj() -> Fig:
    v = _recuperacion()["pitr_marca_de_tiempo"]["variantes"]
    return line_chart(
        "Último LSN al que se recupera al pedir «un segundo antes del borrado» con el reloj de quien pide adelantado o atrasado",
        "Línea con el último LSN alcanzado según el desfase del reloj en segundos: 685 con -40, 694 con -10, 699 con 0, 703 con +10 y 713 con +40; con +10 y +40 la recuperación ya incluye el borrado de la transacción 700 y deja la tabla en 2 y 8 filas.",
        [("LSN alcanzado", [(x["desfase_del_reloj_s"], x["llega_hasta_lsn"]) for x in v], "navy")],
        x_label="Desfase del reloj de quien da la hora (segundos)", y_label="LSN al que llega la recuperación",
        x_ticks=[(-40, "-40"), (-10, "-10"), (0, "0"), (10, "+10"), (40, "+40")], y_ticks=[680, 690, 700, 710],
        hlines=[(699.5, "borrado en el LSN 700")], point_labels="all", decimals=0, y_zero=False, plot_h=300,
        note="Un reloj atrasado hace perder transacciones válidas (14 con -40 s) y uno adelantado deja entrar el borrado: con +10 s, tres transacciones después del accidente (una cada 2,97 s de media) ya lo incluyen. Pedir el LSN o el identificador de la transacción evita el problema. Dónde deja de valer: el desfase es constante aquí; un reloj real deriva y las transacciones llegan a ritmos irregulares.",
        note_kind="teal", foot=MODELO)


FIGURES = {
    "se-p29-c011-bytes-escritos-por-byte-de-usuario.svg": alm_escritura_btree,
    "se-p29-c011-paginas-leidas-segun-el-numero-de-hijos.svg": alm_altura,
    "se-p29-c011-amplificacion-de-escritura-y-espacio-lsm.svg": alm_lsm_amplificacion,
    "se-p29-c011-corridas-consultadas-con-y-sin-filtro.svg": alm_lsm_lecturas,
    "se-p29-c011-confirmaciones-perdidas-segun-el-fsync.svg": alm_wal,
    "se-p29-c012-pasos-segun-la-forma-del-predicado.svg": con_predicados,
    "se-p29-c012-pasos-segun-el-sesgo-del-valor.svg": con_sesgo,
    "se-p29-c012-pasos-de-la-paginacion.svg": con_paginacion,
    "se-p29-c012-operaciones-segun-el-algoritmo-de-union.svg": con_uniones,
    "se-p29-c013-bytes-por-punto-segun-el-formato.svg": ser_compresion,
    "se-p29-c013-series-segun-las-etiquetas.svg": ser_cardinalidad,
    "se-p29-c013-picos-que-ve-cada-resumen.svg": ser_picos,
    "se-p29-c013-recuperacion-y-precision-de-la-busqueda.svg": ser_busqueda,
    "se-p29-c014-transacciones-a-repetir-segun-la-copia-base.svg": rec_copias,
    "se-p29-c014-transacciones-perdidas-segun-el-segmento.svg": rec_segmentos,
    "se-p29-c014-lsn-alcanzado-con-un-archivo-roto.svg": rec_archivo_roto,
    "se-p29-c014-lsn-alcanzado-segun-el-desfase-del-reloj.svg": rec_reloj,
}
