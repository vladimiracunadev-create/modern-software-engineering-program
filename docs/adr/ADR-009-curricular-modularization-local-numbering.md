# ADR-009 — Modularización curricular, numeración local y evolución independiente de bloques

- Estado: **aceptada** (2026-12-23). Fusionada a `main` en `80215e5bd` con `Validate` y `Security` en verde; el flujo `Pages` falló en esa
  fusión por contar las redirecciones de identificadores antiguos como páginas y se corrigió en un commit posterior.
- Sustituye parcialmente, **cuando se acepte**, a [ADR-007](ADR-007-pedagogical-renumbering-and-new-parts.md) en lo que
  fija la identidad de una clase por su número global (`new = 12 * parte + posición`) y la forma «12 clases por parte».
  Conserva de ADR-007 el orden pedagógico vigente, las Partes 34 y 42 reservadas y el mapa histórico `docs/ID-MIGRATION.*`.
  Conserva de [ADR-008](ADR-008-enterprise-solutions-and-statistical-architecture-expansion.md) la planificación de la Parte 52,
  las 14 guías de arquitectura y la profundización por bloques; solo cambian sus identificadores.
- Evidencia: [`docs/migracion-curricular/`](../migracion-curricular/) (inventario, auditoría y mapa en simulación,
  generados por `scripts/audit_curriculum.py` y `scripts/curriculum_migration_map.py`).

## Contexto y problema original

Cada clase se identifica con un número global consecutivo (`SE-001` a `SE-624`) y su bloque se deduce con aritmética
(`parte = (n - 1) // 12`). La auditoría de fase 0 midió el costo de esa decisión:

- 14 scripts y pruebas derivan parte o posición con aritmética sobre el total fijo, y 11 archivos reconocen solo `SE-NNN`.
- Insertar una clase al principio de un bloque obliga a renumerar todas las siguientes y a reescribir cientos de miles de
  referencias (`site/` 124.832 ocurrencias, `glosario/` 45.069, `classes/` 15.352, `content/` 12.162, `roles/` 4.819, `docs/` 4.166).
- La numeración ya cambió una vez (ADR-007) y **312 identificadores de la época anterior designan hoy otra clase**: un mismo texto
  `SE-577` fue «WebAssembly y WASI» y hoy es «Anatomía de un harness». El identificador no basta sin su versión.
- «Exactamente 12 clases por parte» es una regla del generador, no una necesidad pedagógica: la Parte 34 ya tiene 11 clases
  nucleares más un taller que une taller y proyecto.

## Arquitectura anterior

Programa → 52 partes de 12 clases → clase `SE-NNN`. La posición, el bloque y la identidad coinciden en un solo número.

## Arquitectura nueva

Programa → etapa (A–H) → **bloque** (la parte actual, conservando nombre y carpeta) → clase → secciones, recursos,
laboratorios, evaluaciones y evidencias. Cada bloque tiene su propia numeración y cualquier cantidad justificada de clases.

### Modelo de identidad

| Campo | Qué es | ¿Cambia? |
|---|---|---|
| `uid` | `cls-` + 12 hex. Identidad permanente de la clase | **nunca** |
| `new_id` / `display_code` | `SE-P<bloque>-C<n>`, p. ej. `SE-P01-C003`. Número visible dentro del bloque | si se reordena |
| `block_id`, `stage_id` | pertenencia, consultada en el manifiesto, no calculada | si se traslada |
| `position` | orden pedagógico en el bloque (separado del número visible) | si se reordena |
| `legacy_ids` | alias con versión: `v3` (ADR-007) y `v2` (anterior) | solo se agregan |
| `canonical_path`, `legacy_paths` | ruta vigente y rutas que redirigen | la vigente puede cambiar |
| `status`, `content_version` | desarrollada, planificada, en revisión; versión del contenido | sí |

El UID se asigna una vez (`sha256(espacio de nombres + id v3)`, 12 hex) y desde entonces se **lee** del manifiesto, nunca se
recalcula; un mapa existente tiene prioridad sobre la fórmula. Las referencias internas persistentes (prerrequisitos, roles,
glosario, matrices) deben usar el UID o el resolvedor central, no el número visible.

### Modelo de ordenamiento

El manifiesto lista las clases de cada bloque en orden; `position` y el número visible se derivan de esa lista. Insertar una
clase al principio de un bloque cambia los números visibles **solo de ese bloque** (y sus alias quedan registrados); los demás
bloques, sus UID y sus rutas permanentes no cambian. Los totales (clases, horas, desarrolladas, planificadas) se calculan.

### Modelo de migración

1. Etiqueta Git de respaldo `pre-reestructuracion-2026-12-23` y rama `reestructuracion-curricular`; `main` no cambia hasta el final.
2. Mapa en simulación (hecho en fase 3): UID, identificador nuevo, bloque, posición, rutas, URL, motivo y estado por clase, con
   detección de colisiones (UID, identificador, ruta y URL repetidos: ninguno).
3. Migración de fuentes y generadores detrás de un **resolvedor central** de referencias que acepta `SE-NNN` (v3), identificadores v2
   con su versión, `SE-P..-C...` y UID.
4. Redirecciones: cada URL histórica sigue respondiendo. Si un alias v2 coincide con otra clase v3 (los 312 casos), la página
   muestra ambas opciones con su época en lugar de elegir una.
5. Comprobación de contenido: el texto, las figuras y los experimentos de cada clase se comparan antes y después de migrar.

### Compatibilidad histórica

`docs/ID-MIGRATION.*` y `site/legacy/` no se sobrescriben. Los releases de PDF y de apps ya publicados conservan sus
identificadores `SE-NNN`; el PDF y las apps se regeneran con el nuevo modelo solo después de verificarlos, y no antes.

## Alternativas consideradas

- **Mantener `SE-NNN` y reservar rangos por bloque** (p. ej. 1000 por bloque): evita renumerar, pero conserva una identidad
  derivable de un total y obliga a decidir hoy el tamaño máximo de cada bloque.
- **Solo UID opacos, sin número visible**: máxima estabilidad, pero ilegible para quien cita una clase.
- **Identificador jerárquico sin UID** (modelo de Psicología): legible, pero cambia al reordenar, justo lo que se quiere evitar.
- **Elegida**: identificador jerárquico legible **más** UID permanente, con alias versionados.

## Reordenamiento pedagógico

La auditoría de fase 1 marcó 58 prerrequisitos de clase hacia clases posteriores y 15 citas hacia partes posteriores. Leídos uno
por uno: 4 son adelantos (SE-012, SE-024, SE-416 y SE-505) y los demás apuntan a siete bloques. **Decisión (2026-12-23):** se
reordena la presentación de los bloques 23, 26, 28, 30, 34, 37 y 45; las dependencias hacia atrás bajan de 68 a 5. Detalle,
orden y límites en [`ORDEN-BLOQUES.md`](../migracion-curricular/ORDEN-BLOQUES.md).

- El orden de presentación es un dato del manifiesto, independiente de la etapa: cada bloque conserva su etapa, su UID y su ruta.
- Una cita aislada (peso 1) no mueve un bloque: las cinco que persisten (bloque 26 hacia 36, 41, 43 y 45; bloque 28 hacia 45)
  y SE-313, SE-320, SE-322 y SE-343 se corrigen en la clase como prerrequisito externo o lectura previa explícita.
- El orden se **aplica** a la navegación en la fase 6; hasta entonces `main` y la rama siguen el número de bloque.

## Consecuencias

- Añadir clases a un bloque deja de exigir editar contadores y scripts fundamentales.
- Se retiran los límites implícitos (45 partes, 540 clases, 12 por parte, `SE-NNN` único) de generadores, validadores y esquema.
- Costo alto de migración: cambian rutas, URL, navegación, roles, glosario, PDF y apps; se hace por fases y con pruebas.

## Riesgos y mitigación

| Riesgo | Mitigación |
|---|---|
| Enlaces rotos al cambiar rutas | resolvedor central, redirecciones y validación de enlaces antes de publicar |
| Ambigüedad entre épocas (312 alias reutilizados) | alias con versión y página de desambiguación |
| Reemplazos globales de texto sin contexto | reescritura guiada por el resolvedor, con lista explícita de excepciones históricas |
| Releases publicados quedan con ids antiguos | no se tocan; el mapa permite traducir |
| Rama larga que diverge de `main` | integraciones frecuentes desde `main` y una sola fusión final con CI verde |

## Estrategia de reversión

Antes de la fusión: descartar la rama; `main` y la etiqueta `pre-reestructuracion-2026-12-23` no cambian. Después de la fusión:
`git revert` del commit de fusión (no se reescribe historia) y regeneración desde las fuentes anteriores.

## Qué no cambia

Las clases, su contenido, las figuras, los experimentos, las licencias, los roles y las entradas del glosario se conservan.

## Deuda reconocida tras la fusión (2026-12-23)

Esta decisión cambió la **identidad y la numeración**, no el **dimensionado pedagógico** de los bloques. Queda pendiente, y no debe darse por hecho:

1. **Tamaño de los bloques.** Los 52 bloques siguen teniendo 12 clases porque así venían, no porque cada tema lo pida. Falta un diagnóstico por
   bloque (qué falta, qué sobra) y escribir las clases nuevas completas, con revisión cualitativa. El modelo ya lo admite sin renumerar.
2. **Glosarios.** Las treinta vistas son proyecciones léxicas sobre los conceptos que el programa ya define y varias quedan cortas (metodologías,
   autores, estándares). No se estudió cómo resolvieron los glosarios los repositorios hermanos de Derecho y Psicología; hacerlo es la base para rehacerlas.
3. **Visuales.** Las vistas del glosario, el mapa de bloques, las rutas por rol y las comparaciones aún no tienen figuras SVG.
4. **PDF y aplicaciones.** No se regeneraron; los lanzamientos vigentes describen 612 clases y 47 guías.

## Enmienda del 2026-12-23: códigos consecutivos en el orden pedagógico

Al ampliar los bloques 19 y 20 se dio a las clases nuevas «el siguiente número libre» y el taller y el proyecto pasaron a
`position` 15 y 16, de modo que la lectura saltaba de `C010` a `C013`. Eso contradice el modelo de ordenamiento de esta ADR
(«el número visible se deriva de esa lista») y obliga a explicar un salto sin sentido pedagógico. Queda establecido:

- el código visible de una clase es su número en el orden pedagógico del bloque, sin huecos: `SE-Pnn-Cnnn` con `nnn = position`;
- al insertar clases, las siguientes del bloque (en la práctica, el taller y el proyecto que cierran) cambian de código; lo hace
  `scripts/renumber_block.py`, que actualiza el manifiesto, renombra archivos y figuras y reescribe las citas escritas a mano;
- el `uid` y los alias `SE-nnn` no cambian; los códigos locales anteriores a la enmienda solo existieron durante un día y no
  se registran como alias.

Mapa aplicado el 2026-12-23: bloque 19, `C013`→`C011`, `C014`→`C012`, `C015`→`C013`, `C016`→`C014`, taller `C011`→`C015`,
proyecto `C012`→`C016`; bloque 20, `C013`→`C011`, `C014`→`C012`, `C015`→`C013`, `C016`→`C014`, `C017`→`C015`, taller
`C011`→`C016`, proyecto `C012`→`C017`.
