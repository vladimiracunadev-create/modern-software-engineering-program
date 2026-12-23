#!/usr/bin/env python3
"""Añade una clase nueva a un bloque del manifiesto curricular (ADR-009).

La clase recibe el siguiente número local libre, un ``uid`` permanente y la posición que se indique (por defecto,
justo antes del taller o del proyecto que cierra el bloque). Las demás clases del bloque conservan su código; solo
cambian de ``position`` las que quedan detrás. La clase se marca con la cohorte de la ampliación
(``program_state.AMPLIACION``): lleva texto editorial íntegro en ``content/`` y no tiene actividad ni rúbrica de fase 3 o 4.

Uso:
    python scripts/manifest_add_class.py --block 20 --title "OAuth 2 y OpenID Connect a fondo" \\
        --requires SE-P20-C005 [--hours 4] [--position 11]

Con ``--dry-run`` solo imprime la entrada. Después hay que ejecutar ``scripts/renumber_block.py --block NN --apply`` (deja los códigos consecutivos en el orden pedagógico;
el código que imprime esta herramienta es provisional), escribir ``content/part-NN/<código definitivo>.md`` y regenerar
(``build_program_blueprint.py``, ``build_phase2.py``, ``build_phase3.py``, ``build_phase4.py``…): ninguna clase existe
como publicada hasta que su contenido está en el repositorio.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import unicodedata
import re
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import curriculum_manifest as cm  # noqa: E402
import program_state as ps  # noqa: E402

MANIFEST = Path(__file__).resolve().parents[1] / "curriculum" / "manifest.json"


def slugify(value: str) -> str:
    ascii_value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", "-", ascii_value).strip("-")


def new_uid(code: str, taken: set[str]) -> str:
    """UID estable derivado del código; si ya existiera se desplaza, nunca se reutiliza."""
    salt = 0
    while True:
        uid = "cls-" + hashlib.sha256(f"{code}:{salt}".encode()).hexdigest()[:12]
        if uid not in taken:
            return uid
        salt += 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--block", required=True, help="identificador del bloque, por ejemplo 20")
    parser.add_argument("--title", required=True)
    parser.add_argument("--hours", type=int, default=4)
    parser.add_argument("--requires", nargs="*", default=[], help="códigos de las clases que son prerrequisito")
    parser.add_argument("--position", type=int, help="posición en el bloque; por defecto, antes del primer taller o proyecto")
    parser.add_argument("--kind", default="nuclear", choices=["nuclear", "taller", "proyecto"])
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    data = cm.load()
    block = next(b for b in data["blocks"] if b["id"] == args.block.zfill(2))
    classes = block["classes"]
    taken = {c["uid"] for b in data["blocks"] for c in b["classes"]}
    prereq = []
    for code in args.requires:
        try:
            prereq.append(cm.class_by_code(code)["uid"])
        except KeyError:
            raise SystemExit(f"prerrequisito desconocido: {code}") from None

    local = max(c["local_number"] for c in classes) + 1
    code = f"SE-P{block['id']}-C{local:03d}"
    slug = slugify(args.title)
    position = args.position or next((c["position"] for c in classes if c["kind"] in ("taller", "proyecto")), len(classes) + 1)
    for c in classes:
        if c["position"] >= position:
            c["position"] += 1
    entry = {
        "uid": new_uid(code, taken), "id": code, "block_id": block["id"], "stage_id": block["stage_id"],
        "local_number": local, "position": position, "title": args.title, "slug": slug, "kind": args.kind,
        "status": "developed", "hours": args.hours, "prerequisites": prereq, "legacy_ids": [], "legacy_paths": [],
        "cohort": ps.AMPLIACION,
        "canonical_path": f"{block['path']}/{code.lower()}-{slug}", "content_version": 1,
    }
    classes.append(entry)
    classes.sort(key=lambda c: c["position"])
    problems = cm.validate(data)
    if problems:
        raise SystemExit("MANIFEST_INVALID:\n  " + "\n  ".join(problems[:10]))
    print(json.dumps(entry, ensure_ascii=False))
    if not args.dry_run:
        MANIFEST.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
        print(f"MANIFEST_UPDATED: {code} (provisional) en el bloque {block['id']}, posición {position}; ahora: python scripts/renumber_block.py --block {block['id']} --apply")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
