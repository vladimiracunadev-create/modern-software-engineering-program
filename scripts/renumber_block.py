#!/usr/bin/env python3
"""Deja los códigos de un bloque consecutivos y en el orden pedagógico (ADR-009, «Modelo de ordenamiento»).

El código visible ``SE-Pnn-Cnnn`` es el número de la clase dentro del bloque: tras insertar clases, cada código es igual a su
``position``. El ``uid`` y los alias ``SE-nnn`` no cambian. Sin ``--apply`` solo muestra el mapa y cuenta los cambios.

Con ``--apply``:

1. actualiza en el manifiesto ``id``, ``local_number`` y ``canonical_path`` de las clases cuyo código cambia;
2. renombra ``content/part-NN/<código>.md`` y las figuras ``se-pnn-cnnn-*.svg`` (en ``content/`` y en ``site/assets/figures``);
3. reescribe cada código viejo, completo y en dos fases (nunca en cadena), en los textos escritos a mano: ``content/``,
   ``glosario/curado``, ``glosario/datos``, ``scripts/figures_part*``/``experiments_part*``/``lab_part*``, ``tests/``, ``docs/``
   (salvo ``docs/adr`` y ``docs/migracion-curricular``), ``README.md``, ``ROADMAP.md`` y ``CHANGELOG.md``;
4. borra las carpetas generadas ``classes/part-NN-*/se-pnn-c*`` de las clases afectadas, que se regeneran.

Después hay que regenerar (``build_figures``, ``build_program_blueprint``, ``build_phase2``…). No toca lo generado ni los
documentos históricos: una cita escrita en prosa abreviada (``C013``) hay que revisarla a mano.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "curriculum" / "manifest.json"
INCLUDE = ("content/", "glosario/curado/", "glosario/datos/", "tests/", "docs/", "scripts/figures_part", "scripts/experiments_part",
           "scripts/lab_part")
INCLUDE_FILES = {"README.md", "ROADMAP.md", "CHANGELOG.md"}
EXCLUDE = ("docs/adr/", "docs/migracion-curricular/")
TEXT = {".md", ".py", ".json", ".txt", ".csv", ".yml", ".yaml"}


def files() -> list[Path]:
    tracked = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=ROOT, capture_output=True, check=True).stdout
    out = []
    for rel in tracked.decode("utf-8").split("\0"):
        if not rel or rel.startswith(EXCLUDE) or Path(rel).suffix not in TEXT:
            continue
        if rel in INCLUDE_FILES or rel.startswith(INCLUDE):
            out.append(ROOT / rel)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--block", required=True)
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    blk = args.block.zfill(2)
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    block = next(b for b in data["blocks"] if b["id"] == blk)
    ordered = sorted(block["classes"], key=lambda c: c["position"])
    mapa = {}
    for c in ordered:
        nuevo = f"SE-P{blk}-C{c['position']:03d}"
        if c["id"] != nuevo:
            mapa[c["id"]] = nuevo
    if len({c["position"] for c in ordered}) != len(ordered) or sorted(c["position"] for c in ordered) != list(range(1, len(ordered) + 1)):
        raise SystemExit("las posiciones del bloque no son consecutivas")
    for viejo, nuevo in mapa.items():
        print(f"{viejo} -> {nuevo}")
    if not mapa:
        print("RENUMBER_NOTHING_TO_DO")
        return 0
    if not args.apply:
        print(f"RENUMBER_DRY_RUN: {len(mapa)} códigos cambiarían en el bloque {blk}")
        return 0
    por_clase = {c["id"]: c for c in ordered}
    # 1. archivos: dos fases con nombre temporal
    carpetas = [ROOT / "content" / f"part-{blk}", ROOT / "content" / f"part-{blk}" / "figures", ROOT / "site" / "assets" / "figures"]
    movimientos = []
    for viejo, nuevo in mapa.items():
        movimientos.append((ROOT / "content" / f"part-{blk}" / f"{viejo}.md", ROOT / "content" / f"part-{blk}" / f"{nuevo}.md"))
        for carpeta in carpetas[1:]:
            for f in sorted(carpeta.glob(f"{viejo.lower()}-*.svg")):
                movimientos.append((f, f.with_name(f.name.replace(viejo.lower(), nuevo.lower(), 1))))
    temporales = []
    for i, (origen, destino) in enumerate(movimientos):
        if origen.exists():
            tmp = origen.with_name(f"__renumber_{i}__{origen.name}")
            origen.rename(tmp)
            temporales.append((tmp, destino))
    for tmp, destino in temporales:
        tmp.rename(destino)
    # 2. texto: dos fases con marcadores
    upper = re.compile(rf"\bSE-P{blk}-C(\d{{3}})\b")
    lower = re.compile(rf"\bse-p{blk}-c(\d{{3}})\b")
    cambios = 0
    for f in files():
        try:
            t = f.read_text(encoding="utf-8")
        except (UnicodeDecodeError, FileNotFoundError):
            continue
        u = upper.sub(lambda m: f"@@RB{m.group(1)}@@" if f"SE-P{blk}-C{m.group(1)}" in mapa else m.group(0), t)
        u = lower.sub(lambda m: f"@@rb{m.group(1)}@@" if f"SE-P{blk}-C{m.group(1)}" in mapa else m.group(0), u)
        if u == t:
            continue
        u = re.sub(r"@@RB(\d{3})@@", lambda m: mapa[f"SE-P{blk}-C{m.group(1)}"], u)
        u = re.sub(r"@@rb(\d{3})@@", lambda m: mapa[f"SE-P{blk}-C{m.group(1)}"].lower(), u)
        f.write_text(u, encoding="utf-8", newline="\n")
        cambios += 1
    # 3. manifiesto
    for viejo, nuevo in mapa.items():
        c = por_clase[viejo]
        c["canonical_path"] = c["canonical_path"].replace(viejo.lower(), nuevo.lower())
        c["id"] = nuevo
        c["local_number"] = c["position"]
    MANIFEST.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    # 4. carpetas generadas que quedan obsoletas
    borradas = 0
    for carpeta in (ROOT / "classes").glob(f"part-{blk}-*/se-p{blk}-c*"):
        if carpeta.is_dir():
            shutil.rmtree(carpeta)
            borradas += 1
    print(f"RENUMBER_APPLIED: {len(mapa)} códigos, {len(movimientos)} archivos renombrados, {cambios} textos reescritos, {borradas} carpetas generadas borradas")
    return 0


if __name__ == "__main__":
    sys.exit(main())
