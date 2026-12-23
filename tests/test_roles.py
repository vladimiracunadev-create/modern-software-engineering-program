from __future__ import annotations

import sys
import unittest
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import program_state as ps  # noqa: E402
EXPECTED_GUIDES = {
    "accessibility-engineer.md",
    "application-architect.md",
    "business-architect.md",
    "cloud-architect.md",
    "cloud-solutions-architect.md",
    "data-architect.md",
    "digital-transformation-architect.md",
    "enterprise-architect.md",
    "information-architect.md",
    "infrastructure-architect.md",
    "integration-architect.md",
    "platform-architect.md",
    "security-architect.md",
    "systems-architect.md",
    "technology-architect.md",
    "agentic-harness-engineer.md",
    "ai-augmented-software-engineer.md",
    "ai-systems-engineer.md",
    "ai-governance-responsible-ai-engineer.md",
    "api-engineer.md",
    "backend-engineer.md",
    "build-release-engineer.md",
    "cloud-engineer.md",
    "compliance-engineer.md",
    "cto.md",
    "data-engineer.md",
    "database-reliability-engineer.md",
    "desktop-engineer.md",
    "developer-experience-engineer.md",
    "devops-engineer.md",
    "distributed-systems-engineer.md",
    "domain-methodology-engineer.md",
    "embedded-iot-engineer.md",
    "engineering-manager.md",
    "finops-engineer.md",
    "frontend-engineer.md",
    "full-stack-engineer.md",
    "green-software-engineer.md",
    "internationalization-engineer.md",
    "legacy-modernization-engineer.md",
    "mlops-ml-platform-engineer.md",
    "mobile-engineer.md",
    "observability-engineer.md",
    "open-source-innersource-engineer.md",
    "performance-engineer.md",
    "platform-engineer.md",
    "qa-test-engineer.md",
    "requirements-engineer.md",
    "runtime-systems-engineer.md",
    "saas-product-platform-engineer.md",
    "chaos-resilience-engineer.md",
    "safety-critical-software-engineer.md",
    "security-engineer.md",
    "site-reliability-engineer.md",
    "software-architect.md",
    "software-engineer.md",
    "solutions-architect.md",
    "systems-programmer.md",
    "technical-leadership.md",
    "technical-product-engineer.md",
    "technical-writer.md",
}


class RoleGuideTests(unittest.TestCase):
    def test_main_readme_preserves_visual_bookends(self) -> None:
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertGreaterEqual(text.count('<div align="center">'), 2)
        self.assertIn("style=for-the-badge", text)
        self.assertIn("github/stars/vladimiracunadev-create/modern-software-engineering-program", text)
        self.assertIn("github/forks/vladimiracunadev-create/modern-software-engineering-program", text)
        self.assertIn("github/followers/vladimiracunadev-create", text)
        self.assertEqual(text.count('<td valign="top" width="50%">'), 2)

    def test_inventory_is_explicit_and_complete(self) -> None:
        actual = {
            path.name
            for path in (ROOT / "roles").glob("*.md")
            if path.name != "README.md"
        }
        self.assertEqual(EXPECTED_GUIDES, actual)

    def test_every_guide_is_linked_from_both_entry_points(self) -> None:
        main = (ROOT / "README.md").read_text(encoding="utf-8")
        index = (ROOT / "roles" / "README.md").read_text(encoding="utf-8")
        for name in EXPECTED_GUIDES:
            with self.subTest(role=name):
                self.assertIn(f"roles/{name}", main)
                self.assertIn(f"]({name})", index)

    def test_every_guide_has_the_professional_contract(self) -> None:
        sections = (
            "## 🧭 Qué es y por qué importa",
            "## 🗓️ Un día en el puesto",
            "## ✅ Responsabilidades y límites",
            "## 🧠 Qué necesitas saber",
            "## 📚 Tu ruta en el programa",
            "## 🧪 Evidencia de portafolio",
            "## 📈 Progresión",
            "## ⚠️ Mitos frecuentes",
            "## 🚀 Siguientes pasos",
            "## 🗺️ Sistema profesional del rol",
            "## 🧱 Partes y clases asociadas",
            "## ⚖️ Decisiones y trade-offs que debes defender",
            "## 🚨 Escenario profesional:",
            "## 📊 Señales útiles y límites de las métricas",
            "## 🧩 Proyecto integrador del rol:",
            "## 📈 Dominio esperado por alcance",
            "## 🗓️ Plan de práctica 30 · 60 · 90 días",
            "## 🎤 Preguntas para revisión o entrevista",
            "## 🔗 Fuentes primarias y oficiales",
        )
        for name in EXPECTED_GUIDES:
            text = (ROOT / "roles" / name).read_text(encoding="utf-8")
            with self.subTest(role=name):
                self.assertGreaterEqual(len(text.split()), 2200)
                self.assertIn("../classes/", text)
                self.assertNotIn("```mermaid", text)
                self.assertEqual(len(re.findall(r"figures/mermaid-[0-9a-f]{10}\.svg", text)), 2)
                self.assertIn('style=for-the-badge', text)
                self.assertIn("<!-- role-visual:start -->", text)
                self.assertIn("<!-- role-depth:start -->", text)
                for section in sections:
                    self.assertIn(section, text)

    def test_every_associated_class_link_resolves(self) -> None:
        pattern = re.compile(r"\((\.\./classes/[^)]+/README\.md)\)")
        for name in EXPECTED_GUIDES:
            path = ROOT / "roles" / name
            links = pattern.findall(path.read_text(encoding="utf-8"))
            class_links = [link for link in links if "/se-" in link]
            with self.subTest(role=name):
                self.assertGreaterEqual(len(class_links), 15)
                for link in links:
                    self.assertTrue((path.parent / link).resolve().is_file(), link)

    def test_planned_parts_are_marked_and_never_linked(self) -> None:
        main = (ROOT / "README.md").read_text(encoding="utf-8")
        index = (ROOT / "roles" / "README.md").read_text(encoding="utf-8")
        self.assertEqual(len(EXPECTED_GUIDES), 61)
        for name in EXPECTED_GUIDES:
            text = (ROOT / "roles" / name).read_text(encoding="utf-8")
            with self.subTest(role=name):
                self.assertIn(ps.roles_extension_heading(), text)
                self.assertIn("✅ Clases ya desarrolladas que sostienen la ruta hoy", text)
                for number in ps.planned_parts():
                    self.assertNotRegex(text, rf"classes/part-{number:02d}-")
        for document in (main, index):
            for number in ps.planned_parts():
                self.assertNotRegex(document, rf"classes/part-{number:02d}-")
            if ps.planned_parts():
                self.assertIn("lanificada", document)

    def test_support_classes_are_developed_and_exist(self) -> None:
        pattern = re.compile(r"Ya desarrolladas de apoyo \(" + re.escape(ps.developed_label()) + r"\):(.+)")
        # Las referencias "Partes NN–MM" se publican con cada número enlazado a su parte.
        # El detalle por rol vive en el índice de roles: el README raíz solo lleva la tabla (GitHub corta la vista a 500 KiB).
        main = re.sub(r"\[(\d\d)\]\([^)]*\)", r"\1", (ROOT / "roles" / "README.md").read_text(encoding="utf-8"))
        matches = pattern.findall(main)
        developed_ids = {class_id for part in ps.developed_parts() for class_id in ps.class_ids(part)}
        self.assertEqual(len(matches), len(EXPECTED_GUIDES))
        for line in matches:
            for number in re.findall(r"\[SE-(\d{3})\]", line):
                self.assertIn(f"SE-{number}", developed_ids)
                self.assertTrue((ROOT / "content" / f"part-{(int(number) - 1) // ps.CLASSES_PER_PART:02d}" / f"SE-{number}.md").is_file())

    def test_entry_points_expose_part_class_evidence_map(self) -> None:
        main = (ROOT / "README.md").read_text(encoding="utf-8")
        index = (ROOT / "roles" / "README.md").read_text(encoding="utf-8")
        self.assertIn("<!-- role-map:start -->", main)
        self.assertIn("<!-- role-index-depth:start -->", index)
        self.assertIn("Partes núcleo y clases asociadas por rol", main)
        self.assertIn("Parte → clases → evidencia", index)
        self.assertGreaterEqual(main.count("classes/part-"), 480)
        self.assertGreaterEqual(index.count("../classes/part-"), 480)


if __name__ == "__main__":
    unittest.main()
