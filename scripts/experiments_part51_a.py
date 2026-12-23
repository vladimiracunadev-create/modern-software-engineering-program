"""Experimentos de SE-P51-C001 a SE-P51-C006 (Parte 51): especialidades, capacidades, ADM, 42010, C4, BPMN y DMN.

Uso: python scripts/experiments_part51_a.py [613|614|615|616|617|618]

Caso conductor: *Municipalidad de Valle Claro* (ficticia). Biblioteca estándar, semilla 51.
Los datos son supuestos del autor; sirven para mostrar métodos, no para medir instituciones reales.
"""
from __future__ import annotations

import sys

import experiments_part51_lab as L
from experiments_part51_lab import es, table


# ====================================================================== SE-P51-C001
ROLES = ["EA", "BA", "SOL", "SWA", "APP", "TEC", "INF", "DAT", "INT", "SEC", "CLD", "INFO", "DTA", "SYS", "PLT"]

# decisión -> {rol: letra}; cada decisión tiene exactamente una A.
RACI = {
    "D01 Priorizar capacidades donde invertir": {"EA": "A", "BA": "R", "DTA": "C", "SOL": "C"},
    "D02 Fijar los principios de arquitectura": {"EA": "A", "BA": "R", "TEC": "R", "SEC": "C", "DAT": "C"},
    "D03 Modelar el proceso de permisos": {"BA": "A", "APP": "C", "INFO": "C"},
    "D04 Elegir el estilo de la aplicación de permisos": {"SWA": "A", "APP": "R", "SOL": "C", "INF": "C"},
    "D05 Diseñar la solución «permiso en línea»": {"SOL": "A", "SWA": "R", "DAT": "C", "INT": "C", "SEC": "C", "INF": "C", "BA": "C"},
    "D06 Definir el contrato de la API de permisos": {"INT": "A", "SWA": "R", "APP": "C", "SEC": "C"},
    "D07 Elegir el motor de base de datos": {"DAT": "A", "SWA": "C", "INF": "C", "SEC": "C", "CLD": "C"},
    "D08 Clasificar los datos personales": {"DAT": "A", "INFO": "R", "SEC": "R"},
    "D09 Diseñar las zonas de red": {"INF": "A", "SEC": "R", "SYS": "C", "CLD": "C"},
    "D10 Elegir proveedor y región de nube": {"CLD": "A", "SEC": "C", "TEC": "C", "SOL": "C", "EA": "I"},
    "D11 Elegir la plataforma de identidad": {"SEC": "A", "INT": "R", "CLD": "C", "TEC": "C"},
    "D12 Fijar las tecnologías aprobadas": {"TEC": "A", "EA": "C", "INF": "C", "CLD": "C", "SWA": "C"},
    "D13 Definir la plataforma de despliegue": {"PLT": "A", "INF": "C", "CLD": "C", "SEC": "C"},
    "D14 Aprobar una excepción de estándar": {"EA": "A", "SEC": "C", "TEC": "C", "SOL": "C"},
    "D15 Fijar la hoja de ruta digital": {"DTA": "A", "EA": "R", "BA": "C", "SOL": "C"},
    "D16 Definir las interfaces del sistema de emergencias": {"SYS": "A", "SWA": "R", "INT": "C", "SEC": "C"},
}


def raci_problems(raci: dict) -> list[str]:
    problems = []
    for decision, row in raci.items():
        accountable = [r for r, v in row.items() if v == "A"]
        if len(accountable) != 1:
            problems.append(f"{decision.split()[0]}: {len(accountable)} responsables finales")
        if not any(v in ("A", "R") for v in row.values()):
            problems.append(f"{decision.split()[0]}: nadie ejecuta")
    return problems


def e613():
    """Dos especialidades pueden decidir lo mismo: validación de RACI y solapamientos entre las 15 especialidades."""
    print(f"Decisiones: {len(RACI)}; especialidades: {len(ROLES)}")
    print("Problemas del RACI vigente:", raci_problems(RACI) or "ninguno")
    roto = {k: dict(v) for k, v in RACI.items()}
    roto["D05 Diseñar la solución «permiso en línea»"]["SWA"] = "A"
    roto["D13 Definir la plataforma de despliegue"] = {"INF": "C", "CLD": "C"}
    print("Problemas de un RACI roto a propósito:", raci_problems(roto))
    load = {r: [0, 0] for r in ROLES}
    for row in RACI.values():
        for r, v in row.items():
            if v in ("A", "R"):
                load[r][0] += 1
            load[r][1] += 1
    print(table(["Especialidad", "Decide o ejecuta (A/R)", "Participa (A/R/C/I)"], [(r, load[r][0], load[r][1]) for r in ROLES]))
    shared = {}
    for a, b in L.pairs(ROLES):
        n = sum(1 for row in RACI.values() if a in row and b in row)
        if n:
            shared[(a, b)] = n
    top = sorted(shared.items(), key=lambda kv: (-kv[1], kv[0]))[:6]
    print("Pares que más coinciden en una misma decisión:")
    print(table(["Par", "Decisiones compartidas"], [(f"{a}-{b}", n) for (a, b), n in top]))
    print(f"Pares que nunca coinciden: {sum(1 for p in L.pairs(ROLES) if p not in shared)} de {len(list(L.pairs(ROLES)))}")


# ====================================================================== SE-P51-C002
def e614():
    """Capacidades: prioridad = importancia × brecha de madurez, y apoyo de aplicaciones."""
    cov = L.coverage()
    apps = {a[0]: a for a in L.APPLICATIONS}
    rows = []
    for cid, name, imp, cur, tgt in L.CAPABILITIES:
        gap = tgt - cur
        legacy = [a for a in cov[cid] if apps[a][3] in ("legado", "planilla")]
        rows.append((cid, name, imp, cur, tgt, gap, imp * gap, len(cov[cid]), len(legacy)))
    rows.sort(key=lambda r: (-r[6], r[0]))
    print(table(["Id", "Capacidad", "Importancia", "Hoy", "Meta", "Brecha", "Prioridad", "Apps", "Apps legado"],
                [(r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8]) for r in rows]))
    print("Prioridad total:", sum(r[6] for r in rows))
    first5 = sum(r[6] for r in rows[:5])
    print(f"Las 5 capacidades de mayor prioridad concentran {first5} de {sum(r[6] for r in rows)} puntos ({es(100 * first5 / sum(r[6] for r in rows), 1)} %)")
    no_support = [c for c in cov if not cov[c]]
    multi = {c: len(a) for c, a in cov.items() if len(a) >= 3}
    orphans = [a for a, caps in L.SUPPORTS.items() if not caps]
    print("Capacidades sin aplicación:", no_support or "ninguna")
    print("Capacidades con 3 o más aplicaciones:", multi)
    print("Aplicaciones sin capacidad de negocio:", [apps[a][1] for a in orphans])
    risk = [(c[0], c[1], c[2]) for c in L.CAPABILITIES if c[2] >= 4 and any(apps[a][3] != "vigente" for a in cov[c[0]])]
    print("Capacidades de importancia ≥4 que dependen de legado o planilla:", [(r[0], r[1]) for r in risk])
    state = {}
    for a in L.APPLICATIONS:
        state[a[3]] = state.get(a[3], 0) + 1
    print("Aplicaciones por estado:", state)


# ====================================================================== SE-P51-C003
PHASES = ["Preliminar", "A", "B", "C", "D", "E", "F", "G", "H"]
NEEDS = {"B": ["A"], "C": ["A", "B"], "D": ["A"], "E": ["B", "C", "D"], "F": ["E"], "G": ["F"], "H": ["G"]}


def adm_check(log: list[tuple[str, bool]]) -> list[str]:
    """log: lista de (fase, actualiza_requisitos). Un ciclo completo exige base previa y gestión de requisitos continua."""
    done, issues = set(), []
    for i, (phase, req) in enumerate(log):
        for need in NEEDS.get(phase, []):
            if need not in done:
                issues.append(f"paso {i + 1}: fase {phase} sin la fase {need} previa")
        done.add(phase)
        if not req and phase not in ("Preliminar",):
            issues.append(f"paso {i + 1}: fase {phase} sin actualizar requisitos")
    return issues


def e615():
    """El ADM no es una cascada: verificación de bitácoras de un ciclo y de bloques de construcción."""
    iterativo = [("Preliminar", True), ("A", True), ("B", True), ("C", True), ("D", True), ("B", True), ("E", True),
                 ("F", True), ("G", True), ("H", True), ("A", True), ("B", True)]
    cascada_rota = [("Preliminar", True), ("A", True), ("E", True), ("F", True), ("G", True)]
    papel = [("Preliminar", False), ("A", False), ("B", False), ("C", False), ("D", False), ("E", False)]
    for name, log in (("iterativo con vuelta a B", iterativo), ("salta de A a E", cascada_rota), ("sin gestión de requisitos", papel)):
        issues = adm_check(log)
        print(f"- {name}: {len(log)} pasos, {len(issues)} hallazgos", issues[:4])
    abb = {"Atender trámites en línea": ["A01", "A02"], "Gestionar permisos de edificación": ["A03"],
           "Publicar datos abiertos": ["A13"], "Gestionar identidad ciudadana": [], "Integrar sistemas": ["A17"]}
    legacy = {"A03", "A17"}
    print(table(["Bloque de arquitectura (ABB)", "Soluciones candidatas (SBB)", "Hallazgo"],
                [(k, ", ".join(v) or "—", "sin solución" if not v else ("solo legado" if set(v) <= legacy else "ok")) for k, v in abb.items()]))
    sbb_orphans = [a[0] for a in L.APPLICATIONS if a[0] not in {x for v in abb.values() for x in v}]
    print(f"SBB sin ABB en este alcance: {len(sbb_orphans)} de {len(L.APPLICATIONS)}")


# ====================================================================== SE-P51-C004
STAKEHOLDERS = {
    "Alcalde": ["K1 Rendición de cuentas", "K2 Costo total"],
    "Directora de obras": ["K3 Tiempo de tramitación", "K4 Trazabilidad del expediente"],
    "Ciudadanía": ["K3 Tiempo de tramitación", "K5 Privacidad de datos", "K6 Accesibilidad"],
    "Jefa de informática": ["K7 Operabilidad", "K8 Continuidad", "K2 Costo total"],
    "Seguridad de la información": ["K5 Privacidad de datos", "K9 Acceso mínimo"],
    "Contraloría interna": ["K1 Rendición de cuentas", "K4 Trazabilidad del expediente"],
}
VIEWPOINTS = {
    "Lógico": ["K4 Trazabilidad del expediente", "K3 Tiempo de tramitación"],
    "Procesos": ["K3 Tiempo de tramitación", "K7 Operabilidad"],
    "Desarrollo": ["K7 Operabilidad"],
    "Físico": ["K8 Continuidad", "K2 Costo total"],
    "Escenarios": ["K3 Tiempo de tramitación", "K8 Continuidad", "K5 Privacidad de datos"],
}
VIEWS_DONE = ["Lógico", "Procesos", "Desarrollo", "Físico"]  # falta el de escenarios


def e616():
    """ISO/IEC/IEEE 42010 y vistas 4+1: cobertura de preocupaciones, más un árbol de utilidad para ATAM."""
    concerns = sorted({c for v in STAKEHOLDERS.values() for c in v})
    covered_by_vp = {c: [v for v, cs in VIEWPOINTS.items() if c in cs] for c in concerns}
    covered_by_view = {c: [v for v in VIEWS_DONE if c in VIEWPOINTS[v]] for c in concerns}
    print(f"{len(STAKEHOLDERS)} partes interesadas, {len(concerns)} preocupaciones, {len(VIEWPOINTS)} puntos de vista, {len(VIEWS_DONE)} vistas hechas")
    print(table(["Preocupación", "Puntos de vista que la enmarcan", "Vistas hechas que la cubren"],
                [(c, ", ".join(covered_by_vp[c]) or "NINGUNO", ", ".join(covered_by_view[c]) or "NINGUNA") for c in concerns]))
    no_vp = [c for c in concerns if not covered_by_vp[c]]
    no_view = [c for c in concerns if not covered_by_view[c]]
    print(f"Preocupaciones sin punto de vista: {len(no_vp)} {no_vp}")
    print(f"Preocupaciones sin vista construida: {len(no_view)} {no_view}")
    usadas = {v for v in VIEWS_DONE}
    print(f"Puntos de vista que no atienden ninguna preocupación declarada: {[v for v in VIEWPOINTS if not VIEWPOINTS[v]] or 'ninguno'}")
    # árbol de utilidad (ATAM): escenario, importancia (1-3), dificultad (1-3)
    utility = [("Latencia: consultar expediente en menos de 2 s con 300 usuarios", 3, 2),
               ("Disponibilidad: sistema de permisos operativo en horario hábil al 99,5 %", 3, 3),
               ("Modificabilidad: cambiar un requisito de zonificación en menos de 5 días", 2, 2),
               ("Seguridad: un funcionario ve solo los expedientes de su unidad", 3, 2),
               ("Recuperación: restaurar permisos con RPO 15 min y RTO 4 h", 3, 3),
               ("Interoperabilidad: publicar el estado del permiso por API en 30 días", 2, 1),
               ("Accesibilidad: portal conforme a WCAG 2.2 nivel AA", 2, 2),
               ("Auditoría: reconstruir quién cambió un expediente en 1 minuto", 2, 1)]
    ranked = sorted(utility, key=lambda x: (-(x[1] * x[2]), x[0]))
    print(table(["Escenario de calidad", "Imp.", "Dif.", "Riesgo (imp×dif)"], [(s, i, d, i * d) for s, i, d in ranked]))
    print("Escenarios en el cuadrante de riesgo alto (producto ≥ 6):", sum(1 for _, i, d in utility if i * d >= 6), "de", len(utility))


# ====================================================================== SE-P51-C005
def c4_check(model: dict) -> list[str]:
    el, rel = model["elements"], model["relations"]
    out = []
    for name, e in el.items():
        if e["type"] == "container" and not e.get("tech"):
            out.append(f"R5 contenedor «{name}» sin tecnología")
        if e["type"] == "container" and e.get("parent") not in el:
            out.append(f"R6 contenedor «{name}» fuera de un sistema")
        if e["type"] == "container" and "docker" in name.lower():
            out.append(f"R9 «{name}» parece un contenedor de despliegue, no un contenedor C4")
    used = set()
    for i, r in enumerate(rel):
        src, dst = r["from"], r["to"]
        used.update((src, dst))
        if src not in el or dst not in el:
            out.append(f"R3 relación {i + 1} con extremo inexistente")
            continue
        if not r.get("desc"):
            out.append(f"R1 relación {src}→{dst} sin descripción")
        if el[src]["type"] == "container" and el[dst]["type"] == "container" and not r.get("tech"):
            out.append(f"R2 relación {src}→{dst} sin protocolo o tecnología")
        if el[src]["type"] == "person" and el[dst]["type"] == "component":
            out.append(f"R4 persona {src} llega a un componente sin pasar por su contenedor")
    used.update(e["parent"] for e in el.values() if e.get("parent") in el)
    for name in el:
        if name not in used:
            out.append(f"R8 elemento «{name}» sin ninguna relación")
    return out


def c4_models():
    el = {
        "Ciudadano": {"type": "person"},
        "Funcionario": {"type": "person"},
        "Sistema de permisos": {"type": "system"},
        "Pasarela de pagos": {"type": "external"},
        "SII y Registro Civil (servicios externos)": {"type": "external"},
        "Aplicación web": {"type": "container", "tech": "React 18", "parent": "Sistema de permisos"},
        "API de permisos": {"type": "container", "tech": "Java 21 / Spring Boot", "parent": "Sistema de permisos"},
        "Base de expedientes": {"type": "container", "tech": "PostgreSQL 16", "parent": "Sistema de permisos"},
        "Cola de eventos": {"type": "container", "tech": "RabbitMQ", "parent": "Sistema de permisos"},
        "Controlador de expedientes": {"type": "component", "parent": "API de permisos"},
    }
    rel = [
        {"from": "Ciudadano", "to": "Aplicación web", "desc": "Presenta solicitudes", "tech": "HTTPS"},
        {"from": "Funcionario", "to": "Aplicación web", "desc": "Revisa expedientes", "tech": "HTTPS"},
        {"from": "Aplicación web", "to": "API de permisos", "desc": "Llama a", "tech": "JSON/HTTPS"},
        {"from": "API de permisos", "to": "Base de expedientes", "desc": "Lee y escribe", "tech": "SQL/TLS"},
        {"from": "API de permisos", "to": "Cola de eventos", "desc": "Publica eventos", "tech": "AMQP"},
        {"from": "API de permisos", "to": "Pasarela de pagos", "desc": "Cobra derechos", "tech": "HTTPS"},
        {"from": "API de permisos", "to": "SII y Registro Civil (servicios externos)", "desc": "Valida identidad", "tech": "HTTPS"},
        {"from": "API de permisos", "to": "Controlador de expedientes", "desc": "Contiene", "tech": ""},
    ]
    bad_el = {k: dict(v) for k, v in el.items()}
    bad_el["Base de expedientes"].pop("tech")
    bad_el["Cola de eventos"]["parent"] = "Sistema inexistente"
    bad_el["Contenedor Docker de nginx"] = {"type": "container", "tech": "nginx", "parent": "Sistema de permisos"}
    bad_el["Auditoría"] = {"type": "container", "tech": "Elasticsearch", "parent": "Sistema de permisos"}
    bad_rel = [dict(r) for r in rel]
    bad_rel[2]["tech"] = ""
    bad_rel[3]["desc"] = ""
    bad_rel.append({"from": "Ciudadano", "to": "Controlador de expedientes", "desc": "Consulta", "tech": "HTTPS"})
    bad_rel.append({"from": "API de permisos", "to": "Fantasma", "desc": "Llama", "tech": "HTTPS"})
    return {"elements": el, "relations": rel}, {"elements": bad_el, "relations": bad_rel}


def e617():
    """C4: un verificador de reglas de consistencia sobre un modelo defectuoso y sobre el corregido."""
    good, bad = c4_models()
    for name, m in (("modelo defectuoso", bad), ("modelo corregido", good)):
        problems = c4_check(m)
        print(f"{name}: {len(m['elements'])} elementos, {len(m['relations'])} relaciones, {len(problems)} hallazgos")
        for p in problems:
            print("   ", p)
    levels = {}
    for e in good["elements"].values():
        levels[e["type"]] = levels.get(e["type"], 0) + 1
    print("Elementos del modelo corregido por tipo:", dict(sorted(levels.items())))
    print("Relaciones del nivel de contenedores:", sum(1 for r in good["relations"] if good["elements"][r["from"]]["type"] in ("container", "person") and good["elements"][r["to"]]["type"] in ("container", "external")))


# ====================================================================== SE-P51-C006
def simulate_process(n=20000):
    rnd = L.rng()
    steps = ["Recepción", "Revisión de admisibilidad", "Revisión técnica", "Respuesta del solicitante", "Pago de derechos", "Emisión"]
    waits = {s: [] for s in steps}
    cycle = []
    returns = 0
    timeouts = 0
    for _ in range(n):
        t = 0.0
        w = rnd.lognormvariate(0.0, 0.5); waits["Recepción"].append(w); t += w
        w = rnd.lognormvariate(0.7, 0.6); waits["Revisión de admisibilidad"].append(w); t += w
        if rnd.random() < 0.12:  # expediente incompleto vuelve al solicitante
            returns += 1
            w = rnd.lognormvariate(1.4, 0.7); waits["Respuesta del solicitante"].append(w); t += w
            w = rnd.lognormvariate(0.7, 0.6); waits["Revisión de admisibilidad"].append(w); t += w
        w = rnd.lognormvariate(1.8, 0.6); waits["Revisión técnica"].append(w); t += w
        while rnd.random() < 0.25:  # observaciones técnicas
            w = rnd.lognormvariate(1.6, 0.7)
            if w > 15:  # temporizador de 15 días: se cierra por inactividad
                timeouts += 1
                t += 15
                break
            waits["Respuesta del solicitante"].append(w); t += w
            w = rnd.lognormvariate(1.2, 0.6); waits["Revisión técnica"].append(w); t += w
        w = rnd.lognormvariate(0.8, 0.5); waits["Pago de derechos"].append(w); t += w
        w = rnd.lognormvariate(0.2, 0.4); waits["Emisión"].append(w); t += w
        cycle.append(t)
    cycle.sort()
    q = lambda p: cycle[int(p * (len(cycle) - 1))]
    print(f"{n} expedientes simulados (semilla {L.SEED}): mediana {es(q(0.5), 1)} d, p90 {es(q(0.9), 1)} d, p99 {es(q(0.99), 1)} d")
    print(f"Devueltos por incompletos: {returns} ({es(100 * returns / n, 1)} %); cerrados por el temporizador de 15 días: {timeouts} ({es(100 * timeouts / n, 2)} %)")
    tot = sum(sum(v) for v in waits.values())
    print(table(["Actividad", "Visitas", "Días acumulados", "% del tiempo"],
                [(s, len(v), es(sum(v), 0), es(100 * sum(v) / tot, 1)) for s, v in sorted(waits.items(), key=lambda kv: -sum(kv[1]))]))


DMN_RULES = [  # (superficie mínima, superficie máxima, destino, revisión)
    (0, 50, "vivienda", "simplificada"),
    (50, 140, "vivienda", "estándar"),
    (140, 10000, "vivienda", "completa"),
    (0, 10000, "comercial", "completa"),
    (100, 1000, "industrial", "estándar"),   # contradice a la regla siguiente entre 100 y 1000 m2
    (0, 10000, "industrial", "completa"),
]


def dmn_analyze(rules, destinos, superficies):
    gaps, overlaps = [], []
    for d in destinos:
        for s in superficies:
            hits = [r for r in rules if r[2] == d and r[0] <= s < r[1]]
            if not hits:
                gaps.append((d, s))
            elif len({h[3] for h in hits}) > 1:
                overlaps.append((d, s))
    return gaps, overlaps


def e618():
    """BPMN: simulación del proceso de permisos; DMN: huecos y solapamientos de una tabla de decisión."""
    simulate_process()
    destinos = ["vivienda", "comercial", "industrial", "equipamiento"]
    superficies = list(range(0, 600, 10))
    gaps, overlaps = dmn_analyze(DMN_RULES, destinos, superficies)
    print(f"Tabla DMN de {len(DMN_RULES)} reglas evaluada sobre {len(destinos) * len(superficies)} combinaciones")
    print(f"Huecos (ninguna regla aplica): {len(gaps)}; destinos con hueco: {sorted({g[0] for g in gaps})}")
    print(f"Solapamientos con resultados distintos: {len(overlaps)}")
    sin_equipamiento = [r for r in DMN_RULES if r[2] != "equipamiento"]
    print("Reglas que nombran el destino «equipamiento»:", len(DMN_RULES) - len(sin_equipamiento))
    arreglada = DMN_RULES[:4] + [DMN_RULES[5], (0, 10000, "equipamiento", "completa")]
    g2, o2 = dmn_analyze(arreglada, destinos, superficies)
    print(f"Con la regla contradictoria eliminada y la de equipamiento añadida: huecos {len(g2)}, solapamientos {len(o2)}")


EXPERIMENTS = {"613": e613, "614": e614, "615": e615, "616": e616, "617": e617, "618": e618}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    wanted = sys.argv[1:] or sorted(EXPERIMENTS)
    for key in wanted:
        print(f"\n=== SE-{key} ===")
        EXPERIMENTS[key]()
