# Informe de validación curricular

Resultados **medidos** de las validaciones de la reestructuración curricular (ADR-009) sobre el commit `83148aacd` de la rama
`reestructuracion-curricular`, el 2026-12-23. Cada línea indica la salida real de la orden; lo que no se ejecutó figura en la sección 4.

## 1. Validaciones locales

| Orden | Resultado |
|---|---|
| `curriculum_manifest.py --check` | `MANIFEST_OK`: 52 bloques, 624 clases (624 desarrolladas, 0 planificadas), 2806 h |
| `curriculum_migration_map.py --check` | `MIGRATION_MAP_OK`: 624 clases, 52 bloques, 312 identificadores `v2` reutilizados, sin colisiones |
| `audit_block_order.py --check` | `BLOCK_ORDER_OK`: dependencias hacia atrás 68 → 5; 7 bloques cambian de lugar |
| `audit_curriculum.py --check` | `AUDIT_CHECK_OK`: 624 clases, 58 dependencias de clase y 15 de parte hacia adelante (antes de reordenar) |
| `build_program_blueprint.py`, `build_phase2/3/4.py`, `build_figures.py`, `build_role_guides.py`, `build_cases.py`, `build_annexes.py`, `build_glossary.py` con `--check` | todas `…_OK` (624 clases, 2674 figuras, 61 guías, 32 casos, 6 anexos, 2807 conceptos y 5714 archivos de glosario) |
| `validate_class_contracts.py` | `CLASS_CONTRACTS_OK`: 624 |
| `validate_phase3.py`, `validate_phase4.py` | `…_STRUCTURE_OK` (180 documentos, 360 contratos) |
| `validate_encoding.py`, `validate_licensing.py` | `ENCODING_OK`, `LICENSING_OK` |
| `validate_glossary.py`, `validate_cases.py`, `validate_annexes.py` | `GLOSSARY_OK` (2807 conceptos, 2807 entradas, 30 vistas, 30 comparaciones), `CASES_OK`, `ANNEXES_OK` |
| `validate_site.py` | `SITE_OK`: 677 páginas, 7 de anexos, 34 de casos, 2839 de glosario, 638 de redirección de identificadores antiguos, 624 clases; sin enlaces rotos |
| `validate_repository.py --strict` | `REPOSITORY_OK` |
| `python -m unittest discover -s tests` | 177 pruebas, `OK` (incluye 9 de escalabilidad del currículo) |
| `markdownlint-cli2` sobre `**/*.md` (5068 archivos) | 0 errores |
| Pruebas de laboratorio de las Partes 01 a 05 | superadas en la ejecución anterior de la rama |

## 2. Integridad del contenido original

- Se compararon los 624 archivos de clase de la etiqueta `pre-reestructuracion-2026-12-23` con los actuales tras normalizar los identificadores:
  **614 idénticos**; **10** difieren en 7 a 27 palabras por las notas de anticipo hacia bloques posteriores y un prerrequisito reajustado.
- `verify_migration.py --base pre-reestructuracion-2026-12-23`: 2510 clases y figuras y 1761 fuentes comparadas, **0 faltantes** y **13
  diferencias**, todas explicadas: 10 clases con notas de anticipo, 1 figura cuyo texto se reajustó a otro ancho porque el identificador nuevo es
  más largo, `casos/GUIDE.md` (cifras e identificador) y `scripts/build_phase3.py` (navegación por bloque). La herramienta devuelve fallo por diseño
  cuando hay diferencias; aquí son cambios intencionales posteriores a la migración de identificadores.

## 3. Integración continua

El flujo `Validate` se ejecutó con `workflow_dispatch` sobre la rama (run `51251180464`, commit `83148aacd`): **success** en los nueve trabajos
(estructura en Python 3.11, 3.12, 3.13 y 3.14, portabilidad en Windows y macOS, documentación Markdown y enlaces, política de flujos y resumen de
evidencia). El flujo `Security` (run `51251185383`) terminó en **success**. Una ejecución anterior de `Validate` falló al detectar que los conteos del
glosario del PDF y de las aplicaciones incluían las 30 páginas de vistas; se corrigió y se volvió a ejecutar.

## 4. Lo que no se ejecutó o no se puede afirmar

| Elemento | Estado | Procedimiento para ejecutarlo |
|---|---|---|
| Regeneración y verificación de PDF | **no ejecutada**; el PDF publicado describe 612 clases y 47 guías | decidir la publicación; luego `python scripts/build_pdf.py` y `python scripts/verify_pdf.py` |
| Regeneración y verificación de aplicaciones | **no ejecutada**; las aplicaciones publicadas (`v0.2.0`) describen 612 clases | decidir la publicación; luego `python scripts/verify_apps.py` sobre los activos nuevos |
| Revisión humana experta de las 14 guías nuevas y de las 30 comparaciones | **no existe** | revisión editorial independiente |
| CI sobre `main` tras la fusión | **pendiente**: la fusión no se hizo | fusionar la rama y despachar `Validate` en `main` |
| Rendimiento del portal con 10 000 clases | no medido; solo se probó con el modelo de datos | `tests/test_curriculum_scalability.py` cubre tamaños 1, 12, 13 y 50 por bloque |

## 5. Criterios de aceptación del mandato

| Criterio | Evidencia |
|---|---|
| Todas las clases originales conservadas | 624 de 624; 614 idénticas y 10 con notas |
| Numeración independiente por bloque y tamaños variables | manifiesto y pruebas de escalabilidad |
| Ninguna dependencia de un total global fijo | esquema sin límites; los 14 scripts con aritmética global se adaptaron al manifiesto o, si eran de migración puntual, se marcaron como históricos |
| UID permanentes y mapa de migración completo | `MAPA-MIGRACION-CURRICULAR.json/.csv`; 312 alias ambiguos resueltos por época |
| Enlaces rotos, referencias sin resolver | `validate_site`, `validate_repository` sin hallazgos |
| Roles y glosarios actualizados | 61 guías; 30 vistas; 30 comparaciones |
| Documentación | `INFORME-AUDITORIA-DOCUMENTAL.md` |
| Generación reproducible | todas las órdenes `--check` terminan en OK |
| PDF y aplicaciones regenerados | **no cumplido en esta entrega**; ver sección 4 |
