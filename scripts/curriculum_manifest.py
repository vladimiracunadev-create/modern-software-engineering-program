#!/usr/bin/env python3
"""Manifiesto curricular canónico y resolvedor central de identificadores (ADR-009).

``curriculum/manifest.json`` es la **única fuente de verdad** de la estructura del programa: etapas, bloques (su
orden de presentación y su pertenencia a etapa) y clases (UID, código visible, posición, título, tipo, horas, estado,
alias históricos y rutas). Ningún generador debe deducir el bloque de una clase con aritmética ni asumir un total fijo:
todo se consulta aquí.

Uso como biblioteca::

    import curriculum_manifest as cm
    cm.class_by_code("SE-P01-C003"); cm.resolve("SE-017")          # alias v3, con su época
    cm.neighbors("SE-P01-C003")                                    # (anterior, siguiente) dentro del bloque

Uso como programa: ``--check`` valida el manifiesto; ``--bootstrap`` lo crea **una sola vez** a partir de la
planificación y del mapa de migración (nunca sobrescribe UID existentes).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "curriculum" / "manifest.json"
CODE = re.compile(r"^SE-P(\d{2,3})-C(\d{3,})$")
LEGACY = re.compile(r"^SE-(\d{3})$")
UID = re.compile(r"^cls-[0-9a-f]{12}$")
SCHEMA_VERSION = 1


@lru_cache(maxsize=1)
def load() -> dict:
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def reload() -> None:
    load.cache_clear()
    _index.cache_clear()


@lru_cache(maxsize=1)
def _index() -> dict:
    data = load()
    classes = [c for b in data["blocks"] for c in b["classes"]]
    by_code = {c["id"]: c for c in classes}
    by_uid = {c["uid"]: c for c in classes}
    legacy: dict[tuple[str, str], list[dict]] = {}
    for c in classes:
        for alias in c["legacy_ids"]:
            legacy.setdefault((alias["numbering"], alias["id"]), []).append(c)
    return {"classes": classes, "by_code": by_code, "by_uid": by_uid, "legacy": legacy,
            "blocks": {b["id"]: b for b in data["blocks"]}}


def stages() -> list[dict]:
    return load()["stages"]


def blocks(presentation_order: bool = True) -> list[dict]:
    """Bloques en orden de presentación (por defecto) o por identificador."""
    items = list(load()["blocks"])
    return sorted(items, key=(lambda b: b["order"]) if presentation_order else (lambda b: b["id"]))


def block(block_id: str) -> dict:
    return _index()["blocks"][block_id]


def classes(developed_only: bool = False) -> list[dict]:
    """Todas las clases en orden de presentación: bloque y, dentro de él, posición."""
    out = [c for b in blocks() for c in sorted(b["classes"], key=lambda c: c["position"])]
    return [c for c in out if c["status"] == "developed"] if developed_only else out


def class_by_code(code: str) -> dict:
    return _index()["by_code"][code]


def class_by_uid(uid: str) -> dict:
    return _index()["by_uid"][uid]


def resolve(ref: str, era: str | None = None) -> list[dict]:
    """Resuelve un código nuevo, un UID o un alias histórico. Un alias puede ser ambiguo: devuelve todas las clases que lo usaron.

    ``era`` ("v3", "v2") fija la numeración; sin ella un alias ``SE-NNN`` se resuelve en la vigente (v3) y, si no
    existe, en la anterior.
    """
    ix = _index()
    if CODE.match(ref):
        return [ix["by_code"][ref]] if ref in ix["by_code"] else []
    if UID.match(ref):
        return [ix["by_uid"][ref]] if ref in ix["by_uid"] else []
    if LEGACY.match(ref):
        if era:
            return list(ix["legacy"].get((era, ref), []))
        return list(ix["legacy"].get(("v3", ref)) or ix["legacy"].get(("v2", ref), []))
    return []


def ambiguous_aliases() -> dict[str, list[dict]]:
    """Alias históricos que designaron clases distintas según la época."""
    ix = _index()
    seen: dict[str, dict[str, dict]] = {}
    for (era, alias), items in ix["legacy"].items():
        for c in items:
            seen.setdefault(alias, {})[c["uid"]] = c
    return {a: list(v.values()) for a, v in seen.items() if len(v) > 1}


def block_classes(block_id: str) -> list[dict]:
    return sorted(block(block_id)["classes"], key=lambda c: c["position"])


def neighbors(code: str) -> tuple[dict | None, dict | None]:
    """Clase anterior y siguiente **dentro del bloque** (None en los extremos)."""
    c = class_by_code(code)
    seq = [x for x in block_classes(c["block_id"]) if x["status"] == "developed"]
    i = [x["id"] for x in seq].index(code)
    return (seq[i - 1] if i > 0 else None, seq[i + 1] if i + 1 < len(seq) else None)


def block_neighbors(block_id: str) -> tuple[dict | None, dict | None]:
    seq = [b for b in blocks() if any(c["status"] == "developed" for c in b["classes"])]
    i = [b["id"] for b in seq].index(block_id)
    return (seq[i - 1] if i > 0 else None, seq[i + 1] if i + 1 < len(seq) else None)


def developed_blocks() -> list[dict]:
    return [b for b in blocks() if any(c["status"] == "developed" for c in b["classes"])]


def source_path(c: dict) -> Path:
    return ROOT / "content" / f"part-{c['block_id']}" / f"{c['id']}.md"


def totals() -> dict:
    """Estadísticas calculadas, nunca escritas a mano."""
    cl = classes()
    dev = [c for c in cl if c["status"] == "developed"]
    return {"blocks": len(load()["blocks"]), "developed_blocks": len(developed_blocks()), "classes": len(cl), "developed": len(dev),
            "planned": len(cl) - len(dev), "hours": sum(c["hours"] for c in cl), "developed_hours": sum(c["hours"] for c in dev),
            "workshops": sum(1 for c in cl if c["kind"] == "taller"), "projects": sum(1 for c in cl if c["kind"] == "proyecto")}


def validate(data: dict | None = None) -> list[str]:
    data = data or load()
    problems: list[str] = []
    stage_ids = {s["id"] for s in data["stages"]}
    if data.get("schema_version") != SCHEMA_VERSION:
        problems.append("schema_version desconocida")
    orders = [b["order"] for b in data["blocks"]]
    if sorted(orders) != list(range(1, len(orders) + 1)):
        problems.append("el orden de presentación de los bloques no es una permutación de 1..N")
    seen_uid, seen_code, seen_path = set(), set(), set()
    for b in data["blocks"]:
        if b["stage_id"] not in stage_ids:
            problems.append(f"bloque {b['id']}: etapa desconocida")
        positions = [c["position"] for c in b["classes"]]
        if sorted(positions) != list(range(1, len(positions) + 1)):
            problems.append(f"bloque {b['id']}: posiciones no consecutivas")
        for c in b["classes"]:
            if not UID.match(c["uid"]) or c["uid"] in seen_uid:
                problems.append(f"{c['id']}: UID inválido o repetido")
            seen_uid.add(c["uid"])
            m = CODE.match(c["id"])
            if not m or m.group(1) != b["id"] or int(m.group(2)) != c["local_number"]:
                problems.append(f"{c['id']}: código incoherente con su bloque o número local")
            if c["id"] in seen_code or c["canonical_path"] in seen_path:
                problems.append(f"{c['id']}: código o ruta repetidos")
            seen_code.add(c["id"]); seen_path.add(c["canonical_path"])
    uids = seen_uid
    for b in data["blocks"]:
        for c in b["classes"]:
            for p in c["prerequisites"]:
                if p not in uids:
                    problems.append(f"{c['id']}: prerrequisito {p} no existe")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="valida el manifiesto")
    args = parser.parse_args()
    problems = validate()
    if problems:
        print("MANIFEST_INVALID:", *problems[:20], sep="\n  ")
        return 1
    t = totals()
    print(f"MANIFEST_OK: {t['blocks']} bloques, {t['classes']} clases ({t['developed']} desarrolladas, {t['planned']} planificadas), {t['hours']} h")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
