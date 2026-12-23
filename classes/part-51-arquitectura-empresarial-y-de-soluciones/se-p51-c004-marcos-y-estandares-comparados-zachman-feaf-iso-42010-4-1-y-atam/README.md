# SE-P51-C004 — Marcos y estándares comparados: Zachman, FEAF, ISO 42010, 4+1 y ATAM

[← SE-P51-C003 — TOGAF: ADM, repositorio, bloques de arquitectura y contratos](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c003-togaf-adm-repositorio-bloques-de-arquitectura-y-contratos/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C004.html) · [SE-P51-C005 — C4 y UML: del contexto al despliegue →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c005-c4-y-uml-del-contexto-al-despliegue/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de mezclar cinco cosas distintas bajo la palabra «marco»: un **estándar** (una norma con requisitos), un **marco** o *framework* (una estructura para organizar el trabajo), un **método** (pasos para llegar a un resultado), una **notación** (un lenguaje para dibujar) y una **herramienta** (un programa). TOGAF es un marco con un método; ISO/IEC/IEEE 42010 es un estándar sobre cómo describir arquitecturas; el modelo 4+1 es una forma de organizar vistas; ATAM es un método de evaluación; Zachman es una clasificación; FEAF es un marco de un gobierno. Distinguirlos evita comprar una cosa creyendo que es otra.

**Por qué aparece aquí.** `SE-P51-C003` presentó TOGAF. Un arquitecto que solo conoce un marco lo aplica a todo. Esta clase compara cinco más con un criterio práctico: qué pregunta responde cada uno y qué deja sin responder. Prepara `SE-P51-C005` a `SE-P51-C007`, que tratan las notaciones con que se dibuja lo que estos marcos piden describir.

**Error conceptual que debe corregir.** Creer que hay que elegir «un marco» y que los demás compiten. Responden preguntas distintas y se combinan: 42010 dice cómo describir, 4+1 cómo organizar las vistas, ATAM cómo evaluar, TOGAF cómo desarrollar. La segunda corrección: que un estándar «certifica» la calidad. 42010 exige que la descripción tenga ciertos elementos; no dice que la arquitectura sea buena.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántas preocupaciones de seis partes interesadas quedan sin punto de vista y cuántas sin vista construida. Después ejecutas el análisis de cobertura y el árbol de utilidad.

**Evidencia de aprendizaje.** `cobertura-de-preocupaciones.md` con las partes interesadas de un sistema tuyo, sus preocupaciones, los puntos de vista que las enmarcan, las vistas construidas y el árbol de utilidad de ocho escenarios.

**Límite de la conclusión.** Las partes interesadas, preocupaciones, puntos de vista y escenarios son supuestos del autor sobre una institución ficticia. La comparación de marcos recoge lo que cada fuente dice de sí misma; no es una evaluación de su eficacia. No se evaluó ninguna organización que use estos marcos.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html) | Define partes interesadas, preocupaciones, puntos de vista, vistas y modelos de una descripción de arquitectura. | No prescribe procesos, métodos ni notaciones. |
| [Kruchten, «The 4+1 View Model of Architecture»](https://doi.org/10.1109/52.469759) | Propone cuatro vistas (lógica, de procesos, de desarrollo, física) unidas por escenarios. | No demuestra que cuatro vistas basten en todo sistema. |
| [SEI, The Architecture Tradeoff Analysis Method](https://www.sei.cmu.edu/library/the-architecture-tradeoff-analysis-method/) | Describe ATAM como método para evaluar una arquitectura frente a atributos de calidad mediante escenarios y árbol de utilidad. | No garantiza que una evaluación encuentre todos los riesgos. |
| [Zachman, «A framework for information systems architecture»](https://doi.org/10.1147/sj.263.0276) | Propone una clasificación de descripciones por perspectiva y por interrogante. | No es un método ni dice qué descripción producir primero. |
| [OMB, Federal Enterprise Architecture Framework v2](https://trumpwhitehouse.archives.gov/omb/management/egov) | Registra el marco de arquitectura empresarial del gobierno federal de EE. UU., con modelos de referencia. | Es un marco de un contexto institucional concreto; no se transfiere sin adaptación. |

## Antes de empezar

Recupera lo aprendido en `SE-P51-C003`: el ADM es un método dentro de un marco. La pregunta activa es: **si te piden «hacer la arquitectura con un marco», ¿qué preguntas tienes que hacer para saber si piden un método, una clasificación, una notación o una evaluación?**

## Prerrequisitos

- Haber completado `SE-P51-C001` a `SE-P51-C003`.
- Conocer la idea de atributo de calidad (rendimiento, disponibilidad, seguridad).
- Python 3.11 o posterior.

## Problema auténtico

En la municipalidad, la contraloría pide «una arquitectura documentada según un estándar»; la dirección de obras, «una vista de cómo se tramitan los permisos»; informática, «una evaluación de riesgos antes de modernizar». Tres peticiones, tres marcos posibles, y nadie sabe cuál usar para qué. El arquitecto externo propone aplicar «TOGAF» a todo y entrega un documento que no responde a la contraloría ni a informática.

Lo que faltaba era distinguir las preguntas. La contraloría quiere rendición de cuentas: qué partes interesadas hay, qué les preocupa y dónde está descrito (ISO 42010). Obras quiere una vista concreta de un proceso (4+1 o BPMN). Informática quiere saber qué riesgos hay en los atributos de calidad críticos (ATAM). Cada pregunta tiene su herramienta.

## Objetivos observables

Al terminar podrás:

1. clasificar una herramienta de trabajo como estándar, marco, método, notación o herramienta;
2. explicar qué pregunta responde cada uno de seis (Zachman, FEAF, TOGAF, ISO 42010, 4+1 y ATAM) y cuál deja sin responder;
3. calcular la cobertura de preocupaciones por puntos de vista y por vistas construidas, e identificar los vacíos;
4. construir un árbol de utilidad de escenarios de calidad y marcar los de riesgo alto;
5. proponer qué combinación de marcos usar para una petición concreta.

## Mapa conceptual

![Diagrama de flujo con 9 pasos. Recorrido: «Partes interesadas» y «FEAF: modelos de referencia»; luego «Preocupaciones» y «TOGAF: método»; luego «Puntos de vista - ISO 42010» y «Zachman: clasificación»; luego «Vistas construidas - por ejemplo 4+1»; luego «Escenarios de calidad - árbol de utilidad»; luego «Evaluación de riesgos - ATAM».](../../../site/assets/figures/mermaid-08888193fc.svg)

**Cómo leer el diagrama:** empieza en «Partes interesadas», «Zachman: clasificación» y «FEAF: modelos de referencia» y sigue las flechas hasta el final del recorrido.

## Temas y por qué importan

- **Cinco categorías.** Estándar, marco, método, notación y herramienta no son sinónimos.
- **ISO 42010.** Exige que toda descripción de arquitectura relacione partes interesadas, preocupaciones y puntos de vista.
- **4+1.** Cuatro vistas unidas por escenarios.
- **ATAM.** Evalúa riesgos y compromisos con escenarios de calidad priorizados.
- **Zachman.** Clasifica descripciones según perspectiva e interrogante; no ordena el trabajo.
- **FEAF.** Un marco gubernamental con modelos de referencia; útil como ejemplo de adaptación al sector público.

## Conceptos y decisiones

### 1. Estándar, marco, método, notación y herramienta

Un **estándar** (ISO/IEC/IEEE 42010) define requisitos que una descripción cumple o no. Un **marco** (Zachman, FEAF) organiza qué describir. Un **método** (ADM, ATAM) dice qué pasos seguir. Una **notación** (C4, BPMN, ArchiMate) es el lenguaje con que se dibuja. Una **herramienta** (Archi, Structurizr) es el programa. La pregunta que las separa: ¿exige, organiza, ordena pasos, expresa o ejecuta?

### 2. ISO/IEC/IEEE 42010: partes, preocupaciones, puntos de vista

Una descripción de arquitectura debe identificar las partes interesadas, sus preocupaciones, los puntos de vista que las enmarcan y las vistas que los materializan. Un **punto de vista** es una convención para construir vistas sobre ciertas preocupaciones; una **vista** es lo que resulta de aplicar el punto de vista al sistema concreto. La regla útil: toda preocupación debe estar enmarcada por al menos un punto de vista, y todo punto de vista debería tener una vista construida.

### 3. 4+1

Philippe Kruchten propuso cuatro vistas: **lógica** (el dominio y sus objetos), **de procesos** (la concurrencia y los flujos), **de desarrollo** (módulos y equipos) y **física** (despliegue), más los **escenarios** (+1) que las enlazan con casos de uso. Es un conjunto de puntos de vista en el sentido de 42010. No ordena el trabajo: indica qué mirar.

### 4. ATAM

El método de evaluación de compromisos de arquitectura reúne a las partes interesadas, elabora un **árbol de utilidad** (escenarios de calidad con importancia y dificultad) y revisa cómo la arquitectura responde a los más críticos, para encontrar riesgos, puntos de sensibilidad y compromisos. Es una evaluación, no un diseño.

### 5. Zachman

Clasifica descripciones en una matriz de perspectivas (planificador, dueño, diseñador, constructor...) por interrogantes (qué, cómo, dónde, quién, cuándo, por qué). Sirve para preguntar «¿qué celda de mi descripción está vacía?» y no dice cuál llenar primero.

### 6. FEAF

El marco de arquitectura empresarial del gobierno federal de EE. UU. organiza su práctica con modelos de referencia (de desempeño, negocio, aplicaciones, datos, infraestructura y seguridad). Es útil como ejemplo de cómo un gobierno adapta un marco; no es un estándar para una municipalidad chilena.

### 7. Combinar, no elegir

Una combinación posible para Valle Claro: 42010 para estructurar la descripción, 4+1 para los puntos de vista, TOGAF para el método de desarrollo, ATAM para evaluar los riesgos de los escenarios críticos y C4 o ArchiMate como notación. Zachman sirve como lista de verificación.

## Qué cubre la descripción

La primera medida cruza preocupaciones con puntos de vista.

![Mapa de calor de nueve preocupaciones por cinco puntos de vista, con 2 si el punto de vista la enmarca y su vista está construida, 1 si la enmarca sin vista y 0 si no la enmarca; rendición de cuentas, accesibilidad y acceso mínimo no tienen punto de vista.](../../../content/part-51/figures/se-p51-c004-cobertura.svg)

**Cómo leer la figura.** Cada fila es una preocupación de las seis partes interesadas del caso; cada columna, un punto de vista de 4+1. El valor 2 es el ideal (enmarcada y construida); 1, una vista pendiente; 0, un vacío. Los bordes marcan las preocupaciones sin ningún punto de vista. Mira las filas completas en 0: son preocupaciones que nadie ve. **Dónde deja de valer:** la cobertura depende de cómo se asignaron las preocupaciones a los puntos de vista, que es un juicio; una vista construida no garantiza que sea buena.

## Dónde mirar con ATAM

La segunda medida ordena escenarios por importancia y dificultad.

![Mapa de calor 3 por 3 con los ocho escenarios de calidad por importancia y dificultad: dos de importancia 3 y dificultad 3, dos de importancia 3 y dificultad 2, dos de importancia 2 y dificultad 2 y dos de importancia 2 y dificultad 1.](../../../content/part-51/figures/se-p51-c004-utilidad.svg)

**Cómo leer la figura.** Las filas son importancia; las columnas, dificultad; el número es cuántos escenarios caen en cada celda. Los bordes destacan el cuadrante de riesgo alto. Mira los dos de importancia 3 y dificultad 3: disponibilidad y recuperación. **Dónde deja de valer:** las importancias y dificultades las asigna quien evalúa; con otro grupo, los escenarios se moverían. El producto de ambas es una convención.

## Las cuatro vistas y el escenario

La tercera figura aplica 4+1 al sistema de permisos.

![Modelo 4+1: cuatro vistas (lógica, de procesos, de desarrollo y física) alrededor de los escenarios; en el ejemplo falta construir la vista de escenarios.](../../../content/part-51/figures/se-p51-c004-vistas.svg)

**Cómo leer la figura.** En el centro, dorado y discontinuo, los escenarios, porque su vista no está construida; alrededor, las cuatro vistas hechas. Mira cómo cada vista responde a una parte interesada distinta. **Dónde deja de valer:** 4+1 es un punto de partida, no una obligación; sistemas con un componente de datos o de seguridad dominante pueden necesitar vistas adicionales.

## Definiciones de trabajo

- **[Estándar](../../../glosario/entradas/e/estandar.md):** norma con requisitos que una descripción cumple o no.
- **[Marco](../../../glosario/entradas/m/marco.md):** estructura para organizar qué se describe.
- **[Método](../../../glosario/entradas/m/metodo.md):** secuencia de pasos para llegar a un resultado.
- **[Notación](../../../glosario/entradas/n/notacion.md):** lenguaje, gráfico o textual, para expresar un modelo.
- **[Parte interesada](../../../glosario/entradas/p/parte-interesada.md):** persona o grupo con interés en el sistema.
- **[Preocupación](../../../glosario/entradas/p/preocupacion.md):** interés de una parte interesada que la arquitectura debe atender.
- **[Punto de vista](../../../glosario/entradas/p/punto-de-vista.md):** convención para construir vistas sobre ciertas preocupaciones.
- **[Árbol de utilidad](../../../glosario/entradas/a/arbol-de-utilidad.md):** lista de escenarios de calidad con importancia y dificultad.

## Ejemplo mínimo

Dos partes interesadas y tres preocupaciones:

```text
Alcalde      -> K1 Rendición de cuentas, K2 Costo total
Ciudadanía   -> K3 Tiempo de tramitación
Puntos de vista: Lógico -> K3 ; Físico -> K2
```

K1 no tiene punto de vista: nadie describe cómo se rinde cuentas. K2 y K3 sí. Si el punto de vista físico no tiene una vista construida, K2 queda «enmarcada pero sin vista». Con dos listas y una comparación sale el informe.

## Ejemplo profesional

Resultado del análisis del caso:

```text
python scripts/experiments_part51_a.py 616
6 partes interesadas, 9 preocupaciones, 5 puntos de vista, 4 vistas hechas
Preocupaciones sin punto de vista: 3 [K1, K6, K9]
Preocupaciones sin vista construida: 4 [K1, K5, K6, K9]
Escenarios en el cuadrante de riesgo alto (producto ≥ 6): 4 de 8
```

Las tres preocupaciones sin punto de vista son rendición de cuentas (la del alcalde y la contraloría), accesibilidad (la de la ciudadanía) y acceso mínimo (la de seguridad): justo las que tienen componente ético o de control. Falta además la vista de escenarios, que es la única que cubre privacidad. De los ocho escenarios, cuatro están en riesgo alto, y dos de ellos (disponibilidad y recuperación) son los primeros que ATAM examinaría. La acción no es elegir otro marco: es añadir dos puntos de vista y construir una vista.

## Práctica guiada

1. Lista las partes interesadas de un sistema tuyo y sus preocupaciones.
2. Asigna cada preocupación a un punto de vista; si no cabe, créalo.
3. Antes de ejecutar, predice cuántas preocupaciones quedan sin punto de vista en el caso.
4. Ejecuta `python scripts/experiments_part51_a.py 616` y compara.
5. Escribe ocho escenarios de calidad con importancia y dificultad; marca el cuadrante de riesgo.
6. Entrega `cobertura-de-preocupaciones.md`.

## Ejercicios

1. Clasifica en estándar, marco, método, notación o herramienta: ISO 42010, TOGAF, C4, Archi, ATAM, Zachman.
2. ¿Por qué una vista sin punto de vista es un síntoma de un problema?
3. Escribe un escenario de calidad bien formado (fuente, estímulo, entorno, respuesta, medida) para la latencia.
4. Si un escenario tiene importancia 3 y dificultad 1, ¿lo evalúa ATAM primero? Justifica.
5. Explica por qué FEAF no se puede adoptar sin adaptación en una municipalidad.

## Reto verificable

Extiende el análisis para que reporte las partes interesadas cuya preocupación está cubierta solo por un punto de vista sin vista construida, y ordénalas por cantidad de preocupaciones afectadas. Pruébalo con el caso y con una variante donde todas las vistas estén hechas.

## Caso conductor

Valle Claro entregó a la contraloría una descripción con las seis partes interesadas, las nueve preocupaciones y los cinco puntos de vista, e informó explícitamente tres vacíos. Esa honestidad pesó más que una descripción completa en apariencia: la contraloría pidió un plan para cerrarlos en lugar de rechazar el documento.

## Preguntas frecuentes

### ¿Zachman es un método?

No: es una clasificación. Dice qué descripciones existen, no en qué orden hacerlas.

### ¿Hace falta cumplir 42010 para usar 4+1?

No. 4+1 es compatible con 42010 (sus vistas se pueden ver como puntos de vista), pero se puede usar sin declararlo.

### ¿ATAM es caro?

Reúne a varias personas durante días. Una versión corta con el árbol de utilidad y cinco escenarios puede hacerse en una tarde y aun así descubre riesgos.

### ¿Cuántas vistas necesito?

Las que cubran las preocupaciones declaradas; si una preocupación no tiene vista, falta una o sobra la preocupación.

## Fallo controlado y diagnóstico

**Fallo.** La evaluación de riesgos se hizo sobre escenarios que nadie pidió y dejó fuera el de recuperación.

**Diagnóstico paso a paso.** (1) Se revisa quién aportó los escenarios: solo el equipo técnico. (2) Se cruzan con las preocupaciones: la continuidad (K8) es de la jefa de informática. (3) Se comprueba que el escenario existía pero con importancia 1. (4) Se concluye que quien asignó la importancia no tenía el contexto.

**Corrección.** Las importancias se asignan con las partes interesadas, no solo con el equipo. La lección es que la evaluación es tan buena como la lista de escenarios y quién la ordena.

## Errores comunes y cómo corregirlos

- **Llamar marco a todo.** Corrige clasificando por la pregunta que responde.
- **Preocupación sin punto de vista.** Corrige creando el punto de vista o descartando la preocupación con justificación.
- **Evaluar solo con técnicos.** Corrige incluyendo a las partes que asignan importancia.
- **Copiar un marco de otro contexto.** Corrige adaptando y documentando qué se omite.
- **Producir las vistas y no relacionarlas.** Corrige con los escenarios como vínculo.

## Entorno y archivos clave

- `scripts/experiments_part51_a.py`: función `e616`; se ejecuta con `python scripts/experiments_part51_a.py 616`.
- `scripts/figures_part51_a.py`: las tres figuras de la clase.
- Solo biblioteca estándar de Python.

## Seguridad, ética y accesibilidad

Una preocupación sin punto de vista suele ser una de las que menos poder tiene en la organización: accesibilidad, privacidad, rendición de cuentas. Revisa quién queda sin voz en tu lista de partes interesadas. Las figuras escriben los valores en cada celda y no dependen solo del color.

## Puente hacia el trabajo con agentes

Un agente puede generar un «análisis ATAM» fluido a partir de un documento. Exige que cada escenario cite quién lo propuso, que las importancias vengan de las partes y no del agente, y que el agente no declare «sin riesgos» un cuadrante: eso lo decide quien evalúa. Revisa que no haya inventado partes interesadas.

## Transferencia

Aplica la tabla de cobertura a un sistema de tu organización. Lista las preocupaciones sin punto de vista y decide, para cada una, si crear el punto de vista o descartarla con una razón escrita.

## Evaluación y evidencia

| Criterio | Evidencia aceptable | Rechazo |
|---|---|---|
| Clasificación | Estándar, marco, método, notación y herramienta con su pregunta | «Todo es un framework» |
| Cobertura | Tabla de preocupaciones por punto de vista y vista | Lista de vistas sin relación |
| Escenarios | Fuente, estímulo, respuesta y medida | «Debe ser rápido» |
| Riesgo | Cuadrante con importancia y dificultad | Sin criterio |
| Combinación | Qué marco responde qué pregunta | «Usamos todos» |

## Fuentes

- ISO/IEC/IEEE. [42010:2022 Architecture description](https://www.iso.org/standard/74393.html).
- Kruchten, P. [«The 4+1 View Model of Architecture», IEEE Software 12(6), 1995](https://doi.org/10.1109/52.469759).
- Software Engineering Institute. [The Architecture Tradeoff Analysis Method](https://www.sei.cmu.edu/library/the-architecture-tradeoff-analysis-method/).
- Zachman, J. [«A framework for information systems architecture», IBM Systems Journal 26(3), 1987](https://doi.org/10.1147/sj.263.0276).
- OMB. [Federal Enterprise Architecture Framework, archivo de la Casa Blanca](https://trumpwhitehouse.archives.gov/omb/management/egov).

## Límites y siguiente paso

La asignación de preocupaciones a puntos de vista y los escenarios son supuestos del autor sobre una institución ficticia; la comparación recoge lo que cada fuente dice de sí misma y no mide su eficacia. No se evaluó ninguna organización. El siguiente paso, `SE-P51-C005`, pasa de los marcos a la notación: cómo dibujar contexto, contenedores y componentes con C4 y qué aporta UML.

## Glosario

| Término | Definición breve |
|---|---|
| Estándar | Norma con requisitos verificables |
| Marco | Estructura para organizar qué se describe |
| Punto de vista | Convención para construir vistas sobre preocupaciones |
| Árbol de utilidad | Escenarios de calidad con importancia y dificultad |
| ATAM | Método de evaluación de compromisos de arquitectura |

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Árbol de utilidad](../../../glosario/entradas/a/arbol-de-utilidad.md) · [Estándar](../../../glosario/entradas/e/estandar.md) · [Marco](../../../glosario/entradas/m/marco.md) · [Método](../../../glosario/entradas/m/metodo.md) · [Notación](../../../glosario/entradas/n/notacion.md) · [Parte interesada](../../../glosario/entradas/p/parte-interesada.md) · [Preocupación](../../../glosario/entradas/p/preocupacion.md) · [Punto de vista](../../../glosario/entradas/p/punto-de-vista.md).

---

[← SE-P51-C003 — TOGAF: ADM, repositorio, bloques de arquitectura y contratos](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c003-togaf-adm-repositorio-bloques-de-arquitectura-y-contratos/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C004.html) · [SE-P51-C005 — C4 y UML: del contexto al despliegue →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c005-c4-y-uml-del-contexto-al-despliegue/README.md)
