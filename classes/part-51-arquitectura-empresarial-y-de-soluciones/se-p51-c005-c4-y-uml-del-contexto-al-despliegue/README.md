# SE-P51-C005 — C4 y UML: del contexto al despliegue

[← SE-P51-C004 — Marcos y estándares comparados: Zachman, FEAF, ISO 42010, 4+1 y ATAM](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c004-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C005.html) · [SE-P51-C006 — BPMN y DMN: procesos y decisiones ejecutables →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c006-bpmn-y-dmn-procesos-y-decisiones-ejecutables/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que puedas dibujar una arquitectura de modo que otra persona la lea sin que se la expliques, y para que sepas qué aporta cada lenguaje. **C4** (contexto, contenedores, componentes y código) propone cuatro niveles de zoom con reglas simples; **UML** (*Unified Modeling Language*, lenguaje unificado de modelado) ofrece catorce tipos de diagramas, de los que en la práctica se usan pocos. Lo que sabrás hacer es elegir el nivel correcto para cada lector, evitar los errores que vuelven un diagrama engañoso y comprobar su consistencia con un programa.

**Por qué aparece aquí.** `SE-P51-C004` distinguió marco, método y notación; esta clase y las dos siguientes tratan las notaciones. C4 y UML son las más usadas para describir software; BPMN y DMN (`SE-P51-C006`) describen procesos y decisiones; ArchiMate (`SE-P51-C007`) describe la empresa. Un arquitecto que solo domina una notación dibuja todo con ella y distorsiona lo que no cabe.

**Error conceptual que debe corregir.** Creer que un «contenedor» de C4 es un contenedor de Docker. En C4 un contenedor es una unidad desplegable o ejecutable que guarda o procesa datos (una aplicación web, una API, una base de datos); un contenedor de Docker es una tecnología de empaquetado que puede o no implementar un contenedor C4. La segunda corrección: creer que un diagrama bonito es un diagrama correcto. Un modelo puede contener una flecha sin descripción, un elemento sin conexión o una persona que llama a un componente interno, y verse bien.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántas inconsistencias tiene un modelo que construí con errores sembrados. Después ejecutas un verificador de nueve reglas sobre el modelo defectuoso y sobre el corregido.

**Evidencia de aprendizaje.** `modelo-c4.md` con el contexto y los contenedores de un sistema tuyo, cada relación con descripción y protocolo, y la salida del verificador sobre el modelo.

**Límite de la conclusión.** Las nueve reglas son un conjunto didáctico del autor inspirado en las recomendaciones de C4, no una especificación oficial. El verificador comprueba consistencia interna, no que el modelo describa el sistema real. El sistema de permisos es ficticio.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [Simon Brown, The C4 model](https://c4model.com/) | Define los niveles de contexto, contenedores, componentes y código y los diagramas complementarios de panorama, dinámico y de despliegue. | No prescribe reglas de validación ni una herramienta. |
| [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1/) | Especifica los diagramas estructurales y de comportamiento de UML. | No dice cuáles usar en cada proyecto. |
| [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html) | Establece que una vista debe corresponder a un punto de vista y a preocupaciones identificadas. | No elige notación. |

## Antes de empezar

Recupera lo aprendido en `SE-P51-C004`: un punto de vista es una convención y una vista es su aplicación. La pregunta activa es: **si le muestras el diagrama de tu sistema a alguien que no lo conoce, ¿podría decir qué hace cada flecha y qué tecnología usa cada caja sin preguntarte?**

## Prerrequisitos

- Haber completado `SE-P51-C004`.
- Saber qué es una API, una base de datos y un protocolo (HTTP, SQL).
- Python 3.11 o posterior.

## Problema auténtico

El equipo de permisos de Valle Claro dibuja su sistema en una pizarra: un rectángulo grande llamado «Sistema de permisos» con diez flechas sin texto, tres cajas de colores que nadie sabe qué significan y un icono de ballena que unos llaman «el Docker» y otros «la base». Un auditor pregunta cómo llega el ciudadano a la base de datos y nadie puede contestar sin explicar la historia del sistema.

El diagrama no es incorrecto porque esté mal dibujado, sino porque mezcla niveles: contexto, contenedores y componentes en una sola imagen, con flechas que no dicen qué transportan. Con C4 el mismo contenido se separa en niveles; cada uno responde una pregunta distinta y cada flecha tiene descripción y protocolo.

## Objetivos observables

Al terminar podrás:

1. describir los cuatro niveles de C4 y la pregunta que responde cada uno;
2. distinguir un contenedor de C4 de un contenedor de Docker y de un componente;
3. dibujar el contexto y los contenedores de un sistema con relaciones descritas y con protocolo;
4. verificar con un programa nueve reglas de consistencia y corregir un modelo defectuoso;
5. nombrar qué diagramas de UML conviene usar en cada situación y cuáles omitir.

## Mapa conceptual

![Diagrama de flujo con 7 pasos. Recorrido: «1 Contexto: quién usa el sistema y con qué otros sistemas habla»; luego «2 Contenedores: unidades desplegables y sus tecnologías» y «UML»; luego «Despliegue: dónde corre cada contenedor», «Dinámico: un flujo concreto paso a paso» y «3 Componentes: partes internas de un contenedor»; luego «4 Código: clases y funciones, normalmente generado».](../../../site/assets/figures/mermaid-235eadaf62.svg)

**Cómo leer el diagrama:** empieza en «1 Contexto: quién usa el sistema y con qué otros sistemas habla» y «UML» y sigue las flechas hasta el final del recorrido.

## Temas y por qué importan

- **Zoom por niveles.** Cada nivel tiene un lector: el de contexto, cualquiera; el de contenedores, el equipo técnico; el de componentes, quien programa.
- **Todo elemento y toda relación se describen.** Una flecha sin texto no se puede revisar.
- **Contenedor C4.** No es un contenedor de Docker.
- **Verificación.** Un modelo se puede validar mecánicamente contra reglas simples.
- **UML.** Muchos diagramas; útiles pocos; el de secuencia y el de estados son los más prácticos.

## Conceptos y decisiones

### 1. Nivel 1: contexto

Muestra el sistema como una caja, las personas que lo usan y los otros sistemas con que se comunica. No muestra tecnología. Lo lee cualquiera: el alcalde, un auditor. En el caso hay dos personas (ciudadano y funcionario), un sistema (permisos) y dos sistemas externos (la pasarela de pagos y los servicios del SII y el Registro Civil).

### 2. Nivel 2: contenedores

Abre el sistema en unidades desplegables o ejecutables: aplicación web (React 18), API (Java 21 con Spring Boot), base de expedientes (PostgreSQL 16) y cola de eventos (RabbitMQ). Cada contenedor lleva su tecnología; cada flecha, qué hace y con qué protocolo (HTTPS, JSON, SQL con TLS, AMQP). Es el diagrama más útil para conversar con el equipo y con seguridad.

### 3. Nivel 3: componentes

Abre un contenedor en sus partes internas (controladores, servicios, repositorios). Se dibuja solo cuando alguien lo necesita: no por rutina. El caso modela un componente, el controlador de expedientes, para mostrar la regla de que una persona no llega a un componente sin pasar por su contenedor.

### 4. Nivel 4: código

Clases y funciones. Se genera desde el código con herramientas; dibujarlo a mano suele ser un desperdicio, porque queda obsoleto con el siguiente cambio.

### 5. Diagramas complementarios

El **panorama del sistema** muestra el contexto de varios sistemas; el **diagrama dinámico** cuenta un flujo concreto en pasos numerados; el de **despliegue** muestra dónde corre cada contenedor (servidores, nodos, regiones). Responden preguntas que los cuatro niveles no.

### 6. Las nueve reglas del verificador

R1: toda relación tiene descripción. R2: toda relación entre contenedores tiene protocolo o tecnología. R3: los extremos de toda relación existen. R4: una persona no llega a un componente, solo a contenedores. R5: todo contenedor declara su tecnología. R6: todo contenedor pertenece a un sistema que existe. R7 no existe: la numeración conserva el hueco de una regla descartada. R8: ningún elemento queda sin relación. R9: un contenedor cuyo nombre sugiere Docker se revisa, porque suele confundirse con la tecnología de empaquetado. Son reglas del autor; ninguna es parte oficial de C4.

### 7. UML: qué usar

De los diagramas estructurales (clases, componentes, despliegue, paquetes, objetos, estructura compuesta, perfiles) y de comportamiento (casos de uso, actividades, estados, secuencia, comunicación, tiempo, panorama de interacción), los más útiles son: **secuencia** para ver el orden de llamadas entre dos o tres participantes; **estados** para ciclos de vida (un expediente: ingresado, en revisión, aprobado, rechazado); **clases** para un dominio acotado. El resto se usa menos y su costo de mantenimiento es alto.

### 8. Cuándo no dibujar

Si el diagrama no cambia ninguna decisión ni ayuda a nadie a entender, es ruido. Un diagrama que nadie actualiza es peor que ninguno porque engaña.

## Cuatro niveles, un sistema

La primera figura resume cuántos elementos tiene cada nivel en el modelo corregido.

![Cuatro niveles concéntricos del modelo C4 para el sistema de permisos: contexto con 2 personas, 1 sistema y 2 externos; contenedores con 4; componentes con 1; código sin elementos modelados.](../../../content/part-51/figures/se-p51-c005-niveles.svg)

**Cómo leer la figura.** Cada banda es un nivel; a la derecha del nombre, lo que contiene en el modelo. La banda inferior lista los diagramas complementarios. Mira que el nivel 4 está vacío a propósito: se genera. **Dónde deja de valer:** los conteos son los del modelo ficticio; un sistema real tendría más contenedores y más relaciones.

## El diagrama de contenedores

La segunda figura es el diagrama de nivel 2 del modelo corregido.

![Diagrama de contenedores: el ciudadano y el funcionario usan la aplicación web por HTTPS; esta llama a la API por JSON sobre HTTPS; la API usa PostgreSQL por SQL con TLS, publica a RabbitMQ por AMQP y llama a la pasarela de pagos y a los servicios de identidad por HTTPS.](../../../content/part-51/figures/se-p51-c005-contenedores.svg)

**Cómo leer la figura.** Las cajas dentro del grupo son contenedores con su tecnología; las de fuera, sistemas externos; cada flecha lleva su protocolo. Mira que ninguna persona llega a la base de datos: pasa por la web y la API. **Dónde deja de valer:** un diagrama estático no muestra el orden de las llamadas ni los tiempos; para eso se usa un diagrama dinámico o de secuencia.

## Qué detecta el verificador

La tercera medida cuenta los hallazgos por regla en el modelo defectuoso y en el corregido.

![Barras agrupadas con los hallazgos del modelo defectuoso por regla: R8 con dos hallazgos y una cada una R1, R2, R3, R4, R5, R6 y R9; el corregido tiene cero.](../../../content/part-51/figures/se-p51-c005-reglas.svg)

**Cómo leer la figura.** Cada par de barras es una regla; la coral, el modelo defectuoso; la verde, el corregido. Mira que el corregido no tiene ninguna barra: pasa las nueve. **Dónde deja de valer:** un modelo sin hallazgos solo es consistente consigo mismo; puede ser consistente y estar equivocado sobre el sistema real. Los errores se sembraron a propósito.

## Definiciones de trabajo

- **[C4](../../../glosario/entradas/c/contenedor.md):** modelo de cuatro niveles (contexto, contenedores, componentes, código) para describir arquitectura de software.
- **[Contenedor (C4)](../../../glosario/entradas/c/contenedor.md):** unidad desplegable o ejecutable que guarda o procesa datos.
- **[Componente](../../../glosario/entradas/c/componente.md):** parte interna de un contenedor con una responsabilidad.
- **[Relación](../../../glosario/entradas/r/relacion.md):** flecha entre dos elementos con descripción y, entre contenedores, protocolo.
- **[UML](../../../glosario/entradas/u/uml.md):** lenguaje de modelado con diagramas estructurales y de comportamiento.
- **[Diagrama de secuencia](../../../glosario/entradas/d/diagrama-de-secuencia.md):** muestra el orden de mensajes entre participantes.
- **[Diagrama de estados](../../../glosario/entradas/d/diagrama-de-estados.md):** muestra los estados de un objeto y las transiciones.

## Ejemplo mínimo

Un modelo mínimo con una relación descrita y una defectuosa:

```text
Ciudadano --"Presenta solicitudes" [HTTPS]--> Aplicación web
Aplicación web ------------------------------> API de permisos      # sin descripción ni protocolo
```

El verificador reporta R1 (sin descripción) y R2 (sin protocolo) en la segunda línea. Con `"Llama a" [JSON/HTTPS]` ambas desaparecen.

## Ejemplo profesional

Ejecución del verificador sobre el modelo defectuoso y sobre el corregido:

```text
python scripts/experiments_part51_a.py 617
modelo defectuoso: 12 elementos, 10 relaciones, 9 hallazgos
modelo corregido: 10 elementos, 8 relaciones, 0 hallazgos
Elementos del modelo corregido por tipo: {'component': 1, 'container': 4, 'external': 2, 'person': 2, 'system': 1}
```

Los nueve hallazgos del modelo defectuoso son: base de datos sin tecnología (R5), cola de eventos fuera de un sistema (R6), un «contenedor Docker de nginx» (R9), relación web-API sin protocolo (R2), relación API-base sin descripción (R1), una persona que llega a un componente (R4), una relación con un extremo que no existe (R3) y dos elementos sin ninguna relación (R8, dos veces). El modelo corregido tiene 7 relaciones en el nivel de contenedores.

## Práctica guiada

1. Dibuja el contexto de un sistema tuyo con personas, sistemas externos y una frase por relación.
2. Abre el sistema en contenedores con tecnología.
3. Antes de ejecutar, predice cuántos hallazgos tendrá un modelo con un contenedor sin tecnología y una flecha sin texto.
4. Ejecuta `python scripts/experiments_part51_a.py 617` y compara con el modelo del caso.
5. Pasa tu modelo por el verificador (adaptando el formato) y corrige.
6. Entrega `modelo-c4.md`.

## Ejercicios

1. Explica a alguien no técnico la diferencia entre contenedor de C4 y contenedor de Docker.
2. Un diagrama tiene una flecha «usa» entre dos contenedores. ¿Qué le falta y qué pregunta de auditoría no puede responder?
3. Elige entre secuencia, estados y clases para: (a) el ciclo de vida de un expediente, (b) el orden de llamadas al pagar, (c) el modelo del dominio de permisos.
4. ¿Cuándo dibujar el nivel 3? Da una condición.
5. Propón una décima regla para el verificador y escribe cómo la probarías con un caso bueno y uno malo.

## Reto verificable

Añade una regla que detecte ciclos de dependencia síncrona entre contenedores (A llama a B, B llama a C, C llama a A) y pruébala con un modelo que los tiene y otro que no. Ambas pruebas deben ser automáticas.

## Caso conductor

Valle Claro presentó a la contraloría el diagrama de contenedores en una página, con la tecnología de cada caja y el protocolo de cada flecha. La contraloría pudo preguntar «¿por dónde pasan los datos personales?» y la respuesta estaba en el dibujo: web, API y base, todo por HTTPS y TLS. El diagrama sustituyó dos reuniones.

## Preguntas frecuentes

### ¿Un contenedor de C4 corre dentro de Docker?

Puede, pero no es lo mismo. El contenedor de C4 es una unidad lógica desplegable; el empaquetado es una decisión de despliegue.

### ¿Cuántos niveles debo dibujar?

Los que sirvan al lector. Contexto y contenedores casi siempre; componentes cuando alguien los necesita; código casi nunca a mano.

### ¿UML está obsoleto?

No, pero su uso se redujo a unos pocos diagramas. Se sigue usando para estados y secuencia.

### ¿Puedo usar C4 con ArchiMate?

Sí; responden preguntas distintas. C4 describe software; ArchiMate, la empresa.

## Fallo controlado y diagnóstico

**Fallo.** Un auditor encuentra que un diagrama muestra la base de datos conectada a internet y pide aclarar.

**Diagnóstico paso a paso.** (1) Se abre el diagrama: la base aparece con una flecha desde «Internet» sin descripción. (2) Se revisa el modelo fuente: la flecha representaba una réplica de lectura. (3) Se comprueba la configuración real: la base no está expuesta. (4) Se concluye que el diagrama engañaba por una flecha sin texto.

**Corrección.** Se añade la regla de que toda relación se describe (R1) y se ejecuta el verificador antes de publicar el diagrama. La lección es que una flecha ambigua puede costar una auditoría; el verificador es la forma más barata de evitarlo.

## Errores comunes y cómo corregirlos

- **Mezclar niveles en un dibujo.** Corrige separándolos.
- **Flechas sin texto.** Corrige con descripción y protocolo.
- **Confundir contenedor con Docker.** Corrige con la definición y un diagrama de despliegue aparte.
- **Dibujar el código a mano.** Corrige generándolo o no dibujándolo.
- **Diagramas que nadie actualiza.** Corrige guardándolos como texto en el repositorio y verificándolos en el pipeline.

## Entorno y archivos clave

- `scripts/experiments_part51_a.py`: funciones `c4_models`, `c4_check` y `e617`; se ejecuta con `python scripts/experiments_part51_a.py 617`.
- `scripts/figures_part51_a.py`: las tres figuras de la clase.
- Solo biblioteca estándar de Python.

## Seguridad, ética y accesibilidad

Un diagrama de contenedores con tecnologías y versiones es un mapa para un atacante: clasifica su distribución ([Parte 38](../../part-38-seguridad-privacidad-y-cumplimiento/README.md)). Cuida la accesibilidad: describe cada diagrama con texto alternativo y evita que el significado dependa solo del color; las figuras de esta clase escriben el protocolo en cada flecha.

## Puente hacia el trabajo con agentes

Un agente puede generar un diagrama C4 a partir de código con apariencia convincente y relaciones inventadas. Exige que cada relación cite el archivo o la configuración de que salió, que pase por el verificador y que declare lo que no pudo confirmar. Revisa que no haya confundido contenedores de Docker con contenedores de C4.

## Transferencia

Dibuja el nivel de contexto y el de contenedores de un sistema que operes. Pásalos por las nueve reglas. Anota cuántos hallazgos tenías antes de corregir y cuál fue el más grave.

## Evaluación y evidencia

| Criterio | Evidencia aceptable | Rechazo |
|---|---|---|
| Niveles | Contexto y contenedores separados | Un solo dibujo con todo |
| Relaciones | Descripción y protocolo en cada una | Flechas sin texto |
| Contenedores | Tecnología declarada | «Backend» |
| Verificación | Salida del programa sobre modelo bueno y malo | Revisión visual |
| UML | Diagrama elegido con justificación | «Todos los diagramas» |

## Fuentes

- Brown, S. [The C4 model for visualising software architecture](https://c4model.com/).
- Object Management Group. [Unified Modeling Language 2.5.1](https://www.omg.org/spec/UML/2.5.1/).
- ISO/IEC/IEEE. [42010:2022 Architecture description](https://www.iso.org/standard/74393.html).

## Límites y siguiente paso

Las nueve reglas son un conjunto didáctico del autor; el verificador comprueba consistencia interna y no que el modelo describa un sistema real. El sistema de permisos y sus contenedores son ficticios. No se evaluó ninguna herramienta de modelado. El siguiente paso, `SE-P51-C006`, describe procesos y decisiones con BPMN y DMN, y mide dónde se va el tiempo de un trámite.

## Glosario

| Término | Definición breve |
|---|---|
| C4 | Modelo de cuatro niveles: contexto, contenedores, componentes y código |
| Contenedor (C4) | Unidad desplegable o ejecutable que guarda o procesa datos |
| Componente | Parte interna de un contenedor |
| UML | Lenguaje unificado de modelado |
| Diagrama de secuencia | Orden de mensajes entre participantes |

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Componente](../../../glosario/entradas/c/componente.md) · [Contenedor](../../../glosario/entradas/c/contenedor.md) · [Diagrama de estados](../../../glosario/entradas/d/diagrama-de-estados.md) · [Diagrama de secuencia](../../../glosario/entradas/d/diagrama-de-secuencia.md) · [Relación](../../../glosario/entradas/r/relacion.md) · [UML](../../../glosario/entradas/u/uml.md).

---

[← SE-P51-C004 — Marcos y estándares comparados: Zachman, FEAF, ISO 42010, 4+1 y ATAM](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c004-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C005.html) · [SE-P51-C006 — BPMN y DMN: procesos y decisiones ejecutables →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c006-bpmn-y-dmn-procesos-y-decisiones-ejecutables/README.md)
