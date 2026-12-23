"""Vistas de consulta del glosario: treinta lentes sobre una única base conceptual.

No hay treinta bases de datos: cada vista es una *proyección determinista* del mismo inventario
(``glossary_data``) y de las mismas entradas (``glossary_compose``). Las reglas de clasificación son
léxicas o por bloque de origen y se declaran en cada página; no son juicio editorial. Las únicas
fuentes escritas a mano son ``glosario/comparaciones.json`` (pares comparados) y la lista de
términos en inglés de ``ENGLISH_TERMS`` (diccionarios bilingües).

El módulo solo produce texto; ``build_glossary.py`` lo escribe, lo convierte en páginas del portal y
``validate_glossary.py`` comprueba que las treinta vistas existen y enlazan entradas reales.
"""
from __future__ import annotations

import json
import re
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from typing import Callable

import curriculum_manifest as cm
import glossary_compose as gc
import glossary_data as data

ROOT = Path(__file__).resolve().parents[1]
COMPARISONS = ROOT / "glosario" / "comparaciones.json"
VIEW_DIR = "glosario/vistas"
SIMPLE_DIR = ROOT / "glosario" / "datos"
BANNER = "../../site/assets/program/glosario.svg"
DISCLAIMER = ("> **Material de estudio, no es fuente.** Las definiciones resumen lo que enseñan las clases; para citar o decidir, "
              "abre la entrada y las fuentes que enlaza. No se afirma revisión humana independiente.")

Entry = gc.Entry
LineFor = Callable[[Entry, str], str]

# Alias en inglés de uso habitual en el sector. Lista revisable; el resto de alias son siglas o variantes.
ENGLISH_TERMS = {
    "branch by abstraction", "scaffolding", "worktree", "handoff", "churn", "outbox", "lock", "edge", "payload",
    "brownfield", "greenfield", "dead letter", "take rate", "plugin", "preflight", "trade-off", "gate", "builder",
    "seam", "escrow", "entitlement", "load shedding", "game day", "jitter", "linker", "canary", "shield", "spy",
    "strangler fig", "eval", "stream", "shuffle sharding", "on-call", "rendezvous", "hash", "tenant", "snapshot",
    "lake", "engine", "store", "warehouse", "preload", "output", "single-flight", "skip scan", "shrinking",
    "backfill", "replay", "outcome", "debounce", "rollback", "security", "daemon", "mock", "underrun", "flaky",
    "watchdog", "worker", "pipe", "fence", "gateway", "casefold",
}

# --------------------------------------------------------------------------- reglas léxicas
def _rx(words: str) -> re.Pattern[str]:
    return re.compile(rf"(?<![a-z0-9])(?:{words})(?![a-z0-9])")


AUTHORS = _rx(
    r"conway|brooks|lamport|dijkstra|liskov|knuth|parnas|fowler|cockburn|amdahl|gustafson|postel|lehman|hyrum|goodhart|"
    r"codd|brewer|kerckhoffs|shannon|turing|hoare|wirth|meyer|nygard|newman|vernon|forsgren|deming|goldratt|kahneman|"
    r"pareto|metcalfe|zipf|lynch|fischer|gall|little|conway|yourdon|myers|hamming|nielsen|norman|cunningham|beck|evans|"
    r"gamma|hohpe|woolf|kleppmann|nygard|bass|taylor|shaw|garlan|zachman|toyota|royce|boehm|humphrey|kent"
)
STANDARDS = re.compile(
    r"\b(ISO|IEC|IEEE|RFC|NIST|OWASP|WCAG|ASVS|SLSA|SWEBOK|GDPR|RGPD|DO-\d+|ARP\d+|SOC ?2|PCI|HIPAA|STRIDE|MITRE|CVE|CWE|CVSS|"
    r"OAuth|OIDC|OpenAPI|AsyncAPI|SemVer|SPDX|CycloneDX|SBOM|TOGAF|ArchiMate|BPMN|DMN|UML|W3C|IETF|EU AI Act|AI Act)\b"
)
TECHNOLOGIES = _rx(
    r"git|github|docker|kubernetes|terraform|ansible|linux|ubuntu|windows|wsl|python|java|javascript|typescript|rust|go|"
    r"c\+\+|sql|postgres|postgresql|mysql|sqlite|redis|kafka|rabbitmq|nginx|openapi|graphql|grpc|rest|json|yaml|xml|"
    r"html|css|react|node|webassembly|wasm|ebpf|firecracker|opentelemetry|prometheus|grafana|mlflow|llm|mcp|a2a|"
    r"jwt|oauth|oidc|tls|ssh|http|https|dns|tcp|udp|sdk|cli|ide|wasi|npm|pip|cargo|maven|gradle"
)
METRICS = _rx(
    r"tasa|latencia|rendimiento|throughput|cobertura|presupuesto de error|ratio|indice|puntuacion|metrica|percentil|p99|p95|"
    r"mttr|mtbf|mttd|slo|sli|sla|apdex|utilizacion|saturacion|frecuencia de|dora|nps|csat|churn|mrr|arr|ltv|cac|van|tir|"
    r"retorno|margen|costo|coste|indicador|kpi|okr|lead time|cycle time|tiempo de ciclo|velocidad|deuda|complejidad ciclomatica|"
    r"mutation score|puntaje de mutacion|error rate"
)
FREQUENT_ERRORS = _rx(
    r"error|fallo|falla|sesgo|trampa|falacia|vulnerabilidad|deriva|fuga|condicion de carrera|carrera de datos|interbloqueo|"
    r"deadlock|inanicion|fuga de memoria|desbordamiento|inyeccion|inestable|flaky|regresion|alucinacion|sobreajuste|"
    r"contaminacion|duplicado|duplicacion|perdida|corrupcion|cascada|tormenta|thundering|retry storm|tormenta de reintentos"
)
FORMULAS = _rx(
    r"formula|ley de|teorema|ecuacion|complejidad|big-o|big o|probabilidad|valor presente|tasa interna|percentil|entropia|"
    r"promedio|media|mediana|varianza|desviacion|amdahl|little|bayes|hash|logaritmo|exponencial|interes|descuento|"
    r"valor esperado|coeficiente|distancia|similitud|coseno|bit|byte|binario|complemento|punto flotante|ieee 754|modulo|"
    r"limite|cota|recurrencia|ratio|proporcion|presupuesto de error|disponibilidad|nueves|capacidad"
)
VOCABULARY = _rx(
    r"stakeholder|alcance|entregable|hito|backlog|sprint|retrospectiva|ownership|on-call|guardia|postmortem|incidente|"
    r"estimacion|riesgo|deuda|roadmap|hoja de ruta|okr|kpi|rfc|adr|runbook|playbook|mentoria|feedback|trade-off|compromiso|"
    r"portafolio|gobierno|cumplimiento|auditoria|licencia|propiedad intelectual|contrato|proveedor|costo total|tco"
)

BLOCK_SETS = {
    "ia": ("46", "47", "48", "49", "50"),
    "seguridad": ("38", "39"),
    "cloud": ("33", "40", "41", "36", "42"),
    "distribuidos": ("32", "31"),
    "producto": ("10", "11", "12", "34", "44", "51", "15"),
    "infraestructura": ("33", "02", "03", "22", "23", "40"),
    "datos": ("29", "30"),
}
EXTRA_WORDS = {
    "ia": _rx(r"llm|modelo de lenguaje|agente|embedding|rag|prompt|inferencia|entrenamiento|aprendizaje automatico|machine learning|mlops|ia|inteligencia artificial|alucinacion|fine-tuning|ajuste fino"),
    "seguridad": _rx(r"seguridad|privacidad|cifrado|criptograf|autentic|autoriz|vulnerabilidad|amenaza|secreto|firma|certificado|zero trust|confianza cero|inyeccion|xss|csrf|sbom|procedencia|rgpd|gdpr"),
    "cloud": _rx(r"cloud|nube|serverless|observabilidad|slo|sli|sla|alerta|incidente|despliegue|escalado|elasticidad|iac|gitops|telemetria|traza|metrica|log|resiliencia|chaos|caos"),
    "distribuidos": _rx(r"distribuid|consenso|replicacion|particion|sharding|raft|paxos|cap|consistencia|reloj|vectorial|idempotencia|saga|evento|mensaje|broker|cola|crdt|quorum"),
    "producto": _rx(r"producto|negocio|cliente|usuario|mercado|valor|requisito|estrategia|ingreso|precio|suscripcion|saas|inquilino|roi|churn|retencion|discovery|hipotesis|experimento|portafolio|capacidad de negocio"),
    "infraestructura": _rx(r"infraestructura|servidor|red|enrutador|dns|balanceador|firewall|kernel|sistema operativo|virtualizacion|contenedor|orquestacion|nodo|clu?ster|almacenamiento|hardware|firmware|bios|driver|controlador|iac"),
    "datos": _rx(r"dato|base de datos|sql|nosql|esquema|indice|transaccion|replica|backup|warehouse|lake|etl|elt|cdc|linaje|catalogo|modelado|tabla|consulta|migracion de esquema"),
}


def _exact(names: set[str], prefixes: tuple[str, ...] = ()) -> Callable[["data.Concept"], bool]:
    """Pertenece si el nombre o una variante (sin tildes ni mayúsculas) es uno de ``names`` o empieza por un prefijo."""
    folded = {data.fold(n) for n in names}

    def predicate(concept: "data.Concept") -> bool:
        forms = [data.fold(f) for f in [concept.name, *concept.aliases]]
        return any(f in folded or f.startswith(prefixes) for f in forms) if prefixes else any(f in folded for f in forms)

    return predicate


DESIGN_NAMES = {
    "active record", "adapter", "ambassador", "outbox transaccional", "bandeja de salida", "builder", "bulkhead", "capa anticorrupción",
    "circuit breaker", "interruptor de circuito", "comando", "command", "composite", "decorator", "estrategia", "strategy", "facade", "fachada",
    "factory", "inbox", "observador", "observer", "proxy", "repository", "repositorio", "retry", "reintentos", "saga", "sidecar", "singleton",
    "state", "template method", "unit of work", "estrangulamiento", "patrón de diseño", "data mapper", "iterator", "mediator", "visitor",
}
ARCH_NAMES = {
    "monolito", "monolito modular", "monolito distribuido", "microservicio", "bff", "api gateway", "gateway", "malla de servicios", "serverless",
    "data mesh", "estilo arquitectónico", "arquitectura de transición", "arquitectura moon", "event sourcing", "cqrs", "arquitectura hexagonal",
    "pipes and filters", "microkernel", "arquitectura celular", "multi-tenancy", "service mesh", "arquitectura",
}
ANTI_NAMES = {"antipatrón", "olor de código", "monolito distribuido", "métrica de vanidad", "acoplamiento temporal", "patrón oscuro"}
METHOD_NAMES = {
    "atdd", "sdd", "odd", "edd", "tdd", "bdd", "ddd", "gitflow", "gitops", "spec-first", "specification by example", "trunk-based development",
    "principio ágil", "scrum", "kanban", "devops", "lean", "extreme programming", "programación extrema", "inner source", "innersource",
    "spec-first, spec-anchored, spec-as-source",
}


def _text(concept: data.Concept) -> str:
    return data.fold(" ".join([concept.name, *concept.aliases]))


def _definition(concept: data.Concept) -> str:
    return data.fold(concept.defs[0][2]) if concept.defs else ""


def block_of(concept: data.Concept) -> str:
    if not concept.classes:
        return ""
    return cm.class_by_code(concept.classes[0])["id"].split("-")[1][1:]


def _in_blocks(concept: data.Concept, key: str) -> bool:
    return bool(concept.classes) and block_of(concept) in BLOCK_SETS[key]


# Cada predicado recibe (concepto) y decide si pertenece a la vista.
def _lex(rx: re.Pattern[str]) -> Callable[[data.Concept], bool]:
    return lambda c: bool(rx.search(_text(c)))


def _block_and_words(key: str) -> Callable[[data.Concept], bool]:
    rx = EXTRA_WORDS[key]
    return lambda c: _in_blocks(c, key) or bool(rx.search(_text(c)))


def _standards(c: data.Concept) -> bool:
    return bool(STANDARDS.search(" ".join([c.name, *c.aliases]))) or data.kind_of(c) == "norma o marco"


# slug → (número, título, descripción, regla, predicado | None)
LEXICAL: dict[str, tuple[str, str, str, Callable[[data.Concept], bool]]] = {
    "autores-y-referentes": ("Autores y referentes", "Conceptos que llevan el nombre de una persona o de una obra de referencia.", "el nombre o una variante contiene un apellido de la lista de referentes de `scripts/glossary_views.py`", _lex(AUTHORS)),
    "estandares-y-normas": ("Estándares y normas técnicas", "Normas, marcos, notaciones y especificaciones que el programa nombra.", "el nombre o una variante cita una norma, un marco o una notación; o la entrada es del tipo «norma o marco»", _standards),
    "patrones-de-diseno": ("Patrones de diseño", "Patrones de diseño, empresariales y de resiliencia.", "el nombre o una variante coincide con un patrón del catálogo de `DESIGN_NAMES`", _exact(DESIGN_NAMES)),
    "patrones-de-arquitectura": ("Patrones y estilos de arquitectura", "Estilos y patrones que organizan un sistema completo.", "el nombre o una variante coincide con un estilo de `ARCH_NAMES` o empieza por «arquitectura»", _exact(ARCH_NAMES, ("arquitectura ",))),
    "antipatrones": ("Antipatrones y olores", "Malas soluciones recurrentes y señales de diseño que las delatan.", "el nombre o una variante coincide con `ANTI_NAMES` o empieza por «deuda»", _exact(ANTI_NAMES, ("deuda",))),
    "metodologias": ("Metodologías de desarrollo", "Metodologías, prácticas de equipo y estrategias de trabajo.", "el nombre o una variante coincide con una metodología de `METHOD_NAMES`", _exact(METHOD_NAMES)),
    "tecnologias-y-herramientas": ("Tecnologías y herramientas", "Lenguajes, protocolos, formatos y herramientas concretas.", "el nombre o una variante contiene una tecnología o herramienta conocida", _lex(TECHNOLOGIES)),
    "vocabulario-profesional": ("Vocabulario profesional", "Términos del trabajo cotidiano de un equipo de ingeniería.", "el nombre o una variante contiene un término de práctica profesional; o el concepto nace en los bloques 00, 15, 17 o 44", lambda c: bool(VOCABULARY.search(_text(c))) or block_of(c) in {"00", "15", "17", "44"}),
    "metricas-e-indicadores": ("Métricas e indicadores", "Cómo se mide el producto, el servicio y el equipo.", "la entrada es del tipo «métrica» o el nombre contiene un término de medición", lambda c: data.kind_of(c) == "métrica" or bool(METRICS.search(_text(c)))),
    "errores-tecnicos-frecuentes": ("Errores técnicos frecuentes", "Fallos, sesgos y trampas que el programa advierte.", "el nombre o una variante nombra un fallo, un sesgo o una trampa", _lex(FREQUENT_ERRORS)),
    "formulas-y-matematica-aplicada": ("Fórmulas y matemática aplicada", "Leyes, fórmulas y conceptos cuantitativos.", "el nombre o una variante nombra una ley, una fórmula o un concepto cuantitativo", _lex(FORMULAS)),
    "inteligencia-artificial": ("Inteligencia artificial", "Modelos, agentes, evaluación y operación de sistemas con IA.", "el concepto nace en los bloques 46 a 50 o el nombre contiene un término de IA", _block_and_words("ia")),
    "seguridad-y-privacidad": ("Seguridad y privacidad", "Amenazas, controles, criptografía, identidad y privacidad.", "el concepto nace en los bloques 38 o 39 o el nombre contiene un término de seguridad", _block_and_words("seguridad")),
    "cloud-y-operabilidad": ("Cloud y operabilidad", "Nube, despliegue, observabilidad y respuesta a incidentes.", "el concepto nace en los bloques 33, 36, 40, 41 o 42 o el nombre contiene un término de operación", _block_and_words("cloud")),
    "sistemas-distribuidos": ("Sistemas distribuidos", "Concurrencia, replicación, consistencia, mensajería y consenso.", "el concepto nace en los bloques 31 o 32 o el nombre contiene un término de distribución", _block_and_words("distribuidos")),
    "producto-y-negocio": ("Producto y negocio", "Descubrimiento, economía, requisitos y gestión.", "el concepto nace en los bloques 10, 11, 12, 15, 34, 44 o 51 o el nombre contiene un término de producto o negocio", _block_and_words("producto")),
    "infraestructura": ("Infraestructura", "Máquinas, redes, sistemas operativos, plataformas y runtimes.", "el concepto nace en los bloques 02, 03, 22, 23, 33 o 40 o el nombre contiene un término de infraestructura", _block_and_words("infraestructura")),
    "datos-y-bases-de-datos": ("Datos y bases de datos", "Modelado, persistencia, transformación y gobierno de datos.", "el concepto nace en los bloques 29 o 30 o el nombre contiene un término de datos", _block_and_words("datos")),
}

# Orden y numeración de las treinta vistas.
ORDER = [
    ("diccionario-general", "Diccionario general de ingeniería de software"),
    ("alfabetico", "Diccionario alfabético"),
    ("sencillo", "Glosario sencillo"),
    ("tecnico", "Glosario técnico y formal"),
    ("por-etapa", "Glosario por etapa"),
    ("por-bloque", "Glosario por bloque"),
    ("por-rol", "Glosario por rol profesional"),
    ("ingles-espanol", "Glosario inglés-español"),
    ("espanol-ingles", "Glosario español-inglés"),
    ("siglas", "Siglas y abreviaturas"),
    ("confusiones", "Conceptos que se confunden"),
    ("pares-comparados", "Pares de conceptos comparados"),
    ("autores-y-referentes", ""),
    ("estandares-y-normas", ""),
    ("patrones-de-diseno", ""),
    ("patrones-de-arquitectura", ""),
    ("antipatrones", ""),
    ("metodologias", ""),
    ("tecnologias-y-herramientas", ""),
    ("vocabulario-profesional", ""),
    ("metricas-e-indicadores", ""),
    ("errores-tecnicos-frecuentes", ""),
    ("formulas-y-matematica-aplicada", ""),
    ("inteligencia-artificial", ""),
    ("seguridad-y-privacidad", ""),
    ("cloud-y-operabilidad", ""),
    ("sistemas-distribuidos", ""),
    ("producto-y-negocio", ""),
    ("infraestructura", ""),
    ("datos-y-bases-de-datos", ""),
]
VIEW_SLUGS = [slug for slug, _ in ORDER]
assert len(VIEW_SLUGS) == 30


def view_title(slug: str) -> str:
    return LEXICAL[slug][0] if slug in LEXICAL else dict(ORDER)[slug]


# --------------------------------------------------------------------------- datos
@lru_cache(maxsize=1)
def comparisons() -> list[dict]:
    return json.loads(COMPARISONS.read_text(encoding="utf-8"))["pares"]


@lru_cache(maxsize=1)
def role_classes() -> dict[str, tuple[str, set[str]]]:
    """slug del rol → (nombre, códigos de clase que enlaza su guía)."""
    result = {}
    for path in sorted((ROOT / "roles").glob("*.md")):
        if path.name == "README.md":
            continue
        text = path.read_text(encoding="utf-8")
        title = re.search(r"^#\s+(.+)$", text, re.M)
        name = re.sub(r"^[^\w]+", "", title.group(1)).strip() if title else path.stem
        result[path.stem] = (name, set(re.findall(r"SE-P\d{2,3}-C\d{3,}", text)))
    return result


def _concept_lookup() -> dict[str, data.Concept]:
    return gc.key_lookup()


def resolve_term(name: str) -> data.Concept | None:
    """Concepto del glosario cuyo nombre o variante coincide con el término (sin paréntesis)."""
    base = re.sub(r"\s*\(.*?\)", "", name).strip()
    lookup = _concept_lookup()
    for candidate in (name, base, base.split(" o ")[0]):
        found = lookup.get(data.key_of(candidate))
        if found is not None:
            return found
    return None


# --------------------------------------------------------------------------- utilidades de página
@lru_cache(maxsize=1)
def simple_definitions() -> dict[str, str]:
    """Definiciones en lenguaje llano escritas a mano (``glosario/datos/sencillo-*.txt``, líneas ``slug|texto``)."""
    found: dict[str, str] = {}
    for path in sorted(SIMPLE_DIR.glob("sencillo-*.txt")):
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            if not line.strip():
                continue
            slug, sep, body = line.partition("|")
            if not sep or not body.strip() or slug in found:
                raise ValueError(f"{path.name}:{number}: línea inválida o slug repetido ({slug!r})")
            found[slug] = body.strip()
    return found


def _head(title: str, intro: str, rule: str | None = None) -> list[str]:
    lines = [f"# Glosario · vista: {title}", "", "[↑ Glosario](../README.md) · [Todas las vistas](README.md)", "",
             f"![Glosario del programa: conceptos y vistas de consulta]({BANNER})", "", DISCLAIMER, "", intro, ""]
    if rule:
        lines += [f"Criterio de pertenencia (determinista y reproducible): {rule}. Las entradas siguen siendo las del glosario único; "
                  "esta vista no crea conceptos ni los duplica.", ""]
    return lines


def _finish(lines: list[str]) -> str:
    return "\n".join(lines).rstrip() + "\n"


def _grouped(entries: list[Entry], line_for: LineFor) -> list[str]:
    by_letter: dict[str, list[Entry]] = defaultdict(list)
    for entry in sorted(entries, key=lambda e: data.fold(e.concept.name)):
        by_letter[data.letter_of(entry.concept.slug)].append(entry)
    lines: list[str] = []
    for letter in sorted(by_letter, key=lambda l: (l == "0-9", l)):
        lines += [f"## {letter.upper()}", ""] + [line_for(e, VIEW_DIR) for e in by_letter[letter]] + [""]
    return lines


def _link(entry: Entry) -> str:
    return gc.entry_link(entry.concept, VIEW_DIR)


def _long_definition(entry: Entry, words: int = 70) -> str:
    first = entry.sections["Definición"].split("\n\n")[0]
    first = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", first).replace("**", "").strip()
    tokens = first.split()
    return " ".join(tokens[:words]) + ("…" if len(tokens) > words else "")


# --------------------------------------------------------------------------- vistas
def _view_general(items: list[Entry], line_for: LineFor) -> str:
    kinds: dict[str, int] = defaultdict(int)
    for e in items:
        kinds[data.kind_of(e.concept)] += 1
    rows = "\n".join(f"- {name}: {n}" for name, n in sorted(kinds.items()))
    lines = _head("Diccionario general de ingeniería de software",
                  f"Las {len(items)} entradas del glosario son un único diccionario general. Se consulta por [orden alfabético](alfabetico.md), "
                  "por [etapa](por-etapa.md), por [bloque](por-bloque.md) o por [rol](por-rol.md), y cada una enlaza las clases donde se enseña.")
    lines += ["Entradas por tipo:", "", rows, "", "Entrada del diccionario: [README del glosario](../README.md); letras en [índice alfabético](../indice/a.md).", ""]
    return _finish(lines)


def _view_alfabetico(items: list[Entry], line_for: LineFor) -> str:
    letters = sorted({data.letter_of(e.concept.slug) for e in items}, key=lambda l: (l == "0-9", l))
    counts = defaultdict(int)
    for e in items:
        counts[data.letter_of(e.concept.slug)] += 1
    lines = _head("Diccionario alfabético", "Una página por letra, con todas las entradas que empiezan por ella.")
    lines += [f"- [{l.upper()}](../indice/{l}.md) — {counts[l]} entradas" for l in letters] + [""]
    return _finish(lines)


def _view_sencillo(items: list[Entry], line_for: LineFor) -> str:
    core = [e for e in items if data.tier_of(e.concept) == "troncal" and "role" not in e.concept.kinds]
    lines = _head("Glosario sencillo", f"Los {len(core)} conceptos troncales (los que estructuran una parte) con su definición en una frase, "
                  "explicada como se la explicarías a una persona que empieza, sin entrar en el detalle técnico. Para el detalle, ver [el glosario técnico](tecnico.md) o la entrada completa.",
                  "el concepto es troncal (varias clases lo definen o es tema y sección a la vez) y no es una guía de rol")
    simple = simple_definitions()
    lines += _grouped(core, lambda e, base: f"- {gc.entry_link(e.concept, base)} — {simple.get(e.concept.slug) or _long_definition(e, 24)}")
    return _finish(lines)


def _view_tecnico(items: list[Entry], line_for: LineFor) -> str:
    core = [e for e in items if data.tier_of(e.concept) == "troncal" and "role" not in e.concept.kinds]
    lines = _head("Glosario técnico y formal", f"Los {len(core)} conceptos troncales con la definición de trabajo completa de la clase que los define, "
                  "su tipo y las clases donde se enseñan. Es la lectura para quien ya conoce el vocabulario básico.",
                  "el concepto es troncal y no es una guía de rol; la definición es la de la primera clase que lo define")
    def fmt(e: Entry, base: str) -> str:
        c = e.concept
        classes = ", ".join(gc.short_class_link(cid, base) for cid in gc.ranked_ids(c)[:4])
        plain = simple_definitions().get(c.slug)
        simple = f" **En sencillo:** {plain}" if plain else ""
        return f"- {gc.entry_link(c, base)} ({data.kind_of(c)}) — {_long_definition(e, 90)}{simple} Clases: {classes}."
    lines += _grouped(core, fmt)
    return _finish(lines)


def _view_etapa(items: list[Entry], line_for: LineFor) -> str:
    stages = data.program()["stages"]
    lines = _head("Glosario por etapa", "Cada etapa del programa agrupa los conceptos cuya primera aparición está en sus partes.")
    for stage in stages:
        n = sum(1 for e in items if not e.concept.role and data.classes()[e.concept.classes[0]].stage == stage["id"])
        lines.append(f"- [{stage['id']} — {stage['title']}](../familias/{stage['id'].lower()}.md) — {n} conceptos")
    lines += ["- [Rutas por rol](../familias/r.md) — guías de rol", ""]
    return _finish(lines)


def _view_bloque(items: list[Entry], line_for: LineFor) -> str:
    by_block: dict[str, list[Entry]] = defaultdict(list)
    for e in items:
        if e.concept.classes:
            by_block[block_of(e.concept)].append(e)
    lines = _head("Glosario por bloque", "Cada bloque curricular con los conceptos que nacen en él (los troncales primero). "
                  "El bloque es la unidad de numeración local `SE-Pnn-Cnnn`.", "el bloque es el de la primera clase que define el concepto")
    for block in cm.blocks():
        members = sorted(by_block.get(block["id"], []), key=lambda e: (data.tier_of(e.concept) != "troncal", data.fold(e.concept.name)))
        classes = cm.block_classes(block["id"])
        lines += [f"## Bloque {block['id']} — {block['title']}", "",
                  f"![Mapa del bloque {block['id']}](../../site/assets/program/bloques/bloque-{block['id']}.svg)", "",
                  f"{len(members)} conceptos que nacen en las {len(classes)} clases del bloque.", ""]
        lines += [line_for(e, VIEW_DIR) for e in members] + [""]
    return _finish(lines)


def _view_rol(items: list[Entry], line_for: LineFor) -> str:
    roles = role_classes()
    lines = _head("Glosario por rol profesional", "Para cada guía de rol, los conceptos troncales de las clases que la guía enlaza: el vocabulario que ese puesto necesita dominar.",
                  "el concepto es troncal y alguna de sus clases está enlazada en la guía del rol")
    for slug, (name, codes) in sorted(roles.items(), key=lambda kv: data.fold(kv[1][0])):
        members = [e for e in items if "role" not in e.concept.kinds and data.tier_of(e.concept) == "troncal" and codes & set(e.concept.classes)]
        members.sort(key=lambda e: data.fold(e.concept.name))
        lines += [f"## {name}", "", f"Guía: [roles/{slug}.md](../../roles/{slug}.md) · {len(members)} conceptos troncales.", ""]
        lines += [line_for(e, VIEW_DIR) for e in members[:60]]
        if len(members) > 60:
            lines.append(f"- … y {len(members) - 60} más; la lista completa se obtiene filtrando por las clases de la guía.")
        lines.append("")
    return _finish(lines)


def _english_pairs(items: list[Entry]) -> list[tuple[str, str, Entry]]:
    pairs = []
    for e in items:
        for alias in e.concept.aliases:
            if alias.lower() in ENGLISH_TERMS:
                pairs.append((e.concept.name, alias, e))
    return pairs


def _view_en_es(items: list[Entry], line_for: LineFor) -> str:
    pairs = sorted(_english_pairs(items), key=lambda p: data.fold(p[1]))
    lines = _head("Glosario inglés-español", "Términos que el sector usa en inglés y su concepto del glosario en español.",
                  "el término inglés es una variante registrada del concepto y figura en la lista de `ENGLISH_TERMS`")
    lines += [f"- **{en}** → {gc.entry_link(e.concept, VIEW_DIR, es)}" for es, en, e in pairs] + [""]
    return _finish(lines)


def _view_es_en(items: list[Entry], line_for: LineFor) -> str:
    pairs = sorted(_english_pairs(items), key=lambda p: data.fold(p[0]))
    lines = _head("Glosario español-inglés", "Conceptos del glosario con su término habitual en inglés.",
                  "el término inglés es una variante registrada del concepto y figura en la lista de `ENGLISH_TERMS`")
    lines += [f"- {gc.entry_link(e.concept, VIEW_DIR, es)} → **{en}**" for es, en, e in pairs] + [""]
    return _finish(lines)


def _view_siglas(items: list[Entry], line_for: LineFor) -> str:
    acr = re.compile(r"^[A-ZÁÉÍÓÚ0-9][A-Za-zÁÉÍÓÚ0-9/\-+.]{1,9}$")
    rows = []
    for e in items:
        c = e.concept
        if data.kind_of(c) == "sigla":
            expansion = next((a for a in c.aliases if not acr.match(a)), "")
            rows.append((c.name, expansion, e))
            continue
        for alias in c.aliases:
            if alias.isupper() and 2 <= len(alias) <= 10 and not alias.isdigit():
                rows.append((alias, c.name, e))
    rows.sort(key=lambda r: data.fold(r[0]))
    lines = _head("Siglas y abreviaturas", f"{len(rows)} siglas con el concepto o la expansión que les corresponde.",
                  "la entrada es del tipo «sigla», o una variante registrada está escrita en mayúsculas")
    for sigla, expansion, e in rows:
        extra = f" — {expansion}" if expansion else ""
        lines.append(f"- **{sigla}**{extra} · {gc.entry_link(e.concept, VIEW_DIR)}")
    lines.append("")
    return _finish(lines)


def _pair_terms(pair: dict) -> list[str]:
    return [t["nombre"] for t in pair["terminos"]]


def _view_confusiones(items: list[Entry], line_for: LineFor) -> str:
    lines = _head("Conceptos que se confunden", "Cada fila agrupa términos que el uso cotidiano mezcla. Cada grupo tiene su comparación completa en [pares comparados](pares-comparados.md).")
    for pair in comparisons():
        lines.append(f"- **{pair['titulo']}** — {pair['diferencia']} ([comparación](pares-comparados.md#{_anchor(pair['titulo'])}))")
    lines += ["", "Cada entrada del glosario añade, en su sección «Errores y confusiones comunes», las confusiones que nombran las clases.", ""]
    return _finish(lines)


def _anchor(text: str) -> str:
    text = data.fold(text)
    text = re.sub(r"[^a-z0-9 -]", "", text)
    return re.sub(r"\s+", "-", text.strip())


def _view_pares(items: list[Entry], line_for: LineFor) -> str:
    lines = _head("Pares de conceptos comparados", f"{len(comparisons())} comparaciones con definiciones, diferencia fundamental, cuándo usar y cuándo no usar cada concepto, "
                  "ejemplo, errores habituales y las clases donde se estudian. Las fuentes primarias de cada afirmación están en la sección «Fuentes» de las clases enlazadas.")
    for pair in comparisons():
        lines += [f"## {pair['titulo']}", ""]
        lines += ["| Concepto | Definición | Cuándo usarlo | Cuándo no |", "|---|---|---|---|"]
        for term in pair["terminos"]:
            concept = resolve_term(term["nombre"])
            name = gc.entry_link(concept, VIEW_DIR, term["nombre"]) if concept else term["nombre"]
            lines.append(f"| {name} | {term['definicion']} | {term['usar']} | {term['evitar']} |")
        lines += ["", f"**Diferencia fundamental.** {pair['diferencia']}", "", f"**Ejemplo.** {pair['ejemplo']}", "", "**Errores habituales.**", ""]
        lines += [f"- {error}" for error in pair["errores"]]
        studied = ", ".join(f"{gc.short_class_link(code, VIEW_DIR)} ({cm.class_by_code(code)['title']})" for code in pair["clases"])
        lines += ["", f"**Clases donde se estudian.** {studied}", ""]
    return _finish(lines)


def _make_lexical(slug: str) -> Callable[[list[Entry], LineFor], str]:
    title, intro, rule, predicate = LEXICAL[slug]

    def build(items: list[Entry], line_for: LineFor) -> str:
        members = [e for e in items if "role" not in e.concept.kinds and predicate(e.concept)]
        lines = _head(title, f"{intro} {len(members)} conceptos.", rule)
        lines += _grouped(members, line_for)
        return _finish(lines)

    return build


BUILDERS: dict[str, Callable[[list[Entry], LineFor], str]] = {
    "diccionario-general": _view_general,
    "alfabetico": _view_alfabetico,
    "sencillo": _view_sencillo,
    "tecnico": _view_tecnico,
    "por-etapa": _view_etapa,
    "por-bloque": _view_bloque,
    "por-rol": _view_rol,
    "ingles-espanol": _view_en_es,
    "espanol-ingles": _view_es_en,
    "siglas": _view_siglas,
    "confusiones": _view_confusiones,
    "pares-comparados": _view_pares,
    **{slug: _make_lexical(slug) for slug in LEXICAL},
}


def view_counts(items: list[Entry]) -> dict[str, int]:
    """Cuántas entradas lista cada vista (sin contar las vistas puramente navegacionales)."""
    counts = {}
    for slug in LEXICAL:
        counts[slug] = sum(1 for e in items if "role" not in e.concept.kinds and LEXICAL[slug][3](e.concept))
    return counts


def index_markdown(items: list[Entry]) -> str:
    counts = view_counts(items)
    rows = ["| N.º | Vista | Contenido |", "|---:|---|---|"]
    for number, (slug, _) in enumerate(ORDER, start=1):
        extra = f"{counts[slug]} conceptos" if slug in counts else "navegación y comparaciones"
        rows.append(f"| {number} | [{view_title(slug)}]({slug}.md) | {extra} |")
    lines = _head("Todas las vistas", f"El glosario es una sola base de {len(items)} conceptos con treinta formas de consultarla. "
                  "Ninguna vista copia las entradas: todas enlazan las mismas páginas del glosario, que a su vez enlazan las clases donde se enseña cada término.")
    lines += rows + ["", "Las comparaciones se editan en `glosario/comparaciones.json`; el resto de vistas se regeneran con `python scripts/build_glossary.py`.", ""]
    return _finish(lines)


def hub_table(items: list[Entry]) -> str:
    """Tabla «Elige según lo que buscas» del README del glosario, con conteos reales."""
    core = sum(1 for e in items if data.tier_of(e.concept) == "troncal" and "role" not in e.concept.kinds)
    counts = view_counts(items)
    rows = [
        ("Quiero entender un término sin jerga", "[Glosario sencillo](vistas/sencillo.md)", f"{len(simple_definitions())} conceptos troncales en lenguaje llano"),
        ("Quiero la definición exacta", "[Glosario técnico](vistas/tecnico.md)", f"{core} conceptos con definición de clase y versión sencilla"),
        ("Busco una palabra", "[Diccionario alfabético](vistas/alfabetico.md)", f"{len(items)} entradas, una página por letra"),
        ("Estudio un bloque", "[Glosario por bloque](vistas/por-bloque.md)", f"{len(cm.blocks())} bloques con su mapa"),
        ("Estudio una etapa", "[Glosario por etapa](vistas/por-etapa.md)", f"{len(data.program()['stages'])} etapas"),
        ("Me preparo para un puesto", "[Glosario por rol](vistas/por-rol.md)", f"{len(role_classes())} guías de rol"),
        ("Leo documentación en inglés", "[Inglés–español](vistas/ingles-espanol.md) · [Español–inglés](vistas/espanol-ingles.md)", "términos y falsos amigos"),
        ("No sé qué significa una sigla", "[Siglas y abreviaturas](vistas/siglas.md)", "siglas con su desarrollo"),
        ("Confundo dos conceptos", "[Se confunden](vistas/confusiones.md) · [Pares comparados](vistas/pares-comparados.md)", f"{len(comparisons())} pares con la diferencia"),
        ("Busco un patrón, un método o una norma", "[Patrones de diseño](vistas/patrones-de-diseno.md) · [Metodologías](vistas/metodologias.md) · [Normas](vistas/estandares-y-normas.md)", "catálogos temáticos"),
        ("Me interesa un dominio", "[IA](vistas/inteligencia-artificial.md) · [Seguridad](vistas/seguridad-y-privacidad.md) · [Cloud](vistas/cloud-y-operabilidad.md) · [Distribuidos](vistas/sistemas-distribuidos.md) · [Datos](vistas/datos-y-bases-de-datos.md)", "siete dominios"),
    ]
    lines = ["| Si… | Abre | Qué encontrarás |", "| --- | --- | --- |"] + [f"| {a} | {b} | {c} |" for a, b, c in rows]
    return "\n".join(lines)


def view_files(items: list[Entry], line_for: LineFor) -> dict[str, str]:
    files = {f"{VIEW_DIR}/README.md": gc.cross_references.resolve(index_markdown(items), VIEW_DIR)}
    for slug in VIEW_SLUGS:
        files[f"{VIEW_DIR}/{slug}.md"] = gc.cross_references.resolve(BUILDERS[slug](items, line_for), VIEW_DIR)
    return files
