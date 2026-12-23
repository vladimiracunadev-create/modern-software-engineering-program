"""Figuras de SE-P51-C001 a SE-P51-C006 (Parte 51: arquitectura empresarial, parte 1).

Los datos salen de ejecutar `experiments_part51_a.py` sobre el caso ficticio de la Municipalidad de Valle Claro
(semilla 51, solo biblioteca estándar). Los puntajes y las cifras de entrada son supuestos del autor.
"""
from __future__ import annotations

import math

import experiments_part51_a as A
import experiments_part51_lab as L
from figure_kit import Fig, grouped_bars, heatmap, stacked_bars, timeline

EJEC = "Datos sintéticos de la Municipalidad de Valle Claro (ficticia); código ejecutado con CPython 3.12 y solo biblioteca estándar, semilla 51."
SUPUESTO = "Los puntajes y las cifras de entrada son supuestos del autor para mostrar un método, no mediciones de una institución real."


def pct(v: float) -> str:
    return f"{v:.0f}".replace(".", ",") + " %"


# ---------------------------------------------------------------- SE-P51-C001
def se613_solapes() -> Fig:
    roles = A.ROLES
    values = []
    for a in roles:
        row = []
        for b in roles:
            row.append(float(sum(1 for r in A.RACI.values() if a in r and b in r)) if a != b else None)
        values.append(row)
    top = max(v for row in values for v in row if v is not None)
    return heatmap(
        "Decisiones que dos especialidades de arquitectura comparten",
        "Mapa de calor de 15 especialidades por 15: en cada celda, cuántas de las 16 decisiones de la Municipalidad de Valle Claro involucran a las dos; el par de seguridad y nube comparte 5 y 41 de 105 pares no coinciden nunca.",
        roles, roles, values, unit="decisiones compartidas", scale="teal", decimals=0, cell_h=34, width=980,
        highlight=[(roles.index("SEC"), roles.index("CLD")), (roles.index("CLD"), roles.index("SEC"))],
        note=f"El par que más coincide es seguridad y nube, con {top:.0f} decisiones de 16: ahí es donde una frontera difusa cuesta más. 41 de los 105 pares posibles no comparten ninguna decisión.",
        note_kind="gold", foot=EJEC)


def se613_capas() -> Fig:
    f = Fig(1000, 520, "Dónde actúa cada especialidad entre la estrategia y la operación",
            "Cinco capas apiladas, de la estrategia a la operación, con las especialidades de arquitectura que deciden en cada una y las preguntas que responde la capa; la seguridad y la plataforma cruzan todas.")
    layers = [
        ("Estrategia y negocio", "¿Qué capacidades necesita la institución?", "Empresarial · Negocio · Transformación digital", "navy"),
        ("Información y datos", "¿Qué se sabe, de quién y con qué calidad?", "Información · Datos", "teal"),
        ("Aplicaciones y soluciones", "¿Qué sistemas lo resuelven de punta a punta?", "Soluciones · Software · Aplicaciones · Integración · Sistemas", "gold"),
        ("Tecnología e infraestructura", "¿Sobre qué se ejecuta y con qué costo?", "Tecnología · Infraestructura · Nube", "grey"),
        ("Operación del producto", "¿Cómo se entrega y se mantiene?", "Plataforma", "coral"),
    ]
    y = 20
    for name, question, who, kind in layers:
        f.box(20, y, 190, 70, name, kind, 14, bold=True)
        f.box(222, y, 330, 70, question, "plain", 14)
        f.box(564, y, 330, 70, who, "plain", 14)
        y += 86
    f.box(906, 20, 80, 414, "Seguridad cruza todas las capas", "coral", 14, bold=True)
    f.box(20, 456, 874, 44, "Una misma pregunta suele caer en dos capas: por eso cada decisión necesita un único responsable final.", "gold", 14)
    return f


def se613_carga() -> Fig:
    cats = A.ROLES
    ar = []
    part = []
    for r in cats:
        a = sum(1 for row in A.RACI.values() if row.get(r) in ("A", "R"))
        p = sum(1 for row in A.RACI.values() if r in row)
        ar.append(a)
        part.append(p - a)
    return stacked_bars(
        "Cuánto decide o ejecuta cada especialidad y cuánto solo participa",
        "Barras apiladas por especialidad: decisiones donde es responsable final o ejecuta y decisiones donde solo es consultada o informada; la de seguridad participa en 11 de 16 y decide o ejecuta solo en 3.",
        cats, [("Decide o ejecuta", ar, "navy"), ("Consultada o informada", part, "grey")],
        unit="decisiones de 16", horizontal=False, decimals=0, width=980,
        note="Seguridad participa en 11 de 16 decisiones y decide en 3: es un cuello de botella si no tiene criterios publicados. Plataforma solo aparece en 1; si decide poco puede ser un rol subutilizado o una frontera mal trazada.",
        note_kind="coral", foot=EJEC)


# ---------------------------------------------------------------- SE-P51-C002
def _prior():
    apps = {a[0]: a for a in L.APPLICATIONS}
    cov = L.coverage()
    rows = []
    for cid, name, imp, cur, tgt in L.CAPABILITIES:
        rows.append((name, imp * (tgt - cur), cid))
    rows.sort(key=lambda r: (-r[1], r[2]))
    return rows, apps, cov


def se614_prioridad() -> Fig:
    rows, _, _ = _prior()
    top = rows[:10]
    return grouped_bars(
        "Prioridad de inversión por capacidad: importancia por brecha de madurez",
        "Barras horizontales con las diez capacidades de mayor prioridad: atención ciudadana, permisos de edificación y emergencias empatan en 10; catastro, transparencia y gestión documental siguen con 8; las cinco primeras concentran 46 de 70 puntos.",
        [r[0] for r in top], [("Prioridad (importancia × brecha)", [r[1] for r in top], "teal")],
        unit="puntos", horizontal=True, decimals=0, width=980,
        note="Las cinco primeras concentran 46 de 70 puntos (65,7 %). Un empate (tres capacidades con 10) no se resuelve con el puntaje: se resuelve con dependencias y riesgo.",
        note_kind="gold", foot=SUPUESTO)


def se614_estado() -> Fig:
    rows, apps, cov = _prior()
    names = [c[1] for c in L.CAPABILITIES]
    vals = []
    for cid, name, imp, cur, tgt in L.CAPABILITIES:
        v = [sum(1 for a in cov[cid] if apps[a][3] == s) for s in ("vigente", "legado", "planilla")]
        vals.append([float(x) for x in v])
    return heatmap(
        "Aplicaciones que sostienen cada capacidad, según su estado",
        "Mapa de calor de 14 capacidades por tres estados de aplicación; permisos de edificación se apoya en una aplicación vigente, dos legadas y una planilla, y patentes comerciales en dos vigentes, una legada y una planilla.",
        names, ["Vigente", "Legado", "Planilla"], vals, unit="aplicaciones", scale="coral", decimals=0, cell_h=34, width=900,
        highlight=[(1, 1), (1, 2), (2, 1), (2, 2)],
        note="Atención ciudadana y permisos de edificación tienen la misma prioridad (10), pero la primera se apoya solo en aplicaciones vigentes y la segunda en tres legadas o planillas de cuatro. La cuenta de aplicaciones no mide cuánto del proceso soporta cada una.",
        note_kind="gold", foot=SUPUESTO)


def se614_cadena() -> Fig:
    f = Fig(1000, 470, "Cadena de valor de Valle Claro con las capacidades priorizadas",
            "Cadena de valor con cinco actividades primarias y cinco de apoyo; en coral las capacidades de prioridad 10 u 8 (atención, permisos, emergencias, catastro, transparencia y gestión documental) y en gris las de prioridad cero.")
    prim = [("Atender", "Atención ciudadana", "coral"), ("Autorizar", "Permisos de edificación", "coral"),
            ("Recaudar", "Recaudación y tributos", "gold"), ("Servir el territorio", "Catastro y gestión territorial", "coral"),
            ("Proteger", "Emergencias y seguridad", "coral")]
    f.text(500, 28, "Actividades primarias", 15, "middle", 700)
    for i, (a, c, k) in enumerate(prim):
        x = 20 + i * 194
        f.box(x, 44, 182, 56, a, "navy", 15, bold=True)
        f.box(x, 108, 182, 56, c, k, 14)
    f.text(500, 206, "Actividades de apoyo", 15, "middle", 700)
    sup = [("Gestión documental", "coral"), ("Transparencia y datos abiertos", "coral"), ("Gestión financiera", "grey"),
           ("Gestión de personas", "grey"), ("Compras y contratos", "gold")]
    for i, (c, k) in enumerate(sup):
        f.box(20 + i * 192, 222, 180, 70, c, k, 14)
    f.box(20, 316, 960, 54, "Prioridad 10 u 8 (coral) · 3 a 5 (dorado) · 0 (gris): las capacidades que no necesitan inversión también se registran, porque definen qué no se toca.", "plain", 14)
    f.box(20, 386, 960, 60, "La cadena ordena por flujo de valor; la tabla de prioridad ordena por inversión. Una capacidad de apoyo (documental) puede frenar una primaria (permisos).", "gold", 14)
    return f


# ---------------------------------------------------------------- SE-P51-C003
def se615_adm() -> Fig:
    f = Fig(1000, 600, "El ciclo del método de desarrollo de la arquitectura (ADM) de TOGAF",
            "Ciclo de nueve fases alrededor de la gestión de requisitos: preliminar, visión, negocio, sistemas de información, tecnología, oportunidades, migración, gobierno de la implementación y gestión del cambio; la vuelta a una fase anterior es una iteración válida.")
    cx, cy, r = 500, 290, 215
    names = [("Preliminar", "grey"), ("A. Visión", "navy"), ("B. Negocio", "teal"), ("C. Sistemas de información", "teal"),
             ("D. Tecnología", "teal"), ("E. Oportunidades y soluciones", "gold"), ("F. Planificación de la migración", "gold"),
             ("G. Gobierno de la implementación", "coral"), ("H. Gestión del cambio", "coral")]
    pts = []
    for i, (n, k) in enumerate(names):
        ang = -math.pi / 2 + i * 2 * math.pi / len(names)
        x, y = cx + r * math.cos(ang) * 1.18, cy + r * math.sin(ang)
        pts.append((x, y))
        f.box(x - 80, y - 28, 160, 56, n, k, 13, bold=True)
    for i in range(len(pts)):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % len(pts)]
        dx, dy = x2 - x1, y2 - y1
        d = math.hypot(dx, dy)
        sx, sy = x1 + dx / d * 62, y1 + dy / d * 34
        ex, ey = x2 - dx / d * 62, y2 - dy / d * 34
        f.arrow([(sx, sy), (ex, ey)])
    f.box(cx - 95, cy - 38, 190, 76, "Gestión de requisitos (continua)", "plain", 14, bold=True)
    f.box(20, 556, 960, 36, "Cada fase puede devolver al ciclo a una anterior; los requisitos se actualizan en todas, no solo en una.", "gold", 13)
    return f


def se615_bitacoras() -> Fig:
    log = [("Preliminar", True), ("A", True), ("B", True), ("C", True), ("D", True), ("B", True), ("E", True),
           ("F", True), ("G", True), ("H", True), ("A", True), ("B", True)]
    order = ["Preliminar", "A", "B", "C", "D", "E", "F", "G", "H"]
    kinds = {"Preliminar": "grey", "A": "navy", "B": "teal", "C": "teal", "D": "teal", "E": "gold", "F": "gold", "G": "coral", "H": "coral"}
    lanes = []
    for ph in order:
        segs = [(i, i + 1, ph if ph != "Preliminar" else "P", kinds[ph]) for i, (p, _) in enumerate(log) if p == ph]
        lanes.append((ph if ph == "Preliminar" else f"Fase {ph}", segs))
    return timeline(
        "Una bitácora iterativa del ADM: 12 pasos y ningún hallazgo",
        "Línea de tiempo con una fila por fase del ADM y los doce pasos de una bitácora iterativa: preliminar, A, B, C, D, vuelta a B, E, F, G, H, nueva vuelta a A y B; el verificador no encuentra hallazgos, mientras que saltar de A a E produce tres y omitir los requisitos produce cinco.",
        lanes, unit="paso", t_max=12, ticks=list(range(0, 13)), width=980, lane_h=40, label_w=120,
        note="La vuelta a B en el paso 6 y el nuevo ciclo A–B al final son legítimos: el verificador rechaza saltarse fases (A a E, tres hallazgos) y no actualizar requisitos (cinco). Una bitácora limpia no prueba que el contenido de las fases sea bueno.",
        note_kind="gold", foot=SUPUESTO)


def se615_bloques() -> Fig:
    f = Fig(1000, 470, "Bloques de arquitectura y las soluciones que los realizan",
            "Cinco bloques de arquitectura de la visión objetivo emparejados con sus soluciones candidatas: dos con solución vigente, dos que dependen solo de aplicaciones legadas y uno sin ninguna solución, la identidad ciudadana.")
    abb = [("Atender trámites en línea", "ok"), ("Gestionar permisos de edificación", "solo legado"),
           ("Publicar datos abiertos", "ok"), ("Gestionar identidad ciudadana", "sin solución"), ("Integrar sistemas", "solo legado")]
    sbb = {"Atender trámites en línea": "Portal ciudadano · CRM de atención", "Gestionar permisos de edificación": "Sistema de permisos (PHP 5.6)",
           "Publicar datos abiertos": "Portal de transparencia", "Gestionar identidad ciudadana": "ninguna",
           "Integrar sistemas": "Bus de integración (ESB legado)"}
    color = {"ok": "teal", "solo legado": "gold", "sin solución": "coral"}
    f.text(240, 24, "ABB: qué se necesita", 15, "middle", 700)
    f.text(760, 24, "SBB: con qué se cumple", 15, "middle", 700)
    for i, (n, st) in enumerate(abb):
        y = 40 + i * 70
        f.box(20, y, 440, 54, n, "navy", 14, bold=True)
        f.box(540, y, 440, 54, sbb[n], color[st], 14, dashed=(st == "sin solución"))
        f.arrow([(460, y + 27), (540, y + 27)], st, dashed=(st == "sin solución"), label_at=(500, y + 18))
    f.box(20, 400, 960, 54, "Teal: cumplido · dorado: cumplido solo con legado · coral discontinuo: sin solución. 13 de las 18 aplicaciones del inventario quedan fuera de este alcance.", "plain", 14)
    return f


# ---------------------------------------------------------------- SE-P51-C004
def se616_cobertura() -> Fig:
    concerns = sorted({c for v in A.STAKEHOLDERS.values() for c in v})
    vps = list(A.VIEWPOINTS)
    values = []
    for c in concerns:
        row = []
        for v in vps:
            if c in A.VIEWPOINTS[v]:
                row.append(2.0 if v in A.VIEWS_DONE else 1.0)
            else:
                row.append(0.0)
        values.append(row)
    return heatmap(
        "Preocupaciones de las partes interesadas frente a los puntos de vista",
        "Mapa de calor de nueve preocupaciones por cinco puntos de vista: 2 si el punto de vista la enmarca y su vista está construida, 1 si la enmarca pero la vista falta y 0 si no la enmarca; rendición de cuentas, accesibilidad y acceso mínimo no tienen ningún punto de vista.",
        concerns, vps, values, unit="0 no enmarca · 1 enmarca sin vista · 2 enmarca con vista", scale="navy", decimals=0, cell_h=40, width=980,
        highlight=[(0, 0), (5, 0), (8, 0)],
        note="Tres preocupaciones no tienen punto de vista (K1, K6, K9) y cuatro no tienen vista construida. La privacidad de datos solo la enmarca el punto de vista de escenarios, cuya vista falta.",
        note_kind="coral", foot=SUPUESTO)


def se616_utilidad() -> Fig:
    scen = [(3, 2), (3, 3), (2, 2), (3, 2), (3, 3), (2, 1), (2, 2), (2, 1)]
    grid = [[0.0] * 3 for _ in range(3)]
    for imp, dif in scen:
        grid[3 - imp][dif - 1] += 1
    return heatmap(
        "Árbol de utilidad: escenarios de calidad por importancia y dificultad",
        "Mapa de calor 3 por 3 con los ocho escenarios de calidad: dos de importancia 3 y dificultad 3, dos de importancia 3 y dificultad 2, dos de importancia 2 y dificultad 2 y dos de importancia 2 y dificultad 1; cuatro quedan en el cuadrante de riesgo alto.",
        ["Importancia 3", "Importancia 2", "Importancia 1"], ["Dificultad 1", "Dificultad 2", "Dificultad 3"], grid,
        unit="escenarios", scale="coral", decimals=0, cell_h=60, width=760, highlight=[(0, 1), (0, 2)],
        note="Los dos escenarios de importancia 3 y dificultad 3 (disponibilidad y recuperación) son los puntos de sensibilidad que el análisis debe examinar primero; el resto se revisa si hay tiempo.",
        note_kind="gold", foot=SUPUESTO)


def se616_vistas() -> Fig:
    f = Fig(1000, 520, "El modelo de vistas 4+1 aplicado al sistema de permisos",
            "Cuatro vistas alrededor de los escenarios: la lógica con los objetos del dominio, la de procesos con la concurrencia, la de desarrollo con los módulos y la física con el despliegue; los escenarios las enlazan y en el ejemplo falta construir su propia vista.")
    f.box(380, 215, 240, 90, "Escenarios\n(casos de uso, +1)", "gold", 15, bold=True, dashed=True)
    f.box(20, 30, 400, 110, "Vista lógica\nExpediente, trámite, solicitante: el dominio", "teal", 14)
    f.box(580, 30, 400, 110, "Vista de procesos\nRevisión concurrente, esperas, tiempos", "teal", 14)
    f.box(20, 380, 400, 110, "Vista de desarrollo\nMódulos, equipos, dependencias", "teal", 14)
    f.box(580, 380, 400, 110, "Vista física\nServidores, red, continuidad", "teal", 14)
    for (x1, y1, x2, y2) in ((420, 100, 440, 215), (580, 100, 560, 215), (420, 420, 440, 305), (580, 420, 560, 305)):
        f.arrow([(x1, y1), (x2, y2)], dashed=True)
    f.box(20, 150, 340, 54, "Quien responde por la ley y el expediente", "plain", 13)
    f.box(640, 310, 340, 54, "Quien opera y paga el servicio", "plain", 13)
    return f


# ---------------------------------------------------------------- SE-P51-C005
def se617_niveles() -> Fig:
    good, _ = A.c4_models()
    cnt = {}
    for e in good["elements"].values():
        cnt[e["type"]] = cnt.get(e["type"], 0) + 1
    f = Fig(1000, 470, "Los cuatro niveles de zoom del modelo C4 y cuánto contiene cada uno",
            "Cuatro niveles concéntricos del modelo C4 para el sistema de permisos: contexto con 2 personas, 1 sistema y 2 sistemas externos; contenedores con 4; componentes con 1; código sin elementos modelados; más los diagramas complementarios.")
    levels = [("1 · Contexto", f"{cnt['person']} personas, {cnt['system']} sistema, {cnt['external']} externos", "navy"),
              ("2 · Contenedores", f"{cnt['container']} contenedores: web, API, base y cola", "teal"),
              ("3 · Componentes", f"{cnt['component']} componente modelado", "gold"),
              ("4 · Código", "0 elementos: se genera del código, no se dibuja", "grey")]
    for i, (n, d, k) in enumerate(levels):
        x = 20 + i * 18
        f.box(x, 30 + i * 90, 960 - 2 * x, 78, "", k)
        f.text(x + 20, 62 + i * 90, n, 17, "start", 700, "#ffffff" if k == "navy" else "#142231")
        f.text(x + 20, 88 + i * 90, d, 14, "start", 400, "#ffffff" if k == "navy" else "#142231")
    f.box(20, 396, 960, 56, "Complementarios: panorama del sistema, diagramas dinámicos (un flujo concreto) y de despliegue (dónde corre cada contenedor).", "plain", 14)
    return f


def se617_reglas() -> Fig:
    good, bad = A.c4_models()
    def count(model):
        out = {}
        for p in A.c4_check(model):
            out[p.split()[0]] = out.get(p.split()[0], 0) + 1
        return out
    b, g = count(bad), count(good)
    rules = ["R1", "R2", "R3", "R4", "R5", "R6", "R8", "R9"]
    return grouped_bars(
        "Hallazgos del verificador C4 por regla, antes y después de corregir",
        "Barras agrupadas con los hallazgos del modelo defectuoso por regla: R8 (elementos sin relación) con dos hallazgos y una cada una R1 (sin descripción), R2 (sin protocolo), R3 (extremo inexistente), R4 (persona a componente), R5 (sin tecnología), R6 (fuera de un sistema) y R9 (contenedor Docker); el corregido tiene cero.",
        rules, [("Modelo defectuoso", [float(b.get(r, 0)) for r in rules], "coral"), ("Modelo corregido", [float(g.get(r, 0)) for r in rules], "teal")],
        unit="hallazgos", decimals=0, width=900,
        note="Nueve hallazgos se siembran a propósito y el verificador los encuentra todos; con el modelo corregido encuentra cero. Que no encuentre errores no demuestra que el modelo describa el sistema real: solo que es consistente consigo mismo.",
        note_kind="gold", foot=EJEC)


def se617_contenedores() -> Fig:
    f = Fig(1000, 520, "Diagrama de contenedores del sistema de permisos (modelo corregido)",
            "Diagrama C4 de contenedores: el ciudadano y el funcionario usan la aplicación web por HTTPS; esta llama a la API por JSON sobre HTTPS; la API usa PostgreSQL por SQL con TLS, publica a RabbitMQ por AMQP y llama a la pasarela de pagos y a los servicios de identidad por HTTPS.")
    f.box(40, 24, 150, 50, "Ciudadano", "plain", 14, bold=True)
    f.box(240, 24, 150, 50, "Funcionario", "plain", 14, bold=True)
    f.group(20, 110, 700, 330, "Sistema de permisos", "grey")
    f.box(60, 150, 190, 90, "Aplicación web\nReact 18", "teal", 14)
    f.box(300, 150, 190, 90, "API de permisos\nJava 21 / Spring Boot", "teal", 14)
    f.box(540, 150, 150, 90, "Cola de eventos\nRabbitMQ", "teal", 14)
    f.box(300, 330, 190, 90, "Base de expedientes\nPostgreSQL 16", "teal", 14)
    f.box(760, 150, 220, 70, "Pasarela de pagos\n(externo)", "grey", 14)
    f.box(760, 260, 220, 70, "SII y Registro Civil\n(externo)", "grey", 14)
    f.arrow([(115, 74), (150, 150)], "HTTPS", label_at=(75, 120)); f.arrow([(315, 74), (230, 150)], "HTTPS", label_at=(310, 120))
    f.arrow([(250, 195), (300, 195)], "JSON/HTTPS", label_at=(275, 184))
    f.arrow([(395, 240), (395, 330)], "SQL/TLS", label_at=(440, 290))
    f.arrow([(490, 195), (540, 195)], "AMQP", label_at=(515, 184))
    f.arrow([(490, 170), (760, 185)], "HTTPS", label_at=(640, 128))
    f.arrow([(490, 215), (760, 295)], "HTTPS", label_at=(660, 270))
    f.box(20, 456, 960, 50, "Cada flecha dice qué hace y con qué protocolo; «contenedor» aquí es una unidad desplegable de C4, no un contenedor de Docker.", "gold", 14)
    return f


# ---------------------------------------------------------------- SE-P51-C006
def se618_proceso() -> Fig:
    f = Fig(1000, 520, "Proceso de permiso de edificación en notación BPMN simplificada",
            "Proceso con recepción, revisión de admisibilidad, una compuerta que devuelve el expediente incompleto al solicitante, revisión técnica con un ciclo de observaciones y un temporizador de 15 días que cierra por inactividad, pago de derechos y emisión.")
    f.box(20, 30, 100, 50, "Inicio:\nsolicitud", "grey", 13)
    f.box(150, 30, 150, 50, "Recepción", "teal", 14)
    f.box(330, 30, 190, 50, "Revisión de admisibilidad", "teal", 14)
    f.box(550, 30, 140, 50, "¿Completo?", "gold", 14, bold=True)
    f.box(550, 130, 190, 50, "Solicitante completa", "plain", 14)
    f.box(720, 30, 140, 50, "Revisión técnica", "teal", 14)
    f.box(720, 130, 140, 50, "¿Observaciones?", "gold", 14, bold=True)
    f.box(720, 230, 190, 50, "Solicitante responde", "plain", 14)
    f.box(540, 230, 150, 50, "Temporizador 15 días", "coral", 14)
    f.box(150, 330, 200, 50, "Cierre por inactividad", "coral", 14)
    f.box(540, 330, 150, 50, "Pago de derechos", "teal", 14)
    f.box(720, 330, 150, 50, "Emisión", "teal", 14)
    f.box(890, 330, 90, 50, "Fin", "grey", 14)
    f.arrow([(120, 55), (150, 55)]); f.arrow([(300, 55), (330, 55)]); f.arrow([(520, 55), (550, 55)])
    f.arrow([(620, 80), (620, 130)], "no 12 %", label_at=(670, 110))
    f.arrow([(550, 155), (520, 155), (520, 80)])
    f.arrow([(690, 55), (720, 55)], "sí")
    f.arrow([(790, 80), (790, 130)])
    f.arrow([(790, 180), (790, 230)], "sí 25 %", label_at=(840, 210))
    f.arrow([(720, 255), (690, 255)], "", dashed=True)
    f.arrow([(615, 280), (615, 330)], "no responde", label_at=(580, 312))
    f.arrow([(540, 355), (350, 355)])
    f.arrow([(860, 155), (930, 155), (930, 330)], "no", label_at=(900, 145))
    f.arrow([(690, 355), (720, 355)]); f.arrow([(870, 355), (890, 355)])
    f.box(20, 410, 960, 90, "Compuertas en dorado, esperas en blanco, temporizador y cierre en coral. En la simulación de 20.000 expedientes: 12,0 % vuelve por incompleto, 25 % de los revisados recibe observaciones y 1,87 % se cierra por el temporizador.", "plain", 14)
    return f


def se618_tiempos() -> Fig:
    cats = ["Revisión técnica", "Revisión de admisibilidad", "Pago de derechos", "Respuesta del solicitante", "Emisión", "Recepción"]
    vals = [45.9, 14.7, 13.6, 12.6, 7.1, 6.1]
    return grouped_bars(
        "Dónde se va el tiempo de un permiso: participación por actividad",
        "Barras horizontales con el porcentaje del tiempo acumulado de 20.000 expedientes simulados: revisión técnica 45,9, revisión de admisibilidad 14,7, pago de derechos 13,6, respuesta del solicitante 12,6, emisión 7,1 y recepción 6,1; mediana de 16,4 días y p90 de 30,9.",
        cats, [("% del tiempo acumulado", vals, "teal")], unit="% del tiempo", horizontal=True, decimals=1, width=940,
        note="La mediana es de 16,4 días, pero el p90 llega a 30,9 y el p99 a 49,7: el promedio esconde la cola. La mitad del tiempo es una sola actividad, y el pago, que no es trabajo del municipio, pesa lo mismo que la respuesta del solicitante.",
        note_kind="gold", foot="Simulación con tiempos lognormales elegidos por el autor (semilla 51); no es una medición de ningún municipio.")


def se618_dmn() -> Fig:
    destinos = ["vivienda", "comercial", "industrial", "equipamiento"]
    bands = [(0, 50), (50, 100), (100, 140), (140, 600)]
    vals = []
    for d in destinos:
        row = []
        for lo, hi in bands:
            worst = 1
            for s in range(lo, hi, 10):
                hits = [r for r in A.DMN_RULES if r[2] == d and r[0] <= s < r[1]]
                if not hits:
                    worst = 0
                    break
                if len({h[3] for h in hits}) > 1:
                    worst = 2
            row.append(float(worst))
        vals.append(row)
    return heatmap(
        "Cobertura de la tabla de decisión DMN antes de corregirla",
        "Mapa de calor de cuatro destinos por cuatro tramos de superficie: 1 si una regla única aplica, 0 si ninguna aplica y 2 si dos reglas dan resultados distintos; equipamiento queda sin regla en los cuatro tramos y industrial entra en conflicto entre 100 y 600 metros cuadrados.",
        destinos, ["0–50 m²", "50–100 m²", "100–140 m²", "140–600 m²"], vals,
        unit="0 hueco · 1 correcta · 2 conflicto", scale="coral", decimals=0, cell_h=56, width=900, highlight=[(3, 0), (3, 1), (3, 2), (3, 3), (2, 2), (2, 3)],
        note="60 combinaciones sin regla (todas de equipamiento) y 50 en conflicto (industrial); con una regla eliminada y otra añadida, cero y cero. Una tabla sin huecos ni conflictos es completa y no ambigua, no necesariamente correcta.",
        note_kind="coral", foot=SUPUESTO)


FIGURES = {
    "se-p51-c001-solapes.svg": se613_solapes, "se-p51-c001-capas.svg": se613_capas, "se-p51-c001-carga.svg": se613_carga,
    "se-p51-c002-prioridad.svg": se614_prioridad, "se-p51-c002-estado.svg": se614_estado, "se-p51-c002-cadena.svg": se614_cadena,
    "se-p51-c003-adm.svg": se615_adm, "se-p51-c003-bitacoras.svg": se615_bitacoras, "se-p51-c003-bloques.svg": se615_bloques,
    "se-p51-c004-cobertura.svg": se616_cobertura, "se-p51-c004-utilidad.svg": se616_utilidad, "se-p51-c004-vistas.svg": se616_vistas,
    "se-p51-c005-niveles.svg": se617_niveles, "se-p51-c005-reglas.svg": se617_reglas, "se-p51-c005-contenedores.svg": se617_contenedores,
    "se-p51-c006-proceso.svg": se618_proceso, "se-p51-c006-tiempos.svg": se618_tiempos, "se-p51-c006-dmn.svg": se618_dmn,
}
