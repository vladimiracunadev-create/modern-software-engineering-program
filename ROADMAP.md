# Roadmap del programa de Ingeniería de Software

Este documento define qué programa se está construyendo, cómo progresa y qué debe
incorporarse. No es un prompt ni un conjunto de instrucciones para agentes. Las reglas
de contribución viven en `AGENTS.md`, `CONTRIBUTING.md` y
`docs/PEDAGOGICAL-STANDARD.md`; aquí se describe el producto educativo.

El programa vigente es de 654 posiciones de clase en 52 partes (ADR-007), todas
desarrolladas (`SE-P00-C001`–`SE-P51-C012`, más la ampliación de bloques de ADR-009 que alcanza ya a los bloques 05, 19, 20, 29, 32, 38 y 41 (30 clases nuevas: los bloques 05 y 20 con cinco y los demás con cuatro); la Parte 51 se añadió por ADR-008 y la numeración local por bloque, por ADR-009). El número no es una cuota:
cualquier ampliación debe resolver una brecha real y respetar la
prioridad **calidad > profundidad > coherencia > cantidad**.

El mandato completo, las brechas transversales y la acción específica pendiente para
cada una de las clases de los bloques 00–50 (más la Parte 51, `SE-P51-C001`–`SE-P51-C012`) se conservan en el
[`plan maestro de auditoría y mejora curricular`](docs/MASTER-CURRICULUM-IMPLEMENTATION-PLAN.md).
Ese plan es el backlog operativo recuperable; este roadmap continúa siendo la fuente
de verdad sobre el producto educativo y su secuencia.

## Estado verificable de partida

- La arquitectura curricular define 8 etapas, 52 partes y 654 posiciones de clase, de
  `SE-P00-C001` a `SE-P51-C012`, en secuencia pedagógica (la inteligencia artificial al final). Qué
  partes están desarrolladas lo decide el contenido real (`content/part-NN/`), no este
  documento: el estado vigente y sus contadores se generan en [`STATUS.md`](STATUS.md) y
  `catalog.json` (ver
  [`docs/adr/ADR-005-publish-parts-40-44-from-content.md`](docs/adr/ADR-005-publish-parts-40-44-from-content.md)).
- Al 2026-12-22 las 52 partes desarrolladas contienen 654 clases profundizadas con
  explicación, práctica, figuras interpretadas, experimentos reproducibles, fuentes y
  navegación, con laboratorios ejecutables en las Partes 01–05 y experimentos reproducibles
  en las Partes 23, 26, 28, 30, 34, 37–39, 41–42 y 43–50; falta una revisión editorial humana
  independiente. No quedan borradores ni estructuras sin desarrollar entre esas 654
  posiciones; las Partes 34 y 42 (`SE-P34-C001`–`SE-P34-C012` y `SE-P42-C001`–`SE-P42-C012`) se incorporaron
  después de reservarlas por ADR-007; la Parte 51 (`SE-P51-C001`–`SE-P51-C012`) se añadió al final por
  ADR-008 sin renumerar nada.
- El alcance se amplió tres veces.
  [`ADR-004`](docs/adr/ADR-004-expand-to-540-class-scope.md) llevó el alcance de 480 a 540
  clases con cinco partes (metodologías de TDD a ODD, harness y agentic engineering,
  patrones agénticos, patrones de diseño y estilos arquitectónicos);
  [`ADR-006`](docs/adr/ADR-006-extend-program-parts-45-48-and-roles.md) lo llevó a 588 con
  cuatro partes más (ingeniería de datos, machine learning en producción, sistemas críticos y
  runtimes modernos) y con tres guías de rol nuevas (45 en total); y
  [`ADR-007`](docs/adr/ADR-007-pedagogical-renumbering-and-new-parts.md) ordenó todas las
  partes en secuencia pedagógica y reservó dos más: la 34, SaaS y plataformas de producto, y
  la 42, ingeniería del caos. Los identificadores anteriores al 2026-11-23 se traducen con
  [`docs/ID-MIGRATION.md`](docs/ID-MIGRATION.md). Cualquier ampliación posterior exige un
  ADR nuevo; [`ADR-008`](docs/adr/ADR-008-enterprise-solutions-and-statistical-architecture-expansion.md)
  añadió la Parte 51 (arquitectura empresarial y de soluciones) y planifica la 52 (arquitectura de
  información y producción estadística), 14 guías de rol de arquitectura y la profundización por bloques.
- El portal publica el recorrido completo, pero la presencia de una página no demuestra
  por sí sola que la enseñanza, los laboratorios o sus resultados hayan sido validados.
- Los conteos describen archivos y alcance; la calidad se demuestra revisando contenido,
  ejecutando prácticas y comprobando evidencias.

## Resultado profesional buscado

La persona egresada podrá comprender sistemas ajenos, convertir necesidades ambiguas
en requisitos verificables, diseñar y construir software mantenible, probarlo,
asegurarlo, entregarlo, observarlo, operarlo, evolucionarlo y retirarlo. También podrá
justificar decisiones con evidencia técnica, económica, ética y organizacional.

La progresión común es:

**FUNDAMENTOS → COMPRENSIÓN → PRÁCTICA → CONSTRUCCIÓN → INTEGRACIÓN → PRODUCCIÓN →
OPERACIÓN → SISTEMAS COMPLEJOS → ARQUITECTURA → LIDERAZGO → EVOLUCIÓN → RETIRO**.

Git, seguridad, accesibilidad, observabilidad, economía, sostenibilidad, documentación
e IA controlada atraviesan el programa; no se enseñan como preocupaciones aisladas al
final del recorrido.

## Desarrollo previsto por parte

Cada fila fija el alcance que debe desarrollarse sin sustituirlo por una lista de
títulos. El artefacto expresa qué produce el estudiante y la comprobación indica cómo
se demuestra aprendizaje.

| Parte y clases | Contenido que se incorpora | Artefacto y comprobación principal |
|---|---|---|
| 00 · Ingeniería de software como profesión (`SE-P00-C001`–`SE-P00-C012`) | Fronteras de software, historia de la disciplina, ciclo de vida, ética, roles, evidencia, calidad, riesgo, sostenibilidad y lectura crítica de estándares. | Anatomía documentada de un producto y contrato de aprendizaje; defensa oral de límites, impactos y fuentes. |
| 01 · Computadores y representación de información (`SE-P01-C001`–`SE-P01-C012`) | Arquitectura de computador, datos binarios, Unicode, precisión numérica, CPU, memoria, procesos, compilación, runtimes, energía y límites físicos. | Experimento reproducible que conecta código, instrucciones, memoria, tiempo y consumo; resultados repetibles en dos entornos. |
| 02 · Sistemas operativos, terminal y automatización base (`SE-P02-C001`–`SE-P02-C012`) | Sistemas de archivos, identidad y permisos, procesos, shells, configuración, paquetes, logs, virtualización y diagnóstico multiplataforma. | Kit idempotente de preparación y reparación con pruebas de error, limpieza y recuperación. |
| 03 · Redes, Internet y protocolos (`SE-P03-C001`–`SE-P03-C012`) | TCP/IP, direccionamiento, transporte, DNS, HTTP, TLS, proxies, balanceo, CDN, sockets y captura de tráfico. | Servicio observable cuya petición se rastrea de extremo a extremo y se somete a latencia, pérdida, DNS y certificado inválido. |
| 04 · Pensamiento computacional y resolución de problemas (`SE-P04-C001`–`SE-P04-C012`) | Abstracción, lógica, relaciones, invariantes, inducción, corrección, complejidad, heurísticas, estado e investigación de hipótesis. | Especificación contrastable de un problema ambiguo, solución razonada y contraejemplos que delimitan su validez. |
| 05 · Fundamentos de programación (`SE-P05-C001`–`SE-P05-C017`) | Tipos, control, iteración, funciones, errores, colecciones, E/S, módulos, diseño por ejemplos, legibilidad y transferencia entre lenguajes. | Herramienta CLI modular con pruebas, manejo de errores, formatos estables y comparación de dos implementaciones. |
| 06 · Paradigmas de programación (`SE-P06-C001`–`SE-P06-C012`) | Imperativo, procedural, objetos, funcional, declarativo, lógico, eventos, reactivo, concurrencia y criterios para combinarlos. | Una misma regla de negocio implementada y probada bajo varios paradigmas; informe sobre semántica y trade-offs. |
| 07 · Estructuras de datos y algoritmos (`SE-P07-C001`–`SE-P07-C012`) | Secuencias, colas, mapas, árboles, grafos, búsqueda, ordenamiento, programación dinámica, backtracking, índices y medición empírica. | Biblioteca probada con benchmarks reproducibles y selección de estructura justificada por carga y restricciones. |
| 08 · Entornos, herramientas y depuración (`SE-P08-C001`–`SE-P08-C012`) | Editores, depuradores, profiling, logs, trazas, inspección de memoria, reproducibilidad, diagnóstico remoto y método de investigación. | Expediente de un bug difícil con hipótesis descartadas, causa raíz, prueba de regresión y mediciones antes/después. |
| 09 · Bibliotecas, paquetes, SDK y automatización (`SE-P09-C001`–`SE-P09-C012`) | Diseño de API interna, dependencias, SemVer, empaquetado, lockfiles, publicación, SDK, generación de código, licencias y automatización. | Paquete consumible y firmado, con contrato público, compatibilidad comprobada, SBOM y plan de deprecación. |
| 10 · Descubrimiento y estrategia de producto (`SE-P10-C001`–`SE-P10-C012`) | Stakeholders, dominio, entrevistas, observación, workshops, oportunidades, prototipos, outcomes, priorización y discovery continuo. | Dossier de descubrimiento con evidencia, mapa de supuestos, prototipo probado y decisión explícita de qué no construir. |
| 11 · Economía, métricas y decisiones de producto (`SE-P11-C001`–`SE-P11-C012`) | TCO, ROI, CAPEX/OPEX, coste de oportunidad, build-vs-buy, SaaS, licencias, FinOps, métricas y experimentación causal. | Caso económico con escenarios, sensibilidad, guardrails y recomendación reversible bajo incertidumbre. |
| 12 · Ingeniería de requisitos (`SE-P12-C001`–`SE-P12-C012`) | Elicitación, funcionales y no funcionales, restricciones, reglas, aceptación, priorización, trazabilidad, cambios y conflictos. | Baseline trazable que detecta requisitos ambiguos, contradictorios e incompletos y documenta su resolución. |
| 13 · Especificaciones, contratos y modelos (`SE-P13-C001`–`SE-P13-C012`) | Casos de uso, máquinas de estado, contratos, invariantes, UML útil, modelos de dominio, TLA+/Alloy introductorios y revisión. | Especificación ejecutable o verificable de un flujo crítico, con propiedades, contraejemplo y decisión documentada. |
| 14 · Experiencia, accesibilidad e internacionalización (`SE-P14-C001`–`SE-P14-C012`) | Investigación UX, arquitectura de información, semántica, WCAG, teclado, lectores de pantalla, Unicode, locale, tiempo, RTL e inclusión. | Flujo usable y accesible evaluado con pruebas automáticas y manuales, varios locales y reporte de barreras. |
| 15 · Procesos, planificación y estimación (`SE-P15-C001`–`SE-P15-C012`) | Ciclos de vida, flujo, Kanban/Scrum con criterio, throughput, cycle time, puntos, Function Points, COCOMO II y Monte Carlo. | Plan probabilístico con intervalos, dependencias, riesgos y actualización a partir de datos reales, no una fecha determinista. |
| 16 · Git, colaboración y código abierto (`SE-P16-C001`–`SE-P16-C012`) | Commits, branches, merge/rebase, PR, review, Issues, Projects, CODEOWNERS, releases, licencias, governance, OSPO e InnerSource. | Repositorio colaborativo operado mediante contribuciones reales, revisión razonada, release y gestión de vulnerabilidad. |
| 17 · Documentación y conocimiento técnico (`SE-P17-C001`–`SE-P17-C012`) | Documentación orientada a tareas, referencia, ADR, RFC, diagramas, glosarios, runbooks, knowledge bases, vigencia y docs-as-code. | Paquete documental probado por otra persona para operar y cambiar un sistema sin conocimiento tácito. |
| 18 · CLI, TUI, servicios y automatización (`SE-P18-C001`–`SE-P18-C012`) | Contratos de línea de comandos, streams, códigos de salida, TUI, daemons, jobs, scheduling, idempotencia y automatización segura. | Herramienta automatizable con interfaz estable, cancelación, reintentos, telemetría, instalación y desinstalación verificadas. |
| 19 · Web, frontend y aplicaciones progresivas (`SE-P19-C001`–`SE-P19-C016`) | Plataforma web, HTML/CSS/JS, estado, componentes, rendimiento, seguridad de navegador, PWA, accesibilidad y observabilidad cliente. | Aplicación web accesible con presupuestos de rendimiento, pruebas por capas y diagnóstico de un fallo de red o renderizado. |
| 20 · Backend, APIs y procesamiento asíncrono (`SE-P20-C001`–`SE-P20-C017`) | REST, RPC, GraphQL, gRPC, SSE, WebSockets, webhooks, OpenAPI, AsyncAPI, versionado, idempotencia, cuotas y workers. | API y consumidor contractualmente probados, con paginación, autorización, compatibilidad, deprecación y recuperación de duplicados. |
| 21 · Software móvil, escritorio y multiplataforma (`SE-P21-C001`–`SE-P21-C012`) | Ciclos de vida, almacenamiento local, sincronización, permisos, offline-first, distribución, actualizaciones, telemetría y trade-offs nativo/híbrido. | Cliente que trabaja sin conexión, reconcilia conflictos y demuestra actualización y rollback seguros. |
| 22 · Embedded, IoT y tiempo real (`SE-P22-C001`–`SE-P22-C012`) | Firmware, restricciones, hardware/software, interrupciones, RTOS, deadlines, protocolos, OTA, telemetría, edge y seguridad de dispositivo. | Prototipo o simulación con presupuesto temporal y energético, actualización recuperable y análisis de amenazas físicas y remotas. |
| 23 · Runtimes y plataformas modernas (`SE-P23-C001`–`SE-P23-C012`) | WebAssembly y WASI, WebAssembly en servidor y borde con el component model, eBPF, modelo de ejecución en GPU y aceleradores, rendimiento y costo en aceleradores, contenedores, microVM y sandboxes, hardware seguro (TEE y atestación), computación cuántica para ingenieros de software, criptografía poscuántica y migración, y confianza cero en la práctica. | Plataforma de ejecución aislada para una carga no confiable, con modelo de amenaza, capacidades mínimas, medición de arranque y densidad, y runbook de contención. |
| 24 · Software especializado y dominios (`SE-P24-C001`–`SE-P24-C012`) | Modelado de restricciones médicas, financieras, industriales, científicas y públicas; safety, hazard analysis, auditoría y datos sensibles. | Análisis de un dominio regulado que traduce riesgo en requisitos, controles, pruebas y evidencia sin inventar cumplimiento. |
| 25 · Diseño, patrones y refactorización (`SE-P25-C001`–`SE-P25-C012`) | Modularidad, cohesión, acoplamiento, encapsulación, SOLID/GRASP críticos, composición, patrones, antipatterns, smells y refactoring. | Refactor incremental protegido por caracterización y métricas pertinentes; ADR que explica costes y alternativas descartadas. |
| 26 · Patrones de diseño, empresariales y de resiliencia (`SE-P26-C001`–`SE-P26-C012`) | Criterios de catálogo, GoF en tres clases, GRASP, Repository, Unit of Work y Active Record, Enterprise Integration Patterns, patrones de resiliencia y antipatrones. | Refactorización con patrones medida en coste y catálogo de patrones de un sistema real con sus antipatrones. |
| 27 · Arquitectura de software y dominio (`SE-P27-C001`–`SE-P27-C012`) | Layered, hexagonal, clean/onion, monolito modular, DDD, SOA, microservicios, event-driven, serverless, edge y evolución. | Arquitectura derivada de atributos de calidad, con escenarios de fallo, límites, ADR y estrategia de evolución. |
| 28 · Estilos arquitectónicos (`SE-P28-C001`–`SE-P28-C012`) | Estilos como respuestas a fuerzas, microkernel, pipes and filters, microservicios y sus costes, BFF, gateway y mesh, multi-tenancy, data mesh, arquitectura celular, 12-factor y migración entre estilos. | Decisión arquitectónica defendida con escenarios de calidad y ADR, con el estilo descartado y su coste explícito. |
| 29 · Datos, persistencia y recuperación (`SE-P29-C001`–`SE-P29-C016`) | OLTP/OLAP, modelado, transacciones, índices, caché, partición, réplica, CDC, contratos, migración, backup y restore. | Sistema de datos con migración compatible, medición de consultas, calidad de datos y restauración ensayada contra RPO/RTO. |
| 30 · Ingeniería de datos y plataformas de datos (`SE-P30-C001`–`SE-P30-C012`) | Del dato operacional al analítico, ingesta batch y streaming, modelado analítico, transformación y orquestación idempotente con backfills, calidad y observabilidad de datos, contratos y evolución de esquemas, linaje, catálogo y metadatos, warehouse, lake y lakehouse con formatos columnares, gobierno, privacidad y retención, y costo y operación de plataformas de datos. | Plataforma de datos mínima gobernada con contratos, linaje y un backfill reconciliado; un pipeline defectuoso se repara con evidencia. |
| 31 · Integración, eventos y mensajería (`SE-P31-C001`–`SE-P31-C012`) | Colas, streams, logs, entrega, orden, esquemas, outbox/inbox, sagas, CQRS, event sourcing y compatibilidad entre productores. | Flujo asíncrono sometido a duplicación, retraso, reordenamiento y poison messages, con reconciliación demostrada. |
| 32 · Concurrencia y sistemas distribuidos (`SE-P32-C001`–`SE-P32-C016`) | Memoria y coordinación, relojes, fallos parciales, consistencia, CAP/PACELC, consenso, elección, replicación, retries y discovery. | Laboratorio de fallos que mide comportamiento ante partición, latencia y reinicio y explica qué garantías conserva o pierde. |
| 33 · Cloud, plataforma e infraestructura (`SE-P33-C001`–`SE-P33-C012`) | Modelos cloud, IAM, redes, cómputo, storage, containers, Kubernetes, IaC, GitOps, multi-entorno, costes y arquitectura cloud-native. | Entorno reproducible con mínimo privilegio, políticas, costes estimados, destrucción segura y recuperación documentada. |
| 34 · SaaS y plataformas de producto (`SE-P34-C001`–`SE-P34-C012`) | Qué distingue a un producto SaaS, aislamiento multi-inquilino, aprovisionamiento, suscripciones y dunning, medición de uso, planes y derechos, precios y empaquetado, marketplaces, pagos con idempotencia y conciliación, comercio electrónico, SLA y operación, y un producto SaaS mínimo con evidencia. | Expediente reproducible de un producto SaaS mínimo con aislamiento, facturación por uso, derechos y pruebas que detectan defectos sembrados. |
| 35 · Estrategia y técnicas de prueba (`SE-P35-C001`–`SE-P35-C012`) | Unitarias, integración, sistema, aceptación, E2E, contrato, property-based, mutation, fuzzing, snapshots y selección de qué no probar. | Estrategia de riesgo con suites ejecutables, oráculos claros, datos controlados y análisis explícito de falsos positivos y huecos. |
| 36 · Calidad, rendimiento y resiliencia (`SE-P36-C001`–`SE-P36-C012`) | ISO 25010/SQuaRE, deuda, análisis estático, métricas y límites, profiling, carga, percentiles, capacidad, degradación, DR y chaos. | Informe de calidad y game day con baseline, cuello de botella, mejora medida, recuperación y deuda residual priorizada. |
| 37 · Sistemas críticos, tiempo real y normas de seguridad (`SE-P37-C001`–`SE-P37-C012`) | Riesgo y seguridad funcional (HARA, FMEA, FTA, STPA), IEC 61508, ISO 26262, DO-178C, DO-254 y ARP4754, IEC 62304, casos de seguridad y trazabilidad, RTOS y planificación de tiempo real, codificación segura (MISRA, CERT), verificación formal y model checking (TLA+, SPARK, Alloy), y verificación con MC/DC, HIL y SIL. | Paquete de aseguramiento de un controlador con análisis de peligros, trazabilidad, verificación y caso de seguridad; análisis de un fallo real frente a las normas. |
| 38 · Seguridad, privacidad y cumplimiento (`SE-P38-C001`–`SE-P38-C016`) | Threat modeling, secure design/coding, secretos, IAM, OWASP, SAST/DAST/SCA, privacidad, respuesta y trazabilidad regulatoria. | Cadena LEY/REGULACIÓN → REQUISITO → CONTROL → IMPLEMENTACIÓN → PRUEBA → EVIDENCIA → AUDITORÍA aplicada a un caso. |
| 39 · Build, release y cadena de suministro (`SE-P39-C001`–`SE-P39-C012`) | Builds reproducibles, artefactos, repositorios, SBOM, provenance, signing, SLSA, OpenSSF, pinning, typosquatting y releases. | Release reconstruible y verificable con inventario, firma, procedencia y simulación de dependencia comprometida. |
| 40 · CI/CD, IaC y platform engineering (`SE-P40-C001`–`SE-P40-C012`) | Pipelines, quality gates, ambientes, progressive delivery, canary, blue/green, rollback, IDP, portales, golden paths, DevEx y DORA/SPACE. | Camino autoservicio medido como producto, con despliegue progresivo, rollback probado y evaluación del riesgo de métricas. |
| 41 · Observabilidad, SRE e incidentes (`SE-P41-C001`–`SE-P41-C016`) | SLI/SLO/SLA, error budgets, toil, logs, métricas, traces, OpenTelemetry, alertas, runbooks, incident command y postmortems. | Incidente simulado: DETECTAR → CONTENER → DIAGNOSTICAR → RECUPERAR → ANALIZAR → APRENDER, con timeline y acciones verificables. |
| 42 · Ingeniería del caos (`SE-P42-C001`–`SE-P42-C012`) | Principios y estado estable, experimentos de fallo con radio de impacto, inyección de fallos de red, recursos, nodos, Kubernetes y datos, game days, caos continuo en CI/CD, gobernanza y criterio de aborto, aprendizaje de los hallazgos, taller de experimento acotado y proyecto de programa de caos con evidencia y remediación. | Programa de caos de un servicio con validador, huella, remediación e informe de límites. |
| 43 · Mantenimiento y modernización legacy (`SE-P43-C001`–`SE-P43-C012`) | Arqueología, ingeniería inversa, caracterización, dependencias, deuda, strangler, branch by abstraction, ACL, migraciones, EOL y retiro. | Modernización incremental de un sistema ajeno con mapa de dependencias, compatibilidad, rollout, archivo y borrado seguro. |
| 44 · Gestión, liderazgo y práctica profesional (`SE-P44-C001`–`SE-P44-C012`) | Rutas técnicas y de gestión, mentoring, reviews, negociación, priorización, Conway, Team Topologies, carga cognitiva, ownership y crisis. | Propuesta técnica defendida ante intereses en conflicto, plan organizacional y retrospectiva de una decisión bajo incertidumbre. |
| 45 · Metodologías de desarrollo: de TDD a ODD (`SE-P45-C001`–`SE-P45-C012`) | Mapa de metodologías, TDD y sus escuelas, BDD, ATDD y Specification by Example, DDD, diseño y pruebas de contrato, SDD en tres niveles, EDD, ODD y su contraste con SDD. | Un mismo cambio resuelto con cinco metodologías y una política de equipo que dice cuándo usar cada una, con la evidencia que cada una produce. |
| 46 · Desarrollo de software asistido por IA (`SE-P46-C001`–`SE-P46-C012`) | IA en requisitos, diseño, código, review, pruebas, documentación, debugging, DevOps, seguridad, incidentes, legacy, evals y costes. | Cambio asistido con trazabilidad de prompts y herramientas, pruebas deterministas, revisión humana, seguridad y comparación de coste/latencia. |
| 47 · SPEC, agentes y ciclo de vida agentic (`SE-P47-C001`–`SE-P47-C012`) | Coding/terminal agents, MCP, tools, skills, memoria, contexto, instrucciones de repositorio, multiagente, guardrails, loops y regresiones. | Flujo agentic evaluable donde HUMANO ESPECIFICA → IA PROPONE → HERRAMIENTAS VERIFICAN → HUMANO REVISA → SISTEMA VALIDA. |
| 48 · Harness y agentic engineering (`SE-P48-C001`–`SE-P48-C012`) | Anatomía de un harness, instrucciones de repositorio, herramientas y permisos, contexto, loops y paradas, sandboxes, gates, multiagente, evals del harness, AI-DLC y gobierno. | Harness mínimo gobernado y evaluado, con diagnóstico de un fallo real y criterios de parada y recuperación. |
| 49 · Patrones agénticos y sistemas con LLM (`SE-P49-C001`–`SE-P49-C012`) | Workflows frente a agentes, encadenado, enrutamiento, paralelización, orquestador-trabajadores, evaluador-optimizador, ReAct, memoria, RAG, MCP y A2A, ejecución durable, evals, coste y seguridad. | Sistema con LLM evaluado y operable, con el patrón elegido justificado frente a un flujo fijo y una degradación probada. |
| 50 · Machine learning en producción y MLOps (`SE-P50-C001`–`SE-P50-C012`) | Ciclo de vida de ML y por qué falla en producción, datos de entrenamiento, etiquetas y feature stores, experimentos y entrenamiento reproducible, evaluación, sesgos y validación, ajuste fino y su costo, servir modelos con latencia, lotes y GPU, despliegue seguro (shadow, canary, rollback), deriva y reentrenamiento, seguridad y robustez de ML, y gobierno de IA (EU AI Act, ISO/IEC 42001, NIST AI RMF). | Sistema de ML operable con evidencia: entrenamiento reproducible, evaluación por segmentos, despliegue gradual, monitor de deriva y reversión ejercitada. |
| 51 · Arquitectura empresarial y de soluciones (`SE-P51-C001`–`SE-P51-C012`) | Especialidades de arquitectura y su frontera por decisión, capacidades y cadena de valor, el ADM de TOGAF, marcos y estándares comparados (ISO/IEC/IEEE 42010, 4+1, ATAM, Zachman, FEAF), C4 y UML, BPMN y DMN, ArchiMate, brechas y arquitecturas de transición, decisión con matriz ponderada y ADR, gobierno de arquitectura y construir, comprar o reutilizar. | Dossier de arquitectura empresarial trazable cuya consistencia comprueba un programa, con la evaluación de una institución ficticia, la hoja de ruta y el ADR de la decisión clave. |

## Ejes transversales obligatorios

- **Git y colaboración:** cada parte produce cambios revisables, historial comprensible y
  decisiones trazables.
- **Calidad y pruebas:** la estrategia nace del riesgo; incluye qué no merece una prueba
  y evita confundir cobertura con confianza.
- **Seguridad, privacidad y supply chain:** amenazas, privilegios, dependencias,
  procedencia y respuesta aparecen desde diseño hasta retiro.
- **Accesibilidad e internacionalización:** semántica, teclado, lectores de pantalla,
  Unicode, locales y zonas horarias se comprueban en los productos que corresponda.
- **Observabilidad y operación:** los sistemas relevantes deben permitir detectar,
  diagnosticar, recuperar y aprender de fallos.
- **Economía y sostenibilidad:** las decisiones consideran TCO, coste de oportunidad,
  energía, carbono, capacidad y vida útil.
- **IA en ingeniería:** se estudian beneficios y fallos —APIs inventadas, dependencias
  falsas, código inseguro, drift, pérdida de contexto, licencias, coste y loops— con
  evals, guardrails y revisión humana.

## Modelo de clases, laboratorios y evaluación

Una clase profunda conecta **CONCEPTO → FUNDAMENTO → MECANISMO → EJEMPLO →
IMPLEMENTACIÓN → ERROR → DEBUGGING → PRODUCCIÓN → TRADE-OFF → EJERCICIO** cuando el
tema lo permite. Debe explicar qué es, por qué existe, cuándo usarlo o evitarlo, cómo
falla, cómo se mantiene y qué evidencia permitiría aceptar la solución.

Los laboratorios producen código, pruebas, diagramas, ADR, RFC, contratos de API,
pipelines, dashboards, postmortems, threat models, SBOM, benchmarks, planes de
migración y runbooks. Una ejecución debe declarar entorno, versiones, preparación,
criterios de éxito, limpieza y recuperación.

La evaluación combina explicación, implementación, debugging, code review, diseño,
incidentes y defensa de decisiones. Para cada competencia pregunta: ¿puede explicarla,
implementarla, probarla, detectar que falló, operarla y justificar su decisión?

## Proyectos integradores

El caso conductor evoluciona durante el programa y conserva evidencia de requisitos,
diseño, implementación, pruebas, seguridad, entrega, observabilidad, operación,
incidentes, mantenimiento y retiro. Además, deben existir cuatro recorridos distinguibles:

1. **Producto profesional completo:** desde discovery hasta operación con usuarios y
   cambios de requisitos.
2. **Sistema distribuido:** contratos, mensajería, consistencia y experimentos de fallos.
3. **Modernización legacy:** sistema sin documentación, caracterización, migración
   progresiva y retiro sin reescritura automática.
4. **Decisión económica e IA controlada:** build-vs-buy y TCO, seguida de una mejora
   asistida por agentes con evals, provenance, revisión humana y regresión automatizada.

Los casos reales separan siempre **HECHOS / INTERPRETACIÓN / LECCIONES** y enlazan
fuentes primarias; no se completan vacíos con detalles inventados.

## Fases de implementación

1. **Consolidar la base:** preservar las 654 clases desarrolladas, eliminar metadatos editoriales
   que no enseñan, sincronizar índices y mantener validadores estructurales.
2. **Profundizar por partes:** trabajar una parte completa, revisar cada tema anunciado,
   ejecutar sus prácticas y publicar contenido íntegro; un commit por parte.
3. **Integrar proyectos y rutas:** reutilizar clases para fundamentos, backend,
   frontend, full-stack, QA, DevOps, SRE, platform, arquitectura, seguridad, legacy,
   liderazgo e ingeniería aumentada por IA.
4. **Cerrar brechas verificadas:** contrastar con SWEBOK, ISO/IEC/IEEE 12207, 15288,
   29148, ISO/IEC 25010/SQuaRE, ACM/IEEE CS2023, OWASP, NIST, CNCF, OpenSSF, SLSA,
   DORA, Google SRE, WCAG/W3C y documentación oficial vigente.
5. **Expandir solo con justificación:** añadir clases al final de un bloque (con el siguiente número local libre) únicamente si
   una auditoría demuestra que una competencia no cabe con profundidad y sin duplicar
   repositorios especializados. Toda adición actualiza navegación, rutas, evaluación,
   bibliografía y métricas en el mismo cambio.

## Backlog trazable por entregas

Este backlog conserva el trabajo pendiente sin convertir el número de clases en una
cuota. Cada fila se cierra únicamente con revisión de la parte completa, laboratorio o
actividad reproducible, fuentes próximas, portal regenerado y gates verdes.

| Orden | Entrega | Resultado verificable | Estado al 2026-11-23 |
| ---: | --- | --- | --- |
| 1 | Partes 00–01 | fundamentos profesionales y observación de un programa por capas | completadas; Parte 01 incluye laboratorio con seis pruebas |
| 2 | Parte 02 | entorno reproducible y diagnóstico multiplataforma | completada; kit seguro con diez pruebas y adaptadores PowerShell/Bash |
| 3 | Partes 03–04 | petición de red observable y modelo de decisión | completadas en commits independientes con once y trece pruebas |
| 4 | Parte 05 | CLI diagnóstica, fronteras y transferencia Python/Rust | completada con quince contratos y compilación remota del puerto Rust |
| 5 | Partes 06–09 | paradigmas, algoritmos, depuración y empaquetado | contenido editorial existente; falta aprobación cualitativa y ejecución |
| 6 | Partes 10–14 | discovery, economía, requisitos, contratos, UX, accesibilidad e i18n | contenido editorial existente; falta aprobación cualitativa y evidencia |
| 7 | Partes 15–22, 24–25, 27, 29 y 31–33 | planificación, colaboración, superficies, dominios, diseño, arquitectura, datos, integración, concurrencia y cloud | desarrolladas, a falta de revisión editorial humana independiente |
| 8 | Partes 35–36, 38–41 y 43–44 | testing, calidad, seguridad, supply chain, plataforma, SRE, legacy y liderazgo | desarrolladas, a falta de revisión editorial humana independiente |
| 9 | Partes 23, 26, 28, 30, 37, 45 y 46–50 | runtimes, patrones, estilos, ingeniería de datos, sistemas críticos, metodologías, IA asistida, agentes, patrones agénticos y ML en producción | desarrolladas (ampliaciones de ADR-004 y ADR-006), a falta de revisión editorial humana independiente |
| 10 | Partes 34 y 42 | SaaS y plataformas de producto; ingeniería del caos | desarrolladas (partes nuevas de ADR-007), a falta de revisión editorial humana independiente |
| 11 | Integración transversal | glosario relacional, bibliografía temática, rutas, cuatro proyectos integradores y casos HECHOS/INTERPRETACIÓN/LECCIONES | actualizar junto con cada parte; no dejar una reconciliación final masiva |
| 12 | Auditoría de expansión | brechas residuales con competencia, artefacto y secuencia propias | no habilitada todavía: primero intentar integración en las clases existentes |

Las brechas candidatas siguen siendo métodos formales aplicados, GreenOps medible,
InnerSource/OSPO, DevEx/SPACE, API en tiempo real, estimación probabilística,
compliance engineering, rutas Staff/Principal/Manager y retiro seguro. Cada candidata
debe documentar por qué no cabe con profundidad en una clase existente antes de recibir
un código nuevo; ningún código existente se reutiliza ni se renumera.

## Anexos profesionales

Superficie transversal propia, fuera de las clases, partes y roles, que se consulta **antes** de los casos de
estudio. Reúne licencias de software y activos digitales; versiones y compatibilidad; costo real,
planificación y precio; arquitecturas de software; niveles de servicio, incidentes y continuidad; y datos
personales y privacidad. Su registro canónico es
[`scripts/annexes_data.py`](scripts/annexes_data.py); el contenido fuente vive en [`anexos/`](anexos/),
[`scripts/build_annexes.py`](scripts/build_annexes.py) genera el índice y las páginas publicadas, y
[`scripts/validate_annexes.py`](scripts/validate_annexes.py) exige mecanismos, práctica, ejercicios,
criterios de aceptación, límites, al menos cuatro figuras SVG interpretadas y fuentes verificables por anexo.
No crea partes ni clases y no altera los conteos curriculares de 52 partes y 654 clases.

## Casos de estudio

Superficie propia, fuera de las clases, las partes y los roles: plataformas exitosas y fallos (el registro único
[`scripts/cases_data.py`](scripts/cases_data.py) fija cuántos), leídos después de la teoría para contrastarla con la realidad. Se definen en
[`casos/GUIDE.md`](casos/GUIDE.md) (esquema único, reglas editoriales y contrato de figuras), se indexan en
[éxito](casos/exito/README.md) y [fallo](casos/fallo/README.md) y se publican también en el portal. No
cambian los contadores ni requieren un ADR de ampliación de clases.

## Glosario

Superficie propia, fuera de las clases, las partes y los roles: una entrada por concepto del programa (definición, mecanismo,
errores, límites, relaciones, clases donde se enseña y fuentes). Se extrae de las definiciones, los glosarios y los temas de las
clases y de las guías de rol, se describe en [`glosario/README.md`](glosario/README.md) y su inventario en
[`glosario/INVENTARIO.md`](glosario/INVENTARIO.md), y se publica también en el portal con búsqueda por término. No cambia los
contadores ni requiere un ADR de ampliación de clases.

## PDF

Vista offline del programa publicado: libro completo, un volumen por etapa (A–H), anexos profesionales, casos de estudio, glosario y guías de rol,
generados con [`scripts/build_pdf.py`](scripts/build_pdf.py), comprobados con [`scripts/verify_pdf.py`](scripts/verify_pdf.py) y
publicados como activos de un release con sus sumas SHA-256 (no se guardan en git). La tabla vigente, la reproducción y los
límites están en [`docs/PDF.md`](docs/PDF.md). No cambia los contadores ni el alcance del currículo.

## Aplicaciones para Windows y Android

El portal también se empaqueta para uso sin conexión: instalador, MSI, portable y ejecutable único de Windows, APK de
Android, tar.gz y deb de Linux y dmg y zip de macOS, construidos con [`scripts/build_apps.py`](scripts/build_apps.py), abiertos y contados con
[`scripts/verify_apps.py`](scripts/verify_apps.py) y publicados como activos de un release con sumas SHA-256 por plataforma
(no se guardan en git). Sin firma de código en Windows y con clave de depuración en Android; límites y verificación en
[`docs/APPS.md`](docs/APPS.md). No cambia los contadores ni el alcance del currículo.

## Criterio de término del programa

El programa no está terminado porque existan 654 posiciones o cualquier otra cifra. Está
terminado cuando cada tema prometido se desarrolla, cada práctica relevante se puede
reproducir, las fuentes respaldan afirmaciones, los proyectos integran el ciclo de vida,
las rutas son transitables, el portal publica el contenido completo y las validaciones
estructurales, pedagógicas y técnicas concuerdan con la evidencia.

Una revisión final debe comprobar estructura, navegación, enlaces, numeración,
terminología, duplicaciones, fuentes, laboratorios, evaluaciones, proyectos, progresión,
rutas, archivos vacíos, placeholders y referencias inventadas. El informe resultante
explica qué existía, qué faltaba, qué se amplió, qué se creó, qué se preservó y qué queda
pendiente, con métricas antes/después que no sustituyen el juicio cualitativo.

## Trabajo pendiente tras la reestructuración curricular (ADR-009)

Registrado el 2026-12-23, después de fusionar la numeración local por bloque. Ninguno de estos puntos está hecho.

1. **Dimensionar cada bloque.** Diagnóstico por bloque de qué clases faltan o sobran y desarrollo de las nuevas con revisión cualitativa
   (hoy todos los bloques tienen 12 clases por herencia, no por criterio pedagógico).
2. **Rehacer los glosarios** a partir del estudio de los glosarios de los repositorios de Derecho y Psicología (solo lectura).
3. **Figuras SVG** para el glosario y las vistas, el mapa de bloques, las rutas por rol y las comparaciones.
4. **Regenerar y publicar PDF y aplicaciones** con las cifras vigentes (654 clases, 61 guías, 2996 conceptos).
5. **Revisión humana experta** de las 14 guías de arquitectura y de las 30 comparaciones.
