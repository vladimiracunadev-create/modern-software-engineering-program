# Informe de auditoría documental

Resultado de la revisión de la documentación rastreada por Git tras la reestructuración curricular (ADR-009). Mediciones del 2026-12-23 sobre la
rama `reestructuracion-curricular`.

## 1. Alcance medido

- Archivos Markdown rastreados: **5065**. De ellos, **101** son documentación de nivel superior (raíz, `docs/`, `labs/`, `projects/`, `matrices/`,
  `sources/`, `schemas/`, `.github/` y similares); el resto son clases, figuras, entradas de glosario, casos, guías de rol y anexos, que se generan o
  se revisan con sus propios validadores.
- Regla aplicada: un documento **vivo** debe usar el identificador local `SE-Pnn-Cnnn` y las cifras vigentes (52 partes, 624 clases, 61 guías,
  2807 conceptos); un documento **histórico** conserva sus identificadores originales y lleva un párrafo «Registro histórico» que remite a
  `docs/ID-MIGRATION.md` y a `curriculum/manifest.json`.

## 2. Clasificación de las menciones al identificador antiguo `SE-NNN`

Archivos `.md` que aún contienen `SE-NNN`: 20 en total (18 en `docs/`, `CHANGELOG.md` y `roles/README.md`; este último se corrigió durante la auditoría).

| Tipo | Documentos | Tratamiento |
|---|---|---|
| Registro histórico fechado | `CHANGELOG.md`, ADR-003 a ADR-008, `docs/ID-MIGRATION.md`, `docs/PART-EXECUTION-TRACKER.md`, auditorías de cobertura y de expansión empresarial | se conservan tal como se escribieron; cada uno lleva el párrafo «Registro histórico» |
| Plan maestro | `docs/MASTER-CURRICULUM-IMPLEMENTATION-PLAN.md` | conserva los identificadores del plan; el validador los resuelve contra el manifiesto |
| Informes de migración | `docs/migracion-curricular/*` | citan el identificador antiguo para documentar la equivalencia |
| Documentos vivos | README, ROADMAP, AGENTS, STATUS, FILE_INDEX, `docs/ARCHITECTURE.md`, `docs/PROGRAM-ARCHITECTURE.md`, `docs/PEDAGOGICAL-STANDARD.md`, `docs/ADDING-A-PART.md`, `docs/APPS.md`, `docs/PDF.md`, `docs/FIGURE-REDESIGN-GUIDE.md`, `docs/COVERAGE-MATRIX.md`, `casos/GUIDE.md`, `roles/README.md` | actualizados al identificador local y a las cifras vigentes |

## 3. Hallazgos corregidos durante la auditoría

1. `roles/README.md` decía «51 partes (`SE-001`–`SE-612`)»; ahora cita 52 partes, 624 clases y el rango `SE-P00-C001` a `SE-P51-C012`.
2. `casos/GUIDE.md` conservaba «612 clases y 51 partes» y la forma `SE-nnn`; ahora usa 624, 52 y `SE-Pnn-Cnnn`.
3. `docs/ADDING-A-PART.md` describía el procedimiento global antiguo; se reescribió para el modelo de manifiesto (alta de bloque, de clase, de rol).
4. Las cuentas «47 guías» y «2793 conceptos» persistían en `README.md`, `STATUS.md`, `FILE_INDEX.md`, `.github/repository-metadata.json` y
   `docs/PUBLICATION-PLAN.md`; ahora dicen 61 y 2807.
5. Los generadores de `README`, `STATUS` y los conteos del glosario se regeneraron desde las fuentes; `build_phase2.py --check` pasa.
6. Doce citas hacia clases de bloques posteriores se marcaron como anticipo («más adelante en el programa»), y una clase dejó de exigir como
   prerrequisito un contenido posterior.

## 4. Menciones vigentes que se conservan a propósito

- `README.md`, `STATUS.md`, `docs/PDF.md` y `docs/APPS.md` siguen diciendo **612 clases y 47 guías** al describir los **lanzamientos ya publicados**
  (PDF `pdf-2026-12-03-94666630`, aplicaciones `v0.2.0`): son una instantánea verificada de esos activos, no del estado vivo. Se actualizarán al
  regenerar y publicar los activos.
- El plan maestro y el rastreador de partes conservan sus cifras históricas por la misma razón.

## 5. Lo que esta auditoría no cubre

- No se revisó el texto de las 624 clases más allá de comprobar que son idénticas, tras normalizar identificadores, a las de la etiqueta de
  respaldo (614 idénticas y 10 con notas de anticipo; ver `INFORME-MIGRACION-CURRICULAR.md`).
- Los PDF y las aplicaciones publicados no se abrieron de nuevo ni se regeneraron.
- La coherencia de `llms.txt`, `catalog.json` y `curriculum.yaml` está cubierta por `validate_repository.py`; no se hizo una lectura editorial
  adicional de esos archivos.
