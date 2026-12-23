# 📈 Business Architect
<!-- role-visual:start -->
<div align="center">

[![Familia](https://img.shields.io/badge/familia-Arquitectura%20empresarial-6f42c1?style=for-the-badge)](README.md)
[![Nivel](https://img.shields.io/badge/recorrido-semi--senior%20%E2%86%92%20principal-0969da?style=for-the-badge)](../ROADMAP.md)
[![Núcleo](https://img.shields.io/badge/n%C3%BAcleo-P10%20%C2%B7%20P11%20%C2%B7%20P12%20%C2%B7%20P51%20%C2%B7%20P44-2da44e?style=for-the-badge)](#-partes-y-clases-asociadas)

**La guía conecta trabajo real, decisiones, clases concretas y evidencia defendible.**

</div>
<!-- role-visual:end -->


> Modela cómo una organización crea y captura valor —capacidades, procesos, decisiones y reglas—
> y lo traduce en requisitos y prioridades que la tecnología puede construir y verificar.
>
> **Entrada habitual:** semi-senior · **Foco:** capacidades, procesos y decisiones de negocio · **Evidencia central:** modelo de capacidades y procesos con reglas ejecutables

## 🧭 Qué es y por qué importa

El arquitecto de negocio ocupa el espacio entre la estrategia y los requisitos. Describe qué hace la organización —sus capacidades—, cómo lo hace —sus procesos y decisiones— y qué reglas gobiernan cada paso, de modo que el trabajo técnico parta de una descripción compartida y no de supuestos de cada área.

Su valor está en volver verificable lo que suele quedar en conversaciones: una regla de negocio expresada en una tabla de decisión puede probarse; una frase en una presentación, no.

## 🗓️ Un día en el puesto

- modelar un proceso extremo a extremo con sus excepciones y responsables;
- convertir una política en una tabla de decisión con casos de prueba;
- relacionar cada capacidad con las métricas que dicen si funciona;
- revisar una iniciativa para ver qué capacidad mejora y cuál degrada;
- conciliar el vocabulario de dos áreas que usan el mismo término con sentidos distintos;
- priorizar con dirección qué brecha cerrar primero.

## ✅ Responsabilidades y límites

- Responde por que el modelo de negocio sea comprensible, trazable y aprobado por quienes lo operan.
- Convierte reglas ambiguas en reglas verificables antes de que lleguen al código.
- Mantiene la relación entre capacidad, proceso, decisión y requisito.
- No define la solución técnica ni reemplaza al analista de requisitos o al arquitecto de soluciones: les entrega un modelo del que partir.
- No modela por completar un marco: modela lo que sirve para decidir.

## 🧠 Qué necesitas saber

Descubrimiento y estrategia de producto, valor y métricas, capacidades y cadena de valor, procesos y decisiones ejecutables, requisitos y trazabilidad, brechas y transición, decisión multicriterio y comunicación con dirección.

## 📚 Tu ruta en el programa

1. [Parte 51 — Arquitectura empresarial y de soluciones](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) para capacidades, BPMN y DMN, brechas y decisión.
2. [Parte 10 — Descubrimiento y estrategia de producto](../classes/part-10-descubrimiento-y-estrategia-de-producto/README.md) para descubrimiento, usuarios y valor.
3. [Parte 11 — Economía, métricas y decisiones de producto](../classes/part-11-economia-metricas-y-decisiones-de-producto/README.md) para economía y métricas de decisión.
4. [Parte 12 — Ingeniería de requisitos](../classes/part-12-ingenieria-de-requisitos/README.md) para requisitos y trazabilidad.

<!-- role-depth:start -->
## 🗺️ Sistema profesional del rol

![Diagrama de flujo con 5 pasos. Recorrido: «🎯 Valor»; luego «🧠 Capacidad»; luego «🛠️ Proceso»; luego «🔎 Regla»; luego «📈 Prioridad».](../site/assets/figures/mermaid-e93afb058c.svg)

El gráfico no representa una cascada rígida. Muestra el bucle profesional que este rol
debe poder recorrer: comprender el contexto, tomar una decisión, intervenir, observar
el efecto y convertir lo aprendido en una mejora. En **📈 Business Architect**, saltar directamente a
la herramienta suele ocultar el problema, mientras que terminar sin evidencia deja la
decisión en una opinión. La misión concreta es: Modela cómo una organización crea y captura valor —capacidades, procesos, decisiones y reglas— y lo traduce en requisitos y prioridades que la tecnología puede construir y verificar. Cada transición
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

- [🏢 Enterprise Architect](enterprise-architect.md); [🧾 Requirements Engineer / Business Systems Analyst](requirements-engineer.md); [🧭 Technical Product Engineer](technical-product-engineer.md);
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
| 1 | [Parte 10 · Descubrimiento y estrategia de producto](../classes/part-10-descubrimiento-y-estrategia-de-producto/README.md) | desarrollada | [SE-P10-C001 · Problemas, síntomas, necesidades y oportunidades](../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c001-problemas-sintomas-necesidades-y-oportunidades/README.md)<br>[SE-P10-C004 · Hipótesis, supuestos y preguntas críticas](../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c004-hipotesis-supuestos-y-preguntas-criticas/README.md)<br>[SE-P10-C005 · Propuesta de valor y resultados deseados](../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c005-propuesta-de-valor-y-resultados-deseados/README.md)<br>[SE-P10-C008 · Priorización por valor, riesgo y aprendizaje](../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c008-priorizacion-por-valor-riesgo-y-aprendizaje/README.md) | Profundiza **discovery, usuarios, hipótesis y valor** desde la responsabilidad del rol. | Dossier de problema y decisión. |
| 2 | [Parte 11 · Economía, métricas y decisiones de producto](../classes/part-11-economia-metricas-y-decisiones-de-producto/README.md) | desarrollada | [SE-P11-C002 · Costos de construcción, operación y oportunidad](../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c002-costos-de-construccion-operacion-y-oportunidad/README.md)<br>[SE-P11-C004 · Métricas de adopción, retención y tarea útil](../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c004-metricas-de-adopcion-retencion-y-tarea-util/README.md)<br>[SE-P11-C007 · North Star, guardrails y métricas contrarias](../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c007-north-star-guardrails-y-metricas-contrarias/README.md) | Profundiza **economía, métricas y experimentación** desde la responsabilidad del rol. | Caso económico con sensibilidad. |
| 3 | [Parte 12 · Ingeniería de requisitos](../classes/part-12-ingenieria-de-requisitos/README.md) | desarrollada | [SE-P12-C001 · Elicitación, análisis, especificación y validación](../classes/part-12-ingenieria-de-requisitos/se-p12-c001-elicitacion-analisis-especificacion-y-validacion/README.md)<br>[SE-P12-C002 · Requisitos funcionales y reglas de negocio](../classes/part-12-ingenieria-de-requisitos/se-p12-c002-requisitos-funcionales-y-reglas-de-negocio/README.md)<br>[SE-P12-C003 · Atributos de calidad y restricciones](../classes/part-12-ingenieria-de-requisitos/se-p12-c003-atributos-de-calidad-y-restricciones/README.md)<br>[SE-P12-C007 · Trazabilidad desde necesidad hasta evidencia](../classes/part-12-ingenieria-de-requisitos/se-p12-c007-trazabilidad-desde-necesidad-hasta-evidencia/README.md)<br>[SE-P12-C010 · Ambigüedad, contradicción e incompletitud](../classes/part-12-ingenieria-de-requisitos/se-p12-c010-ambiguedad-contradiccion-e-incompletitud/README.md) | Profundiza **requisitos, restricciones y trazabilidad** desde la responsabilidad del rol. | Baseline de requisitos revisable. |
| 4 | [Parte 51 · Arquitectura empresarial y de soluciones](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) | desarrollada | [SE-P51-C001 · Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md)<br>[SE-P51-C002 · Estrategia, capacidades y cadena de valor](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c002-estrategia-capacidades-y-cadena-de-valor/README.md)<br>[SE-P51-C006 · BPMN y DMN: procesos y decisiones ejecutables](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c006-bpmn-y-dmn-procesos-y-decisiones-ejecutables/README.md)<br>[SE-P51-C007 · ArchiMate y la comparación de notaciones](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c007-archimate-y-la-comparacion-de-notaciones/README.md)<br>[SE-P51-C008 · AS-IS, TO-BE, brechas y arquitecturas de transición](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md)<br>[SE-P51-C009 · Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md)<br>[SE-P51-C012 · Proyecto: dossier de arquitectura empresarial trazable](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c012-proyecto-dossier-de-arquitectura-empresarial-trazable/README.md) | Profundiza **arquitectura empresarial, marcos, notaciones, decisión y gobierno** desde la responsabilidad del rol. | Dossier de arquitectura empresarial trazable. |
| 5 | [Parte 44 · Gestión, liderazgo y práctica profesional](../classes/part-44-gestion-liderazgo-y-practica-profesional/README.md) | desarrollada | [SE-P44-C006 · Gestión de riesgos y decisiones ejecutivas](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c006-gestion-de-riesgos-y-decisiones-ejecutivas/README.md)<br>[SE-P44-C009 · Economía del software y costo total](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c009-economia-del-software-y-costo-total/README.md) | Profundiza **liderazgo, organización y decisiones** desde la responsabilidad del rol. | Propuesta defendida ante conflicto. |

### ✅ Clases ya desarrolladas que sostienen la ruta hoy

El núcleo anterior apunta a la capacidad profesional completa. Estas clases de apoyo,
de las Partes [00](../classes/part-00-ingenieria-de-software-como-profesion/README.md)–[51](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) (`SE-P00-C001`–`SE-P51-C012`), también tienen contenido desarrollado y
permiten practicar el rol desde otros ángulos:

| Clase desarrollada | Parte |
| --- | --- |
| [SE-P10-C006 · Segmentación, mercado y alternativas existentes](../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c006-segmentacion-mercado-y-alternativas-existentes/README.md) | [Parte 10](../classes/part-10-descubrimiento-y-estrategia-de-producto/README.md) |
| [SE-P12-C005 · Criterios de aceptación y ejemplos](../classes/part-12-ingenieria-de-requisitos/se-p12-c005-criterios-de-aceptacion-y-ejemplos/README.md) | [Parte 12](../classes/part-12-ingenieria-de-requisitos/README.md) |
| [SE-P12-C006 · Priorización, dependencias y negociación](../classes/part-12-ingenieria-de-requisitos/se-p12-c006-priorizacion-dependencias-y-negociacion/README.md) | [Parte 12](../classes/part-12-ingenieria-de-requisitos/README.md) |
| [SE-P12-C008 · Requisitos regulatorios, de datos y seguridad](../classes/part-12-ingenieria-de-requisitos/se-p12-c008-requisitos-regulatorios-de-datos-y-seguridad/README.md) | [Parte 12](../classes/part-12-ingenieria-de-requisitos/README.md) |
| [SE-P12-C009 · Gestión de cambios y líneas base](../classes/part-12-ingenieria-de-requisitos/se-p12-c009-gestion-de-cambios-y-lineas-base/README.md) | [Parte 12](../classes/part-12-ingenieria-de-requisitos/README.md) |

**Cómo recorrerla.** Empieza por [SE-P10-C001](../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c001-problemas-sintomas-necesidades-y-oportunidades/README.md) para fijar el
primer mecanismo, usa [SE-P12-C007](../classes/part-12-ingenieria-de-requisitos/se-p12-c007-trazabilidad-desde-necesidad-hasta-evidencia/README.md) para integrar el
centro de la especialidad y llega a [SE-P44-C009](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c009-economia-del-software-y-costo-total/README.md) cuando ya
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
| **Capacidad o proceso** | Empezar por la capacidad cuando varios procesos la comparten. | Mapa de capacidades con procesos asociados. |
| **Regla implícita o explícita** | Escribir la regla como decisión verificable antes de construir. | Tabla de decisión con casos de prueba. |
| **Todo el modelo o lo necesario** | Limitar el alcance a lo que habilita una decisión. | Criterio de suficiencia acordado. |

La calidad de una decisión no se juzga porque coincida con una herramienta popular.
Debe hacer explícitos contexto, restricciones, alternativas descartadas, coste de
cambio y condición de revisión. En especial, **Capacidad o proceso**, **Regla implícita o explícita**
y **Todo el modelo o lo necesario** cambian de respuesta cuando cambia el riesgo. Una solución
correcta en un prototipo puede ser irresponsable en un sistema regulado; una solución
robusta para un servicio crítico puede ser desperdicio en una herramienta interna.

## 🚨 Escenario profesional: Dos áreas aplican descuentos distintos al mismo cliente

**Síntoma.** La política existe en tres documentos y ninguno coincide con el sistema. La respuesta madura evita convertir la primera
correlación en causa y conserva evidencia antes de modificar el sistema.

![Diagrama de flujo con 6 pasos. Recorrido: «⚠️ Síntoma»; luego «🔎 Hipótesis»; luego «🧯 Contención»; luego «🧠 Diagnóstico»; luego «🛠️ Recuperación»; luego «📚 Prevención».](../site/assets/figures/mermaid-637bdc6ac9.svg)

**Cómo leer el diagrama:** empieza en «⚠️ Síntoma» y sigue las flechas hasta el final del recorrido. Las filas se leen como una serpentina: de izquierda a derecha y, en la fila siguiente, de derecha a izquierda.

1. **Detectar y delimitar:** identifica quién o qué está afectado, desde cuándo y qué
   cambió. Conserva timestamps, versiones, entradas y señales suficientes para no
   destruir la escena al intentar arreglarla.
2. **Investigar:** Reconstruir la regla en una tabla de decisión y contrastarla con casos reales. Formula al menos dos hipótesis rivales
   y define qué observación refutaría cada una.
3. **Contener:** reduce blast radius y daño sin prometer una corrección todavía. La
   contención debe ser reversible, visible y compatible con las obligaciones del
   sistema.
4. **Recuperar:** Acordar una sola regla con dueño y publicarla como contrato. Verifica la tarea completa, no sólo que un
   proceso volvió a estar verde.
5. **Aprender:** añade una regresión, señal o control que detecte la misma clase de
   fallo. Documenta qué deuda permanece y quién revisará la acción.

El escenario evalúa método además de resultado. Una recuperación rápida que borra la
causa, oculta pérdida de datos o deja al equipo sin mecanismo preventivo no demuestra
dominio del rol.

## 📊 Señales útiles y límites de las métricas

| Señal | Qué ayuda a observar | Trampa que debe evitarse |
| --- | --- | --- |
| **Reglas con casos de prueba** | Reglas de negocio expresadas y probadas. | Contar reglas sin ejecutarlas. |
| **Capacidades con métrica** | Capacidades cuyo desempeño se puede observar. | Inventar métricas que nadie usa. |
| **Decisiones de negocio trazadas** | Decisiones enlazadas a requisito y evidencia. | Medir páginas de modelo. |

Ninguna señal debe convertirse en ranking individual. Combina tendencia cuantitativa,
muestreo de casos, feedback cualitativo y contexto de carga. Declara ventana,
denominador, fuente, exclusiones y quién puede actuar sobre el resultado. Si una
métrica mejora mientras el outcome o el riesgo empeoran, el sistema está optimizando
el indicador y no el trabajo.

## 🧩 Proyecto integrador del rol: Modelo de capacidades y reglas verificable

**Propósito:** describir capacidades procesos y decisiones de una organización sintética. El resultado esperado es **mapa de capacidades proceso con excepciones tabla de decisión probada y priorización de brechas**.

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

1. ¿En qué contexto elegirías **Capacidad o proceso** y qué evidencia te haría cambiar?
2. ¿Cómo distinguirías síntoma, causa y daño en el escenario **Dos áreas aplican descuentos distintos al mismo cliente**?
3. ¿Qué clase asociada usarías para diseñar el mecanismo y cuál para verificarlo?
4. ¿Qué parte de **Modelo de capacidades y reglas verificable** no automatizarías todavía y por qué?
5. ¿Qué métrica podría mejorar mientras el sistema empeora y qué guardrail añadirías?
6. ¿Dónde termina la autoridad de este rol y cuándo debe escalar o pedir revisión?

Una respuesta fuerte usa un caso, reconoce incertidumbre y propone una comprobación.
Nombrar una herramienta sin explicar mecanismo, fallo y límite no demuestra la
competencia.

## 🔗 Fuentes primarias y oficiales

- [The TOGAF Standard, 10th Edition](https://www.opengroup.org/togaf) — **The Open Group**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [Business Process Model and Notation (BPMN) 2.0.2](https://www.omg.org/spec/BPMN/2.0.2/) — **Object Management Group**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html) — **ISO**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) — **IEEE Computer Society**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.

Las fuentes orientan principios, vocabulario y prácticas; no convierten la guía en una
certificación ni sustituyen la documentación específica del sistema, la jurisdicción
o la tecnología utilizada.
<!-- role-depth:end -->

## 🧪 Evidencia de portafolio

- mapa de capacidades con dueños y métricas;
- proceso modelado con excepciones y una tabla de decisión probada con casos;
- glosario de negocio con los sentidos acordados de cada término;
- priorización de brechas con criterios explícitos.

## 📈 Progresión

Business Analyst o Requirements Engineer → Business Architect → Enterprise Architect o Chief Business Architect.

## ⚠️ Mitos frecuentes

- “El negocio ya sabe lo que quiere.” Casi siempre cada área sabe una parte y las reglas están sin escribir.
- “Un proceso dibujado es un proceso entendido.” Hasta que se prueba con casos y excepciones, es solo un dibujo.
- “Modelar es exhaustivo.” Se modela lo necesario para decidir.

## 🚀 Siguientes pasos

1. Elige un proceso real o sintético y modela su camino feliz y tres excepciones.
2. Convierte una regla ambigua en una tabla de decisión y escribe cinco casos de prueba.
3. Relaciona la capacidad con dos métricas y un dueño.

---

[⬅️ Volver a las rutas](README.md) · [🏠 Inicio del programa](../README.md)
