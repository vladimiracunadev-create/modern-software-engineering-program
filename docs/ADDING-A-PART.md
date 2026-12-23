# Cómo desarrollar una parte reservada (Partes 34 y 42)

Procedimiento operativo derivado de [ADR-005](adr/ADR-005-publish-parts-40-44-from-content.md),
[ADR-006](adr/ADR-006-extend-program-parts-45-48-and-roles.md) y
[ADR-007](adr/ADR-007-pedagogical-renumbering-and-new-parts.md). Una parte entra en el
programa cuando existe su contenido completo; no hay que editar constantes, contadores ni
tablas compartidas. Antes de empezar, lee `AGENTS.md`,
[`PEDAGOGICAL-STANDARD.md`](PEDAGOGICAL-STANDARD.md) y la nota de traspaso de la parte
anterior si existe. Las citas anteriores al 2026-11-23 usan la numeración histórica: el mapa
está en [`ID-MIGRATION.md`](ID-MIGRATION.md).

## Qué define el programa y qué lo cumple

- **Un manifiesto canónico.** `curriculum/manifest.json` define etapas, bloques y clases
  ([ADR-009](adr/ADR-009-curricular-modularization-local-numbering.md)). Cada clase tiene un
  `uid` permanente (`cls-` y 12 hexadecimales), un código local `SE-Pnn-Cnnn` (bloque y número
  dentro del bloque) y una posición editable. Un bloque puede tener cualquier número de clases:
  no existe ya la regla `12 × parte + posición` ni un total global del que dependa nada.
  Para añadir una clase a un bloque: `scripts/manifest_add_class.py` la registra en su posición pedagógica y
  `scripts/renumber_block.py --block NN --apply` deja los códigos consecutivos (el código es el número de la
  clase en el orden del bloque, sin huecos; el `uid` y los alias no cambian; enmienda del 2026-12-23 a ADR-009). Solo
  entonces se escribe `content/part-NN/<código>.md`. Un bloque
  nuevo recibe el siguiente identificador de bloque y su lugar en el orden de presentación
  (`order`); reordenar bloques no cambia ningún código. Los identificadores antiguos viven como
  alias versionados (`v2` y `v3`) y se resuelven con `scripts/curriculum_manifest.py`.
- **Títulos.** El primer encabezado de cada clase debe ser exactamente
  `# SE-Pnn-Cnnn — <título del manifiesto>`; si un título necesita cambiar, se cambia en el
  manifiesto (un solo lugar) con un ADR si el cambio es de fondo, y se regenera.
- **Estado derivado.** Un bloque está desarrollado si existen `content/part-NN/README.md`
  y un `content/part-NN/SE-Pnn-Cnnn.md` por cada clase del manifiesto. Con menos, sigue
  planificado (y el validador avisa si el contenido está a medias). Mientras un bloque esté planificado, no
  rompe nada: la navegación anterior/siguiente se resuelve dentro de cada bloque y entre bloques
  contiguos en el orden de presentación.

Cada clase debe llevar las dieciséis secciones del contrato (`REQUIRED_CLASS_SECTIONS` en
`scripts/build_phase2.py`: Prerrequisitos, Problema auténtico, … Fuentes, Límites y siguiente
paso); `validate_class_contracts.py` lo exige. El modelo de profundidad y forma es
`content/part-47/`.

## Archivos que añade cada parte (y solo esos)

| Ruta | Contenido |
| --- | --- |
| `content/part-NN/README.md` | guía de la parte (con «Evidencia medida y límites») |
| `content/part-NN/SE-Pnn-Cnnn.md` (una por clase del manifiesto) | clases íntegras; figuras con la ruta relativa `figures/<archivo>.svg` |
| `content/part-NN/part.json` | `{"sources": ["ID", …], "extra_sources": [{…}]}`: fuentes iniciales de la parte; `extra_sources` usa el formato de `sources/baseline.json` (`id`, `title`, `authority`, `url`, `status`, `used_for`) y sirve para fuentes que no están en la línea base |
| `scripts/figures_partNN_a.py`, `_b.py` | diccionario `FIGURES` (nombre de archivo → constructor); tres figuras por clase |
| `scripts/experiments_partNN_*.py` | experimentos reproducibles (semilla fija o mediciones reales) |
| `content/part-NN/figures/*.svg` | las genera `build_figures.py`; no se escriben a mano |
| bloques `mermaid` dentro de la parte y de las clases | fuente editable de los diagramas; se publican solos como SVG (ver abajo) |
| `roles/<rol>.md` y su perfil | solo si la parte crea un rol (ver abajo) |

Además, en archivos compartidos y **solo en sus propias líneas**:

- `docs/PART-EXECUTION-TRACKER.md`: una fila de la parte (hash del commit con CI verde).
- `CHANGELOG.md`: una entrada al inicio.
- `docs/MASTER-CURRICULUM-IMPLEMENTATION-PLAN.md`: cambiar `[ ]` por `[x]` en las
  casillas de la parte (el plan conserva la numeración v3 como registro fechado) (el validador exige `[x]` si y solo si existe el contenido).

No se editan `README.md`, `ROADMAP.md`, `STATUS.md`, `classes/`, `site/`, `catalog.json`,
`curriculum.yaml` ni los scripts de generación o validación: se regeneran.
`tests/test_figures.py` y `tests/test_navigation_gaps.py` ya incluyen automáticamente toda
parte desarrollada.

## Diagramas Mermaid: se escriben en Markdown y se publican como figura

El mapa conceptual de cada clase, el diagrama de la parte y los de las guías de rol se
escriben como bloque `mermaid` en la fuente (`content/part-NN/…`): esa es la **fuente
editable** y no se sustituye. En la publicación (`classes/`, `roles/` y el portal en
`site/`) cada bloque se reemplaza por una imagen SVG dibujada por
`scripts/mermaid_render.py` con la tipografía, los colores y las formas de
`scripts/figure_kit.py`; no hay JavaScript en el navegador ni dependencias externas.
No se ejecuta nada aparte: `build_phase2.py`, `build_phase3.py`, `build_phase4.py` y
`build_role_guides.py` lo aplican solos y escriben los SVG en
`site/assets/figures/mermaid-<hash>.svg` (el nombre sale del contenido del bloque, así
que no cambia mientras el diagrama no cambie).

Sintaxis admitida (cualquier otra hace fallar el build en lugar de publicar un dibujo
degradado): `flowchart`/`graph` con `LR`, `RL`, `TD`, `TB` o `BT`; nodos `A[…]`, `A(…)`,
`A([…])`, `A((…))`, `A[[…]]`, `A[(…)]` y rombos `A{…}`; aristas `-->`, `---`, `-.->`,
`==>`, `<-->`, con texto (`-->|texto|`, `-- texto -->`, `-. texto .->`); cadenas
`A --> B --> C`, `A & B --> C`, `subgraph`, `classDef`/`class`/`:::`; `stateDiagram-v2`
(se dibuja con el mismo motor que los flujos, sin perder estados ni transiciones) y
`sequenceDiagram` (participantes, mensajes continuos y discontinuos, mensajes a uno
mismo y `Note over`). Reglas de escritura que mejoran el resultado:

- una etiqueta de nodo es una frase corta; las etiquetas largas se parten en líneas,
  pero un nodo de seis líneas ya no se lee: parte el diagrama en dos;
- el último arco de un ciclo (`L -->|hallazgo| A`) se dibuja como retorno discontinuo
  coral: escríbelo el último y dale una etiqueta;
- una cadena demasiado larga para el ancho de lectura se pliega en filas (serpentina) y
  un diagrama ramificado se dibuja de arriba abajo; no hace falta elegir nada;
- debajo del diagrama escribe el párrafo de lectura de siempre («El diagrama se lee
  de izquierda a derecha…»). Si falta, la publicación añade «Cómo leer el diagrama»
  generado a partir del recorrido; el texto alternativo se genera siempre solo.

`tests/test_mermaid_render.py` renderiza todos los bloques de `content/`, exige que no
quede ningún bloque ni `mermaid-source` en `classes/`, `roles/` o `site/`, que cada SVG
publicado exista y esté referenciado, que ningún texto desborde su nodo ni el `viewBox`
y que el resultado sea idéntico en dos ejecuciones. Para ver un diagrama antes de
publicar: `python scripts/mermaid_render.py content/part-NN/SE-Pnn-Cnnn.md --out <carpeta>`.

## Comandos, en este orden

```bash
python scripts/build_figures.py           # SVG de las figuras nuevas
python scripts/build_program_blueprint.py # curriculum.yaml y catalog.json
python scripts/build_phase2.py            # índices, STATUS, portal, README de estado
python scripts/build_phase3.py            # portal de clases y figuras
python scripts/build_phase4.py            # README de clase y páginas de las partes nuevas
python scripts/build_role_guides.py       # guías de rol y mapas del README
git ls-files -m | grep "figures/" | xargs -r git checkout --   # ruido de saltos de línea en Windows
```

Después se valida igual que en CI:

```bash
python scripts/validate_class_contracts.py
python scripts/validate_phase3.py
python scripts/validate_phase4.py
python scripts/validate_encoding.py
python scripts/validate_site.py
python scripts/validate_licensing.py
python scripts/validate_repository.py --strict
python -m unittest discover -s tests
npx --yes markdownlint-cli2@0.23.0 "**/*.md"
```

Los siete `--check` de CI (blueprint, fases 2–4, figuras y guías de rol) deben pasar sin
cambios pendientes. Un commit por parte; `git fetch` y rebase antes del push.

## Trabajo en paralelo y conflictos

Las partes se desarrollan en sesiones separadas. Sus archivos propios no chocan. Los
archivos generados sí cambian en cada parte (contadores y listas); si un rebase los
marca en conflicto, no se editan a mano: se toma cualquiera de las dos versiones y se
repiten los comandos de generación, y luego se añade el resultado. El tracker, el
CHANGELOG y el plan maestro solo requieren conservar ambas filas o casillas.

## Reglas para evitar falsos positivos de seguridad

- Sin rutas `/tmp` literales: usar `tempfile`.
- Sin cadenas con forma de token o clave: escribir `<TOKEN_EJEMPLO>`.
- Sin caracteres de ancho cero reales en el código fuente (Bandit B613): usar escapes.
- Alt text de figuras sin corchetes (MD039) y con las secciones
  «Cómo leer la figura» y «Dónde deja de valer».

## Partes 34 y 42: rangos y títulos fijos (ADR-007)

Estos títulos y rangos están fijados en el blueprint y no cambian sin un ADR. Las dos partes
nacieron **planificadas** y ya están desarrolladas; el mismo mecanismo sirve para cualquier
parte reservada futura: no existe en `classes/`, `site/` (salvo la página-aviso de la URL
vacante) ni en las guías de rol hasta que exista su contenido completo
(`content/part-NN/README.md` más un `SE-Pnn-Cnnn.md` por clase del manifiesto).

### Parte 34 — SaaS y plataformas de producto (`SE-P34-C001`–`SE-P34-C012`)

| Clase | Tipo | Título exacto |
| --- | --- | --- |
| `SE-P34-C001` | clase | Qué hace distinto a un producto SaaS |
| `SE-P34-C002` | clase | Aislamiento multi-inquilino y vecino ruidoso |
| `SE-P34-C003` | clase | Alta, aprovisionamiento y configuración por cliente |
| `SE-P34-C004` | clase | Suscripciones, ciclos de facturación y dunning |
| `SE-P34-C005` | clase | Medición de uso y facturación por consumo |
| `SE-P34-C006` | clase | Planes, derechos de uso y banderas de funcionalidad |
| `SE-P34-C007` | clase | Precios, empaquetado y límites por plan |
| `SE-P34-C008` | clase | Marketplaces y plataformas de dos lados |
| `SE-P34-C009` | clase | Pagos, idempotencia y conciliación |
| `SE-P34-C010` | clase | Comercio electrónico: carrito, inventario, pagos y devoluciones |
| `SE-P34-C011` | taller | SLA por nivel, soporte y operación del producto |
| `SE-P34-C012` | proyecto | Taller y proyecto integrador: producto SaaS mínimo con evidencia |

### Parte 42 — Ingeniería del caos (`SE-P42-C001`–`SE-P42-C012`)

| Clase | Tipo | Título exacto |
| --- | --- | --- |
| `SE-P42-C001` | clase | Principios de la ingeniería del caos: estado estable e hipótesis |
| `SE-P42-C002` | clase | Diseñar experimentos de fallo: alcance y radio de impacto |
| `SE-P42-C003` | clase | Inyección de fallos de red, latencia y dependencias |
| `SE-P42-C004` | clase | Fallos de recursos e infraestructura: CPU, memoria, disco y nodos |
| `SE-P42-C005` | clase | Caos en Kubernetes y en plataformas cloud |
| `SE-P42-C006` | clase | Fallos de datos y de estado: réplicas, particiones y corrupción |
| `SE-P42-C007` | clase | Game days y ejercicios de respuesta a incidentes |
| `SE-P42-C008` | clase | Caos continuo: automatización en CI/CD y en producción |
| `SE-P42-C009` | clase | Seguridad y gobernanza de los experimentos: abortar, autorizar y registrar |
| `SE-P42-C010` | clase | Aprender de los experimentos: hallazgos, métricas y mejora |
| `SE-P42-C011` | taller | Taller: ejecutar un experimento de caos acotado con criterio de aborto |
| `SE-P42-C012` | proyecto | Proyecto: programa de caos de un servicio con evidencia y remediación |


### Qué debe hacer cada sesión de contenido

- **Parte 34** (SaaS): se apoya en la tenencia y el aislamiento de la Parte 28 (estilos
  arquitectónicos), en la integración de la Parte 31, en la nube de la Parte 33, en la
  economía de producto de la Parte 11 y en la observabilidad de la Parte 41; no duplica esas
  clases: trata el producto SaaS como disciplina propia (planes, medición, facturación, ciclo
  de vida del tenant y costo de servir). Cada afirmación sobre un proveedor o una norma cita
  fuente oficial vigente.
- **Parte 42** (caos): se apoya en la resiliencia de la Parte 36, en los incidentes y los SLO de
  la Parte 41 y en la concurrencia y los sistemas distribuidos de la Parte 32. Todo
  experimento declara hipótesis, radio de impacto, criterio de aborto y datos sintéticos; no
  se prueba en sistemas ajenos ni se recomienda caos sin observabilidad previa.
- **Roles:** ADR-007 decidió dos guías nuevas, *SaaS & Product Platform Engineer* (Parte 34) y
  *Chaos Engineer* (Parte 42). Se crearon con su parte: perfil en `scripts/role_profiles.py`
  (con núcleo, flujo, decisiones, métricas, escenario, proyecto, fuentes y adyacentes), guía
  en `roles/` con más de 2.200 palabras y dos gráficos interpretables, y su nombre en las
  listas `EXTRA_ADJACENT` de los roles vecinos. Mientras una parte reservada no se
  publica, figura como contexto planificado en `PLANNED_BY_ROLE`; al publicarse,
  `build_role_guides.py` enlaza su primera, sexta y última clase sin más edición. El programa
  tiene 61 roles: los 47 anteriores, que ya incluyen los de SaaS y caos, y los 14 de arquitectura de ADR-008.
- **Ampliaciones de clases existentes** (CRDT y consenso, software verde, InnerSource):
  se hacen dentro del ID existente (`SE-P21-C008`, `SE-P32-C007`, `SE-P01-C010` y
  `SE-P16-C008`), sin renumerar ni añadir IDs.

## Referencias cruzadas

Escribe `SE-nnn` y `Parte NN` como texto normal en `content/` y en los generadores: la publicación
(`scripts/cross_references.py`, invocado por `build_phase2/3/4`, `build_cases` y `build_role_guides`) las
convierte en enlaces relativos a la clase o parte y a su página del portal, y reescribe cualquier
«Parte NN — nombre» al título oficial de `curriculum.yaml`. No enlaces a mano ni cites títulos de memoria.
`tests/test_cross_references.py` falla si una página publicada conserva una mención desnuda, inexistente
o con un nombre de parte distinto del oficial. Los documentos históricos (`docs/ID-MIGRATION*`, ADR,
`CHANGELOG.md`, tracker y `site/legacy/`) están exentos.
