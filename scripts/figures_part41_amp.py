"""Figuras de las clases añadidas al bloque 41 (SE-P41-C011 a SE-P41-C014).

Las cifras salen de ``scripts/experiments_part41_amp.py`` (modelos sintéticos con semillas fijas, sin servicios ni personas reales). Los recuentos
son idénticos en Windows (CPython 3.12.9) y en Ubuntu bajo WSL2 (CPython 3.12.3).
"""
from __future__ import annotations

from functools import lru_cache

from figure_kit import Fig, grouped_bars
from figures_part07_a import bars

import experiments_part41_amp as ex

MODELO = "Modelo con supuestos del autor y semilla fija (scripts/experiments_part41_amp.py); idéntico en Windows y Ubuntu (WSL2); no es una medición de un servicio ni de personas."


def n(v) -> str:
    return f"{v:,}".replace(",", " ") if isinstance(v, int) else str(v).replace(".", ",")


@lru_cache(maxsize=None)
def otel():
    return ex.exp_otel()


@lru_cache(maxsize=None)
def costo():
    return ex.exp_costo()


@lru_cache(maxsize=None)
def toil():
    return ex.exp_toil()


@lru_cache(maxsize=None)
def guardias():
    return ex.exp_guardias()


# ---------------------------------------------------------------- SE-P41-C011 · OpenTelemetry en la práctica
def ot_propagacion() -> Fig:
    p = otel()["propagacion"]
    a, b = p["sin_instrumentar_cola"], p["cola_con_traceparent_en_mensaje"]
    return grouped_bars(
        "Trazas completas y trazas rotas de 20 000 peticiones según si la cola propaga el contexto",
        f"Barras agrupadas con 20 000 peticiones por una cadena de seis spans con una cola en medio: si la cola no lleva el traceparent en el mensaje hay {n(a['trazas_completas'])} trazas completas y {n(a['trazas_rotas'])} rotas, con {n(a['fragmentos_por_peticion_media'])} fragmentos por petición; si el productor lo inyecta y el consumidor lo extrae hay {n(b['trazas_completas'])} completas y {n(b['trazas_rotas'])} rotas, con {n(b['fragmentos_por_peticion_media'])} fragmentos.",
        ["La cola no propaga el contexto", "La cola lleva el traceparent en el mensaje"],
        [("Trazas completas", [a["trazas_completas"], b["trazas_completas"]], "teal"), ("Trazas rotas", [a["trazas_rotas"], b["trazas_rotas"]], "coral")],
        unit="Peticiones (de 20 000)", decimals=0, plot_h=260, width=960,
        note=f"Las fronteras síncronas ya propagaban (99 %); la cola no, y bastó para que ninguna traza llegara entera. Con la cola instrumentada quedan {n(b['trazas_rotas'])} rotas por las demás fronteras (el 97 % de la notificación y el 99 % del resto). Dónde deja de valer: las probabilidades de propagación son supuestos del autor, no la medición de un sistema.",
        note_kind="gold", foot=MODELO)


def ot_muestreo() -> Fig:
    m = otel()["muestreo"]
    c, t, d = m["cabeza_10pct"], m["cola_con_enrutado_por_traza"], m["cola_sin_enrutado_por_traza"]
    return grouped_bars(
        "Errores y trazas lentas que quedan guardados con la traza completa según la política de muestreo",
        f"Barras agrupadas: de {m['errores']} errores y {m['lentas']} trazas lentas en 20 000 peticiones, el muestreo por cabeza del 10 % guarda {c['errores_vistos']} errores y {c['lentas_vistas']} lentas; el muestreo por cola con enrutado por identificador de traza guarda {t['errores_vistos']} y {t['lentas_vistas']}; el muestreo por cola con cuatro recolectores sin enrutado guarda {d['errores_con_traza_completa']} y ninguna, porque ninguna traza llega con sus seis spans.",
        ["Cabeza al 10 %", "Cola con enrutado por traza", "Cola sin enrutado por traza"],
        [("Errores con traza completa (de %d)" % m["errores"], [c["errores_vistos"], t["errores_vistos"], d["errores_con_traza_completa"]], "coral"),
         ("Lentas con traza completa (de %d)" % m["lentas"], [c["lentas_vistas"], t["lentas_vistas"], 0], "gold")],
        unit="Trazas completas guardadas", decimals=0, plot_h=260, width=960,
        note=f"La cola decide con el resultado a la vista y guarda todo lo malo con {n(t['spans_guardados'])} spans, menos de la mitad de los {n(c['spans_guardados'])} de la cabeza. Sin enrutado por traza, cada recolector solo ve parte: guarda {n(d['spans_guardados'])} spans y {d['errores_con_traza_incompleta']} errores quedan en fragmentos. Dónde deja de valer: 1 % de errores, 2 % de lentas y cuatro recolectores son supuestos; la cola exige memoria para esperar a cada traza y no se midió.",
        note_kind="gold", foot=MODELO)


def ot_cardinalidad() -> Fig:
    c = otel()["cardinalidad"]
    items = [("Ruta plantilla, método y estado", c["series_con_ruta_plantilla"], "teal", f"{c['series_con_ruta_plantilla']} series"),
             ("URL cruda con el identificador", c["series_con_url_cruda"], "coral", f"{n(c['series_con_url_cruda'])} series"),
             ("Ruta plantilla más identificador de usuario", c["series_con_plantilla_y_usuario"], "coral", f"{n(c['series_con_plantilla_y_usuario'])} series")]
    return bars("Series distintas que generan 20 000 peticiones según el atributo usado como dimensión",
                f"Barras con el número de series distintas de una métrica derivada de spans: con la ruta como plantilla {c['series_con_ruta_plantilla']}; con la URL cruda {n(c['series_con_url_cruda'])}; con la ruta plantilla y el identificador de usuario {n(c['series_con_plantilla_y_usuario'])}, casi una serie por petición.",
                items, 0.025, f"La plantilla acota las series por construcción (6 rutas por 2 métodos por 5 estados, de las que aparecen 60); un identificador las acerca a una por petición. Dónde deja de valer: los 400 000 identificadores y los 9 000 usuarios son supuestos; en un servicio real las series dependen de su tráfico.",
                label_w=380, width=1040, note_kind="gold", foot=MODELO)


# ---------------------------------------------------------------- SE-P41-C012 · Costo y capacidad de la observabilidad
def co_series() -> Fig:
    s = costo()["series"]
    nombres = list(s)
    items = []
    for k in nombres:
        v = s[k]
        kind = "teal" if v["series"] <= 9600 else "gold" if v["series"] <= 72000 else "coral"
        items.append((k, v["gb_en_15_dias"], kind, f"{n(v['series'])} series · {n(v['gb_en_15_dias'])} GB"))
    return bars("Almacenamiento en 15 días de una métrica según las etiquetas que se le añaden",
                "Barras con los gigabytes que ocupa en 15 días una métrica muestreada cada 15 segundos según sus etiquetas: ruta, método y estado dan 240 series y 0,04 GB; con el pod 9 600 series y 1,66 GB; con el curso 72 000 y 12,44 GB; con pod y curso 2,88 millones y 497,66 GB; con el identificador de estudiante 4,8 millones y 829,44 GB.",
                items, 0.55, "Cada etiqueta multiplica: el paso de 240 a 4,8 millones de series cuesta 20 000 veces más. Dónde deja de valer: 2 bytes por muestra es un supuesto de una compresión buena; la memoria del índice de series, que suele pesar más que el disco, no se modeló.",
                label_w=440, width=1100, note_kind="gold", foot=MODELO)


def co_picos() -> Fig:
    v = costo()["picos_visibles_de_400"]
    items = [("Muestras de 15 s", v["15s"], "teal", f"{v['15s']} de 400"), ("Media por minuto", v["1min_media"], "teal", f"{v['1min_media']} de 400"),
             ("Media por 5 minutos", v["5min_media"], "gold", f"{v['5min_media']} de 400"), ("Media por hora", v["1h_media"], "coral", f"{v['1h_media']} de 400")]
    return bars("Picos de 30 segundos a 30 minutos que superan el umbral de alerta tras agregar con la media, de 400",
                f"Barras con cuántos de 400 picos sintéticos siguen superando el umbral de alerta (3 veces la línea base) tras guardar solo la media: con las muestras de 15 segundos {v['15s']}, con la media por minuto {v['1min_media']}, con la media por 5 minutos {v['5min_media']} y con la media por hora {v['1h_media']}.",
                items, 1.2, "La media diluye lo corto: un pico de 30 segundos de 4 veces la línea base promedia menos del umbral en una ventana de 5 minutos. Dónde deja de valer: duraciones, alturas y umbral son supuestos; guardar también el máximo cambiaría el resultado y no se midió.",
                label_w=300, width=980, note_kind="gold", foot=MODELO)


def co_detectables() -> Fig:
    d = costo()["registros_detectados_de_100"]
    tipos = list(next(iter(d.values())))
    pol = [("sin_muestreo", "Sin muestreo", "navy"), ("uniforme_1pct", "Uniforme al 1 %", "coral"),
           ("errores_completos_y_1pct_del_resto", "Errores completos y 1 % del resto", "gold"),
           ("errores_y_lentas_completas_y_0,1pct_del_resto", "Errores y lentas completas y 0,1 % del resto", "teal")]
    mb = costo()["mb_por_hora_de_registros"]
    return grouped_bars(
        "Incidentes detectables de 100 por tipo según la política de muestreo de registros",
        "Barras agrupadas con los incidentes, de 100 de cada tipo, que dejan al menos 20 eventos relevantes en los registros guardados: la caída total se detecta siempre; la falla de un cliente pequeño y el error raro solo con los errores completos; la degradación de latencia solo si las lentas también se guardan completas; el resultado incorrecto sin error ni lentitud solo sin muestreo.",
        [t for t in tipos], [(nombre, [d[k][t] for t in tipos], kind) for k, nombre, kind in pol],
        unit="Incidentes detectables (de 100)", horizontal=True, decimals=0, label_w=330, width=1100,
        note=f"Los volúmenes por hora son {mb['sin_muestreo']} MB sin muestreo, {mb['uniforme_1pct']} MB uniforme, {mb['errores_completos_y_1pct_del_resto']} MB con errores completos y {mb['errores_y_lentas_completas_y_0,1pct_del_resto']} MB con errores y lentas: guardar lo que se necesita cuesta tres veces más que recortar al azar y detecta cuatro tipos de cinco. Dónde deja de valer: 200 000 eventos por incidente y 20 eventos como umbral son supuestos.",
        note_kind="gold", foot=MODELO)


# ---------------------------------------------------------------- SE-P41-C013 · Toil, automatización y política de presupuesto de error
def to_horas() -> Fig:
    a = {e["estrategia"]: e for e in toil()["automatizacion"]}
    nombres = [("ninguna", "No automatizar", "grey"), ("por_molestia", "Automatizar lo que más horas quita, sin mirar el costo", "coral"),
               ("por_retorno", "Automatizar por retorno neto (18 tareas)", "teal"), ("todo_al_inicio", "Automatizar todo desde el principio", "coral")]
    items = [(t, a[k]["horas_totales_en_3_anos"], kind, f"{n(a[k]['horas_totales_en_3_anos'])} h") for k, t, kind in nombres]
    return bars("Horas de un equipo de 5 personas en 3 años entre trabajo repetitivo e inversión en automatizar",
                f"Barras con las horas totales de tres años (trabajo repetitivo más horas invertidas en automatizar): no automatizar {n(a['ninguna']['horas_totales_en_3_anos'])}; automatizar lo que más horas quita {n(a['por_molestia']['horas_totales_en_3_anos'])}; automatizar por retorno neto {n(a['por_retorno']['horas_totales_en_3_anos'])}; automatizarlo todo desde el principio {n(a['todo_al_inicio']['horas_totales_en_3_anos'])}.",
                items, 0.085, f"Con 30 tareas sintéticas, automatizar sin mirar el costo y el mantenimiento sale peor que no hacerlo: algunas tareas cuestan más de automatizar y mantener que de hacer a mano. Por retorno, el trabajo repetitivo baja de {n(a['ninguna']['toil_semana_0'])} a {n(a['por_retorno']['toil_semana_156'])} horas por semana. Dónde deja de valer: horas, costos y mantenimientos son sorteados por el autor; el efecto en el ánimo y en los errores humanos no entra.",
                label_w=470, width=1160, note_kind="gold", foot=MODELO)


def to_primer_ano() -> Fig:
    a = toil()["automatizacion"]
    cats = ["No automatizar", "Por molestia", "Por retorno neto", "Todo desde el principio"]
    return grouped_bars(
        "Horas acumuladas tras 1 año y tras 3 años según la estrategia de automatización",
        "Barras agrupadas con las horas totales (repetitivo más inversión) a uno y a tres años para cuatro estrategias: la automatización por retorno neto cuesta " + f"{n(a[2]['horas_del_primer_ano'])} horas el primer año frente a {n(a[0]['horas_del_primer_ano'])} de no automatizar, y a tres años {n(a[2]['horas_totales_en_3_anos'])} frente a {n(a[0]['horas_totales_en_3_anos'])}.",
        cats, [("Primer año", [e["horas_del_primer_ano"] for e in a], "gold"), ("Tres años", [e["horas_totales_en_3_anos"] for e in a], "teal")],
        unit="Horas del equipo", decimals=0, plot_h=260, width=960,
        note=f"El primer año la automatización por retorno cuesta {n(a[2]['horas_del_primer_ano'])} horas contra {n(a[0]['horas_del_primer_ano'])} sin hacer nada: la inversión se recupera poco después del primer año. Dónde deja de valer: el horizonte de tres años y la inversión máxima del 20 % de la capacidad son supuestos; con una rotación alta del equipo el retorno puede no llegar.",
        note_kind="gold", foot=MODELO)


def to_politicas() -> Fig:
    p = toil()["politica_de_presupuesto"]
    cats = ["Sin política", "Congelar al agotar", "Congelar al 80 %", "Cauto al 50 %, congelar al 100 %"]
    return grouped_bars(
        "Ventanas de 28 días que incumplen un SLO del 99,9 % y semanas con despliegues congelados, según la política",
        "Barras agrupadas con el porcentaje de 4 800 ventanas que incumplen el objetivo y el de semanas congeladas: sin política " + f"{n(p[0]['pct_ventanas_que_incumplen'])} y 0; congelar al agotar {n(p[1]['pct_ventanas_que_incumplen'])} y {n(p[1]['semanas_congeladas_pct'])}; congelar al 80 por ciento {n(p[2]['pct_ventanas_que_incumplen'])} y {n(p[2]['semanas_congeladas_pct'])}; cauto al 50 y congelar al 100 {n(p[3]['pct_ventanas_que_incumplen'])} y {n(p[3]['semanas_congeladas_pct'])}.",
        cats, [("Ventanas que incumplen el SLO (%)", [x["pct_ventanas_que_incumplen"] for x in p], "coral"), ("Semanas congeladas (%)", [x["semanas_congeladas_pct"] for x in p], "gold")],
        unit="Porcentaje", decimals=1, plot_h=260, width=960,
        note=f"Congelar solo cuando el presupuesto ya se agotó apenas cambia el incumplimiento ({n(p[0]['pct_ventanas_que_incumplen'])} % a {n(p[1]['pct_ventanas_que_incumplen'])} %) porque el daño ya está hecho; actuar antes y con lotes más pequeños lo baja a {n(p[3]['pct_ventanas_que_incumplen'])} %. Dónde deja de valer: las caídas de infraestructura ({n(0.225)} por semana) no dependen de los despliegues y fijan un suelo; las tasas de falla de los despliegues son supuestos.",
        note_kind="gold", foot=MODELO)


def to_velocidad() -> Fig:
    p = toil()["politica_de_presupuesto"]
    cats = ["Sin política", "Congelar al agotar", "Congelar al 80 %", "Cauto al 50 %, congelar al 100 %"]
    return grouped_bars(
        "Despliegues por ventana y minutos de caída por ventana según la política de presupuesto de error",
        "Barras agrupadas con la velocidad y la caída de cada política: sin política " + f"{n(p[0]['despliegues_por_ventana'])} despliegues y {n(p[0]['minutos_de_caida_por_ventana'])} minutos de caída por ventana; congelar al agotar {n(p[1]['despliegues_por_ventana'])} y {n(p[1]['minutos_de_caida_por_ventana'])}; congelar al 80 por ciento {n(p[2]['despliegues_por_ventana'])} y {n(p[2]['minutos_de_caida_por_ventana'])}; cauto y congelar {n(p[3]['despliegues_por_ventana'])} y {n(p[3]['minutos_de_caida_por_ventana'])}.",
        cats, [("Despliegues por ventana de 28 días", [x["despliegues_por_ventana"] for x in p], "teal"), ("Minutos de caída por ventana", [x["minutos_de_caida_por_ventana"] for x in p], "coral")],
        unit="Despliegues o minutos", decimals=1, plot_h=260, width=960,
        note=f"Reducir {n(round(p[0]['despliegues_por_ventana'] - p[3]['despliegues_por_ventana'], 1))} despliegues por ventana (el {n(round(100 * (1 - p[3]['despliegues_por_ventana'] / p[0]['despliegues_por_ventana'])))} %) baja la caída en {n(round(p[0]['minutos_de_caida_por_ventana'] - p[3]['minutos_de_caida_por_ventana'], 1))} minutos; el objetivo de 40,32 minutos sigue siendo superado en una de cada cuatro ventanas. Dónde deja de valer: se cuenta cada despliegue como una unidad de velocidad sin medir el valor de lo desplegado.",
        note_kind="gold", foot=MODELO)


# ---------------------------------------------------------------- SE-P41-C014 · Guardias y salud del equipo
ESC = [("A. 2 personas, 10 ruidosas por semana", "A. 2 personas, 10 ruidosas"), ("B. 6 personas, 10 ruidosas", "B. 6 personas, 10 ruidosas"),
       ("C. 6 personas, 2 ruidosas", "C. 6 personas, 2 ruidosas"), ("D. 6 personas, 10 ruidosas, con secundario", "D. 6 personas, 10 ruidosas, secundario"),
       ("E. 6 personas, 2 ruidosas, con secundario", "E. 6 personas, 2 ruidosas, secundario")]


def gu_noches() -> Fig:
    g = guardias()["escenarios"]
    items = [(corto, g[k]["noches_interrumpidas_por_persona_y_ano"], "coral" if g[k]["noches_interrumpidas_por_persona_y_ano"] > 30 else "teal", f"{n(g[k]['noches_interrumpidas_por_persona_y_ano'])} noches") for k, corto in ESC]
    return bars("Noches interrumpidas por persona y año según el tamaño del equipo, el ruido y el secundario",
                "Barras con las noches con al menos una página entre las 22:00 y las 07:00, por persona y año: " + "; ".join(f"{c} {n(g[k]['noches_interrumpidas_por_persona_y_ano'])}" for k, c in ESC) + ".",
                items, 4.0, "Pasar de 2 a 6 personas reparte lo mismo entre más gente (99 a 33); recortar el ruido de 10 a 2 por semana reduce lo que hay que repartir (33 a 17,4). El secundario no lo cambia: solo redistribuye. Dónde deja de valer: 4 alertas accionables por semana repartidas por igual en las 168 horas es un supuesto; las páginas reales se concentran.",
                label_w=370, width=980, note_kind="gold", foot=MODELO)


def gu_sobrecarga() -> Fig:
    g = guardias()["escenarios"]
    return grouped_bars(
        "Turnos de 12 horas con más de 2 páginas y semanas de primaria con 3 o más noches interrumpidas",
        "Barras agrupadas con dos medidas de sobrecarga por escenario: el porcentaje de turnos de 12 horas con más de 2 páginas y el de semanas de primaria con 3 o más noches interrumpidas; con 10 alertas ruidosas por semana son 8,1 y 82,7 por ciento (7,4 con secundario en los turnos); con 2 son 1,1 y 31,1 por ciento.",
        [c for _, c in ESC],
        [("Turnos de 12 h con más de 2 páginas (%)", [g[k]["pct_turnos_de_12h_con_mas_de_2_paginas"] for k, _ in ESC], "coral"),
         ("Semanas con 3 o más noches interrumpidas (%)", [g[k]["pct_semanas_de_primaria_con_3_o_mas_noches_interrumpidas"] for k, _ in ESC], "gold")],
        unit="Porcentaje", horizontal=True, decimals=1, label_w=340, width=1060,
        note="El tamaño del equipo no cambia cuánto pesa cada turno: A y B tienen la misma sobrecarga de turno (8,1 %) y la misma proporción de semanas malas (82,7 %), porque cada semana de primaria recibe las mismas páginas. Solo el ruido la mueve. Dónde deja de valer: el umbral de 2 páginas por turno y el de 3 noches son criterios del autor, no medidas clínicas.",
        note_kind="gold", foot=MODELO)


def gu_sueno() -> Fig:
    g = guardias()["escenarios"]
    items = [(c, g[k]["horas_de_sueno_perdidas_por_persona_y_ano"], "coral" if g[k]["horas_de_sueno_perdidas_por_persona_y_ano"] > 40 else "teal", f"{g[k]['horas_de_sueno_perdidas_por_persona_y_ano']} h · {n(g[k]['paginas_que_esperan_a_una_persona_ocupada_por_ano'])} esperas") for k, c in ESC]
    return bars("Horas de atención y de sueño perdidas por persona y año, y páginas que esperan a una persona ocupada",
                "Barras con las horas por persona y año dedicadas a páginas más media hora por cada noche interrumpida: " + "; ".join(f"{c} {g[k]['horas_de_sueno_perdidas_por_persona_y_ano']} horas con {n(g[k]['paginas_que_esperan_a_una_persona_ocupada_por_ano'])} páginas que esperan" for k, c in ESC) + ".",
                items, 2.4, "El secundario sí cambia otra cosa: las páginas que llegan con la primaria ocupada pasan de 10,4 por año a 0,1 (de 3,0 a 0,1 con poco ruido), sin que cambie el sueño total. Dónde deja de valer: media hora para volver a dormir y la duración de las páginas (mediana de 20 minutos las accionables) son supuestos.",
                label_w=370, width=1100, note_kind="gold", foot=MODELO)


FIGURES = {
    "se-p41-c011-trazas-completas-segun-la-cola.svg": ot_propagacion,
    "se-p41-c011-errores-vistos-segun-el-muestreo.svg": ot_muestreo,
    "se-p41-c011-series-segun-el-atributo.svg": ot_cardinalidad,
    "se-p41-c012-gigabytes-segun-las-etiquetas.svg": co_series,
    "se-p41-c012-picos-visibles-segun-la-agregacion.svg": co_picos,
    "se-p41-c012-incidentes-detectables-segun-el-muestreo.svg": co_detectables,
    "se-p41-c013-horas-segun-la-estrategia-de-automatizacion.svg": to_horas,
    "se-p41-c013-horas-a-uno-y-a-tres-anos.svg": to_primer_ano,
    "se-p41-c013-ventanas-incumplidas-segun-la-politica.svg": to_politicas,
    "se-p41-c013-velocidad-y-caida-segun-la-politica.svg": to_velocidad,
    "se-p41-c014-noches-interrumpidas-por-persona.svg": gu_noches,
    "se-p41-c014-sobrecarga-de-turnos-y-semanas.svg": gu_sobrecarga,
    "se-p41-c014-horas-perdidas-y-esperas.svg": gu_sueno,
}
