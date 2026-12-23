# 🤝 Cloud Solutions Architect
<!-- role-visual:start -->
<div align="center">

[![Familia](https://img.shields.io/badge/familia-Arquitectura%20de%20plataformas%20e%20infraestructura-6f42c1?style=for-the-badge)](README.md)
[![Nivel](https://img.shields.io/badge/recorrido-senior%20%E2%86%92%20principal-0969da?style=for-the-badge)](../ROADMAP.md)
[![Núcleo](https://img.shields.io/badge/n%C3%BAcleo-P33%20%C2%B7%20P11%20%C2%B7%20P44%20%C2%B7%20P51%20%C2%B7%20P31%20%C2%B7%20P38-2da44e?style=for-the-badge)](#-partes-y-clases-asociadas)

**La guía conecta trabajo real, decisiones, clases concretas y evidencia defendible.**

</div>
<!-- role-visual:end -->


> Traduce una necesidad de cliente o de negocio en una solución cloud viable: servicios, integración, costo,
> riesgos y plan de adopción, y la acompaña hasta que opera.
>
> **Entrada habitual:** senior · **Foco:** necesidad, solución cloud, costo y adopción · **Evidencia central:** propuesta de solución cloud con costo, riesgos y plan de transición

## 🧭 Qué es y por qué importa

Este rol trabaja en la frontera entre la necesidad de un cliente y los servicios cloud disponibles. Se solapa con el arquitecto de soluciones y con el cloud architect, y la guía lo trata como una ruta propia porque su foco es la propuesta: entender restricciones, comparar opciones, estimar costo y riesgo, y acompañar la adopción.

Equivalencias: en muchas organizaciones el título es sinónimo de Solutions Architect con foco cloud. Aquí se distingue por sus entregables —propuesta, estimación y plan de adopción— y no por el nombre.

## 🗓️ Un día en el puesto

- levantar necesidades y restricciones del cliente;
- comparar alternativas de servicios con criterios y costos;
- construir una prueba de concepto acotada con criterios de éxito;
- estimar costo total y sensibilidad al uso;
- diseñar el plan de migración o de adopción con reversión;
- explicar riesgos y límites sin vender supuestos como garantías.

## ✅ Responsabilidades y límites

- Responde por que la propuesta sea viable, honesta en costos y riesgos, y adoptable.
- Documenta supuestos y los contrasta con evidencia.
- Define criterios de éxito antes de la prueba de concepto.
- No promete resultados que no puede verificar.
- No sustituye al cloud architect en el diseño detallado ni al equipo de seguridad: coordina con ellos.

## 🧠 Qué necesitas saber

Modelos de servicio y responsabilidad compartida, ejecución gestionada, identidad y redes, escalado y costos, portabilidad, plataformas internas, descubrimiento y valor, economía del producto, compras y evaluación de proveedores, decisión multicriterio.

## 📚 Tu ruta en el programa

1. [Parte 33 — Cloud, plataforma e infraestructura](../classes/part-33-cloud-plataforma-e-infraestructura/README.md) para servicios, costos, portabilidad y plataformas.
2. [Parte 51 — Arquitectura empresarial y de soluciones](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) para brechas, transición, decisión y gobierno.
3. [Parte 44 — Gestión, liderazgo y práctica profesional](../classes/part-44-gestion-liderazgo-y-practica-profesional/README.md) para proveedores, riesgos y economía.
4. [Parte 11 — Economía, métricas y decisiones de producto](../classes/part-11-economia-metricas-y-decisiones-de-producto/README.md) para economía y métricas de decisión.

<!-- role-depth:start -->
## 🗺️ Sistema profesional del rol

![Diagrama de flujo con 5 pasos. Recorrido: «🎯 Necesidad»; luego «🧠 Opciones»; luego «🛠️ Prueba»; luego «🔎 Costo»; luego «📈 Adopción».](../site/assets/figures/mermaid-4bb3a2329c.svg)

El gráfico no representa una cascada rígida. Muestra el bucle profesional que este rol
debe poder recorrer: comprender el contexto, tomar una decisión, intervenir, observar
el efecto y convertir lo aprendido en una mejora. En **🤝 Cloud Solutions Architect**, saltar directamente a
la herramienta suele ocultar el problema, mientras que terminar sin evidencia deja la
decisión en una opinión. La misión concreta es: Traduce una necesidad de cliente o de negocio en una solución cloud viable: servicios, integración, costo, riesgos y plan de adopción, y la acompaña hasta que opera. Cada transición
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

- [🧩 Solutions Architect](solutions-architect.md); [☁️ Cloud Architect](cloud-architect.md); [💸 FinOps Engineer](finops-engineer.md);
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
| 1 | [Parte 33 · Cloud, plataforma e infraestructura](../classes/part-33-cloud-plataforma-e-infraestructura/README.md) | desarrollada | [SE-P33-C001 · IaaS, PaaS, SaaS y responsabilidad compartida](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c001-iaas-paas-saas-y-responsabilidad-compartida/README.md)<br>[SE-P33-C004 · Serverless y ejecución gestionada](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c004-serverless-y-ejecucion-gestionada/README.md)<br>[SE-P33-C005 · Redes, identidad y secretos en cloud](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c005-redes-identidad-y-secretos-en-cloud/README.md)<br>[SE-P33-C008 · Escalado, capacidad y costos](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c008-escalado-capacidad-y-costos/README.md)<br>[SE-P33-C009 · Multi-cloud, híbrido y portabilidad real](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c009-multi-cloud-hibrido-y-portabilidad-real/README.md)<br>[SE-P33-C010 · Plataformas internas y golden paths](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c010-plataformas-internas-y-golden-paths/README.md) | Profundiza **cloud, infraestructura y plataformas** desde la responsabilidad del rol. | Entorno reproducible y eliminable. |
| 2 | [Parte 11 · Economía, métricas y decisiones de producto](../classes/part-11-economia-metricas-y-decisiones-de-producto/README.md) | desarrollada | [SE-P11-C002 · Costos de construcción, operación y oportunidad](../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c002-costos-de-construccion-operacion-y-oportunidad/README.md)<br>[SE-P11-C008 · FinOps de producto y costo por resultado](../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c008-finops-de-producto-y-costo-por-resultado/README.md) | Profundiza **economía, métricas y experimentación** desde la responsabilidad del rol. | Caso económico con sensibilidad. |
| 3 | [Parte 44 · Gestión, liderazgo y práctica profesional](../classes/part-44-gestion-liderazgo-y-practica-profesional/README.md) | desarrollada | [SE-P44-C006 · Gestión de riesgos y decisiones ejecutivas](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c006-gestion-de-riesgos-y-decisiones-ejecutivas/README.md)<br>[SE-P44-C007 · Compras, proveedores y evaluación técnica](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c007-compras-proveedores-y-evaluacion-tecnica/README.md)<br>[SE-P44-C009 · Economía del software y costo total](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c009-economia-del-software-y-costo-total/README.md) | Profundiza **liderazgo, organización y decisiones** desde la responsabilidad del rol. | Propuesta defendida ante conflicto. |
| 4 | [Parte 51 · Arquitectura empresarial y de soluciones](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) | desarrollada | [SE-P51-C001 · Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md)<br>[SE-P51-C008 · AS-IS, TO-BE, brechas y arquitecturas de transición](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md)<br>[SE-P51-C009 · Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md)<br>[SE-P51-C010 · Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md)<br>[SE-P51-C012 · Proyecto: dossier de arquitectura empresarial trazable](../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c012-proyecto-dossier-de-arquitectura-empresarial-trazable/README.md) | Profundiza **arquitectura empresarial, marcos, notaciones, decisión y gobierno** desde la responsabilidad del rol. | Dossier de arquitectura empresarial trazable. |
| 5 | [Parte 31 · Integración, eventos y mensajería](../classes/part-31-integracion-eventos-y-mensajeria/README.md) | desarrollada | [SE-P31-C001 · Integración síncrona y asíncrona](../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c001-integracion-sincrona-y-asincrona/README.md)<br>[SE-P31-C003 · Brokers, colas, topics y logs distribuidos](../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c003-brokers-colas-topics-y-logs-distribuidos/README.md) | Profundiza **eventos, mensajería y compatibilidad** desde la responsabilidad del rol. | Flujo tolerante a duplicados. |
| 6 | [Parte 38 · Seguridad, privacidad y cumplimiento](../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md) | desarrollada | [SE-P38-C003 · Autorización, recursos y mínimo privilegio](../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c003-autorizacion-recursos-y-minimo-privilegio/README.md)<br>[SE-P38-C010 · Cumplimiento, evidencia y límites legales](../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c010-cumplimiento-evidencia-y-limites-legales/README.md) | Profundiza **seguridad, privacidad y cumplimiento** desde la responsabilidad del rol. | Controles con pruebas y evidencia. |

### ✅ Clases ya desarrolladas que sostienen la ruta hoy

El núcleo anterior apunta a la capacidad profesional completa. Estas clases de apoyo,
de las Partes [00](../classes/part-00-ingenieria-de-software-como-profesion/README.md)–[51](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) (`SE-P00-C001`–`SE-P51-C012`), también tienen contenido desarrollado y
permiten practicar el rol desde otros ángulos:

| Clase desarrollada | Parte |
| --- | --- |
| [SE-P33-C003 · Orquestación y scheduling](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c003-orquestacion-y-scheduling/README.md) | [Parte 33](../classes/part-33-cloud-plataforma-e-infraestructura/README.md) |
| [SE-P33-C006 · Infraestructura como código y estado](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c006-infraestructura-como-codigo-y-estado/README.md) | [Parte 33](../classes/part-33-cloud-plataforma-e-infraestructura/README.md) |
| [SE-P33-C007 · Entornos, cuentas y separación de responsabilidades](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c007-entornos-cuentas-y-separacion-de-responsabilidades/README.md) | [Parte 33](../classes/part-33-cloud-plataforma-e-infraestructura/README.md) |
| [SE-P33-C012 · Proyecto: plataforma mínima reproducible](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c012-proyecto-plataforma-minima-reproducible/README.md) | [Parte 33](../classes/part-33-cloud-plataforma-e-infraestructura/README.md) |
| [SE-P44-C010 · Portafolio, entrevistas y defensa profesional](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c010-portafolio-entrevistas-y-defensa-profesional/README.md) | [Parte 44](../classes/part-44-gestion-liderazgo-y-practica-profesional/README.md) |

**Cómo recorrerla.** Empieza por [SE-P33-C001](../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c001-iaas-paas-saas-y-responsabilidad-compartida/README.md) para fijar el
primer mecanismo, usa [SE-P44-C009](../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c009-economia-del-software-y-costo-total/README.md) para integrar el
centro de la especialidad y llega a [SE-P38-C010](../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c010-cumplimiento-evidencia-y-limites-legales/README.md) cuando ya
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
| **Servicio gestionado o propio** | Ceder operación con dependencia evaluada. | Costo total y plan de salida. |
| **Migrar de una vez o por etapas** | Reducir riesgo con coexistencia. | Plan de transición con reversión. |
| **Prueba de concepto amplia o acotada** | Acotar al riesgo que invalida la decisión. | Criterios de éxito previos. |

La calidad de una decisión no se juzga porque coincida con una herramienta popular.
Debe hacer explícitos contexto, restricciones, alternativas descartadas, coste de
cambio y condición de revisión. En especial, **Servicio gestionado o propio**, **Migrar de una vez o por etapas**
y **Prueba de concepto amplia o acotada** cambian de respuesta cuando cambia el riesgo. Una solución
correcta en un prototipo puede ser irresponsable en un sistema regulado; una solución
robusta para un servicio crítico puede ser desperdicio en una herramienta interna.

## 🚨 Escenario profesional: La solución cumple la demo pero falla con los datos reales

**Síntoma.** La prueba de concepto omitió volumen e identidad. La respuesta madura evita convertir la primera
correlación en causa y conserva evidencia antes de modificar el sistema.

![Diagrama de flujo con 6 pasos. Recorrido: «⚠️ Síntoma»; luego «🔎 Hipótesis»; luego «🧯 Contención»; luego «🧠 Diagnóstico»; luego «🛠️ Recuperación»; luego «📚 Prevención».](../site/assets/figures/mermaid-637bdc6ac9.svg)

**Cómo leer el diagrama:** empieza en «⚠️ Síntoma» y sigue las flechas hasta el final del recorrido. Las filas se leen como una serpentina: de izquierda a derecha y, en la fila siguiente, de derecha a izquierda.

1. **Detectar y delimitar:** identifica quién o qué está afectado, desde cuándo y qué
   cambió. Conserva timestamps, versiones, entradas y señales suficientes para no
   destruir la escena al intentar arreglarla.
2. **Investigar:** Repetir la prueba con datos y restricciones reales. Formula al menos dos hipótesis rivales
   y define qué observación refutaría cada una.
3. **Contener:** reduce blast radius y daño sin prometer una corrección todavía. La
   contención debe ser reversible, visible y compatible con las obligaciones del
   sistema.
4. **Recuperar:** Renegociar alcance con evidencia y ajustar el plan. Verifica la tarea completa, no sólo que un
   proceso volvió a estar verde.
5. **Aprender:** añade una regresión, señal o control que detecte la misma clase de
   fallo. Documenta qué deuda permanece y quién revisará la acción.

El escenario evalúa método además de resultado. Una recuperación rápida que borra la
causa, oculta pérdida de datos o deja al equipo sin mecanismo preventivo no demuestra
dominio del rol.

## 📊 Señales útiles y límites de las métricas

| Señal | Qué ayuda a observar | Trampa que debe evitarse |
| --- | --- | --- |
| **Tiempo hasta valor** | Duración desde decisión hasta uso efectivo. | Medir la firma del contrato. |
| **Costo total por escenario** | Construcción integración operación y salida. | Comparar solo licencias. |
| **Supuestos con evidencia** | Supuestos contrastados antes de comprometer. | Convertir todo en riesgo verde. |

Ninguna señal debe convertirse en ranking individual. Combina tendencia cuantitativa,
muestreo de casos, feedback cualitativo y contexto de carga. Declara ventana,
denominador, fuente, exclusiones y quién puede actuar sobre el resultado. Si una
métrica mejora mientras el outcome o el riesgo empeoran, el sistema está optimizando
el indicador y no el trabajo.

## 🧩 Proyecto integrador del rol: Propuesta de solución cloud transitable

**Propósito:** resolver una necesidad de cliente sintético con servicios cloud costo y adopción. El resultado esperado es **alternativas prueba de concepto estimación con sensibilidad plan de adopción y reversión**.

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

1. ¿En qué contexto elegirías **Servicio gestionado o propio** y qué evidencia te haría cambiar?
2. ¿Cómo distinguirías síntoma, causa y daño en el escenario **La solución cumple la demo pero falla con los datos reales**?
3. ¿Qué clase asociada usarías para diseñar el mecanismo y cuál para verificarlo?
4. ¿Qué parte de **Propuesta de solución cloud transitable** no automatizarías todavía y por qué?
5. ¿Qué métrica podría mejorar mientras el sistema empeora y qué guardrail añadirías?
6. ¿Dónde termina la autoridad de este rol y cuándo debe escalar o pedir revisión?

Una respuesta fuerte usa un caso, reconoce incertidumbre y propone una comprobación.
Nombrar una herramienta sin explicar mecanismo, fallo y límite no demuestra la
competencia.

## 🔗 Fuentes primarias y oficiales

- [AWS Well-Architected Framework](https://aws.amazon.com/architecture/well-architected/) — **Amazon Web Services**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [The NIST Definition of Cloud Computing SP 800-145](https://csrc.nist.gov/pubs/sp/800/145/final) — **NIST**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [The TOGAF Standard, 10th Edition](https://www.opengroup.org/togaf) — **The Open Group**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html) — **ISO**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.

Las fuentes orientan principios, vocabulario y prácticas; no convierten la guía en una
certificación ni sustituyen la documentación específica del sistema, la jurisdicción
o la tecnología utilizada.
<!-- role-depth:end -->

## 🧪 Evidencia de portafolio

- propuesta de solución con alternativas y criterios;
- prueba de concepto con criterios definidos antes y resultado medido;
- estimación de costo con sensibilidad y supuestos;
- plan de adopción con reversión.

## 📈 Progresión

Cloud Engineer o Solutions Architect → Cloud Solutions Architect → Principal de Soluciones.

## ⚠️ Mitos frecuentes

- “La mejor solución es la más nueva.” La mejor es la que el cliente puede operar y costear.
- “La prueba de concepto demuestra todo.” Solo prueba lo que se midió, en las condiciones usadas.
- “El costo estimado es el costo real.” Es una hipótesis con rango.

## 🚀 Siguientes pasos

1. Redacta los criterios de éxito de una prueba de concepto antes de ejecutarla.
2. Estima el costo con tres escenarios y explica los supuestos.
3. Describe el plan de reversión de una migración.

---

[⬅️ Volver a las rutas](README.md) · [🏠 Inicio del programa](../README.md)
