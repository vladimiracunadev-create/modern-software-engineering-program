# Arquitectura del programa profesional

Estado: **fases 3 y 4 en reconstrucción cualitativa** · Línea base: **2026-09-30**

## Propósito

La suite forma a una persona para descubrir, especificar, construir, verificar,
entregar, operar, recuperar y evolucionar productos de software. No es un catálogo
de tecnologías ni un conjunto de textos desconectados: cada clase debe producir una
decisión, práctica o evidencia reutilizable en un producto.

## Escala canónica

`curriculum.yaml` es la vista generada del programa y `catalog.json` publica sus
conteos actuales. La fuente editable está en `scripts/build_program_blueprint.py`.

| Elemento | Cantidad | Evidencia disponible |
| --- | ---: | --- |
| Etapas | 8 | especificadas |
| Partes | 51 desarrolladas | calculadas desde `content/part-NN/` (ver `STATUS.md`) |
| Clases | 654 desarrolladas | al 2026-12-23, `SE-P00-C001`–`SE-P51-C012` más la ampliación de los bloques 05, 19, 20, 29, 32, 38 y 41 (52 bloques con numeración local, ADR-009), a falta de revisión editorial humana independiente |
| Clases por parte | 12 | 10 núcleo + taller + proyecto |
| Horas estimadas | 2.754 de las partes desarrolladas | 54 por parte; sujetas a validación al construir contenido |

Las cifras no significan que las clases estén escritas. Las afirmaciones sobre una
clase —contenido desarrollado, práctica ejecutada, pruebas realizadas, integración u
operación— solo se publican cuando existe la evidencia correspondiente.

El alcance vigente es de 654 posiciones de clase en 52 partes ([`ADR-004`](adr/ADR-004-expand-to-540-class-scope.md) llevó el alcance a 540,
[`ADR-006`](adr/ADR-006-extend-program-parts-45-48-and-roles.md) a 588 y
[`ADR-007`](adr/ADR-007-pedagogical-renumbering-and-new-parts.md) ordenó las partes en secuencia pedagógica y
reservó la 34 y la 42, y [`ADR-008`](adr/ADR-008-enterprise-solutions-and-statistical-architecture-expansion.md) añadió la Parte 51); 480 fue la línea base original
([`ADR-003`](adr/ADR-003-reconcile-480-baseline-with-progressive-expansion.md)). Los identificadores anteriores al
2026-11-23 se traducen con [`ID-MIGRATION.md`](ID-MIGRATION.md).
No se agregan clases para cumplir una cuota: la expansión solo procede cuando una brecha
demuestra una competencia, evidencia y secuencia propias.

## Ocho etapas

```mermaid
flowchart LR
    A["A · Fundamentos"] --> B["B · Programación"]
    B --> C["C · Producto y SPEC"]
    C --> D["D · Superficies"]
    D --> E["E · Arquitectura y datos"]
    E --> F["F · Calidad y entrega"]
    F --> G["G · Operación y liderazgo"]
    G --> H["H · IA y agentes"]
    H --> P["Producto operable y defendible"]
```

1. **Fundamentos de la profesión:** disciplina, computadores, sistemas operativos,
   redes y resolución de problemas.
2. **Programación y construcción:** fundamentos, paradigmas, algoritmos, entornos,
   paquetes y automatización.
3. **Producto, requisitos y especificación:** descubrimiento, economía, requisitos,
   contratos, UX, procesos, colaboración y documentación.
4. **Superficies y formas de software:** CLI, web, backend, móvil, escritorio,
   embedded, IoT y dominios especializados.
5. **Diseño, arquitectura, datos e integración:** patrones, arquitectura, datos,
   eventos, distribución y cloud.
6. **Calidad, seguridad y entrega:** pruebas, calidad, resiliencia, seguridad,
   supply chain y CI/CD.
7. **Operación, evolución y liderazgo:** observabilidad, SRE, incidentes, legacy,
   gestión y práctica profesional.
8. **Ingeniería nativa con IA:** asistencia, contexto, evaluaciones, SPEC, agentes,
   MCP, multiagente, seguridad y gobernanza.

La secuencia numérica es la de estudio (ADR-007). Cada etapa ocupa un tramo contiguo de partes:

| Etapa | Partes | Contenido |
| --- | --- | --- |
| A · Fundamentos de la profesión | 00–04 | disciplina, computador, sistemas operativos, redes y pensamiento computacional |
| B · Programación y construcción | 05–09 | fundamentos, paradigmas, estructuras, herramientas y paquetes |
| C · Producto, requisitos y especificación | 10–17 | descubrimiento, economía, requisitos, contratos, UX, procesos, Git y documentación |
| D · Superficies y formas de software | 18–24 | CLI, web, backend, móvil, embedded, runtimes modernos y dominios especializados |
| E · Diseño, arquitectura, datos e integración | 25–34 | diseño, patrones, arquitectura, estilos, datos, integración, concurrencia, cloud y SaaS (34) |
| F · Calidad, seguridad y entrega | 35–40 | pruebas, calidad, sistemas críticos, seguridad, supply chain y CI/CD |
| G · Operación, evolución y liderazgo | 41–44 | observabilidad y SRE, caos (42), legacy y liderazgo |
| H · Ingeniería nativa con IA | 45–50 | metodologías, asistencia por IA, SPEC y agentes, harness, patrones agénticos y ML en producción |

## Contrato de una parte

Cada parte contiene doce clases:

- clases 1–10: conceptos y prácticas nucleares;
- clase 11: taller de diagnóstico o integración;
- clase 12: proyecto que produce evidencia de portafolio.

Una parte define prerrequisitos, competencias, proyecto, fuentes y criterio de
salida. Su proyecto debe reutilizar al menos dos clases anteriores y alimentar un
producto persistente del programa.

## Contrato de una clase

Una clase construida debe contener:

1. metadatos y prerrequisitos;
2. problema auténtico y objetivos observables;
3. conceptos con límites y vocabulario;
4. explicación y decisiones profesionales;
5. ejemplo mínimo y ejemplo aplicado;
6. práctica guiada;
7. tres ejercicios graduados;
8. fallo controlado y diagnóstico;
9. archivos clave y mapa del entorno;
10. seguridad, privacidad, accesibilidad y ética aplicables;
11. reto de transferencia;
12. autoevaluación y evidencia de portafolio;
13. fuentes primarias u oficiales con fecha;
14. límites honestos y siguiente paso.

La presencia mecánica de estos encabezados no basta. La revisión cualitativa y el
gate de aprobación están definidos en
[`PEDAGOGICAL-STANDARD.md`](PEDAGOGICAL-STANDARD.md).

Cuando exista código, la carpeta de clase podrá incorporar `starter/`, `solution/`,
`examples/`, `exercises/`, `tests/`, `fixtures/` y `evidence/`. Una clase conceptual
debe aportar una actividad verificable en lugar de código artificial.

## Evidencia por tipo de afirmación

- **Contenido desarrollado:** explicación completa, práctica, ejercicios, fuentes y
  revisión cualitativa de todos los temas anunciados.
- **Práctica ejecutada:** entorno y versiones identificados, comando o procedimiento,
  resultado observado, limpieza y recuperación.
- **Comportamiento probado:** comprobaciones automáticas o rúbrica aplicada con sus
  resultados conservados.
- **Integración demostrada:** el artefacto participa en el producto transversal y se
  verifican sus contratos con los componentes vecinos.
- **Operación demostrada:** telemetría, recuperación y runbook ensayados cuando el
  sistema o proyecto lo requiere.

Estas expresiones describen evidencia, no forman una escala ni una etiqueta por clase.

## Entornos soportados

El núcleo documental es multiplataforma. Cada práctica declara su compatibilidad
real con Windows, macOS y Linux. Cuando la portabilidad nativa no sea razonable,
debe ofrecerse una ruta reproducible mediante contenedor, Dev Container, WSL o
simulación, sin afirmar que una ruta no ejecutada está soportada.

## Productos persistentes

Se mantienen seis dominios: educación, comercio, finanzas, plataforma social,
control de agentes y suite familiar privada. Cada etapa introduce versiones nuevas,
fallos y decisiones sobre los mismos dominios para mostrar evolución, no ejercicios
aislados.

## Superficie de anexos profesionales

`anexos/` es una superficie de consulta transversal situada entre el currículo y los casos de estudio. Sus
unidades no son clases, partes ni roles: explican decisiones profesionales recurrentes sobre licencias,
versiones, economía, arquitecturas, niveles de servicio y privacidad sin modificar los conteos curriculares.
`scripts/validate_annexes.py` exige además las fichas por licencia, por estado de madurez y por arquitectura. Cada anexo desarrolla un escenario
conductor, mecanismos y límites, práctica guiada, ejercicios graduados, criterios de aceptación, fuentes
verificables y al menos cuatro figuras SVG con interpretación y límites de lectura.

El registro único es `scripts/annexes_data.py`; `scripts/build_annexes.py` genera `anexos/README.md` y
`site/anexos/`, `scripts/figures_annexes.py` genera las figuras y `scripts/validate_annexes.py` aplica el
contrato estructural. El portal, los paquetes offline y `scripts/build_pdf.py` consumen esa misma salida para
evitar superficies divergentes.

## Superficie de casos de estudio

Además de partes, clases y roles, el programa mantiene una superficie propia de **casos de estudio**
(`casos/`): dos páginas especiales (plataformas exitosas y plataformas y sistemas que fallaron) y un archivo por
caso, con esquema único y figuras propias (`scripts/figures_case_<slug>.py`). No son clases ni roles, no
crean partes y no alteran la escala de clases y partes. Su contrato está en
[`casos/GUIDE.md`](../casos/GUIDE.md); `scripts/build_cases.py` genera las páginas y `scripts/validate_cases.py`
las valida en la CI.

## Superficie del glosario

El programa mantiene también una superficie propia de **glosario** (`glosario/`): una entrada por concepto
(`glosario/entradas/<letra>/<slug>.md`), un inventario (`glosario/INVENTARIO.md`), índices alfabéticos y por familias y
las páginas del portal con búsqueda (`site/glosario/`). No son clases ni roles, no crean partes y no alteran la escala de clases y
partes. Los conceptos se extraen de `content/` y `roles/` con `scripts/glossary_data.py`; el texto compuesto de cada entrada
(`scripts/glossary_compose.py`) cita lo que las clases ya enseñan, y el texto escrito a mano vive en `glosario/curado/`.
`scripts/build_glossary.py` genera las páginas y `scripts/validate_glossary.py` las valida en la CI. Las clases publicadas
cierran con un bloque «Glosario» que enlaza sus conceptos a las entradas, de modo que el vínculo es en ambos sentidos.

## Criterio de término de la expansión

La expansión no termina al crear carpetas. Requiere las 654 clases completas, fuentes
resueltas, ejercicios, entornos documentados, proyectos integrados, portal navegable,
validación automática, accesibilidad y una declaración verificable de lo ejecutado.

Al completar esa base —o cuando construirla revele una brecha indivisible— se repite
la [auditoría de cobertura](PROGRAM-COVERAGE-AUDIT-2026-10-06.md). Solo entonces se
decide si el siguiente incremento necesita clases nuevas en un bloque o un bloque nuevo.
