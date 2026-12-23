# Informe de auditoría curricular (fases 0 y 1)

Generado por `scripts/audit_curriculum.py` (solo lectura). Los hallazgos son candidatos para revisión humana;
ninguno reubica una clase por sí solo.

## 1. Estado medido

- Clases desarrolladas: **624** en **52** partes y **8** etapas.
- Tipos: 521 nucleares, 52 talleres, 51 proyectos; 2804 horas estimadas.
- Clases por etapa: A: 60, B: 60, C: 96, D: 84, E: 132, F: 72, G: 48, H: 72.
- Planificadas sin contenido: partes ninguna.

## 2. Quién consume el identificador global `SE-NNN`

Referencias por carpeta superior y tipo de archivo (cada número es una ocurrencia de `SE-NNN`):

| Carpeta | Ocurrencias | Tipos |
|---|---:|---|
| `(raíz)` | 3,423 | .json 2, .md 2,791, .txt 2, .yaml 628 |
| `apps` | 1 | .py 1 |
| `casos` | 1,726 | .md 1,724, .svg 2 |
| `classes` | 15,352 | .json 984, .md 14,008, .yaml 360 |
| `content` | 12,162 | .md 12,138, .svg 24 |
| `docs` | 4,166 | .json 2,552, .md 1,614 |
| `glosario` | 45,069 | .md 45,069 |
| `labs` | 54 | .md 54 |
| `matrices` | 2 | .md 2 |
| `roles` | 4,819 | .md 4,819 |
| `scripts` | 1,457 | .py 1,457 |
| `site` | 124,832 | .html 123,525, .json 1,248, .svg 59 |
| `sources` | 752 | .json 752 |
| `tests` | 77 | .py 77 |

Scripts que derivan parte o posición con aritmética sobre el total fijo (14):

- `scripts/build_phase2.py`
- `scripts/build_phase3.py`
- `scripts/build_role_guides.py`
- `scripts/enrich_pedagogical_traceability.py`
- `scripts/migrate_renumber.py`
- `scripts/program_state.py`
- `scripts/validate_repository.py`
- `scripts/validate_site.py`
- `tests/test_figures.py`
- `tests/test_navigation_gaps.py`
- `tests/test_phase2_generation.py`
- `tests/test_phase3_generation.py`
- `tests/test_program_blueprint.py`
- `tests/test_roles.py`

Archivos con una expresión regular que solo reconoce `SE-NNN` (11):

- `apps/desktop/main.py`
- `scripts/build_pdf.py`
- `scripts/cross_references.py`
- `scripts/glossary_compose.py`
- `scripts/glossary_data.py`
- `scripts/migrate_renumber.py`
- `scripts/part_summary_tables.py`
- `scripts/validate_repository.py`
- `scripts/verify_pdf.py`
- `tests/test_part_readmes.py`
- `tests/test_roles.py`

## 3. Orden pedagógico

- Dependencias de clase declaradas en prerrequisitos hacia una clase **posterior**: 58.
- Dependencias declaradas hacia una **parte posterior**: 15.
- Títulos duplicados: 0.
- Partes que no siguen la forma 10 nucleares + 1 taller + 1 proyecto: 1.
- Clases que ninguna otra clase cita: 35 (excluye proyectos); no es un defecto por sí solo.

### Concentración por parte (dependencias hacia clases posteriores)

| Parte | Dependencias |
|---|---:|
| 23 | 22 |
| 28 | 8 |
| 30 | 13 |
| 34 | 10 |
| 37 | 1 |
| 42 | 1 |
| 45 | 3 |

### Dependencias hacia clases posteriores

| Clase | Depende de | Dónde |
|---|---|---|
| SE-277 | SE-457 | prerrequisitos |
| SE-277 | SE-471 | prerrequisitos |
| SE-277 | SE-472 | prerrequisitos |
| SE-278 | SE-400 | prerrequisitos |
| SE-278 | SE-436 | prerrequisitos |
| SE-280 | SE-437 | prerrequisitos |
| SE-281 | SE-404 | prerrequisitos |
| SE-281 | SE-436 | prerrequisitos |
| SE-281 | SE-437 | prerrequisitos |
| SE-282 | SE-398 | prerrequisitos |
| SE-282 | SE-457 | prerrequisitos |
| SE-282 | SE-459 | prerrequisitos |
| SE-283 | SE-461 | prerrequisitos |
| SE-283 | SE-472 | prerrequisitos |
| SE-283 | SE-473 | prerrequisitos |
| SE-284 | SE-461 | prerrequisitos |
| SE-285 | SE-461 | prerrequisitos |
| SE-285 | SE-462 | prerrequisitos |
| SE-285 | SE-473 | prerrequisitos |
| SE-286 | SE-401 | prerrequisitos |
| SE-286 | SE-458 | prerrequisitos |
| SE-286 | SE-459 | prerrequisitos |
| SE-337 | SE-433 | prerrequisitos |
| SE-339 | SE-436 | prerrequisitos |
| SE-340 | SE-436 | prerrequisitos |
| SE-342 | SE-439 | prerrequisitos |
| SE-343 | SE-547 | prerrequisitos |
| SE-344 | SE-439 | prerrequisitos |
| SE-345 | SE-440 | prerrequisitos |
| SE-346 | SE-423 | prerrequisitos |
| SE-361 | SE-378 | prerrequisitos |
| SE-362 | SE-376 | prerrequisitos |
| SE-362 | SE-377 | prerrequisitos |
| SE-362 | SE-436 | prerrequisitos |
| SE-364 | SE-377 | prerrequisitos |
| SE-365 | SE-497 | prerrequisitos |
| SE-365 | SE-498 | prerrequisitos |
| SE-366 | SE-380 | prerrequisitos |
| SE-367 | SE-493 | prerrequisitos |
| SE-369 | SE-462 | prerrequisitos |
| SE-369 | SE-463 | prerrequisitos |
| SE-370 | SE-436 | prerrequisitos |
| SE-371 | SE-503 | prerrequisitos |
| SE-409 | SE-485 | prerrequisitos |
| SE-410 | SE-436 | prerrequisitos |
| SE-414 | SE-459 | prerrequisitos |
| SE-414 | SE-475 | prerrequisitos |
| SE-416 | SE-417 | prerrequisitos |
| SE-419 | SE-493 | prerrequisitos |
| SE-419 | SE-497 | prerrequisitos |
| SE-419 | SE-499 | prerrequisitos |
| SE-419 | SE-500 | prerrequisitos |
| SE-420 | SE-421 | prerrequisitos |
| SE-455 | SE-501 | prerrequisitos |
| SE-505 | SE-507 | prerrequisitos |
| SE-541 | SE-576 | prerrequisitos |
| SE-548 | SE-565 | prerrequisitos |
| SE-548 | SE-568 | prerrequisitos |

### Dependencias hacia partes posteriores

| Clase | Parte citada | Dónde |
|---|---:|---|
| SE-012 | 01 | prerrequisitos |
| SE-024 | 02 | prerrequisitos |
| SE-313 | 45 | prerrequisitos |
| SE-314 | 35 | prerrequisitos |
| SE-315 | 35 | prerrequisitos |
| SE-318 | 29 | prerrequisitos |
| SE-319 | 31 | prerrequisitos |
| SE-319 | 32 | prerrequisitos |
| SE-320 | 36 | prerrequisitos |
| SE-320 | 41 | prerrequisitos |
| SE-321 | 32 | prerrequisitos |
| SE-322 | 43 | prerrequisitos |
| SE-323 | 35 | prerrequisitos |
| SE-541 | 47 | prerrequisitos |
| SE-549 | 46 | prerrequisitos |

## 4. Límites de esta auditoría

- Detecta dependencias que la clase **declara** en «Prerrequisitos» y «Antes de empezar»; una dependencia implícita no aparece.
- No juzga la progresión de dificultad ni la duplicación de contenido entre clases con títulos distintos: eso exige lectura.
- Una cita de parte posterior puede ser un adelanto legítimo («se verá en la Parte N»); cada fila se revisa antes de mover nada.
