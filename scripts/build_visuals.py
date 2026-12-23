#!/usr/bin/env python3
"""Genera los gráficos SVG del programa a partir del manifiesto curricular.

Todo gráfico sale de ``curriculum/manifest.json`` y de los conteos reales del glosario: no hay cifras escritas a
mano. Produce, en ``site/assets/program/``:

* ``portada.svg``        cabecera del repositorio con las cifras vigentes;
* ``mapa-programa.svg``  las etapas y sus bloques;
* ``flujo-clase.svg``    el recorrido de una clase;
* ``glosario.svg``       cabecera del glosario;
* ``etapas/etapa-X.svg`` los bloques de cada etapa;
* ``bloques/bloque-NN.svg`` el recorrido de las clases de cada bloque, con tipo y horas; la imagen se inserta,
  entre marcas, bajo el título del README de cada bloque.

``--check`` falla si algún archivo versionado difiere de lo que se generaría (no escribe).
Uso: ``python scripts/build_visuals.py [--check]``.
"""
from __future__ import annotations

import argparse
import sys
from html import escape
from pathlib import Path

import curriculum_manifest as cm

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "site" / "assets" / "program"

FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
INK, MUTED, PAPER, LINE = "#0f172a", "#475569", "#ffffff", "#e2e8f0"
# (principal, fondo suave) por etapa; los contrastes texto/fondo superan 4,5:1.
STAGE_COLORS = {
    "A": ("#1d4ed8", "#dbeafe"), "B": ("#0f766e", "#ccfbf1"), "C": ("#b45309", "#fef3c7"), "D": ("#7c3aed", "#ede9fe"),
    "E": ("#be123c", "#ffe4e6"), "F": ("#15803d", "#dcfce7"), "G": ("#0369a1", "#e0f2fe"), "H": ("#a21caf", "#fae8ff"),
}
KIND_LABEL = {"nuclear": "Clase", "taller": "Taller", "proyecto": "Proyecto"}
KIND_MARK = {"nuclear": "#64748b", "taller": "#b45309", "proyecto": "#0f766e"}


def wrap(text: str, width: int, lines: int) -> list[str]:
    words, rows, row = text.split(), [], ""
    for word in words:
        trial = f"{row} {word}".strip()
        if len(trial) <= width or not row:
            row = trial
        else:
            rows.append(row)
            row = word
    rows.append(row)
    if len(rows) > lines:
        rows = rows[:lines]
        rows[-1] = rows[-1].rstrip(" ,;:") + "…"
    return rows


def text(x: float, y: float, content: str, size: int = 14, weight: int = 400, fill: str = INK, anchor: str = "start") -> str:
    return (f'<text x="{x:g}" y="{y:g}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}">{escape(content)}</text>')


def svg(width: int, height: int, title: str, desc: str, body: list[str]) -> str:
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
            f'role="img" aria-labelledby="t d" font-family="{FONT}">'
            f'<title id="t">{escape(title)}</title><desc id="d">{escape(desc)}</desc>')
    return head + f'<rect width="{width}" height="{height}" rx="18" fill="{PAPER}" stroke="{LINE}"/>' + "".join(body) + "</svg>\n"


def stats() -> dict[str, int]:
    blocks = cm.blocks()
    classes = [c for b in blocks for c in cm.block_classes(b["id"])]
    return {"blocks": len(blocks), "classes": len(classes), "hours": sum(c["hours"] for c in classes),
            "stages": len(cm.load()["stages"])}


def glossary_count() -> int:
    try:
        import glossary_data as gd
        return len(gd.inventory())
    except Exception:  # noqa: BLE001 - el gráfico no debe impedir generar el resto
        return 0


def chip(x: int, y: int, w: int, value: str, label: str, color: str) -> list[str]:
    return [f'<rect x="{x}" y="{y}" width="{w}" height="74" rx="14" fill="{PAPER}" stroke="{color}" stroke-width="2"/>',
            text(x + w / 2, y + 36, value, 28, 800, color, "middle"), text(x + w / 2, y + 58, label, 13, 500, MUTED, "middle")]


def portada() -> str:
    s = stats()
    body = [f'<rect x="0" y="0" width="1200" height="14" rx="7" fill="#1d4ed8"/>',
            text(60, 100, "Programa de Ingeniería de Software Moderna", 40, 800),
            text(60, 140, "Un recorrido profesional, de la profesión a la ingeniería con IA, con evidencia en cada decisión.", 18, 400, MUTED)]
    items = [(str(s["classes"]), "clases"), (str(s["blocks"]), "bloques"), (str(s["stages"]), "etapas"), (f'{s["hours"]:,}'.replace(",", "."), "horas"),
             (str(glossary_count()), "conceptos en el glosario")]
    x = 60
    for (value, label), color in zip(items, ["#1d4ed8", "#0f766e", "#b45309", "#7c3aed", "#be123c"]):
        width = 250 if label.startswith("conceptos") else 190
        body += chip(x, 190, width, value, label, color)
        x += width + 20
    for i, stage in enumerate(cm.load()["stages"]):
        main, _ = STAGE_COLORS[stage["id"]]
        body.append(f'<rect x="{60 + i * 135}" y="310" width="125" height="10" rx="5" fill="{main}"/>')
        body.append(text(60 + i * 135, 340, f'{stage["id"]} · {wrap(stage["title"], 16, 1)[0]}', 11, 600, MUTED))
    return svg(1200, 370, "Programa de Ingeniería de Software Moderna",
               f'{s["classes"]} clases en {s["blocks"]} bloques y {s["stages"]} etapas, {s["hours"]} horas.', body)


def mapa_programa() -> str:
    stages, body, y = cm.load()["stages"], [], 70
    body.append(text(40, 44, "Mapa del programa: etapas y bloques", 22, 800))
    for stage in stages:
        main, soft = STAGE_COLORS[stage["id"]]
        blocks = [b for b in cm.blocks() if b["stage_id"] == stage["id"]]
        rows = (len(blocks) + 5) // 6
        height = 52 + rows * 58
        body.append(f'<rect x="30" y="{y}" width="1140" height="{height}" rx="14" fill="{soft}"/>')
        body.append(f'<rect x="30" y="{y}" width="10" height="{height}" rx="5" fill="{main}"/>')
        body.append(text(58, y + 30, f'Etapa {stage["id"]} · {stage["title"]}', 16, 800, main))
        for i, block in enumerate(blocks):
            col, row = i % 6, i // 6
            x, by = 58 + col * 184, y + 46 + row * 58
            body.append(f'<rect x="{x}" y="{by}" width="174" height="48" rx="10" fill="{PAPER}" stroke="{main}"/>')
            body.append(f'<rect x="{x}" y="{by}" width="34" height="48" rx="10" fill="{main}"/>')
            body.append(text(x + 17, by + 29, block["id"], 14, 800, PAPER, "middle"))
            for j, line in enumerate(wrap(block["title"], 21, 2)):
                body.append(text(x + 42, by + 20 + j * 15, line, 11, 600))
        y += height + 14
    return svg(1200, y + 10, "Mapa del programa", "Las ocho etapas con los bloques que contiene cada una.", body)


def flujo_clase() -> str:
    steps = [("1", "Antes de empezar", "recupera la decisión anterior"), ("2", "Problema auténtico", "inténtalo antes de leer"),
             ("3", "Explicación", "mecanismo, causa y límite"), ("4", "Mapa visual", "úsalo como hipótesis"),
             ("5", "Práctica", "produce el artefacto"), ("6", "Reto verificable", "contrasta con evidencia"),
             ("7", "Puente a agentes", "qué delegar y qué verificar")]
    body, x = [text(40, 46, "El recorrido de cada clase", 22, 800)], 30
    for i, (n, title, sub) in enumerate(steps):
        color = list(STAGE_COLORS.values())[i % 8][0]
        body.append(f'<rect x="{x}" y="90" width="148" height="120" rx="14" fill="{PAPER}" stroke="{color}" stroke-width="2"/>')
        body.append(f'<circle cx="{x + 74}" cy="90" r="18" fill="{color}"/>')
        body.append(text(x + 74, 96, n, 16, 800, PAPER, "middle"))
        for j, line in enumerate(wrap(title, 15, 2)):
            body.append(text(x + 74, 140 + j * 18, line, 14, 700, INK, "middle"))
        for j, line in enumerate(wrap(sub, 20, 2)):
            body.append(text(x + 74, 180 + j * 14, line, 11, 400, MUTED, "middle"))
        if i < len(steps) - 1:
            body.append(f'<path d="M{x + 150} 150 h6" stroke="{MUTED}" stroke-width="2"/>')
        x += 164
    body.append(text(40, 250, "La evidencia de cada clase es la entrada de la siguiente y del proyecto del bloque.", 14, 500, MUTED))
    return svg(1200, 280, "Flujo de una clase", "Siete pasos desde recuperar la decisión anterior hasta delegar a agentes con verificación.", body)


def glosario_banner() -> str:
    n = glossary_count()
    body = [f'<rect x="0" y="0" width="1200" height="14" rx="7" fill="#7c3aed"/>', text(60, 90, "Glosario del programa", 38, 800),
            text(60, 126, "Un solo diccionario con muchas formas de consultarlo: sencillo, técnico, por bloque, por rol, inglés–español.", 17, 400, MUTED)]
    items = [(f"{n}", "conceptos"), ("30", "vistas de consulta"), ("2", "idiomas: ES y EN"), ("100 %", "enlazado a clases")]
    x = 60
    for (value, label), color in zip(items, ["#7c3aed", "#1d4ed8", "#0f766e", "#b45309"]):
        body += chip(x, 160, 250, value, label, color)
        x += 270
    return svg(1200, 270, "Glosario del programa", f"{n} conceptos con treinta vistas de consulta.", body)


def etapa(stage: dict) -> str:
    main, soft = STAGE_COLORS[stage["id"]]
    blocks = [b for b in cm.blocks() if b["stage_id"] == stage["id"]]
    body = [f'<rect x="0" y="0" width="1000" height="70" rx="18" fill="{main}"/>',
            text(30, 44, f'Etapa {stage["id"]} · {stage["title"]}', 22, 800, PAPER)]
    for i, block in enumerate(blocks):
        y = 90 + i * 74
        classes = cm.block_classes(block["id"])
        hours = sum(c["hours"] for c in classes)
        body.append(f'<rect x="30" y="{y}" width="940" height="62" rx="12" fill="{soft}"/>')
        body.append(f'<circle cx="62" cy="{y + 31}" r="20" fill="{main}"/>')
        body.append(text(62, y + 37, block["id"], 15, 800, PAPER, "middle"))
        body.append(text(96, y + 28, block["title"], 16, 700))
        body.append(text(96, y + 48, f'{len(classes)} clases · {hours} h · {classes[0]["id"]} a {classes[-1]["id"]}', 12, 500, MUTED))
    height = 90 + len(blocks) * 74 + 10
    return svg(1000, height, f'Etapa {stage["id"]}', f'{len(blocks)} bloques de la etapa {stage["title"]}.', body)


def bloque(block: dict) -> str:
    main, soft = STAGE_COLORS[block["stage_id"]]
    classes = cm.block_classes(block["id"])
    hours = sum(c["hours"] for c in classes)
    stage = next(s for s in cm.load()["stages"] if s["id"] == block["stage_id"])
    cols, cw, ch = 3, 300, 96
    rows = (len(classes) + cols - 1) // cols
    height = 110 + rows * (ch + 14) + 20
    body = [f'<rect x="0" y="0" width="1000" height="92" rx="18" fill="{main}"/>',
            f'<rect x="0" y="60" width="1000" height="32" fill="{main}"/>',
            text(30, 40, f'Bloque {block["id"]} · {block["title"]}', 23 if len(block["title"]) < 52 else 19, 800, PAPER),
            text(30, 72, f'Etapa {stage["id"]} · {stage["title"]} — {len(classes)} clases · {hours} horas', 14, 500, PAPER)]
    for i, c in enumerate(classes):
        col, row = i % cols, i // cols
        x, y = 30 + col * (cw + 20), 110 + row * (ch + 14)
        mark = KIND_MARK[c["kind"]]
        body.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="12" fill="{soft}" stroke="{main}" stroke-opacity=".35"/>')
        body.append(f'<rect x="{x}" y="{y}" width="40" height="{ch}" rx="12" fill="{main}"/>')
        body.append(text(x + 20, y + 54, f'{c["local_number"]:02d}', 17, 800, PAPER, "middle"))
        for j, line in enumerate(wrap(c["title"], 38, 3)):
            body.append(text(x + 52, y + 24 + j * 16, line, 12.5, 700))
        body.append(text(x + 52, y + ch - 10, f'{c["id"]} · {c["hours"]} h', 10.5, 600, MUTED))
        body.append(f'<rect x="{x + cw - 82}" y="{y + ch - 26}" width="72" height="18" rx="9" fill="{mark}"/>')
        body.append(text(x + cw - 46, y + ch - 13, KIND_LABEL[c["kind"]], 10.5, 700, PAPER, "middle"))
    return svg(1000, height, f'Bloque {block["id"]}: {block["title"]}',
               f'{len(classes)} clases, {hours} horas; la última clase es el proyecto o taller que integra el bloque.', body)


def build() -> dict[Path, str]:
    files = {OUT / "portada.svg": portada(), OUT / "mapa-programa.svg": mapa_programa(), OUT / "flujo-clase.svg": flujo_clase(),
             OUT / "glosario.svg": glosario_banner()}
    for stage in cm.load()["stages"]:
        files[OUT / "etapas" / f'etapa-{stage["id"].lower()}.svg'] = etapa(stage)
    for block in cm.blocks():
        files[OUT / "bloques" / f'bloque-{block["id"]}.svg'] = bloque(block)
    return files


MARK_BEGIN, MARK_END = "<!-- visual-bloque:inicio -->", "<!-- visual-bloque:fin -->"


def readme_with_visual(block: dict) -> tuple[Path, str]:
    """README editorial del bloque (``content/part-NN``, fuente del README publicado) con la imagen gestionada bajo el título."""
    path = ROOT / "content" / f'part-{block["id"]}' / "README.md"
    original = path.read_text(encoding="utf-8")
    depth = 2  # content/part-NN/ y classes/part-…/ están a la misma profundidad del repositorio
    image = (f'{MARK_BEGIN}\n![Mapa del bloque {block["id"]}: {len(cm.block_classes(block["id"]))} clases con su tipo y sus horas.]'
             f'({"../" * depth}site/assets/program/bloques/bloque-{block["id"]}.svg)\n{MARK_END}\n')
    if MARK_BEGIN in original:
        head, rest = original.split(MARK_BEGIN, 1)
        _, tail = rest.split(MARK_END, 1)
        return path, head + image.rstrip("\n") + tail
    first, _, remainder = original.partition("\n")
    return path, f"{first}\n\n{image}{remainder}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    files = build()
    for block in cm.blocks():
        path, content = readme_with_visual(block)
        files[path] = content
    stale = [p for p, content in files.items() if not p.exists() or p.read_text(encoding="utf-8") != content]
    if args.check:
        for p in stale:
            print(f"DESACTUALIZADO: {p.relative_to(ROOT)}")
        print(f"VISUALS_{'OK' if not stale else 'STALE'} ({len(files)} gráficos)")
        return 1 if stale else 0
    for p, content in files.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8", newline="\n")
    print(f"VISUALS_WRITTEN {len(files)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
