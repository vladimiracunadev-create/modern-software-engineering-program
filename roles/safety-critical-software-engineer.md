# 🛡️ Safety-Critical Software Engineer
<!-- role-visual:start -->
<div align="center">

[![Familia](https://img.shields.io/badge/familia-Sistemas%20cr%C3%ADticos-6f42c1?style=for-the-badge)](README.md)
[![Nivel](https://img.shields.io/badge/recorrido-senior%20%E2%86%92%20principal-0969da?style=for-the-badge)](../ROADMAP.md)
[![Núcleo](https://img.shields.io/badge/n%C3%BAcleo-P04%20%C2%B7%20P12%20%C2%B7%20P13%20%C2%B7%20P22%20%C2%B7%20P35%20%C2%B7%20P36%20%C2%B7%20P37%20%C2%B7%20P38%20%C2%B7%20P45-2da44e?style=for-the-badge)](#-partes-y-clases-asociadas)

**La guía conecta trabajo real, decisiones, clases concretas y evidencia defendible.**

</div>
<!-- role-visual:end -->


> Traduce peligros del dominio en requisitos, arquitectura, verificación y evidencia
> capaces de sostener una afirmación de seguridad limitada y auditable.
>
> **Entrada habitual:** semi-senior/senior · **Foco:** safety, hazards y assurance
> · **Evidencia central:** cadena peligro → requisito → control → prueba → evidencia

## 🧭 Qué es y por qué importa

En medicina, transporte, industria o aeroespacio, un fallo puede causar daño físico.
Este rol no “certifica” por intuición: define contexto, analiza hazards, diseña
controles independientes y conserva evidencia bajo el estándar aplicable.

## 🗓️ Un día en el puesto

- revisar un hazard y sus supuestos operacionales;
- convertir mitigaciones en requisitos trazables;
- analizar modos de fallo y cobertura diagnóstica;
- revisar independencia, cambios y evidencia de pruebas;
- coordinar con dominio, hardware, calidad y autoridad evaluadora.

## ✅ Responsabilidades y límites

- Responde por rigor, trazabilidad y límites de las afirmaciones de safety.
- Separa seguridad funcional de ciberseguridad y conecta ambas cuando interactúan.
- No declara conformidad sin jurisdicción, estándar y evidencia aplicables.
- No sustituye especialistas médicos, industriales o regulatorios.

## 🧠 Qué necesitas saber

Requisitos, invariantes, máquinas de estado, métodos formales, hazard analysis,
redundancia, independencia, testing basado en riesgo, configuración, cambios,
factores humanos, incidentes y ciclos de vida largos.

## 📚 Tu ruta en el programa

1. Partes [00](../classes/part-00-ingenieria-de-software-como-profesion/README.md), [04](../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md) y [10](../classes/part-10-descubrimiento-y-estrategia-de-producto/README.md)–[17](../classes/part-17-documentacion-y-conocimiento-tecnico/README.md) para ética, modelos y trazabilidad.
2. [Parte 24 — Software especializado y dominios](../classes/part-24-software-especializado-y-dominios/README.md).
3. Partes [22](../classes/part-22-embedded-iot-y-tiempo-real/README.md) y [25](../classes/part-25-diseno-patrones-y-refactorizacion/README.md)–[32](../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md) para tiempo real, arquitectura y fallos.
4. Partes [35](../classes/part-35-estrategia-y-tecnicas-de-prueba/README.md)–[36](../classes/part-36-calidad-rendimiento-y-resiliencia/README.md) y [38](../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md)–[39](../classes/part-39-build-release-y-cadena-de-suministro/README.md) para verificación, resiliencia, seguridad y configuración.
5. Partes [41](../classes/part-41-observabilidad-sre-e-incidentes/README.md) y [43](../classes/part-43-mantenimiento-y-modernizacion-legacy/README.md)–[44](../classes/part-44-gestion-liderazgo-y-practica-profesional/README.md) para incidentes, retiro y liderazgo.

<!-- role-depth:start -->
## 🗺️ Sistema profesional del rol

![Diagrama de flujo con 5 pasos. Recorrido: «🎯 Hazard»; luego «🧠 Requisito»; luego «🛠️ Control»; luego «🔎 Verificación»; luego «📈 Assurance».](../site/assets/figures/mermaid-f262d149ab.svg)

El gráfico no representa una cascada rígida. Muestra el bucle profesional que este rol
debe poder recorrer: comprender el contexto, tomar una decisión, intervenir, observar
el efecto y convertir lo aprendido en una mejora. En **🛡️ Safety-Critical Software Engineer**, saltar directamente a
la herramienta suele ocultar el problema, mientras que terminar sin evidencia deja la
decisión en una opinión. La misión concreta es: Traduce peligros del dominio en requisitos, arquitectura, verificación y evidencia capaces de sostener una afirmación de seguridad limitada y auditable. Cada transición
debe conservar supuestos, responsables y una forma de volver atrás.

<table>
<tr>
<td valign="top" width="50%">

### 🎯 Responde por

- decisiones propias de la familia **Sistemas críticos**;
- el resultado observable, no sólo la actividad ejecutada;
- límites, riesgos, operación y deuda residual de su intervención;
- evidencia que otra persona pueda revisar o reproducir.

</td>
<td valign="top" width="50%">

### 🤝 Coordina con

- [🔌 Embedded & IoT Engineer](embedded-iot-engineer.md); [🧾 Requirements Engineer / Business Systems Analyst](requirements-engineer.md); [⚖️ Compliance Engineer](compliance-engineer.md);
- producto y personas usuarias cuando cambia una tarea o outcome;
- seguridad, privacidad, accesibilidad y operación según el riesgo;
- quienes mantendrán el sistema después de la entrega.

</td>
</tr>
</table>

El título no concede autoridad automática. El alcance real depende del equipo, la
industria y la criticidad. Esta guía describe un recorrido desde **senior → principal**, pero una
vacante se evalúa por las decisiones que permite tomar, los sistemas que pone bajo
responsabilidad y la evidencia exigida, no por el nombre del cargo.

## 🧱 Partes y clases asociadas

La ruta distingue **parte** —unidad curricular con una capacidad acumulativa— de
**clase asociada** —punto concreto donde se estudia un mecanismo o una decisión. Las
clases siguientes forman el núcleo; no eliminan los prerrequisitos indicados en sus
propias páginas ni convierten en opcional la base común.

| Orden | Parte del programa | Estado | Clases clave | Por qué entra en esta ruta | Evidencia de transferencia |
| ---: | --- | --- | --- | --- | --- |
| 1 | [Parte 04 · Pensamiento computacional y resolución de problemas](../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md) | desarrollada | [SE-P04-C004 · Invariantes, precondiciones y poscondiciones](../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c004-invariantes-precondiciones-y-poscondiciones/README.md)<br>[SE-P04-C005 · Recursión, inducción y razonamiento estructural](../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c005-recursion-induccion-y-razonamiento-estructural/README.md)<br>[SE-P04-C006 · Algoritmos, corrección y terminación](../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c006-algoritmos-correccion-y-terminacion/README.md)<br>[SE-P04-C009 · Modelado de estado, transiciones y eventos](../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c009-modelado-de-estado-transiciones-y-eventos/README.md) | Profundiza **invariantes, complejidad y resolución sistemática** desde la responsabilidad del rol. | Especificación contrastable. |
| 2 | [Parte 12 · Ingeniería de requisitos](../classes/part-12-ingenieria-de-requisitos/README.md) | desarrollada | [SE-P12-C003 · Atributos de calidad y restricciones](../classes/part-12-ingenieria-de-requisitos/se-p12-c003-atributos-de-calidad-y-restricciones/README.md)<br>[SE-P12-C007 · Trazabilidad desde necesidad hasta evidencia](../classes/part-12-ingenieria-de-requisitos/se-p12-c007-trazabilidad-desde-necesidad-hasta-evidencia/README.md)<br>[SE-P12-C008 · Requisitos regulatorios, de datos y seguridad](../classes/part-12-ingenieria-de-requisitos/se-p12-c008-requisitos-regulatorios-de-datos-y-seguridad/README.md)<br>[SE-P12-C010 · Ambigüedad, contradicción e incompletitud](../classes/part-12-ingenieria-de-requisitos/se-p12-c010-ambiguedad-contradiccion-e-incompletitud/README.md) | Profundiza **requisitos, restricciones y trazabilidad** desde la responsabilidad del rol. | Baseline de requisitos revisable. |
| 3 | [Parte 13 · Especificaciones, contratos y modelos](../classes/part-13-especificaciones-contratos-y-modelos/README.md) | desarrollada | [SE-P13-C001 · Especificación informal, semiformal y formal](../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c001-especificacion-informal-semiformal-y-formal/README.md)<br>[SE-P13-C003 · Contratos, invariantes y diseño por contrato](../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c003-contratos-invariantes-y-diseno-por-contrato/README.md)<br>[SE-P13-C005 · Máquinas de estado y model checking introductorio](../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c005-maquinas-de-estado-y-model-checking-introductorio/README.md)<br>[SE-P13-C010 · Especificaciones ejecutables y pruebas contractuales](../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c010-especificaciones-ejecutables-y-pruebas-contractuales/README.md) | Profundiza **contratos, modelos e invariantes verificables** desde la responsabilidad del rol. | Especificación trazable. |
| 4 | [Parte 22 · Embedded, IoT y tiempo real](../classes/part-22-embedded-iot-y-tiempo-real/README.md) | desarrollada | [SE-P22-C004 · Sistemas de tiempo real y deadlines](../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c004-sistemas-de-tiempo-real-y-deadlines/README.md)<br>[SE-P22-C005 · Interrupciones, concurrencia y estado compartido](../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c005-interrupciones-concurrencia-y-estado-compartido/README.md)<br>[SE-P22-C010 · Safety, seguridad y vida útil prolongada](../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c010-safety-seguridad-y-vida-util-prolongada/README.md)<br>[SE-P22-C011 · Taller: modelar fallos físicos y digitales](../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c011-taller-modelar-fallos-fisicos-y-digitales/README.md) | Profundiza **firmware, tiempo real, OTA y dispositivo** desde la responsabilidad del rol. | Sistema simulado recuperable. |
| 5 | [Parte 35 · Estrategia y técnicas de prueba](../classes/part-35-estrategia-y-tecnicas-de-prueba/README.md) | desarrollada | [SE-P35-C001 · Calidad por riesgo y propósito de las pruebas](../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c001-calidad-por-riesgo-y-proposito-de-las-pruebas/README.md)<br>[SE-P35-C005 · Pruebas basadas en propiedades y modelos](../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c005-pruebas-basadas-en-propiedades-y-modelos/README.md)<br>[SE-P35-C006 · Mutación, fuzzing y generación de casos](../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md)<br>[SE-P35-C011 · Taller: demostrar que una prueba detecta defectos](../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c011-taller-demostrar-que-una-prueba-detecta-defectos/README.md) | Profundiza **estrategia de pruebas guiada por riesgo** desde la responsabilidad del rol. | Suite que demuestra detección de defectos. |
| 6 | [Parte 36 · Calidad, rendimiento y resiliencia](../classes/part-36-calidad-rendimiento-y-resiliencia/README.md) | desarrollada | [SE-P36-C002 · Revisión, análisis estático y quality gates](../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c002-revision-analisis-estatico-y-quality-gates/README.md)<br>[SE-P36-C006 · Timeouts, retries, backoff y jitter](../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c006-timeouts-retries-backoff-y-jitter/README.md)<br>[SE-P36-C007 · Circuit breakers, bulkheads y degradación](../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c007-circuit-breakers-bulkheads-y-degradacion/README.md)<br>[SE-P36-C008 · Disponibilidad, durabilidad y recuperación](../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c008-disponibilidad-durabilidad-y-recuperacion/README.md) | Profundiza **calidad, rendimiento y resiliencia** desde la responsabilidad del rol. | Informe medido y game day. |
| 7 | [Parte 37 · Sistemas críticos, tiempo real y normas de seguridad](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/README.md) | desarrollada | [SE-P37-C001 · Riesgo, peligro y seguridad funcional: HARA, FMEA, FTA y STPA](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c001-riesgo-peligro-y-seguridad-funcional-hara-fmea-fta-y-stpa/README.md)<br>[SE-P37-C002 · IEC 61508 y niveles de integridad de seguridad](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c002-iec-61508-y-niveles-de-integridad-de-seguridad/README.md)<br>[SE-P37-C006 · Casos de seguridad y trazabilidad](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c006-casos-de-seguridad-y-trazabilidad/README.md)<br>[SE-P37-C007 · RTOS y planificación de tiempo real](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c007-rtos-y-planificacion-de-tiempo-real/README.md)<br>[SE-P37-C009 · Verificación formal y model checking: TLA+, SPARK y Alloy](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c009-verificacion-formal-y-model-checking-tla-spark-y-alloy/README.md)<br>[SE-P37-C010 · Verificación y cobertura: MC/DC, HIL y SIL](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c010-verificacion-y-cobertura-mc-dc-hil-y-sil/README.md) | Profundiza **sistemas críticos, tiempo real y normas de seguridad** desde la responsabilidad del rol. | Paquete de aseguramiento de un controlador. |
| 8 | [Parte 38 · Seguridad, privacidad y cumplimiento](../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md) | desarrollada | [SE-P38-C001 · Principios de seguridad y modelos de amenaza](../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c001-principios-de-seguridad-y-modelos-de-amenaza/README.md)<br>[SE-P38-C008 · Secure SDLC, abuso y pruebas negativas](../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/README.md)<br>[SE-P38-C009 · Vulnerabilidades, divulgación y respuesta](../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c009-vulnerabilidades-divulgacion-y-respuesta/README.md)<br>[SE-P38-C010 · Cumplimiento, evidencia y límites legales](../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c010-cumplimiento-evidencia-y-limites-legales/README.md) | Profundiza **seguridad, privacidad y cumplimiento** desde la responsabilidad del rol. | Controles con pruebas y evidencia. |
| 9 | [Parte 45 · Metodologías de desarrollo: de TDD a ODD](../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md) | desarrollada | [SE-P45-C001 · Mapa de metodologías: qué decide cada una y cómo elegir](../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c001-mapa-de-metodologias-que-decide-cada-una-y-como-elegir/README.md)<br>[SE-P45-C002 · TDD: ciclo rojo-verde-refactor y diseño emergente](../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c002-tdd-ciclo-rojo-verde-refactor-y-diseno-emergente/README.md)<br>[SE-P45-C005 · ATDD y Specification by Example: aceptación ejecutable](../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c005-atdd-y-specification-by-example-aceptacion-ejecutable/README.md)<br>[SE-P45-C007 · Diseño por contrato y pruebas de contrato como oráculo](../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c007-diseno-por-contrato-y-pruebas-de-contrato-como-oraculo/README.md) | Profundiza **metodologías de desarrollo con evidencia de equipo** desde la responsabilidad del rol. | Política metodológica con evidencia. |

### ✅ Clases ya desarrolladas que sostienen la ruta hoy

El núcleo anterior apunta a la capacidad profesional completa. Estas clases de apoyo,
de las Partes [00](../classes/part-00-ingenieria-de-software-como-profesion/README.md)–[51](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) (`SE-P00-C001`–`SE-P51-C012`), también tienen contenido desarrollado y
permiten practicar el rol desde otros ángulos:

| Clase desarrollada | Parte |
| --- | --- |
| [SE-P13-C004 · Modelos estructurales, conductuales y de información](../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c004-modelos-estructurales-conductuales-y-de-informacion/README.md) | [Parte 13](../classes/part-13-especificaciones-contratos-y-modelos/README.md) |
| [SE-P15-C007 · Riesgos, supuestos, issues y decisiones](../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c007-riesgos-supuestos-issues-y-decisiones/README.md) | [Parte 15](../classes/part-15-procesos-planificacion-y-estimacion/README.md) |
| [SE-P24-C003 · Machine learning como componente de producto](../classes/part-24-software-especializado-y-dominios/se-p24-c003-machine-learning-como-componente-de-producto/README.md) | [Parte 24](../classes/part-24-software-especializado-y-dominios/README.md) |
| [SE-P24-C007 · Salud, datos sensibles y sistemas regulados](../classes/part-24-software-especializado-y-dominios/se-p24-c007-salud-datos-sensibles-y-sistemas-regulados/README.md) | [Parte 24](../classes/part-24-software-especializado-y-dominios/README.md) |
| [SE-P24-C011 · Taller: comparar riesgos entre dominios](../classes/part-24-software-especializado-y-dominios/se-p24-c011-taller-comparar-riesgos-entre-dominios/README.md) | [Parte 24](../classes/part-24-software-especializado-y-dominios/README.md) |
| [SE-P41-C009 · Postmortems sin culpa y aprendizaje](../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c009-postmortems-sin-culpa-y-aprendizaje/README.md) | [Parte 41](../classes/part-41-observabilidad-sre-e-incidentes/README.md) |
| [SE-P41-C010 · Continuidad, disaster recovery y ejercicios](../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c010-continuidad-disaster-recovery-y-ejercicios/README.md) | [Parte 41](../classes/part-41-observabilidad-sre-e-incidentes/README.md) |
| [SE-P37-C003 · Automoción: ISO 26262 y niveles ASIL](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c003-automocion-iso-26262-y-niveles-asil/README.md) | [Parte 37](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/README.md) |
| [SE-P37-C004 · Aviación: DO-178C, DO-254 y ARP4754](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c004-aviacion-do-178c-do-254-y-arp4754/README.md) | [Parte 37](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/README.md) |
| [SE-P37-C005 · Dispositivos médicos: IEC 62304](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c005-dispositivos-medicos-iec-62304/README.md) | [Parte 37](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/README.md) |
| [SE-P37-C008 · Codificación segura: MISRA y CERT](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c008-codificacion-segura-misra-y-cert/README.md) | [Parte 37](../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/README.md) |
| [SE-P23-C006 · Contenedores, microVM y sandboxes](../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c006-contenedores-microvm-y-sandboxes/README.md) | [Parte 23](../classes/part-23-runtimes-y-plataformas-modernas/README.md) |
| [SE-P23-C007 · Hardware seguro: TEE y atestación](../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c007-hardware-seguro-tee-y-atestacion/README.md) | [Parte 23](../classes/part-23-runtimes-y-plataformas-modernas/README.md) |

**Cómo recorrerla.** Empieza por [SE-P04-C004](../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c004-invariantes-precondiciones-y-poscondiciones/README.md) para fijar el
primer mecanismo, usa [SE-P35-C011](../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c011-taller-demostrar-que-una-prueba-detecta-defectos/README.md) para integrar el
centro de la especialidad y llega a [SE-P45-C007](../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c007-diseno-por-contrato-y-pruebas-de-contrato-como-oraculo/README.md) cuando ya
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
| **Disponibilidad o estado seguro** | Definir qué degradación evita daño y cuál lo incrementa. | Análisis de hazards más prueba de transición. |
| **Prueba o demostración formal** | Usar rigor proporcional a criticidad y modelo disponible. | Trazabilidad de propiedades supuestos y contraejemplos. |
| **Cambio o recertificación** | Aislar impacto y conservar evidencia de configuración. | Baseline revisada y análisis de regresión. |

La calidad de una decisión no se juzga porque coincida con una herramienta popular.
Debe hacer explícitos contexto, restricciones, alternativas descartadas, coste de
cambio y condición de revisión. En especial, **Disponibilidad o estado seguro**, **Prueba o demostración formal**
y **Cambio o recertificación** cambian de respuesta cuando cambia el riesgo. Una solución
correcta en un prototipo puede ser irresponsable en un sistema regulado; una solución
robusta para un servicio crítico puede ser desperdicio en una herramienta interna.

## 🚨 Escenario profesional: Sensor inconsistente activa una decisión peligrosa

**Síntoma.** Dos entradas plausibles violan un supuesto no documentado. La respuesta madura evita convertir la primera
correlación en causa y conserva evidencia antes de modificar el sistema.

![Diagrama de flujo con 6 pasos. Recorrido: «⚠️ Síntoma»; luego «🔎 Hipótesis»; luego «🧯 Contención»; luego «🧠 Diagnóstico»; luego «🛠️ Recuperación»; luego «📚 Prevención».](../site/assets/figures/mermaid-637bdc6ac9.svg)

**Cómo leer el diagrama:** empieza en «⚠️ Síntoma» y sigue las flechas hasta el final del recorrido. Las filas se leen como una serpentina: de izquierda a derecha y, en la fila siguiente, de derecha a izquierda.

1. **Detectar y delimitar:** identifica quién o qué está afectado, desde cuándo y qué
   cambió. Conserva timestamps, versiones, entradas y señales suficientes para no
   destruir la escena al intentar arreglarla.
2. **Investigar:** Rastrear hazard requisito invariante modelo y evidencia de prueba. Formula al menos dos hipótesis rivales
   y define qué observación refutaría cada una.
3. **Contener:** reduce blast radius y daño sin prometer una corrección todavía. La
   contención debe ser reversible, visible y compatible con las obligaciones del
   sistema.
4. **Recuperar:** Pasar a estado seguro aislar entrada y revisar el argumento de assurance. Verifica la tarea completa, no sólo que un
   proceso volvió a estar verde.
5. **Aprender:** añade una regresión, señal o control que detecte la misma clase de
   fallo. Documenta qué deuda permanece y quién revisará la acción.

El escenario evalúa método además de resultado. Una recuperación rápida que borra la
causa, oculta pérdida de datos o deja al equipo sin mecanismo preventivo no demuestra
dominio del rol.

## 📊 Señales útiles y límites de las métricas

| Señal | Qué ayuda a observar | Trampa que debe evitarse |
| --- | --- | --- |
| **Cobertura de hazards** | Peligros con controles y pruebas trazables. | Contar requisitos sin severidad. |
| **Defectos de escape críticos** | Fallos que invalidan una garantía de seguridad. | Mezclar incidentes menores y catastróficos. |
| **Tiempo hasta estado seguro** | Capacidad de detectar y mitigar condición peligrosa. | Optimizar disponibilidad sobre seguridad. |

Ninguna señal debe convertirse en ranking individual. Combina tendencia cuantitativa,
muestreo de casos, feedback cualitativo y contexto de carga. Declara ventana,
denominador, fuente, exclusiones y quién puede actuar sobre el resultado. Si una
métrica mejora mientras el outcome o el riesgo empeoran, el sistema está optimizando
el indicador y no el trabajo.

## 🧩 Proyecto integrador del rol: Caso de assurance trazable

**Propósito:** demostrar cómo un hazard se convierte en requisito control prueba y evidencia. El resultado esperado es **modelo de estados invariantes matriz de trazabilidad pruebas negativas y revisión independiente**.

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

1. ¿En qué contexto elegirías **Disponibilidad o estado seguro** y qué evidencia te haría cambiar?
2. ¿Cómo distinguirías síntoma, causa y daño en el escenario **Sensor inconsistente activa una decisión peligrosa**?
3. ¿Qué clase asociada usarías para diseñar el mecanismo y cuál para verificarlo?
4. ¿Qué parte de **Caso de assurance trazable** no automatizarías todavía y por qué?
5. ¿Qué métrica podría mejorar mientras el sistema empeora y qué guardrail añadirías?
6. ¿Dónde termina la autoridad de este rol y cuándo debe escalar o pedir revisión?

Una respuesta fuerte usa un caso, reconoce incertidumbre y propone una comprobación.
Nombrar una herramienta sin explicar mecanismo, fallo y límite no demuestra la
competencia.

## 🔗 Fuentes primarias y oficiales

- [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html) — **ISO**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [ACM Code of Ethics and Professional Conduct](https://www.acm.org/code-of-ethics) — **ACM**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) — **IEEE Computer Society**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.

Las fuentes orientan principios, vocabulario y prácticas; no convierten la guía en una
certificación ni sustituyen la documentación específica del sistema, la jurisdicción
o la tecnología utilizada.
<!-- role-depth:end -->

## 🧪 Evidencia de portafolio

- análisis de hazards con contexto y límites;
- matriz trazable de requisitos, controles y pruebas;
- modelo de estado con propiedad y contraejemplo;
- caso de assurance que distingue evidencia de afirmación.

## 📈 Progresión

Software/Verification Engineer → Safety Engineer → Senior → Safety Architect/Lead.

## ⚠️ Mitos frecuentes

- “Más pruebas garantizan seguridad.” Sin modelo de riesgo no se conoce su suficiencia.
- “Cumplir un estándar elimina responsabilidad.” El contexto real sigue mandando.
- “Formal significa infalible.” Un modelo puede omitir el supuesto decisivo.

## 🚀 Siguientes pasos

1. Selecciona un caso hipotético y declara su contexto sin afirmar certificación.
2. Traza un hazard hasta una prueba y un límite residual.
3. Revisa qué cambio invalidaría la evidencia.

---

[⬅️ Volver a las rutas](README.md) · [🏠 Inicio del programa](../README.md)
