# Parte 51 — Arquitectura empresarial y de soluciones

<!-- visual-bloque:inicio -->
![Mapa del bloque 51: 12 clases con su tipo y sus horas.](../../site/assets/program/bloques/bloque-51.svg)
<!-- visual-bloque:fin -->

Las Partes [27](../part-27-arquitectura-de-software-y-dominio/README.md) y [28](../part-28-estilos-arquitectonicos/README.md) enseñaron a diseñar la arquitectura de un software y a elegir un estilo. Esta parte sube un nivel: qué capacidades necesita una institución, cómo se describen y se deciden sus sistemas, procesos y datos, y cómo se gobierna que lo construido siga lo decidido. La pregunta cambia de «¿cómo se estructura este sistema?» a «¿qué sistemas necesita la institución, en qué orden se cambian y quién responde por cada decisión?». Todo se mide sobre un único caso sintético: la **Municipalidad de Valle Claro** (ficticia), con 18 aplicaciones, 14 capacidades y un sistema de permisos legado.

## Pregunta rectora

> Para esta institución, ¿qué capacidades importan más y qué las sostiene hoy, quién decide cada cosa, qué cambia y en qué orden con la capacidad que existe, y qué evidencia comprobable permite a otra persona auditar la decisión?

## Antes del recorrido clase por clase

Esta parte no enseña una certificación ni defiende un marco. Enseña a distinguir marco, estándar, método, notación y herramienta, y a convertir cada decisión de arquitectura en algo que se puede medir, verificar y revisar. Cada clase aporta un verificador de unas pocas líneas: de una matriz de responsables, de una bitácora de método, de un modelo C4, de una tabla de decisión, de relaciones de ArchiMate, de una hoja de ruta y de un dossier.

![Diagrama de flujo con 12 pasos. Recorrido: «Especialidades»; luego «Capacidades»; luego «Método: ADM»; luego «Marcos y estándares»; luego «C4 y UML»; luego «BPMN y DMN»; luego «ArchiMate»; luego «AS-IS, TO-BE y transición»; luego «Decisión y ADR»; luego «Gobierno»; luego «Taller: evaluar»; luego «Proyecto: dossier». Retornos: «Proyecto: dossier» lleva a «Especialidades» (la evidencia reabre el mapa).](../../site/assets/figures/mermaid-00e303abc2.svg)

El diagrama se lee de izquierda a derecha y no es un orden obligatorio de adopción: es el orden en que se explican las herramientas. El retorno indica que lo que descubre el dossier reabre las capacidades o las decisiones.

## Resultados acumulativos

Podrás distinguir quince especialidades de arquitectura por la decisión que toman, validar una matriz de decisiones con exactamente un responsable final por decisión, priorizar capacidades por importancia y brecha, cruzarlas con las aplicaciones que las sostienen y detectar duplicidad, vacíos y dependencias de sistemas legados o planillas.

Podrás aplicar el ADM de TOGAF de forma iterativa y verificar una bitácora, distinguir estándar, marco, método, notación y herramienta, medir la cobertura de las preocupaciones de las partes interesadas por puntos de vista y vistas, ordenar escenarios de calidad y dibujar y verificar un modelo C4 con nueve reglas.

Podrás modelar un trámite en BPMN y medir con una simulación dónde se va el tiempo, escribir una regla como tabla de decisión sin huecos ni contradicciones, modelar en tres capas con ArchiMate, validar sus relaciones con un subconjunto didáctico, calcular el impacto de una falla y comparar qué hechos retiene cada notación.

Podrás clasificar brechas, calcular la ruta crítica y planificar con capacidad limitada, decidir entre alternativas con una matriz ponderada, sensibilidad, criterio excluyente y un ADR de trece campos, gobernar excepciones y conformidad, comparar construir, comprar y reutilizar con costo total y de salida, evaluar una institución con una regla de gravedad declarada y entregar un dossier cuya trazabilidad comprueba un programa.

## Prerrequisitos enlazados

- [Parte 27 — Arquitectura de software y dominio](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-27-arquitectura-de-software-y-dominio/): decisiones de arquitectura y ADR.
- [Parte 28 — Estilos arquitectónicos](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-28-estilos-arquitectonicos/): el monolito modular y los microservicios que `SE-P51-C009` compara.
- [Parte 36 — Calidad, rendimiento y resiliencia](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-36-calidad-rendimiento-y-resiliencia/): atributos de calidad medibles y percentiles.
- [Parte 38 — Seguridad, privacidad y cumplimiento](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/): clasificación de la información que describe una arquitectura.
- Python 3.11+ y terminal; los experimentos usan solo la biblioteca estándar, con semilla 51, y no escriben fuera de la salida estándar.

## Bloques y progresión

1. **Ver la institución:** `SE-P51-C001` y `SE-P51-C002` reparten decisiones entre especialidades y priorizan capacidades.
2. **Métodos, marcos y notaciones:** `SE-P51-C003` a `SE-P51-C007` presentan el ADM, comparan marcos y enseñan C4, UML, BPMN, DMN y ArchiMate con un verificador cada una.
3. **Decidir y gobernar:** `SE-P51-C008` a `SE-P51-C010` convierten brechas en una hoja de ruta, deciden con una matriz y un ADR, y gobiernan excepciones y costos.
4. **Ensayar y entregar:** `SE-P51-C011` y `SE-P51-C012` evalúan una institución y entregan un dossier trazable.

## Evidencia medida y límites

Las figuras y los ejemplos de esta parte usan experimentos ejecutados con CPython 3.12 en Windows 11, sin dependencias externas; los recuentos y las simulaciones con semilla fija 51 se repiten idénticos en las mismas versiones. Los experimentos son: una matriz de 16 decisiones por 15 especialidades (`SE-P51-C001`); la priorización de 14 capacidades cruzadas con 18 aplicaciones (`SE-P51-C002`); un verificador de bitácoras del ADM y una tabla de bloques (`SE-P51-C003`); la cobertura de nueve preocupaciones y un árbol de utilidad de ocho escenarios (`SE-P51-C004`); nueve reglas sobre un modelo C4 defectuoso y uno corregido (`SE-P51-C005`); una simulación de 20.000 expedientes y el análisis de una tabla de decisión con 240 combinaciones (`SE-P51-C006`); un validador de relaciones de ArchiMate sobre 17 elementos y 22 relaciones, un análisis de impacto y la clasificación de 16 hechos por notación (`SE-P51-C007`); un planificador de diez paquetes con cuatro escenarios de capacidad (`SE-P51-C008`); una matriz de cinco criterios con sensibilidad y 10.000 sorteos (`SE-P51-C009`); diez excepciones, ocho aplicaciones frente a seis estándares y tres opciones de costo a tres horizontes (`SE-P51-C010`); once hallazgos con una regla de gravedad (`SE-P51-C011`) y un verificador de seis reglas de trazabilidad (`SE-P51-C012`).

Los parámetros (las capacidades y sus importancias, las aplicaciones, las decisiones y las letras, los tiempos y probabilidades del trámite, los pesos y puntajes de la matriz, los esfuerzos y los costos) son supuestos del autor sobre una institución ficticia y se declaran en cada clase; no son mediciones.

Lo que **no se hizo**: no se midió ninguna organización real ni su costo o esfuerzo; no se evaluó ninguna herramienta de modelado, de gobierno ni de gestión de proyectos; no se certificó nada; el validador de ArchiMate es un subconjunto didáctico y no la tabla normativa; el verificador del ADM no es una prueba de conformidad con TOGAF; las nueve reglas de C4 no son parte oficial del modelo. La parte no recomienda una arquitectura para ninguna institución.

## Guía razonada clase por clase

Cada clase explica qué instrumento construye, qué experimento lo respalda, qué no demuestra y qué evidencia permitiría abandonar la conclusión.

### Bloque 1 — Ver la institución

#### SE-P51-C001 — Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades

La clase fija el caso conductor y mide la frontera entre quince especialidades con una matriz de 16 decisiones que un programa valida: una sola responsable final por decisión y al menos un ejecutor; muestra que seguridad y nube comparten más decisiones y que 41 de 105 pares no coinciden nunca.

Entrega el mapa de decisiones de una organización con responsable final, ejecutor y pares que coinciden. `SE-P51-C002` define las capacidades que esa matriz asigna a la arquitectura empresarial.

#### SE-P51-C002 — Estrategia, capacidades y cadena de valor

Calcula la prioridad como importancia por brecha de madurez para 14 capacidades, muestra que cinco concentran el 65,7 % de los 70 puntos y cruza con 18 aplicaciones para encontrar duplicidad, aplicaciones sin capacidad y capacidades importantes apoyadas en legado o planilla.

Entrega el mapa de capacidades con prioridad y aplicaciones que las sostienen. `SE-P51-C003` usa esa priorización como entrada del método de TOGAF.


### Bloque 2 — Métodos, marcos y notaciones

#### SE-P51-C003 — TOGAF: ADM, repositorio, bloques de arquitectura y contratos

Distingue el ADM como ciclo iterativo con requisitos en el centro, verifica tres bitácoras (una limpia con 12 pasos y dos con 3 y 5 hallazgos) y empareja bloques de arquitectura con soluciones para encontrar necesidades sin solución.

Entrega un ADM adaptado con bitácora y tabla de bloques. `SE-P51-C004` compara TOGAF con otros marcos.

#### SE-P51-C004 — Marcos y estándares comparados: Zachman, FEAF, ISO 42010, 4+1 y ATAM

Separa estándar, marco, método, notación y herramienta; mide qué preocupaciones de seis partes interesadas no tienen punto de vista (3 de 9) ni vista construida (4) y ordena ocho escenarios de calidad por importancia y dificultad.

Entrega la cobertura de preocupaciones y el árbol de utilidad. `SE-P51-C005` pasa a las notaciones.

#### SE-P51-C005 — C4 y UML: del contexto al despliegue

Presenta los cuatro niveles de C4, distingue contenedor de C4 de contenedor de Docker y comprueba nueve reglas sobre un modelo defectuoso (9 hallazgos) y uno corregido (0).

Entrega el modelo C4 con relaciones descritas y verificado. `SE-P51-C006` describe procesos y decisiones.

#### SE-P51-C006 — BPMN y DMN: procesos y decisiones ejecutables

Modela un trámite con dos ciclos y un temporizador, simula 20.000 expedientes (mediana 16,4 días, p90 30,9, p99 49,7; 45,9 % del tiempo en revisión técnica) y analiza una tabla de decisión con 60 huecos y 50 contradicciones que queda en 0 y 0 tras corregirla.

Entrega el proceso, los tiempos y la tabla de decisión verificada. `SE-P51-C007` junta las notaciones.

#### SE-P51-C007 — ArchiMate y la comparación de notaciones

Modela el permiso en tres capas, valida relaciones con un subconjunto didáctico (4 inválidas de 22), calcula el impacto de tres fallas y cuenta qué hechos expresa cada notación (ArchiMate 9, UML 8, C4 6, BPMN 5 de 16).

Entrega el modelo, el impacto y la tabla de hechos por notación. `SE-P51-C008` usa el modelo para calcular brechas.


### Bloque 3 — Decidir y gobernar

#### SE-P51-C008 — AS-IS, TO-BE, brechas y arquitecturas de transición

Clasifica brechas, calcula la ruta crítica (44 persona-mes de 108) y planifica con capacidad limitada: seis trimestres con 20 persona-mes y tres frentes, y por qué más capacidad no acorta nada si el paralelismo manda.

Entrega la hoja de ruta con arquitecturas de transición operables. `SE-P51-C009` resuelve una decisión de esa hoja de ruta.

#### SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR

Elige entre monolito modular y microservicios con pesos 25/20/25/20/10 (3,50 contra 3,00), mide a partir de qué peso cambia el resultado (32 % del escalado), simula incertidumbre (18,8 % de victorias de servicios) y aplica un criterio excluyente; cierra con un ADR de trece campos.

Entrega una decisión propia con matriz, sensibilidad y ADR. `SE-P51-C010` lleva la decisión al gobierno.

#### SE-P51-C010 — Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar

Mide cuatro de diez excepciones vencidas, una conformidad global de 47,9 % y compara construir, comprar y reutilizar a tres, cinco y ocho años con costo de salida y alza de precio.

Entrega el registro de excepciones, la conformidad y la comparación con salida. `SE-P51-C011` junta todo en un taller.


### Bloque 4 — Ensayar y entregar

#### SE-P51-C011 — Taller: evaluar una institución de punta a punta

Cruza inventario, vistas, decisiones y estándares en 11 hallazgos con una regla de gravedad declarada, y exige separar lo medido, lo supuesto y lo no evaluado.

Entrega el informe de evaluación con su regla y sus límites. `SE-P51-C012` exige trazabilidad verificable.

#### SE-P51-C012 — Proyecto: dossier de arquitectura empresarial trazable

Conecta capacidades, requisitos, ADR, brechas, paquetes y riesgos con seis reglas verificables: un dossier defectuoso con seis violaciones y uno corregido sin ninguna.

Entrega el dossier con la salida del verificador sobre ambas versiones. Cierra la parte; la arquitectura de información y la producción estadística se planifican como parte aparte (ADR-008).

## Resumen operativo del recorrido

| Clase | Núcleo profesional | Aporte acumulativo |
|---|---|---|
| [SE-P51-C001](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/) | Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades | Entrega el mapa de decisiones de una organización con responsable final, ejecutor y pares que coinciden. |
| [SE-P51-C002](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c002-estrategia-capacidades-y-cadena-de-valor/) | Estrategia, capacidades y cadena de valor | Entrega el mapa de capacidades con prioridad y aplicaciones que las sostienen. |
| [SE-P51-C003](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c003-togaf-adm-repositorio-bloques-de-arquitectura-y-contratos/) | TOGAF: ADM, repositorio, bloques de arquitectura y contratos | Entrega un ADM adaptado con bitácora y tabla de bloques. |
| [SE-P51-C004](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c004-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/) | Marcos y estándares comparados: Zachman, FEAF, ISO 42010, 4+1 y ATAM | Entrega la cobertura de preocupaciones y el árbol de utilidad. |
| [SE-P51-C005](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c005-c4-y-uml-del-contexto-al-despliegue/) | C4 y UML: del contexto al despliegue | Entrega el modelo C4 con relaciones descritas y verificado. |
| [SE-P51-C006](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c006-bpmn-y-dmn-procesos-y-decisiones-ejecutables/) | BPMN y DMN: procesos y decisiones ejecutables | Entrega el proceso, los tiempos y la tabla de decisión verificada. |
| [SE-P51-C007](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c007-archimate-y-la-comparacion-de-notaciones/) | ArchiMate y la comparación de notaciones | Entrega el modelo, el impacto y la tabla de hechos por notación. |
| [SE-P51-C008](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/) | AS-IS, TO-BE, brechas y arquitecturas de transición | Entrega la hoja de ruta con arquitecturas de transición operables. |
| [SE-P51-C009](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/) | Decisión arquitectónica: matriz ponderada, sensibilidad y ADR | Entrega una decisión propia con matriz, sensibilidad y ADR. |
| [SE-P51-C010](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/) | Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar | Entrega el registro de excepciones, la conformidad y la comparación con salida. |
| [SE-P51-C011](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c011-taller-evaluar-una-institucion-de-punta-a-punta/) | Taller: evaluar una institución de punta a punta | Entrega el informe de evaluación con su regla y sus límites. |
| [SE-P51-C012](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c012-proyecto-dossier-de-arquitectura-empresarial-trazable/) | Proyecto: dossier de arquitectura empresarial trazable | Entrega el dossier con la salida del verificador sobre ambas versiones. |

## Fuentes

- [The Open Group, The TOGAF Standard, 10.ª edición](https://pubs.opengroup.org/togaf-standard/) y [ArchiMate 3.2](https://pubs.opengroup.org/architecture/archimate3-doc/).
- [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html), [Kruchten, «The 4+1 View Model of Architecture»](https://doi.org/10.1109/52.469759) y [SEI, The Architecture Tradeoff Analysis Method](https://www.sei.cmu.edu/library/the-architecture-tradeoff-analysis-method/).
- [Zachman, «A framework for information systems architecture»](https://doi.org/10.1147/sj.263.0276) y [OMB, Federal Enterprise Architecture Framework](https://trumpwhitehouse.archives.gov/omb/management/egov).
- [Simon Brown, The C4 model](https://c4model.com/), [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1/), [OMG, BPMN 2.0.2](https://www.omg.org/spec/BPMN/2.0.2/) y [OMG, DMN](https://www.omg.org/spec/DMN/).
- [Nygard, «Documenting Architecture Decisions»](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions), [adr.github.io](https://adr.github.io/), [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html) y [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering).

Las fuentes se vinculan también dentro de cada clase. Definen vocabulario y describen prácticas; que una práctica convenga a una institución se demuestra con el caso, la evidencia medida y la revisión de otra persona, no con la autoridad de la fuente.

## Criterios de aceptación de la parte

- cada clase conecta mecanismo, medida y límite en una conclusión revisable;
- cada medida puede reproducirse desde un checkout limpio con la misma semilla y sin dependencias externas;
- ninguna afirmación sobre una organización, un marco o una herramienta de terceros se apoya en una simulación o en datos ficticios;
- cada verificador se prueba con una variante defectuosa y una corregida;
- el material de cumplimiento y gobierno se declara provisional y no sustituye una revisión jurídica ni una certificación.

[Volver al índice de clases](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md)
