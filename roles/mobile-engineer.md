# 📱 Mobile Engineer
<!-- role-visual:start -->
<div align="center">

[![Familia](https://img.shields.io/badge/familia-Clientes-6f42c1?style=for-the-badge)](README.md)
[![Nivel](https://img.shields.io/badge/recorrido-junior%20%E2%86%92%20principal-0969da?style=for-the-badge)](../ROADMAP.md)
[![Núcleo](https://img.shields.io/badge/n%C3%BAcleo-P14%20%C2%B7%20P21%20%C2%B7%20P26%20%C2%B7%20P35%20%C2%B7%20P36%20%C2%B7%20P38%20%C2%B7%20P39-2da44e?style=for-the-badge)](#-partes-y-clases-asociadas)

**La guía conecta trabajo real, decisiones, clases concretas y evidencia defendible.**

</div>
<!-- role-visual:end -->


> Construye aplicaciones móviles que conservan datos, identidad y experiencia bajo
> ciclos de vida interrumpidos, conectividad variable y restricciones de plataforma.
>
> **Entrada habitual:** junior/semi-senior · **Foco:** cliente móvil y sincronización
> · **Evidencia central:** aplicación offline-first con actualización recuperable

## 🧭 Qué es y por qué importa

Mobile engineering no es reducir una web a una pantalla pequeña. El sistema pierde
conectividad, cambia de proceso, recibe permisos revocables y debe convivir con tiendas,
versiones del sistema operativo, energía limitada y datos locales sensibles.

## 🗓️ Un día en el puesto

- convertir un flujo de producto en estados de interfaz y navegación;
- investigar un cierre, consumo de batería o sincronización duplicada;
- revisar permisos, almacenamiento y telemetría respetuosa;
- probar varios tamaños, lectores de pantalla y conectividad degradada;
- preparar una entrega gradual y vigilar regresiones por versión.

## ✅ Responsabilidades y límites

- Responde por experiencia, ciclo de vida, datos locales y compatibilidad del cliente.
- Decide entre nativo, multiplataforma y web según restricciones, no por moda.
- No supone red permanente ni proceso siempre vivo.
- No almacena secretos del servidor ni datos sensibles sin modelo de amenaza.

## 🧠 Qué necesitas saber

Plataformas móviles, UI y estado; concurrencia y ciclo de vida; HTTP, caché y
sincronización; almacenamiento, permisos y privacidad; accesibilidad, i18n, pruebas,
profiling, distribución, crash reporting y rollback.

## 📚 Tu ruta en el programa

1. Partes [00](../classes/part-00-ingenieria-de-software-como-profesion/README.md)–[09](../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/README.md) para fundamentos, programación y depuración.
2. Partes [10](../classes/part-10-descubrimiento-y-estrategia-de-producto/README.md)–[14](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/README.md) para producto, requisitos, UX, accesibilidad e i18n.
3. [Parte 21 — Software móvil, escritorio y multiplataforma](../classes/part-21-software-movil-escritorio-y-multiplataforma/README.md).
4. Partes [20](../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md) y [29](../classes/part-29-datos-persistencia-y-recuperacion/README.md)–[32](../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md) para APIs, sincronización, datos y concurrencia.
5. Partes [35](../classes/part-35-estrategia-y-tecnicas-de-prueba/README.md)–[36](../classes/part-36-calidad-rendimiento-y-resiliencia/README.md) y [38](../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md)–[41](../classes/part-41-observabilidad-sre-e-incidentes/README.md) para pruebas, seguridad, release y observabilidad.

<!-- role-depth:start -->
## 🗺️ Sistema profesional del rol

![Diagrama de flujo con 5 pasos. Recorrido: «🎯 Ciclo de vida»; luego «🧠 Estado local»; luego «🛠️ Sincronización»; luego «🔎 Distribución»; luego «📈 Aprendizaje».](../site/assets/figures/mermaid-a59b98794e.svg)

El gráfico no representa una cascada rígida. Muestra el bucle profesional que este rol
debe poder recorrer: comprender el contexto, tomar una decisión, intervenir, observar
el efecto y convertir lo aprendido en una mejora. En **📱 Mobile Engineer**, saltar directamente a
la herramienta suele ocultar el problema, mientras que terminar sin evidencia deja la
decisión en una opinión. La misión concreta es: Construye aplicaciones móviles que conservan datos, identidad y experiencia bajo ciclos de vida interrumpidos, conectividad variable y restricciones de plataforma. Cada transición
debe conservar supuestos, responsables y una forma de volver atrás.

<table>
<tr>
<td valign="top" width="50%">

### 🎯 Responde por

- decisiones propias de la familia **Clientes**;
- el resultado observable, no sólo la actividad ejecutada;
- límites, riesgos, operación y deuda residual de su intervención;
- evidencia que otra persona pueda revisar o reproducir.

</td>
<td valign="top" width="50%">

### 🤝 Coordina con

- [🎨 Frontend Engineer](frontend-engineer.md); [🖥️ Desktop Engineer](desktop-engineer.md); [⚙️ Backend Engineer](backend-engineer.md);
- producto y personas usuarias cuando cambia una tarea o outcome;
- seguridad, privacidad, accesibilidad y operación según el riesgo;
- quienes mantendrán el sistema después de la entrega.

</td>
</tr>
</table>

El título no concede autoridad automática. El alcance real depende del equipo, la
industria y la criticidad. Esta guía describe un recorrido desde **junior → principal**, pero una
vacante se evalúa por las decisiones que permite tomar, los sistemas que pone bajo
responsabilidad y la evidencia exigida, no por el nombre del cargo.

## 🧱 Partes y clases asociadas

La ruta distingue **parte** —unidad curricular con una capacidad acumulativa— de
**clase asociada** —punto concreto donde se estudia un mecanismo o una decisión. Las
clases siguientes forman el núcleo; no eliminan los prerrequisitos indicados en sus
propias páginas ni convierten en opcional la base común.

| Orden | Parte del programa | Estado | Clases clave | Por qué entra en esta ruta | Evidencia de transferencia |
| ---: | --- | --- | --- | --- | --- |
| 1 | [Parte 14 · Experiencia, accesibilidad e internacionalización](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/README.md) | desarrollada | [SE-P14-C004 · Estados vacíos, carga, error y recuperación](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c004-estados-vacios-carga-error-y-recuperacion/README.md)<br>[SE-P14-C005 · Accesibilidad perceptible, operable y comprensible](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c005-accesibilidad-perceptible-operable-y-comprensible/README.md)<br>[SE-P14-C008 · Responsive, adaptativo y preferencias del usuario](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c008-responsive-adaptativo-y-preferencias-del-usuario/README.md)<br>[SE-P14-C009 · Internacionalización, localización y formatos culturales](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c009-internacionalizacion-localizacion-y-formatos-culturales/README.md) | Profundiza **experiencia, accesibilidad e internacionalización** desde la responsabilidad del rol. | Flujo inclusivo evaluado. |
| 2 | [Parte 21 · Software móvil, escritorio y multiplataforma](../classes/part-21-software-movil-escritorio-y-multiplataforma/README.md) | desarrollada | [SE-P21-C002 · Ciclo de vida, suspensión y reanudación](../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c002-ciclo-de-vida-suspension-y-reanudacion/README.md)<br>[SE-P21-C004 · Almacenamiento local y sincronización](../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c004-almacenamiento-local-y-sincronizacion/README.md)<br>[SE-P21-C005 · Permisos, sensores y capacidades del dispositivo](../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c005-permisos-sensores-y-capacidades-del-dispositivo/README.md)<br>[SE-P21-C008 · Offline-first y resolución de conflictos](../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c008-offline-first-y-resolucion-de-conflictos/README.md)<br>[SE-P21-C009 · Rendimiento, batería y recursos limitados](../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c009-rendimiento-bateria-y-recursos-limitados/README.md)<br>[SE-P21-C010 · Firma, sandbox y seguridad del cliente](../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c010-firma-sandbox-y-seguridad-del-cliente/README.md) | Profundiza **clientes, sincronización y distribución** desde la responsabilidad del rol. | Cliente offline con actualización segura. |
| 3 | [Parte 26 · Patrones de diseño, empresariales y de resiliencia](../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/README.md) | desarrollada | [SE-P26-C003 · GoF estructurales: Adapter, Decorator, Facade, Proxy y Composite](../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c003-gof-estructurales-adapter-decorator-facade-proxy-y-composite/README.md)<br>[SE-P26-C004 · GoF conductuales: Strategy, Observer, Command, State y Template Method](../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c004-gof-conductuales-strategy-observer-command-state-y-template-method/README.md)<br>[SE-P26-C008 · Resiliencia: timeout, retry con jitter y circuit breaker](../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c008-resiliencia-timeout-retry-con-jitter-y-circuit-breaker/README.md)<br>[SE-P26-C009 · Resiliencia: bulkhead, sidecar, ambassador y degradación](../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c009-resiliencia-bulkhead-sidecar-ambassador-y-degradacion/README.md) | Profundiza **patrones de diseño, empresariales y de resiliencia** desde la responsabilidad del rol. | Catálogo de patrones con su costo. |
| 4 | [Parte 35 · Estrategia y técnicas de prueba](../classes/part-35-estrategia-y-tecnicas-de-prueba/README.md) | desarrollada | [SE-P35-C004 · End-to-end, aceptación y recorridos críticos](../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c004-end-to-end-aceptacion-y-recorridos-criticos/README.md)<br>[SE-P35-C007 · Dobles, virtualización y entornos de prueba](../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c007-dobles-virtualizacion-y-entornos-de-prueba/README.md)<br>[SE-P35-C008 · Datos deterministas y gestión de fixtures](../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c008-datos-deterministas-y-gestion-de-fixtures/README.md)<br>[SE-P35-C010 · Flakiness, diagnóstico y mantenimiento](../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c010-flakiness-diagnostico-y-mantenimiento/README.md) | Profundiza **estrategia de pruebas guiada por riesgo** desde la responsabilidad del rol. | Suite que demuestra detección de defectos. |
| 5 | [Parte 36 · Calidad, rendimiento y resiliencia](../classes/part-36-calidad-rendimiento-y-resiliencia/README.md) | desarrollada | [SE-P36-C001 · Modelos de calidad y atributos medibles](../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c001-modelos-de-calidad-y-atributos-medibles/README.md)<br>[SE-P36-C005 · Perfiles, benchmarks y errores de medición](../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c005-perfiles-benchmarks-y-errores-de-medicion/README.md)<br>[SE-P36-C006 · Timeouts, retries, backoff y jitter](../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c006-timeouts-retries-backoff-y-jitter/README.md)<br>[SE-P36-C010 · Calidad de experiencia y presupuestos](../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c010-calidad-de-experiencia-y-presupuestos/README.md) | Profundiza **calidad, rendimiento y resiliencia** desde la responsabilidad del rol. | Informe medido y game day. |
| 6 | [Parte 38 · Seguridad, privacidad y cumplimiento](../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md) | desarrollada | [SE-P38-C002 · Identidad, autenticación y sesiones](../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c002-identidad-autenticacion-y-sesiones/README.md)<br>[SE-P38-C005 · Criptografía aplicada y gestión de claves](../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c005-criptografia-aplicada-y-gestion-de-claves/README.md)<br>[SE-P38-C006 · Secretos, configuración y separación de ambientes](../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c006-secretos-configuracion-y-separacion-de-ambientes/README.md)<br>[SE-P38-C007 · Privacidad por diseño y minimización](../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c007-privacidad-por-diseno-y-minimizacion/README.md) | Profundiza **seguridad, privacidad y cumplimiento** desde la responsabilidad del rol. | Controles con pruebas y evidencia. |
| 7 | [Parte 39 · Build, release y cadena de suministro](../classes/part-39-build-release-y-cadena-de-suministro/README.md) | desarrollada | [SE-P39-C007 · Feature flags y entrega progresiva](../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c007-feature-flags-y-entrega-progresiva/README.md)<br>[SE-P39-C008 · Canary, blue-green y rollback](../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c008-canary-blue-green-y-rollback/README.md)<br>[SE-P39-C009 · Instaladores, paquetes y actualizaciones](../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c009-instaladores-paquetes-y-actualizaciones/README.md)<br>[SE-P39-C012 · Proyecto: release firmado y recuperable](../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c012-proyecto-release-firmado-y-recuperable/README.md) | Profundiza **build, release y cadena de suministro** desde la responsabilidad del rol. | Release firmado y verificable. |

### ✅ Clases ya desarrolladas que sostienen la ruta hoy

El núcleo anterior apunta a la capacidad profesional completa. Estas clases de apoyo,
de las Partes [00](../classes/part-00-ingenieria-de-software-como-profesion/README.md)–[51](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) (`SE-P00-C001`–`SE-P51-C012`), también tienen contenido desarrollado y
permiten practicar el rol desde otros ángulos:

| Clase desarrollada | Parte |
| --- | --- |
| [SE-P21-C001 · Modelos de aplicación móvil y de escritorio](../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c001-modelos-de-aplicacion-movil-y-de-escritorio/README.md) | [Parte 21](../classes/part-21-software-movil-escritorio-y-multiplataforma/README.md) |
| [SE-P21-C003 · Nativo, híbrido, web wrapper y cross-platform](../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c003-nativo-hibrido-web-wrapper-y-cross-platform/README.md) | [Parte 21](../classes/part-21-software-movil-escritorio-y-multiplataforma/README.md) |
| [SE-P21-C006 · Interacción táctil, teclado, mouse y accesibilidad](../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c006-interaccion-tactil-teclado-mouse-y-accesibilidad/README.md) | [Parte 21](../classes/part-21-software-movil-escritorio-y-multiplataforma/README.md) |
| [SE-P21-C007 · Actualizaciones, tiendas y distribución empresarial](../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c007-actualizaciones-tiendas-y-distribucion-empresarial/README.md) | [Parte 21](../classes/part-21-software-movil-escritorio-y-multiplataforma/README.md) |
| [SE-P21-C012 · Proyecto: cliente multiplataforma con sincronización](../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c012-proyecto-cliente-multiplataforma-con-sincronizacion/README.md) | [Parte 21](../classes/part-21-software-movil-escritorio-y-multiplataforma/README.md) |
| [SE-P28-C005 · BFF, API gateway y service mesh](../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md) | [Parte 28](../classes/part-28-estilos-arquitectonicos/README.md) |

**Cómo recorrerla.** Empieza por [SE-P14-C004](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c004-estados-vacios-carga-error-y-recuperacion/README.md) para fijar el
primer mecanismo, usa [SE-P35-C007](../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c007-dobles-virtualizacion-y-entornos-de-prueba/README.md) para integrar el
centro de la especialidad y llega a [SE-P39-C012](../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c012-proyecto-release-firmado-y-recuperable/README.md) cuando ya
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
| **Nativo o multiplataforma** | Comparar capacidad dispositivo rendimiento equipo y vida útil. | Prototipo medido en plataformas objetivo. |
| **Offline o conexión obligatoria** | Definir qué tareas deben sobrevivir y cómo reconciliar. | Escenarios de conflicto y reloj. |
| **Actualización rápida o conservadora** | Equilibrar adopción compatibilidad y rollback limitado por tiendas. | Telemetría por versión y plan de retirada. |

La calidad de una decisión no se juzga porque coincida con una herramienta popular.
Debe hacer explícitos contexto, restricciones, alternativas descartadas, coste de
cambio y condición de revisión. En especial, **Nativo o multiplataforma**, **Offline o conexión obligatoria**
y **Actualización rápida o conservadora** cambian de respuesta cuando cambia el riesgo. Una solución
correcta en un prototipo puede ser irresponsable en un sistema regulado; una solución
robusta para un servicio crítico puede ser desperdicio en una herramienta interna.

## 🚨 Escenario profesional: La aplicación reanuda con estado obsoleto y duplica una acción

**Síntoma.** El sistema suspendió el proceso durante una operación parcial. La respuesta madura evita convertir la primera
correlación en causa y conserva evidencia antes de modificar el sistema.

![Diagrama de flujo con 6 pasos. Recorrido: «⚠️ Síntoma»; luego «🔎 Hipótesis»; luego «🧯 Contención»; luego «🧠 Diagnóstico»; luego «🛠️ Recuperación»; luego «📚 Prevención».](../site/assets/figures/mermaid-637bdc6ac9.svg)

**Cómo leer el diagrama:** empieza en «⚠️ Síntoma» y sigue las flechas hasta el final del recorrido. Las filas se leen como una serpentina: de izquierda a derecha y, en la fila siguiente, de derecha a izquierda.

1. **Detectar y delimitar:** identifica quién o qué está afectado, desde cuándo y qué
   cambió. Conserva timestamps, versiones, entradas y señales suficientes para no
   destruir la escena al intentar arreglarla.
2. **Investigar:** Reconstruir lifecycle persistencia reloj y protocolo de idempotencia. Formula al menos dos hipótesis rivales
   y define qué observación refutaría cada una.
3. **Contener:** reduce blast radius y daño sin prometer una corrección todavía. La
   contención debe ser reversible, visible y compatible con las obligaciones del
   sistema.
4. **Recuperar:** Reconciliar sin pérdida y probar suspensión cierre y actualización. Verifica la tarea completa, no sólo que un
   proceso volvió a estar verde.
5. **Aprender:** añade una regresión, señal o control que detecte la misma clase de
   fallo. Documenta qué deuda permanece y quién revisará la acción.

El escenario evalúa método además de resultado. Una recuperación rápida que borra la
causa, oculta pérdida de datos o deja al equipo sin mecanismo preventivo no demuestra
dominio del rol.

## 📊 Señales útiles y límites de las métricas

| Señal | Qué ayuda a observar | Trampa que debe evitarse |
| --- | --- | --- |
| **Sesiones sin crash** | Estabilidad por versión dispositivo y sistema. | Celebrar un promedio que oculta modelos afectados. |
| **Éxito de sincronización** | Operaciones convergentes después de desconexión. | Contar reintentos como éxito. |
| **Consumo por tarea** | Batería red y almacenamiento de una acción útil. | Medir sólo en emulador. |

Ninguna señal debe convertirse en ranking individual. Combina tendencia cuantitativa,
muestreo de casos, feedback cualitativo y contexto de carga. Declara ventana,
denominador, fuente, exclusiones y quién puede actuar sobre el resultado. Si una
métrica mejora mientras el outcome o el riesgo empeoran, el sistema está optimizando
el indicador y no el trabajo.

## 🧩 Proyecto integrador del rol: Cliente offline-first distribuible

**Propósito:** resolver una tarea con conectividad intermitente y actualización segura. El resultado esperado es **cliente sincronización conflicto accesibilidad telemetría matriz de dispositivos y plan de rollback**.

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

1. ¿En qué contexto elegirías **Nativo o multiplataforma** y qué evidencia te haría cambiar?
2. ¿Cómo distinguirías síntoma, causa y daño en el escenario **La aplicación reanuda con estado obsoleto y duplica una acción**?
3. ¿Qué clase asociada usarías para diseñar el mecanismo y cuál para verificarlo?
4. ¿Qué parte de **Cliente offline-first distribuible** no automatizarías todavía y por qué?
5. ¿Qué métrica podría mejorar mientras el sistema empeora y qué guardrail añadirías?
6. ¿Dónde termina la autoridad de este rol y cuándo debe escalar o pedir revisión?

Una respuesta fuerte usa un caso, reconoce incertidumbre y propone una comprobación.
Nombrar una herramienta sin explicar mecanismo, fallo y límite no demuestra la
competencia.

## 🔗 Fuentes primarias y oficiales

- [Web Content Accessibility Guidelines 2.2](https://www.w3.org/TR/WCAG22/) — **W3C**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html) — **ISO**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html) — **Semantic Versioning project**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.

Las fuentes orientan principios, vocabulario y prácticas; no convierten la guía en una
certificación ni sustituyen la documentación específica del sistema, la jurisdicción
o la tecnología utilizada.
<!-- role-depth:end -->

## 🧪 Evidencia de portafolio

- cliente offline-first con reconciliación de conflictos;
- pruebas de ciclo de vida, permisos y accesibilidad;
- medición de arranque, memoria, red y energía;
- plan de migración local y rollout con rollback.

## 📈 Progresión

Mobile Junior → Mobile Engineer → Senior → Staff Mobile, Platform Mobile o Architect.
Crecer significa dominar más estados, plataformas y riesgos, no sumar pantallas.

## ⚠️ Mitos frecuentes

- “Multiplataforma elimina diferencias.” Las abstrae hasta que una capacidad las expone.
- “Funciona en el emulador.” No demuestra energía, sensores ni redes reales.
- “La tienda es el despliegue.” También existen adopción, compatibilidad y retirada.

## 🚀 Siguientes pasos

1. Modela el ciclo de vida y los estados offline antes de elegir framework.
2. Implementa sincronización idempotente con conflictos deliberados.
3. Mide una versión y demuestra actualización y recuperación.

---

[⬅️ Volver a las rutas](README.md) · [🏠 Inicio del programa](../README.md)
