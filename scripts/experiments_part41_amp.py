"""Experimentos de las cuatro clases añadidas al bloque 41 (SE-P41-C011 a SE-P41-C014).

Todo es sintético y determinista (semillas fijas) y usa solo la biblioteca estándar: instrumentación estilo OpenTelemetry modelada
(trazas, propagación, muestreo), costo de la observabilidad (series, bytes, retención), un equipo que automatiza trabajo repetitivo bajo una
política de presupuesto de error y una rotación de guardia. No se ejecuta ningún servicio real ni se mide a ninguna persona: son modelos con
supuestos del autor, declarados junto a cada experimento. Nada de lo que se imprime depende de tiempos reales.

Uso: python scripts/experiments_part41_amp.py {otel|costo|toil|guardias|todo}
Imprime una línea JSON por experimento. Los recuentos son idénticos en cualquier equipo.
"""
from __future__ import annotations

import json
import random
import sys

sys.stdout.reconfigure(encoding="utf-8")


def poisson(rng: random.Random, lam: float) -> int:
    """Poisson por el método de Knuth con una sola fuente de números (determinista)."""
    limite, k, p = 2.718281828459045 ** (-lam), 0, 1.0
    while True:
        p *= rng.random()
        if p <= limite:
            return k
        k += 1


# =================================================================== C011 · OpenTelemetry en la práctica
# Cadena de la API de entregas: gateway -> api -> (cola) -> worker -> db y worker -> notificaciones. 6 spans por petición completa.
SPANS_POR_TRAZA = 6
FRONTERAS = ["gateway->api", "api->cola", "cola->worker", "worker->db", "worker->notif"]


def exp_otel() -> dict:
    rng = random.Random(4101)
    n = 20000
    p_error, p_lenta = 0.01, 0.02
    # A) propagación: cada frontera propaga el contexto con una probabilidad según cómo esté instrumentada
    configs = {
        "sin_instrumentar_cola": {"gateway->api": 0.99, "api->cola": 0.0, "cola->worker": 0.0, "worker->db": 0.99, "worker->notif": 0.97},
        "cola_con_traceparent_en_mensaje": {"gateway->api": 0.99, "api->cola": 0.99, "cola->worker": 0.99, "worker->db": 0.99, "worker->notif": 0.97},
    }
    res_prop = {}
    for nombre, p in configs.items():
        r = random.Random(4102)
        completas = rotas = 0
        fragmentos_total = 0
        for _ in range(n):
            cortes = sum(1 for f in FRONTERAS if r.random() >= p[f])
            fragmentos_total += cortes + 1
            if cortes == 0:
                completas += 1
            else:
                rotas += 1
        res_prop[nombre] = {"trazas_completas": completas, "trazas_rotas": rotas, "fragmentos_por_peticion_media": round(fragmentos_total / n, 3)}
    # B) muestreo: cabeza 10 % frente a cola (conservar errores, lentas y 1 % del resto); 4 recolectores
    trazas = []
    for i in range(n):
        error = rng.random() < p_error
        lenta = (not error) and rng.random() < p_lenta
        trazas.append((i, error, lenta))
    errores = sum(1 for t in trazas if t[1])
    lentas = sum(1 for t in trazas if t[2])
    r = random.Random(4103)
    cabeza = [t for t in trazas if r.random() < 0.10]
    cola = [t for t in trazas if t[1] or t[2] or r.random() < 0.01]

    def resumen(guardadas):
        return {"trazas_guardadas": len(guardadas), "spans_guardados": len(guardadas) * SPANS_POR_TRAZA,
                "errores_vistos": sum(1 for t in guardadas if t[1]), "lentas_vistas": sum(1 for t in guardadas if t[2])}

    # cola sin enrutado por identificador: cada span de una traza cae en uno de 4 recolectores al azar
    r = random.Random(4104)
    cola_dispersa = 0
    cola_dispersa_errores = 0
    errores_con_fragmento = 0
    spans_cola_dispersa = 0
    for t in trazas:
        recolector = [r.randrange(4) for _ in range(SPANS_POR_TRAZA)]
        # el span que revela el error o la lentitud es uno (el 3.º); su recolector decide conservar solo lo que ve
        decide = recolector[2]
        base = r.random() < 0.01
        if t[1] or t[2] or base:
            vistos = sum(1 for c in recolector if c == decide)
            spans_cola_dispersa += vistos
            if vistos == SPANS_POR_TRAZA:
                cola_dispersa += 1
            if t[1] and vistos == SPANS_POR_TRAZA:
                cola_dispersa_errores += 1
            if t[1] and vistos < SPANS_POR_TRAZA:
                errores_con_fragmento += 1
    muestreo = {
        "peticiones": n, "errores": errores, "lentas": lentas,
        "cabeza_10pct": resumen(cabeza),
        "cola_con_enrutado_por_traza": resumen(cola),
        "cola_sin_enrutado_por_traza": {"trazas_con_los_6_spans": cola_dispersa, "errores_con_traza_completa": cola_dispersa_errores,
                                        "errores_con_traza_incompleta": errores_con_fragmento, "spans_guardados": spans_cola_dispersa},
    }
    # C) atributos y cardinalidad de las métricas derivadas de spans
    rutas = ["/entregas", "/entregas/{id}", "/cursos/{id}/entregas", "/calificaciones/{id}", "/salud", "/cursos"]
    metodos = ["GET", "POST"]
    estados = [200, 201, 400, 404, 500]
    r = random.Random(4105)
    plantilla, cruda, con_usuario = set(), set(), set()
    for _ in range(n):
        ruta = r.choice(rutas)
        met = r.choice(metodos)
        est = r.choices(estados, weights=[80, 10, 4, 4, 2])[0]
        ident = r.randrange(1, 400000)
        usuario = r.randrange(1, 9000)
        plantilla.add((ruta, met, est))
        cruda.add((ruta.replace("{id}", str(ident)), met, est))
        con_usuario.add((ruta, met, est, usuario))
    cardinalidad = {"series_con_ruta_plantilla": len(plantilla), "series_con_url_cruda": len(cruda), "series_con_plantilla_y_usuario": len(con_usuario),
                    "peticiones": n}
    return {"experimento": "otel", "seeds": [4101, 4102, 4103, 4104, 4105],
            "supuestos": "20 000 peticiones; 6 spans por traza; 1 % de errores y 2 % de lentas; 4 recolectores; sin tiempos reales",
            "propagacion": res_prop, "muestreo": muestreo, "cardinalidad": cardinalidad}


# =================================================================== C012 · Costo y capacidad de la observabilidad
def exp_costo() -> dict:
    bytes_por_muestra, intervalo_s = 2, 15
    muestras_dia = 86400 // intervalo_s
    bytes_serie_dia = bytes_por_muestra * muestras_dia
    # A) series por diseño de etiquetas (producto de cardinalidades) y bytes por día
    base = {"ruta": 12, "metodo": 4, "estado": 5}
    disenos = {"ruta, método, estado": 12 * 4 * 5, "+ pod (40)": 12 * 4 * 5 * 40, "+ curso (300)": 12 * 4 * 5 * 300,
               "+ pod y curso": 12 * 4 * 5 * 40 * 300, "+ identificador de estudiante (20 000)": 12 * 4 * 5 * 20000}
    series = {k: {"series": v, "gb_por_dia": round(v * bytes_serie_dia / 1e9, 3), "gb_en_15_dias": round(v * bytes_serie_dia * 15 / 1e9, 2)}
              for k, v in disenos.items()}
    # B) retención: picos de duración variable vistos a 15 s, 1 min y 5 min con agregación por media
    r = random.Random(4111)
    visibles = {"15s": 0, "1min_media": 0, "5min_media": 0, "1h_media": 0}
    picos = 400
    for _ in range(picos):
        dur = r.choice([30, 60, 120, 300, 900, 1800])  # segundos
        altura = r.choice([4.0, 6.0, 10.0])  # multiplo de la línea base
        umbral = 3.0
        for etiqueta, ventana in (("15s", 15), ("1min_media", 60), ("5min_media", 300), ("1h_media", 3600)):
            # media de la ventana que contiene el pico en el mejor y en el peor alineamiento: se toma una posición aleatoria
            inicio = r.randrange(0, ventana)
            dentro = min(dur, max(0, ventana - inicio)) if dur < ventana else ventana
            media = (altura * dentro + 1.0 * (ventana - dentro)) / ventana
            if media >= umbral:
                visibles[etiqueta] += 1
    # C) registros con presupuesto de bytes: ¿qué incidentes quedan detectables?
    r = random.Random(4112)
    # tipo: (fracción de los eventos de la ventana que son relevantes, clase del evento relevante)
    tipos = {
        "caída total": (1.0, "error"), "falla de un cliente pequeño (0,4 %)": (0.004, "error"),
        "error raro (0,05 %)": (0.0005, "error"), "degradación de latencia (0,3 % lentas)": (0.003, "lenta"),
        "resultado incorrecto sin error ni lentitud (0,5 %)": (0.005, "normal"),
    }
    politicas = {
        "sin_muestreo": {"error": 1.0, "lenta": 1.0, "normal": 1.0},
        "uniforme_1pct": {"error": 0.01, "lenta": 0.01, "normal": 0.01},
        "errores_completos_y_1pct_del_resto": {"error": 1.0, "lenta": 0.01, "normal": 0.01},
        "errores_y_lentas_completas_y_0,1pct_del_resto": {"error": 1.0, "lenta": 1.0, "normal": 0.001},
    }
    ventana_eventos = 200_000   # eventos del incidente (10 minutos a unos 330 por segundo)
    eventos_necesarios = 20
    incidentes_por_tipo = 100
    detectados = {p: {t: 0 for t in tipos} for p in politicas}
    for t, (fraccion, clase) in tipos.items():
        for _ in range(incidentes_por_tipo):
            relevantes = int(ventana_eventos * fraccion * (0.8 + 0.4 * r.random()))
            for p, prob in ((p, f[clase]) for p, f in politicas.items()):
                vistos = relevantes if prob >= 1.0 else sum(1 for _ in range(relevantes) if r.random() < prob) if relevantes <= 2000 else int(relevantes * prob + (r.random() - 0.5) * 2 * (relevantes * prob) ** 0.5)
                if vistos >= eventos_necesarios:
                    detectados[p][t] += 1
    # volumen: 1 000 000 de eventos por hora con 1 % de errores y 2 % de lentas, 400 B por evento
    bytes_hora = {}
    for p, f in politicas.items():
        ev = 1_000_000 * (0.01 * f["error"] + 0.02 * f["lenta"] + 0.97 * f["normal"])
        bytes_hora[p] = round(ev * 400 / 1e6, 1)  # MB por hora
    return {"experimento": "costo", "seeds": [4111, 4112],
            "supuestos": "2 B por muestra a 15 s; 400 B por registro; incidente de 200 000 eventos; 20 eventos relevantes retenidos para considerarlo detectable; 100 incidentes por tipo",
            "series": series, "bytes_por_serie_y_dia": bytes_serie_dia, "picos_visibles_de_400": visibles,
            "registros_detectados_de_100": detectados, "mb_por_hora_de_registros": bytes_hora}


# =================================================================== C013 · Trabajo repetitivo y política de presupuesto de error
def tareas_toil(rng: random.Random) -> list[dict]:
    tareas = []
    for i in range(30):
        veces = rng.choice([1, 2, 3, 5, 8])          # veces por semana
        minutos = rng.choice([5, 10, 15, 20, 30])      # por ejecución
        coste = rng.choice([8, 16, 24, 40, 80, 160])       # horas para automatizar
        mant = rng.choice([0.0, 0.25, 0.5, 1.0, 2.0])      # horas por semana de mantenimiento de la automatización
        tareas.append({"id": i, "horas_sem": veces * minutos / 60, "coste": coste, "mant": mant, "disparo": rng.choice(["pager", "ticket", "calendario"])})
    return tareas


def simula_equipo(estrategia: str, semilla: int = 4121) -> dict:
    rng = random.Random(semilla)
    tareas = tareas_toil(rng)
    personas, h_sem = 5, 40
    capacidad = personas * h_sem
    inversion_max = 0.20 * capacidad   # horas semanales máximas para automatizar
    # orden de automatización
    if estrategia == "ninguna":
        orden = []
    elif estrategia == "por_molestia":
        orden = sorted(tareas, key=lambda t: -t["horas_sem"])  # lo que más horas semanales quita, sin mirar su costo
    elif estrategia == "por_retorno":
        def retorno(t):
            neto = t["horas_sem"] - t["mant"]
            return neto / t["coste"] if neto > 0 else -1
        orden = [t for t in sorted(tareas, key=retorno, reverse=True) if t["horas_sem"] - t["mant"] > 0]
    elif estrategia == "todo_al_inicio":
        orden = tareas
    else:
        raise ValueError(estrategia)
    en_curso, hechas = [], []
    pendiente = list(orden)
    horas_toil_acum = horas_inversion = horas_inv_52 = 0.0
    ahorro = 0.0
    serie_toil = []
    restante_coste: dict[int, float] = {}
    SEMANAS = 156
    for semana in range(SEMANAS):
        presupuesto = inversion_max if estrategia != "todo_al_inicio" else capacidad * 0.6
        gastado = 0.0
        # reparte horas de inversión entre las tareas en curso por orden
        for t in list(en_curso) + pendiente:
            if gastado >= presupuesto:
                break
            falta = restante_coste.setdefault(t["id"], t["coste"])
            h = min(falta, presupuesto - gastado)
            restante_coste[t["id"]] = falta - h
            gastado += h
            if restante_coste[t["id"]] <= 1e-9:
                if t in pendiente:
                    pendiente.remove(t)
                if t in en_curso:
                    en_curso.remove(t)
                hechas.append(t)
            elif t in pendiente:
                pendiente.remove(t)
                en_curso.append(t)
        horas_inversion += gastado
        if semana < 52:
            horas_inv_52 += gastado
        toil = sum(t["horas_sem"] for t in tareas if t not in hechas) + sum(t["mant"] for t in hechas)
        horas_toil_acum += toil
        serie_toil.append(round(toil, 1))
    base = sum(t["horas_sem"] for t in tareas)
    return {"estrategia": estrategia, "toil_semana_0": round(base, 1), "toil_semana_52": serie_toil[51], "toil_semana_156": serie_toil[-1],
            "horas_del_primer_ano": round(sum(serie_toil[:52]) + horas_inv_52),
            "porcentaje_capacidad_semana_156": round(100 * serie_toil[-1] / capacidad, 1), "tareas_automatizadas": len(hechas),
            "horas_toil_en_3_anos": round(horas_toil_acum), "horas_invertidas": round(horas_inversion),
            "horas_totales_en_3_anos": round(horas_toil_acum + horas_inversion)}


def simula_politica(politica: str, anos: int = 400, semilla: int = 4131) -> dict:
    """Doce ventanas de 28 días por año, cuatro semanas cada una. SLO 99,9 %: 40,32 min de presupuesto por ventana."""
    rng = random.Random(semilla)
    presupuesto_min = 28 * 24 * 60 * 0.001
    umbrales = {"sin_politica": (None, None), "congelar_al_agotar": (None, 1.0), "congelar_al_80pct": (None, 0.8), "gradual_50_y_100": (0.5, 1.0)}
    cauto, congela = umbrales[politica]
    violaciones = incidentes = despliegues = semanas_congeladas = 0
    minutos_caida = 0.0
    total = anos * 12
    for _ in range(total):
        consumo = 0.0
        for _semana in range(4):
            # caídas de infraestructura, ajenas a los despliegues: 0,225 por semana de 12 min de media
            for _ in range(poisson(rng, 0.225)):
                consumo += rng.expovariate(1 / 12.0)
            if congela is not None and consumo >= congela * presupuesto_min:
                semanas_congeladas += 1
                continue
            prudente = cauto is not None and consumo >= cauto * presupuesto_min
            n_desp, p_falla = (3, 0.03) if prudente else (5, 0.06)   # lotes pequeños y revisados fallan menos
            for _ in range(n_desp):
                despliegues += 1
                if rng.random() < p_falla:
                    incidentes += 1
                    consumo += rng.expovariate(1 / 18.0)
        minutos_caida += consumo
        if consumo > presupuesto_min:
            violaciones += 1
    return {"politica": politica, "ventanas": total, "ventanas_que_incumplen_el_slo": violaciones,
            "pct_ventanas_que_incumplen": round(100 * violaciones / total, 1),
            "despliegues_por_ventana": round(despliegues / total, 2), "incidentes_de_despliegue_por_ventana": round(incidentes / total, 3),
            "minutos_de_caida_por_ventana": round(minutos_caida / total, 1),
            "semanas_congeladas_pct": round(100 * semanas_congeladas / (total * 4), 1)}


def exp_toil() -> dict:
    estrategias = [simula_equipo(e) for e in ("ninguna", "por_molestia", "por_retorno", "todo_al_inicio")]
    politicas = [simula_politica(p) for p in ("sin_politica", "congelar_al_agotar", "congelar_al_80pct", "gradual_50_y_100")]
    return {"experimento": "toil", "seeds": [4121, 4131],
            "supuestos": "30 tareas sintéticas; equipo de 5 personas de 40 h; inversión máxima del 20 % de la capacidad; SLO 99,9 % en ventanas de 28 días (40,32 min); 400 años simulados (4 800 ventanas); fallas de infraestructura 0,225 por semana; despliegue normal 5 por semana con 6 % de fallas de 18 min de media, prudente 3 con 3 %",
            "automatizacion": estrategias, "politica_de_presupuesto": politicas}


# =================================================================== C014 · Guardias y salud del equipo
def noche_de(h: float) -> int | None:
    dia, hora = int(h // 24), h % 24
    return dia if hora >= 22 else dia - 1 if hora < 7 else None


def simula_guardia(equipo: int, ruido_semana: float, secundario: bool, semanas: int = 52 * 20, semilla: int = 4141, nota_de_relevo: bool = True) -> dict:
    """Rotación semanal. Cada persona es primaria 1 de cada `equipo` semanas; con secundario, la siguiente persona recibe lo que llega con la primaria ocupada."""
    rng = random.Random(semilla)
    noches = [0] * equipo
    paginas = [0] * equipo
    horas_perdidas = [0.0] * equipo
    turnos_sobrecargados = turnos_total = esperan = cruzan = semanas_3 = 0
    for sem in range(semanas):
        prim, sec = sem % equipo, (sem + 1) % equipo
        eventos = sorted([(rng.random() * 168, "act") for _ in range(poisson(rng, 4.0))] + [(rng.random() * 168, "ruido") for _ in range(poisson(rng, ruido_semana))])
        libre = {prim: -1.0, sec: -1.0}
        noches_de = {prim: set(), sec: set()}
        por_turno: dict[int, int] = {}
        for h, tipo in eventos:
            dur = (rng.lognormvariate(3.0, 0.5) if tipo == "act" else rng.lognormvariate(1.6, 0.4)) / 60.0
            quien = prim
            if h < libre[prim]:
                if secundario and h >= libre[sec]:
                    quien = sec
                else:
                    esperan += 1
            libre[quien] = max(libre[quien], h) + dur
            paginas[quien] += 1
            if quien == prim:
                por_turno[int(h // 12)] = por_turno.get(int(h // 12), 0) + 1
            n = noche_de(h)
            horas_perdidas[quien] += dur + (0.5 if n is not None else 0.0)   # atención y media hora para volver a dormirse
            if n is not None and n not in noches_de[quien]:
                noches_de[quien].add(n)
                noches[quien] += 1
            if tipo == "act" and h + dur > 168:
                cruzan += 1
        turnos_total += 14
        turnos_sobrecargados += sum(1 for v in por_turno.values() if v > 2)
        if len(noches_de[prim]) >= 3:
            semanas_3 += 1
    anos = semanas / 52
    return {"equipo": equipo, "ruido_por_semana": ruido_semana, "secundario": secundario,
            "paginas_por_persona_y_ano": round(sum(paginas) / equipo / anos, 1),
            "noches_interrumpidas_por_persona_y_ano": round(sum(noches) / equipo / anos, 1),
            "pct_turnos_de_12h_con_mas_de_2_paginas": round(100 * turnos_sobrecargados / turnos_total, 1),
            "paginas_que_esperan_a_una_persona_ocupada_por_ano": round(esperan / anos, 1),
            "pct_semanas_de_primaria_con_3_o_mas_noches_interrumpidas": round(100 * semanas_3 / semanas, 1),
            "horas_de_sueno_perdidas_por_persona_y_ano": round(sum(horas_perdidas) / equipo / anos),
            "incidentes_que_cruzan_el_relevo_por_ano": round(cruzan / anos, 2),
            "horas_extra_por_relevos_por_ano": round(cruzan / anos * (5 if nota_de_relevo else 25) / 60, 2)}


def exp_guardias() -> dict:
    escenarios = {
        "A. 2 personas, 10 ruidosas por semana": simula_guardia(2, 10.0, False),
        "B. 6 personas, 10 ruidosas": simula_guardia(6, 10.0, False),
        "C. 6 personas, 2 ruidosas": simula_guardia(6, 2.0, False),
        "D. 6 personas, 10 ruidosas, con secundario": simula_guardia(6, 10.0, True),
        "E. 6 personas, 2 ruidosas, con secundario": simula_guardia(6, 2.0, True),
    }
    sin_nota = simula_guardia(6, 2.0, False, nota_de_relevo=False)
    return {"experimento": "guardias", "seeds": [4141],
            "supuestos": "20 años simulados (1 040 semanas); 4 alertas accionables por semana; noche de 22:00 a 07:00 más media hora para volver a dormir; turno sobrecargado = más de 2 páginas en 12 h; relevo con nota 5 min extra y sin nota 25; sin datos de personas reales",
            "escenarios": escenarios, "relevo_sin_nota_horas_extra_por_ano": sin_nota["horas_extra_por_relevos_por_ano"]}


if __name__ == "__main__":
    pedido = sys.argv[1] if len(sys.argv) > 1 else "todo"
    corre = {"otel": exp_otel, "costo": exp_costo, "toil": exp_toil, "guardias": exp_guardias}
    for nombre, fn in corre.items():
        if pedido in (nombre, "todo"):
            print(json.dumps(fn(), ensure_ascii=False))
