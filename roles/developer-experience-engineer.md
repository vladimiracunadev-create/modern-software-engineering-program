# 🧰 Developer Experience Engineer
<!-- role-visual:start -->
<div align="center">

[![Familia](https://img.shields.io/badge/familia-Plataforma-6f42c1?style=for-the-badge)](README.md)
[![Nivel](https://img.shields.io/badge/recorrido-semi--senior%20%E2%86%92%20principal-0969da?style=for-the-badge)](../ROADMAP.md)
[![Núcleo](https://img.shields.io/badge/n%C3%BAcleo-P08%20%C2%B7%20P09%20%C2%B7%20P17%20%C2%B7%20P18%20%C2%B7%20P40%20%C2%B7%20P44%20%C2%B7%20P46%20%C2%B7%20P48-2da44e?style=for-the-badge)](#-partes-y-clases-asociadas)

**La guía conecta trabajo real, decisiones, clases concretas y evidencia defendible.**

</div>
<!-- role-visual:end -->


> Reduce fricción cognitiva y tiempo de feedback mediante herramientas, flujos y
> documentación diseñados a partir de evidencia de quienes desarrollan.
>
> **Entrada habitual:** semi-senior/senior · **Foco:** tooling, onboarding y feedback
> · **Evidencia central:** mejora medida de una tarea de desarrollo real

## 🧭 Qué es y por qué importa

Developer Experience no es “hacer feliz” sin restricciones. Estudia cómo una persona
descubre, configura, comprende, cambia y valida software; luego elimina esperas y
ambigüedad sin esconder decisiones críticas ni imponer métricas dañinas.

## 🗓️ Un día en el puesto

- observar onboarding o una tarea frecuente;
- analizar tiempos de build, test y revisión;
- diseñar CLI, plantilla, SDK o documentación;
- probar el flujo con usuarios no autores;
- medir adopción, satisfacción y regresiones.

## ✅ Responsabilidades y límites

- Responde por problemas de experiencia definidos y medidos.
- Distingue percepción, productividad, calidad y outcome.
- No usa DORA o SPACE para evaluar individuos.
- No automatiza una mala política sin cuestionarla.

## 🧠 Qué necesitas saber

Investigación de usuarios, CLI/SDK, build y test, CI, documentación, arquitectura de
información, plataformas internas, telemetría ética, accesibilidad, cognitive load,
DORA, SPACE, experimentación y gestión del cambio.

## 📚 Tu ruta en el programa

1. Partes [08](../classes/part-08-entornos-herramientas-y-depuracion/README.md)–[10](../classes/part-10-descubrimiento-y-estrategia-de-producto/README.md) para herramientas y discovery.
2. Partes [14](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/README.md) y [16](../classes/part-16-git-colaboracion-y-codigo-abierto/README.md)–[18](../classes/part-18-cli-tui-servicios-y-automatizacion/README.md) para inclusión, colaboración y automatización.
3. Partes [33](../classes/part-33-cloud-plataforma-e-infraestructura/README.md) y [39](../classes/part-39-build-release-y-cadena-de-suministro/README.md), [Parte 40 — CI/CD, IaC y platform engineering](../classes/part-40-ci-cd-iac-y-platform-engineering/README.md) y [Parte 41](../classes/part-41-observabilidad-sre-e-incidentes/README.md) para cloud, cadena de suministro, platform y feedback.
4. [Parte 44](../classes/part-44-gestion-liderazgo-y-practica-profesional/README.md) para organización; partes 46–47 para herramientas con agentes.

<!-- role-depth:start -->
## 🗺️ Sistema profesional del rol

![Diagrama de flujo con 5 pasos. Recorrido: «🎯 Fricción»; luego «🧠 Hipótesis»; luego «🛠️ Herramienta»; luego «🔎 Feedback»; luego «📈 Adopción».](../site/assets/figures/mermaid-1348c52e80.svg)

El gráfico no representa una cascada rígida. Muestra el bucle profesional que este rol
debe poder recorrer: comprender el contexto, tomar una decisión, intervenir, observar
el efecto y convertir lo aprendido en una mejora. En **🧰 Developer Experience Engineer**, saltar directamente a
la herramienta suele ocultar el problema, mientras que terminar sin evidencia deja la
decisión en una opinión. La misión concreta es: Reduce fricción cognitiva y tiempo de feedback mediante herramientas, flujos y documentación diseñados a partir de evidencia de quienes desarrollan. Cada transición
debe conservar supuestos, responsables y una forma de volver atrás.

<table>
<tr>
<td valign="top" width="50%">

### 🎯 Responde por

- decisiones propias de la familia **Plataforma**;
- el resultado observable, no sólo la actividad ejecutada;
- límites, riesgos, operación y deuda residual de su intervención;
- evidencia que otra persona pueda revisar o reproducir.

</td>
<td valign="top" width="50%">

### 🤝 Coordina con

- [🛤️ Platform Engineer](platform-engineer.md); [✍️ Technical Writer / Documentation Engineer](technical-writer.md); [👥 Engineering Manager](engineering-manager.md);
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
| 1 | [Parte 08 · Entornos, herramientas y depuración](../classes/part-08-entornos-herramientas-y-depuracion/README.md) | desarrollada | [SE-P08-C001 · Editores, IDE y servidores de lenguaje](../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c001-editores-ide-y-servidores-de-lenguaje/README.md)<br>[SE-P08-C002 · Depuradores, breakpoints y observación de estado](../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c002-depuradores-breakpoints-y-observacion-de-estado/README.md)<br>[SE-P08-C004 · Compiladores, linters, formatters y análisis estático](../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c004-compiladores-linters-formatters-y-analisis-estatico/README.md)<br>[SE-P08-C008 · Dev Containers y entornos desechables](../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c008-dev-containers-y-entornos-desechables/README.md)<br>[SE-P08-C009 · Reproducción de errores y reducción de casos](../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c009-reproduccion-de-errores-y-reduccion-de-casos/README.md)<br>[SE-P08-C012 · Proyecto: entorno de desarrollo autocontenido](../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c012-proyecto-entorno-de-desarrollo-autocontenido/README.md) | Profundiza **depuración, profiling y reproducción de fallos** desde la responsabilidad del rol. | Expediente de causa raíz. |
| 2 | [Parte 09 · Bibliotecas, paquetes, SDK y automatización](../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/README.md) | desarrollada | [SE-P09-C002 · SemVer, compatibilidad y contratos públicos](../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c002-semver-compatibilidad-y-contratos-publicos/README.md)<br>[SE-P09-C005 · CLI, flags, configuración y códigos de salida](../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c005-cli-flags-configuracion-y-codigos-de-salida/README.md)<br>[SE-P09-C007 · Plugins, extensiones y puntos de integración](../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c007-plugins-extensiones-y-puntos-de-integracion/README.md)<br>[SE-P09-C010 · Diseño de experiencia para desarrolladores](../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c010-diseno-de-experiencia-para-desarrolladores/README.md)<br>[SE-P09-C011 · Taller: empaquetar una capacidad reusable](../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c011-taller-empaquetar-una-capacidad-reusable/README.md)<br>[SE-P09-C012 · Proyecto: SDK y CLI con compatibilidad verificada](../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c012-proyecto-sdk-y-cli-con-compatibilidad-verificada/README.md) | Profundiza **paquetes, SDK, dependencias y compatibilidad** desde la responsabilidad del rol. | Paquete versionado y consumible. |
| 3 | [Parte 17 · Documentación y conocimiento técnico](../classes/part-17-documentacion-y-conocimiento-tecnico/README.md) | desarrollada | [SE-P17-C002 · Tutoriales, how-to, referencia y explicación](../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c002-tutoriales-how-to-referencia-y-explicacion/README.md)<br>[SE-P17-C003 · README, instalación y primer éxito](../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c003-readme-instalacion-y-primer-exito/README.md)<br>[SE-P17-C008 · Docs as code, revisión y publicación](../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c008-docs-as-code-revision-y-publicacion/README.md)<br>[SE-P17-C009 · Búsqueda, glosarios y arquitectura de conocimiento](../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c009-busqueda-glosarios-y-arquitectura-de-conocimiento/README.md) | Profundiza **documentación, decisiones y conocimiento operativo** desde la responsabilidad del rol. | Paquete documental probado por terceros. |
| 4 | [Parte 18 · CLI, TUI, servicios y automatización](../classes/part-18-cli-tui-servicios-y-automatizacion/README.md) | desarrollada | [SE-P18-C001 · Diseño de interfaces de línea de comandos](../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c001-diseno-de-interfaces-de-linea-de-comandos/README.md)<br>[SE-P18-C003 · Configuración, flags, archivos y precedencia](../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c003-configuracion-flags-archivos-y-precedencia/README.md)<br>[SE-P18-C004 · Códigos de salida, errores y diagnóstico](../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c004-codigos-de-salida-errores-y-diagnostico/README.md)<br>[SE-P18-C012 · Proyecto: herramienta operable multiplataforma](../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c012-proyecto-herramienta-operable-multiplataforma/README.md) | Profundiza **interfaces de automatización y procesos durables** desde la responsabilidad del rol. | Herramienta operable e idempotente. |
| 5 | [Parte 40 · CI/CD, IaC y platform engineering](../classes/part-40-ci-cd-iac-y-platform-engineering/README.md) | desarrollada | [SE-P40-C001 · Integración continua y feedback temprano](../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c001-integracion-continua-y-feedback-temprano/README.md)<br>[SE-P40-C002 · Pipelines, jobs, matrices y cachés](../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c002-pipelines-jobs-matrices-y-caches/README.md)<br>[SE-P40-C008 · Entornos preview y datos seguros](../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c008-entornos-preview-y-datos-seguros/README.md)<br>[SE-P40-C009 · Developer portals y capacidades de plataforma](../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c009-developer-portals-y-capacidades-de-plataforma/README.md)<br>[SE-P40-C010 · Métricas DORA y mejora sin gaming](../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c010-metricas-dora-y-mejora-sin-gaming/README.md)<br>[SE-P40-C012 · Proyecto: camino a producción con rollback](../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c012-proyecto-camino-a-produccion-con-rollback/README.md) | Profundiza **CI/CD, IaC, plataforma y DevEx** desde la responsabilidad del rol. | Camino autoservicio con rollback. |
| 6 | [Parte 44 · Gestión, liderazgo y práctica profesional](../classes/part-44-gestion-liderazgo-y-practica-profesional/README.md) | desarrollada | [SE-P44-C002 · Diseño de equipos y ownership](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c002-diseno-de-equipos-y-ownership/README.md)<br>[SE-P44-C003 · Comunicación, facilitación y conflicto](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c003-comunicacion-facilitacion-y-conflicto/README.md)<br>[SE-P44-C004 · Mentoría, feedback y crecimiento](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c004-mentoria-feedback-y-crecimiento/README.md)<br>[SE-P44-C011 · Taller: conducir una revisión de decisión difícil](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c011-taller-conducir-una-revision-de-decision-dificil/README.md) | Profundiza **liderazgo, organización y decisiones** desde la responsabilidad del rol. | Propuesta defendida ante conflicto. |
| 7 | [Parte 46 · Desarrollo de software asistido por IA](../classes/part-46-desarrollo-de-software-asistido-por-ia/README.md) | desarrollada | [SE-P46-C004 · Autocompletado, chat, edición y generación](../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c004-autocompletado-chat-edicion-y-generacion/README.md)<br>[SE-P46-C007 · Revisión, refactorización y explicación asistidas](../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c007-revision-refactorizacion-y-explicacion-asistidas/README.md)<br>[SE-P46-C008 · Context engineering y reducción de ambigüedad](../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c008-context-engineering-y-reduccion-de-ambiguedad/README.md)<br>[SE-P46-C009 · Evals de exactitud, utilidad, costo y latencia](../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c009-evals-de-exactitud-utilidad-costo-y-latencia/README.md) | Profundiza **ingeniería asistida por IA y evaluaciones** desde la responsabilidad del rol. | Cambio asistido con trazabilidad. |
| 8 | [Parte 48 · Harness y agentic engineering](../classes/part-48-harness-y-agentic-engineering/README.md) | desarrollada | [SE-P48-C002 · Instrucciones de repositorio y cumplimiento determinista](../classes/part-48-harness-y-agentic-engineering/se-p48-c002-instrucciones-de-repositorio-y-cumplimiento-determinista/README.md)<br>[SE-P48-C003 · Herramientas, permisos y superficies de acción](../classes/part-48-harness-y-agentic-engineering/se-p48-c003-herramientas-permisos-y-superficies-de-accion/README.md)<br>[SE-P48-C004 · Gestión de contexto, resets y handoffs](../classes/part-48-harness-y-agentic-engineering/se-p48-c004-gestion-de-contexto-resets-y-handoffs/README.md)<br>[SE-P48-C007 · Verificación, gates y menú único de validación](../classes/part-48-harness-y-agentic-engineering/se-p48-c007-verificacion-gates-y-menu-unico-de-validacion/README.md) | Profundiza **harness, contexto, herramientas y bucles de agentes** desde la responsabilidad del rol. | Harness mínimo gobernado y evaluado. |

### ✅ Clases ya desarrolladas que sostienen la ruta hoy

El núcleo anterior apunta a la capacidad profesional completa. Estas clases de apoyo,
de las Partes [00](../classes/part-00-ingenieria-de-software-como-profesion/README.md)–[51](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) (`SE-P00-C001`–`SE-P51-C012`), también tienen contenido desarrollado y
permiten practicar el rol desde otros ángulos:

| Clase desarrollada | Parte |
| --- | --- |
| [SE-P08-C003 · Profilers de CPU, memoria, I/O y red](../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c003-profilers-de-cpu-memoria-i-o-y-red/README.md) | [Parte 08](../classes/part-08-entornos-herramientas-y-depuracion/README.md) |
| [SE-P08-C005 · REPL, notebooks y desarrollo exploratorio](../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c005-repl-notebooks-y-desarrollo-exploratorio/README.md) | [Parte 08](../classes/part-08-entornos-herramientas-y-depuracion/README.md) |
| [SE-P16-C004 · Pull requests y revisión basada en riesgo](../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c004-pull-requests-y-revision-basada-en-riesgo/README.md) | [Parte 16](../classes/part-16-git-colaboracion-y-codigo-abierto/README.md) |
| [SE-P35-C010 · Flakiness, diagnóstico y mantenimiento](../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c010-flakiness-diagnostico-y-mantenimiento/README.md) | [Parte 35](../classes/part-35-estrategia-y-tecnicas-de-prueba/README.md) |
| [SE-P45-C002 · TDD: ciclo rojo-verde-refactor y diseño emergente](../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c002-tdd-ciclo-rojo-verde-refactor-y-diseno-emergente/README.md) | [Parte 45](../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md) |
| [SE-P45-C004 · BDD: ejemplos, conversación y lenguaje compartido](../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c004-bdd-ejemplos-conversacion-y-lenguaje-compartido/README.md) | [Parte 45](../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md) |
| [SE-P45-C008 · SDD: spec-first, spec-anchored y spec-as-source](../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c008-sdd-spec-first-spec-anchored-y-spec-as-source/README.md) | [Parte 45](../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md) |

**Cómo recorrerla.** Empieza por [SE-P08-C001](../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c001-editores-ide-y-servidores-de-lenguaje/README.md) para fijar el
primer mecanismo, usa [SE-P18-C012](../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c012-proyecto-herramienta-operable-multiplataforma/README.md) para integrar el
centro de la especialidad y llega a [SE-P48-C007](../classes/part-48-harness-y-agentic-engineering/se-p48-c007-verificacion-gates-y-menu-unico-de-validacion/README.md) cuando ya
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
| **Automatizar o enseñar** | Eliminar trabajo accidental sin ocultar modelos que se deben comprender. | Observación de onboarding y soporte. |
| **Velocidad o comprensión** | Acortar feedback conservando diagnóstico accionable. | Tiempo hasta causa no sólo hasta rojo. |
| **Uniformidad o autonomía** | Estandarizar interfaces y seguridad dejando decisiones de dominio. | Encuesta cualitativa más datos de uso. |

La calidad de una decisión no se juzga porque coincida con una herramienta popular.
Debe hacer explícitos contexto, restricciones, alternativas descartadas, coste de
cambio y condición de revisión. En especial, **Automatizar o enseñar**, **Velocidad o comprensión**
y **Uniformidad o autonomía** cambian de respuesta cuando cambia el riesgo. Una solución
correcta en un prototipo puede ser irresponsable en un sistema regulado; una solución
robusta para un servicio crítico puede ser desperdicio en una herramienta interna.

## 🚨 Escenario profesional: Una plantilla acelera el inicio pero produce servicios imposibles de depurar

**Síntoma.** El camino feliz omitió telemetría y límites operativos. La respuesta madura evita convertir la primera
correlación en causa y conserva evidencia antes de modificar el sistema.

![Diagrama de flujo con 6 pasos. Recorrido: «⚠️ Síntoma»; luego «🔎 Hipótesis»; luego «🧯 Contención»; luego «🧠 Diagnóstico»; luego «🛠️ Recuperación»; luego «📚 Prevención».](../site/assets/figures/mermaid-637bdc6ac9.svg)

**Cómo leer el diagrama:** empieza en «⚠️ Síntoma» y sigue las flechas hasta el final del recorrido. Las filas se leen como una serpentina: de izquierda a derecha y, en la fila siguiente, de derecha a izquierda.

1. **Detectar y delimitar:** identifica quién o qué está afectado, desde cuándo y qué
   cambió. Conserva timestamps, versiones, entradas y señales suficientes para no
   destruir la escena al intentar arreglarla.
2. **Investigar:** Observar uso real configuración errores feedback y handoff. Formula al menos dos hipótesis rivales
   y define qué observación refutaría cada una.
3. **Contener:** reduce blast radius y daño sin prometer una corrección todavía. La
   contención debe ser reversible, visible y compatible con las obligaciones del
   sistema.
4. **Recuperar:** Corregir golden path migrar consumidores y medir comprensión. Verifica la tarea completa, no sólo que un
   proceso volvió a estar verde.
5. **Aprender:** añade una regresión, señal o control que detecte la misma clase de
   fallo. Documenta qué deuda permanece y quién revisará la acción.

El escenario evalúa método además de resultado. Una recuperación rápida que borra la
causa, oculta pérdida de datos o deja al equipo sin mecanismo preventivo no demuestra
dominio del rol.

## 📊 Señales útiles y límites de las métricas

| Señal | Qué ayuda a observar | Trampa que debe evitarse |
| --- | --- | --- |
| **Tiempo hasta primer cambio** | Capacidad de contribuir con contexto mínimo. | Medir sólo clon a build. |
| **Tiempo de feedback** | Duración hasta señal accionable en edición y CI. | Hacer checks rápidos pero inútiles. |
| **Interrupciones de soporte** | Fricción no resuelta por autoservicio y documentación. | Convertir menos tickets en objetivo aislado. |

Ninguna señal debe convertirse en ranking individual. Combina tendencia cuantitativa,
muestreo de casos, feedback cualitativo y contexto de carga. Declara ventana,
denominador, fuente, exclusiones y quién puede actuar sobre el resultado. Si una
métrica mejora mientras el outcome o el riesgo empeoran, el sistema está optimizando
el indicador y no el trabajo.

## 🧩 Proyecto integrador del rol: Experiencia de desarrollo medible

**Propósito:** reducir una fricción real desde investigación hasta adopción sostenible. El resultado esperado es **journey map baseline prototipo herramienta documentación experimento métricas SPACE/DORA con límites**.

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

1. ¿En qué contexto elegirías **Automatizar o enseñar** y qué evidencia te haría cambiar?
2. ¿Cómo distinguirías síntoma, causa y daño en el escenario **Una plantilla acelera el inicio pero produce servicios imposibles de depurar**?
3. ¿Qué clase asociada usarías para diseñar el mecanismo y cuál para verificarlo?
4. ¿Qué parte de **Experiencia de desarrollo medible** no automatizarías todavía y por qué?
5. ¿Qué métrica podría mejorar mientras el sistema empeora y qué guardrail añadirías?
6. ¿Dónde termina la autoridad de este rol y cuándo debe escalar o pedir revisión?

Una respuesta fuerte usa un caso, reconoce incertidumbre y propone una comprobación.
Nombrar una herramienta sin explicar mecanismo, fallo y límite no demuestra la
competencia.

## 🔗 Fuentes primarias y oficiales

- [DORA software delivery performance metrics](https://dora.dev/guides/dora-metrics/) — **Google Cloud**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [Development Container Specification](https://containers.dev/implementors/spec/) — **Dev Container Specification maintainers**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) — **IEEE Computer Society**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.

Las fuentes orientan principios, vocabulario y prácticas; no convierten la guía en una
certificación ni sustituyen la documentación específica del sistema, la jurisdicción
o la tecnología utilizada.
<!-- role-depth:end -->

## 🧪 Evidencia de portafolio

- estudio de una tarea con baseline cualitativo y cuantitativo;
- herramienta o golden path probado por usuarios;
- medición antes/después con límites y efectos secundarios;
- plan de adopción, soporte y deprecación.

## 📈 Progresión

Developer/Tooling Engineer → DevEx Engineer → Senior/Staff DevEx o Platform Product Lead.

## ⚠️ Mitos frecuentes

- “DevEx es comprar herramientas.” La integración y el flujo determinan el valor.
- “Menos pasos siempre es mejor.” Algunos controles hacen visible un riesgo necesario.
- “Adopción obligatoria demuestra éxito.” Puede ocultar rechazo y workarounds.

## 🚀 Siguientes pasos

1. Observa una tarea completa antes de proponer solución.
2. Mide espera, errores y carga cognitiva con privacidad.
3. Prueba un cambio pequeño y conserva una salida reversible.

---

[⬅️ Volver a las rutas](README.md) · [🏠 Inicio del programa](../README.md)
