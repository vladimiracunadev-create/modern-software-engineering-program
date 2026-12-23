#!/usr/bin/env python3
"""Comprueba que la migración de identificadores (fase 4) no perdió contenido.

Para cada archivo migrado compara el original en ``--base`` (por defecto ``HEAD``, el estado previo) con el nuevo: al
revertir los códigos ``SE-Pnn-Cnnn`` a ``SE-NNN`` el texto debe ser **idéntico byte a byte**. Así se demuestra que solo
cambiaron identificadores y que no se perdió ni una palabra, figura, código ni ejemplo.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import curriculum_manifest as cm  # noqa: E402
import migrate_class_ids as mi  # noqa: E402

ROOT = cm.ROOT


def reverse_map() -> dict[str, str]:
    return {c["id"]: next(a["id"] for a in c["legacy_ids"] if a["numbering"] == "v3") for c in cm.classes()}


def revert(text: str, rev: dict[str, str]) -> str:
    text = re.sub(r"\bSE-P\d{2,3}-C\d{3,}\b", lambda m: rev.get(m.group(0), m.group(0)), text)
    return re.sub(r"\bse-p(\d{2,3})-c(\d{3,})-", lambda m: rev.get(f"SE-P{m.group(1)}-C{m.group(2)}", m.group(0)).lower() + "-", text)


def git_show(base: str, rel: str) -> bytes | None:
    r = subprocess.run(["git", "show", f"{base}:{rel}"], cwd=ROOT, capture_output=True)
    return r.stdout if r.returncode == 0 else None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base", default="HEAD")
    args = parser.parse_args()
    rev = reverse_map()
    checked = bad = missing = 0
    problems: list[str] = []
    def compare(old_rel: str, new_rel: str) -> None:
        nonlocal checked, bad, missing
        old = git_show(args.base, old_rel)
        new_path = ROOT / new_rel
        if old is None:
            return
        if not new_path.exists():
            missing += 1
            problems.append(f"falta {new_rel}")
            return
        checked += 1
        back = revert(new_path.read_bytes().decode("utf-8"), rev).encode("utf-8")
        if back.replace(b"\r\n", b"\n") != old.replace(b"\r\n", b"\n"):
            bad += 1
            problems.append(f"difiere {new_rel}")
    for c in cm.classes():
        old_id = rev[c["id"]]
        base = f"content/part-{c['block_id']}"
        compare(f"{base}/{old_id}.md", f"{base}/{c['id']}.md")
        listing = subprocess.run(["git", "ls-tree", "-r", "--name-only", args.base, f"{base}/figures/"], cwd=ROOT, capture_output=True, text=True).stdout.split()
        for rel in listing:
            name = rel.rsplit("/", 1)[-1]
            if name.startswith(old_id.lower() + "-"):
                compare(rel, f"{base}/figures/{c['id'].lower()}{name[len(old_id):]}")
    other = 0
    for rel in mi.tracked():
        if mi.in_scope(rel) and not rel.startswith("content/part-") or (rel.startswith("content/part-") and "/figures/" not in rel and not re.search(r"/SE-", rel) and mi.in_scope(rel)):
            old = git_show(args.base, rel)
            if old is None or not (ROOT / rel).exists():
                continue
            other += 1
            back = revert((ROOT / rel).read_bytes().decode("utf-8"), rev).encode("utf-8")
            if back.replace(b"\r\n", b"\n") != old.replace(b"\r\n", b"\n"):
                bad += 1
                problems.append(f"difiere {rel}")
    print(f"MIGRATION_CONTENT_{'OK' if not (bad or missing) else 'FAIL'}: {checked} clases y figuras y {other} fuentes comparadas, {bad} diferencias, {missing} faltantes")
    for p in problems[:15]:
        print("  ", p)
    return 1 if (bad or missing) else 0


if __name__ == "__main__":
    raise SystemExit(main())
