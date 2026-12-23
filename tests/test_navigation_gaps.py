"""La navegación anterior/siguiente de cada clase sigue el bloque (ADR-009).

Dentro de un bloque, la clase anterior y la siguiente son las de su propio bloque. En los extremos
del bloque el vecino es el bloque contiguo en el orden de presentación (no una clase de otro
bloque), de modo que reordenar bloques no obliga a tocar ninguna clase. El primer bloque no tiene
anterior y el último no tiene siguiente.
"""

from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import curriculum_manifest as cm  # noqa: E402
import program_state as ps  # noqa: E402

CODE_RE = re.compile(r"(?i:SE)-P\d{2,3}-C\d{3,}")


def expected_neighbours() -> list[tuple[dict, dict | None, dict | None]]:
    """(clase, anterior, siguiente) con ``is_block`` en los vecinos que son bloques."""
    out = []
    ordered = cm.blocks(presentation_order=True)
    for index, block in enumerate(ordered):
        classes = cm.block_classes(block["id"])
        before = ordered[index - 1] if index else None
        after = ordered[index + 1] if index + 1 < len(ordered) else None
        for i, item in enumerate(classes):
            prev = classes[i - 1] if i else ({"block": before["id"]} if before else None)
            nxt = classes[i + 1] if i + 1 < len(classes) else ({"block": after["id"]} if after else None)
            out.append((item, prev, nxt))
    return out


def class_dir(item: dict) -> Path:
    return ROOT / item["canonical_path"]


class BlockNavigationTests(unittest.TestCase):
    def test_every_class_has_its_expected_neighbours_in_readme_and_portal(self) -> None:
        checked = 0
        for item, prev, nxt in expected_neighbours():
            code = item["id"]
            readme = (class_dir(item) / "README.md").read_text(encoding="utf-8")
            page = (ROOT / "site" / "classes" / f"{code}.html").read_text(encoding="utf-8")
            nav = readme.split("\n", 3)[2]
            if prev is None:
                self.assertIn("← Inicio del programa", nav, code)
                self.assertIn("<span>Inicio</span>", page, code)
            elif "block" in prev:
                self.assertIn(f"[← Parte {prev['block']} ", nav, code)
                self.assertIn(f'href="../parts/{prev["block"]}.html">← Parte {prev["block"]}</a>', page, code)
            else:
                self.assertIn(f"/{prev['id'].lower()}-", nav, code)
                self.assertIn(f'href="{prev["id"]}.html">← {prev["id"]}</a>', page, code)
            if nxt is None:
                self.assertTrue(nav.rstrip().endswith("Fin del programa →") or "Fin del programa →" in nav, code)
                self.assertIn("<span>Fin</span>", page, code)
            elif "block" in nxt:
                self.assertIn(f"[Parte {nxt['block']} ", nav, code)
                self.assertIn(f'href="../parts/{nxt["block"]}.html">Parte {nxt["block"]} →</a>', page, code)
            else:
                self.assertIn(f"/{nxt['id'].lower()}-", nav, code)
                self.assertIn(f'href="{nxt["id"]}.html">{nxt["id"]} →</a>', page, code)
            checked += 1
        self.assertEqual(checked, ps.developed_class_count())

    def test_a_class_never_links_a_class_of_another_block(self) -> None:
        for item, _, _ in expected_neighbours():
            readme = (class_dir(item) / "README.md").read_text(encoding="utf-8")
            nav = readme.split("\n", 3)[2]
            page = (ROOT / "site" / "classes" / f"{item['id']}.html").read_text(encoding="utf-8")
            page_nav = re.search(r'<nav class="class-nav".*?</nav>', page, re.S)
            self.assertIsNotNone(page_nav, item["id"])
            block_tag = f"SE-P{item['block_id']}-".lower()
            for text in (nav, page_nav.group(0)):
                for found in CODE_RE.findall(text):
                    self.assertTrue(found.lower().startswith(block_tag), f"{item['id']} enlaza {found}")

    def test_first_and_last_have_boundary_markers(self) -> None:
        ordered = cm.blocks(presentation_order=True)
        first = cm.block_classes(ordered[0]["id"])[0]
        last = cm.block_classes(ordered[-1]["id"])[-1]
        self.assertIn("← Inicio del programa", (class_dir(first) / "README.md").read_text(encoding="utf-8"))
        self.assertIn("Fin del programa →", (class_dir(last) / "README.md").read_text(encoding="utf-8"))

    def test_the_404_page_explains_the_numbering_change(self) -> None:
        page = (ROOT / "site" / "404.html").read_text(encoding="utf-8")
        self.assertIn("legacy/index.html", page)
        self.assertIn("numeración anterior", page)

    def test_old_v3_class_urls_redirect_to_the_current_code(self) -> None:
        for item in cm.classes():
            for alias in item["legacy_ids"]:
                if alias["numbering"] != "v3":
                    continue
                page = (ROOT / "site" / "classes" / f"{alias['id']}.html").read_text(encoding="utf-8")
                self.assertIn(f'url={item["id"]}.html', page, alias["id"])


if __name__ == "__main__":
    unittest.main()
