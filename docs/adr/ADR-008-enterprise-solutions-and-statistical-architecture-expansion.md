# ADR-008 — Ampliar el programa con arquitectura empresarial, producción estadística y 14 perfiles de arquitectura

> **Registro histórico.** Este documento usa la numeración global `SE-NNN` vigente cuando se escribió (ADR-007 o anterior). Desde ADR-009 cada clase se identifica como `SE-Pnn-Cnnn`; la equivalencia está en [`MAPA-MIGRACION-CURRICULAR.csv`](../migracion-curricular/MAPA-MIGRACION-CURRICULAR.csv). El texto no se reescribe para conservar el registro.

- Estado: aceptada el 2026-12-22 (decisión de alcance; ningún contenido nuevo se publica con este ADR).
- Contexto: el programa vigente tiene 51 partes y 612 clases (`SE-001`–`SE-612`), 47 guías de rol,
  32 casos, 6 anexos y 2.743 conceptos de glosario. Una auditoría léxica del contenido contra el
  mandato de ampliación recibido el 2026-12-22 (resultados en
  [`ENTERPRISE-EXPANSION-AUDIT-2026-12-22.md`](../ENTERPRISE-EXPANSION-AUDIT-2026-12-22.md)) encontró:
  1. **Arquitectura empresarial ausente.** TOGAF, ArchiMate, Zachman, FEAF, ISO/IEC/IEEE 42010,
     BPMN, DMN, Structurizr y PlantUML tienen cero menciones en `content/`; C4 aparece en 6
     clases y UML en 2. Ninguna clase desarrolla mapas de capacidades, portafolios, gobierno de
     arquitectura ni `gap analysis`; solo 2 clases mencionan construir o comprar y 1 la
     dependencia de proveedor.
  2. **Producción estadística ausente.** GSBPM, GSIM, CSPA, SDMX, Survey Solutions y secreto
     estadístico tienen cero menciones. La Ley 21.719 aparece en 3 clases; las leyes 19.628 y
     21.663 en ninguna.
  3. **Perfiles de arquitectura incompletos.** De los 16 perfiles que el mandato exige, solo
     existen `software-architect.md` y `solutions-architect.md`. Faltan 14.
  4. **Herramientas y tecnologías sin cobertura propia** (cero menciones literales del término): SQL Server, Query
     Store, Extended Events, MariaDB, DuckDB, Pandas, Dagster, OpenMetadata, DataHub, Hudi,
     Trino, Docker Compose, compilaciones multi-etapa, NGINX, HAProxy, Ansible, Loki, Jaeger,
     OpenSearch, Keycloak, SIEM/SOAR/EDR/XDR, BIA, DRP, IndexedDB, Gateway API,
     PodDisruptionBudget, SOAP y WSDL.
  5. **Temas con cobertura parcial** que el mandato pide profundizar sin duplicar: estilos
     arquitectónicos (Partes 27–28), mensajería (Parte 31), APIs (Partes 13 y 20),
     modernización (Parte 43), observabilidad (Parte 41), continuidad (`SE-502`), PWA
     (Parte 19) y persistencia (Parte 29).
- Decisión:
  1. **Dos partes nuevas al final, sin renumerar nada** (como en ADR-006; los 612 IDs
     existentes no cambian), cada una con doce clases (diez de núcleo, un taller y un
     proyecto) y el contrato de `docs/PEDAGOGICAL-STANDARD.md`:
     - **Parte 51 · Arquitectura empresarial y de soluciones** — `SE-613`–`SE-624`. Fundamentos
       de arquitectura empresarial; especialidades arquitectónicas; estrategia y capacidades;
       TOGAF y ADM; BPMN y DMN; ArchiMate; AS-IS, TO-BE y transición; portafolios
       tecnológicos; arquitecturas de referencia; gobierno y decisión; taller de evaluación
       institucional; proyecto de arquitectura empresarial.
     - **Parte 52 · Arquitectura de información y producción estadística** — `SE-625`–`SE-636`.
       GSBPM, GSIM, CSPA y SDMX; metadatos y clasificaciones; recolección y captura offline;
       validación, imputación y ponderación; reproducibilidad estadística; secreto estadístico
       y control de divulgación; difusión; casos públicos documentados; taller y proyecto.
     Como en ADR-006, nacen *planificadas*: el estado lo deriva `scripts/program_state.py` del
     contenido real y no se editan cifras a mano. Las partes se registran en
     `scripts/build_program_blueprint.py` solo cuando exista su contenido completo.
  2. **Catorce guías de rol nuevas**, cada una con su perfil curado en
     `scripts/role_profiles.py`: Enterprise Architect, Business Architect, Application
     Architect, Technology Architect, Infrastructure Architect, Data Architect, Integration
     Architect, Security Architect, Cloud Architect, Cloud Solutions Architect, Information
     Architect, Digital Transformation Architect, Systems Architect y Platform Architect. Los
     16 perfiles con los dos existentes forman la matriz obligatoria. Cuando dos nombres sean
     sinónimos reales se documenta la equivalencia en la propia guía; cuando las
     responsabilidades difieran, tienen ruta independiente. Se actualizan además los 16 perfiles
     técnicos que el mandato nombra y que ya existen.
  3. **Ampliar en lugar de duplicar.** Los temas con cobertura parcial se profundizan en las
     clases existentes (con experimentos reproducibles que no sustituyen a los vigentes). Una
     clase nueva solo se crea cuando hay una competencia diferenciada que ninguna clase
     existente puede absorber sin perder foco.
  4. **Fronteras.** Los laboratorios de bases de datos se integran por enlace y contrato con
     `database-systems-labs` (`docs/REPOSITORY-BOUNDARIES.md`); ningún otro repositorio se
     modifica.
  5. **Orden de ejecución, una unidad verificable por commit y con CI en verde:**
     F1 Parte 51 → F2 catorce guías de rol → F3 Parte 52 → F4 profundización de partes
     existentes por bloques (datos y SQL; APIs y SOAP; mensajería; Linux, Docker y Kubernetes;
     observabilidad y continuidad; seguridad y privacidad; offline-first; economía) → F5
     cuatro proyectos integradores, plantillas, banco de más de 146 preguntas y diagramas.
     El PDF y las aplicaciones se regeneran solo cuando una fase cambia los conteos y
     pasa su verificación.
- Alternativas descartadas:
  - *Insertar la Parte 51 en la secuencia pedagógica (después de la Parte 27).* Obligaría a
    renumerar más de 300 IDs, romper enlaces y regenerar PDF, apps, glosario y casos. Se
    descartó por el costo y porque ADR-007 ya pagó una renumeración; la dependencia pedagógica
    se resuelve con prerrequisitos y enlaces, no con la posición.
  - *Una sola parte para arquitectura y estadística.* Mezclaría dos competencias con públicos y
    fuentes distintos; un ingeniero de software que no trabaja en estadística oficial no
    debería cargar con la segunda para completar la primera.
  - *Dejar los perfiles faltantes como plan.* El mandato lo prohíbe y una ruta que no existe
    no se puede validar.
  - *Cumplir cifras objetivo (146 preguntas, 40 diagramas) antes que la calidad.* Los números
    de un mandato son piso de cobertura, no cuota: cada pregunta y cada diagrama debe pasar la
    misma revisión que una clase.
- Consecuencias:
  - Al completarse F1 y F3 el alcance será de 53 partes y 636 clases; al completarse F2, 61
    guías de rol. Hasta entonces README, STATUS, ROADMAP, portal, PDF y aplicaciones siguen
    declarando 51 partes, 612 clases y 47 guías: ningún conteo se adelanta al contenido.
  - Cada fase exige regenerar y verificar: `build_program_blueprint.py`, `build_phase2/3/4.py`,
    `build_role_guides.py`, `build_glossary.py`, `build_figures.py`, `validate_*`, la suite de
    pruebas y, al publicar, `build_pdf.py` y `build_apps.py`.
  - Las afirmaciones sobre normativa chilena, estándares y software institucional se apoyan en
    fuentes oficiales consultadas y fechadas. Se distingue siempre software documentado como
    usado, software mencionado como requisito, software recomendado, ejemplo pedagógico y
    arquitectura hipotética; no se inventan topologías, versiones ni configuraciones internas
    de ninguna institución.
  - El riesgo principal es de volumen: unas 24 clases de unas 5.000 palabras cada una, 14 guías
    de unas 300 líneas y su verificación. El plan lo absorbe por fases con CI verde en cada una,
    no con una entrega única.
- Criterio de reevaluación: si al terminar F1 la revisión cualitativa muestra que doce clases
  no alcanzan para un bloque (por ejemplo, ArchiMate o TOGAF piden más), se amplía con un ADR
  nuevo en lugar de comprimir contenido.
