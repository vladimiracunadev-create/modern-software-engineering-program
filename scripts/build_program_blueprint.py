from __future__ import annotations

import argparse
import json
import re
import unicodedata
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import curriculum_manifest as cm  # noqa: E402
import program_state as state  # noqa: E402


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "curriculum.yaml"
CATALOG = ROOT / "catalog.json"

PHASE_3_TARGET_END = sum(len(state.contract_class_ids(n)) for n in state.PHASE3_PARTS)  # clases de los bloques con contratos de fase 3
PHASE_4_CLASS_COUNT = sum(len(state.contract_class_ids(n)) for n in state.PHASE4_PARTS)

STAGES = [(stage["id"], stage["title"]) for stage in cm.stages()]  # etapas del manifiesto

# La estructura (bloques, clases, orden, horas, títulos) vive en curriculum/manifest.json (ADR-009); aquí solo se deriva.


def slugify(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    ascii_value = normalized.encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", "-", ascii_value).strip("-")


KIND = {"nuclear": "class", "taller": "studio", "proyecto": "project"}


def build_full_plan() -> list[dict]:
    """Los bloques del manifiesto, con sus clases en orden pedagógico. Nada se deduce de un total ni de un tamaño fijo."""
    stage_names = dict(STAGES)
    parts = []
    for block in cm.blocks(presentation_order=False):
        if block["stage_id"] not in stage_names:
            raise ValueError(f"Block {block['id']} has an unknown stage")
        lessons = [{
            "id": c["id"], "uid": c["uid"], "position": c["position"], "title": c["title"], "kind": KIND[c["kind"]],
            "estimated_hours": c["hours"], "path": c["canonical_path"],
        } for c in cm.block_classes(block["id"])]
        parts.append({
            "id": block["id"], "stage": block["stage_id"], "stage_title": stage_names[block["stage_id"]], "title": block["title"],
            "owner": block.get("owner", "suite"), "path": block["path"], "order": block["order"], "lessons": lessons,
        })
    return parts


def build_payload() -> dict:
    """`parts` contiene solo las partes con contenido; el resto va en `planned_scope`."""
    full_plan = build_full_plan()
    developed_ids = {f"{n:02d}" for n in state.developed_parts()}
    parts = [part for part in full_plan if part["id"] in developed_ids]
    planned = [part for part in full_plan if part["id"] not in developed_ids]
    return {
        "schema_version": 1,
        "program": "modern-software-engineering-program",
        "language": "es",
        "baseline_date": "2026-09-30",
        "phase_3_target": {
            "first_class": state.part_first_class(state.PHASE3_PARTS[0]),
            "last_class": state.contract_class_ids(state.PHASE3_PARTS[-1])[-1],
            "classes": PHASE_3_TARGET_END,
        },
        "phase_4_target": {
            "parts": [f"{number:02d}" for number in state.PHASE4_PARTS],
            "classes": PHASE_4_CLASS_COUNT,
        },
        "part_count": len(parts),
        "class_count": sum(len(part["lessons"]) for part in parts),
        "estimated_hours": sum(
            lesson["estimated_hours"] for part in parts for lesson in part["lessons"]
        ),
        "planned_scope": {
            "decision": "docs/adr/ADR-007-pedagogical-renumbering-and-new-parts.md",
            "decisions": [
                "docs/adr/ADR-004-expand-to-540-class-scope.md",
                "docs/adr/ADR-006-extend-program-parts-45-48-and-roles.md",
                "docs/adr/ADR-007-pedagogical-renumbering-and-new-parts.md",
                "docs/adr/ADR-008-enterprise-solutions-and-statistical-architecture-expansion.md",
                "docs/adr/ADR-009-curricular-modularization-local-numbering.md",
            ],
            "part_count": len(full_plan),
            "class_count": sum(len(part["lessons"]) for part in full_plan),
            "estimated_hours": sum(
                lesson["estimated_hours"] for part in full_plan for lesson in part["lessons"]
            ),
            "first_class": full_plan[0]["lessons"][0]["id"],
            "last_class": full_plan[-1]["lessons"][-1]["id"],
            "unpublished_parts": [
                {
                    "id": part["id"],
                    "title": part["title"],
                    "first_class": part["lessons"][0]["id"],
                    "last_class": part["lessons"][-1]["id"],
                    "status": "planned",
                }
                for part in planned
            ],
        },
        "stages": [{"id": key, "title": value} for key, value in STAGES],
        "parts": parts,
    }


def render(payload: dict) -> str:
    # JSON is a strict subset of YAML; keeping this representation avoids a runtime
    # dependency while preserving a curriculum.yaml contract for downstream tools.
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def write_or_check(path: Path, content: str, check: bool) -> bool:
    if check:
        return path.exists() and path.read_text(encoding="utf-8") == content
    path.write_text(content, encoding="utf-8", newline="\n")
    return True


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    payload = build_payload()
    catalog = {
        "program": payload["program"],
        "baseline_date": payload["baseline_date"],
        "stages": len(payload["stages"]),
        "parts": payload["part_count"],
        "classes": payload["class_count"],
        "estimated_hours": payload["estimated_hours"],
        "planned_parts": payload["planned_scope"]["part_count"],
        "planned_classes": payload["planned_scope"]["class_count"],
        "unpublished_parts": [part["id"] for part in payload["planned_scope"]["unpublished_parts"]],
        "phase_3_target": payload["phase_3_target"],
        "phase_4_target": payload["phase_4_target"],
    }
    targets = [
        (OUTPUT, render(payload)),
        (CATALOG, json.dumps(catalog, ensure_ascii=False, indent=2) + "\n"),
    ]
    stale = [str(path.relative_to(ROOT)) for path, content in targets if not write_or_check(path, content, args.check)]
    if stale:
        print("GENERATED_FILES_STALE: " + ", ".join(stale))
        return 1
    print(f"PROGRAM_BLUEPRINT_OK: {payload['part_count']} parts, {payload['class_count']} classes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
