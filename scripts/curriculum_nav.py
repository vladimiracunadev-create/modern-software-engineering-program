"""Vecinos de navegación por bloque (ADR-009): la clase anterior y siguiente se buscan **dentro del bloque**.

En los extremos del bloque el vecino es el bloque contiguo en el orden de presentación (un «seudo-vecino» con ``is_block``),
de modo que ninguna clase queda sin salida ni obliga a recorrer un orden global. El primer bloque no tiene anterior y el
último no tiene siguiente.
"""
from __future__ import annotations

import curriculum_manifest as cm


def block_stub(block: dict) -> dict:
    return {"id": f"Parte {block['id']}", "title": block["title"], "path": block["path"], "href": f"../parts/{block['id']}.html",
            "is_block": True, "block_id": block["id"]}


def lesson_href(lesson: dict) -> str:
    return lesson.get("href") or f"{lesson['id']}.html"


def neighbor_map(parts: list[dict]) -> dict[str, tuple[dict | None, dict | None]]:
    """``parts`` es la lista de bloques de la planificación (cada uno con sus ``lessons``)."""
    by_id = {p["id"]: p for p in parts}
    out: dict[str, tuple[dict | None, dict | None]] = {}
    for part in parts:
        lessons = part["lessons"]
        before, after = cm.block_neighbors(part["id"])
        for i, lesson in enumerate(lessons):
            prev = lessons[i - 1] if i else (block_stub(before) if before and before["id"] in by_id else None)
            nxt = lessons[i + 1] if i + 1 < len(lessons) else (block_stub(after) if after and after["id"] in by_id else None)
            out[lesson["id"]] = (prev, nxt)
    return out


def ordinal(code: str) -> int:
    """Posición (desde 0) de la clase al recorrer los bloques por identificador; sirve para rotar listas, nunca como identidad."""
    return [c["id"] for b in cm.blocks(presentation_order=False) for c in cm.block_classes(b["id"])].index(code)
