# SE-P51-C008 — AS-IS, TO-BE, brechas y arquitecturas de transición

[← SE-P51-C007 — ArchiMate y la comparación de notaciones](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c007-archimate-y-la-comparacion-de-notaciones/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C008.html) · [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que conviertas la diferencia entre lo que hay (**AS-IS**) y lo que se quiere (**TO-BE**) en un plan que se pueda ejecutar con los recursos que existen. Esa diferencia se llama **brecha**; el camino entre ambos estados pasa por **arquitecturas de transición**, estados intermedios estables que se pueden operar mientras se avanza. Lo que sabrás hacer es clasificar brechas (nuevo, cambia, retiro), ordenar paquetes de trabajo por dependencias, calcular cuánto dura un programa con capacidad limitada y explicar por qué más recursos no siempre lo acortan.

**Por qué aparece aquí.** `SE-P51-C001` a `SE-P51-C007` produjeron las piezas: capacidades priorizadas, un método, vistas y modelos. Falta el paso que une todo con el calendario. En el ADM de TOGAF esto ocupa las fases E y F (oportunidades y soluciones, y planificación de la migración). Prepara `SE-P51-C009`, donde una decisión concreta de la hoja de ruta (monolito modular o microservicios) se evalúa con una matriz.

**Error conceptual que debe corregir.** Creer que la hoja de ruta es una lista de proyectos ordenados por prioridad. Una hoja de ruta es un grafo de dependencias con un límite de capacidad: un proyecto de prioridad 10 que depende de otro de prioridad 4 no puede empezar antes. La segunda corrección: creer que duplicar el equipo divide el plazo a la mitad. El plazo lo limitan las dependencias y el paralelismo que la organización puede coordinar, no solo las personas.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuánto dura el programa con 20 persona-mes por trimestre y tres paquetes en paralelo, y cuánto bajaría con el doble. Después ejecutas el planificador con cuatro escenarios.

**Evidencia de aprendizaje.** `hoja-de-ruta.md` con los paquetes de trabajo de una organización tuya, su esfuerzo, sus dependencias, la ruta crítica, el calendario con capacidad limitada y las arquitecturas de transición que resultan.

**Límite de la conclusión.** Los diez paquetes, sus esfuerzos (108 persona-mes en total), dependencias y capacidades son supuestos del autor. El planificador es un algoritmo voraz simple (empieza primero los paquetes de mayor esfuerzo que estén listos), no una herramienta de gestión de proyectos ni una estimación fiable de ningún plazo real.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [The Open Group, TOGAF Standard, 10.ª edición](https://pubs.opengroup.org/togaf-standard/) | Describe el análisis de brechas, las arquitecturas de transición y la planificación de la migración como parte del ADM. | No fija un algoritmo de planificación ni plazos. |
| [The Open Group, ArchiMate 3.2](https://pubs.opengroup.org/architecture/archimate3-doc/) | Incluye elementos de implementación y migración (paquetes de trabajo, entregables, mesetas y brechas). | No calcula calendarios. |
| [IEEE Computer Society, SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) | Trata la gestión de proyectos de software, incluida la planificación y la estimación. | No ofrece una fórmula para este caso. |

## Antes de empezar

Recupera lo aprendido en `SE-P51-C002`: la prioridad ordena, las dependencias deciden. La pregunta activa es: **si tu equipo se duplicara mañana, ¿qué parte de tu hoja de ruta terminaría antes y qué parte no cambiaría?**

## Prerrequisitos

- Haber completado `SE-P51-C002`, `SE-P51-C003` y `SE-P51-C007`.
- Entender una dependencia entre tareas.
- Python 3.11 o posterior.

## Problema auténtico

La alcaldía pide un plan de modernización con fechas. Los diez proyectos de la visión TO-BE tienen dependencias: el módulo nuevo de permisos necesita la capa anticorrupción (una interfaz que aísla al sistema nuevo del legado) y la identidad única; el retiro del bus legado necesita que permisos, atención y emergencias ya no lo usen. Hay 20 persona-mes por trimestre y coordinación para tres frentes a la vez.

Un cronograma ingenuo, ordenado por prioridad, pone el módulo de permisos primero y descubre en el tercer mes que no puede empezar. Otro, que usa todo el equipo en todo, se atasca por coordinación. La arquitectura de transición responde la pregunta: ¿qué estado intermedio estable tenemos al final de cada trimestre y qué se puede operar si se detiene aquí?

## Objetivos observables

Al terminar podrás:

1. describir el estado AS-IS y TO-BE de una capacidad y clasificar la brecha como nueva, que cambia o de retiro;
2. construir un grafo de dependencias entre paquetes de trabajo y calcular su ruta crítica;
3. planificar con capacidad por trimestre y límite de paralelismo y reportar la duración;
4. explicar por qué más capacidad no acorta el plazo después de cierto punto;
5. definir las arquitecturas de transición resultantes y qué se puede operar en cada una.

## Mapa conceptual

![Diagrama de flujo con 10 pasos. Recorrido: «AS-IS: capacidades y aplicaciones hoy» y «TO-BE: visión objetivo»; luego «Brecha»; luego «Nuevo», «Cambia» y «Retiro»; luego «Paquetes de trabajo»; luego «Dependencias y esfuerzo»; luego «Calendario con capacidad»; luego «Arquitecturas de transición».](../../../site/assets/figures/mermaid-093711df78.svg)

**Cómo leer el diagrama:** empieza en «AS-IS: capacidades y aplicaciones hoy» y «TO-BE: visión objetivo» y sigue las flechas hasta el final del recorrido. Los rombos son decisiones: cada salida lleva escrito su criterio.

## Temas y por qué importan

- **AS-IS y TO-BE.** Dos fotografías; la diferencia es el trabajo.
- **Tipos de brecha.** Nuevo, cambia y retiro tienen riesgos distintos.
- **Dependencias.** Determinan el orden más que la prioridad.
- **Capacidad y paralelismo.** Dos límites distintos: personas y coordinación.
- **Transición.** Cada estado intermedio debe ser operable.
- **Ruta crítica.** El encadenamiento más largo fija un piso para el plazo.

## Conceptos y decisiones

### 1. AS-IS y TO-BE

El **AS-IS** describe lo que existe hoy; el **TO-BE**, lo que se quiere. Ambos se describen con las mismas vistas para poder compararlos: capacidades, aplicaciones, datos, tecnología. Un AS-IS con vistas distintas del TO-BE no se puede restar.

### 2. Brechas por tipo

Una brecha **nueva** es algo que no existe (identidad ciudadana única); una que **cambia** es algo que existe y se transforma (el sistema de emergencias se integra con el catastro); un **retiro** es algo que desaparece (el bus legado, las planillas de inspección). En el caso hay siete brechas nuevas, una que cambia y dos retiros. Los retiros suelen ser lo más riesgoso, porque lo que se retira tiene dependientes ocultos.

### 3. Paquetes de trabajo y dependencias

Cada brecha se cubre con uno o más **paquetes de trabajo** con esfuerzo en persona-mes y dependencias. Los diez del caso suman 108 persona-mes. La **ruta crítica** es el encadenamiento de mayor esfuerzo: catálogo de datos (6), capa anticorrupción (10), módulo nuevo de permisos (22) y retiro de planillas (6) suman 44. Con recursos ilimitados el programa no baja de esa cadena.

### 4. Calendario con capacidad

Con 20 persona-mes por trimestre y a lo más tres paquetes a la vez, el planificador voraz da seis trimestres: 14 persona-mes usados en el primero, 20 en los cuatro siguientes y 14 en el último. El primero sobra capacidad porque casi nada está listo; el último, porque solo quedan dos retiros.

### 5. Por qué más capacidad no ayuda

Cuatro escenarios: 14 persona-mes y dos frentes, ocho trimestres; 20 y tres frentes, seis; 30 y tres, seis; 60 y diez frentes, cuatro. Pasar de 20 a 30 no acorta nada porque lo limita el paralelismo, no el esfuerzo. Y con capacidad y frentes ilimitados el piso es de cuatro trimestres por las dependencias. Un equipo mayor mejora si además se reducen las dependencias.

### 6. Arquitecturas de transición

Cada trimestre en que termina algún paquete deja un estado estable. En el caso hay seis. La primera, tras el trimestre uno, tiene identidad única y catálogo de datos; la tercera añade la capa anticorrupción y el CRM integrado; la quinta, el módulo nuevo de permisos y la integración de emergencias; la sexta, los retiros. La regla: **si el programa se detiene en cualquier trimestre, lo construido debe poder operarse**. Un programa cuyo estado intermedio no es operable es una apuesta.

### 7. Riesgos de cada tipo de brecha

Lo **nuevo** tiene riesgo de adopción; lo que **cambia**, riesgo de regresión; el **retiro**, riesgo de dependencias ocultas. Por eso los retiros van al final y con una prueba que demuestra que nadie usa lo retirado antes de apagarlo.

### 8. Cuándo el plan se rompe

Cuando una estimación se desvía, las dependencias propagan el retraso. Un plan con holgura cero en la ruta crítica no tolera una desviación: se registra y se reserva un colchón.

## La hoja de ruta

La primera figura muestra los paquetes en el calendario.

![Diagrama de barras con diez paquetes de trabajo en seis trimestres con capacidad de 20 persona-mes y tres paquetes en paralelo: identidad y catálogo primero, permisos entre el segundo y el quinto trimestre y los retiros al final.](../../../content/part-51/figures/se-p51-c008-hoja-ruta.svg)

**Cómo leer la figura.** Cada fila es un paquete; el segmento muestra en qué trimestres está activo y su esfuerzo en persona-mes. Mira que los paquetes dorados (atención, gestor documental, datos abiertos) llenan la capacidad mientras el módulo de permisos espera su dependencia. **Dónde deja de valer:** el calendario sale de un algoritmo voraz con supuestos; un gestor real ajustaría por personas concretas, vacaciones y riesgos.

## Cuánto acorta más capacidad

La segunda medida varía la capacidad.

![Línea con la duración en trimestres según la capacidad: 8 con 14 persona-mes y dos paquetes en paralelo, 6 con 20 y con 30, y 4 con 60 y diez paquetes en paralelo.](../../../content/part-51/figures/se-p51-c008-capacidad.svg)

**Cómo leer la figura.** El eje horizontal es la capacidad y el vertical, los trimestres; cada punto es un escenario con su límite de paralelismo. Mira la meseta entre 20 y 30. **Dónde deja de valer:** los cuatro puntos mezclan capacidad y paralelismo; separarlos exigiría más escenarios. Es un ejemplo, no una ley.

## Cómo se usa la capacidad

La tercera medida muestra el uso por trimestre.

![Barras con los persona-mes consumidos en cada uno de los seis trimestres: 14, 20, 20, 20, 20 y 14, con la capacidad de 20 como referencia.](../../../content/part-51/figures/se-p51-c008-uso.svg)

**Cómo leer la figura.** Cada barra es un trimestre; la línea de referencia es la capacidad. Mira que el primero y el último quedan bajo la línea y los cuatro del medio llegan al tope. **Dónde deja de valer:** la capacidad ocupada al 100 % es la causa de que un retraso se propague; la figura no mide holgura.

## Definiciones de trabajo

- **[AS-IS](../../../glosario/entradas/a/as-is.md):** estado actual de la arquitectura.
- **[TO-BE](../../../glosario/entradas/t/to-be.md):** estado objetivo.
- **[Brecha](../../../glosario/entradas/b/brecha.md):** diferencia entre AS-IS y TO-BE.
- **[Paquete de trabajo](../../../glosario/entradas/p/paquete-de-trabajo.md):** unidad de trabajo con esfuerzo, dependencias y entregable.
- **[Ruta crítica](../../../glosario/entradas/r/ruta-critica.md):** secuencia de dependencias de mayor esfuerzo; fija el plazo mínimo.
- **[Arquitectura de transición](../../../glosario/entradas/a/arquitectura-de-transicion.md):** estado intermedio estable y operable entre AS-IS y TO-BE.
- **[Capa anticorrupción](../../../glosario/entradas/c/capa-anticorrupcion.md):** interfaz que aísla un sistema nuevo del modelo de uno legado.

## Ejemplo mínimo

Tres paquetes y 10 persona-mes por trimestre:

```text
A (6)  sin dependencias
B (10) depende de A
C (4)  depende de A
```

Trimestre 1: A (6) y 4 libres, que no sirven porque B y C esperan a A. Trimestre 2: B (10) llena la capacidad; C espera. Trimestre 3: C. Duración, tres trimestres, aunque el esfuerzo total (20) cabría en dos con capacidad 10. Con capacidad 20, dos trimestres: A en el primero, B y C en el segundo.

## Ejemplo profesional

Resultado del planificador:

```text
python scripts/experiments_part51_b.py 620
10 paquetes, 108 persona-mes en total
Ruta crítica con recursos ilimitados: 44 persona-mes de esfuerzo encadenado
Capacidad 60 persona-mes por trimestre y 10 paquetes en paralelo: 4 trimestres
Capacidad 30 persona-mes por trimestre y 3 paquetes en paralelo: 6 trimestres
Capacidad 20 persona-mes por trimestre y 3 paquetes en paralelo: 6 trimestres
Capacidad 14 persona-mes por trimestre y 2 paquetes en paralelo: 8 trimestres
Brechas por tipo: {'nuevo': 7, 'cambia': 1, 'retiro': 2}
```

La decisión que se toma: con 20 persona-mes, el programa son seis trimestres y no ganan nada los diez que se podrían pagar de más; lo que cambia el plazo es reducir dependencias (por ejemplo, adelantar la capa anticorrupción o dividir el módulo de permisos). La arquitectura de transición del tercer trimestre es la que se presenta como primer hito operable.

## Práctica guiada

1. Lista los paquetes de una modernización tuya con esfuerzo y dependencias.
2. Calcula la ruta crítica a mano.
3. Antes de ejecutar, predice la duración con tu capacidad y con el doble.
4. Adapta el planificador de `scripts/experiments_part51_b.py` a tus paquetes y ejecútalo.
5. Define la arquitectura de transición al final de cada trimestre y qué se puede operar.
6. Entrega `hoja-de-ruta.md`.

## Ejercicios

1. Clasifica en nuevo, cambia o retiro: reemplazar una planilla por una aplicación, integrar dos sistemas, apagar un servidor.
2. ¿Por qué el retiro del bus de integración va al final aunque tenga importancia alta?
3. Si un paquete de la ruta crítica se retrasa un trimestre, ¿cuánto se retrasa el programa? ¿Y uno fuera de ella?
4. Propón dos cambios que reduzcan el plazo sin sumar personas.
5. Describe qué debería poder operarse al final del trimestre tres del caso y qué prueba lo demostraría.

## Reto verificable

Añade al planificador la detección de ciclos de dependencia (A depende de B y B de A) y haz que falle con un mensaje claro. Pruébalo con un grafo cíclico y uno válido.

## Caso conductor

Valle Claro presentó a la alcaldía un programa de seis trimestres con tres estados intermedios operables (trimestres 1, 3 y 5) y una nota explícita: «el plazo depende de las dependencias, no solo del presupuesto». La alcaldía aprobó la primera etapa y condicionó la segunda a la medición del trimestre tres.

## Preguntas frecuentes

### ¿Qué diferencia hay entre meseta y arquitectura de transición?

En ArchiMate, una meseta es un estado estable; en TOGAF, una arquitectura de transición. Se usan casi como sinónimos.

### ¿Cuántas transiciones debe haber?

Las que correspondan a estados estables y útiles; en el caso, tres presentables de seis.

### ¿El planificador sirve para un proyecto real?

Para explorar escenarios sí; para comprometer fechas se usa una herramienta de gestión con personas reales y riesgos.

### ¿Por qué voraz?

Porque es simple de entender; no es óptimo en general.

## Fallo controlado y diagnóstico

**Fallo.** A mitad del programa se descubre que el módulo de permisos no puede entregarse porque la capa anticorrupción tiene retraso.

**Diagnóstico paso a paso.** (1) Se consulta el grafo: el módulo depende de la capa y de identidad. (2) La capa está atrasada un trimestre. (3) Se calcula el impacto: el módulo, el retiro de planillas y el retiro del bus se corren un trimestre. (4) Se comprueba que el plan original tenía la capa en la ruta crítica sin colchón.

**Corrección.** Se agrega un colchón a los paquetes de la ruta crítica y se publica el grafo con las dependencias. La lección es que un retraso en la ruta crítica es un retraso del programa; un plan que no la identifica se entera tarde.

## Errores comunes y cómo corregirlos

- **Ordenar solo por prioridad.** Corrige respetando dependencias.
- **Sumar personas sin reducir dependencias.** Corrige midiendo el efecto con escenarios.
- **Retirar sin comprobar usos.** Corrige con una prueba de no uso antes de apagar.
- **Estados intermedios no operables.** Corrige exigiendo que cada transición se pueda operar.
- **Plan sin colchón en la ruta crítica.** Corrige reservándolo.

## Entorno y archivos clave

- `scripts/experiments_part51_b.py`: funciones `schedule` y `e620`; se ejecuta con `python scripts/experiments_part51_b.py 620`.
- `scripts/figures_part51_b.py`: las tres figuras de la clase.
- Solo biblioteca estándar de Python.

## Seguridad, ética y accesibilidad

Un retiro mal hecho puede dejar sin servicio a personas que dependían de lo retirado, a veces sin que nadie lo sepa. Antes de apagar, comunica el cambio y mide el uso; considera que parte de la ciudadanía puede usar canales que no aparecen en el modelo. Los datos son sintéticos. Las figuras escriben valores y no dependen solo del color.

## Puente hacia el trabajo con agentes

Un agente puede producir una hoja de ruta con fechas atractivas. Exige que muestre el grafo de dependencias, la ruta crítica, los supuestos de capacidad y qué se puede operar en cada hito. Revisa que no ignore una dependencia para que el plan quepa.

## Transferencia

Escribe la hoja de ruta de un cambio que tu organización planea. Calcula la ruta crítica y la duración con tu capacidad real. Identifica el primer estado intermedio que podría presentarse como logro operable.

## Evaluación y evidencia

| Criterio | Evidencia aceptable | Rechazo |
|---|---|---|
| Brechas | Clasificadas en nuevo, cambia y retiro | Lista de proyectos |
| Dependencias | Grafo con esfuerzo | Orden por prioridad |
| Calendario | Capacidad y paralelismo declarados | «Seis meses» |
| Transiciones | Estado operable por hito | Hitos de actividad |
| Riesgo | Colchón en la ruta crítica | Sin holgura |

## Fuentes

- The Open Group. [The TOGAF Standard, 10th Edition](https://pubs.opengroup.org/togaf-standard/).
- The Open Group. [ArchiMate 3.2 Specification](https://pubs.opengroup.org/architecture/archimate3-doc/).
- IEEE Computer Society. [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering).

## Límites y siguiente paso

Los paquetes, esfuerzos, dependencias y capacidades son supuestos del autor; el planificador voraz no es óptimo ni predictivo. No se evaluó ninguna herramienta de gestión de proyectos. El siguiente paso, `SE-P51-C009`, toma una de las decisiones de la hoja de ruta, la estructura del módulo nuevo de permisos, y la resuelve con una matriz ponderada, un análisis de sensibilidad y un registro de decisión.

## Glosario

| Término | Definición breve |
|---|---|
| AS-IS | Estado actual de la arquitectura |
| TO-BE | Estado objetivo |
| Brecha | Diferencia entre AS-IS y TO-BE |
| Ruta crítica | Encadenamiento de dependencias de mayor esfuerzo |
| Arquitectura de transición | Estado intermedio estable y operable |

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Arquitectura de transición](../../../glosario/entradas/a/arquitectura-de-transicion.md) · [AS-IS](../../../glosario/entradas/a/as-is.md) · [Brecha](../../../glosario/entradas/b/brecha.md) · [Capa anticorrupción](../../../glosario/entradas/c/capa-anticorrupcion.md) · [Paquete de trabajo](../../../glosario/entradas/p/paquete-de-trabajo.md) · [Ruta crítica](../../../glosario/entradas/r/ruta-critica.md) · [TO-BE](../../../glosario/entradas/t/to-be.md).

---

[← SE-P51-C007 — ArchiMate y la comparación de notaciones](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c007-archimate-y-la-comparacion-de-notaciones/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C008.html) · [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md)
