# ⚖️ Compliance Engineer
<!-- role-visual:start -->
<div align="center">

[![Familia](https://img.shields.io/badge/familia-Gobierno-6f42c1?style=for-the-badge)](README.md)
[![Nivel](https://img.shields.io/badge/recorrido-semi--senior%20%E2%86%92%20principal-0969da?style=for-the-badge)](../ROADMAP.md)
[![Núcleo](https://img.shields.io/badge/n%C3%BAcleo-P00%20%C2%B7%20P12%20%C2%B7%20P30%20%C2%B7%20P37%20%C2%B7%20P38%20%C2%B7%20P41%20%C2%B7%20P44%20%C2%B7%20P50-2da44e?style=for-the-badge)](#-partes-y-clases-asociadas)

**La guía conecta trabajo real, decisiones, clases concretas y evidencia defendible.**

</div>
<!-- role-visual:end -->


> Traduce obligaciones aplicables en controles técnicos verificables y paquetes de
> evidencia, sin confundir presencia documental con cumplimiento real.
>
> **Entrada habitual:** semi-senior/senior · **Foco:** controles, evidencia y auditoría
> · **Evidencia central:** regulación → requisito → control → prueba → evidencia

## 🧭 Qué es y por qué importa

Compliance engineering conecta especialistas legales, riesgo, seguridad, desarrollo
y operación. Su valor está en hacer ejecutables y auditables las obligaciones dentro
del ciclo de software, declarar alcance y mantener evidencia cuando el sistema cambia.

## 🗓️ Un día en el puesto

- precisar jurisdicción, sistema y obligación con asesoría competente;
- mapear un requisito a control y responsable;
- diseñar prueba y colección de evidencia;
- evaluar excepción y riesgo residual;
- preparar auditoría y corregir hallazgos sin teatro documental.

## ✅ Responsabilidades y límites

- Responde por trazabilidad, automatización y calidad de evidencia técnica.
- Conserva independencia entre quien implementa y quien evalúa cuando corresponda.
- No ofrece asesoría legal fuera de competencia.
- No declara cumplimiento universal por aprobar un checklist.

## 🧠 Qué necesitas saber

Requisitos, controles, IAM, logging, privacidad, retención, secure SDLC, change
management, testing, evidence-as-code, auditoría, excepciones, terceros, incidentes
y límites jurisdiccionales.

## 📚 Tu ruta en el programa

1. Partes [00](../classes/part-00-ingenieria-de-software-como-profesion/README.md) y [10](../classes/part-10-descubrimiento-y-estrategia-de-producto/README.md)–[17](../classes/part-17-documentacion-y-conocimiento-tecnico/README.md) para ética, requisitos, riesgo y documentación.
2. [Parte 24](../classes/part-24-software-especializado-y-dominios/README.md) para dominios regulados.
3. [Parte 38 — Seguridad, privacidad y cumplimiento](../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md).
4. Partes [39](../classes/part-39-build-release-y-cadena-de-suministro/README.md)–[41](../classes/part-41-observabilidad-sre-e-incidentes/README.md) y [43](../classes/part-43-mantenimiento-y-modernizacion-legacy/README.md)–[44](../classes/part-44-gestion-liderazgo-y-practica-profesional/README.md) para cadena de suministro, operación, retiro y gobierno.

<!-- role-depth:start -->
## 🗺️ Sistema profesional del rol

![Diagrama de flujo con 5 pasos. Recorrido: «🎯 Obligación»; luego «🧠 Requisito»; luego «🛠️ Control»; luego «🔎 Prueba»; luego «📈 Evidencia».](../site/assets/figures/mermaid-6126076e0e.svg)

El gráfico no representa una cascada rígida. Muestra el bucle profesional que este rol
debe poder recorrer: comprender el contexto, tomar una decisión, intervenir, observar
el efecto y convertir lo aprendido en una mejora. En **⚖️ Compliance Engineer**, saltar directamente a
la herramienta suele ocultar el problema, mientras que terminar sin evidencia deja la
decisión en una opinión. La misión concreta es: Traduce obligaciones aplicables en controles técnicos verificables y paquetes de evidencia, sin confundir presencia documental con cumplimiento real. Cada transición
debe conservar supuestos, responsables y una forma de volver atrás.

<table>
<tr>
<td valign="top" width="50%">

### 🎯 Responde por

- decisiones propias de la familia **Gobierno**;
- el resultado observable, no sólo la actividad ejecutada;
- límites, riesgos, operación y deuda residual de su intervención;
- evidencia que otra persona pueda revisar o reproducir.

</td>
<td valign="top" width="50%">

### 🤝 Coordina con

- [🔐 Security Engineer](security-engineer.md); [🧾 Requirements Engineer / Business Systems Analyst](requirements-engineer.md); [🧭 CTO / Dirección de Tecnología](cto.md); [🛂 AI Governance & Responsible AI Engineer](ai-governance-responsible-ai-engineer.md);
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
| 1 | [Parte 00 · Ingeniería de software como profesión](../classes/part-00-ingenieria-de-software-como-profesion/README.md) | desarrollada | [SE-P00-C004 · Ética, interés público y consecuencias de las decisiones técnicas](../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c004-etica-interes-publico-y-consecuencias-de-las-decisiones-tecnicas/README.md)<br>[SE-P00-C008 · Restricciones, riesgos y compromisos entre atributos](../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c008-restricciones-riesgos-y-compromisos-entre-atributos/README.md)<br>[SE-P00-C009 · Sostenibilidad, inclusión y responsabilidad social](../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c009-sostenibilidad-inclusion-y-responsabilidad-social/README.md)<br>[SE-P00-C010 · Cómo leer estándares, documentación y literatura técnica](../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c010-como-leer-estandares-documentacion-y-literatura-tecnica/README.md) | Profundiza **criterio profesional, ética y lectura de evidencia** desde la responsabilidad del rol. | Contrato de responsabilidad y límites. |
| 2 | [Parte 12 · Ingeniería de requisitos](../classes/part-12-ingenieria-de-requisitos/README.md) | desarrollada | [SE-P12-C003 · Atributos de calidad y restricciones](../classes/part-12-ingenieria-de-requisitos/se-p12-c003-atributos-de-calidad-y-restricciones/README.md)<br>[SE-P12-C007 · Trazabilidad desde necesidad hasta evidencia](../classes/part-12-ingenieria-de-requisitos/se-p12-c007-trazabilidad-desde-necesidad-hasta-evidencia/README.md)<br>[SE-P12-C008 · Requisitos regulatorios, de datos y seguridad](../classes/part-12-ingenieria-de-requisitos/se-p12-c008-requisitos-regulatorios-de-datos-y-seguridad/README.md)<br>[SE-P12-C009 · Gestión de cambios y líneas base](../classes/part-12-ingenieria-de-requisitos/se-p12-c009-gestion-de-cambios-y-lineas-base/README.md) | Profundiza **requisitos, restricciones y trazabilidad** desde la responsabilidad del rol. | Baseline de requisitos revisable. |
| 3 | [Parte 30 · Ingeniería de datos y plataformas de datos](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/README.md) | desarrollada | [SE-P30-C006 · Contratos de datos y evolución de esquemas](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c006-contratos-de-datos-y-evolucion-de-esquemas/README.md)<br>[SE-P30-C007 · Linaje, catálogo y metadatos](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c007-linaje-catalogo-y-metadatos/README.md)<br>[SE-P30-C009 · Gobierno, privacidad y retención de datos](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c009-gobierno-privacidad-y-retencion-de-datos/README.md)<br>[SE-P30-C012 · Proyecto: plataforma de datos mínima gobernada](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c012-proyecto-plataforma-de-datos-minima-gobernada/README.md) | Profundiza **plataformas de datos, calidad, contratos y gobierno** desde la responsabilidad del rol. | Plataforma de datos mínima gobernada. |
| 4 | [Parte 37 · Sistemas críticos, tiempo real y normas de seguridad](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/README.md) | desarrollada | [SE-P37-C001 · Riesgo, peligro y seguridad funcional: HARA, FMEA, FTA y STPA](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c001-riesgo-peligro-y-seguridad-funcional-hara-fmea-fta-y-stpa/README.md)<br>[SE-P37-C002 · IEC 61508 y niveles de integridad de seguridad](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c002-iec-61508-y-niveles-de-integridad-de-seguridad/README.md)<br>[SE-P37-C003 · Automoción: ISO 26262 y niveles ASIL](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c003-automocion-iso-26262-y-niveles-asil/README.md)<br>[SE-P37-C004 · Aviación: DO-178C, DO-254 y ARP4754](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c004-aviacion-do-178c-do-254-y-arp4754/README.md)<br>[SE-P37-C005 · Dispositivos médicos: IEC 62304](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c005-dispositivos-medicos-iec-62304/README.md)<br>[SE-P37-C006 · Casos de seguridad y trazabilidad](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c006-casos-de-seguridad-y-trazabilidad/README.md) | Profundiza **sistemas críticos, tiempo real y normas de seguridad** desde la responsabilidad del rol. | Paquete de aseguramiento de un controlador. |
| 5 | [Parte 38 · Seguridad, privacidad y cumplimiento](../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md) | desarrollada | [SE-P38-C001 · Principios de seguridad y modelos de amenaza](../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c001-principios-de-seguridad-y-modelos-de-amenaza/README.md)<br>[SE-P38-C007 · Privacidad por diseño y minimización](../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c007-privacidad-por-diseno-y-minimizacion/README.md)<br>[SE-P38-C008 · Secure SDLC, abuso y pruebas negativas](../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/README.md)<br>[SE-P38-C009 · Vulnerabilidades, divulgación y respuesta](../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c009-vulnerabilidades-divulgacion-y-respuesta/README.md)<br>[SE-P38-C010 · Cumplimiento, evidencia y límites legales](../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c010-cumplimiento-evidencia-y-limites-legales/README.md)<br>[SE-P38-C012 · Proyecto: producto con seguridad verificable](../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-proyecto-producto-con-seguridad-verificable/README.md) | Profundiza **seguridad, privacidad y cumplimiento** desde la responsabilidad del rol. | Controles con pruebas y evidencia. |
| 6 | [Parte 41 · Observabilidad, SRE e incidentes](../classes/part-41-observabilidad-sre-e-incidentes/README.md) | desarrollada | [SE-P41-C005 · SLI, SLO, SLA y presupuestos de error](../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c005-sli-slo-sla-y-presupuestos-de-error/README.md)<br>[SE-P41-C008 · Gestión de incidentes y comunicación](../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c008-gestion-de-incidentes-y-comunicacion/README.md)<br>[SE-P41-C009 · Postmortems sin culpa y aprendizaje](../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c009-postmortems-sin-culpa-y-aprendizaje/README.md)<br>[SE-P41-C010 · Continuidad, disaster recovery y ejercicios](../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c010-continuidad-disaster-recovery-y-ejercicios/README.md) | Profundiza **observabilidad, SRE e incidentes** desde la responsabilidad del rol. | Incidente diagnosticado y recuperado. |
| 7 | [Parte 44 · Gestión, liderazgo y práctica profesional](../classes/part-44-gestion-liderazgo-y-practica-profesional/README.md) | desarrollada | [SE-P44-C006 · Gestión de riesgos y decisiones ejecutivas](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c006-gestion-de-riesgos-y-decisiones-ejecutivas/README.md)<br>[SE-P44-C007 · Compras, proveedores y evaluación técnica](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c007-compras-proveedores-y-evaluacion-tecnica/README.md)<br>[SE-P44-C008 · Propiedad intelectual, contratos y ética](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c008-propiedad-intelectual-contratos-y-etica/README.md)<br>[SE-P44-C009 · Economía del software y costo total](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c009-economia-del-software-y-costo-total/README.md) | Profundiza **liderazgo, organización y decisiones** desde la responsabilidad del rol. | Propuesta defendida ante conflicto. |
| 8 | [Parte 50 · Machine learning en producción y MLOps](../classes/part-50-machine-learning-en-produccion-y-mlops/README.md) | desarrollada | [SE-P50-C004 · Evaluación, sesgos y validación de modelos](../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c004-evaluacion-sesgos-y-validacion-de-modelos/README.md)<br>[SE-P50-C008 · Monitoreo, deriva y reentrenamiento](../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c008-monitoreo-deriva-y-reentrenamiento/README.md)<br>[SE-P50-C009 · Seguridad y robustez de sistemas de ML](../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c009-seguridad-y-robustez-de-sistemas-de-ml/README.md)<br>[SE-P50-C010 · Gobierno de IA y regulación: EU AI Act, ISO 42001 y NIST AI RMF](../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c010-gobierno-de-ia-y-regulacion-eu-ai-act-iso-42001-y-nist-ai-rmf/README.md)<br>[SE-P50-C012 · Proyecto: sistema de ML operable con evidencia](../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c012-proyecto-sistema-de-ml-operable-con-evidencia/README.md) | Profundiza **machine learning en producción, MLOps y gobierno de IA** desde la responsabilidad del rol. | Sistema de ML operable con evidencia. |

### ✅ Clases ya desarrolladas que sostienen la ruta hoy

El núcleo anterior apunta a la capacidad profesional completa. Estas clases de apoyo,
de las Partes [00](../classes/part-00-ingenieria-de-software-como-profesion/README.md)–[51](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) (`SE-P00-C001`–`SE-P51-C012`), también tienen contenido desarrollado y
permiten practicar el rol desde otros ángulos:

| Clase desarrollada | Parte |
| --- | --- |
| [SE-P09-C009 · Licencias, procedencia y reutilización](../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c009-licencias-procedencia-y-reutilizacion/README.md) | [Parte 09](../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/README.md) |
| [SE-P10-C009 · Ética del descubrimiento y protección de participantes](../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c009-etica-del-descubrimiento-y-proteccion-de-participantes/README.md) | [Parte 10](../classes/part-10-descubrimiento-y-estrategia-de-producto/README.md) |
| [SE-P18-C010 · Telemetría opt-in y privacidad en herramientas](../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c010-telemetria-opt-in-y-privacidad-en-herramientas/README.md) | [Parte 18](../classes/part-18-cli-tui-servicios-y-automatizacion/README.md) |
| [SE-P24-C007 · Salud, datos sensibles y sistemas regulados](../classes/part-24-software-especializado-y-dominios/se-p24-c007-salud-datos-sensibles-y-sistemas-regulados/README.md) | [Parte 24](../classes/part-24-software-especializado-y-dominios/README.md) |
| [SE-P29-C010 · Privacidad, retención y ciclo de vida del dato](../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md) | [Parte 29](../classes/part-29-datos-persistencia-y-recuperacion/README.md) |
| [SE-P24-C006 · Fintech, contabilidad e invariantes monetarias](../classes/part-24-software-especializado-y-dominios/se-p24-c006-fintech-contabilidad-e-invariantes-monetarias/README.md) | [Parte 24](../classes/part-24-software-especializado-y-dominios/README.md) |
| [SE-P39-C004 · SBOM, procedencia y atestaciones](../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c004-sbom-procedencia-y-atestaciones/README.md) | [Parte 39](../classes/part-39-build-release-y-cadena-de-suministro/README.md) |
| [SE-P39-C005 · Firmas, checksums y verificación](../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c005-firmas-checksums-y-verificacion/README.md) | [Parte 39](../classes/part-39-build-release-y-cadena-de-suministro/README.md) |
| [SE-P47-C009 · Human-in-the-loop, aprobación y acciones reversibles](../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c009-human-in-the-loop-aprobacion-y-acciones-reversibles/README.md) | [Parte 47](../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/README.md) |
| [SE-P48-C003 · Herramientas, permisos y superficies de acción](../classes/part-48-harness-y-agentic-engineering/se-p48-c003-herramientas-permisos-y-superficies-de-accion/README.md) | [Parte 48](../classes/part-48-harness-y-agentic-engineering/README.md) |
| [SE-P48-C010 · AI-DLC, gobierno y vibe coding frente a agentic engineering](../classes/part-48-harness-y-agentic-engineering/se-p48-c010-ai-dlc-gobierno-y-vibe-coding-frente-a-agentic-engineering/README.md) | [Parte 48](../classes/part-48-harness-y-agentic-engineering/README.md) |
| [SE-P23-C007 · Hardware seguro: TEE y atestación](../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c007-hardware-seguro-tee-y-atestacion/README.md) | [Parte 23](../classes/part-23-runtimes-y-plataformas-modernas/README.md) |
| [SE-P23-C009 · Criptografía poscuántica y migración](../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c009-criptografia-poscuantica-y-migracion/README.md) | [Parte 23](../classes/part-23-runtimes-y-plataformas-modernas/README.md) |
| [SE-P23-C010 · Confianza cero en la práctica](../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c010-confianza-cero-en-la-practica/README.md) | [Parte 23](../classes/part-23-runtimes-y-plataformas-modernas/README.md) |
| [SE-P49-C009 · Evals y LLMOps de sistemas con LLM](../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c009-evals-y-llmops-de-sistemas-con-llm/README.md) | [Parte 49](../classes/part-49-patrones-agenticos-y-sistemas-con-llm/README.md) |
| [SE-P49-C010 · Costo, latencia y seguridad en sistemas con LLM](../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c010-costo-latencia-y-seguridad-en-sistemas-con-llm/README.md) | [Parte 49](../classes/part-49-patrones-agenticos-y-sistemas-con-llm/README.md) |

**Cómo recorrerla.** Empieza por [SE-P00-C004](../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c004-etica-interes-publico-y-consecuencias-de-las-decisiones-tecnicas/README.md) para fijar el
primer mecanismo, usa [SE-P38-C001](../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c001-principios-de-seguridad-y-modelos-de-amenaza/README.md) para integrar el
centro de la especialidad y llega a [SE-P50-C012](../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c012-proyecto-sistema-de-ml-operable-con-evidencia/README.md) cuando ya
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
| **Control común o específico** | Reutilizar capacidad cuando la obligación y riesgo coinciden. | Matriz de trazabilidad y brecha explícita. |
| **Evidencia continua o puntual** | Automatizar recolección sin perder contexto y custodia. | Muestra reproducible con propietario. |
| **Cumplir o reducir riesgo** | Distinguir obligación legal criterio auditor y decisión técnica. | Opinión legal identificada y límite documentado. |

La calidad de una decisión no se juzga porque coincida con una herramienta popular.
Debe hacer explícitos contexto, restricciones, alternativas descartadas, coste de
cambio y condición de revisión. En especial, **Control común o específico**, **Evidencia continua o puntual**
y **Cumplir o reducir riesgo** cambian de respuesta cuando cambia el riesgo. Una solución
correcta en un prototipo puede ser irresponsable en un sistema regulado; una solución
robusta para un servicio crítico puede ser desperdicio en una herramienta interna.

## 🚨 Escenario profesional: Auditor solicita prueba y el dashboard actual no demuestra el periodo

**Síntoma.** La organización confunde estado presente con evidencia histórica. La respuesta madura evita convertir la primera
correlación en causa y conserva evidencia antes de modificar el sistema.

![Diagrama de flujo con 6 pasos. Recorrido: «⚠️ Síntoma»; luego «🔎 Hipótesis»; luego «🧯 Contención»; luego «🧠 Diagnóstico»; luego «🛠️ Recuperación»; luego «📚 Prevención».](../site/assets/figures/mermaid-637bdc6ac9.svg)

**Cómo leer el diagrama:** empieza en «⚠️ Síntoma» y sigue las flechas hasta el final del recorrido. Las filas se leen como una serpentina: de izquierda a derecha y, en la fila siguiente, de derecha a izquierda.

1. **Detectar y delimitar:** identifica quién o qué está afectado, desde cuándo y qué
   cambió. Conserva timestamps, versiones, entradas y señales suficientes para no
   destruir la escena al intentar arreglarla.
2. **Investigar:** Rastrear obligación población control frecuencia fuente custodia y excepción. Formula al menos dos hipótesis rivales
   y define qué observación refutaría cada una.
3. **Contener:** reduce blast radius y daño sin prometer una corrección todavía. La
   contención debe ser reversible, visible y compatible con las obligaciones del
   sistema.
4. **Recuperar:** Reconstruir muestra declarar límite corregir retención y probar extracción. Verifica la tarea completa, no sólo que un
   proceso volvió a estar verde.
5. **Aprender:** añade una regresión, señal o control que detecte la misma clase de
   fallo. Documenta qué deuda permanece y quién revisará la acción.

El escenario evalúa método además de resultado. Una recuperación rápida que borra la
causa, oculta pérdida de datos o deja al equipo sin mecanismo preventivo no demuestra
dominio del rol.

## 📊 Señales útiles y límites de las métricas

| Señal | Qué ayuda a observar | Trampa que debe evitarse |
| --- | --- | --- |
| **Controles con evidencia vigente** | Implementaciones demostrables durante la ventana auditada. | Contar políticas aprobadas. |
| **Hallazgos reincidentes** | Causas que reaparecen entre auditorías. | Cerrar por documentación. |
| **Tiempo de obtención** | Capacidad de producir evidencia sin operación heroica. | Automatizar datos irrelevantes. |

Ninguna señal debe convertirse en ranking individual. Combina tendencia cuantitativa,
muestreo de casos, feedback cualitativo y contexto de carga. Declara ventana,
denominador, fuente, exclusiones y quién puede actuar sobre el resultado. Si una
métrica mejora mientras el outcome o el riesgo empeoran, el sistema está optimizando
el indicador y no el trabajo.

## 🧩 Proyecto integrador del rol: Paquete de cumplimiento trazable

**Propósito:** traducir una obligación acotada hasta implementación prueba y evidencia revisable. El resultado esperado es **mapa normativo requisitos controles owners pruebas evidencias excepciones y memo de límites**.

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

1. ¿En qué contexto elegirías **Control común o específico** y qué evidencia te haría cambiar?
2. ¿Cómo distinguirías síntoma, causa y daño en el escenario **Auditor solicita prueba y el dashboard actual no demuestra el periodo**?
3. ¿Qué clase asociada usarías para diseñar el mecanismo y cuál para verificarlo?
4. ¿Qué parte de **Paquete de cumplimiento trazable** no automatizarías todavía y por qué?
5. ¿Qué métrica podría mejorar mientras el sistema empeora y qué guardrail añadirías?
6. ¿Dónde termina la autoridad de este rol y cuándo debe escalar o pedir revisión?

Una respuesta fuerte usa un caso, reconoce incertidumbre y propone una comprobación.
Nombrar una herramienta sin explicar mecanismo, fallo y límite no demuestra la
competencia.

## 🔗 Fuentes primarias y oficiales

- [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html) — **ISO**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [Secure Software Development Framework SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final) — **NIST**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [ACM Code of Ethics and Professional Conduct](https://www.acm.org/code-of-ethics) — **ACM**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.

Las fuentes orientan principios, vocabulario y prácticas; no convierten la guía en una
certificación ni sustituyen la documentación específica del sistema, la jurisdicción
o la tecnología utilizada.
<!-- role-depth:end -->

## 🧪 Evidencia de portafolio

- matriz con alcance, fuente, requisito, control y owner;
- control implementado con prueba positiva y negativa;
- evidencia fechada, íntegra y reproducible;
- excepción con riesgo, expiración y aprobación explícita.

## 📈 Progresión

Security/QA/Systems Analyst → Compliance Engineer → Senior GRC/Compliance Architect.

## ⚠️ Mitos frecuentes

- “Cumplimiento equivale a seguridad.” Es un mínimo contextual, no ausencia de riesgo.
- “Una captura de pantalla es evidencia suficiente.” Puede carecer de origen y repetibilidad.
- “La herramienta conoce la ley.” Automatiza controles definidos, no interpretación jurídica.

## 🚀 Siguientes pasos

1. Elige una obligación pública y declara el caso hipotético.
2. Traza una sola cadena completa con prueba negativa.
3. Cambia el sistema y verifica si la evidencia sigue siendo válida.

---

[⬅️ Volver a las rutas](README.md) · [🏠 Inicio del programa](../README.md)
