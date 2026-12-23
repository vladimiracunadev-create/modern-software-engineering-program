from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import program_state as ps  # noqa: E402


class PhaseThreeGenerationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.program = json.loads((ROOT / "curriculum.yaml").read_text(encoding="utf-8"))
        cls.lessons = [lesson for part in cls.program["parts"] for lesson in part["lessons"]]
        # Las clases de la ampliación no llevan contratos de fase 3 ni 4: se prueban en otra parte.
        cls.contract = [lesson for lesson in cls.lessons if ps.is_contract_class(lesson["id"])]

    def test_curriculum_has_no_class_workflow_states(self) -> None:
        self.assertTrue(all("status" not in item for item in self.lessons))

    def test_phase_three_scope_is_first_180_classes(self) -> None:
        target = self.program["phase_3_target"]
        self.assertEqual({"first_class": "SE-P00-C001", "last_class": "SE-P14-C012", "classes": 180}, target)

    def test_phase_three_drafts_have_activity_and_rubric(self) -> None:
        for lesson in self.contract:
            if int(lesson["id"][4:6]) > 14:
                continue
            directory = ROOT / lesson["path"]
            self.assertTrue((directory / "activity.yaml").is_file(), lesson["id"])
            self.assertTrue((directory / "rubric.json").is_file(), lesson["id"])

    def test_classes_do_not_publish_workflow_state_labels(self) -> None:
        for lesson in self.lessons:
            text = (ROOT / lesson["path"] / "README.md").read_text(encoding="utf-8")
            self.assertNotIn("> Estado:", text, lesson["id"])

    def test_phase_three_source_registry_is_primary_or_official(self) -> None:
        sources = json.loads((ROOT / "sources/phase3.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(sources["sources"]), 20)
        self.assertTrue(all(item["url"].startswith("https://") for item in sources["sources"]))
        self.assertEqual(15, len(sources["parts"]))

    def test_phase_three_drafts_have_deeper_learning_sections(self) -> None:
        required = (
            "## Temas y por qué importan",
            "## Definiciones de trabajo",
            "## Reto verificable",
            "## Preguntas frecuentes",
        )
        for lesson in self.lessons[:180]:
            text = (ROOT / lesson["path"] / "README.md").read_text(encoding="utf-8")
            for heading in required:
                self.assertIn(heading, text, lesson["id"])

    def test_phase_three_pages_have_bidirectional_navigation(self) -> None:
        page = (ROOT / "site/classes/SE-P07-C006.html").read_text(encoding="utf-8")
        self.assertGreaterEqual(page.count('class="class-nav"'), 2)
        self.assertIn("SE-P07-C005", page)
        self.assertIn("SE-P07-C007", page)
        self.assertNotIn("](", page)

    def test_developed_classes_form_a_connected_visual_path(self) -> None:
        part_page = (ROOT / "site/parts/00.html").read_text(encoding="utf-8")
        self.assertIn("Caso conductor · Campus Abierto", part_page)
        self.assertIn("Guía razonada clase por clase", part_page)
        self.assertLess(
            part_page.index("SE-P00-C001 — Software, sistemas y productos"),
            part_page.index("Resumen visual del recorrido"),
        )
        self.assertEqual(len(ps.class_ids(0)), part_page.count('class="route-number"'))
        part_labels = {
            "01": "analizador local de eventos",
            "02": "kit de diagnóstico multiplataforma",
            "03": "petición observable de extremo a extremo",
            "04": "modelo de decisión diagnóstica",
            "05": "CLI diagnóstica",
            "06": "motor de reglas comparado",
            "07": "biblioteca de estructuras y algoritmos",
            "08": "entorno reproducible de diagnóstico",
            "09": "producto reutilizable con SDK y CLI",
        }
        for part_id, label in part_labels.items():
            part_page = (ROOT / "site/parts" / f"{part_id}.html").read_text(encoding="utf-8")
            self.assertIn(label, part_page)
            self.assertIn("Guía razonada clase por clase", part_page)
        for part in self.program["parts"][:10]:
            part_page = (ROOT / "site/parts" / f"{part['id']}.html").read_text(encoding="utf-8")
            self.assertIn("Guía razonada clase por clase", part_page, part["id"])
            self.assertIn("Resumen operativo del recorrido", part_page, part["id"])
            source = (ROOT / "content" / f"part-{part['id']}" / "README.md").read_text(encoding="utf-8")
            guide = source.split("## Guía razonada clase por clase", 1)[1].split("## Resumen operativo del recorrido", 1)[0]
            for lesson in part["lessons"]:
                self.assertIn(f"{lesson['id']} —", guide, lesson["id"])
                self.assertIn(f'<h4 id="{lesson["id"].lower()}-', part_page, lesson["id"])
        for lesson in [item for item in self.contract if int(item["id"][4:6]) < 10]:
            readme = (ROOT / lesson["path"] / "README.md").read_text(encoding="utf-8")
            page = (ROOT / "site/classes" / f"{lesson['id']}.html").read_text(encoding="utf-8")
            self.assertIn("## Antes de empezar", readme, lesson["id"])
            part_number = int(lesson["id"][4:6])
            expected_case = "Campus Abierto" if part_number == 0 else part_labels[f"{part_number:02d}"]
            self.assertIn(expected_case, readme, lesson["id"])
            self.assertIn("## Errores comunes y cómo corregirlos", readme, lesson["id"])
            self.assertIn('class="lesson-progress"', page, lesson["id"])
            self.assertIn('class="lesson-context"', page, lesson["id"])
            self.assertIn('class="lesson-figure"', page, lesson["id"])

    def test_portal_reports_program_shape_without_class_states(self) -> None:
        home = (ROOT / "site/index.html").read_text(encoding="utf-8")
        self.assertIn(f"{ps.developed_class_count()}</strong><span>clases desarrolladas", home)
        self.assertIn(f"{len(ps.developed_parts())}</strong><span>partes desarrolladas", home)
        self.assertNotIn("data-status", home)
        self.assertNotIn("class-status", home)

    def test_part_one_has_an_executable_cross_class_laboratory(self) -> None:
        laboratory = ROOT / "labs" / "part-01-machine-observer"
        for relative in (
            "README.md",
            "lab.py",
            "data/events.jsonl",
            "tests/test_lab.py",
            "evidence/VALIDATION.md",
        ):
            self.assertTrue((laboratory / relative).is_file(), relative)
        workflow = (ROOT / ".github/workflows/validate.yml").read_text(encoding="utf-8")
        self.assertIn("labs/part-01-machine-observer/tests", workflow)
        lab_url = "labs/part-01-machine-observer"
        for lesson in [item for item in self.lessons if item["id"].startswith("SE-P01-")]:
            text = (ROOT / lesson["path"] / "README.md").read_text(encoding="utf-8")
            self.assertIn(lab_url, text, lesson["id"])
        developed_page = (ROOT / "site/classes/SE-P01-C012.html").read_text(encoding="utf-8")
        following_page = (ROOT / "site/classes/SE-P02-C001.html").read_text(encoding="utf-8")
        self.assertIn("Contenido desarrollado", developed_page)
        self.assertIn("Contenido desarrollado", following_page)

    def test_part_one_sources_are_current_and_activities_are_specific(self) -> None:
        sources = (ROOT / "sources/phase3.json").read_text(encoding="utf-8")
        self.assertIn("UNICODE-18", sources)
        self.assertIn("JVM-SE27", sources)
        self.assertNotIn("UNICODE-17", sources)
        self.assertNotIn("JVM-SE25", sources)
        expected_outputs = {
            "SE-P01-C001": "machine-map.md",
            "SE-P01-C003": "unicode-evidence.json",
            "SE-P01-C010": "performance-report.md",
            "SE-P01-C012": "report.md",
        }
        for class_id, output in expected_outputs.items():
            lesson = next(item for item in self.lessons if item["id"] == class_id)
            activity = json.loads((ROOT / lesson["path"] / "activity.yaml").read_text(encoding="utf-8"))
            self.assertIn(output, activity["outputs"])

    def test_part_two_has_a_safe_cross_platform_laboratory(self) -> None:
        laboratory = ROOT / "labs" / "part-02-cross-platform-diagnostic-kit"
        for relative in (
            "README.md",
            "diagnostic_kit.py",
            "diagnostic-kit.ps1",
            "diagnostic-kit.sh",
            "tests/test_diagnostic_kit.py",
            "evidence/VALIDATION.md",
        ):
            self.assertTrue((laboratory / relative).is_file(), relative)
        workflow = (ROOT / ".github/workflows/validate.yml").read_text(encoding="utf-8")
        self.assertIn("labs/part-02-cross-platform-diagnostic-kit/tests", workflow)
        lab_url = "labs/part-02-cross-platform-diagnostic-kit"
        for lesson in self.lessons[24:36]:
            text = (ROOT / lesson["path"] / "README.md").read_text(encoding="utf-8")
            self.assertIn(lab_url, text, lesson["id"])
            activity = json.loads((ROOT / lesson["path"] / "activity.yaml").read_text(encoding="utf-8"))
            self.assertNotIn("frame-problem", activity["steps"], lesson["id"])
        developed_page = (ROOT / "site/classes/SE-P02-C012.html").read_text(encoding="utf-8")
        next_developed_page = (ROOT / "site/classes/SE-P03-C001.html").read_text(encoding="utf-8")
        draft_page = (ROOT / "site/classes/SE-P31-C001.html").read_text(encoding="utf-8")
        part_page = (ROOT / "site/parts/02.html").read_text(encoding="utf-8")
        self.assertIn("Contenido desarrollado", developed_page)
        self.assertIn("Contenido desarrollado", next_developed_page)
        # SE-P31-C001 ya no es un borrador: todas las clases del catálogo están desarrolladas.
        self.assertIn("Contenido desarrollado", draft_page)
        self.assertNotIn("Contenido en revisión", draft_page)
        self.assertIn("Doce clases desarrolladas", part_page)
        self.assertNotIn("doce borradores visibles", part_page)

    def test_part_three_has_an_observable_local_request_laboratory(self) -> None:
        laboratory = ROOT / "labs" / "part-03-observable-request"
        for relative in (
            "README.md",
            "observable_request.py",
            "tests/test_observable_request.py",
            "evidence/VALIDATION.md",
        ):
            self.assertTrue((laboratory / relative).is_file(), relative)
        workflow = (ROOT / ".github/workflows/validate.yml").read_text(encoding="utf-8")
        self.assertIn("labs/part-03-observable-request/tests", workflow)
        lab_url = "labs/part-03-observable-request"
        for lesson in self.lessons[36:48]:
            text = (ROOT / lesson["path"] / "README.md").read_text(encoding="utf-8")
            self.assertIn(lab_url, text, lesson["id"])
            activity = json.loads((ROOT / lesson["path"] / "activity.yaml").read_text(encoding="utf-8"))
            self.assertNotIn("frame-problem", activity["steps"], lesson["id"])
        developed_page = (ROOT / "site/classes/SE-P03-C012.html").read_text(encoding="utf-8")
        draft_page = (ROOT / "site/classes/SE-P31-C001.html").read_text(encoding="utf-8")
        part_page = (ROOT / "site/parts/03.html").read_text(encoding="utf-8")
        self.assertIn("Contenido desarrollado", developed_page)
        # SE-P31-C001 ya no es un borrador: todas las clases del catálogo están desarrolladas.
        self.assertIn("Contenido desarrollado", draft_page)
        self.assertNotIn("Contenido en revisión", draft_page)
        self.assertIn("Doce clases desarrolladas", part_page)
        self.assertNotIn("doce borradores visibles", part_page)

    def test_part_four_has_a_contrastable_specification_laboratory(self) -> None:
        laboratory = ROOT / "labs" / "part-04-contrastable-spec"
        for relative in (
            "README.md",
            "diagnostic_model.py",
            "cases/incident-spec.json",
            "cases/observations.json",
            "tests/test_diagnostic_model.py",
            "evidence/VALIDATION.md",
        ):
            self.assertTrue((laboratory / relative).is_file(), relative)
        workflow = (ROOT / ".github/workflows/validate.yml").read_text(encoding="utf-8")
        self.assertIn("labs/part-04-contrastable-spec/tests", workflow)
        lab_url = "labs/part-04-contrastable-spec"
        for lesson in self.lessons[48:60]:
            text = (ROOT / lesson["path"] / "README.md").read_text(encoding="utf-8")
            self.assertIn(lab_url, text, lesson["id"])
            activity = json.loads((ROOT / lesson["path"] / "activity.yaml").read_text(encoding="utf-8"))
            self.assertNotIn("frame-problem", activity["steps"], lesson["id"])
        developed_page = (ROOT / "site/classes/SE-P04-C012.html").read_text(encoding="utf-8")
        draft_page = (ROOT / "site/classes/SE-P31-C001.html").read_text(encoding="utf-8")
        part_page = (ROOT / "site/parts/04.html").read_text(encoding="utf-8")
        self.assertIn("Contenido desarrollado", developed_page)
        # SE-P31-C001 ya no es un borrador: todas las clases del catálogo están desarrolladas.
        self.assertIn("Contenido desarrollado", draft_page)
        self.assertNotIn("Contenido en revisión", draft_page)
        self.assertIn("Doce clases desarrolladas", part_page)

    def test_part_five_has_a_packaged_cross_language_cli_laboratory(self) -> None:
        laboratory = ROOT / "labs" / "part-05-diagnostic-cli"
        for relative in (
            "README.md",
            "pyproject.toml",
            "src/diagnostic_cli/domain.py",
            "src/diagnostic_cli/parsing.py",
            "src/diagnostic_cli/engine.py",
            "src/diagnostic_cli/cli.py",
            "ports/diagnostic_core.rs",
            "cases/incident-spec.json",
            "cases/observations.jsonl",
            "cases/contract-cases.tsv",
            "tests/test_diagnostic_cli.py",
            "evidence/VALIDATION.md",
        ):
            self.assertTrue((laboratory / relative).is_file(), relative)
        workflow = (ROOT / ".github/workflows/validate.yml").read_text(encoding="utf-8")
        self.assertIn("labs/part-05-diagnostic-cli/tests", workflow)
        self.assertIn("ports/diagnostic_core.rs", workflow)
        lab_url = "labs/part-05-diagnostic-cli"
        for lesson in [x for x in self.contract if x["id"].startswith("SE-P05-")]:
            text = (ROOT / lesson["path"] / "README.md").read_text(encoding="utf-8")
            self.assertIn(lab_url, text, lesson["id"])
            activity = json.loads((ROOT / lesson["path"] / "activity.yaml").read_text(encoding="utf-8"))
            self.assertNotIn("frame-problem", activity["steps"], lesson["id"])
        developed_page = (ROOT / "site/classes/SE-P05-C017.html").read_text(encoding="utf-8")
        draft_page = (ROOT / "site/classes/SE-P31-C001.html").read_text(encoding="utf-8")
        part_page = (ROOT / "site/parts/05.html").read_text(encoding="utf-8")
        self.assertIn("Contenido desarrollado", developed_page)
        # SE-P31-C001 ya no es un borrador: todas las clases del catálogo están desarrolladas.
        self.assertIn("Contenido desarrollado", draft_page)
        self.assertNotIn("Contenido en revisión", draft_page)
        self.assertIn("Doce clases desarrolladas", part_page)

    def test_prerequisite_renders_identifier_not_internal_record(self) -> None:
        text = (ROOT / self.lessons[41]["path"] / "README.md").read_text(encoding="utf-8")
        self.assertIn("`SE-P03-C005`", text)
        self.assertNotIn("{'id':", text)


if __name__ == "__main__":
    unittest.main()
