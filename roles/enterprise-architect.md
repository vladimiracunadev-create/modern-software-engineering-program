# 🏢 Enterprise Architect
<!-- role-visual:start -->
<div align="center">

[![Familia](https://img.shields.io/badge/familia-Arquitectura%20empresarial-6f42c1?style=for-the-badge)](README.md)
[![Nivel](https://img.shields.io/badge/recorrido-senior%20%E2%86%92%20principal-0969da?style=for-the-badge)](../ROADMAP.md)
[![Núcleo](https://img.shields.io/badge/n%C3%BAcleo-P10%20%C2%B7%20P11%20%C2%B7%20P51%20%C2%B7%20P27%20%C2%B7%20P28%20%C2%B7%20P44-2da44e?style=for-the-badge)](#-partes-y-clases-asociadas)

**La guía conecta trabajo real, decisiones, clases concretas y evidencia defendible.**

</div>
<!-- role-visual:end -->


> Conecta la estrategia de una organización con sus capacidades, aplicaciones, datos y tecnología,
> decide dónde invertir y qué retirar, y gobierna la arquitectura para que las decisiones locales no
> destruyan la coherencia del conjunto.
>
> **Entrada habitual:** senior · **Foco:** capacidades, brechas, decisiones y gobierno · **Evidencia central:** dossier trazable de estrategia a hoja de ruta

## 🧭 Qué es y por qué importa

Una institución no es una aplicación: es un conjunto de capacidades que cambian a velocidades distintas. La arquitectura empresarial responde a preguntas que ningún equipo individual puede contestar: qué capacidades sostienen la estrategia, cuáles están duplicadas, dónde falta inversión y en qué orden conviene cambiar.

Este rol no dibuja diagramas por costumbre. Construye un modelo mínimo y verificable de la institución, lo contrasta con la realidad de los sistemas y convierte cada brecha en una decisión con dueño, costo y fecha. Un modelo que nadie usa para decidir es documentación, no arquitectura.

## 🗓️ Un día en el puesto

- mantener el mapa de capacidades con sus dueños y su estado AS-IS y TO-BE;
- revisar una propuesta de inversión contra la estrategia y contra las capacidades ya existentes;
- evaluar una excepción a un estándar con su costo, plazo y plan de cierre;
- preparar una decisión ponderada con análisis de sensibilidad y registrarla como ADR;
- conciliar el portafolio de aplicaciones con las capacidades que realmente sostienen;
- explicar a dirección una hoja de ruta de transición con riesgos explícitos.

## ✅ Responsabilidades y límites

- Responde por la coherencia entre estrategia, capacidades y portafolio, y por que cada decisión relevante quede trazada.
- Hace explícitas las brechas y las arquitecturas de transición en lugar de saltar del estado actual al deseado.
- Distingue una excepción gestionada de una desviación silenciosa.
- No decide por los equipos lo que ellos pueden decidir con autonomía ni sustituye al arquitecto de soluciones o de software: fija el marco y los límites, no cada diseño.
- No convierte el marco de referencia en una burocracia: un marco se adapta al tamaño y al riesgo.

## 🧠 Qué necesitas saber

Capacidades y cadena de valor, ciclo de desarrollo de arquitectura, repositorio y bloques de arquitectura, comparación de marcos y estándares, notaciones de modelado, brechas y transición, decisión multicriterio con sensibilidad, gobierno y excepciones, economía del software y gestión de proveedores.

## 📚 Tu ruta en el programa

1. [Parte 51 — Arquitectura empresarial y de soluciones](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) para especialidades, capacidades, marcos, notaciones, transición, decisión y gobierno.
2. [Parte 44 — Gestión, liderazgo y práctica profesional](../classes/part-44-gestion-liderazgo-y-practica-profesional/README.md) para riesgos, compras, economía y práctica profesional.
3. [Parte 27 — Arquitectura de software y dominio](../classes/part-27-arquitectura-de-software-y-dominio/README.md) para atributos de calidad, trade-offs y ADR.
4. [Parte 28 — Estilos arquitectónicos](../classes/part-28-estilos-arquitectonicos/README.md) para estilos y evolución entre estilos.

<!-- role-depth:start -->
## 🗺️ Sistema profesional del rol

![Diagrama de flujo con 5 pasos. Recorrido: «🎯 Estrategia»; luego «🧠 Capacidades»; luego «🛠️ Brechas»; luego «🔎 Decisión»; luego «📈 Gobierno».](../site/assets/figures/mermaid-c50aed1989.svg)

El gráfico no representa una cascada rígida. Muestra el bucle profesional que este rol
debe poder recorrer: comprender el contexto, tomar una decisión, intervenir, observar
el efecto y convertir lo aprendido en una mejora. En **🏢 Enterprise Architect**, saltar directamente a
la herramienta suele ocultar el problema, mientras que terminar sin evidencia deja la
decisión en una opinión. La misión concreta es: Conecta la estrategia de una organización con sus capacidades, aplicaciones, datos y tecnología, decide dónde invertir y qué retirar, y gobierna la arquitectura para que las decisiones locales no destruyan la coherencia del conjunto. Cada transición
debe conservar supuestos, responsables y una forma de volver atrás.

<table>
<tr>
<td valign="top" width="50%">

### 🎯 Responde por

- decisiones propias de la familia **Arquitectura empresarial**;
- el resultado observable, no sólo la actividad ejecutada;
- límites, riesgos, operación y deuda residual de su intervención;
- evidencia que otra persona pueda revisar o reproducir.

</td>
<td valign="top" width="50%">

### 🤝 Coordina con

- [📈 Business Architect](business-architect.md); [🧩 Solutions Architect](solutions-architect.md); [🏛️ Software Architect](software-architect.md);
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
| 1 | [Parte 10 · Descubrimiento y estrategia de producto](../classes/part-10-descubrimiento-y-estrategia-de-producto/README.md) | desarrollada | [SE-P10-C001 · Problemas, síntomas, necesidades y oportunidades](../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c001-problemas-sintomas-necesidades-y-oportunidades/README.md)<br>[SE-P10-C005 · Propuesta de valor y resultados deseados](../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c005-propuesta-de-valor-y-resultados-deseados/README.md) | Profundiza **discovery, usuarios, hipótesis y valor** desde la responsabilidad del rol. | Dossier de problema y decisión. |
| 2 | [Parte 11 · Economía, métricas y decisiones de producto](../classes/part-11-economia-metricas-y-decisiones-de-producto/README.md) | desarrollada | [SE-P11-C002 · Costos de construcción, operación y oportunidad](../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c002-costos-de-construccion-operacion-y-oportunidad/README.md)<br>[SE-P11-C007 · North Star, guardrails y métricas contrarias](../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c007-north-star-guardrails-y-metricas-contrarias/README.md) | Profundiza **economía, métricas y experimentación** desde la responsabilidad del rol. | Caso económico con sensibilidad. |
| 3 | [Parte 51 · Arquitectura empresarial y de soluciones](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) | desarrollada | [SE-P51-C001 · Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md)<br>[SE-P51-C002 · Estrategia, capacidades y cadena de valor](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c002-estrategia-capacidades-y-cadena-de-valor/README.md)<br>[SE-P51-C003 · TOGAF: ADM, repositorio, bloques de arquitectura y contratos](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c003-togaf-adm-repositorio-bloques-de-arquitectura-y-contratos/README.md)<br>[SE-P51-C004 · Marcos y estándares comparados: Zachman, FEAF, ISO 42010, 4+1 y ATAM](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c004-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md)<br>[SE-P51-C006 · BPMN y DMN: procesos y decisiones ejecutables](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c006-bpmn-y-dmn-procesos-y-decisiones-ejecutables/README.md)<br>[SE-P51-C007 · ArchiMate y la comparación de notaciones](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c007-archimate-y-la-comparacion-de-notaciones/README.md)<br>[SE-P51-C008 · AS-IS, TO-BE, brechas y arquitecturas de transición](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md)<br>[SE-P51-C009 · Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md)<br>[SE-P51-C010 · Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md)<br>[SE-P51-C011 · Taller: evaluar una institución de punta a punta](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c011-taller-evaluar-una-institucion-de-punta-a-punta/README.md)<br>[SE-P51-C012 · Proyecto: dossier de arquitectura empresarial trazable](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c012-proyecto-dossier-de-arquitectura-empresarial-trazable/README.md) | Profundiza **arquitectura empresarial, marcos, notaciones, decisión y gobierno** desde la responsabilidad del rol. | Dossier de arquitectura empresarial trazable. |
| 4 | [Parte 27 · Arquitectura de software y dominio](../classes/part-27-arquitectura-de-software-y-dominio/README.md) | desarrollada | [SE-P27-C001 · Drivers, restricciones y atributos de arquitectura](../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c001-drivers-restricciones-y-atributos-de-arquitectura/README.md)<br>[SE-P27-C009 · Trade-offs, ADR y evaluación de alternativas](../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c009-trade-offs-adr-y-evaluacion-de-alternativas/README.md)<br>[SE-P27-C010 · Arquitectura socio-técnica y límites de equipo](../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c010-arquitectura-socio-tecnica-y-limites-de-equipo/README.md) | Profundiza **arquitectura, dominio y atributos de calidad** desde la responsabilidad del rol. | Arquitectura defendible con ADR. |
| 5 | [Parte 28 · Estilos arquitectónicos](../classes/part-28-estilos-arquitectonicos/README.md) | desarrollada | [SE-P28-C001 · Estilos como respuestas a fuerzas de calidad](../classes/part-28-estilos-arquitectonicos/se-p28-c001-estilos-como-respuestas-a-fuerzas-de-calidad/README.md)<br>[SE-P28-C010 · Evolución y migración entre estilos](../classes/part-28-estilos-arquitectonicos/se-p28-c010-evolucion-y-migracion-entre-estilos/README.md) | Profundiza **estilos arquitectónicos y sus fuerzas de calidad** desde la responsabilidad del rol. | Decisión arquitectónica defendida con ADR. |
| 6 | [Parte 44 · Gestión, liderazgo y práctica profesional](../classes/part-44-gestion-liderazgo-y-practica-profesional/README.md) | desarrollada | [SE-P44-C006 · Gestión de riesgos y decisiones ejecutivas](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c006-gestion-de-riesgos-y-decisiones-ejecutivas/README.md)<br>[SE-P44-C007 · Compras, proveedores y evaluación técnica](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c007-compras-proveedores-y-evaluacion-tecnica/README.md)<br>[SE-P44-C009 · Economía del software y costo total](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c009-economia-del-software-y-costo-total/README.md)<br>[SE-P44-C011 · Taller: conducir una revisión de decisión difícil](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c011-taller-conducir-una-revision-de-decision-dificil/README.md) | Profundiza **liderazgo, organización y decisiones** desde la responsabilidad del rol. | Propuesta defendida ante conflicto. |

### ✅ Clases ya desarrolladas que sostienen la ruta hoy

El núcleo anterior apunta a la capacidad profesional completa. Estas clases de apoyo,
de las Partes [00](../classes/part-00-ingenieria-de-software-como-profesion/README.md)–[51](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) (`SE-P00-C001`–`SE-P51-C012`), también tienen contenido desarrollado y
permiten practicar el rol desde otros ángulos:

| Clase desarrollada | Parte |
| --- | --- |
| [SE-P12-C001 · Elicitación, análisis, especificación y validación](../classes/part-12-ingenieria-de-requisitos/se-p12-c001-elicitacion-analisis-especificacion-y-validacion/README.md) | [Parte 12](../classes/part-12-ingenieria-de-requisitos/README.md) |
| [SE-P12-C003 · Atributos de calidad y restricciones](../classes/part-12-ingenieria-de-requisitos/se-p12-c003-atributos-de-calidad-y-restricciones/README.md) | [Parte 12](../classes/part-12-ingenieria-de-requisitos/README.md) |
| [SE-P12-C004 · Casos de uso, historias y job stories](../classes/part-12-ingenieria-de-requisitos/se-p12-c004-casos-de-uso-historias-y-job-stories/README.md) | [Parte 12](../classes/part-12-ingenieria-de-requisitos/README.md) |
| [SE-P27-C012 · Proyecto: arquitectura defendible y verificable](../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c012-proyecto-arquitectura-defendible-y-verificable/README.md) | [Parte 27](../classes/part-27-arquitectura-de-software-y-dominio/README.md) |
| [SE-P44-C012 · Proyecto: dossier profesional defendible](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c012-proyecto-dossier-profesional-defendible/README.md) | [Parte 44](../classes/part-44-gestion-liderazgo-y-practica-profesional/README.md) |

**Cómo recorrerla.** Empieza por [SE-P10-C001](../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c001-problemas-sintomas-necesidades-y-oportunidades/README.md) para fijar el
primer mecanismo, usa [SE-P51-C010](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md) para integrar el
centro de la especialidad y llega a [SE-P44-C011](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c011-taller-conducir-una-revision-de-decision-dificil/README.md) cuando ya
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
| **Capacidad o aplicación** | Decidir por capacidad de negocio y no por inventario de sistemas. | Mapa de capacidades con dueño y evidencia. |
| **Estándar o excepción** | Permitir desvíos con costo plazo y retorno explícitos. | Registro de excepciones con fecha de revisión. |
| **Construir comprar o reutilizar** | Comparar costo total dependencia y salida. | Matriz ponderada con análisis de sensibilidad. |

La calidad de una decisión no se juzga porque coincida con una herramienta popular.
Debe hacer explícitos contexto, restricciones, alternativas descartadas, coste de
cambio y condición de revisión. En especial, **Capacidad o aplicación**, **Estándar o excepción**
y **Construir comprar o reutilizar** cambian de respuesta cuando cambia el riesgo. Una solución
correcta en un prototipo puede ser irresponsable en un sistema regulado; una solución
robusta para un servicio crítico puede ser desperdicio en una herramienta interna.

## 🚨 Escenario profesional: Dos áreas compran la misma capacidad con proveedores distintos

**Síntoma.** El inventario de aplicaciones no muestra capacidades duplicadas. La respuesta madura evita convertir la primera
correlación en causa y conserva evidencia antes de modificar el sistema.

![Diagrama de flujo con 6 pasos. Recorrido: «⚠️ Síntoma»; luego «🔎 Hipótesis»; luego «🧯 Contención»; luego «🧠 Diagnóstico»; luego «🛠️ Recuperación»; luego «📚 Prevención».](../site/assets/figures/mermaid-637bdc6ac9.svg)

**Cómo leer el diagrama:** empieza en «⚠️ Síntoma» y sigue las flechas hasta el final del recorrido. Las filas se leen como una serpentina: de izquierda a derecha y, en la fila siguiente, de derecha a izquierda.

1. **Detectar y delimitar:** identifica quién o qué está afectado, desde cuándo y qué
   cambió. Conserva timestamps, versiones, entradas y señales suficientes para no
   destruir la escena al intentar arreglarla.
2. **Investigar:** Reconstruir el mapa capacidad-aplicación y el costo por capacidad. Formula al menos dos hipótesis rivales
   y define qué observación refutaría cada una.
3. **Contener:** reduce blast radius y daño sin prometer una corrección todavía. La
   contención debe ser reversible, visible y compatible con las obligaciones del
   sistema.
4. **Recuperar:** Consolidar por etapas con retiro fechado y dueño único. Verifica la tarea completa, no sólo que un
   proceso volvió a estar verde.
5. **Aprender:** añade una regresión, señal o control que detecte la misma clase de
   fallo. Documenta qué deuda permanece y quién revisará la acción.

El escenario evalúa método además de resultado. Una recuperación rápida que borra la
causa, oculta pérdida de datos o deja al equipo sin mecanismo preventivo no demuestra
dominio del rol.

## 📊 Señales útiles y límites de las métricas

| Señal | Qué ayuda a observar | Trampa que debe evitarse |
| --- | --- | --- |
| **Capacidades con dueño y brecha** | Cuántas capacidades tienen responsable estado y plan. | Contar diagramas. |
| **Decisiones trazadas a estrategia** | Decisiones con ADR enlazado a un objetivo. | Medir volumen de documentación. |
| **Desvíos abiertos** | Excepciones vencidas o sin plan de cierre. | Esconder excepciones para no parecer incumplidor. |

Ninguna señal debe convertirse en ranking individual. Combina tendencia cuantitativa,
muestreo de casos, feedback cualitativo y contexto de carga. Declara ventana,
denominador, fuente, exclusiones y quién puede actuar sobre el resultado. Si una
métrica mejora mientras el outcome o el riesgo empeoran, el sistema está optimizando
el indicador y no el trabajo.

## 🧩 Proyecto integrador del rol: Dossier de arquitectura empresarial trazable

**Propósito:** conectar estrategia capacidades brechas y hoja de ruta de una institución sintética. El resultado esperado es **mapa de capacidades AS-IS y TO-BE brechas matriz de decisión ADR y plan de transición**.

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

1. ¿En qué contexto elegirías **Capacidad o aplicación** y qué evidencia te haría cambiar?
2. ¿Cómo distinguirías síntoma, causa y daño en el escenario **Dos áreas compran la misma capacidad con proveedores distintos**?
3. ¿Qué clase asociada usarías para diseñar el mecanismo y cuál para verificarlo?
4. ¿Qué parte de **Dossier de arquitectura empresarial trazable** no automatizarías todavía y por qué?
5. ¿Qué métrica podría mejorar mientras el sistema empeora y qué guardrail añadirías?
6. ¿Dónde termina la autoridad de este rol y cuándo debe escalar o pedir revisión?

Una respuesta fuerte usa un caso, reconoce incertidumbre y propone una comprobación.
Nombrar una herramienta sin explicar mecanismo, fallo y límite no demuestra la
competencia.

## 🔗 Fuentes primarias y oficiales

- [The TOGAF Standard, 10th Edition](https://www.opengroup.org/togaf) — **The Open Group**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [ArchiMate Specification](https://pubs.opengroup.org/architecture/archimate3-doc/) — **The Open Group**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html) — **ISO**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) — **IEEE Computer Society**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.

Las fuentes orientan principios, vocabulario y prácticas; no convierten la guía en una
certificación ni sustituyen la documentación específica del sistema, la jurisdicción
o la tecnología utilizada.
<!-- role-depth:end -->

## 🧪 Evidencia de portafolio

- mapa de capacidades de una institución sintética con dueños y brechas;
- matriz de decisión ponderada con análisis de sensibilidad y su ADR;
- registro de excepciones con costo, plazo y plan de cierre;
- hoja de ruta con arquitecturas de transición y riesgos.

## 📈 Progresión

Software Architect o Solutions Architect → Enterprise Architect → Chief Architect o Principal de Arquitectura.

## ⚠️ Mitos frecuentes

- “La arquitectura empresarial es dibujar el organigrama de sistemas.” Es decidir con un modelo que se contrasta con la realidad.
- “Un marco completo garantiza buenas decisiones.” Un marco ordena la conversación; la evidencia y el dueño deciden.
- “Cuantos más diagramas, más control.” El control viene de decisiones trazadas, no de volumen documental.

## 🚀 Siguientes pasos

1. Elige una institución sintética y lista diez capacidades con su dueño.
2. Marca dónde dos aplicaciones sostienen la misma capacidad y estima el costo de consolidarlas.
3. Escribe la decisión como ADR con alternativas, criterios y sensibilidad.

---

[⬅️ Volver a las rutas](README.md) · [🏠 Inicio del programa](../README.md)
