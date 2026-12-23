#!/usr/bin/env python3
"""Crea ``curriculum/manifest.json`` una sola vez, a partir de la planificación vigente, el mapa de migración y el orden aprobado.

Después de crearlo el manifiesto es la fuente de verdad: este script se niega a sobrescribirlo (los UID son inmutables).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit_block_order as abo  # noqa: E402
import audit_curriculum as ac  # noqa: E402
import build_program_blueprint as bp  # noqa: E402
import curriculum_manifest as cm  # noqa: E402
import curriculum_migration_map as mm  # noqa: E402


def main() -> int:
    if cm.MANIFEST.exists():
        print("MANIFEST_EXISTS: no se sobrescribe (los UID son inmutables)")
        return 1
    rows, _ = mm.build()
    inventory = {r["legacy_id_v3"]: r for r in ac.load_inventory()}
    order = {b: i + 1 for i, b in enumerate(json.loads(mm.ORDER_JSON.read_text(encoding="utf-8"))["approved"])}
    by_v3 = {r["legacy_id_v3"]: r for r in rows}
    stage_title = dict(bp.STAGES)
    plan = {p["id"]: p for p in bp.build_full_plan()}
    blocks = []
    for pid, part in plan.items():
        classes = []
        for lesson in part["lessons"]:
            row = by_v3.get(lesson["id"])
            if row is None:
                continue
            inv = inventory[lesson["id"]]
            prereq = [by_v3[t]["uid"] for t in inv["prereq_class_refs"] if t in by_v3 and lesson["id"] not in abo.REVIEWED]
            classes.append({
                "uid": row["uid"], "id": row["new_id"], "block_id": pid, "stage_id": part["stage"],
                "local_number": row["position_new"], "position": row["position_new"], "title": row["title"],
                "slug": row["path_new"].rsplit("/", 1)[-1].split("-", 3)[3], "kind": row["kind"], "status": "developed",
                "hours": row["hours"], "prerequisites": prereq, "legacy_ids": row["legacy_ids"], "legacy_paths": [row["path_old"]],
                "canonical_path": row["path_new"], "content_version": 1,
            })
        blocks.append({"id": pid, "stage_id": part["stage"], "order": order[pid], "title": part["title"],
                       "slug": part["path"].rsplit("/", 1)[-1], "path": part["path"], "status": "developed", "classes": classes})
    data = {"schema_version": cm.SCHEMA_VERSION, "program": "modern-software-engineering-program", "language": "es",
            "decision": "docs/adr/ADR-009-curricular-modularization-local-numbering.md",
            "stages": [{"id": k, "title": v} for k, v in bp.STAGES], "blocks": blocks}
    problems = cm.validate(data)
    if problems:
        print("MANIFEST_INVALID:", *problems[:20], sep="\n  ")
        return 1
    cm.MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    cm.MANIFEST.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"MANIFEST_CREATED: {len(blocks)} bloques, {sum(len(b['classes']) for b in blocks)} clases")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
