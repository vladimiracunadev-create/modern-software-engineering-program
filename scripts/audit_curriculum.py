#!/usr/bin/env python3
"""Auditoría de solo lectura del currículo: inventario de clases, consumidores de IDs y orden pedagógico.

Fases 0 y 1 de la reestructuración curricular (ADR-009). No modifica ningún archivo del programa:
solo escribe los informes en ``docs/migracion-curricular/``. Con ``--check`` falla si los informes
publicados difieren de lo que produciría una ejecución nueva.

Qué mide, sin inventar:

* inventario por clase: título, parte, etapa, tipo, horas, rutas, figuras, experimento, fuentes de la
  parte, referencias salientes y entrantes a otras clases, roles y entradas de glosario que la citan;
* consumidores del identificador global ``SE-NNN``: cuántos archivos rastreados lo usan y qué scripts
  derivan la parte o la posición con aritmética (``12 * parte``), que es lo que impide crecer por bloque;
* orden pedagógico: dependencias declaradas hacia una parte o una clase posterior, duplicados de
  título y partes con proporción de talleres y proyectos distinta de la regla de 10 + 1 + 1.

Lo que NO decide: si una clase está bien ubicada. Los hallazgos son candidatos que una persona revisa.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_program_blueprint as bp  # noqa: E402
import program_state as ps  # noqa: E402

ROOT = ps.ROOT
OUT = ROOT / "docs" / "migracion-curricular"
CLASS_ID = re.compile(r"\bSE-(\d{3})\b")
PART_REF = re.compile(r"\bParte[s]? (\d{1,2})\b")
ARITHMETIC = re.compile(r"(?:12\s*\*\s*\w*(?:part|block|bloque)\w*|\w*(?:part|block|bloque)\w*\s*\*\s*12|"
                        r"//\s*12\b|%\s*12\b|class_part\(|part_first_class\(|part_last_class\(|class_ids\()")


def tracked_files() -> list[str]:
    raw = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True).stdout
    return [p for p in raw.decode("utf-8").split("\0") if p]


def section(text: str, heading: str) -> str:
    m = re.search(rf"^## {re.escape(heading)}\s*$(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m.group(1) if m else ""


def body_without_nav(text: str) -> str:
    return "\n".join(line for line in text.splitlines() if not line.startswith("[←") and not line.startswith("[→")
                     and "←" not in line[:3] and "→ SE-" not in line)


def class_kind(position: int, title: str) -> str:
    low = title.casefold()
    if low.startswith("taller"):
        return "taller"
    if low.startswith("proyecto"):
        return "proyecto"
    return "nuclear"


def current_path(part: str, cid: str) -> str | None:
    found = sorted((ROOT / "classes").glob(f"part-{part}-*/{cid.lower()}-*"))
    return found[0].relative_to(ROOT).as_posix() if found else None


def load_inventory() -> list[dict]:
    migration = json.loads((ROOT / "docs" / "ID-MIGRATION.json").read_text(encoding="utf-8"))["classes"]
    legacy = {c["new"]: c["old"] for c in migration}
    paths = {c["new"]: c["new_path"] for c in migration}
    stage_of = {p[0]: p[1] for p in bp.PARTS}
    title_of_part = {p[0]: p[2] for p in bp.PARTS}
    records: list[dict] = []
    for part in ps.developed_parts():
        pid = f"{part:02d}"
        pdir = ROOT / "content" / f"part-{pid}"
        meta = json.loads((pdir / "part.json").read_text(encoding="utf-8")) if (pdir / "part.json").exists() else {}
        n_sources = len(meta.get("sources", [])) + len(meta.get("extra_sources", []))
        has_experiment = any((ROOT / "scripts").glob(f"experiments_part{pid}*.py")) or any((ROOT / "scripts").glob(f"lab_part{pid}*.py"))
        for position, cid in enumerate(ps.class_ids(part), start=1):
            path = pdir / f"{cid}.md"
            text = path.read_text(encoding="utf-8")
            title = text.splitlines()[0].split("—", 1)[1].strip() if "—" in text.splitlines()[0] else text.splitlines()[0]
            body = body_without_nav(text)
            own = cid[3:]
            outgoing = sorted({m for m in CLASS_ID.findall(body) if m != own})
            prereq = section(text, "Prerrequisitos")
            intro = section(text, "Antes de empezar")
            figures = len(list((pdir / "figures").glob(f"{cid.lower()}-*.svg")))
            records.append({
                "legacy_id_v3": cid, "legacy_id_v2": legacy.get(cid), "title": title,
                "part": pid, "part_title": title_of_part[pid], "stage": stage_of[pid],
                "position_in_part": position, "kind": class_kind(position, title),
                "hours": 6 if class_kind(position, title) == "taller" else 8 if class_kind(position, title) == "proyecto" else 4,
                "source_path": f"content/part-{pid}/{cid}.md",
                "legacy_path": current_path(pid, cid) or paths.get(cid),
                "words": len(re.findall(r"\w+", text)), "figures": figures,
                "part_has_experiments": bool(has_experiment), "part_sources": n_sources,
                "outgoing": [f"SE-{m}" for m in outgoing],
                "prereq_class_refs": [f"SE-{m}" for m in sorted(set(CLASS_ID.findall(prereq)) - {own})],
                "prereq_part_refs": sorted({int(m) for m in PART_REF.findall(prereq + intro)}),
            })
    index = {r["legacy_id_v3"]: r for r in records}
    for r in records:
        r["incoming"] = []
    for r in records:
        for target in r["outgoing"]:
            if target in index:
                index[target]["incoming"].append(r["legacy_id_v3"])
    return records


def consumers() -> dict:
    by_dir: dict[str, Counter] = defaultdict(Counter)
    arithmetic: list[str] = []
    regex_files: list[str] = []
    for rel in tracked_files():
        p = ROOT / rel
        if p.suffix.lower() not in {".md", ".json", ".py", ".js", ".html", ".yml", ".yaml", ".csv", ".txt", ".svg", ".toml"}:
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        hits = len(CLASS_ID.findall(text))
        if hits:
            top = rel.split("/", 1)[0] if "/" in rel else "(raíz)"
            by_dir[top][p.suffix.lower()] += hits
        if p.suffix == ".py" and not rel.startswith("scripts/figures_") and not rel.startswith("scripts/experiments_"):
            if ARITHMETIC.search(text):
                arithmetic.append(rel)
            if re.search(r"SE-\\d\{3\}|SE-\(\\d\{3\}\)|SE-\[0-9\]\{3\}", text):
                regex_files.append(rel)
    return {
        "reference_counts_by_top_dir": {k: dict(sorted(v.items())) for k, v in sorted(by_dir.items())},
        "files_with_global_id_arithmetic": sorted(arithmetic),
        "files_with_SE_NNN_regex": sorted(regex_files),
    }


def audit(records: list[dict]) -> dict:
    index = {r["legacy_id_v3"]: r for r in records}
    forward_class, forward_part = [], []
    for r in records:
        for t in r["prereq_class_refs"]:
            if t in index and int(t[3:]) > int(r["legacy_id_v3"][3:]):
                forward_class.append({"class": r["legacy_id_v3"], "depends_on": t, "where": "prerrequisitos"})
        for n in r["prereq_part_refs"]:
            if n > int(r["part"]):
                forward_part.append({"class": r["legacy_id_v3"], "part_ref": n, "where": "prerrequisitos"})
    titles = defaultdict(list)
    for r in records:
        titles[re.sub(r"\W+", " ", r["title"].casefold()).strip()].append(r["legacy_id_v3"])
    duplicated = {k: v for k, v in titles.items() if len(v) > 1}
    shape = defaultdict(Counter)
    for r in records:
        shape[r["part"]][r["kind"]] += 1
    odd_shape = {p: dict(c) for p, c in sorted(shape.items()) if dict(c) != {"nuclear": 10, "taller": 1, "proyecto": 1}}
    no_incoming = [r["legacy_id_v3"] for r in records if not r["incoming"] and r["kind"] != "proyecto"]
    sparse = {r["part"] for r in records if r["figures"] < 3}
    return {
        "forward_class_dependencies": forward_class,
        "forward_part_dependencies": forward_part,
        "duplicated_titles": duplicated,
        "parts_not_10_1_1": odd_shape,
        "parts_with_class_under_3_figures": sorted(sparse),
        "classes_never_referenced_by_other_classes": len(no_incoming),
    }


def render_report(records: list[dict], cons: dict, aud: dict) -> str:
    kinds = Counter(r["kind"] for r in records)
    stages = Counter(r["stage"] for r in records)
    hours = sum(r["hours"] for r in records)
    lines = [
        "# Informe de auditoría curricular (fases 0 y 1)", "",
        "Generado por `scripts/audit_curriculum.py` (solo lectura). Los hallazgos son candidatos para revisión humana;",
        "ninguno reubica una clase por sí solo.", "",
        "## 1. Estado medido", "",
        f"- Clases desarrolladas: **{len(records)}** en **{len({r['part'] for r in records})}** partes y **{len(stages)}** etapas.",
        f"- Tipos: {kinds['nuclear']} nucleares, {kinds['taller']} talleres, {kinds['proyecto']} proyectos; {hours} horas estimadas.",
        f"- Clases por etapa: " + ", ".join(f"{k}: {v}" for k, v in sorted(stages.items())) + ".",
        f"- Planificadas sin contenido: partes {', '.join(f'{n:02d}' for n in ps.planned_parts()) or 'ninguna'}.", "",
        "## 2. Quién consume el identificador global `SE-NNN`", "",
        "Referencias por carpeta superior y tipo de archivo (cada número es una ocurrencia de `SE-NNN`):", "",
        "| Carpeta | Ocurrencias | Tipos |", "|---|---:|---|",
    ]
    for top, c in cons["reference_counts_by_top_dir"].items():
        lines.append(f"| `{top}` | {sum(c.values()):,} | " + ", ".join(f"{k} {v:,}" for k, v in c.items()) + " |")
    lines += ["", f"Scripts que derivan parte o posición con aritmética sobre el total fijo ({len(cons['files_with_global_id_arithmetic'])}):", ""]
    lines += [f"- `{p}`" for p in cons["files_with_global_id_arithmetic"]] or ["- ninguno"]
    lines += ["", f"Archivos con una expresión regular que solo reconoce `SE-NNN` ({len(cons['files_with_SE_NNN_regex'])}):", ""]
    lines += [f"- `{p}`" for p in cons["files_with_SE_NNN_regex"]] or ["- ninguno"]
    lines += ["", "## 3. Orden pedagógico", "",
              f"- Dependencias de clase declaradas en prerrequisitos hacia una clase **posterior**: {len(aud['forward_class_dependencies'])}.",
              f"- Dependencias declaradas hacia una **parte posterior**: {len(aud['forward_part_dependencies'])}.",
              f"- Títulos duplicados: {len(aud['duplicated_titles'])}.",
              f"- Partes que no siguen la forma 10 nucleares + 1 taller + 1 proyecto: {len(aud['parts_not_10_1_1'])}.",
              f"- Clases que ninguna otra clase cita: {aud['classes_never_referenced_by_other_classes']} (excluye proyectos); no es un defecto por sí solo.", ""]
    if aud["forward_class_dependencies"]:
        by_part = Counter(f"{(int(d['class'][3:]) - 1) // 12:02d}" for d in aud["forward_class_dependencies"])
        lines += ["### Concentración por parte (dependencias hacia clases posteriores)", "", "| Parte | Dependencias |", "|---|---:|"]
        lines += [f"| {k} | {v} |" for k, v in sorted(by_part.items())] + [""]
        lines += ["### Dependencias hacia clases posteriores", "", "| Clase | Depende de | Dónde |", "|---|---|---|"]
        lines += [f"| {d['class']} | {d['depends_on']} | {d['where']} |" for d in aud["forward_class_dependencies"]]
        lines.append("")
    if aud["forward_part_dependencies"]:
        lines += ["### Dependencias hacia partes posteriores", "", "| Clase | Parte citada | Dónde |", "|---|---:|---|"]
        lines += [f"| {d['class']} | {d['part_ref']:02d} | {d['where']} |" for d in aud["forward_part_dependencies"]]
        lines.append("")
    if aud["duplicated_titles"]:
        lines += ["### Títulos duplicados", ""] + [f"- «{k}»: {', '.join(v)}" for k, v in aud["duplicated_titles"].items()] + [""]
    lines += ["## 4. Límites de esta auditoría", "",
              "- Detecta dependencias que la clase **declara** en «Prerrequisitos» y «Antes de empezar»; una dependencia implícita no aparece.",
              "- No juzga la progresión de dificultad ni la duplicación de contenido entre clases con títulos distintos: eso exige lectura.",
              "- Una cita de parte posterior puede ser un adelanto legítimo («se verá en la Parte N»); cada fila se revisa antes de mover nada.", ""]
    return "\n".join(lines)


def to_csv(records: list[dict]) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["legacy_id_v3", "legacy_id_v2", "title", "stage", "part", "position_in_part", "kind", "hours", "figures", "words", "outgoing", "incoming"])
    for r in records:
        w.writerow([r["legacy_id_v3"], r["legacy_id_v2"], r["title"], r["stage"], r["part"], r["position_in_part"], r["kind"], r["hours"],
                    r["figures"], r["words"], len(r["outgoing"]), len(r["incoming"])])
    return buf.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    records = load_inventory()
    cons = consumers()
    aud = audit(records)
    outputs = {
        OUT / "INVENTARIO-CLASES.json": json.dumps({"schema_version": 1, "classes": records}, ensure_ascii=False, indent=1) + "\n",
        OUT / "INVENTARIO-CLASES.csv": to_csv(records),
        OUT / "AUDITORIA-PEDAGOGICA.json": json.dumps({"schema_version": 1, "consumers": cons, "audit": aud}, ensure_ascii=False, indent=1) + "\n",
        OUT / "INFORME-AUDITORIA-CURRICULAR.md": render_report(records, cons, aud),
    }
    stale = []
    for path, content in outputs.items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8").replace("\r\n", "\n") != content:
                stale.append(path.name)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
    if stale:
        print("AUDIT_STALE:", ", ".join(stale))
        return 1
    print(f"AUDIT_{'CHECK_' if args.check else ''}OK: {len(records)} classes, {len(aud['forward_class_dependencies'])} forward class deps, "
          f"{len(aud['forward_part_dependencies'])} forward part deps")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
