# Auditoría de cobertura — ampliación de arquitectura empresarial, datos estadísticos e infraestructura (2026-12-22)

> **Registro histórico.** Este documento usa la numeración global `SE-NNN` vigente cuando se escribió (ADR-007 o anterior). Desde ADR-009 cada clase se identifica como `SE-Pnn-Cnnn`; la equivalencia está en [`MAPA-MIGRACION-CURRICULAR.csv`](migracion-curricular/MAPA-MIGRACION-CURRICULAR.csv). El texto no se reescribe para conservar el registro.

Documento operativo de [ADR-008](adr/ADR-008-enterprise-solutions-and-statistical-architecture-expansion.md).
Conserva el mandato recibido el 2026-12-22 en forma de matriz, porque el chat no es una fuente
canónica (`AGENTS.md`). Línea base verificada sobre `origin/main` (`f11a5057`): 51 partes, 612
clases (`SE-001`–`SE-612`), 47 guías de rol, 32 casos, 6 anexos.

## Método y límite de la evidencia

Se contó, para cada término del mandato, en cuántas de las 612 clases de `content/` aparece
(búsqueda literal sin distinguir mayúsculas, salvo siglas). **Es evidencia léxica de existencia,
no de profundidad:** un término con muchas menciones puede estar mal explicado y uno con pocas puede
estar bien desarrollado. La columna «Clasificación» sigue las categorías A–F del mandato y solo
declara E (ausente) cuando la cuenta literal es cero; las demás exigen lectura cualitativa de las
clases citadas antes de cerrar cada fase.

## Términos ausentes (cero menciones literales) — categoría E

| Bloque del mandato | Términos | Fase |
| --- | --- | --- |
| §6 Marcos | TOGAF, ArchiMate, Zachman, FEAF, ISO/IEC/IEEE 42010 | F1 |
| §7 Modelado | BPMN, DMN, Structurizr, PlantUML, Archi, Camunda | F1 |
| §5, §9 Arquitectura empresarial | «arquitectura empresarial», `gap analysis`, mapa de capacidades, Architecture Review Board | F1 |
| §17 Estadística | GSBPM, GSIM, CSPA, SDMX, Survey Solutions, secreto estadístico, INE | F3 |
| §25 Normativa | Ley 19.628, Ley 21.663 (la 21.719 aparece en 3 clases) | F3, F4 |
| §13 APIs | SOAP, WSDL | F4 |
| §14 Mensajería | `consumer lag` | F4 |
| §15 Bases de datos | SQL Server, Query Store, Extended Events, `EXPLAIN ANALYZE`, `pg_stat_statements`, MariaDB, DuckDB | F4 |
| §16 Datos | Medallion, Hudi, Trino, Dagster, OpenMetadata, DataHub, Pandas | F4 |
| §18 Reproducibilidad | `renv`, `uv` | F4 |
| §19 Offline-first | IndexedDB, Crostini | F4 |
| §20–22 Infraestructura | NGINX, HAProxy, Ansible, Docker Compose, compilación multi-etapa, CoreDNS, Gateway API, PodDisruptionBudget, kind, k3d, Minikube | F4 |
| §24 Observabilidad | Loki, Jaeger, OpenSearch | F4 |
| §25 Seguridad | Keycloak, SIEM, SOAR, EDR, XDR | F4 |
| §26 Continuidad | BIA, DRP | F4 |

## Términos con cobertura parcial — categorías B/C (profundizar sin duplicar)

| Término | Clases con menciones | Dónde está | Brecha a revisar |
| --- | ---: | --- | --- |
| C4 | 6 | `SE-326`, `SE-209`, `SE-455` | Falta el recorrido completo (contexto, contenedores, componentes, código, dinámico, despliegue) y la distinción con contenedor Docker |
| UML | 2 | `SE-160`, `SE-057` | Faltan diagramas de secuencia, despliegue y estados desarrollados |
| ADR | 175 | `SE-208`, `SE-333`, `SE-336` | Suficiente como práctica; falta un ADR completo con las 13 secciones del mandato |
| Strangler Fig / Branch by Abstraction | 6 / 4 | Parte 43 (`SE-520`–`SE-522`) | Falta el caso PHP + SQL Server con datos sintéticos |
| Transactional Outbox / Inbox / Saga | 7 / 8 / 10 | Parte 31 (`SE-376`–`SE-384`) | Falta el laboratorio de consistencia entre transacción y evento con duplicados y pérdida de conexión |
| Kafka / RabbitMQ | 7 / 3 | Parte 31 (`SE-375`, `SE-376`) | RabbitMQ casi sin desarrollo; falta el criterio de elección |
| GraphQL / gRPC / AsyncAPI | 6 / 1 / 3 | Partes 13 y 20 | gRPC y SOAP/REST de contraste |
| ETag / If-Match | 3 / 2 | `SE-242`, `SE-252` | Falta la matriz completa de métodos y códigos HTTP del mandato |
| Parquet / Iceberg / Delta Lake | 2 / 1 / 1 | `SE-368` | Sin laboratorio comparativo ni criterio de costo y madurez |
| Spark / Airflow / dbt / OpenLineage / Great Expectations | 4 / 3 / 3 / 3 / 4 | Partes 30 y 37 | Falta «cuándo no usar Spark» y la distinción orquestador frente a motor |
| Kubernetes | 13 | `SE-399`, `SE-404`, `SE-487`, `SE-509` | Falta el recorrido por el clúster, los probes, HPA, PDB y el diagnóstico de 503 |
| Terraform / Argo CD / Flux | 4 / 2 / 1 | Partes 33 y 40 | Falta el flujo GitOps con el mismo artefacto por digest |
| SLSA / SBOM / CycloneDX | 13 / 20 / 2 | Parte 39 | Cobertura buena; revisar SPDX frente a CycloneDX |
| OpenTelemetry / Prometheus / Grafana / Alertmanager | 10 / 3 / 1 / 1 | Parte 41 | Falta la arquitectura de telemetría completa y Collector |
| RTO / RPO / MTBF / MTTR | 11 / 8 / 1 / 3 | `SE-440`, `SE-502` | Falta la fórmula de disponibilidad con sus supuestos y el ejercicio de restauración medido |
| Service Worker / PWA | 7 / 6 | Parte 19 | Falta la cola de sincronización con estados y las pruebas de fallo del mandato |
| Data Mesh / Lakehouse | 3 / 2 | Partes 28 y 30 | Revisar zonas frente a controles de acceso |
| Ley de Little | 14 | Partes 15, 26, 32, 36 | Falta el conjunto de siete cálculos de dimensionamiento con herramienta reproducible |

## Matriz de los 16 perfiles de arquitectura obligatorios

| # | Perfil | Guía existente | Acción | Fase |
| ---: | --- | --- | --- | --- |
| 1 | Enterprise Architect | no | crear | F2 |
| 2 | Business Architect | no | crear | F2 |
| 3 | Solutions Architect | `roles/solutions-architect.md` | actualizar y profundizar | F2 |
| 4 | Software Architect | `roles/software-architect.md` | actualizar y profundizar | F2 |
| 5 | Application Architect | no | crear | F2 |
| 6 | Technology Architect | no | crear | F2 |
| 7 | Infrastructure Architect | no | crear | F2 |
| 8 | Data Architect | no | crear | F2 |
| 9 | Integration Architect | no | crear | F2 |
| 10 | Security Architect | no | crear | F2 |
| 11 | Cloud Architect | no | crear | F2 |
| 12 | Cloud Solutions Architect | no | crear (con equivalencia y diferencia respecto del 11) | F2 |
| 13 | Information Architect | no | crear | F2 |
| 14 | Digital Transformation Architect | no | crear | F2 |
| 15 | Systems Architect | no | crear | F2 |
| 16 | Platform Architect | no | crear (distinto de `platform-engineer.md`) | F2 |

Perfiles técnicos que el mandato pide actualizar y que ya existen: `technical-product-engineer`,
`data-engineer`, `database-reliability-engineer`, `api-engineer`, `distributed-systems-engineer`,
`cloud-engineer`, `platform-engineer`, `devops-engineer`, `build-release-engineer`,
`site-reliability-engineer`, `observability-engineer`, `security-engineer`,
`compliance-engineer`, `finops-engineer`, `requirements-engineer` y
`domain-methodology-engineer`.

## Plan por fase

| Fase | Entregable | Criterio de salida |
| --- | --- | --- |
| F0 (este commit) | ADR-008 y esta auditoría | Validadores en verde; ningún conteo cambia |
| F1 | Parte 51, `SE-613`–`SE-624`, con figuras, experimentos y fuentes | Las 16 secciones del contrato por clase; fuentes oficiales consultadas y fechadas |
| F2 | 14 guías de rol nuevas y 18 actualizadas | `build_role_guides.py --check`, `tests/test_roles.py`, portal, PDF y apps coherentes |
| F3 | Parte 52, `SE-625`–`SE-636` | Casos públicos separados en documentado, requisito, recomendado, pedagógico e hipotético |
| F4 | Profundización de partes existentes por bloque | Un bloque por commit; experimentos nuevos sin sustituir los vigentes |
| F5 | 4 proyectos, plantillas, banco de preguntas y diagramas | Cada pregunta y diagrama revisado como una clase; cifras del mandato como piso |

## Lo que no se declara

Ninguna competencia del mandato está cubierta por este documento: solo se midió dónde faltan
palabras. Una fila pasa a «cubierta» cuando su clase, laboratorio y fuente existen y fueron leídos.
