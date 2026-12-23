# 🏗️ Infrastructure Architect
<!-- role-visual:start -->
<div align="center">

[![Familia](https://img.shields.io/badge/familia-Arquitectura%20de%20plataformas%20e%20infraestructura-6f42c1?style=for-the-badge)](README.md)
[![Nivel](https://img.shields.io/badge/recorrido-senior%20%E2%86%92%20principal-0969da?style=for-the-badge)](../ROADMAP.md)
[![Núcleo](https://img.shields.io/badge/n%C3%BAcleo-P33%20%C2%B7%20P36%20%C2%B7%20P32%20%C2%B7%20P51-2da44e?style=for-the-badge)](#-partes-y-clases-asociadas)

**La guía conecta trabajo real, decisiones, clases concretas y evidencia defendible.**

</div>
<!-- role-visual:end -->


> Diseña la infraestructura —cómputo, red, almacenamiento, identidad y entornos— que sostiene las aplicaciones,
> con capacidad, aislamiento, recuperación y costo medidos y reproducibles.
>
> **Entrada habitual:** senior · **Foco:** entornos, capacidad, aislamiento y recuperación · **Evidencia central:** infraestructura reproducible con capacidad y plan de recuperación

## 🧭 Qué es y por qué importa

Las aplicaciones heredan los límites de la infraestructura: su latencia, su aislamiento, su capacidad y su manera de fallar. El arquitecto de infraestructura define esa base para que sea reproducible, observable y recuperable, y para que cada entorno pueda crearse y destruirse sin ritual.

Su trabajo es verificable: un diseño es creíble cuando se reconstruye desde código, se prueba su recuperación y se mide su capacidad, no cuando se describe.

## 🗓️ Un día en el puesto

- definir la separación de entornos, cuentas y redes;
- calcular la capacidad necesaria con picos y margen y comprobarla con una prueba de carga;
- revisar un cambio de infraestructura como código y su plan de reversión;
- ensayar una restauración y medir tiempo y pérdida de datos;
- diseñar la identidad y los secretos de una plataforma;
- estimar el costo por entorno y proponer ahorros sin perder resiliencia.

## ✅ Responsabilidades y límites

- Responde por la reproducibilidad, el aislamiento y la recuperación de la infraestructura.
- Define objetivos de recuperación y los ensaya.
- Mantiene el estado de la infraestructura como código revisable.
- No promete disponibilidad que no probó.
- No decide la arquitectura de las aplicaciones ni la de datos: les ofrece una base con límites claros.

## 🧠 Qué necesitas saber

Máquinas virtuales y contenedores, orquestación y scheduling, redes, identidad y secretos, infraestructura como código y estado, entornos y cuentas, escalado y capacidad, disponibilidad, durabilidad y recuperación, replicación y balanceo.

## 📚 Tu ruta en el programa

1. [Parte 33 — Cloud, plataforma e infraestructura](../classes/part-33-cloud-plataforma-e-infraestructura/README.md) para cloud, contenedores, redes, IaC, entornos, capacidad y plataforma mínima.
2. [Parte 36 — Calidad, rendimiento y resiliencia](../classes/part-36-calidad-rendimiento-y-resiliencia/README.md) para capacidad, carga y recuperación.
3. [Parte 32 — Concurrencia y sistemas distribuidos](../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md) para replicación, fallos parciales y balanceo.
4. [Parte 51 — Arquitectura empresarial y de soluciones](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) para notaciones y transición.

<!-- role-depth:start -->
## 🗺️ Sistema profesional del rol

![Diagrama de flujo con 5 pasos. Recorrido: «🎯 Requisito»; luego «🧠 Entorno»; luego «🛠️ Capacidad»; luego «🔎 Recuperación»; luego «📈 Operación».](../site/assets/figures/mermaid-37bf7e9c81.svg)

El gráfico no representa una cascada rígida. Muestra el bucle profesional que este rol
debe poder recorrer: comprender el contexto, tomar una decisión, intervenir, observar
el efecto y convertir lo aprendido en una mejora. En **🏗️ Infrastructure Architect**, saltar directamente a
la herramienta suele ocultar el problema, mientras que terminar sin evidencia deja la
decisión en una opinión. La misión concreta es: Diseña la infraestructura —cómputo, red, almacenamiento, identidad y entornos— que sostiene las aplicaciones, con capacidad, aislamiento, recuperación y costo medidos y reproducibles. Cada transición
debe conservar supuestos, responsables y una forma de volver atrás.

<table>
<tr>
<td valign="top" width="50%">

### 🎯 Responde por

- decisiones propias de la familia **Arquitectura de plataformas e infraestructura**;
- el resultado observable, no sólo la actividad ejecutada;
- límites, riesgos, operación y deuda residual de su intervención;
- evidencia que otra persona pueda revisar o reproducir.

</td>
<td valign="top" width="50%">

### 🤝 Coordina con

- [🧰 Technology Architect](technology-architect.md); [☁️ Cloud Architect](cloud-architect.md); [📈 Site Reliability Engineer](site-reliability-engineer.md);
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
| 1 | [Parte 33 · Cloud, plataforma e infraestructura](../classes/part-33-cloud-plataforma-e-infraestructura/README.md) | desarrollada | [SE-P33-C001 · IaaS, PaaS, SaaS y responsabilidad compartida](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c001-iaas-paas-saas-y-responsabilidad-compartida/README.md)<br>[SE-P33-C002 · Máquinas virtuales, contenedores y aislamiento](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c002-maquinas-virtuales-contenedores-y-aislamiento/README.md)<br>[SE-P33-C003 · Orquestación y scheduling](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c003-orquestacion-y-scheduling/README.md)<br>[SE-P33-C005 · Redes, identidad y secretos en cloud](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c005-redes-identidad-y-secretos-en-cloud/README.md)<br>[SE-P33-C006 · Infraestructura como código y estado](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c006-infraestructura-como-codigo-y-estado/README.md)<br>[SE-P33-C007 · Entornos, cuentas y separación de responsabilidades](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c007-entornos-cuentas-y-separacion-de-responsabilidades/README.md)<br>[SE-P33-C008 · Escalado, capacidad y costos](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c008-escalado-capacidad-y-costos/README.md)<br>[SE-P33-C009 · Multi-cloud, híbrido y portabilidad real](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c009-multi-cloud-hibrido-y-portabilidad-real/README.md)<br>[SE-P33-C011 · Taller: desplegar y destruir un entorno seguro](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c011-taller-desplegar-y-destruir-un-entorno-seguro/README.md)<br>[SE-P33-C012 · Proyecto: plataforma mínima reproducible](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c012-proyecto-plataforma-minima-reproducible/README.md) | Profundiza **cloud, infraestructura y plataformas** desde la responsabilidad del rol. | Entorno reproducible y eliminable. |
| 2 | [Parte 36 · Calidad, rendimiento y resiliencia](../classes/part-36-calidad-rendimiento-y-resiliencia/README.md) | desarrollada | [SE-P36-C003 · Carga, estrés, picos y endurance](../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c003-carga-estres-picos-y-endurance/README.md)<br>[SE-P36-C004 · Latencia, throughput, saturación y capacidad](../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c004-latencia-throughput-saturacion-y-capacidad/README.md)<br>[SE-P36-C008 · Disponibilidad, durabilidad y recuperación](../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c008-disponibilidad-durabilidad-y-recuperacion/README.md) | Profundiza **calidad, rendimiento y resiliencia** desde la responsabilidad del rol. | Informe medido y game day. |
| 3 | [Parte 32 · Concurrencia y sistemas distribuidos](../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md) | desarrollada | [SE-P32-C005 · Fallos parciales y modelos de red](../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c005-fallos-parciales-y-modelos-de-red/README.md)<br>[SE-P32-C009 · Replicación, sharding y balanceo](../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c009-replicacion-sharding-y-balanceo/README.md) | Profundiza **concurrencia, coordinación y fallos parciales** desde la responsabilidad del rol. | Experimento distribuido de degradación. |
| 4 | [Parte 51 · Arquitectura empresarial y de soluciones](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) | desarrollada | [SE-P51-C001 · Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md)<br>[SE-P51-C007 · ArchiMate y la comparación de notaciones](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c007-archimate-y-la-comparacion-de-notaciones/README.md)<br>[SE-P51-C008 · AS-IS, TO-BE, brechas y arquitecturas de transición](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md) | Profundiza **arquitectura empresarial, marcos, notaciones, decisión y gobierno** desde la responsabilidad del rol. | Dossier de arquitectura empresarial trazable. |

### ✅ Clases ya desarrolladas que sostienen la ruta hoy

El núcleo anterior apunta a la capacidad profesional completa. Estas clases de apoyo,
de las Partes [00](../classes/part-00-ingenieria-de-software-como-profesion/README.md)–[51](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) (`SE-P00-C001`–`SE-P51-C012`), también tienen contenido desarrollado y
permiten practicar el rol desde otros ángulos:

| Clase desarrollada | Parte |
| --- | --- |
| [SE-P32-C016 · Proyecto: servicio distribuido con degradación](../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c016-proyecto-servicio-distribuido-con-degradacion/README.md) | [Parte 32](../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md) |
| [SE-P33-C004 · Serverless y ejecución gestionada](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c004-serverless-y-ejecucion-gestionada/README.md) | [Parte 33](../classes/part-33-cloud-plataforma-e-infraestructura/README.md) |
| [SE-P33-C010 · Plataformas internas y golden paths](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c010-plataformas-internas-y-golden-paths/README.md) | [Parte 33](../classes/part-33-cloud-plataforma-e-infraestructura/README.md) |
| [SE-P36-C002 · Revisión, análisis estático y quality gates](../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c002-revision-analisis-estatico-y-quality-gates/README.md) | [Parte 36](../classes/part-36-calidad-rendimiento-y-resiliencia/README.md) |
| [SE-P36-C005 · Perfiles, benchmarks y errores de medición](../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c005-perfiles-benchmarks-y-errores-de-medicion/README.md) | [Parte 36](../classes/part-36-calidad-rendimiento-y-resiliencia/README.md) |

**Cómo recorrerla.** Empieza por [SE-P33-C001](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c001-iaas-paas-saas-y-responsabilidad-compartida/README.md) para fijar el
primer mecanismo, usa [SE-P33-C012](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c012-proyecto-plataforma-minima-reproducible/README.md) para integrar el
centro de la especialidad y llega a [SE-P51-C008](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md) cuando ya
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
| **Aislar por cuenta o por red** | Elegir el límite según radio de impacto y operación. | Diseño de cuentas y redes con pruebas de aislamiento. |
| **Capacidad fija o elástica** | Dimensionar con picos y costo de latencia de arranque. | Prueba de carga y curva de costo. |
| **Recuperar o evitar fallos** | Fijar objetivos de recuperación y ensayarlos. | Ensayo de restauración medido. |

La calidad de una decisión no se juzga porque coincida con una herramienta popular.
Debe hacer explícitos contexto, restricciones, alternativas descartadas, coste de
cambio y condición de revisión. En especial, **Aislar por cuenta o por red**, **Capacidad fija o elástica**
y **Recuperar o evitar fallos** cambian de respuesta cuando cambia el riesgo. Una solución
correcta en un prototipo puede ser irresponsable en un sistema regulado; una solución
robusta para un servicio crítico puede ser desperdicio en una herramienta interna.

## 🚨 Escenario profesional: Un entorno de pruebas no puede recrearse y nadie sabe qué contiene

**Síntoma.** Se configuró a mano durante meses. La respuesta madura evita convertir la primera
correlación en causa y conserva evidencia antes de modificar el sistema.

![Diagrama de flujo con 6 pasos. Recorrido: «⚠️ Síntoma»; luego «🔎 Hipótesis»; luego «🧯 Contención»; luego «🧠 Diagnóstico»; luego «🛠️ Recuperación»; luego «📚 Prevención».](../site/assets/figures/mermaid-637bdc6ac9.svg)

**Cómo leer el diagrama:** empieza en «⚠️ Síntoma» y sigue las flechas hasta el final del recorrido. Las filas se leen como una serpentina: de izquierda a derecha y, en la fila siguiente, de derecha a izquierda.

1. **Detectar y delimitar:** identifica quién o qué está afectado, desde cuándo y qué
   cambió. Conserva timestamps, versiones, entradas y señales suficientes para no
   destruir la escena al intentar arreglarla.
2. **Investigar:** Reconstruir el estado observado y llevarlo a código. Formula al menos dos hipótesis rivales
   y define qué observación refutaría cada una.
3. **Contener:** reduce blast radius y daño sin prometer una corrección todavía. La
   contención debe ser reversible, visible y compatible con las obligaciones del
   sistema.
4. **Recuperar:** Retirar el entorno manual y probar la recreación periódica. Verifica la tarea completa, no sólo que un
   proceso volvió a estar verde.
5. **Aprender:** añade una regresión, señal o control que detecte la misma clase de
   fallo. Documenta qué deuda permanece y quién revisará la acción.

El escenario evalúa método además de resultado. Una recuperación rápida que borra la
causa, oculta pérdida de datos o deja al equipo sin mecanismo preventivo no demuestra
dominio del rol.

## 📊 Señales útiles y límites de las métricas

| Señal | Qué ayuda a observar | Trampa que debe evitarse |
| --- | --- | --- |
| **Tiempo de recreación de un entorno** | Rapidez para reconstruir desde código. | Medir solo el despliegue feliz. |
| **Objetivo de recuperación cumplido** | Tiempo y pérdida medidos en un ensayo. | Declarar objetivos sin ensayarlos. |
| **Costo por entorno** | Gasto atribuible a cada entorno. | Recortar resiliencia para ahorrar. |

Ninguna señal debe convertirse en ranking individual. Combina tendencia cuantitativa,
muestreo de casos, feedback cualitativo y contexto de carga. Declara ventana,
denominador, fuente, exclusiones y quién puede actuar sobre el resultado. Si una
métrica mejora mientras el outcome o el riesgo empeoran, el sistema está optimizando
el indicador y no el trabajo.

## 🧩 Proyecto integrador del rol: Infraestructura reproducible y recuperable

**Propósito:** diseñar y probar entornos capacidad y recuperación de una plataforma sintética. El resultado esperado es **código de infraestructura prueba de capacidad ensayo de restauración y costo por entorno**.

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

1. ¿En qué contexto elegirías **Aislar por cuenta o por red** y qué evidencia te haría cambiar?
2. ¿Cómo distinguirías síntoma, causa y daño en el escenario **Un entorno de pruebas no puede recrearse y nadie sabe qué contiene**?
3. ¿Qué clase asociada usarías para diseñar el mecanismo y cuál para verificarlo?
4. ¿Qué parte de **Infraestructura reproducible y recuperable** no automatizarías todavía y por qué?
5. ¿Qué métrica podría mejorar mientras el sistema empeora y qué guardrail añadirías?
6. ¿Dónde termina la autoridad de este rol y cuándo debe escalar o pedir revisión?

Una respuesta fuerte usa un caso, reconoce incertidumbre y propone una comprobación.
Nombrar una herramienta sin explicar mecanismo, fallo y límite no demuestra la
competencia.

## 🔗 Fuentes primarias y oficiales

- [Kubernetes Documentation](https://kubernetes.io/docs/) — **CNCF / Kubernetes**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [Terraform language documentation](https://developer.hashicorp.com/terraform/language) — **HashiCorp**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [Site Reliability Engineering](https://sre.google/books/) — **Google**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [Secure Software Development Framework SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final) — **NIST**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.

Las fuentes orientan principios, vocabulario y prácticas; no convierten la guía en una
certificación ni sustituyen la documentación específica del sistema, la jurisdicción
o la tecnología utilizada.
<!-- role-depth:end -->

## 🧪 Evidencia de portafolio

- entorno creado y destruido desde código con evidencia;
- cálculo de capacidad contrastado con una prueba de carga;
- ensayo de restauración con tiempo y pérdida medidos;
- diagrama de red e identidad con sus límites de confianza.

## 📈 Progresión

DevOps, Cloud o Systems Engineer → Infrastructure Architect → Technology o Cloud Architect.

## ⚠️ Mitos frecuentes

- “La nube elimina la arquitectura de infraestructura.” La mueve a decisiones de cuentas, redes, identidad y costo.
- “Tenemos copias de seguridad, estamos recuperables.” Solo si se restauró y se midió.
- “Más redundancia es más disponibilidad.” Sin modelar fallos correlacionados, puede ser falsa seguridad.

## 🚀 Siguientes pasos

1. Crea y destruye un entorno mínimo desde código y registra el tiempo.
2. Calcula la capacidad de un servicio con pico y margen y comprueba con una prueba de carga.
3. Restaura un respaldo y mide cuánto tardó y qué se perdió.

---

[⬅️ Volver a las rutas](README.md) · [🏠 Inicio del programa](../README.md)
