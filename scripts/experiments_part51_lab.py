"""Datos y utilidades compartidas de los experimentos de la Parte 51 (arquitectura empresarial).

Todo es sintético y de solo biblioteca estándar. El caso conductor, la *Municipalidad de Valle Claro*,
es ficticio: sus capacidades, sus aplicaciones, sus cifras y sus puntajes son supuestos del autor
para mostrar un método, no una medición de ninguna institución real.
"""
from __future__ import annotations

import math
import random
from itertools import combinations

SEED = 51


def table(header: list[str], rows: list[tuple]) -> str:
    cells = [[str(c) for c in header]] + [[str(c) for c in r] for r in rows]
    widths = [max(len(r[i]) for r in cells) for i in range(len(header))]
    lines = []
    for n, r in enumerate(cells):
        lines.append(" | ".join(c.ljust(widths[i]) for i, c in enumerate(r)))
        if n == 0:
            lines.append("-+-".join("-" * w for w in widths))
    return "\n".join(lines)


def es(value: float, nd: int = 2) -> str:
    return f"{value:.{nd}f}".replace(".", ",")


# --------------------------------------------------------------------------- capacidades
# (id, nombre, importancia estratégica 1-5, madurez actual 1-5, madurez objetivo 1-5)
CAPABILITIES = [
    ("C01", "Atención ciudadana", 5, 2, 4),
    ("C02", "Permisos de edificación", 5, 2, 4),
    ("C03", "Patentes comerciales", 4, 3, 4),
    ("C04", "Recaudación y tributos", 5, 3, 4),
    ("C05", "Catastro y gestión territorial", 4, 2, 4),
    ("C06", "Servicios sociales", 4, 2, 3),
    ("C07", "Aseo y residuos", 3, 3, 3),
    ("C08", "Tránsito y permisos de circulación", 3, 3, 3),
    ("C09", "Gestión financiera", 4, 4, 4),
    ("C10", "Gestión de personas", 3, 3, 3),
    ("C11", "Compras y contratos", 3, 3, 4),
    ("C12", "Transparencia y datos abiertos", 4, 1, 3),
    ("C13", "Emergencias y seguridad", 5, 2, 4),
    ("C14", "Gestión documental", 4, 2, 4),
]

# (id, nombre, tecnología, estado) estado: vigente, legado o planilla
APPLICATIONS = [
    ("A01", "Portal ciudadano", "PHP 8 / Laravel", "vigente"),
    ("A02", "CRM de atención", "SaaS", "vigente"),
    ("A03", "Sistema de permisos", "PHP 5.6 / SQL Server 2012", "legado"),
    ("A04", "Sistema de patentes", "Java 8 / Oracle", "legado"),
    ("A05", "Cobranza y tesorería", ".NET Framework 4.8 / SQL Server", "vigente"),
    ("A06", "Catastro GIS", "PostGIS / QGIS", "vigente"),
    ("A07", "Ficha social", "PHP 7 / MySQL", "legado"),
    ("A08", "Rutas de aseo", "Planilla de cálculo", "planilla"),
    ("A09", "Permisos de circulación", ".NET Framework 4.8 / SQL Server", "vigente"),
    ("A10", "ERP financiero", "Producto comercial", "vigente"),
    ("A11", "Remuneraciones", "Producto comercial", "vigente"),
    ("A12", "Compras públicas", "Plataforma externa", "vigente"),
    ("A13", "Portal de transparencia", "CMS", "vigente"),
    ("A14", "Despacho de emergencias", "Producto comercial", "vigente"),
    ("A15", "Gestor documental", "Producto comercial", "legado"),
    ("A16", "Inspecciones en planilla", "Planilla de cálculo", "planilla"),
    ("A17", "Bus de integración", "ESB", "legado"),
    ("A18", "Data mart municipal", "SQL Server", "vigente"),
]

# aplicación -> capacidades que soporta
SUPPORTS = {
    "A01": ["C01", "C03", "C08"],
    "A02": ["C01"],
    "A03": ["C02"],
    "A04": ["C03"],
    "A05": ["C04", "C03", "C08"],
    "A06": ["C05", "C02"],
    "A07": ["C06"],
    "A08": ["C07"],
    "A09": ["C08"],
    "A10": ["C09", "C11"],
    "A11": ["C10"],
    "A12": ["C11"],
    "A13": ["C12"],
    "A14": ["C13"],
    "A15": ["C14", "C02"],
    "A16": ["C02", "C03"],
    "A17": [],
    "A18": ["C12", "C04"],
}


def coverage() -> dict[str, list[str]]:
    by_cap: dict[str, list[str]] = {c[0]: [] for c in CAPABILITIES}
    for app, caps in SUPPORTS.items():
        for cap in caps:
            by_cap[cap].append(app)
    return by_cap


# --------------------------------------------------------------------------- decisiones
def weighted(scores: dict[str, dict[str, int]], weights: dict[str, float]) -> dict[str, float]:
    # fsum: suma exacta e igual en todas las versiones de Python (sum() cambió de algoritmo en 3.12)
    total = math.fsum(weights.values())
    return {opt: math.fsum(weights[c] * s[c] for c in weights) / total for opt, s in scores.items()}


def rng() -> random.Random:
    return random.Random(SEED)


def pairs(items):
    return combinations(items, 2)
