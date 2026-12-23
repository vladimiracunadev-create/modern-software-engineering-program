"""Escalabilidad del currículo por bloques (ADR-009).

Cada prueba trabaja sobre una **copia** del manifiesto en memoria y no toca el repositorio:
el objetivo es demostrar que crecer, mover o reordenar no cambia la identidad de nada más.
"""
from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import curriculum_manifest as cm  # noqa: E402


def snapshot(data: dict, skip_block: str | None = None) -> dict[str, tuple]:
    """uid -> (código, ruta, posición) de las clases de los bloques que no se tocan."""
    return {c["uid"]: (c["id"], c["canonical_path"], c["position"])
            for b in data["blocks"] if b["id"] != skip_block for c in b["classes"]}


def new_class(block: dict, local: int, position: int, uid: str) -> dict:
    code = f"SE-P{block['id']}-C{local:03d}"
    return {"uid": uid, "id": code, "block_id": block["id"], "stage_id": block["stage_id"], "local_number": local,
            "position": position, "title": f"Clase nueva {local}", "slug": f"clase-nueva-{local}", "kind": "nuclear",
            "status": "planned", "hours": 4, "prerequisites": [], "legacy_ids": [], "legacy_paths": [],
            "canonical_path": f"{block['path']}/{code.lower()}-clase-nueva-{local}", "content_version": 1}


class ManifestScalability(unittest.TestCase):
    def setUp(self) -> None:
        self.base = copy.deepcopy(cm.load())

    def test_the_real_manifest_is_valid(self) -> None:
        self.assertEqual(cm.validate(), [])

    def test_five_new_classes_in_the_first_block_leave_every_other_block_unchanged(self) -> None:
        data = copy.deepcopy(self.base)
        first = data["blocks"][0]
        before = snapshot(data, skip_block=first["id"])
        last_local = max(c["local_number"] for c in first["classes"])
        # las cinco nuevas ocupan las posiciones 1..5; las existentes se desplazan, conservan código y UID
        for c in first["classes"]:
            c["position"] += 5
        added = [new_class(first, last_local + i + 1, i + 1, f"cls-ffffffff{i:04d}") for i in range(5)]
        first["classes"] = added + first["classes"]
        self.assertEqual(cm.validate(data), [])
        self.assertEqual(snapshot(data, skip_block=first["id"]), before)
        self.assertEqual(sum(len(b["classes"]) for b in data["blocks"]), sum(len(b["classes"]) for b in self.base["blocks"]) + 5)
        old = {c["uid"]: c["id"] for c in self.base["blocks"][0]["classes"]}
        now = {c["uid"]: c["id"] for c in first["classes"]}
        self.assertTrue(all(now[uid] == code for uid, code in old.items()), "los códigos existentes no se renumeran")

    def test_reordering_blocks_changes_no_class_identity(self) -> None:
        data = copy.deepcopy(self.base)
        before = snapshot(data)
        data["blocks"][3]["order"], data["blocks"][7]["order"] = data["blocks"][7]["order"], data["blocks"][3]["order"]
        self.assertEqual(cm.validate(data), [])
        self.assertEqual(snapshot(data), before)

    def test_blocks_of_any_size_are_valid(self) -> None:
        for size in (1, 12, 13, 50):
            data = copy.deepcopy(self.base)
            block = data["blocks"][1]
            template = block["classes"][0]
            block["classes"] = [
                dict(copy.deepcopy(template), uid=f"cls-{size:04d}{i:08d}", id=f"SE-P{block['id']}-C{i + 1:03d}", local_number=i + 1,
                     position=i + 1, canonical_path=f"{block['path']}/se-p{block['id']}-c{i + 1:03d}-x", prerequisites=[], legacy_ids=[])
                for i in range(size)
            ]
            for other in data["blocks"]:
                for c in other["classes"]:
                    c["prerequisites"] = [p for p in c["prerequisites"] if p in {k["uid"] for b in data["blocks"] for k in b["classes"]}]
            self.assertEqual(cm.validate(data), [], f"bloque de {size} clases")

    def test_a_new_block_and_a_new_stage_need_no_global_number(self) -> None:
        data = copy.deepcopy(self.base)
        data["stages"].append(dict(copy.deepcopy(data["stages"][-1]), id="Z", title="Etapa nueva"))
        block = dict(copy.deepcopy(data["blocks"][-1]), id="52", stage_id="Z", order=len(data["blocks"]) + 1,
                     title="Bloque nuevo", slug="bloque-nuevo", path="classes/part-52-bloque-nuevo")
        block["classes"] = [new_class(block, 1, 1, "cls-eeeeeeee0001")]
        data["blocks"].append(block)
        self.assertEqual(cm.validate(data), [])

    def test_duplicate_uid_or_code_is_rejected(self) -> None:
        data = copy.deepcopy(self.base)
        data["blocks"][1]["classes"][0]["uid"] = data["blocks"][0]["classes"][0]["uid"]
        self.assertTrue(any("UID" in p for p in cm.validate(data)))
        data = copy.deepcopy(self.base)
        data["blocks"][0]["classes"][1]["id"] = data["blocks"][0]["classes"][0]["id"]
        self.assertTrue(cm.validate(data))

    def test_a_prerequisite_pointing_nowhere_is_rejected(self) -> None:
        data = copy.deepcopy(self.base)
        data["blocks"][0]["classes"][0]["prerequisites"] = ["cls-000000000000"]
        self.assertTrue(any("prerrequisito" in p for p in cm.validate(data)))

    def test_uids_are_stable_and_derive_from_the_v3_id_at_assignment_time(self) -> None:
        import hashlib

        namespace = "modern-software-engineering-program/class/v1:"
        for c in cm.classes():
            v3 = [a["id"] for a in c["legacy_ids"] if a["numbering"] == "v3"]
            if not v3:
                continue
            expected = "cls-" + hashlib.sha256(f"{namespace}{v3[0]}".encode("utf-8")).hexdigest()[:12]
            self.assertEqual(c["uid"], expected, c["id"])

    def test_legacy_aliases_resolve_by_era_and_flag_the_ambiguous_ones(self) -> None:
        ambiguous = cm.ambiguous_aliases()
        self.assertEqual(len(ambiguous), 312)
        for alias, found in list(ambiguous.items())[:20]:
            self.assertGreaterEqual(len(found), 2, alias)
            for era in ("v2", "v3"):
                self.assertEqual(len(cm.resolve(alias, era=era)), 1, f"{alias} {era}")
        for c in cm.classes():
            self.assertEqual(cm.class_by_code(c["id"])["uid"], c["uid"])
            self.assertEqual(cm.resolve(c["id"])[0]["uid"], c["uid"])


if __name__ == "__main__":
    unittest.main()
