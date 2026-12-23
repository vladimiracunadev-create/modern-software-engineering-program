# Informe de migración curricular

Informe final de la reestructuración curricular (ADR-009), rama `reestructuracion-curricular`. Todas las cifras de este documento se midieron
sobre el repositorio en la fecha indicada; lo que no se ejecutó se declara en la sección «Lo que no se hizo».

Fecha de las mediciones: 2026-12-23. Punto de partida recuperable: etiqueta `pre-reestructuracion-2026-12-23`.

## 1. Estado inicial y final

| Aspecto | Inicial (etiqueta de respaldo) | Final (rama) |
|---|---|---|
| Identificador de clase | `SE-001` a `SE-624`, global y fijo | `SE-Pnn-Cnnn` local por bloque, más `uid` permanente (`cls-` y 12 hexadecimales) |
| Fuente canónica del currículo | varios archivos con totales fijos | `curriculum/manifest.json` y `scripts/curriculum_manifest.py` |
| Clases | 624 desarrolladas en 52 bloques | 624 desarrolladas en 52 bloques (ninguna perdida) |
| Dependencia de un total global | 14 scripts derivaban parte o posición con aritmética sobre el total | ninguna; el esquema no impone límites globales |
| Orden de presentación | por número de bloque | orden aprobado (7 bloques reubicados); dependencias hacia bloques posteriores: 68 → 5 |
| Guías de rol | 47 | 61 (14 de arquitectura de ADR-008) |
| Conceptos del glosario | 2793 | 2807 |
| Vistas del glosario | índice alfabético y familias | 30 vistas y 30 pares comparados |
| Identificadores históricos | solo en `ID-MIGRATION` | alias versionados (`v2`, `v3`) resueltos por un resolvedor central; 312 alias ambiguos resueltos por época |

## 2. Clases preservadas, reordenadas, trasladadas y nuevas

- **Preservadas: 624 de 624.** Se compararon los 624 archivos de clase de la etiqueta de respaldo con los actuales tras normalizar los
  identificadores: 614 son idénticos palabra por palabra y 10 difieren en 7 a 27 palabras (las clases `SE-279`, `SE-288`, `SE-340`, `SE-343`,
  `SE-409`, `SE-410`, `SE-411`, `SE-417`, `SE-418` y `SE-420` de la numeración anterior). La diferencia son las 12 notas «más adelante en el
  programa» que marcan como anticipo una cita a un bloque posterior y el reajuste de un prerrequisito en `SE-P28-C007`.
- **Reordenadas:** 7 bloques cambian de lugar en la presentación (23, 26, 28, 30, 34, 37 y 45). Conservan su identidad, su ruta y su contenido.
- **Trasladadas:** 0 clases cambian de bloque.
- **Nuevas realmente desarrolladas:** 0. Esta intervención reestructura; no añade clases.
- **Bloques:** 52 bloques de 12 clases cada uno. El modelo admite tamaños variables, bloques nuevos y reordenamientos sin renumerar
  (pruebas de escalabilidad en `tests/test_curriculum_scalability.py`).

## 3. Cambios de arquitectura

1. `curriculum/manifest.json` es la única fuente del currículo; el resto se deriva (ADR-009).
2. Cada clase tiene un `uid` permanente derivado con SHA-256 de su identidad histórica, un código local `SE-Pnn-Cnnn` y alias versionados.
3. La navegación es dentro del bloque, con pseudo-vecinos de bloque en los extremos (`scripts/curriculum_nav.py`).
4. El portal genera 638 páginas de redirección desde las rutas `SE-nnn.html` antiguas a las nuevas.
5. El esquema JSON de currículo no fija totales; exige patrón de identificador y de `uid`.
6. La generación (`build_*`, `validate_*`) lee del manifiesto; los scripts de renumeración histórica quedan marcados como históricos.

## 4. Roles, glosarios y documentos

- **Roles existentes actualizados:** las 47 guías enlazan los códigos nuevos.
- **Roles nuevos (14):** Enterprise, Business, Application, Technology, Infrastructure, Data, Integration, Security, Cloud, Cloud Solutions,
  Information, Digital Transformation, Systems y Platform Architect. Cada guía supera 2200 palabras, enlaza al menos 15 clases reales y lleva dos
  figuras, y su fuente es verificable en `scripts/role_profiles.py`.
- **Glosarios:** las entradas existentes se conservan; se añaron 14 conceptos (uno por rol nuevo). Las treinta vistas (`glosario/vistas/`) son
  proyecciones deterministas de la misma base y las 30 comparaciones están en `glosario/comparaciones.json`.
- **Documentos actualizados:** 43 archivos de documentación de nivel superior y `docs/`, incluidos README, ROADMAP, AGENTS, STATUS, CHANGELOG,
  ADR-003 a ADR-009, `ADDING-A-PART`, `PROGRAM-ARCHITECTURE` y `PEDAGOGICAL-STANDARD`. Los registros históricos conservan sus identificadores
  originales con un párrafo «Registro histórico».
- **Scripts:** 208 archivos de `scripts/` cambiados y 8 nuevos (`curriculum_manifest`, `curriculum_nav`, `curriculum_migration_map`,
  `audit_curriculum`, `audit_block_order`, `migrate_class_ids`, `verify_migration`, `glossary_views`).
- **Pruebas agregadas:** `test_curriculum_scalability` (9), `test_migration_map` y 4 pruebas de vistas del glosario; el resto de las pruebas se
  adaptó al modelo sin debilitar sus aserciones (solo la prueba de PDF pasó de igualdad a «no mayor que lo publicado» para guías de rol, porque
  el PDF publicado es una instantánea anterior).

## 5. Referencias históricas y enlaces

- Alias históricos migrados: 312 identificadores `v2` reutilizados por clases distintas hoy se resuelven por época; el mapa completo está en
  `MAPA-MIGRACION-CURRICULAR.json` y `.csv`.
- Enlaces internos: `validate_site.py` y `validate_repository.py` terminan sin enlaces rotos; ver el informe de validación.

## 6. Procedimiento de recuperación

1. Los 11 commits de la rama son revisables uno a uno; la rama está publicada en el remoto.
2. La etiqueta `pre-reestructuracion-2026-12-23` restaura el estado anterior completo.
3. No se reescribió historia ni se hizo fusión forzada.

## 7. Lo que no se hizo (y por qué)

- **PDF y aplicaciones no se regeneraron ni se publicaron.** Los lanzamientos vigentes (PDF `pdf-2026-12-03-94666630` y aplicaciones `v0.2.0`)
  siguen describiendo 612 clases y 47 guías. Publicarlos exige una decisión explícita; las herramientas de construcción ya contemplan el modelo
  nuevo y las pruebas de herramientas pasan.
- **La fusión a `main` queda pendiente de aprobación** y de un CI verde de la rama completa.
- **No hay revisión humana de las 14 guías nuevas ni de las 30 comparaciones.** Pasan los validadores estructurales; la revisión por una persona
  experta no existe y no se afirma.
- Las vistas de patrones, antipatrones, metodologías y tecnologías reflejan los conceptos que el programa ya define (por ejemplo, `TDD` no es
  un concepto independiente del inventario y por eso no aparece en la vista de metodologías); ampliarlas es trabajo editorial futuro.

## 8. Recomendaciones de mantenimiento

1. Añadir clases o bloques solo mediante `curriculum/manifest.json` (ver `docs/ADDING-A-PART.md`); nunca renumerar.
2. Ejecutar `python scripts/curriculum_manifest.py --check` y `python scripts/verify_migration.py` antes de cada fusión.
3. Regenerar PDF y aplicaciones cuando se decida publicar, con las cifras nuevas (624 clases, 61 guías, 2807 conceptos).
4. Revisar editorialmente las vistas de glosario cuando crezca el inventario.
