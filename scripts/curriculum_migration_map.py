#!/usr/bin/env python3
"""Mapa de migración curricular en simulación (fase 3 de ADR-009): no modifica ningún archivo del programa.

Para cada clase desarrollada calcula su UID permanente, su identificador local por bloque
(``SE-P<parte>-C<posición>``), la ruta nueva propuesta y los alias históricos, y detecta colisiones antes
de migrar nada. Escribe ``docs/migracion-curricular/MAPA-MIGRACION-CURRICULAR.{json,csv}``.

Reglas que el mapa fija (ver ``docs/adr/ADR-009-...``):

* el UID se asigna **una sola vez**: si el mapa ya existe, se reutiliza el UID de cada clase y nunca se recalcula;
* el identificador local sale de la posición dentro del bloque, no de aritmética sobre un total global;
* los identificadores de épocas anteriores (v2, antes de ADR-007) y vigentes (v3) se conservan como alias con su versión,
  porque un mismo texto ``SE-013`` designó clases distintas en cada época;
* la posición de cada clase dentro de su bloque no cambia; el orden de presentación de los bloques sale de ``ORDEN-BLOQUES.json``
  (aprobado) y los candidatos que quedan abiertos figuran en ``pedagogical_review``.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit_curriculum as ac  # noqa: E402

from audit_block_order import REVIEWED as REVIEWED_ADVANCES  # noqa: E402

ROOT = ac.ROOT
OUT = ac.OUT
ORDER_JSON = OUT / "ORDEN-BLOQUES.json"
MAP_JSON = OUT / "MAPA-MIGRACION-CURRICULAR.json"
MAP_CSV = OUT / "MAPA-MIGRACION-CURRICULAR.csv"
NAMESPACE = "modern-software-engineering-program/class/v1"


def new_class_id(part: str, position: int) -> str:
    return f"SE-P{part}-C{position:03d}"


def make_uid(legacy_v3: str) -> str:
    return "cls-" + hashlib.sha256(f"{NAMESPACE}:{legacy_v3}".encode("utf-8")).hexdigest()[:12]


def slug_of(path: str) -> str:
    leaf = path.rsplit("/", 1)[-1]
    return re.sub(r"^se-\d{3}-", "", leaf)


def build() -> tuple[list[dict], dict]:
    inventory = ac.load_inventory()
    audit = ac.audit(inventory)
    existing = {}
    if MAP_JSON.exists():
        existing = {r["legacy_id_v3"]: r["uid"] for r in json.loads(MAP_JSON.read_text(encoding="utf-8"))["classes"]}
    approved = json.loads(ORDER_JSON.read_text(encoding="utf-8"))["approved"]
    order = {b: i + 1 for i, b in enumerate(approved)}
    by_class = {r["legacy_id_v3"]: r for r in inventory}
    review = defaultdict(list)
    for d in audit["forward_class_dependencies"]:
        a, b = by_class[d["class"]]["part"], by_class[d["depends_on"]]["part"]
        if (a != b and order[b] < order[a]) or d["class"] in REVIEWED_ADVANCES:
            continue  # resuelta por el orden de presentación aprobado
        review[d["class"]].append(f"prerrequisito {d['depends_on']}: pasar a prerrequisito externo o lectura previa explícita")
    for d in audit["forward_part_dependencies"]:
        a, b = by_class[d["class"]]["part"], f"{d['part_ref']:02d}"
        if order[b] < order[a] or d["class"] in REVIEWED_ADVANCES:
            continue
        review[d["class"]].append(f"cita la Parte {b}, que se presenta después: pasar a prerrequisito externo")
    rows = []
    for r in inventory:
        part, pos = r["part"], r["position_in_part"]
        slug = slug_of(r["legacy_path"])
        part_dir = r["legacy_path"].rsplit("/", 1)[0]
        new_id = new_class_id(part, pos)
        rows.append({
            "uid": existing.get(r["legacy_id_v3"]) or make_uid(r["legacy_id_v3"]),
            "new_id": new_id,
            "legacy_ids": [
                {"id": r["legacy_id_v3"], "numbering": "v3", "era": "ADR-007, desde 2026-11-23"},
                *([{"id": r["legacy_id_v2"], "numbering": "v2", "era": "antes de ADR-007"}] if r["legacy_id_v2"] and r["legacy_id_v2"] != r["legacy_id_v3"] else []),
            ],
            "legacy_id_v3": r["legacy_id_v3"], "legacy_id_v2": r["legacy_id_v2"],
            "stage_id": r["stage"], "block_id_old": r["part"], "block_id_new": part,
            "position_old": pos, "position_new": pos, "block_order_new": order[part],
            "title": r["title"], "kind": r["kind"], "hours": r["hours"],
            "path_old": r["legacy_path"], "path_new": f"{part_dir}/se-p{part}-c{pos:03d}-{slug}",
            "url_old": f"classes/{r['legacy_id_v3']}.html", "url_new": f"classes/{new_id}.html",
            "reason": "numeración local por bloque y orden de presentación de bloques aprobado (ADR-009)",
            "pedagogical_review": review.get(r["legacy_id_v3"], []),
            "status": "simulado",
        })
    return rows, audit


def check(rows: list[dict]) -> dict:
    problems: list[str] = []
    for key in ("uid", "new_id", "path_new", "url_new"):
        dup = [v for v, n in Counter(r[key] for r in rows).items() if n > 1]
        if dup:
            problems.append(f"{key} repetido: {dup[:5]}")
    v3 = Counter(r["legacy_id_v3"] for r in rows)
    if any(n > 1 for n in v3.values()):
        problems.append("un identificador v3 aparece en más de una clase")
    by_v3 = {r["legacy_id_v3"]: r for r in rows}
    # Identificadores v2 que hoy designan OTRA clase: el caso que obliga a versionar los alias.
    reused = [{"alias": r["legacy_id_v2"], "old_class": r["title"], "today_is": by_v3[r["legacy_id_v2"]]["title"]}
              for r in rows if r["legacy_id_v2"] and r["legacy_id_v2"] != r["legacy_id_v3"] and r["legacy_id_v2"] in by_v3
              and by_v3[r["legacy_id_v2"]]["uid"] != r["uid"]]
    if any(not re.fullmatch(r"SE-P\d{2}-C\d{3,}", r["new_id"]) for r in rows):
        problems.append("identificador nuevo con formato inválido")
    blocks = Counter(r["block_id_new"] for r in rows)
    return {"problems": problems, "reused_v2_ids": reused, "blocks": dict(sorted(blocks.items())),
            "classes": len(rows), "block_sizes": dict(sorted(Counter(blocks.values()).items()))}


def to_csv(rows: list[dict]) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["uid", "new_id", "legacy_id_v3", "legacy_id_v2", "stage_id", "block_id_old", "block_id_new", "position_old", "position_new", "block_order_new",
                "title", "kind", "hours", "path_old", "path_new", "url_old", "url_new", "reason", "pedagogical_review", "status"])
    for r in rows:
        w.writerow([r["uid"], r["new_id"], r["legacy_id_v3"], r["legacy_id_v2"] or "", r["stage_id"], r["block_id_old"], r["block_id_new"],
                    r["position_old"], r["position_new"], r["block_order_new"], r["title"], r["kind"], r["hours"], r["path_old"], r["path_new"], r["url_old"], r["url_new"],
                    r["reason"], " | ".join(r["pedagogical_review"]), r["status"]])
    return buf.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="falla si hay colisiones o si el mapa publicado está desactualizado")
    args = parser.parse_args()
    rows, _ = build()
    result = check(rows)
    payload = {"schema_version": 1, "mode": "simulacion", "namespace": NAMESPACE, "summary": {k: v for k, v in result.items() if k != "problems"},
               "classes": rows}
    json_text = json.dumps(payload, ensure_ascii=False, indent=1) + "\n"
    csv_text = to_csv(rows)
    if result["problems"]:
        print("MIGRATION_MAP_PROBLEMS:", *result["problems"], sep="\n  ")
        return 1
    if args.check:
        stale = [p.name for p, t in ((MAP_JSON, json_text), (MAP_CSV, csv_text))
                 if not p.exists() or p.read_text(encoding="utf-8").replace("\r\n", "\n") != t]
        if stale:
            print("MIGRATION_MAP_STALE:", ", ".join(stale))
            return 1
    else:
        OUT.mkdir(parents=True, exist_ok=True)
        MAP_JSON.write_text(json_text, encoding="utf-8", newline="\n")
        MAP_CSV.write_text(csv_text, encoding="utf-8", newline="\n")
    print(f"MIGRATION_MAP_OK: {len(rows)} classes, {len(result['blocks'])} blocks, {len(result['reused_v2_ids'])} reused v2 ids, no collisions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
