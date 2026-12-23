from __future__ import annotations

import importlib.util
import json
import re
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import curriculum_manifest as cm  # noqa: E402
import program_state as ps  # noqa: E402


def load_builder():
    path = ROOT / "scripts" / "build_program_blueprint.py"
    spec = importlib.util.spec_from_file_location("build_program_blueprint", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load blueprint builder")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ProgramBlueprintTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.builder = load_builder()
        cls.payload = cls.builder.build_payload()

    def test_program_has_expected_shape(self) -> None:
        developed = ps.developed_parts()
        self.assertEqual(8, len(self.payload["stages"]))
        self.assertEqual(len(developed), len(self.payload["parts"]))
        self.assertEqual(len(developed), self.payload["part_count"])
        self.assertEqual(ps.developed_class_count(), self.payload["class_count"])
        self.assertEqual(ps.developed_hours(), self.payload["estimated_hours"])

    def test_planned_scope_is_declared_and_honest(self) -> None:
        scope = self.payload["planned_scope"]
        self.assertEqual((52, ps.PLANNED_CLASS_COUNT, ps.planned_hours()), (scope["part_count"], scope["class_count"], scope["estimated_hours"]))
        self.assertEqual(52, ps.PLANNED_PART_COUNT)
        self.assertGreaterEqual(ps.PLANNED_CLASS_COUNT, 629)
        self.assertEqual(ps.part_last_class(ps.LAST_PART_NUMBER), scope["last_class"])
        self.assertTrue(set(ps.planned_parts()) <= {34, 42})
        pending = [item["id"] for item in scope["unpublished_parts"]]
        self.assertEqual([f"{n:02d}" for n in ps.planned_parts()], pending)
        published = {part["id"] for part in self.payload["parts"]}
        self.assertFalse(published & set(pending))
        self.assertTrue(all(item["status"] == "planned" for item in scope["unpublished_parts"]))

    def test_full_plan_defines_the_manifest_classes_in_52_parts(self) -> None:
        plan = self.builder.build_full_plan()
        self.assertEqual(52, len(plan))
        codes = [lesson["id"] for part in plan for lesson in part["lessons"]]
        self.assertEqual(ps.PLANNED_CLASS_COUNT, len(codes))
        self.assertEqual(len(codes), len(set(codes)))
        self.assertTrue(all(re.fullmatch(r"SE-P\d{2,3}-C\d{3,}", code) for code in codes))
        uids = [lesson["uid"] for part in plan for lesson in part["lessons"]]
        self.assertEqual(len(uids), len(set(uids)))
        titles = [lesson["title"].casefold() for part in plan for lesson in part["lessons"]]
        self.assertEqual(len(titles), len(set(titles)))

    def test_identifiers_are_unique_and_sequential(self) -> None:
        lessons = [lesson for part in self.payload["parts"] for lesson in part["lessons"]]
        self.assertEqual(
            [class_id for number in ps.developed_parts() for class_id in ps.class_ids(number)],
            [lesson["id"] for lesson in lessons],
        )

    def test_each_block_follows_the_manifest_and_closes_with_a_studio_or_project(self) -> None:
        for part in self.payload["parts"]:
            codes = [c["id"] for c in cm.block_classes(part["id"])]
            self.assertEqual(codes, [lesson["id"] for lesson in part["lessons"]])
            self.assertIn(part["lessons"][-1]["kind"], {"studio", "project"})
            self.assertTrue({lesson["kind"] for lesson in part["lessons"]} <= {"class", "studio", "project"})

    def test_generated_manifest_matches_builder(self) -> None:
        generated = json.loads((ROOT / "curriculum.yaml").read_text(encoding="utf-8"))
        self.assertEqual(self.payload, generated)

    def test_phase_scopes_do_not_create_class_states(self) -> None:
        lessons = [lesson for part in self.payload["parts"] for lesson in part["lessons"]]
        self.assertTrue(all("status" not in lesson for lesson in lessons))
        self.assertNotIn("status", self.payload)
        self.assertEqual(180, self.payload["phase_3_target"]["classes"])
        self.assertEqual(180, self.payload["phase_4_target"]["classes"])
        self.assertEqual([f"{n:02d}" for n in ps.PHASE4_PARTS], self.payload["phase_4_target"]["parts"])
        self.assertEqual(15, len(self.payload["phase_4_target"]["parts"]))


if __name__ == "__main__":
    unittest.main()
