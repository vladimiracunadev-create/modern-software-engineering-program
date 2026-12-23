"""Estado real del programa: qué bloques existen y cuáles siguen planificados.

La estructura (bloques, clases, orden, horas) la define **solo** ``curriculum/manifest.json`` (ADR-009), consultado con
``curriculum_manifest``. Un bloque («parte») está **desarrollado** si y solo si existen ``content/part-NN/README.md`` y el
archivo ``content/part-NN/<código>.md`` de **cada** clase que su manifiesto declara; nada más decide el estado: ni una constante
editada a mano ni un contador, y ningún bloque tiene un número fijo de clases. Añadir una clase a un bloque o un bloque nuevo
solo exige registrarlos en el manifiesto y aportar su contenido: los contadores, los índices, el portal y los validadores se
recalculan desde aquí.

El alcance histórico (49 partes y 588 clases en ADR-004/006; 51 partes y 612 clases en ADR-007) se conserva en
``docs/ID-MIGRATION.json``.
"""

from __future__ import annotations

from pathlib import Path

import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import curriculum_manifest as cm  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"

PLANNED_PART_COUNT = len(cm.load()["blocks"])  # calculado desde el manifiesto
PLANNED_CLASS_COUNT = len(cm.classes())
LAST_PART_NUMBER = max(int(b["id"]) for b in cm.load()["blocks"])
HOURS_PER_PART = 10 * 4 + 6 + 8  # forma habitual (diez clases, un taller y un proyecto); solo orientativa, las horas reales salen del manifiesto

# Partes con contratos de actividad y rúbrica. La numeración pedagógica (ADR-007) dispersó las
# antiguas Partes 15–29 de la fase 4; por eso el alcance se declara por parte y no por rango de SE-nnn.
PHASE3_PARTS = tuple(range(0, 15))  # SE-001–SE-180
PHASE4_PARTS = (*range(15, 23), 24, 25, 27, 29, 31, 32, 33)  # 15 partes, 180 clases
CONTRACT_PARTS = PHASE3_PARTS + PHASE4_PARTS


def part_phase(part_number: int) -> int | None:
    """3 o 4 si la parte lleva contratos de actividad y rúbrica; None si no."""
    if part_number in PHASE3_PARTS:
        return 3
    if part_number in PHASE4_PARTS:
        return 4
    return None


def _block(part_number: int) -> dict:
    return cm.block(f"{part_number:02d}")


def class_part(code: str) -> int:
    """Bloque de una clase, consultado en el manifiesto (no deducido de su número)."""
    return int(cm.class_by_code(code)["block_id"])


AMPLIACION = "ampliacion-2026-12"  # cohorte de las clases añadidas después de la fase 4 (DIAGNOSTICO-DE-BLOQUES)


def is_contract_class(code: str) -> bool:
    """False para las clases añadidas por la ampliación: llevan texto editorial íntegro, sin actividad ni rúbrica de fase 3 o 4."""
    return cm.class_by_code(code).get("cohort") != AMPLIACION


def class_phase(code: str) -> int | None:
    """Fase de contratos de una clase: la de su bloque, salvo que sea de la ampliación."""
    return part_phase(class_part(code)) if is_contract_class(code) else None


def class_ids(part_number: int) -> list[str]:
    """Códigos de las clases de un bloque, en su orden pedagógico."""
    return [c["id"] for c in cm.block_classes(f"{part_number:02d}")]


def is_legacy_class(code: str) -> bool:
    """Clase del programa original (SE-001–SE-624): las que tienen una fila en el mapa de migración."""
    return is_contract_class(code)


def contract_class_ids(part_number: int) -> list[str]:
    """Clases de un bloque que están dentro de los contratos de fase 3 y 4 (excluye la ampliación)."""
    return [code for code in class_ids(part_number) if is_contract_class(code)]


def part_first_class(part_number: int) -> str:
    return class_ids(part_number)[0]


def part_last_class(part_number: int) -> str:
    return class_ids(part_number)[-1]


def part_content_files(part_number: int) -> list[Path]:
    directory = CONTENT / f"part-{part_number:02d}"
    return [directory / "README.md"] + [directory / f"{class_id}.md" for class_id in class_ids(part_number)]


def is_developed(part_number: int) -> bool:
    return all(path.is_file() for path in part_content_files(part_number))


def is_partial(part_number: int) -> bool:
    """Alguna pieza de contenido existe, pero no todas: no cuenta como desarrollada."""
    files = part_content_files(part_number)
    return any(path.is_file() for path in files) and not all(path.is_file() for path in files)


def _all_parts() -> list[int]:
    return sorted(int(b["id"]) for b in cm.load()["blocks"])


def developed_parts() -> list[int]:
    return [number for number in _all_parts() if is_developed(number)]


def planned_parts() -> list[int]:
    return [number for number in _all_parts() if not is_developed(number)]


def partial_parts() -> list[int]:
    return [number for number in _all_parts() if is_partial(number)]


def developed_class_count() -> int:
    return sum(len(class_ids(n)) for n in developed_parts())


def planned_class_count() -> int:
    """Clases planificadas que todavía no tienen contenido."""
    return sum(len(class_ids(n)) for n in planned_parts())


def _runs(numbers: list[int]) -> list[tuple[int, int]]:
    runs: list[tuple[int, int]] = []
    for number in sorted(numbers):
        if runs and runs[-1][1] == number - 1:
            runs[-1] = (runs[-1][0], number)
        else:
            runs.append((number, number))
    return runs


def _join(pieces: list[str]) -> str:
    """`a`, `a y b` o `a, b y c`."""
    return pieces[0] if len(pieces) == 1 else ", ".join(pieces[:-1]) + " y " + pieces[-1]


def part_ranges(numbers: list[int]) -> str:
    """`00–22`, `00–22, 24` o `34, 42`."""
    pieces = [f"{a:02d}" if a == b else f"{a:02d}–{b:02d}" for a, b in _runs(numbers)]
    return _join(pieces)


def class_ranges(numbers: list[int], markup: bool = True) -> str:
    """Rangos de clases para los bloques dados: `SE-P00-C001`–`SE-P22-C012` (de la primera clase del primer bloque a la última del último)."""
    pieces = []
    for first_part, last_part in _runs(numbers):
        first = part_first_class(first_part)
        last = part_last_class(last_part)
        pieces.append(f"`{first}`–`{last}`" if markup else f"{first}–{last}")
    return _join(pieces)


def parts_label(numbers: list[int]) -> str:
    """`Partes 00–22, 24`, `Parte 34` o `Partes 34, 42`."""
    word = "Parte" if len(numbers) == 1 else "Partes"
    return f"{word} {part_ranges(numbers)}"


def the_parts(numbers: list[int]) -> str:
    """`Las Partes 00–22, 24` o `La Parte 34`."""
    return ("La " if len(numbers) == 1 else "Las ") + parts_label(numbers)


def verb_planned(numbers: list[int]) -> str:
    return "está **planificada**" if len(numbers) == 1 else "están **planificadas**"


def developed_label() -> str:
    return parts_label(developed_parts())


def planned_label() -> str:
    planned = planned_parts()
    return parts_label(planned) if planned else "ninguna"


def developed_hours() -> int:
    return sum(c["hours"] for n in developed_parts() for c in cm.block_classes(f"{n:02d}"))


def planned_hours() -> int:
    return sum(c["hours"] for c in cm.classes())


def format_thousands(value: int) -> str:
    return f"{value:,}".replace(",", ".")


def status_sentence() -> str:
    """Frase única reutilizable en índices, README de clases y avisos."""
    developed = developed_parts()
    planned = planned_parts()
    text = (
        f"{the_parts(developed)} ({class_ranges(developed)}) contienen clases desarrolladas, "
        "con texto íntegro, figuras y evidencia reproducible, pendientes de revisión editorial humana independiente."
    )
    if planned:
        text += (
            f" {the_parts(planned)} ({class_ranges(planned)}) {verb_planned(planned)}, sin clases publicadas."
        )
    else:
        text += " Todo el alcance del programa está publicado."
    return text


def roles_extension_heading() -> str:
    """Encabezado de la sección de ampliación en las guías de rol."""
    planned = planned_parts()
    if planned:
        return f"## 🔭 Ampliación planificada: {parts_label(planned)} (sin clases publicadas)"
    return "## ✅ Ampliación completada: todas las partes del alcance"
