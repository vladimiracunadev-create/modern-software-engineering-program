# SE-P51-C007 — ArchiMate y la comparación de notaciones

[← SE-P51-C006 — BPMN y DMN: procesos y decisiones ejecutables](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c006-bpmn-y-dmn-procesos-y-decisiones-ejecutables/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C007.html) · [SE-P51-C008 — AS-IS, TO-BE, brechas y arquitecturas de transición →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que describas una institución completa en un solo modelo y para que sepas, antes de dibujar, qué hechos puede expresar la notación elegida y cuáles no. **ArchiMate** (de The Open Group) modela la empresa en capas —negocio, aplicación y tecnología— y las relaciones entre ellas, con un conjunto cerrado de elementos y relaciones. Lo que sabrás hacer es construir un modelo pequeño, comprobar con un programa que sus relaciones son válidas, calcular el impacto de una falla y comparar qué hechos retiene cada una de cuatro notaciones (C4, UML, BPMN y ArchiMate).

**Por qué aparece aquí.** `SE-P51-C005` y `SE-P51-C006` trataron C4, UML, BPMN y DMN. ArchiMate es la notación que une negocio, aplicaciones y tecnología, y por eso es la más usada en arquitectura empresarial. La clase la cierra comparando las cuatro con una prueba concreta: dieciséis hechos del sistema de permisos y la pregunta de cuántos expresa cada notación como elemento propio. Prepara `SE-P51-C008`, donde el modelo AS-IS y el TO-BE se comparan para calcular brechas.

**Error conceptual que debe corregir.** Creer que una notación «más completa» sustituye a las demás. ArchiMate expresa más hechos que C4, pero ninguno de protocolo ni de estado de un objeto; C4 expresa tecnología por contenedor, que ArchiMate trata de forma más general; BPMN expresa el temporizador de 15 días, que ningún otro nombra. La segunda corrección: creer que cualquier relación entre dos elementos es válida. ArchiMate restringe qué relaciones caben entre qué tipos de elementos; una relación inválida es un error de modelado, no un estilo.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántos hechos de dieciséis expresa cada notación y cuántos solo una. Después ejecutas un validador de relaciones, un análisis de impacto y la comparación.

**Evidencia de aprendizaje.** `modelo-archimate.md` con los elementos y relaciones de un sistema tuyo en tres capas, la salida del validador, el impacto de la caída de dos elementos y una tabla de qué hechos expresa cada notación.

**Límite de la conclusión.** El validador implementa un **subconjunto didáctico** de relaciones válidas, definido por el autor para ilustrar la idea; **no reproduce el apéndice normativo de ArchiMate**, que es más amplio y matizado. La clasificación de los dieciséis hechos por notación es juicio del autor. El análisis de impacto cubre solo lo modelado.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [The Open Group, ArchiMate 3.2](https://pubs.opengroup.org/architecture/archimate3-doc/) | Define las capas de negocio, aplicación y tecnología, sus elementos y las relaciones (asignación, realización, servicio, acceso, disparo, flujo y otras) con reglas de qué relaciones son permitidas. | El subconjunto de la clase no es la tabla normativa. |
| [Simon Brown, The C4 model](https://c4model.com/) | C4 modela contenedores con tecnología y relaciones con protocolo. | No expresa capacidades ni requisitos. |
| [OMG, BPMN 2.0.2](https://www.omg.org/spec/BPMN/2.0.2/) y [UML 2.5.1](https://www.omg.org/spec/UML/2.5.1/) | BPMN modela temporizadores y compuertas; UML, estados y secuencias. | No dicen cuál usar en un proyecto. |

## Antes de empezar

Recupera lo aprendido en `SE-P51-C005` y `SE-P51-C006`: cada notación responde preguntas distintas. La pregunta activa es: **si tuvieras que explicar el sistema de permisos a un auditor, a un desarrollador y a la directora de obras con un solo diagrama, ¿cuál elegirías y qué pregunta de cada uno quedaría sin respuesta?**

## Prerrequisitos

- Haber completado `SE-P51-C005` y `SE-P51-C006`.
- Entender qué es una capa y una relación de dependencia.
- Python 3.11 o posterior.

## Problema auténtico

Tras `SE-P51-C006`, la municipalidad tiene tres artefactos: un diagrama de contenedores (C4), un proceso (BPMN) y una tabla de decisión (DMN). La dirección pregunta algo simple: «si se cae el servidor de aplicaciones, ¿qué servicios dejan de funcionar y qué capacidad se resiente?». Ninguno de los tres lo responde: el C4 no conoce procesos, el BPMN no conoce servidores, y la tabla no conoce nada de eso.

ArchiMate está hecho para esa pregunta: pone en un solo modelo el proceso, el servicio de negocio, la aplicación que lo realiza, los datos que accede, el servidor en que corre y la capacidad que sirve. El precio es renunciar al detalle de cada notación especializada.

## Objetivos observables

Al terminar podrás:

1. identificar las tres capas de ArchiMate y poner un elemento de un sistema real en cada una;
2. explicar al menos seis relaciones (asignación, realización, servicio, acceso, disparo y flujo) con ejemplos;
3. validar un modelo con un programa y reconocer relaciones inválidas entre tipos de elementos;
4. calcular el impacto de la caída de un elemento sobre procesos, servicios y capacidades;
5. comparar cuántos hechos expresa cada notación y justificar cuál usar para cada pregunta.

## Mapa conceptual

![Diagrama de flujo con 11 pasos. Recorrido: «Nodo»; luego «Software de sistema» y «Servicio de tecnología»; luego «Componente»; luego «Actor», «Servicio de aplicación» y «Objeto de datos»; luego «Proceso»; luego «Servicio de negocio», «Capacidad» y «Objeto de negocio».](../../../site/assets/figures/mermaid-79c346ef70.svg)

**Cómo leer el diagrama:** empieza en «Actor» y «Nodo» y sigue las flechas hasta el final del recorrido.

## Temas y por qué importan

- **Tres capas.** Negocio, aplicación y tecnología; cada una ofrece servicios a la de arriba.
- **Relaciones tipadas.** No toda relación cabe entre cualquier par de elementos.
- **Impacto.** Con un modelo conectado se puede seguir una falla hacia arriba.
- **Capacidades.** La capa de estrategia une el modelo con `SE-P51-C002`.
- **Comparación de notaciones.** Cada una conserva unos hechos y pierde otros.

## Conceptos y decisiones

### 1. Las tres capas

La capa de **negocio** contiene actores, procesos, servicios y objetos de negocio. La de **aplicación**, componentes, servicios de aplicación y objetos de datos. La de **tecnología**, nodos, software de sistema y servicios de tecnología. Cada capa ofrece servicios a la superior: la tecnología sirve a la aplicación, la aplicación al negocio. Con esa disciplina un modelo se lee de abajo hacia arriba.

### 2. Relaciones: qué significan

**Asignación:** un actor ejecuta un proceso. **Realización:** un componente realiza un servicio, o un proceso realiza una capacidad. **Servicio** (*serving*): una cosa ofrece un servicio a otra. **Acceso:** un proceso lee o escribe un objeto. **Disparo:** un proceso desencadena otro. **Flujo:** transfiere algo entre procesos o componentes. **Composición:** un todo contiene sus partes. **Asociación:** relación no especificada. La claridad está en elegir la relación y no en dibujar flechas.

### 3. El validador didáctico

El programa define, por relación, qué pares de tipos son válidos (por ejemplo, la realización admite «componente de aplicación realiza servicio de aplicación» y «proceso de negocio realiza servicio de negocio»; la asignación admite «actor asignado a proceso»). Es un **subconjunto didáctico**. En el modelo de 17 elementos y 22 relaciones, el validador encuentra cuatro relaciones inválidas, sembradas a propósito: un actor que «realiza» un componente, un objeto de negocio que «sirve» a un proceso, un servidor «asignado» a un proceso y un componente de aplicación que «dispara» a otro, relación que en el subconjunto solo admiten los procesos.

### 4. Análisis de impacto

Siguiendo las relaciones de servicio, realización, acceso, composición y disparo desde un elemento hacia arriba, se obtienen los elementos alcanzados. Si cae el servidor de aplicaciones, se alcanzan 9 elementos, entre ellos tres de negocio (emitir permiso, la capacidad de permisos de edificación y revisar expediente). Si cae el sistema de permisos, 6 elementos y las mismas tres piezas de negocio. Si cae el servicio de identidad, 2 elementos y ninguno de negocio: lo que no está modelado no aparece.

### 5. Cuatro notaciones, dieciséis hechos

Se clasificaron dieciséis hechos del sistema de permisos según la notación que los expresa como elemento propio. ArchiMate expresa 9, UML 8, C4 6 y BPMN 5. Cada notación tiene al menos un hecho que solo ella expresa (C4 dos, UML dos, BPMN uno, ArchiMate cuatro) y ningún hecho queda fuera de las cuatro. Ninguna basta sola.

### 6. Qué pierde cada notación

C4 no expresa capacidades ni requisitos. UML no expresa el temporizador ni los proyectos de reemplazo. BPMN no conoce la infraestructura. ArchiMate no expresa el protocolo con que se llaman dos sistemas ni los estados de un expediente. Elegir una notación es elegir qué pregunta se podrá responder.

### 7. Cuándo conviene ArchiMate

Cuando se necesita ver la institución de punta a punta, calcular impactos entre capas o relacionar proyectos con capacidades. Cuando solo importa el diseño de un sistema, C4 es más directo; cuando es un proceso, BPMN.

## Las tres capas en un modelo

La primera figura dibuja el permiso de edificación en tres capas.

![Tres capas de ArchiMate: en negocio el ciudadano y el funcionario asignados a los procesos, que realizan un servicio y una capacidad; en aplicación el sistema de permisos que realiza un servicio de expediente; en tecnología un servidor con SQL Server que sirve al sistema.](../../../content/part-51/figures/se-p51-c007-capas.svg)

**Cómo leer la figura.** Cada grupo es una capa; las flechas llevan el nombre de la relación. Los servicios (dorado) son el punto de unión entre capas. Mira cómo el servicio de expediente sirve a la revisión y el servicio de base de datos al sistema. **Dónde deja de valer:** es un subconjunto didáctico y no muestra todos los elementos de ArchiMate (motivación, estrategia, implementación); algunas flechas están simplificadas para caber.

## Qué alcanza una falla

La segunda medida calcula el impacto de tres fallas.

![Barras agrupadas con los elementos alcanzados y los procesos, servicios y capacidades alcanzados si cae el servidor de aplicaciones (9 y 3), el sistema de permisos (6 y 3) o el servicio de identidad (2 y 0).](../../../content/part-51/figures/se-p51-c007-impacto.svg)

**Cómo leer la figura.** Cada grupo es un elemento que cae; la barra azul cuenta todos los elementos alcanzados y la coral, solo los de negocio. Mira que servidor y sistema afectan a las mismas tres piezas de negocio y que identidad no toca ninguna. **Dónde deja de valer:** el análisis solo sigue lo modelado; el servicio de identidad parece inofensivo porque su relación con procesos no está dibujada, no porque lo sea.

## Qué expresa cada notación

La tercera figura cruza los dieciséis hechos con las cuatro notaciones.

![Mapa de calor de 16 hechos por cuatro notaciones: ArchiMate expresa 9, UML 8, C4 6 y BPMN 5; cada notación tiene al menos un hecho que solo ella expresa.](../../../content/part-51/figures/se-p51-c007-notaciones.svg)

**Cómo leer la figura.** Cada fila es un hecho del sistema; cada columna, una notación; el 1 indica que la expresa como elemento propio. Mira las filas con un solo 1: son los hechos que se pierden si se descarta esa notación. **Dónde deja de valer:** la clasificación es del autor; con otra herramienta o convención, un hecho podría expresarse con otro elemento. No mide cuál es mejor.

## Definiciones de trabajo

- **[ArchiMate](../../../glosario/entradas/a/archimate.md):** lenguaje de modelado de arquitectura empresarial de The Open Group.
- **[Capa](../../../glosario/entradas/c/capa.md):** conjunto de elementos del mismo tipo de abstracción (negocio, aplicación, tecnología).
- **[Servicio](../../../glosario/entradas/s/servicio.md):** comportamiento que un elemento ofrece a otro.
- **[Realización](../../../glosario/entradas/r/realizacion.md):** relación por la que un elemento concreta a otro más abstracto.
- **[Asignación](../../../glosario/entradas/a/asignacion.md):** relación por la que un actor o nodo ejecuta un comportamiento.
- **[Análisis de impacto](../../../glosario/entradas/a/analisis-de-impacto.md):** recorrido de relaciones para saber qué se ve afectado por un cambio o una falla.
- **[Elemento propio](../../../glosario/entradas/e/elemento-propio.md):** lo que una notación nombra y puede preguntarse, no lo que se escribe en una nota.

## Ejemplo mínimo

Cinco elementos y cuatro relaciones:

```text
Funcionario  --asignación-->  Revisar expediente
Sistema de permisos --realización--> Servicio de expediente
Servicio de expediente --servicio--> Revisar expediente
Servidor --servicio--> Sistema de permisos
```

Si cae el servidor, el recorrido llega a «Revisar expediente». Si se añade «Expediente --servicio--> Revisar expediente» el validador la rechaza: un objeto de negocio no sirve a un proceso.

## Ejemplo profesional

Resultado de ejecutar el experimento:

```text
python scripts/experiments_part51_b.py 619
17 elementos, 22 relaciones, 4 relaciones inválidas (subconjunto didáctico de reglas)
Si falla «Servidor de aplicaciones»: 9 elementos alcanzados; procesos, servicios y capacidades: ['Emitir permiso', 'Permisos de edificación', 'Revisar expediente']
Si falla «Sistema de permisos»: 6 elementos alcanzados; (mismas tres piezas de negocio)
Si falla «Servicio de identidad»: 2 elementos alcanzados; procesos, servicios y capacidades: []
```

La salida termina con una tabla que cuenta los hechos que expresa cada notación: ArchiMate 9, UML 8, C4 6 y BPMN 5 de 16.

La conclusión útil no es el conteo, sino la combinación: ArchiMate responde «qué se cae y qué capacidad se resiente» (lo que la dirección pidió); C4 responde «qué tecnología tiene cada contenedor» (lo que necesita el equipo); BPMN responde «qué pasa tras 15 días sin respuesta» (lo que necesita el jurídico). Una institución que pida un solo diagrama obtendrá una respuesta a una sola pregunta.

## Práctica guiada

1. Elige un sistema tuyo y modela diez elementos en las tres capas.
2. Antes de ejecutar, predice cuántas relaciones inválidas habrá en el modelo del caso.
3. Ejecuta `python scripts/experiments_part51_b.py 619` y compara.
4. Cambia una relación a un tipo inválido y confirma que el validador la reporta.
5. Calcula el impacto de la caída de dos elementos de tu modelo.
6. Clasifica diez hechos de tu sistema por notación y entrega `modelo-archimate.md`.

## Ejercicios

1. Explica la diferencia entre asignación y realización con un ejemplo cada una.
2. ¿Por qué un objeto de negocio no puede «servir» a un proceso? ¿Qué relación correcta existe?
3. El análisis de impacto no alcanza ningún proceso al caer identidad. Da tres explicaciones posibles y qué harías.
4. ¿Qué hecho de tu sistema ninguna de las cuatro notaciones expresa? Propón cómo registrarlo.
5. Elige notación para: (a) explicar a la contraloría qué procesos dependen de un servidor, (b) documentar el protocolo entre dos APIs, (c) registrar el ciclo de vida de un expediente.

## Reto verificable

Añade al validador una regla que detecte un elemento de negocio realizado directamente por un nodo de tecnología sin pasar por una aplicación, y pruébala con un caso que la active y otro que no.

## Caso conductor

La dirección de Valle Claro obtuvo su respuesta: caídas del servidor y del sistema afectan a emitir permiso, revisar expediente y la capacidad de permisos de edificación. Decidió que el servidor de aplicaciones tuviera respaldo antes que el servicio de identidad, que por el modelo no tocaba procesos. Dos semanas después, al revisar el modelo, descubrieron que la identidad sí afectaba al portal; la relación no estaba dibujada. Corrigieron el modelo y la decisión.

## Preguntas frecuentes

### ¿ArchiMate es obligatorio con TOGAF?

No. Es el lenguaje de modelado que The Open Group recomienda, pero TOGAF puede usarse con otras notaciones.

### ¿Necesito Archi o una herramienta?

Para aprender, basta una tabla. Para mantener modelos conectados, conviene una herramienta que valide relaciones y exporte el modelo a un formato versionable.

### ¿Es una notación gráfica o de texto?

Ambas: el estándar define elementos y relaciones; la forma gráfica es una convención y existe también un formato de intercambio.

### ¿El subconjunto de la clase sirve para producción?

No. Para producción se usa una herramienta que implemente la tabla normativa completa.

## Fallo controlado y diagnóstico

**Fallo.** El análisis de impacto dice que caer la identidad no afecta a ningún proceso, pero el portal deja de funcionar.

**Diagnóstico paso a paso.** (1) Se revisa el modelo: el servicio de identidad sirve al portal. (2) El portal no tiene relación con ningún proceso en el modelo. (3) En la realidad, el portal es la entrada de tramitar permiso. (4) Se concluye que falta una relación entre el portal y el proceso.

**Corrección.** Se agrega la relación y se añade una regla: todo componente de aplicación debe estar conectado a un proceso o a otro componente que lo esté. La lección es que un análisis de impacto es tan bueno como la completitud del modelo; un resultado vacío es una señal de revisar el modelo, no de tranquilizarse.

## Errores comunes y cómo corregirlos

- **Una sola notación para todo.** Corrige eligiendo por la pregunta.
- **Relaciones inválidas.** Corrige validando.
- **Modelo sin conexión entre capas.** Corrige exigiendo que los servicios unan las capas.
- **Confiar en un resultado vacío.** Corrige revisando la completitud.
- **Modelo sin versionar.** Corrige guardándolo como archivo de texto en el repositorio.

## Entorno y archivos clave

- `scripts/experiments_part51_b.py`: funciones `archimate_check`, `impact` y `e619`; se ejecuta con `python scripts/experiments_part51_b.py 619`.
- `scripts/figures_part51_b.py`: las tres figuras de la clase.
- Solo biblioteca estándar de Python.

## Seguridad, ética y accesibilidad

Un modelo empresarial conectado es un mapa de dependencias críticas; trátalo como información sensible ([Parte 38](../../part-38-seguridad-privacidad-y-cumplimiento/README.md)). El análisis de impacto decide qué se protege primero: si el modelo omite a un grupo de usuarios, queda sin protección. Las figuras escriben cada valor y no dependen solo del color.

## Puente hacia el trabajo con agentes

Un agente puede proponer un modelo ArchiMate a partir de documentos, con relaciones plausibles pero inventadas. Exige que cada elemento y relación cite su fuente, que se valide con una herramienta que conozca la tabla normativa y que se marque como supuesto lo no confirmado. Revisa que el agente no complete conexiones «por lógica».

## Transferencia

Modela un servicio crítico de tu organización en tres capas. Calcula qué se cae si falla el elemento tecnológico más compartido. Anota qué relación te costó dibujar y por qué.

## Evaluación y evidencia

| Criterio | Evidencia aceptable | Rechazo |
|---|---|---|
| Capas | Elementos en negocio, aplicación y tecnología | Cajas sin tipo |
| Relaciones | Tipadas y validadas | Flechas sin significado |
| Impacto | Cálculo con elementos alcanzados | «Afecta a todo» |
| Comparación | Hechos clasificados por notación | «ArchiMate lo cubre todo» |
| Límite | Declara subconjunto y supuestos | «Conforme al estándar» |

## Fuentes

- The Open Group. [ArchiMate 3.2 Specification](https://pubs.opengroup.org/architecture/archimate3-doc/).
- Brown, S. [The C4 model](https://c4model.com/).
- Object Management Group. [BPMN 2.0.2](https://www.omg.org/spec/BPMN/2.0.2/) y [UML 2.5.1](https://www.omg.org/spec/UML/2.5.1/).

## Límites y siguiente paso

El validador es un subconjunto didáctico del autor y no la tabla normativa de ArchiMate; la clasificación de los dieciséis hechos es un juicio; el modelo es ficticio. No se evaluó ninguna herramienta de modelado. El siguiente paso, `SE-P51-C008`, usa estos modelos para comparar el estado actual con el deseado, calcular brechas y ordenar una hoja de ruta con capacidad limitada.

## Glosario

| Término | Definición breve |
|---|---|
| ArchiMate | Lenguaje de modelado de arquitectura empresarial |
| Capa | Conjunto de elementos con el mismo nivel de abstracción |
| Realización | Un elemento concreta a otro más abstracto |
| Análisis de impacto | Recorrido de relaciones para ver qué afecta un cambio |
| Elemento propio | Lo que la notación nombra y se puede consultar |

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Análisis de impacto](../../../glosario/entradas/a/analisis-de-impacto.md) · [ArchiMate](../../../glosario/entradas/a/archimate.md) · [Asignación](../../../glosario/entradas/a/asignacion.md) · [Capa](../../../glosario/entradas/c/capa.md) · [Elemento propio](../../../glosario/entradas/e/elemento-propio.md) · [Realización](../../../glosario/entradas/r/realizacion.md) · [Servicio](../../../glosario/entradas/s/servicio.md).

---

[← SE-P51-C006 — BPMN y DMN: procesos y decisiones ejecutables](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c006-bpmn-y-dmn-procesos-y-decisiones-ejecutables/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C007.html) · [SE-P51-C008 — AS-IS, TO-BE, brechas y arquitecturas de transición →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md)
