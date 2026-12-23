# 🗂️ Information Architect
<!-- role-visual:start -->
<div align="center">

[![Familia](https://img.shields.io/badge/familia-Arquitectura%20empresarial-6f42c1?style=for-the-badge)](README.md)
[![Nivel](https://img.shields.io/badge/recorrido-semi--senior%20%E2%86%92%20principal-0969da?style=for-the-badge)](../ROADMAP.md)
[![Núcleo](https://img.shields.io/badge/n%C3%BAcleo-P12%20%C2%B7%20P14%20%C2%B7%20P30%20%C2%B7%20P51%20%C2%B7%20P44-2da44e?style=for-the-badge)](#-partes-y-clases-asociadas)

**La guía conecta trabajo real, decisiones, clases concretas y evidencia defendible.**

</div>
<!-- role-visual:end -->


> Organiza la información de un producto o de una organización —clasificación, metadatos, relaciones y navegación—
> para que las personas y los sistemas la encuentren, la interpreten y la mantengan.
>
> **Entrada habitual:** semi-senior · **Foco:** clasificación, metadatos, navegación y hallazgo · **Evidencia central:** modelo de información con taxonomía, metadatos y prueba de hallazgo

## 🧭 Qué es y por qué importa

La información que no se encuentra no existe. El arquitecto de información define cómo se agrupa, se nombra y se relaciona el contenido y los datos, de modo que una persona o un sistema llegue a lo que necesita sin conocer la organización interna que lo produjo.

Trabaja con evidencia de uso: pruebas de clasificación y de hallazgo con usuarios reales o sintéticos, y metadatos que permiten gobernar y reutilizar.

## 🗓️ Un día en el puesto

- construir una taxonomía a partir del vocabulario de los usuarios;
- definir metadatos mínimos y su gobierno;
- probar la navegación con tareas de hallazgo y medir el éxito;
- reconciliar términos que significan cosas distintas en áreas distintas;
- relacionar información de negocio con el catálogo de datos;
- revisar la accesibilidad de la estructura.

## ✅ Responsabilidades y límites

- Responde por que la estructura de información sea comprensible, consistente y mantenible.
- Mantiene un vocabulario controlado con sentidos acordados.
- Valida con pruebas de hallazgo, no con opinión.
- No decide el contenido ni el diseño visual: estructura la información que ambos usan.
- No sustituye al arquitecto de datos: se centra en el uso y la comprensión.

## 🧠 Qué necesitas saber

Elicitación y vocabulario, requisitos y trazabilidad, experiencia y accesibilidad, catálogo y metadatos, linaje, contratos de datos, documentación, notaciones de modelado y gestión de cambios en la estructura.

## 📚 Tu ruta en el programa

1. [Parte 12 — Ingeniería de requisitos](../classes/part-12-ingenieria-de-requisitos/README.md) para elicitación, ambigüedad y trazabilidad.
2. [Parte 14 — Experiencia, accesibilidad e internacionalización](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/README.md) para experiencia y accesibilidad.
3. [Parte 30 — Ingeniería de datos y plataformas de datos](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/README.md) para catálogo, metadatos y gobierno.
4. [Parte 51 — Arquitectura empresarial y de soluciones](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) para notaciones, capacidades y decisión.

<!-- role-depth:start -->
## 🗺️ Sistema profesional del rol

![Diagrama de flujo con 5 pasos. Recorrido: «🎯 Vocabulario»; luego «🧠 Estructura»; luego «🛠️ Metadatos»; luego «🔎 Hallazgo»; luego «📈 Gobierno».](../site/assets/figures/mermaid-c58e5ef039.svg)

El gráfico no representa una cascada rígida. Muestra el bucle profesional que este rol
debe poder recorrer: comprender el contexto, tomar una decisión, intervenir, observar
el efecto y convertir lo aprendido en una mejora. En **🗂️ Information Architect**, saltar directamente a
la herramienta suele ocultar el problema, mientras que terminar sin evidencia deja la
decisión en una opinión. La misión concreta es: Organiza la información de un producto o de una organización —clasificación, metadatos, relaciones y navegación— para que las personas y los sistemas la encuentren, la interpreten y la mantengan. Cada transición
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

- [📈 Business Architect](business-architect.md); [🗃️ Data Architect](data-architect.md); [✍️ Technical Writer / Documentation Engineer](technical-writer.md);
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
| 1 | [Parte 12 · Ingeniería de requisitos](../classes/part-12-ingenieria-de-requisitos/README.md) | desarrollada | [SE-P12-C001 · Elicitación, análisis, especificación y validación](../classes/part-12-ingenieria-de-requisitos/se-p12-c001-elicitacion-analisis-especificacion-y-validacion/README.md)<br>[SE-P12-C002 · Requisitos funcionales y reglas de negocio](../classes/part-12-ingenieria-de-requisitos/se-p12-c002-requisitos-funcionales-y-reglas-de-negocio/README.md)<br>[SE-P12-C004 · Casos de uso, historias y job stories](../classes/part-12-ingenieria-de-requisitos/se-p12-c004-casos-de-uso-historias-y-job-stories/README.md)<br>[SE-P12-C007 · Trazabilidad desde necesidad hasta evidencia](../classes/part-12-ingenieria-de-requisitos/se-p12-c007-trazabilidad-desde-necesidad-hasta-evidencia/README.md)<br>[SE-P12-C009 · Gestión de cambios y líneas base](../classes/part-12-ingenieria-de-requisitos/se-p12-c009-gestion-de-cambios-y-lineas-base/README.md)<br>[SE-P12-C010 · Ambigüedad, contradicción e incompletitud](../classes/part-12-ingenieria-de-requisitos/se-p12-c010-ambiguedad-contradiccion-e-incompletitud/README.md) | Profundiza **requisitos, restricciones y trazabilidad** desde la responsabilidad del rol. | Baseline de requisitos revisable. |
| 2 | [Parte 14 · Experiencia, accesibilidad e internacionalización](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/README.md) | desarrollada | [SE-P14-C001 · Diseño centrado en personas y tareas](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c001-diseno-centrado-en-personas-y-tareas/README.md)<br>[SE-P14-C004 · Estados vacíos, carga, error y recuperación](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c004-estados-vacios-carga-error-y-recuperacion/README.md)<br>[SE-P14-C005 · Accesibilidad perceptible, operable y comprensible](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c005-accesibilidad-perceptible-operable-y-comprensible/README.md) | Profundiza **experiencia, accesibilidad e internacionalización** desde la responsabilidad del rol. | Flujo inclusivo evaluado. |
| 3 | [Parte 30 · Ingeniería de datos y plataformas de datos](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/README.md) | desarrollada | [SE-P30-C001 · Del dato operacional al analítico](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c001-del-dato-operacional-al-analitico/README.md)<br>[SE-P30-C005 · Calidad y observabilidad de datos](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c005-calidad-y-observabilidad-de-datos/README.md)<br>[SE-P30-C007 · Linaje, catálogo y metadatos](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c007-linaje-catalogo-y-metadatos/README.md)<br>[SE-P30-C009 · Gobierno, privacidad y retención de datos](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c009-gobierno-privacidad-y-retencion-de-datos/README.md) | Profundiza **plataformas de datos, calidad, contratos y gobierno** desde la responsabilidad del rol. | Plataforma de datos mínima gobernada. |
| 4 | [Parte 51 · Arquitectura empresarial y de soluciones](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) | desarrollada | [SE-P51-C001 · Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md)<br>[SE-P51-C002 · Estrategia, capacidades y cadena de valor](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c002-estrategia-capacidades-y-cadena-de-valor/README.md)<br>[SE-P51-C005 · C4 y UML: del contexto al despliegue](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c005-c4-y-uml-del-contexto-al-despliegue/README.md)<br>[SE-P51-C006 · BPMN y DMN: procesos y decisiones ejecutables](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c006-bpmn-y-dmn-procesos-y-decisiones-ejecutables/README.md)<br>[SE-P51-C007 · ArchiMate y la comparación de notaciones](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c007-archimate-y-la-comparacion-de-notaciones/README.md) | Profundiza **arquitectura empresarial, marcos, notaciones, decisión y gobierno** desde la responsabilidad del rol. | Dossier de arquitectura empresarial trazable. |
| 5 | [Parte 44 · Gestión, liderazgo y práctica profesional](../classes/part-44-gestion-liderazgo-y-practica-profesional/README.md) | desarrollada | [SE-P44-C009 · Economía del software y costo total](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c009-economia-del-software-y-costo-total/README.md) | Profundiza **liderazgo, organización y decisiones** desde la responsabilidad del rol. | Propuesta defendida ante conflicto. |

### ✅ Clases ya desarrolladas que sostienen la ruta hoy

El núcleo anterior apunta a la capacidad profesional completa. Estas clases de apoyo,
de las Partes [00](../classes/part-00-ingenieria-de-software-como-profesion/README.md)–[51](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) (`SE-P00-C001`–`SE-P51-C012`), también tienen contenido desarrollado y
permiten practicar el rol desde otros ángulos:

| Clase desarrollada | Parte |
| --- | --- |
| [SE-P12-C003 · Atributos de calidad y restricciones](../classes/part-12-ingenieria-de-requisitos/se-p12-c003-atributos-de-calidad-y-restricciones/README.md) | [Parte 12](../classes/part-12-ingenieria-de-requisitos/README.md) |
| [SE-P12-C005 · Criterios de aceptación y ejemplos](../classes/part-12-ingenieria-de-requisitos/se-p12-c005-criterios-de-aceptacion-y-ejemplos/README.md) | [Parte 12](../classes/part-12-ingenieria-de-requisitos/README.md) |
| [SE-P12-C006 · Priorización, dependencias y negociación](../classes/part-12-ingenieria-de-requisitos/se-p12-c006-priorizacion-dependencias-y-negociacion/README.md) | [Parte 12](../classes/part-12-ingenieria-de-requisitos/README.md) |
| [SE-P14-C003 · Interacción, affordances y retroalimentación](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c003-interaccion-affordances-y-retroalimentacion/README.md) | [Parte 14](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/README.md) |
| [SE-P30-C010 · Costos y operación de plataformas de datos](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c010-costos-y-operacion-de-plataformas-de-datos/README.md) | [Parte 30](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/README.md) |

**Cómo recorrerla.** Empieza por [SE-P12-C001](../classes/part-12-ingenieria-de-requisitos/se-p12-c001-elicitacion-analisis-especificacion-y-validacion/README.md) para fijar el
primer mecanismo, usa [SE-P30-C001](../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c001-del-dato-operacional-al-analitico/README.md) para integrar el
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
| **Taxonomía o etiquetado libre** | Combinar vocabulario controlado con etiquetas según uso. | Prueba de clasificación. |
| **Estructura por tema o por tarea** | Organizar según cómo se usa la información. | Prueba de hallazgo por tarea. |
| **Metadatos mínimos o completos** | Definir lo que se mantiene realmente. | Propiedad y proceso de mantenimiento. |

La calidad de una decisión no se juzga porque coincida con una herramienta popular.
Debe hacer explícitos contexto, restricciones, alternativas descartadas, coste de
cambio y condición de revisión. En especial, **Taxonomía o etiquetado libre**, **Estructura por tema o por tarea**
y **Metadatos mínimos o completos** cambian de respuesta cuando cambia el riesgo. Una solución
correcta en un prototipo puede ser irresponsable en un sistema regulado; una solución
robusta para un servicio crítico puede ser desperdicio en una herramienta interna.

## 🚨 Escenario profesional: Dos áreas llaman igual a conceptos distintos

**Síntoma.** Los informes no coinciden y nadie sabe por qué. La respuesta madura evita convertir la primera
correlación en causa y conserva evidencia antes de modificar el sistema.

![Diagrama de flujo con 6 pasos. Recorrido: «⚠️ Síntoma»; luego «🔎 Hipótesis»; luego «🧯 Contención»; luego «🧠 Diagnóstico»; luego «🛠️ Recuperación»; luego «📚 Prevención».](../site/assets/figures/mermaid-637bdc6ac9.svg)

**Cómo leer el diagrama:** empieza en «⚠️ Síntoma» y sigue las flechas hasta el final del recorrido. Las filas se leen como una serpentina: de izquierda a derecha y, en la fila siguiente, de derecha a izquierda.

1. **Detectar y delimitar:** identifica quién o qué está afectado, desde cuándo y qué
   cambió. Conserva timestamps, versiones, entradas y señales suficientes para no
   destruir la escena al intentar arreglarla.
2. **Investigar:** Reconstruir los sentidos y mapear equivalencias. Formula al menos dos hipótesis rivales
   y define qué observación refutaría cada una.
3. **Contener:** reduce blast radius y daño sin prometer una corrección todavía. La
   contención debe ser reversible, visible y compatible con las obligaciones del
   sistema.
4. **Recuperar:** Publicar un vocabulario controlado con dueño. Verifica la tarea completa, no sólo que un
   proceso volvió a estar verde.
5. **Aprender:** añade una regresión, señal o control que detecte la misma clase de
   fallo. Documenta qué deuda permanece y quién revisará la acción.

El escenario evalúa método además de resultado. Una recuperación rápida que borra la
causa, oculta pérdida de datos o deja al equipo sin mecanismo preventivo no demuestra
dominio del rol.

## 📊 Señales útiles y límites de las métricas

| Señal | Qué ayuda a observar | Trampa que debe evitarse |
| --- | --- | --- |
| **Éxito de hallazgo** | Tareas completadas sin ayuda. | Medir clics sin considerar el éxito. |
| **Metadatos completos y vigentes** | Metadatos requeridos presentes y actuales. | Contar campos definidos. |
| **Términos con sentido acordado** | Términos con definición y dueño. | Acumular glosarios sin uso. |

Ninguna señal debe convertirse en ranking individual. Combina tendencia cuantitativa,
muestreo de casos, feedback cualitativo y contexto de carga. Declara ventana,
denominador, fuente, exclusiones y quién puede actuar sobre el resultado. Si una
métrica mejora mientras el outcome o el riesgo empeoran, el sistema está optimizando
el indicador y no el trabajo.

## 🧩 Proyecto integrador del rol: Modelo de información probado

**Propósito:** diseñar taxonomía metadatos y navegación de un producto sintético. El resultado esperado es **taxonomía esquema de metadatos prueba de hallazgo y plan de mantenimiento**.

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

1. ¿En qué contexto elegirías **Taxonomía o etiquetado libre** y qué evidencia te haría cambiar?
2. ¿Cómo distinguirías síntoma, causa y daño en el escenario **Dos áreas llaman igual a conceptos distintos**?
3. ¿Qué clase asociada usarías para diseñar el mecanismo y cuál para verificarlo?
4. ¿Qué parte de **Modelo de información probado** no automatizarías todavía y por qué?
5. ¿Qué métrica podría mejorar mientras el sistema empeora y qué guardrail añadirías?
6. ¿Dónde termina la autoridad de este rol y cuándo debe escalar o pedir revisión?

Una respuesta fuerte usa un caso, reconoce incertidumbre y propone una comprobación.
Nombrar una herramienta sin explicar mecanismo, fallo y límite no demuestra la
competencia.

## 🔗 Fuentes primarias y oficiales

- [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html) — **ISO**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [Web Content Accessibility Guidelines 2.2](https://www.w3.org/TR/WCAG22/) — **W3C**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [Diátaxis documentation framework](https://diataxis.fr/) — **Diátaxis**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [The TOGAF Standard, 10th Edition](https://www.opengroup.org/togaf) — **The Open Group**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.

Las fuentes orientan principios, vocabulario y prácticas; no convierten la guía en una
certificación ni sustituyen la documentación específica del sistema, la jurisdicción
o la tecnología utilizada.
<!-- role-depth:end -->

## 🧪 Evidencia de portafolio

- taxonomía con vocabulario controlado y sentidos;
- esquema de metadatos con su gobierno;
- prueba de hallazgo con tareas y resultados;
- mapa de equivalencias entre términos de áreas distintas.

## 📈 Progresión

Requirements Engineer o Technical Writer → Information Architect → Business o Data Architect.

## ⚠️ Mitos frecuentes

- “Una buena búsqueda reemplaza la estructura.” La búsqueda necesita metadatos y vocabulario.
- “La taxonomía la define el equipo.” La validan los usuarios con tareas.
- “Los metadatos se completan después.” Sin gobierno, no se completan.

## 🚀 Siguientes pasos

1. Recoge diez términos de usuarios y agrúpalos con una prueba de clasificación.
2. Define cinco metadatos mínimos y quién los mantiene.
3. Escribe tres tareas de hallazgo y mide si se cumplen.

---

[⬅️ Volver a las rutas](README.md) · [🏠 Inicio del programa](../README.md)
