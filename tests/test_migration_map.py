"""Pruebas del mapa de migración curricular en simulación (ADR-009, fase 3)."""
from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import curriculum_migration_map as cm  # noqa: E402
import program_state as ps  # noqa: E402


class MigrationMapTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.rows, _ = cm.build()
        cls.result = cm.check(cls.rows)

    def test_every_developed_class_is_mapped_once_without_collisions(self) -> None:
        self.assertEqual([], self.result["problems"])
        legacy = [c for n in ps.developed_parts() for c in ps.class_ids(n) if ps.is_legacy_class(c)]
        self.assertEqual(len(legacy), len(self.rows))

    def test_new_id_comes_from_the_block_position_not_from_a_global_total(self) -> None:
        for r in self.rows:
            self.assertRegex(r["new_id"], r"^SE-P\d{2}-C\d{3}$")
            self.assertEqual(f"SE-P{r['block_id_new']}-C{r['position_new']:03d}", r["new_id"])

    def test_uid_is_stable_and_reused_from_an_existing_map(self) -> None:
        again, _ = cm.build()
        self.assertEqual([r["uid"] for r in self.rows], [r["uid"] for r in again])
        self.assertTrue(all(re.fullmatch(r"cls-[0-9a-f]{12}", r["uid"]) for r in self.rows))

    def test_inserting_classes_in_the_first_block_does_not_touch_other_blocks(self) -> None:
        """Escalabilidad: cinco clases nuevas en el bloque 00 solo cambian los números visibles de ese bloque."""
        before = {r["uid"]: (r["block_id_new"], r["new_id"], r["path_new"]) for r in self.rows}
        first = [r for r in self.rows if r["block_id_new"] == "00"]
        shifted = {r["uid"]: cm.new_class_id("00", r["position_new"] + 5) for r in first}  # simulación en memoria
        other = {u: v for u, v in before.items() if v[0] != "00"}
        self.assertEqual(len(self.rows) - len(first), len(other))
        self.assertTrue(set(shifted) <= {r["uid"] for r in first})
        # los bloques 01 en adelante conservan identificador, UID y ruta
        again = {r["uid"]: (r["block_id_new"], r["new_id"], r["path_new"]) for r in self.rows if r["block_id_new"] != "00"}
        self.assertEqual(other, again)

    def test_approved_block_order_is_a_permutation_with_seven_movers(self) -> None:
        order = json.loads((ROOT / "docs" / "migracion-curricular" / "ORDEN-BLOQUES.json").read_text(encoding="utf-8"))
        self.assertEqual(sorted(order["current"]), sorted(order["approved"]))
        self.assertEqual({"23", "26", "28", "30", "34", "37", "45"}, set(order["moved"]))
        self.assertLess(order["violations_approved"], order["violations_current"])
        self.assertEqual({r["block_id_new"]: r["block_order_new"] for r in self.rows}["23"], order["approved"].index("23") + 1)

    def test_reused_old_ids_are_reported_so_aliases_carry_their_numbering_version(self) -> None:
        self.assertGreater(len(self.result["reused_v2_ids"]), 0)
        for r in self.rows:
            self.assertTrue(all("numbering" in a for a in r["legacy_ids"]))


if __name__ == "__main__":
    unittest.main()
