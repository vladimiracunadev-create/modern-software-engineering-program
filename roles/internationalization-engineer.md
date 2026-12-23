# 🌍 Internationalization Engineer
<!-- role-visual:start -->
<div align="center">

[![Familia](https://img.shields.io/badge/familia-Globalizaci%C3%B3n-6f42c1?style=for-the-badge)](README.md)
[![Nivel](https://img.shields.io/badge/recorrido-semi--senior%20%E2%86%92%20lead-0969da?style=for-the-badge)](../ROADMAP.md)
[![Núcleo](https://img.shields.io/badge/n%C3%BAcleo-P01%20%C2%B7%20P12%20%C2%B7%20P14%20%C2%B7%20P17%20%C2%B7%20P19%20%C2%B7%20P21%20%C2%B7%20P29%20%C2%B7%20P35-2da44e?style=for-the-badge)](#-partes-y-clases-asociadas)

**La guía conecta trabajo real, decisiones, clases concretas y evidencia defendible.**

</div>
<!-- role-visual:end -->


> Diseña productos que representan idioma, texto, tiempo, número y dirección sin
> codificar supuestos culturales imposibles de corregir al traducir.
>
> **Entrada habitual:** semi-senior · **Foco:** i18n, l10n y datos globales
> · **Evidencia central:** flujo probado en varios locales, zonas horarias y RTL

## 🧭 Qué es y por qué importa

Internationalization engineering separa contenido, representación y lógica para que
un producto pueda localizarse sin bifurcar código. Atiende Unicode, pluralización,
calendarios, moneda, zonas horarias, layout y operación del catálogo de traducciones.

## 🗓️ Un día en el puesto

- detectar texto concatenado o supuesto de formato;
- revisar identificadores y contexto de traducción;
- reproducir un fallo de zona horaria o normalización Unicode;
- probar expansión de texto y dirección RTL;
- coordinar localización, QA, contenido y release.

## ✅ Responsabilidades y límites

- Responde por arquitectura y herramientas de internacionalización.
- Distingue almacenar un instante de presentarlo en un contexto humano.
- No traduce mecánicamente términos de dominio sin contexto.
- No afirma soporte de un locale que no fue probado ni mantenido.

## 🧠 Qué necesitas saber

Unicode, normalización, graphemes, locale, CLDR, pluralización, fechas, calendarios,
zonas horarias, monedas, collation, RTL, recursos, pseudo-localización, accesibilidad,
testing y workflow de traducción.

## 📚 Tu ruta en el programa

1. Partes [01](../classes/part-01-computadores-y-representacion-de-informacion/README.md) y [03](../classes/part-03-redes-internet-y-protocolos/README.md)–[09](../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/README.md) para representación y software base.
2. Partes [10](../classes/part-10-descubrimiento-y-estrategia-de-producto/README.md)–[13](../classes/part-13-especificaciones-contratos-y-modelos/README.md) para usuarios, dominio y contratos.
3. [Parte 14](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/README.md) como núcleo.
4. Partes [19](../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)–[21](../classes/part-21-software-movil-escritorio-y-multiplataforma/README.md) y [29](../classes/part-29-datos-persistencia-y-recuperacion/README.md) para interfaces, APIs y persistencia.
5. Partes [35](../classes/part-35-estrategia-y-tecnicas-de-prueba/README.md), [39](../classes/part-39-build-release-y-cadena-de-suministro/README.md)–[40](../classes/part-40-ci-cd-iac-y-platform-engineering/README.md) para pruebas, release y automatización.

<!-- role-depth:start -->
## 🗺️ Sistema profesional del rol

![Diagrama de flujo con 5 pasos. Recorrido: «🎯 Dato internacional»; luego «🧠 Locale»; luego «🛠️ Presentación»; luego «🔎 Localización»; luego «📈 Verificación».](../site/assets/figures/mermaid-b6a0ce6aa8.svg)

El gráfico no representa una cascada rígida. Muestra el bucle profesional que este rol
debe poder recorrer: comprender el contexto, tomar una decisión, intervenir, observar
el efecto y convertir lo aprendido en una mejora. En **🌍 Internationalization Engineer**, saltar directamente a
la herramienta suele ocultar el problema, mientras que terminar sin evidencia deja la
decisión en una opinión. La misión concreta es: Diseña productos que representan idioma, texto, tiempo, número y dirección sin codificar supuestos culturales imposibles de corregir al traducir. Cada transición
debe conservar supuestos, responsables y una forma de volver atrás.

<table>
<tr>
<td valign="top" width="50%">

### 🎯 Responde por

- decisiones propias de la familia **Globalización**;
- el resultado observable, no sólo la actividad ejecutada;
- límites, riesgos, operación y deuda residual de su intervención;
- evidencia que otra persona pueda revisar o reproducir.

</td>
<td valign="top" width="50%">

### 🤝 Coordina con

- [🎨 Frontend Engineer](frontend-engineer.md); [📱 Mobile Engineer](mobile-engineer.md); [♿ Accessibility Engineer](accessibility-engineer.md);
- producto y personas usuarias cuando cambia una tarea o outcome;
- seguridad, privacidad, accesibilidad y operación según el riesgo;
- quienes mantendrán el sistema después de la entrega.

</td>
</tr>
</table>

El título no concede autoridad automática. El alcance real depende del equipo, la
industria y la criticidad. Esta guía describe un recorrido desde **semi-senior → lead**, pero una
vacante se evalúa por las decisiones que permite tomar, los sistemas que pone bajo
responsabilidad y la evidencia exigida, no por el nombre del cargo.

## 🧱 Partes y clases asociadas

La ruta distingue **parte** —unidad curricular con una capacidad acumulativa— de
**clase asociada** —punto concreto donde se estudia un mecanismo o una decisión. Las
clases siguientes forman el núcleo; no eliminan los prerrequisitos indicados en sus
propias páginas ni convierten en opcional la base común.

| Orden | Parte del programa | Estado | Clases clave | Por qué entra en esta ruta | Evidencia de transferencia |
| ---: | --- | --- | --- | --- | --- |
| 1 | [Parte 01 · Computadores y representación de información](../classes/part-01-computadores-y-representacion-de-informacion/README.md) | desarrollada | [SE-P01-C002 · Bits, bytes, bases numéricas y representación](../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c002-bits-bytes-bases-numericas-y-representacion/README.md)<br>[SE-P01-C003 · Texto, Unicode, codificaciones y mojibake](../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md)<br>[SE-P01-C004 · Enteros, coma flotante, precisión y errores numéricos](../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c004-enteros-coma-flotante-precision-y-errores-numericos/README.md)<br>[SE-P01-C012 · Proyecto: informe reproducible de comportamiento y recursos](../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c012-proyecto-informe-reproducible-de-comportamiento-y-recursos/README.md) | Profundiza **máquina, memoria, representación y coste físico** desde la responsabilidad del rol. | Experimento reproducible de recursos. |
| 2 | [Parte 12 · Ingeniería de requisitos](../classes/part-12-ingenieria-de-requisitos/README.md) | desarrollada | [SE-P12-C003 · Atributos de calidad y restricciones](../classes/part-12-ingenieria-de-requisitos/se-p12-c003-atributos-de-calidad-y-restricciones/README.md)<br>[SE-P12-C005 · Criterios de aceptación y ejemplos](../classes/part-12-ingenieria-de-requisitos/se-p12-c005-criterios-de-aceptacion-y-ejemplos/README.md)<br>[SE-P12-C008 · Requisitos regulatorios, de datos y seguridad](../classes/part-12-ingenieria-de-requisitos/se-p12-c008-requisitos-regulatorios-de-datos-y-seguridad/README.md)<br>[SE-P12-C010 · Ambigüedad, contradicción e incompletitud](../classes/part-12-ingenieria-de-requisitos/se-p12-c010-ambiguedad-contradiccion-e-incompletitud/README.md) | Profundiza **requisitos, restricciones y trazabilidad** desde la responsabilidad del rol. | Baseline de requisitos revisable. |
| 3 | [Parte 14 · Experiencia, accesibilidad e internacionalización](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/README.md) | desarrollada | [SE-P14-C007 · Diseño visual, tipografía, color y contraste](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c007-diseno-visual-tipografia-color-y-contraste/README.md)<br>[SE-P14-C008 · Responsive, adaptativo y preferencias del usuario](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c008-responsive-adaptativo-y-preferencias-del-usuario/README.md)<br>[SE-P14-C009 · Internacionalización, localización y formatos culturales](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c009-internacionalizacion-localizacion-y-formatos-culturales/README.md)<br>[SE-P14-C010 · Investigación de usabilidad y medición](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c010-investigacion-de-usabilidad-y-medicion/README.md)<br>[SE-P14-C012 · Proyecto: prototipo accesible evaluado con usuarios](../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c012-proyecto-prototipo-accesible-evaluado-con-usuarios/README.md) | Profundiza **experiencia, accesibilidad e internacionalización** desde la responsabilidad del rol. | Flujo inclusivo evaluado. |
| 4 | [Parte 17 · Documentación y conocimiento técnico](../classes/part-17-documentacion-y-conocimiento-tecnico/README.md) | desarrollada | [SE-P17-C001 · Documentación orientada a tareas y audiencias](../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c001-documentacion-orientada-a-tareas-y-audiencias/README.md)<br>[SE-P17-C003 · README, instalación y primer éxito](../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c003-readme-instalacion-y-primer-exito/README.md)<br>[SE-P17-C008 · Docs as code, revisión y publicación](../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c008-docs-as-code-revision-y-publicacion/README.md)<br>[SE-P17-C009 · Búsqueda, glosarios y arquitectura de conocimiento](../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c009-busqueda-glosarios-y-arquitectura-de-conocimiento/README.md) | Profundiza **documentación, decisiones y conocimiento operativo** desde la responsabilidad del rol. | Paquete documental probado por terceros. |
| 5 | [Parte 19 · Web, frontend y aplicaciones progresivas](../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md) | desarrollada | [SE-P19-C001 · Plataforma web, HTML semántico y CSS](../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c001-plataforma-web-html-semantico-y-css/README.md)<br>[SE-P19-C005 · Formularios, validación y experiencia de error](../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c005-formularios-validacion-y-experiencia-de-error/README.md)<br>[SE-P19-C006 · Navegación, routing y URLs durables](../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c006-navegacion-routing-y-urls-durables/README.md)<br>[SE-P19-C010 · SEO, metadatos y descubribilidad](../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c010-seo-metadatos-y-descubribilidad/README.md)<br>[SE-P19-C016 · Proyecto: aplicación web accesible y offline](../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c016-proyecto-aplicacion-web-accesible-y-offline/README.md) | Profundiza **plataforma web, estado y experiencia cliente** desde la responsabilidad del rol. | Aplicación accesible y observable. |
| 6 | [Parte 21 · Software móvil, escritorio y multiplataforma](../classes/part-21-software-movil-escritorio-y-multiplataforma/README.md) | desarrollada | [SE-P21-C004 · Almacenamiento local y sincronización](../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c004-almacenamiento-local-y-sincronizacion/README.md)<br>[SE-P21-C007 · Actualizaciones, tiendas y distribución empresarial](../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c007-actualizaciones-tiendas-y-distribucion-empresarial/README.md)<br>[SE-P21-C008 · Offline-first y resolución de conflictos](../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c008-offline-first-y-resolucion-de-conflictos/README.md)<br>[SE-P21-C011 · Taller: adaptar un producto a dos plataformas](../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c011-taller-adaptar-un-producto-a-dos-plataformas/README.md) | Profundiza **clientes, sincronización y distribución** desde la responsabilidad del rol. | Cliente offline con actualización segura. |
| 7 | [Parte 29 · Datos, persistencia y recuperación](../classes/part-29-datos-persistencia-y-recuperacion/README.md) | desarrollada | [SE-P29-C001 · Modelado conceptual, lógico y físico](../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c001-modelado-conceptual-logico-y-fisico/README.md)<br>[SE-P29-C004 · Restricciones, invariantes y consistencia](../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c004-restricciones-invariantes-y-consistencia/README.md)<br>[SE-P29-C005 · Consultas, índices y patrones de acceso](../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c005-consultas-indices-y-patrones-de-acceso/README.md)<br>[SE-P29-C010 · Privacidad, retención y ciclo de vida del dato](../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md) | Profundiza **persistencia, transacciones y recuperación** desde la responsabilidad del rol. | Capa de datos restaurable. |
| 8 | [Parte 35 · Estrategia y técnicas de prueba](../classes/part-35-estrategia-y-tecnicas-de-prueba/README.md) | desarrollada | [SE-P35-C005 · Pruebas basadas en propiedades y modelos](../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c005-pruebas-basadas-en-propiedades-y-modelos/README.md)<br>[SE-P35-C006 · Mutación, fuzzing y generación de casos](../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md)<br>[SE-P35-C008 · Datos deterministas y gestión de fixtures](../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c008-datos-deterministas-y-gestion-de-fixtures/README.md)<br>[SE-P35-C011 · Taller: demostrar que una prueba detecta defectos](../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c011-taller-demostrar-que-una-prueba-detecta-defectos/README.md) | Profundiza **estrategia de pruebas guiada por riesgo** desde la responsabilidad del rol. | Suite que demuestra detección de defectos. |

### ✅ Clases ya desarrolladas que sostienen la ruta hoy

El núcleo anterior apunta a la capacidad profesional completa. Estas clases de apoyo,
de las Partes [00](../classes/part-00-ingenieria-de-software-como-profesion/README.md)–[51](../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) (`SE-P00-C001`–`SE-P51-C012`), también tienen contenido desarrollado y
permiten practicar el rol desde otros ángulos:

| Clase desarrollada | Parte |
| --- | --- |
| [SE-P05-C007 · Entrada, salida y serialización](../classes/part-05-fundamentos-de-programacion/se-p05-c007-entrada-salida-y-serializacion/README.md) | [Parte 05](../classes/part-05-fundamentos-de-programacion/README.md) |
| [SE-P38-C007 · Privacidad por diseño y minimización](../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c007-privacidad-por-diseno-y-minimizacion/README.md) | [Parte 38](../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md) |
| [SE-P38-C010 · Cumplimiento, evidencia y límites legales](../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c010-cumplimiento-evidencia-y-limites-legales/README.md) | [Parte 38](../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md) |
| [SE-P45-C004 · BDD: ejemplos, conversación y lenguaje compartido](../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c004-bdd-ejemplos-conversacion-y-lenguaje-compartido/README.md) | [Parte 45](../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md) |
| [SE-P45-C005 · ATDD y Specification by Example: aceptación ejecutable](../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c005-atdd-y-specification-by-example-aceptacion-ejecutable/README.md) | [Parte 45](../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/README.md) |

**Cómo recorrerla.** Empieza por [SE-P01-C002](../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c002-bits-bytes-bases-numericas-y-representacion/README.md) para fijar el
primer mecanismo, usa [SE-P19-C001](../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c001-plataforma-web-html-semantico-y-css/README.md) para integrar el
centro de la especialidad y llega a [SE-P35-C011](../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c011-taller-demostrar-que-una-prueba-detecta-defectos/README.md) cuando ya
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
| **Almacenar o formatear** | Conservar representación canónica y aplicar locale en el borde. | Pruebas de ida y vuelta. |
| **Traducir texto o rediseñar contenido** | Preservar intención espacio y pluralización. | Pseudo-localización más revisión lingüística. |
| **Hora local o instante** | Distinguir evento zona calendario y regla futura. | Casos de DST y cambios de zona. |

La calidad de una decisión no se juzga porque coincida con una herramienta popular.
Debe hacer explícitos contexto, restricciones, alternativas descartadas, coste de
cambio y condición de revisión. En especial, **Almacenar o formatear**, **Traducir texto o rediseñar contenido**
y **Hora local o instante** cambian de respuesta cuando cambia el riesgo. Una solución
correcta en un prototipo puede ser irresponsable en un sistema regulado; una solución
robusta para un servicio crítico puede ser desperdicio en una herramienta interna.

## 🚨 Escenario profesional: Una reserva cambia de día para ciertos usuarios

**Síntoma.** Se mezcla instante UTC con fecha local y zona implícita. La respuesta madura evita convertir la primera
correlación en causa y conserva evidencia antes de modificar el sistema.

![Diagrama de flujo con 6 pasos. Recorrido: «⚠️ Síntoma»; luego «🔎 Hipótesis»; luego «🧯 Contención»; luego «🧠 Diagnóstico»; luego «🛠️ Recuperación»; luego «📚 Prevención».](../site/assets/figures/mermaid-637bdc6ac9.svg)

**Cómo leer el diagrama:** empieza en «⚠️ Síntoma» y sigue las flechas hasta el final del recorrido. Las filas se leen como una serpentina: de izquierda a derecha y, en la fila siguiente, de derecha a izquierda.

1. **Detectar y delimitar:** identifica quién o qué está afectado, desde cuándo y qué
   cambió. Conserva timestamps, versiones, entradas y señales suficientes para no
   destruir la escena al intentar arreglarla.
2. **Investigar:** Rastrear tipo serialización regla de zona locale y calendario. Formula al menos dos hipótesis rivales
   y define qué observación refutaría cada una.
3. **Contener:** reduce blast radius y daño sin prometer una corrección todavía. La
   contención debe ser reversible, visible y compatible con las obligaciones del
   sistema.
4. **Recuperar:** Corregir modelo migrar datos afectados y añadir matrices de frontera temporal. Verifica la tarea completa, no sólo que un
   proceso volvió a estar verde.
5. **Aprender:** añade una regresión, señal o control que detecte la misma clase de
   fallo. Documenta qué deuda permanece y quién revisará la acción.

El escenario evalúa método además de resultado. Una recuperación rápida que borra la
causa, oculta pérdida de datos o deja al equipo sin mecanismo preventivo no demuestra
dominio del rol.

## 📊 Señales útiles y límites de las métricas

| Señal | Qué ayuda a observar | Trampa que debe evitarse |
| --- | --- | --- |
| **Defectos por locale** | Fallos funcionales y visuales asociados a configuración cultural. | Contar cadenas sin contexto. |
| **Cobertura de mensajes** | Interfaces externalizadas y traducibles. | Confundir extracción con calidad. |
| **Errores de tiempo y moneda** | Impacto de conversiones y redondeo incorrectos. | Probar sólo en UTC y dólares. |

Ninguna señal debe convertirse en ranking individual. Combina tendencia cuantitativa,
muestreo de casos, feedback cualitativo y contexto de carga. Declara ventana,
denominador, fuente, exclusiones y quién puede actuar sobre el resultado. Si una
métrica mejora mientras el outcome o el riesgo empeoran, el sistema está optimizando
el indicador y no el trabajo.

## 🧩 Proyecto integrador del rol: Producto preparado para múltiples culturas

**Propósito:** hacer que una misma tarea funcione con locales scripts zonas y formatos distintos. El resultado esperado es **modelo de datos catálogos pseudo-localización RTL matrices temporales y reporte de defectos**.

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

1. ¿En qué contexto elegirías **Almacenar o formatear** y qué evidencia te haría cambiar?
2. ¿Cómo distinguirías síntoma, causa y daño en el escenario **Una reserva cambia de día para ciertos usuarios**?
3. ¿Qué clase asociada usarías para diseñar el mecanismo y cuál para verificarlo?
4. ¿Qué parte de **Producto preparado para múltiples culturas** no automatizarías todavía y por qué?
5. ¿Qué métrica podría mejorar mientras el sistema empeora y qué guardrail añadirías?
6. ¿Dónde termina la autoridad de este rol y cuándo debe escalar o pedir revisión?

Una respuesta fuerte usa un caso, reconoce incertidumbre y propone una comprobación.
Nombrar una herramienta sin explicar mecanismo, fallo y límite no demuestra la
competencia.

## 🔗 Fuentes primarias y oficiales

- [Internationalization techniques](https://www.w3.org/International/techniques/) — **W3C**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [The Unicode Standard 18.0](https://www.unicode.org/versions/Unicode18.0.0/) — **Unicode Consortium**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.
- [Web Content Accessibility Guidelines 2.2](https://www.w3.org/TR/WCAG22/) — **W3C**. Se usa como referencia primaria u oficial; la guía no sustituye la fuente.

Las fuentes orientan principios, vocabulario y prácticas; no convierten la guía en una
certificación ni sustituyen la documentación específica del sistema, la jurisdicción
o la tecnología utilizada.
<!-- role-depth:end -->

## 🧪 Evidencia de portafolio

- matriz de locales, formatos, zonas y fallback;
- pseudo-localización en CI;
- pruebas de cambio horario, Unicode compuesto y RTL;
- proceso versionado de extracción, traducción y entrega.

## 📈 Progresión

Frontend/Mobile/Localization Engineer → I18n Engineer → Globalization Architect.

## ⚠️ Mitos frecuentes

- “i18n es traducir strings.” Los supuestos viven también en datos y layout.
- “UTF-8 resuelve Unicode.” No resuelve segmentación, normalización ni visualización.
- “UTC evita zonas horarias.” Ayuda a almacenar instantes, no decisiones civiles.

## 🚀 Siguientes pasos

1. Audita supuestos de idioma, longitud, tiempo y número.
2. Activa pseudo-localización y RTL antes de traducir.
3. Reproduce un cambio de horario y documenta la semántica correcta.

---

[⬅️ Volver a las rutas](README.md) · [🏠 Inicio del programa](../README.md)
