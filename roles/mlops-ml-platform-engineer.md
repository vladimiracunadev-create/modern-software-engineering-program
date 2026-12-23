# 🧬 MLOps / ML Platform Engineer
<!-- role-visual:start -->
<div align="center">

[![Familia](https://img.shields.io/badge/familia-MLOps%20y%20plataforma%20de%20ML-6f42c1?style=for-the-badge)](README.md)
[![Nivel](https://img.shields.io/badge/recorrido-semi--senior%20%E2%86%92%20principal-0969da?style=for-the-badge)](../ROADMAP.md)
[![Núcleo](https://img.shields.io/badge/n%C3%BAcleo-P30%20%C2%B7%20P31%20%C2%B7%20P33%20%C2%B7%20P36%20%C2%B7%20P39%20%C2%B7%20P40%20%C2%B7%20P41%20%C2%B7%20P49%20%C2%B7%20P50-2da44e?style=for-the-badge)](#-partes-y-clases-asociadas)

**La guía conecta trabajo real, decisiones, clases concretas y evidencia defendible.**

</div>
<!-- role-visual:end -->


> Convierte un modelo entrenado en un servicio que puede reproducirse, desplegarse,
> observarse, degradarse con control y revertirse, y ofrece a otros equipos esa capacidad
> como plataforma.
>
> **Entrada habitual:** semi-senior · **Foco:** ciclo de vida de ML, servicio y monitoreo
> · **Evidencia central:** modelo reproducible con evaluación, despliegue gradual, deriva
> medida y reversión probada

## 🧭 Qué es y por qué importa

Un modelo de aprendizaje automático no es un artefacto estático: su comportamiento depende
de los datos con los que se entrenó, de las características que recibe en producción y del
código que las calcula. Cuando cualquiera de esos tres cambia, el modelo puede empeorar sin
lanzar una sola excepción. MLOps es la práctica que trata esa dependencia como ingeniería:
versiona datos, código y modelos, hace reproducible el entrenamiento, evalúa antes de
desplegar y vigila después.

El rol de plataforma añade una segunda mitad: construir las capacidades comunes (registro de
experimentos y de modelos, pipelines de entrenamiento, servicio, monitoreo) para que los
equipos de producto no reinventen cada una con garantías distintas.

## 🗓️ Un día en el puesto

- revisar por qué un entrenamiento no se reproduce con los mismos datos y la misma semilla;
- comparar un modelo candidato con el vigente por segmentos, no solo en promedio;
- preparar un despliegue en sombra o canary y definir el criterio de reversión;
- investigar una alerta de deriva y decidir si exige reentrenar, recalibrar o no hacer nada;
- negociar con el equipo de datos el contrato de una característica que cambió de semántica;
- medir latencia y costo por mil predicciones antes de elegir lotes o servicio en línea.

## ✅ Responsabilidades y límites

- Responde por la reproducibilidad, el despliegue seguro, el monitoreo y la reversión de los modelos
  que opera su plataforma.
- Distingue deriva de datos, deriva de concepto y fallo de ingeniería (esquema, preprocesamiento).
- No decide qué problema de negocio merece un modelo ni valida por sí solo la ética de su uso;
  eso se comparte con producto y con gobierno de IA.
- No sustituye al equipo de datos: consume sus contratos y señala cuándo se rompen.

## 🧠 Qué necesitas saber

Conceptos de entrenamiento y evaluación (partición, fuga de datos, métricas por segmento),
versionado de datos y modelos, feature stores y consistencia entrenamiento-servicio,
orquestación idempotente, servicio en línea y por lotes, aceleradores y su costo, despliegue
progresivo y rollback, observabilidad de modelos, seguridad de la cadena de suministro de
modelos, y regulación y gestión de riesgos de IA.

## 📚 Tu ruta en el programa

1. Partes [01](../classes/part-01-computadores-y-representacion-de-informacion/README.md)–[09](../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/README.md) para representación, memoria y programación reproducible.
2. [Parte 24 — Software especializado y dominios](../classes/part-24-software-especializado-y-dominios/README.md)
   para ingeniería de datos y ML como componente de producto.
3. Partes [29](../classes/part-29-datos-persistencia-y-recuperacion/README.md) y [31](../classes/part-31-integracion-eventos-y-mensajeria/README.md) para datos, esquemas, eventos y sincronización.
4. Partes [40](../classes/part-40-ci-cd-iac-y-platform-engineering/README.md)–[41](../classes/part-41-observabilidad-sre-e-incidentes/README.md) para pipelines, entrega y observabilidad.
5. Partes [46](../classes/part-46-desarrollo-de-software-asistido-por-ia/README.md) y [49](../classes/part-49-patrones-agenticos-y-sistemas-con-llm/README.md) para evaluación y operación de sistemas con LLM.
6. Partes [30](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/README.md) y [50](../classes/part-50-machine-learning-en-produccion-y-mlops/README.md): plataformas de datos y ML en producción con MLOps.

<!-- role-depth:start -->
## 🗺️ Sistema profesional del rol

![Diagrama de flujo con 5 pasos. Recorrido: «🎯 Datos»; luego «🧠 Entrenamiento»; luego «🛠️ Evaluación»; luego «🔎 Despliegue»; luego «📈 Monitoreo».](../site/assets/figures/mermaid-57796eccc3.svg)

El gráfico no representa una cascada rígida. Muestra el bucle profesional que este rol
debe poder recorrer: comprender el contexto, tomar una decisión, intervenir, observar
el efecto y convertir lo aprendido en una mejora. En **🧬 MLOps / ML Platform Engineer**, saltar directamente a
la herramienta suele ocultar el problema, mientras que terminar sin evidencia deja la
decisión en una opinión. La misión concreta es: Convierte un modelo entrenado en un servicio que puede reproducirse, desplegarse, observarse, degradarse con control y revertirse, y ofrece a otros equipos esa capacidad como plataforma. Cada transición
debe conservar supuestos, responsables y una forma de volver atrás.

<table>
<tr>
<td valign="top" width="50%">

### 🎯 Responde por

- decisiones propias de la familia **MLOps y plataforma de ML**;
- el resultado observable, no sólo la actividad ejecutada;
- límites, riesgos, operación y deuda residual de su intervención;
- evidencia que otra persona pueda revisar o reproducir.

</td>
<td valign="top" width="50%">

### 🤝 Coordina con

- [🧠 AI Systems Engineer](ai-systems-engineer.md); [🧱 Data Engineer](data-engineer.md); [🛤️ Platform Engineer](platform-engineer.md);
- producto y personas usuarias cuando cambia una tarea o outcome;
- seguridad, privacidad, accesibilidad y operación según el riesgo;
- quienes mantendrán el sistema después de la entrega.

</td>
</tr>
</table>

El título no concede autoridad automática. El alcance real depende del equipo, la
industria y la criticidad. Esta guía describe un recorrido desde **semi-senior → principal**, pero una
vacante se evalúa por las decisiones que permite tomar, los sistemas que pone bajo
responsabilidad y la evidencia exigida, no por el nombre del cargo.

## 🧱 Partes y clases asociadas

La ruta distingue **parte** —unidad curricular con una capacidad acumulativa— de
**clase asociada** —punto concreto donde se estudia un mecanismo o una decisión. Las
clases siguientes forman el núcleo; no eliminan los prerrequisitos indicados en sus
propias páginas ni convierten en opcional la base común.

| Orden | Parte del programa | Estado | Clases clave | Por qué entra en esta ruta | Evidencia de transferencia |
| ---: | --- | --- | --- | --- | --- |
| 1 | [Parte 30 · Ingeniería de datos y plataformas de datos](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/README.md) | desarrollada | [SE-P30-C001 · Del dato operacional al analítico](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c001-del-dato-operacional-al-analitico/README.md)<br>[SE-P30-C002 · Ingesta batch y streaming](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c002-ingesta-batch-y-streaming/README.md)<br>[SE-P30-C004 · Transformación y orquestación idempotente con backfills](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c004-transformacion-y-orquestacion-idempotente-con-backfills/README.md)<br>[SE-P30-C005 · Calidad y observabilidad de datos](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c005-calidad-y-observabilidad-de-datos/README.md)<br>[SE-P30-C006 · Contratos de datos y evolución de esquemas](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c006-contratos-de-datos-y-evolucion-de-esquemas/README.md)<br>[SE-P30-C007 · Linaje, catálogo y metadatos](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c007-linaje-catalogo-y-metadatos/README.md) | Profundiza **plataformas de datos, calidad, contratos y gobierno** desde la responsabilidad del rol. | Plataforma de datos mínima gobernada. |
| 2 | [Parte 31 · Integración, eventos y mensajería](../classes/part-31-integracion-eventos-y-mensajeria/README.md) | desarrollada | [SE-P31-C004 · Entrega, orden, duplicación y semánticas](../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c004-entrega-orden-duplicacion-y-semanticas/README.md)<br>[SE-P31-C005 · Outbox, inbox, sagas y compensación](../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c005-outbox-inbox-sagas-y-compensacion/README.md)<br>[SE-P31-C006 · CDC, ETL, ELT y sincronización](../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c006-cdc-etl-elt-y-sincronizacion/README.md)<br>[SE-P31-C008 · Compatibilidad de esquemas y registros](../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c008-compatibilidad-de-esquemas-y-registros/README.md) | Profundiza **eventos, mensajería y compatibilidad** desde la responsabilidad del rol. | Flujo tolerante a duplicados. |
| 3 | [Parte 33 · Cloud, plataforma e infraestructura](../classes/part-33-cloud-plataforma-e-infraestructura/README.md) | desarrollada | [SE-P33-C002 · Máquinas virtuales, contenedores y aislamiento](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c002-maquinas-virtuales-contenedores-y-aislamiento/README.md)<br>[SE-P33-C003 · Orquestación y scheduling](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c003-orquestacion-y-scheduling/README.md)<br>[SE-P33-C006 · Infraestructura como código y estado](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c006-infraestructura-como-codigo-y-estado/README.md)<br>[SE-P33-C008 · Escalado, capacidad y costos](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c008-escalado-capacidad-y-costos/README.md) | Profundiza **cloud, infraestructura y plataformas** desde la responsabilidad del rol. | Entorno reproducible y eliminable. |
| 4 | [Parte 36 · Calidad, rendimiento y resiliencia](../classes/part-36-calidad-rendimiento-y-resiliencia/README.md) | desarrollada | [SE-P36-C004 · Latencia, throughput, saturación y capacidad](../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c004-latencia-throughput-saturacion-y-capacidad/README.md)<br>[SE-P36-C005 · Perfiles, benchmarks y errores de medición](../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c005-perfiles-benchmarks-y-errores-de-medicion/README.md)<br>[SE-P36-C007 · Circuit breakers, bulkheads y degradación](../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c007-circuit-breakers-bulkheads-y-degradacion/README.md)<br>[SE-P36-C008 · Disponibilidad, durabilidad y recuperación](../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c008-disponibilidad-durabilidad-y-recuperacion/README.md) | Profundiza **calidad, rendimiento y resiliencia** desde la responsabilidad del rol. | Informe medido y game day. |
| 5 | [Parte 39 · Build, release y cadena de suministro](../classes/part-39-build-release-y-cadena-de-suministro/README.md) | desarrollada | [SE-P39-C001 · Build reproducible y hermético](../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c001-build-reproducible-y-hermetico/README.md)<br>[SE-P39-C002 · Artefactos, repositorios y promoción](../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c002-artefactos-repositorios-y-promocion/README.md)<br>[SE-P39-C004 · SBOM, procedencia y atestaciones](../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c004-sbom-procedencia-y-atestaciones/README.md)<br>[SE-P39-C008 · Canary, blue-green y rollback](../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c008-canary-blue-green-y-rollback/README.md) | Profundiza **build, release y cadena de suministro** desde la responsabilidad del rol. | Release firmado y verificable. |
| 6 | [Parte 40 · CI/CD, IaC y platform engineering](../classes/part-40-ci-cd-iac-y-platform-engineering/README.md) | desarrollada | [SE-P40-C002 · Pipelines, jobs, matrices y cachés](../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c002-pipelines-jobs-matrices-y-caches/README.md)<br>[SE-P40-C003 · Tests, seguridad y políticas como gates](../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c003-tests-seguridad-y-politicas-como-gates/README.md)<br>[SE-P40-C005 · Entrega y despliegue continuos](../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c005-entrega-y-despliegue-continuos/README.md)<br>[SE-P40-C006 · Infraestructura como código en pipeline](../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c006-infraestructura-como-codigo-en-pipeline/README.md)<br>[SE-P40-C007 · GitOps y reconciliación](../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c007-gitops-y-reconciliacion/README.md) | Profundiza **CI/CD, IaC, plataforma y DevEx** desde la responsabilidad del rol. | Camino autoservicio con rollback. |
| 7 | [Parte 41 · Observabilidad, SRE e incidentes](../classes/part-41-observabilidad-sre-e-incidentes/README.md) | desarrollada | [SE-P41-C001 · Señales, eventos y observabilidad útil](../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c001-senales-eventos-y-observabilidad-util/README.md)<br>[SE-P41-C003 · Métricas, dimensiones y cardinalidad](../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c003-metricas-dimensiones-y-cardinalidad/README.md)<br>[SE-P41-C004 · Trazas distribuidas y contexto](../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c004-trazas-distribuidas-y-contexto/README.md)<br>[SE-P41-C005 · SLI, SLO, SLA y presupuestos de error](../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c005-sli-slo-sla-y-presupuestos-de-error/README.md)<br>[SE-P41-C006 · Alertas accionables y fatiga](../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c006-alertas-accionables-y-fatiga/README.md) | Profundiza **observabilidad, SRE e incidentes** desde la responsabilidad del rol. | Incidente diagnosticado y recuperado. |
| 8 | [Parte 49 · Patrones agénticos y sistemas con LLM](../classes/part-49-patrones-agenticos-y-sistemas-con-llm/README.md) | desarrollada | [SE-P49-C006 · Embeddings, recuperación y agentic RAG](../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c006-embeddings-recuperacion-y-agentic-rag/README.md)<br>[SE-P49-C008 · Ejecución durable, reintentos e idempotencia](../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c008-ejecucion-durable-reintentos-e-idempotencia/README.md)<br>[SE-P49-C009 · Evals y LLMOps de sistemas con LLM](../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c009-evals-y-llmops-de-sistemas-con-llm/README.md)<br>[SE-P49-C010 · Costo, latencia y seguridad en sistemas con LLM](../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c010-costo-latencia-y-seguridad-en-sistemas-con-llm/README.md) | Profundiza **patrones agénticos, evaluación y operación de sistemas con LLM** desde la responsabilidad del rol. | Sistema con LLM evaluado y operable. |
| 9 | [Parte 50 · Machine learning en producción y MLOps](../classes/part-50-machine-learning-en-produccion-y-mlops/README.md) | desarrollada | [SE-P50-C001 · Ciclo de vida de ML y por qué falla en producción](../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c001-ciclo-de-vida-de-ml-y-por-que-falla-en-produccion/README.md)<br>[SE-P50-C002 · Datos de entrenamiento, etiquetas y feature stores](../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c002-datos-de-entrenamiento-etiquetas-y-feature-stores/README.md)<br>[SE-P50-C003 · Experimentos y entrenamiento reproducible](../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c003-experimentos-y-entrenamiento-reproducible/README.md)<br>[SE-P50-C004 · Evaluación, sesgos y validación de modelos](../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c004-evaluacion-sesgos-y-validacion-de-modelos/README.md)<br>[SE-P50-C007 · Despliegue seguro de modelos: shadow, canary y rollback](../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c007-despliegue-seguro-de-modelos-shadow-canary-y-rollback/README.md)<br>[SE-P50-C008 · Monitoreo, deriva y reentrenamiento](../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c008-monitoreo-deriva-y-reentrenamiento/README.md) | Profundiza **machine learning en producción, MLOps y gobierno de IA** desde la responsabilidad del rol. | Sistema de ML operable con evidencia. |

### ✅ Clases ya desarrolladas que sostienen la ruta hoy

El núcleo anterior apunta a la capacidad profesional completa. Estas clases de apoyo,
de las Partes [00](../classes/part-00-ingenieria-de-software-como-profesion/README.md)–[51](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) (`SE-P00-C001`–`SE-P51-C012`), también tienen contenido desarrollado y
permiten practicar el rol desde otros ángulos:

| Clase desarrollada | Parte |
| --- | --- |
| [SE-P24-C002 · Ingeniería de datos y procesamiento analítico](../classes/part-24-software-especializado-y-dominios/se-p24-c002-ingenieria-de-datos-y-procesamiento-analitico/README.md) | [Parte 24](../classes/part-24-software-especializado-y-dominios/README.md) |
| [SE-P24-C003 · Machine learning como componente de producto](../classes/part-24-software-especializado-y-dominios/se-p24-c003-machine-learning-como-componente-de-producto/README.md) | [Parte 24](../classes/part-24-software-especializado-y-dominios/README.md) |
| [SE-P29-C001 · Modelado conceptual, lógico y físico](../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c001-modelado-conceptual-logico-y-fisico/README.md) | [Parte 29](../classes/part-29-datos-persistencia-y-recuperacion/README.md) |
| [SE-P29-C006 · Migraciones compatibles y evolución de esquema](../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c006-migraciones-compatibles-y-evolucion-de-esquema/README.md) | [Parte 29](../classes/part-29-datos-persistencia-y-recuperacion/README.md) |
| [SE-P29-C009 · Backups, restauración y pruebas de recuperación](../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c009-backups-restauracion-y-pruebas-de-recuperacion/README.md) | [Parte 29](../classes/part-29-datos-persistencia-y-recuperacion/README.md) |
| [SE-P46-C001 · Capacidades y límites de los modelos generativos](../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c001-capacidades-y-limites-de-los-modelos-generativos/README.md) | [Parte 46](../classes/part-46-desarrollo-de-software-asistido-por-ia/README.md) |
| [SE-P46-C009 · Evals de exactitud, utilidad, costo y latencia](../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c009-evals-de-exactitud-utilidad-costo-y-latencia/README.md) | [Parte 46](../classes/part-46-desarrollo-de-software-asistido-por-ia/README.md) |
| [SE-P46-C010 · Privacidad, propiedad intelectual y código inseguro](../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c010-privacidad-propiedad-intelectual-y-codigo-inseguro/README.md) | [Parte 46](../classes/part-46-desarrollo-de-software-asistido-por-ia/README.md) |
| [SE-P30-C009 · Gobierno, privacidad y retención de datos](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c009-gobierno-privacidad-y-retencion-de-datos/README.md) | [Parte 30](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/README.md) |
| [SE-P30-C010 · Costos y operación de plataformas de datos](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c010-costos-y-operacion-de-plataformas-de-datos/README.md) | [Parte 30](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/README.md) |
| [SE-P50-C006 · Servir modelos: latencia, lotes y GPU](../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c006-servir-modelos-latencia-lotes-y-gpu/README.md) | [Parte 50](../classes/part-50-machine-learning-en-produccion-y-mlops/README.md) |
| [SE-P50-C009 · Seguridad y robustez de sistemas de ML](../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c009-seguridad-y-robustez-de-sistemas-de-ml/README.md) | [Parte 50](../classes/part-50-machine-learning-en-produccion-y-mlops/README.md) |
| [SE-P50-C010 · Gobierno de IA y regulación: EU AI Act, ISO 42001 y NIST AI RMF](../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c010-gobierno-de-ia-y-regulacion-eu-ai-act-iso-42001-y-nist-ai-rmf/README.md) | [Parte 50](../classes/part-50-machine-learning-en-produccion-y-mlops/README.md) |

**Cómo recorrerla.** Empieza por [SE-P30-C001](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c001-del-dato-operacional-al-analitico/README.md) para fijar el
primer mecanismo, usa [SE-P39-C008](../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c008-canary-blue-green-y-rollback/README.md) para integrar el
centro de la especialidad y llega a [SE-P50-C008](../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c008-monitoreo-deriva-y-reentrenamiento/README.md) cuando ya
puedas explicar cómo detectar y recuperar un fallo. Una clase se considera estudiada
sólo cuando su concepto cambia una decisión y deja evidencia; abrir todos los enlaces
no constituye competencia.

> [!IMPORTANT]
> El mapa expresa el currículo vigente. Las Partes [00](../classes/part-00-ingenieria-de-software-como-profesion/README.md)–[51](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) (`SE-P00-C001`–`SE-P51-C012`) están
> desarrolladas, a falta de una revisión editorial humana independiente. Esta ruta no
> declara aprobadas esas clases ni reemplaza el [roadmap](../ROADMAP.md).

## ✅ Ampliación completada: todas las partes del alcance

> [!NOTE]
> Todas las partes del alcance ya están desarrolladas ([ADR-007](../docs/adr/ADR-007-pedagogical-renumbering-and-new-parts.md)); sus clases figuran en el núcleo y en las clases de apoyo de esta guía.


## ⚖️ Decisiones y trade-offs que debes defender

| Decisión recurrente | Criterio profesional | Evidencia mínima antes de defenderla |
| --- | --- | --- |
| **Reentrenar o recalibrar** | Reentrenar sólo cuando la deriva medida degrada una métrica de negocio y el costo está justificado. | Comparación del modelo vigente y el candidato sobre datos recientes con intervalo de confianza. |
| **Servir en línea o por lotes** | Decidir según la latencia exigida la frescura de las características y el costo de capacidad. | Prueba de carga con tráfico real o reproducido y costo por mil predicciones. |
| **Plataforma propia o gestionada** | Evaluar portabilidad costo de operación y dependencia del registro y del servicio. | ADR con escenario de salida y costo comparado. |

La calidad de una decisión no se juzga porque coincida con una herramienta popular.
Debe hacer explícitos contexto, restricciones, alternativas descartadas, coste de
cambio y condición de revisión. En especial, **Reentrenar o recalibrar**, **Servir en línea o por lotes**
y **Plataforma propia o gestionada** cambian de respuesta cuando cambia el riesgo. Una solución
correcta en un prototipo puede ser irresponsable en un sistema regulado; una solución
robusta para un servicio crítico puede ser desperdicio en una herramienta interna.

## 🚨 Escenario profesional: Modelo que se degrada en silencio

**Síntoma.** Las decisiones apoyadas en un modelo empeoran durante semanas sin una sola alerta técnica. La respuesta madura evita convertir la primera
correlación en causa y conserva evidencia antes de modificar el sistema.

![Diagrama de flujo con 6 pasos. Recorrido: «⚠️ Síntoma»; luego «🔎 Hipótesis»; luego «🧯 Contención»; luego «🧠 Diagnóstico»; luego «🛠️ Recuperación»; luego «📚 Prevención».](../site/assets/figures/mermaid-637bdc6ac9.svg)

**Cómo leer el diagrama:** empieza en «⚠️ Síntoma» y sigue las flechas hasta el final del recorrido. Las filas se leen como una serpentina: de izquierda a derecha y, en la fila siguiente, de derecha a izquierda.

1. **Detectar y delimitar:** identifica quién o qué está afectado, desde cuándo y qué
   cambió. Conserva timestamps, versiones, entradas y señales suficientes para no
   destruir la escena al intentar arreglarla.
2. **Investigar:** Comparar las distribuciones de características de entrenamiento y producción revisar cambios de esquema aguas arriba y reproducir la predicción con el mismo dato y la misma versión. Formula al menos dos hipótesis rivales
   y define qué observación refutaría cada una.
3. **Contener:** reduce blast radius y daño sin prometer una corrección todavía. La
   contención debe ser reversible, visible y compatible con las obligaciones del
   sistema.
4. **Recuperar:** Volver al modelo anterior con el registro de versiones corregir el contrato de la característica y añadir un monitor de deriva con umbral acordado. Verifica la tarea completa, no sólo que un
   proceso volvió a estar verde.
5. **Aprender:** añade una regresión, señal o control que detecte la misma clase de
   fallo. Documenta qué deuda permanece y quién revisará la acción.

El escenario evalúa método además de resultado. Una recuperación rápida que borra la
causa, oculta pérdida de datos o deja al equipo sin mecanismo preventivo no demuestra
dominio del rol.

## 📊 Señales útiles y límites de las métricas

| Señal | Qué ayuda a observar | Trampa que debe evitarse |
| --- | --- | --- |
| **Deriva de datos y de predicción** | Distancia entre la distribución de entrenamiento y la de producción por característica. | Alertar por cualquier cambio estadístico sin vincularlo a una métrica de negocio. |
| **Latencia de predicción p95** | Cola de la inferencia por modelo y tamaño de lote. | Reportar la media o medir sólo el modelo sin el preprocesamiento. |
| **Tiempo de recuperación de un modelo** | Minutos desde la detección hasta volver a un modelo previo conocido. | Medir el reentrenamiento y olvidar el rollback. |

Ninguna señal debe convertirse en ranking individual. Combina tendencia cuantitativa,
muestreo de casos, feedback cualitativo y contexto de carga. Declara ventana,
denominador, fuente, exclusiones y quién puede actuar sobre el resultado. Si una
métrica mejora mientras el outcome o el riesgo empeoran, el sistema está optimizando
el indicador y no el trabajo.

## 🧩 Proyecto integrador del rol: Sistema de ML operable

**Propósito:** entregar un modelo con datos versionados entrenamiento reproducible evaluación servicio despliegue gradual y monitoreo. El resultado esperado es **registro de experimentos tarjeta de modelo evaluación por segmentos pipeline de entrenamiento servicio con canary monitor de deriva y runbook de rollback**.

Entrega un expediente revisable con estas piezas:

1. **Contexto y alcance:** usuario, sistema, restricción, supuestos, fuera de alcance y
   criterio de no éxito.
2. **Decisión:** al menos dos alternativas reales, trade-offs, coste de reversión y un
   ADR o memo que indique cuándo revisar la elección.
3. **Artefacto principal:** una implementación, modelo, flujo o política coherente con
   las clases núcleo; no una captura aislada ni una presentación sin mecanismo.
4. **Fallo controlado:** introduce una condición adversa relacionada con el escenario
   anterior y conserva el resultado observado, sin inventar una ejecución.
5. **Verificación:** prueba, rúbrica, revisión o medición que pueda fallar y que conecte
   directamente con el resultado profesional.
6. **Operación y salida:** telemetría, recuperación, mantenimiento, deprecación o retiro
   según corresponda; incluye límites y deuda residual.

**Criterio de aceptación:** otra persona puede reconstruir el razonamiento, reproducir
la comprobación y distinguir claramente qué quedó demostrado de lo que sólo se propone.
El proyecto no se aprueba por cantidad de archivos ni por utilizar una marca concreta.

## 📈 Dominio esperado por alcance

| Alcance | Qué resuelve | Qué evidencia su autonomía |
| --- | --- | --- |
| **Inicial** | ejecuta una tarea acotada con criterios y acompañamiento | reproduce el caso, pregunta por supuestos y entrega evidencia legible |
| **Intermedio** | decide dentro de un componente o flujo conocido | compara alternativas, prueba fallos previsibles y coordina dependencias |
| **Senior** | conduce problemas ambiguos que cruzan sistemas o equipos | hace explícito el riesgo, diseña recuperación y mejora el mecanismo de trabajo |
| **Staff / Lead** | cambia capacidades compartidas y decisiones de largo plazo | multiplica criterio, define guardrails, mide adopción y conserva opciones futuras |

Progresar no significa alejarse de la práctica. Significa aumentar ambigüedad, horizonte,
blast radius y responsabilidad por consecuencias. La persona senior todavía debe poder
explicar el mecanismo; la persona Staff además crea condiciones para que otros lo
operen sin depender de ella.

## 🗓️ Plan de práctica 30 · 60 · 90 días

- **Días 1–30 — comprender y reproducir.** Estudia las primeras clases de cada parte,
  reproduce un caso pequeño y escribe un mapa de responsabilidades. El entregable es
  una baseline con preguntas abiertas, no una transformación prematura.
- **Días 31–60 — intervenir y fallar con control.** Construye el artefacto central,
  introduce el escenario de fallo y mide el comportamiento. Revisa el trabajo con una
  persona de una ruta vecina para descubrir supuestos de frontera.
- **Días 61–90 — operar y transferir.** Ejecuta recuperación, corrige la causa, publica
  runbook o guía de uso y presenta la decisión con trade-offs. Termina con una
  retrospectiva que separe resultado, evidencia, límites y siguiente inversión.

Este plan es una secuencia de práctica, no una promesa de empleabilidad en noventa días.
La experiencia previa, el dominio y el acceso a sistemas reales cambian el tiempo
necesario.

## 🎤 Preguntas para revisión o entrevista

1. ¿En qué contexto elegirías **Reentrenar o recalibrar** y qué evidencia te haría cambiar?
2. ¿Cómo distinguirías síntoma, causa y daño en el escenario **Modelo que se degrada en silencio**?
3. ¿Qué clase asociada usarías para diseñar el mecanismo y cuál para verificarlo?
4. ¿Qué parte de **Sistema de ML operable** no automatizarías todavía y por qué?
5. ¿Qué métrica podría mejorar mientras el sistema empeora y qué guardrail añadirías?
6. ¿Dónde termina la autoridad de este rol y cuándo debe escalar o pedir revisión?

Una respuesta fuerte usa un caso, reconoce incertidumbre y propone una comprobación.
Nombrar una herramienta sin explicar mecanismo, fallo y límite no demuestra la
competencia.

## 🔗 Fuentes primarias y oficiales

- [Hidden Technical Debt in Machine Learning Systems](https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html) — **Sculley et al. / NeurIPS 2015**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [MLflow Documentation](https://mlflow.org/docs/latest/) — **MLflow project**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) — **NIST**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) — **ISO**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [OpenTelemetry Documentation](https://opentelemetry.io/docs/) — **CNCF / OpenTelemetry**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [Site Reliability Engineering](https://sre.google/books/) — **Google**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.

Las fuentes orientan principios, vocabulario y prácticas; no convierten la guía en una
certificación ni sustituyen la documentación específica del sistema, la jurisdicción
o la tecnología utilizada.
<!-- role-depth:end -->

## 🧪 Evidencia de portafolio

- registro de experimentos con datos, código y semilla que reproduce un resultado;
- tarjeta de modelo con evaluación por segmentos y límites de uso;
- pipeline de entrenamiento idempotente y servicio con despliegue gradual;
- monitor de deriva con umbral acordado y runbook de reversión ejercitado.

## 📈 Progresión

ML Engineer o Data Engineer → MLOps Engineer → Staff ML Platform Engineer o Head of ML Platform.

## ⚠️ Mitos frecuentes

- “Un buen modelo se despliega una vez.” Un modelo se opera: sus datos y su entorno cambian.
- “Más reentrenamiento arregla la deriva.” Reentrenar sin diagnóstico puede fijar el error.
- “La exactitud global basta.” Un promedio puede ocultar el segmento que falla.

## 🚀 Siguientes pasos

1. Reproduce un entrenamiento desde cero y documenta qué faltó para lograrlo.
2. Define el criterio de reversión antes de desplegar un modelo nuevo.
3. Provoca una deriva controlada y comprueba que el monitor la detecta antes que un usuario.

---

[⬅️ Volver a las rutas](README.md) · [🏠 Inicio del programa](../README.md)
