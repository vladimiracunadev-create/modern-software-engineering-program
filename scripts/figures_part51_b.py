"""Figuras de SE-P51-C007 a SE-P51-C012 (Parte 51: arquitectura empresarial, parte 2).

Los datos salen de ejecutar `experiments_part51_b.py` sobre el caso ficticio de la Municipalidad de Valle Claro
(semilla 51, solo biblioteca estándar). Los puntajes, los costos y las duraciones son supuestos del autor.
"""
from __future__ import annotations

import experiments_part51_a as A
import experiments_part51_b as B
import experiments_part51_lab as L
from figure_kit import Fig, grouped_bars, heatmap, dumbbell, line_chart, stacked_bars, timeline

EJEC = "Datos sintéticos de la Municipalidad de Valle Claro (ficticia); código ejecutado con CPython 3.12 y solo biblioteca estándar, semilla 51."
SUPUESTO = "Los puntajes, los costos y las duraciones son supuestos del autor para mostrar un método, no mediciones de una institución real."


# ---------------------------------------------------------------- SE-P51-C007
def se619_capas() -> Fig:
    f = Fig(1000, 540, "El permiso de edificación en tres capas de ArchiMate",
            "Tres capas de ArchiMate: en negocio el ciudadano y el funcionario asignados a los procesos, que realizan un servicio y una capacidad; en aplicación el sistema de permisos que realiza un servicio de expediente que sirve a la revisión; en tecnología un servidor con SQL Server que sirve al sistema.")
    f.group(10, 10, 980, 170, "Negocio", "teal")
    f.box(30, 50, 130, 50, "Ciudadano", "plain", 14); f.box(30, 118, 130, 50, "Funcionario", "plain", 14)
    f.box(210, 50, 150, 50, "Tramitar permiso", "teal", 14); f.box(210, 118, 150, 50, "Revisar expediente", "teal", 14)
    f.box(420, 50, 160, 50, "Emitir permiso", "teal", 14)
    f.box(640, 50, 170, 50, "Servicio de permisos", "gold", 14); f.box(830, 50, 150, 50, "Capacidad: Permisos", "navy", 13)
    f.box(640, 118, 170, 50, "Expediente (objeto)", "plain", 14)
    f.arrow([(160, 75), (210, 75)], "asigna", label_at=(185, 66)); f.arrow([(160, 143), (210, 143)])
    f.arrow([(360, 75), (420, 75)], "dispara", label_at=(390, 66)); f.arrow([(580, 75), (640, 75)], "realiza", label_at=(610, 66))
    f.arrow([(810, 75), (830, 75)]); f.arrow([(360, 143), (640, 143)], "accede", label_at=(500, 134), dashed=True)
    f.group(10, 190, 980, 150, "Aplicación", "gold")
    f.box(30, 235, 180, 55, "Sistema de permisos", "gold", 14); f.box(260, 235, 190, 55, "Servicio de expediente", "gold", 14)
    f.box(500, 235, 190, 55, "Registro de expedientes (datos)", "plain", 13)
    f.box(740, 235, 220, 55, "Portal ciudadano", "gold", 14)
    f.arrow([(210, 262), (260, 262)], "realiza", label_at=(235, 254)); f.arrow([(210, 290), (210, 315), (595, 315), (595, 290)], "accede", dashed=True, label_at=(400, 308))
    f.arrow([(355, 235), (285, 168)], "sirve", label_at=(345, 205))
    f.group(10, 350, 980, 120, "Tecnología", "grey")
    f.box(30, 395, 200, 55, "Servidor de aplicaciones", "grey", 14); f.box(280, 395, 160, 55, "SQL Server", "grey", 14)
    f.box(500, 395, 230, 55, "Servicio de base de datos", "grey", 14)
    f.arrow([(230, 422), (280, 422)], "compone", label_at=(255, 413)); f.arrow([(230, 440), (500, 440)], "", dashed=True)
    f.arrow([(615, 395), (120, 290)], "sirve", label_at=(400, 345))
    f.box(10, 484, 980, 46, "Subconjunto didáctico de ArchiMate: negocio arriba, aplicación en medio, tecnología abajo; los servicios son la unión entre capas.", "plain", 14)
    return f


def se619_impacto() -> Fig:
    bad = B.archimate_check(B.RELATIONS)
    badset = {(a, rel, b) for a, rel, b, _ in bad}
    good = [r for r in B.RELATIONS if r not in badset]
    cats = ["Servidor de aplicaciones", "Sistema de permisos", "Servicio de identidad"]
    reach, biz = [], []
    for s in cats:
        r = B.impact(s, good)
        reach.append(float(len(r)))
        biz.append(float(sum(1 for x in r if B.ELEMENTS[x] in ("business_process", "business_service", "capability"))))
    return grouped_bars(
        "Qué alcanza una falla según el elemento que cae",
        "Barras agrupadas: si cae el servidor de aplicaciones se alcanzan 9 elementos y 3 de negocio, si cae el sistema de permisos 6 y 3, y si cae el servicio de identidad 2 elementos y ninguno de negocio.",
        cats, [("Elementos alcanzados", reach, "navy"), ("Procesos, servicios y capacidades", biz, "coral")],
        unit="elementos", decimals=0, width=900,
        note="El servidor y el sistema afectan a las mismas tres piezas de negocio, pero el servidor lo hace con tres elementos más en el camino. El servicio de identidad no toca ninguna: lo que no está modelado no aparece, y eso es una limitación del modelo, no una garantía.",
        note_kind="gold", foot=EJEC)


def se619_notaciones() -> Fig:
    nots = ["C4", "UML", "BPMN", "ArchiMate"]
    facts = list(B.FACTS)
    vals = [[1.0 if n in B.FACTS[f].split() else 0.0 for n in nots] for f in facts]
    return heatmap(
        "Qué hechos del sistema expresa cada notación como elemento propio",
        "Mapa de calor de 16 hechos por cuatro notaciones: ArchiMate expresa 9, UML 8, C4 6 y BPMN 5; cada notación tiene al menos un hecho que solo ella expresa y ningún hecho queda fuera de las cuatro.",
        facts, nots, vals, unit="1 expresa · 0 no expresa", scale="navy", decimals=0, cell_h=38, width=1000, label_w=470,
        note="Ninguna notación basta: ArchiMate expresa más hechos pero ninguno de protocolo ni de estado. La tabla es la clasificación del autor; otra herramienta o convención podría expresar algún hecho con otro elemento.",
        note_kind="gold", foot=SUPUESTO)


# ---------------------------------------------------------------- SE-P51-C008
def _spans():
    plan, done = B.schedule(20, 3)
    first, last = {}, {}
    for q, _, active in plan:
        for k in active:
            first.setdefault(k, q); last[k] = q
    return plan, done, first, last


def se620_hoja_ruta() -> Fig:
    plan, done, first, last = _spans()
    kinds = {"P1": "navy", "P2": "navy", "P3": "teal", "P4": "teal", "P5": "gold", "P6": "gold", "P7": "gold", "P8": "teal", "P9": "coral", "P10": "coral"}
    lanes = [(f"{k} {B.WORK[k][0]}", [(first[k] - 1, last[k], f"{B.WORK[k][1]} pm", kinds[k])]) for k in B.WORK]
    return timeline(
        "Hoja de ruta de transición: diez paquetes en seis trimestres",
        "Diagrama de barras con diez paquetes de trabajo en seis trimestres con capacidad de 20 persona-mes y tres paquetes en paralelo: identidad y catálogo de datos primero, permisos entre el segundo y el quinto trimestre y los retiros al final.",
        lanes, unit="trimestre", t_max=6, ticks=list(range(0, 7)), width=1000, lane_h=40, label_w=300,
        note="El cuello de botella son las dependencias y la capacidad: la ruta crítica ilimitada es de 44 persona-mes, pero con 20 por trimestre y tres paquetes a la vez el plan toma seis trimestres. Los retiros (coral) van al final porque dependen de todo lo anterior.",
        note_kind="gold", foot=SUPUESTO)


def se620_capacidad() -> Fig:
    pts = []
    for cap, par in ((14, 2), (20, 3), (30, 3), (60, 10)):
        _, done = B.schedule(cap, par)
        pts.append((cap, float(max(done.values())), f"{max(done.values())} trim.", "t"))
    return line_chart(
        "Duración del programa según la capacidad disponible",
        "Línea con la duración en trimestres según la capacidad por trimestre: 8 trimestres con 14 persona-mes y dos paquetes en paralelo, 6 con 20 y con 30, y 4 con 60 y diez paquetes en paralelo.",
        [("Trimestres hasta terminar", pts, "navy")], x_label="persona-mes disponibles por trimestre", y_label="trimestres",
        x_ticks=[(14, "14"), (20, "20"), (30, "30"), (60, "60")], y_ticks=[0, 2, 4, 6, 8], decimals=0, width=900,
        note="Pasar de 20 a 30 persona-mes por trimestre no acorta nada: lo limita el paralelismo (tres paquetes), no el esfuerzo. Y ni con recursos ilimitados baja de cuatro trimestres por las dependencias.",
        note_kind="coral", foot=SUPUESTO)


def se620_uso() -> Fig:
    plan, _, _, _ = _spans()
    return grouped_bars(
        "Persona-mes usados por trimestre frente a la capacidad",
        "Barras con los persona-mes consumidos en cada uno de los seis trimestres: 14, 20, 20, 20, 20 y 14, con la capacidad de 20 como referencia; el primero y el último quedan bajo la capacidad.",
        [f"T{q}" for q, _, _ in plan], [("Persona-mes usados", [float(u) for _, u, _ in plan], "teal")],
        unit="persona-mes", decimals=0, ref_lines=[(20.0, "capacidad 20")], width=860,
        note="El primer trimestre sobra capacidad porque casi nada está listo para empezar; el último, porque solo quedan dos retiros. Los cuatro trimestres del medio van al tope: ahí cualquier retraso se propaga.",
        note_kind="gold", foot=SUPUESTO)


# ---------------------------------------------------------------- SE-P51-C009
def se621_matriz() -> Fig:
    opts = list(B.SCORE)
    series = []
    kinds = ["navy", "teal", "gold", "coral", "grey"]
    for (c, w), k in zip(B.CRIT.items(), kinds):
        series.append((f"{c} ({int(w * 100)} %)", [round(w * B.SCORE[o][c], 2) for o in opts], k))
    return stacked_bars(
        "Puntaje ponderado: cuánto aporta cada criterio a cada opción",
        "Barras apiladas: el monolito modular suma 3,50 con costo 1,00, escalado 0,40, operación 1,00, entrega 0,80 y evolución 0,30; los microservicios suman 3,00 con 0,50, 1,00, 0,50, 0,60 y 0,40.",
        opts, series, unit="puntos ponderados", horizontal=True, decimals=2, width=980,
        note="Diferencia de 0,50 a favor del monolito modular; viene de dos criterios, costo y operación, que juntos pesan la mitad. Los servicios ganan un solo criterio con claridad, el escalado independiente.",
        note_kind="gold", foot=SUPUESTO)


def se621_sensibilidad() -> Fig:
    k = "Escalado independiente"
    mm, ms = [], []
    for w in range(0, 101, 10):
        ww = w / 100
        rest = {c: v * (1 - ww) / (1 - B.CRIT[k]) for c, v in B.CRIT.items() if c != k}
        rest[k] = ww
        t = L.weighted(B.SCORE, rest)
        mm.append((w, t["Monolito modular"])); ms.append((w, t["Microservicios"]))
    return line_chart(
        "Sensibilidad al peso del escalado independiente",
        "Dos líneas con el puntaje de cada opción según el peso del escalado independiente: el monolito modular baja de 3,88 a 2,00 y los microservicios suben de 2,50 a 5,00; se cruzan cerca del 32 por ciento, y el peso base es 20.",
        [("Monolito modular", mm, "navy"), ("Microservicios", ms, "coral")], x_label="peso del escalado independiente (%)", y_label="puntaje (1 a 5)",
        x_ticks=[(i, str(i)) for i in range(0, 101, 20)], y_ticks=[1, 2, 3, 4, 5], vlines=[(20, "peso base 20 %"), (32, "cruce 32 %")],
        point_labels="none", decimals=2, width=940, y_zero=False,
        note="La decisión es robusta a pesos moderados: hace falta que el escalado pese 12 puntos más (32 en vez de 20) para cambiarla. Los pesos de costo, operación y entrega no la cambian a ningún valor.",
        note_kind="gold", foot=SUPUESTO)


def se621_excluyente() -> Fig:
    return grouped_bars(
        "Qué opción gana, con y sin el criterio excluyente de operación",
        "Barras agrupadas con el porcentaje de 10.000 sorteos de pesos y puntajes inciertos que gana cada opción: sin criterio excluyente el monolito gana 81,2 por ciento y los microservicios 18,8; con el criterio excluyente de al menos tres personas de operación gana el monolito en 100.",
        ["Sin criterio excluyente", "Con criterio excluyente"],
        [("Monolito modular", [81.2, 100.0], "navy"), ("Microservicios", [18.8, 0.0], "coral")],
        unit="% de sorteos", decimals=1, width=860,
        note="Con incertidumbre en pesos y puntajes los servicios aún ganan casi una de cada cinco veces; un criterio excluyente no es un peso muy alto, es una puerta: quien no cumple queda fuera aunque tenga 5 en todo lo demás.",
        note_kind="coral", foot="10.000 sorteos con semilla 51; los pesos varían alrededor de los dados y cada puntaje varía en uno hacia arriba o abajo; ambos supuestos son del autor.")


# ---------------------------------------------------------------- SE-P51-C010
def se622_excepciones() -> Fig:
    rows = sorted(B.EXCEPTIONS, key=lambda e: (-(e[3] - e[4]), e[0]))
    return dumbbell(
        "Excepciones de estándar: plazo concedido y días abiertas",
        "Mancuernas con el plazo concedido y los días abiertos de diez excepciones: cuatro están vencidas, la de TLS 1.2 por 30 días, la de PHP vigente por 35, la de base de datos con soporte por 155 y la de API documentada por 120.",
        [(f"{e[0]} {e[1]}", float(e[4]), float(e[3])) for e in rows], unit="días", names=("Plazo concedido", "Días abiertas"), decimals=0,
        lower_is_better=True, width=1000, label_w=330,
        note="Cuatro de diez están vencidas; la más antigua, la de base de datos sin soporte, lleva 155 días de retraso. La de TLS (riesgo 3) es la única vencida de riesgo máximo: una excepción vencida es una decisión no renovada, no un permiso permanente.",
        note_kind="coral", foot=SUPUESTO)


def se622_conformidad() -> Fig:
    conf = {"Portal ciudadano": 6, "Cobranza y tesorería": 5, "CRM de atención": 4, "Gestor documental": 3, "Catastro GIS": 2,
            "Sistema de patentes": 2, "Sistema de permisos": 1, "Ficha social": 0}
    cats = list(conf)
    return grouped_bars(
        "Conformidad de cada aplicación con los seis estándares",
        "Barras horizontales con los estándares cumplidos de seis por aplicación: portal ciudadano 6, cobranza 5, CRM 4, gestor documental 3, catastro y patentes 2, sistema de permisos 1 y ficha social 0; la conformidad global es 47,9 por ciento.",
        cats, [("Estándares cumplidos de 6", [float(conf[c]) for c in cats], "teal")], unit="estándares cumplidos", horizontal=True, decimals=0, width=900,
        note="Conformidad global de 47,9 %. El estándar menos cumplido es el despliegue automatizado, con una sola aplicación de ocho; el sistema que apoya la capacidad más importante, permisos, cumple uno de seis.",
        note_kind="gold", foot=SUPUESTO)


def se622_tco() -> Fig:
    cats = ["3 años", "5 años", "8 años"]
    series = []
    for name, kind in (("Construir", "navy"), ("Comprar (SaaS)", "coral"), ("Reutilizar plataforma común", "teal")):
        vals = []
        for years in (3, 5, 8):
            t = B.tco(build=(360, 90, 120), buy=(60, 118, 150), reuse=(40, 75, 30), years=years)
            vals.append(float(t[name][0]))
        series.append((name, vals, kind))
    return grouped_bars(
        "Costo acumulado de construir, comprar o reutilizar según el horizonte",
        "Barras agrupadas con el costo acumulado en miles de unidades: a 3 años construir 630, comprar 414 y reutilizar 265; a 5 años 810, 650 y 415; a 8 años 1.080, 1.004 y 640; reutilizar es la más barata en los tres horizontes.",
        cats, series, unit="miles de ¤ acumulados", decimals=0, width=940,
        note="Reutilizar gana en los tres horizontes porque sus supuestos lo favorecen (costo inicial y anual bajos). Si el SaaS sube 8 % anual, su costo a cinco años pasa de 650 a 752: el precio fijo es un supuesto, no un dato.",
        note_kind="gold", foot=SUPUESTO)


# ---------------------------------------------------------------- SE-P51-C011
def _findings():
    cov = L.coverage()
    apps = {a[0]: a for a in L.APPLICATIONS}
    out = []
    for cid, name, imp, cur, tgt in L.CAPABILITIES:
        legacy = [apps[a][1] for a in cov[cid] if apps[a][3] != "vigente"]
        if imp >= 4 and legacy:
            out.append((imp * (tgt - cur + len(legacy)), f"{name}: legado", "legado"))
        if len(cov[cid]) >= 3:
            out.append((2 * len(cov[cid]), f"{name}: duplicidad", "duplicidad"))
    for a, caps in L.SUPPORTS.items():
        if not caps:
            out.append((3, f"{apps[a][1]}: sin capacidad", "huérfano"))
    for c in sorted({c for v in A.STAKEHOLDERS.values() for c in v}):
        if not any(c in cs for cs in A.VIEWPOINTS.values()):
            out.append((4, f"sin punto de vista: {c[:2]}", "preocupación"))
    n = len(A.raci_problems(A.RACI))
    if n:
        out.append((5 * n, "RACI con problemas", "RACI"))
    return sorted((f for f in out if f[0] > 0), key=lambda x: (-x[0], x[1]))


def se623_hallazgos() -> Fig:
    top = _findings()[:8]
    return grouped_bars(
        "Los ocho hallazgos más graves de la evaluación de Valle Claro",
        "Barras horizontales con la gravedad de los ocho primeros de 11 hallazgos: permisos de edificación por legado 25, gestión documental 12, patentes 12, duplicidades de patentes y permisos 8 cada una, servicios sociales 8, tránsito 6 y una preocupación sin punto de vista 4.",
        [t[1] for t in top], [("Gravedad", [float(t[0]) for t in top], "coral")], unit="puntos de gravedad", horizontal=True, decimals=0, width=980,
        note="El hallazgo más grave pesa más que los dos siguientes juntos (25 contra 24): la evaluación señala dónde empezar, no si el resto puede esperar. La gravedad es una fórmula del autor, no una medida externa.",
        note_kind="gold", foot=SUPUESTO)


def se623_fuentes() -> Fig:
    fs = _findings()
    kinds = ["legado", "duplicidad", "huérfano", "preocupación", "RACI"]
    cats = ["Hallazgos", "Gravedad"]
    series = []
    colors = {"legado": "navy", "duplicidad": "gold", "huérfano": "grey", "preocupación": "teal", "RACI": "coral"}
    for k in kinds:
        series.append((k, [float(sum(1 for f in fs if f[2] == k)), float(sum(f[0] for f in fs if f[2] == k))], colors[k]))
    return stacked_bars(
        "De dónde vienen los hallazgos: cantidad y gravedad",
        "Barras apiladas con 11 hallazgos y su gravedad según el tipo de origen: legado 4 hallazgos y 57 puntos, duplicidad 3 y 22, huérfano 1 y 3, preocupación sin punto de vista 3 y 12; el RACI no aporta hallazgos.",
        cats, series, unit="hallazgos o puntos", horizontal=True, decimals=0, width=980,
        note="Los hallazgos de legado son cuatro de once pero pesan 57 de 94 puntos (61 %). Contar hallazgos y sumar gravedad dan prioridades distintas; hay que mirar las dos.",
        note_kind="gold", foot=SUPUESTO)


def se623_flujo() -> Fig:
    f = Fig(1000, 400, "Los seis pasos del taller de evaluación institucional",
            "Seis pasos encadenados: inventariar aplicaciones y capacidades, calcular prioridad y apoyo, revisar las vistas frente a las preocupaciones, validar el reparto de decisiones, ordenar los hallazgos y redactar el informe con límites.")
    steps = [("1 Inventario\n18 aplicaciones, 14 capacidades", "navy"), ("2 Prioridad\nimportancia × brecha", "teal"), ("3 Vistas\n9 preocupaciones", "teal"),
             ("4 Decisiones\nRACI de 16", "teal"), ("5 Hallazgos\ngravedad", "gold"), ("6 Informe\ncon límites", "coral")]
    for i, (t, k) in enumerate(steps):
        x = 20 + (i % 3) * 330
        y = 40 + (i // 3) * 140
        f.box(x, y, 300, 90, t, k, 15)
        if i % 3 != 2:
            f.arrow([(x + 300, y + 45), (x + 330, y + 45)])
    f.arrow([(830, 130), (830, 160), (170, 160), (170, 180)])
    f.box(20, 300, 960, 70, "Cada paso produce un archivo comprobable; el informe separa lo medido en el inventario de lo supuesto por quien evalúa.", "plain", 14)
    return f


# ---------------------------------------------------------------- SE-P51-C012
def se624_cadena() -> Fig:
    f = Fig(1000, 380, "Cadena de trazabilidad del dossier de arquitectura",
            "Cadena de seis eslabones con sus cantidades en el dossier corregido: 3 capacidades, 4 requisitos, 2 ADR, 3 brechas, 3 paquetes de trabajo y 2 riesgos con control; cada eslabón apunta al anterior.")
    items = [("Capacidades\n3", "navy"), ("Requisitos\n4", "teal"), ("ADR\n2", "teal"), ("Brechas\n3", "gold"), ("Paquetes\n3", "gold"), ("Riesgos\ncon control 2", "coral")]
    for i, (t, k) in enumerate(items):
        x = 20 + i * 162
        f.box(x, 60, 140, 90, t, k, 15, bold=True)
        if i < 5:
            f.arrow([(x + 140, 105), (x + 162, 105)])
    f.box(20, 190, 960, 70, "Regla: nada flota. Todo requisito apunta a una capacidad dentro del alcance, todo ADR cita un requisito y dos alternativas, todo paquete nace de una brecha y todo riesgo tiene un control.", "plain", 14)
    f.box(20, 280, 960, 70, "En el dossier defectuoso el verificador encuentra seis violaciones; en el corregido, ninguna.", "gold", 14)
    return f


def se624_defectos() -> Fig:
    cats = ["Requisito fuera de alcance", "ADR sin requisito", "ADR con pocas alternativas", "Paquete sin brecha", "Brecha sin paquete", "Riesgo sin control"]
    return grouped_bars(
        "Violaciones de trazabilidad: dossier defectuoso y corregido",
        "Barras con seis tipos de violación, una cada uno en el dossier defectuoso: requisito fuera de alcance, ADR sin requisito, ADR con pocas alternativas, paquete sin brecha, brecha sin paquete y riesgo sin control; el dossier corregido tiene cero.",
        cats, [("Dossier defectuoso", [1.0] * 6, "coral"), ("Dossier corregido", [0.0] * 6, "teal")],
        unit="violaciones", decimals=0, width=980,
        note="Seis violaciones sembradas, seis encontradas. El verificador comprueba que las piezas se refieren unas a otras; no comprueba que las decisiones sean buenas ni que las cifras sean ciertas.",
        note_kind="gold", foot=EJEC)


def se624_secciones() -> Fig:
    cats = ["Capacidades", "Requisitos", "ADR", "Brechas", "Paquetes de trabajo", "Riesgos"]
    vals = [3.0, 4.0, 2.0, 3.0, 3.0, 2.0]
    return grouped_bars(
        "Elementos trazables por sección del dossier corregido",
        "Barras horizontales con los elementos de cada sección: 3 capacidades, 4 requisitos, 2 ADR, 3 brechas, 3 paquetes y 2 riesgos, 17 en total; los que se verifican como trazables son 11.",
        cats, [("Elementos", vals, "teal")], unit="elementos", horizontal=True, decimals=0, width=860,
        note="El dossier mínimo tiene 17 elementos en seis secciones, de los cuales 11 (requisitos, ADR, paquetes y riesgos) se verifican por trazabilidad. Un dossier real tiene muchos más: el método escala, el tamaño no es el criterio.",
        note_kind="gold", foot=EJEC)


FIGURES = {
    "se-p51-c007-capas.svg": se619_capas, "se-p51-c007-impacto.svg": se619_impacto, "se-p51-c007-notaciones.svg": se619_notaciones,
    "se-p51-c008-hoja-ruta.svg": se620_hoja_ruta, "se-p51-c008-capacidad.svg": se620_capacidad, "se-p51-c008-uso.svg": se620_uso,
    "se-p51-c009-matriz.svg": se621_matriz, "se-p51-c009-sensibilidad.svg": se621_sensibilidad, "se-p51-c009-excluyente.svg": se621_excluyente,
    "se-p51-c010-excepciones.svg": se622_excepciones, "se-p51-c010-conformidad.svg": se622_conformidad, "se-p51-c010-tco.svg": se622_tco,
    "se-p51-c011-hallazgos.svg": se623_hallazgos, "se-p51-c011-fuentes.svg": se623_fuentes, "se-p51-c011-flujo.svg": se623_flujo,
    "se-p51-c012-cadena.svg": se624_cadena, "se-p51-c012-defectos.svg": se624_defectos, "se-p51-c012-secciones.svg": se624_secciones,
}
