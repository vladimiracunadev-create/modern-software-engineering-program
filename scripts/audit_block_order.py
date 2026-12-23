#!/usr/bin/env python3
"""Orden de presentación de los bloques frente a sus dependencias declaradas (fase 1 de ADR-009). Solo lectura.

Construye el grafo bloque -> bloque con los prerrequisitos que cada clase declara, descarta los adelantos revisados
a mano (``REVIEWED``) y busca, por movimientos de un bloque a la vez, el orden de presentación que minimiza las
dependencias hacia bloques posteriores. Decisión aprobada el 2026-12-23: se reordenan siete bloques. El orden se calcula con las dependencias de
peso 2 o más (una cita aislada no mueve un bloque; se resuelve como prerrequisito externo) y el bloque 37 se
ubica tras el 41. La pertenencia a etapa **no** cambia: el orden de presentación es independiente de la etapa.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit_curriculum as ac  # noqa: E402

OUT = ac.OUT
# Clases cuya cita a un bloque o clase posterior es un adelanto, no un prerrequisito (revisado leyendo la clase).
MIN_WEIGHT = 2  # una cita aislada no justifica mover un bloque
PINNED_AFTER = {"37": "41"}  # decisión: sistemas críticos se presenta tras observabilidad
REVIEWED = {
    "SE-012": "«la Parte 01 podrá aportar…»: anuncia lo que sigue, no lo exige",
    "SE-024": "«se convertirá en insumo de la Parte 02»: anuncia lo que sigue, no lo exige",
    "SE-416": "«se desarrolla en SE-417»: adelanto dentro del mismo bloque",
    "SE-505": "«SE-507 los somete a fallas»: adelanto dentro del mismo bloque",
}


def graph(records: list[dict]) -> Counter:
    by = {r["legacy_id_v3"]: r for r in records}
    w: Counter = Counter()
    for r in records:
        if r["legacy_id_v3"] in REVIEWED:
            continue
        a = r["part"]
        seen = set()
        for t in r["prereq_class_refs"]:
            if t in by and by[t]["part"] != a:
                w[(a, by[t]["part"])] += 1
                seen.add(by[t]["part"])
        for n in r["prereq_part_refs"]:
            b = f"{n:02d}"
            if b != a and b not in seen:
                w[(a, b)] += 1
    return w


def violations(order: list[str], w: Counter) -> int:
    pos = {p: i for i, p in enumerate(order)}
    return sum(n for (a, b), n in w.items() if pos[b] > pos[a])


def best_order(parts: list[str], w: Counter) -> list[str]:
    best, cost = parts[:], violations(parts, w)
    improved = True
    while improved:
        improved = False
        for p in list(best):
            rest = [x for x in best if x != p]
            c, i = min((violations(rest[:i] + [p] + rest[i:], w), i) for i in range(len(rest) + 1))
            if c < cost:
                best, cost, improved = rest[:i] + [p] + rest[i:], c, True
    return best


def movers(best: list[str], parts: list[str]) -> list[str]:
    """Bloques que saltaron de lugar: los que no están en la subsecuencia creciente más larga del orden original."""
    seq = [parts.index(p) for p in best]
    n = len(seq)
    length, prev = [1] * n, [-1] * n
    for i in range(n):
        for j in range(i):
            if seq[j] < seq[i] and length[j] + 1 > length[i]:
                length[i], prev[i] = length[j] + 1, j
    i = max(range(n), key=lambda k: length[k])
    keep = set()
    while i != -1:
        keep.add(best[i])
        i = prev[i]
    return [p for p in best if p not in keep]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    records = ac.load_inventory()
    w = graph(records)
    parts = sorted({r["part"] for r in records})
    strong = Counter({k: v for k, v in w.items() if v >= MIN_WEIGHT})
    best = best_order(parts, strong)
    for block, anchor in PINNED_AFTER.items():
        best.remove(block)
        best.insert(best.index(anchor) + 1, block)
    pos = {p: i for i, p in enumerate(best)}
    title = {r["part"]: r["part_title"] for r in records}
    stage = {r["part"]: r["stage"] for r in records}
    base_pos = {p: i for i, p in enumerate(parts)}
    left = sorted(((a, b, n) for (a, b), n in w.items() if pos[b] > pos[a]))
    moved = movers(best, parts)
    lines = ["# Revisión del orden de bloques", "",
             "Generado por `scripts/audit_block_order.py`. **Orden aprobado** (2026-12-23); aún no está aplicado en la navegación, que sigue el número de bloque hasta la fase 6.", "",
             f"- Dependencias declaradas entre bloques distintos: {sum(w.values())} en {len(w)} pares.",
             f"- Dependencias hacia un bloque posterior con el orden actual: **{violations(parts, w)}**; con el orden aprobado: **{violations(best, w)}**.",
             f"- Adelantos revisados y descartados ({len(REVIEWED)}): " + "; ".join(f"{k} ({v})" for k, v in REVIEWED.items()) + ".", "",
             "## Bloques con dependencias hacia bloques posteriores (orden actual)", "", "| Bloque | Etapa | Depende de (bloque: n.º de citas) |", "|---|---|---|"]
    fwd: dict[str, list[str]] = {}
    for (a, b), n in sorted(w.items()):
        if base_pos[b] > base_pos[a]:
            fwd.setdefault(a, []).append(f"{b}: {n}")
    for a, items in fwd.items():
        lines.append(f"| {a} · {title[a]} | {stage[a]} | " + ", ".join(items) + " |")
    lines += ["", "## Orden de presentación aprobado", "",
              "Cada bloque conserva su identidad (UID, ruta y contenido); solo cambia el lugar en que se presenta.", "",
              "| Posición | Bloque | Etapa | Antes |", "|---:|---|---|---:|"]
    lines.insert(len(lines) - 2, "En negrita, los bloques que cambian de lugar; el resto conserva su orden relativo.")
    lines.insert(len(lines) - 2, "")
    for i, p in enumerate(best, 1):
        mark = "**" if p in moved else ""
        lines.append(f"| {i} | {mark}{p} · {title[p]}{mark} | {stage[p]} | {base_pos[p] + 1} |")
    lines += ["", "## Dependencias que persisten con el orden aprobado", ""]
    lines += [f"- Bloque {a} cita al bloque {b} ({n} vez/veces): se resuelve en la clase como prerrequisito externo o lectura previa explícita." for a, b, n in left] or ["- ninguna"]
    lines += ["", "## Etapas", "",
              "La etapa de cada bloque no cambia. Un bloque movido se presenta en otro punto del recorrido pero sigue listado en su etapa (por ejemplo Runtimes sigue en la etapa D y se lee tras la cadena de suministro). Las páginas de etapa listan sus bloques; el «siguiente bloque» sigue el orden de presentación.", "",
              "## Límites", "",
              "- Solo cuenta lo que las clases declaran en «Prerrequisitos» y «Antes de empezar»; una dependencia implícita no entra.",
              "- Minimiza dependencias por búsqueda local, no por criterio pedagógico: un orden con menos violaciones puede ser peor para quien aprende (carga, motivación, etapa).",
              "- Ningún cambio se aplica sin una decisión explícita y sin trazabilidad en el mapa de migración.", ""]
    report = "\n".join(lines)
    data = json.dumps({"schema_version": 1, "status": "aprobado", "current": parts, "approved": best, "min_weight": MIN_WEIGHT, "pinned_after": PINNED_AFTER, "moved": moved,
                       "violations_current": violations(parts, w), "violations_approved": violations(best, w),
                       "reviewed_forward_mentions": REVIEWED, "remaining": [{"from": a, "to": b, "count": n} for a, b, n in left]},
                      ensure_ascii=False, indent=1) + "\n"
    outs = {OUT / "ORDEN-BLOQUES.md": report, OUT / "ORDEN-BLOQUES.json": data}
    stale = []
    for p, t in outs.items():
        if args.check:
            if not p.exists() or p.read_text(encoding="utf-8").replace("\r\n", "\n") != t:
                stale.append(p.name)
        else:
            p.write_text(t, encoding="utf-8", newline="\n")
    if stale:
        print("BLOCK_ORDER_STALE:", ", ".join(stale))
        return 1
    print(f"BLOCK_ORDER_OK: {violations(parts, w)} -> {violations(best, w)} dependencias hacia atrás, {len(moved)} bloques cambian de lugar ({', '.join(moved)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
