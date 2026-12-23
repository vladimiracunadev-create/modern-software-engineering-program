#!/usr/bin/env python3
"""Migra las fuentes del identificador global ``SE-NNN`` al código local ``SE-Pnn-Cnnn`` (fase 4 de ADR-009).

Sin ``--apply`` solo simula y cuenta. Con ``--apply``:

1. renombra ``content/part-NN/SE-NNN.md`` y las figuras ``content/part-NN/figures/se-NNN-*.svg``;
2. reescribe en las fuentes escritas a mano cada ``SE-NNN`` (y su forma de ruta ``se-nnn-``) por el código nuevo,
   resolviendo el número en la numeración vigente (v3) mediante el manifiesto.

No toca lo generado (``classes/``, ``site/``, glosario generado, roles, README) —se regenera— ni los documentos históricos
(registros fechados que deben conservar las numeraciones de su época). Es idempotente: tras migrar no queda ``SE-NNN``
que reescribir. No usa reemplazos ciegos: solo reconoce el número como identificador completo y deja intacto lo que no
está en el manifiesto, informándolo.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import curriculum_manifest as cm  # noqa: E402

ROOT = cm.ROOT
UPPER = re.compile(r"\bSE-(\d{3})\b")
LOWER = re.compile(r"\bse-(\d{3})-")
INCLUDE_DIRS = ("content/", "casos/", "anexos/", "glosario/curado/", "labs/", "matrices/", "assessments/", "templates/")
INCLUDE_FILES = {"scripts/build_phase3.py", "scripts/figures_case_quibi.py"}
INCLUDE_GLOBS = ("scripts/figures_part", "scripts/experiments_part", "scripts/lab_part")
TEXT = {".md", ".py", ".json", ".txt", ".csv", ".yml", ".yaml", ".html", ".svg"}


def tracked() -> list[str]:
    raw = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True).stdout
    return [p for p in raw.decode("utf-8").split("\0") if p]


def in_scope(rel: str) -> bool:
    if Path(rel).suffix.lower() not in TEXT:
        return False
    return rel in INCLUDE_FILES or rel.startswith(INCLUDE_DIRS) or any(rel.startswith(g) for g in INCLUDE_GLOBS)


def mapping() -> dict[str, str]:
    out = {}
    for c in cm.classes():
        for a in c["legacy_ids"]:
            if a["numbering"] == "v3":
                out[a["id"][3:]] = c["id"]
    return out


def rewrite(text: str, m: dict[str, str], unknown: Counter) -> tuple[str, int]:
    n = 0

    def up(match: re.Match) -> str:
        nonlocal n
        new = m.get(match.group(1))
        if new is None:
            unknown[match.group(0)] += 1
            return match.group(0)
        n += 1
        return new

    def low(match: re.Match) -> str:
        nonlocal n
        new = m.get(match.group(1))
        if new is None:
            unknown[match.group(0)] += 1
            return match.group(0)
        n += 1
        return new.lower() + "-"

    return LOWER.sub(low, UPPER.sub(up, text)), n


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    m = mapping()
    unknown: Counter = Counter()
    renames: list[tuple[Path, Path]] = []
    for c in cm.classes():
        old = c["legacy_ids"][0]["id"] if c["legacy_ids"][0]["numbering"] == "v3" else next(a["id"] for a in c["legacy_ids"] if a["numbering"] == "v3")
        base = ROOT / "content" / f"part-{c['block_id']}"
        src = base / f"{old}.md"
        if src.exists():
            renames.append((src, base / f"{c['id']}.md"))
        for fig in sorted((base / "figures").glob(f"{old.lower()}-*.svg")):
            renames.append((fig, fig.with_name(c["id"].lower() + fig.name[len(old):])))
    files = [r for r in tracked() if in_scope(r)]
    total = changed = 0
    plan = []
    for rel in files:
        p = ROOT / rel
        raw = p.read_bytes()
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            continue
        new, n = rewrite(text, m, unknown)
        if n:
            plan.append((p, raw, new))
            total += n
            changed += 1
    print(f"{'APLICA' if args.apply else 'SIMULA'}: {len(renames)} archivos a renombrar, {changed} fuentes a reescribir, {total} identificadores")
    if unknown:
        print("  identificadores fuera del manifiesto (se dejan intactos):", dict(unknown.most_common(10)))
    if not args.apply:
        return 0
    for p, raw, new in plan:  # primero se reescribe en el lugar y después se renombra
        p.write_bytes(new.encode("utf-8") if b"\r\n" not in raw else new.replace("\r\n", "\n").replace("\n", "\r\n").encode("utf-8"))
    for src, dst in renames:
        src.rename(dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
