"""Valida profundidad mínima, visuales, fuentes y publicación de los anexos."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from annexes_data import ANNEXES  # noqa: E402

REQUIRED = (
    "## Capacidad que construye",
    "## Escenario conductor",
    "## Mecanismo",
    "## Práctica guiada",
    "## Ejercicios graduados",
    "## Errores frecuentes",
    "## Criterio de aceptación",
    "## Fuentes verificadas",
    "## Límites",
)

# Cobertura desarrollada que no puede perderse: fichas por licencia, estado y arquitectura.
DEPTH = {
    "licencias-de-software": (("\n### ", 45), ("- **Error frecuente.**", 38), ("- **Evidencia", 35)),
    "versiones-y-compatibilidad": (("\n### Estado: ", 20), ("- **Criterio de entrada.**", 20), ("- **Criterio de salida.**", 20)),
    "arquitecturas-de-software": (("\n#### ", 100), ("**Evidencia.**", 100)),
}


def main() -> int:
    failures: list[str] = []
    index = ROOT / "anexos/README.md"
    if not index.is_file():
        failures.append("anexos/README.md missing")
    else:
        text = index.read_text(encoding="utf-8")
        for annex in ANNEXES:
            if f"{annex['slug']}.md" not in text:
                failures.append(f"anexos/README.md lacks {annex['slug']}")
    for annex in ANNEXES:
        path = ROOT / "anexos" / f"{annex['slug']}.md"
        if not path.is_file():
            failures.append(f"missing {path.relative_to(ROOT)}")
            continue
        text = path.read_text(encoding="utf-8")
        for heading in REQUIRED:
            if heading not in text:
                failures.append(f"{path.name}: missing {heading}")
        figures = re.findall(r"!\[([^\]]+)\]\(figures/([^)]*\.svg)\)", text)
        if len(figures) < 4 or len({name for _, name in figures}) != len(figures):
            failures.append(f"{path.name}: expected at least four unique SVG figures")
        if text.count("**Cómo leer la figura.**") != len(figures):
            failures.append(f"{path.name}: every figure needs interpretation")
        if text.count("**Dónde deja de valer.**") != len(figures):
            failures.append(f"{path.name}: every figure needs an explicit limit")
        for alt, name in figures:
            if len(alt) < 45 or alt.casefold().startswith("diagrama"):
                failures.append(f"{path.name}: weak alt text for {name}")
            if not (ROOT / "anexos/figures" / name).is_file():
                failures.append(f"{path.name}: missing figure {name}")
        sources = re.findall(r"https://[^)\s]+", text[text.find("## Fuentes verificadas"):])
        if len(set(sources)) < 6:
            failures.append(f"{path.name}: fewer than six linked sources")
        if any(token in text for token in ("TODO", "Pendiente de desarrollar", "Lorem ipsum")):
            failures.append(f"{path.name}: placeholder found")
        for label, least in DEPTH.get(annex["slug"], ()):
            if text.count(label) < least:
                failures.append(f"{path.name}: expected at least {least} of {label!r}")
        portal = ROOT / "site/anexos" / f"{annex['slug']}.html"
        if not portal.is_file() or annex["title"] not in portal.read_text(encoding="utf-8"):
            failures.append(f"missing or stale portal page for {annex['slug']}")
        elif re.search(r"\]\((?:[\w-]+\.html|#)", portal.read_text(encoding="utf-8")):
            failures.append(f"{portal.name}: enlace Markdown sin convertir")
    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1
    print(f"ANNEXES_OK: {len(ANNEXES)} anexos, visuales interpretados y fuentes enlazadas")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
