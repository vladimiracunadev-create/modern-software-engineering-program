"""Experimentos de SE-P51-C007 a SE-P51-C012 (Parte 51): ArchiMate, transición, decisión, gobierno, taller y proyecto.

Uso: python scripts/experiments_part51_b.py [619|620|621|622|623|624]

Caso conductor: *Municipalidad de Valle Claro* (ficticia). Biblioteca estándar, semilla 51.
Los puntajes, los costos y las duraciones son supuestos del autor, no mediciones.
"""
from __future__ import annotations

import math
import sys

import experiments_part51_lab as L
from experiments_part51_lab import es, table


# ====================================================================== SE-P51-C007
# Subconjunto didáctico de relaciones válidas (NO es la tabla normativa del apéndice de ArchiMate).
VALID = {
    "serving": {("app_service", "business_process"), ("app_service", "app_component"), ("tech_service", "app_component"),
                ("business_service", "business_actor"), ("business_service", "business_process")},
    "realization": {("app_component", "app_service"), ("business_process", "business_service"),
                    ("node", "tech_service"), ("business_process", "capability"), ("data_object", "business_object")},
    "assignment": {("business_actor", "business_process")},
    "composition": {("node", "system_software"), ("app_component", "app_component")},
    "access": {("business_process", "business_object"), ("app_component", "data_object")},
    "triggering": {("business_process", "business_process")},
    "flow": {("business_process", "business_process"), ("app_component", "app_component")},
    "association": "any",
}

ELEMENTS = {
    "Ciudadano": "business_actor", "Funcionario de obras": "business_actor",
    "Tramitar permiso": "business_process", "Revisar expediente": "business_process", "Emitir permiso": "business_process",
    "Servicio de permisos": "business_service", "Expediente": "business_object",
    "Permisos de edificación": "capability",
    "Sistema de permisos": "app_component", "Portal ciudadano": "app_component", "Gestor documental": "app_component",
    "Servicio de expediente": "app_service", "Servicio de identidad": "app_service",
    "Registro de expedientes": "data_object",
    "Servidor de aplicaciones": "node", "SQL Server": "system_software", "Servicio de base de datos": "tech_service",
}

RELATIONS = [
    ("Ciudadano", "assignment", "Tramitar permiso"), ("Funcionario de obras", "assignment", "Revisar expediente"),
    ("Tramitar permiso", "triggering", "Revisar expediente"), ("Revisar expediente", "triggering", "Emitir permiso"),
    ("Tramitar permiso", "realization", "Servicio de permisos"), ("Servicio de permisos", "serving", "Ciudadano"),
    ("Emitir permiso", "realization", "Permisos de edificación"), ("Revisar expediente", "access", "Expediente"),
    ("Sistema de permisos", "realization", "Servicio de expediente"), ("Servicio de expediente", "serving", "Revisar expediente"),
    ("Servicio de identidad", "serving", "Portal ciudadano"), ("Portal ciudadano", "realization", "Servicio de identidad"),
    ("Sistema de permisos", "access", "Registro de expedientes"), ("Registro de expedientes", "realization", "Expediente"),
    ("Servidor de aplicaciones", "composition", "SQL Server"), ("Servidor de aplicaciones", "realization", "Servicio de base de datos"),
    ("Servicio de base de datos", "serving", "Sistema de permisos"), ("Gestor documental", "composition", "Sistema de permisos"),
    # defectos sembrados
    ("Ciudadano", "realization", "Sistema de permisos"), ("Expediente", "serving", "Tramitar permiso"),
    ("Servidor de aplicaciones", "assignment", "Emitir permiso"), ("Portal ciudadano", "triggering", "Sistema de permisos"),
]


def archimate_check(rels):
    bad = []
    for a, rel, b in rels:
        ta, tb = ELEMENTS[a], ELEMENTS[b]
        rule = VALID[rel]
        if rule != "any" and (ta, tb) not in rule:
            bad.append((a, rel, b, f"{ta}→{tb}"))
    return bad


def impact(start: str, rels):
    """Quién resulta afectado si falla `start`: se sigue la dependencia en sentido de servicio y realización."""
    reach, frontier = set(), [start]
    while frontier:
        x = frontier.pop()
        for a, rel, b in rels:
            if a == x and rel in ("serving", "realization", "access", "composition", "triggering") and b not in reach:
                reach.add(b)
                frontier.append(b)
    return reach


FACTS = {  # hecho -> notaciones que lo expresan como elemento propio: C4, UML, BPMN, ArchiMate
    "Quién inicia el trámite": "C4 UML BPMN ArchiMate",
    "Orden de las actividades del trámite": "UML BPMN ArchiMate",
    "Qué decisión bifurca el trámite": "UML BPMN",
    "Qué aplicación soporta cada actividad": "ArchiMate",
    "Qué tecnología usa cada contenedor": "C4",
    "Qué base de datos guarda los expedientes": "C4 UML ArchiMate",
    "Con qué protocolo se llaman dos sistemas": "C4",
    "Qué capacidad estratégica realiza el proceso": "ArchiMate",
    "Qué servidor aloja la aplicación": "C4 UML ArchiMate",
    "Qué sucede si el solicitante no responde en 15 días": "BPMN",
    "Quién es dueño del expediente (rol)": "BPMN ArchiMate",
    "Qué requisito motiva la integración": "ArchiMate",
    "Qué estado tiene un expediente": "UML",
    "Cómo es la estructura interna de la API": "C4 UML",
    "En qué orden se invocan los servicios": "UML",
    "Qué proyecto reemplaza la aplicación legada": "ArchiMate",
}


def e619():
    """ArchiMate: reglas de relación (subconjunto didáctico), análisis de impacto y qué conserva cada notación."""
    bad = archimate_check(RELATIONS)
    print(f"{len(ELEMENTS)} elementos, {len(RELATIONS)} relaciones, {len(bad)} relaciones inválidas (subconjunto didáctico de reglas)")
    for a, rel, b, types in bad:
        print(f"   inválida: {a} —{rel}→ {b}  [{types}]")
    good = [r for r in RELATIONS if (r[0], r[1], r[2]) not in {(a, rel, b) for a, rel, b, _ in bad}]
    for start in ("Servidor de aplicaciones", "Sistema de permisos", "Servicio de identidad"):
        r = impact(start, good)
        procs = sorted(x for x in r if ELEMENTS[x] in ("business_process", "business_service", "capability"))
        print(f"Si falla «{start}»: {len(r)} elementos alcanzados; procesos, servicios y capacidades: {procs}")
    notations = ["C4", "UML", "BPMN", "ArchiMate"]
    rows = []
    for n in notations:
        rows.append((n, sum(1 for v in FACTS.values() if n in v.split())))
    print(table(["Notación", f"Hechos que expresa como elemento propio (de {len(FACTS)})"], rows))
    only = {n: [f for f, v in FACTS.items() if v.split() == [n]] for n in notations}
    print("Hechos que solo una notación expresa:", {n: len(v) for n, v in only.items()})
    none = [f for f, v in FACTS.items() if not v.split()]
    print("Hechos que ninguna expresa:", none or "ninguno")


# ====================================================================== SE-P51-C008
WORK = {  # paquete: (nombre, persona-mes, dependencias, capacidad que habilita)
    "P1": ("Identidad ciudadana única", 8, [], "C01"),
    "P2": ("Catálogo y clasificación de datos", 6, [], "C12"),
    "P3": ("Permisos: capa anticorrupción y API", 10, ["P2"], "C02"),
    "P4": ("Permisos: módulo de revisión nuevo", 22, ["P3", "P1"], "C02"),
    "P5": ("Atención: CRM integrado al portal", 12, ["P1"], "C01"),
    "P6": ("Gestor documental: reemplazo", 18, ["P2"], "C14"),
    "P7": ("Datos abiertos automatizados", 8, ["P2"], "C12"),
    "P8": ("Emergencias: integración con catastro", 10, ["P3"], "C13"),
    "P9": ("Retiro de planillas de inspección", 6, ["P4"], "C02"),
    "P10": ("Retiro del bus de integración legado", 8, ["P3", "P5", "P8"], "C13"),
}


def schedule(capacity: int, parallel: int):
    done, started, quarter, plan = {}, {}, 0, []
    remaining = {k: v[1] for k, v in WORK.items()}
    while len(done) < len(WORK):
        quarter += 1
        free = capacity
        running = [k for k in started if k not in done]
        ready = [k for k in WORK if k not in started and all(d in done for d in WORK[k][2])]
        ready.sort(key=lambda k: (-WORK[k][1], k))
        for k in list(running) + ready:
            if k not in started:
                if len([x for x in started if x not in done]) >= parallel:
                    continue
                started[k] = quarter
            spend = min(remaining[k], free)
            remaining[k] -= spend
            free -= spend
            if remaining[k] == 0:
                done[k] = quarter
        plan.append((quarter, capacity - free, [k for k in WORK if started.get(k) and started[k] <= quarter and done.get(k, 99) >= quarter]))
        if quarter > 40:
            break
    return plan, done


def e620():
    """Brechas y arquitecturas de transición: planificación con dependencias y capacidad."""
    total = sum(v[1] for v in WORK.values())
    print(f"{len(WORK)} paquetes, {total} persona-mes en total")
    depth = {}
    def longest(k):
        if k not in depth:
            depth[k] = WORK[k][1] + max([longest(d) for d in WORK[k][2]], default=0)
        return depth[k]
    crit = max(longest(k) for k in WORK)
    print(f"Ruta crítica con recursos ilimitados: {crit} persona-mes de esfuerzo encadenado")
    for cap, par in ((60, 10), (30, 3), (20, 3), (14, 2)):
        plan, done = schedule(cap, par)
        print(f"Capacidad {cap} persona-mes por trimestre y {par} paquetes en paralelo: {max(done.values())} trimestres")
    plan, done = schedule(20, 3)
    print(table(["Trimestre", "Persona-mes usados", "Paquetes activos"], [(q, u, ", ".join(a)) for q, u, a in plan]))
    print("Trimestre de término por paquete:", dict(sorted(done.items(), key=lambda kv: (kv[1], kv[0]))))
    gaps = {"nuevo": ["P1", "P2", "P3", "P4", "P5", "P6", "P7"], "cambia": ["P8"], "retiro": ["P9", "P10"]}
    print("Brechas por tipo:", {k: len(v) for k, v in gaps.items()})
    quarters = sorted(set(done.values()))
    print("Arquitecturas de transición (cuando termina al menos un paquete):", len(quarters))


# ====================================================================== SE-P51-C009
CRIT = {"Costo y mantenibilidad": 0.25, "Escalado independiente": 0.20, "Capacidad operacional": 0.25,
        "Tiempo de entrega": 0.20, "Evolución del dominio": 0.10}
SCORE = {"Monolito modular": {"Costo y mantenibilidad": 4, "Escalado independiente": 2, "Capacidad operacional": 4,
                              "Tiempo de entrega": 4, "Evolución del dominio": 3},
         "Microservicios": {"Costo y mantenibilidad": 2, "Escalado independiente": 5, "Capacidad operacional": 2,
                            "Tiempo de entrega": 3, "Evolución del dominio": 4}}


def e621():
    """Matriz ponderada con sensibilidad, ruptura de empate y criterio excluyente."""
    base = L.weighted(SCORE, CRIT)
    print("Pesos:", {k: f"{int(v * 100)} %" for k, v in CRIT.items()}, "suma", sum(CRIT.values()))
    print(table(["Opción"] + list(CRIT) + ["Total"], [(o, *[SCORE[o][c] for c in CRIT], es(base[o])) for o in SCORE]))
    print("Diferencia (modular − servicios):", es(base["Monolito modular"] - base["Microservicios"]))
    # barrido del peso de escalado independiente, repartiendo el resto proporcionalmente
    k = "Escalado independiente"
    flip = None
    for w in [i / 100 for i in range(0, 101)]:
        rest = {c: v * (1 - w) / (1 - CRIT[k]) for c, v in CRIT.items() if c != k}
        rest[k] = w
        t = L.weighted(SCORE, rest)
        if flip is None and t["Microservicios"] > t["Monolito modular"]:
            flip = w
    print(f"El peso de «{k}» a partir del cual ganan los servicios: {es(100 * flip, 0)} % (hoy {int(CRIT[k] * 100)} %)")
    # cada criterio: cuánto debe pesar para cambiar el resultado
    for c in CRIT:
        found = None
        for w in [i / 100 for i in range(0, 101)]:
            rest = {x: v * (1 - w) / (1 - CRIT[c]) for x, v in CRIT.items() if x != c}
            rest[c] = w
            t = L.weighted(SCORE, rest)
            if t["Microservicios"] > t["Monolito modular"]:
                found = w
                break
        print(f"   {c}: {('cambia el resultado con peso ' + es(100 * found, 0) + ' %') if found is not None else 'ningún peso entre 0 y 100 % lo cambia'}")
    # Monte Carlo: pesos y puntajes inciertos
    rnd = L.rng()
    n, wins = 10000, 0
    names = list(CRIT)
    for _ in range(n):
        draw = [rnd.gammavariate(CRIT[c] * 20, 1) for c in names]
        s = math.fsum(draw)
        w = {c: d / s for c, d in zip(names, draw)}
        sc = {o: {c: min(5, max(1, SCORE[o][c] + rnd.choice([-1, 0, 0, 1]))) for c in names} for o in SCORE}
        t = L.weighted(sc, w)
        wins += t["Microservicios"] > t["Monolito modular"]
    print(f"Con pesos aleatorios alrededor de los dados y puntajes ±1: servicios ganan en {es(100 * wins / n, 1)} % de {n} sorteos")
    # criterio excluyente
    knockout = {"Equipo de operación de al menos 3 personas": {"Monolito modular": True, "Microservicios": False}}
    for crit, res in knockout.items():
        ok = [o for o, v in res.items() if v]
        print(f"Criterio excluyente «{crit}»: cumplen {ok}; con 5 en todos los demás puntajes, microservicios seguiría descartado")
    total_ms = L.weighted({"M": {c: 5 for c in CRIT}}, CRIT)["M"]
    print(f"Puntaje máximo posible de una opción excluida: {es(total_ms)}; sigue sin elegirse")


# ====================================================================== SE-P51-C010
EXCEPTIONS = [  # (id, estándar, riesgo 1-3, días abierta, vencimiento en días desde apertura)
    ("X01", "TLS 1.2 o superior", 3, 210, 180), ("X02", "Autenticación centralizada", 3, 95, 120),
    ("X03", "PHP vigente", 2, 400, 365), ("X04", "Respaldo probado", 3, 60, 90),
    ("X05", "Registro de acceso", 2, 30, 90), ("X06", "Datos personales clasificados", 3, 150, 150),
    ("X07", "Base de datos con soporte", 2, 520, 365), ("X08", "Despliegue por pipeline", 1, 20, 60),
    ("X09", "API documentada", 1, 300, 180), ("X10", "Versionado de contratos", 1, 45, 90),
]


def tco(build, buy, reuse, years=5):
    out = {}
    for name, (capex, annual, exit_cost) in {"Construir": build, "Comprar (SaaS)": buy, "Reutilizar plataforma común": reuse}.items():
        out[name] = (capex + annual * years, exit_cost)
    return out


def e622():
    """Gobierno: excepciones vencidas, conformidad del portafolio y construir, comprar o reutilizar con salida."""
    overdue = [e for e in EXCEPTIONS if e[3] > e[4]]
    print(f"{len(EXCEPTIONS)} excepciones abiertas; vencidas: {len(overdue)}: {[e[0] for e in overdue]}")
    print(f"Riesgo 3 vencido: {[e[0] for e in overdue if e[2] == 3]}; antigüedad media de las abiertas: {es(sum(e[3] for e in EXCEPTIONS) / len(EXCEPTIONS), 0)} días")
    standards = ["TLS vigente", "Identidad central", "Respaldo probado", "Registro de acceso", "Contrato documentado", "Despliegue automatizado"]
    conf = {  # aplicación -> estándares que cumple
        "Portal ciudadano": [1, 1, 1, 1, 1, 1], "CRM de atención": [1, 1, 1, 1, 0, 0], "Sistema de permisos": [0, 0, 0, 1, 0, 0],
        "Sistema de patentes": [1, 0, 0, 1, 0, 0], "Cobranza y tesorería": [1, 1, 1, 1, 1, 0], "Catastro GIS": [1, 0, 1, 0, 0, 0],
        "Ficha social": [0, 0, 0, 0, 0, 0], "Gestor documental": [1, 1, 0, 1, 0, 0],
    }
    rows = [(a, sum(v), es(100 * sum(v) / len(standards), 0) + " %") for a, v in sorted(conf.items(), key=lambda kv: (sum(kv[1]), kv[0]))]
    print(table(["Aplicación", f"Estándares cumplidos de {len(standards)}", "Conformidad"], rows))
    col = [(s, sum(v[i] for v in conf.values())) for i, s in enumerate(standards)]
    print("Estándares menos cumplidos:", sorted(col, key=lambda x: x[1])[:3])
    print(f"Conformidad global: {es(100 * sum(sum(v) for v in conf.values()) / (len(conf) * len(standards)), 1)} %")
    options = tco(build=(360, 90, 120), buy=(60, 118, 150), reuse=(40, 75, 30))
    print(table(["Opción", "Costo a 5 años (miles ¤)", "Costo de salida (miles ¤)", "Salida / costo anual"],
                [(k, v[0], v[1], es(v[1] / {"Construir": 90, "Comprar (SaaS)": 118, "Reutilizar plataforma común": 75}[k])) for k, v in options.items()]))
    for years in (3, 5, 8):
        t = tco(build=(360, 90, 120), buy=(60, 118, 150), reuse=(40, 75, 30), years=years)
        best = min(t, key=lambda k: t[k][0])
        print(f"A {years} años gana: {best} ({t[best][0]})")
    # el SaaS sube 8 % anual: costo acumulado a 5 años
    saas = 60 + math.fsum(118 * 1.08 ** i for i in range(5))
    print(f"SaaS con alza de 8 % anual: {es(saas, 0)} frente a {options['Comprar (SaaS)'][0]} con precio fijo")


# ====================================================================== SE-P51-C011
def e623():
    """Taller: evaluación integrada de Valle Claro con las herramientas de las clases anteriores."""
    import experiments_part51_a as A
    cov = L.coverage()
    apps = {a[0]: a for a in L.APPLICATIONS}
    findings = []
    for cid, name, imp, cur, tgt in L.CAPABILITIES:
        legacy = [apps[a][1] for a in cov[cid] if apps[a][3] != "vigente"]
        if imp >= 4 and legacy:
            findings.append((imp * (tgt - cur + len(legacy)), f"{name}: depende de {', '.join(legacy)}"))
        if len(cov[cid]) >= 3:
            findings.append((2 * len(cov[cid]), f"{name}: {len(cov[cid])} aplicaciones; posible duplicidad"))
    for a, caps in L.SUPPORTS.items():
        if not caps:
            findings.append((3, f"{apps[a][1]}: sin capacidad de negocio asociada"))
    concerns = sorted({c for v in A.STAKEHOLDERS.values() for c in v})
    for c in concerns:
        if not any(c in cs for cs in A.VIEWPOINTS.values()):
            findings.append((4, f"preocupación sin punto de vista: {c}"))
    findings.append((len(A.raci_problems(A.RACI)) * 5, f"RACI con {len(A.raci_problems(A.RACI))} problemas"))
    findings = [f for f in findings if f[0] > 0]
    findings.sort(key=lambda x: (-x[0], x[1]))
    print(f"{len(findings)} hallazgos; los 8 más graves:")
    print(table(["Gravedad", "Hallazgo"], findings[:8]))
    print("Hallazgos de gravedad ≥10:", sum(1 for f in findings if f[0] >= 10))


# ====================================================================== SE-P51-C012
def dossier_check(d: dict) -> list[str]:
    out = []
    reqs, caps = d["requirements"], set(d["capabilities"])
    for rid, cap in reqs.items():
        if cap not in caps:
            out.append(f"requisito {rid} apunta a una capacidad fuera de alcance ({cap})")
    for adr, info in d["adrs"].items():
        if not set(info["requirements"]) & set(reqs):
            out.append(f"{adr} no cita ningún requisito")
        if len(info["alternatives"]) < 2:
            out.append(f"{adr} con menos de 2 alternativas")
    gaps = set(d["gaps"])
    for wp, info in d["roadmap"].items():
        if info["gap"] not in gaps:
            out.append(f"paquete {wp} sin brecha de origen")
    for g in gaps:
        if not any(i["gap"] == g for i in d["roadmap"].values()):
            out.append(f"brecha {g} sin paquete de trabajo")
    for risk, control in d["risks"].items():
        if not control:
            out.append(f"riesgo {risk} sin control")
    return out


def e624():
    """Proyecto: trazabilidad mínima de un dossier de arquitectura empresarial."""
    good = {
        "capabilities": ["C01", "C02", "C12"],
        "requirements": {"R1": "C01", "R2": "C02", "R3": "C02", "R4": "C12"},
        "adrs": {"ADR-01": {"requirements": ["R2", "R3"], "alternatives": ["monolito modular", "microservicios", "reescritura"]},
                 "ADR-02": {"requirements": ["R1"], "alternatives": ["construir", "SaaS"]}},
        "gaps": ["G1", "G2", "G3"],
        "roadmap": {"P1": {"gap": "G1"}, "P2": {"gap": "G2"}, "P3": {"gap": "G3"}},
        "risks": {"Dependencia del proveedor": "estrategia de salida", "Capacidad del equipo": "plan de formación"},
    }
    import copy
    bad = copy.deepcopy(good)
    bad["requirements"]["R5"] = "C09"
    bad["adrs"]["ADR-03"] = {"requirements": ["R9"], "alternatives": ["una"]}
    bad["roadmap"]["P4"] = {"gap": "G9"}
    bad["gaps"].append("G4")
    bad["risks"]["Datos personales"] = ""
    for name, d in (("dossier defectuoso", bad), ("dossier corregido", good)):
        issues = dossier_check(d)
        print(f"{name}: {len(issues)} hallazgos")
        for i in issues:
            print("   ", i)
    n = len(good["requirements"]) + len(good["adrs"]) + len(good["roadmap"]) + len(good["risks"])
    print(f"Elementos trazables del dossier corregido: {n}")


EXPERIMENTS = {"619": e619, "620": e620, "621": e621, "622": e622, "623": e623, "624": e624}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    wanted = sys.argv[1:] or sorted(EXPERIMENTS)
    for key in wanted:
        print(f"\n=== SE-{key} ===")
        EXPERIMENTS[key]()
