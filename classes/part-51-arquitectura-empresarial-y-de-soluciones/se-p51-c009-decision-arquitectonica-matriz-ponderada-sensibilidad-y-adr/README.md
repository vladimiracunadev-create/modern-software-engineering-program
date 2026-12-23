# SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR

[← SE-P51-C008 — AS-IS, TO-BE, brechas y arquitecturas de transición](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C009.html) · [SE-P51-C010 — Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que puedas tomar una decisión de arquitectura de modo que otra persona pueda revisarla, repetirla y discutirla sin tener que confiar en tu autoridad. El instrumento es una **matriz de decisión ponderada**: criterios con pesos, opciones con puntajes y un total; se completa con un **análisis de sensibilidad** (cuánto tendría que cambiar un peso para que la decisión cambie), un **criterio excluyente** (una condición que descarta una opción sin importar su puntaje) y un **registro de decisión** (ADR, *Architecture Decision Record*) que guarda el contexto, las alternativas y las consecuencias. El ejemplo obligatorio de la clase es el más frecuente de la profesión: monolito modular o microservicios.

**Por qué aparece aquí.** `SE-P51-C008` dejó una decisión pendiente: cómo estructurar el módulo nuevo de permisos. Las Partes [27](../../part-27-arquitectura-de-software-y-dominio/README.md) y [28](../../part-28-estilos-arquitectonicos/README.md) enseñaron los estilos; esta clase enseña a elegir entre ellos con evidencia. Prepara `SE-P51-C010`, donde la decisión pasa por un comité de arquitectura y por la pregunta de construir, comprar o reutilizar.

**Error conceptual que debe corregir.** Creer que la matriz «calcula» la decisión. La matriz hace explícitos los criterios, los pesos y los puntajes, que son juicios; si los juicios son malos, el resultado es un juicio malo con decimales. Su valor es hacer visible lo que se discute y mostrar qué tan robusta es la conclusión. La segunda corrección: creer que los microservicios son «lo moderno» y el monolito «lo atrasado». Son compromisos distintos; en un equipo pequeño con operación limitada, un monolito modular suele dominar.

**Secuencia de aprendizaje.** Antes de ejecutar, predices qué opción gana con los pesos 25/20/25/20/10 y a partir de qué peso del escalado independiente ganarían los microservicios. Después ejecutas la matriz, el barrido de sensibilidad y 10.000 sorteos con incertidumbre.

**Evidencia de aprendizaje.** `decision-con-adr.md` con la matriz de una decisión tuya, el barrido de sensibilidad, el criterio excluyente y un ADR completo con sus trece campos.

**Límite de la conclusión.** Los pesos (25, 20, 25, 20, 10 por ciento), los puntajes (de 1 a 5) y la distribución de incertidumbre son supuestos del autor para un equipo pequeño; con otro equipo, otro contexto y otros pesos, la conclusión puede ser la contraria. La clase no recomienda un estilo para ninguna organización: muestra un método.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [SEI, The Architecture Tradeoff Analysis Method](https://www.sei.cmu.edu/library/the-architecture-tradeoff-analysis-method/) | Describe el análisis de compromisos entre atributos de calidad con escenarios priorizados, la base de ponderar criterios. | No fija pesos ni un método de puntuación. |
| [Nygard, «Documenting Architecture Decisions»](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) | Propone registrar las decisiones de arquitectura en documentos cortos con contexto, decisión y consecuencias. | No define los trece campos de la plantilla de la clase. |
| [adr.github.io, Architectural Decision Records](https://adr.github.io/) | Reúne plantillas y herramientas para registros de decisión de arquitectura. | No dice qué plantilla es mejor. |
| [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html) | Nombra los atributos de calidad (mantenibilidad, eficiencia de desempeño, fiabilidad) que sirven de criterios. | No ofrece pesos. |

## Antes de empezar

Recupera lo aprendido en `SE-P51-C008`: el módulo nuevo de permisos es un paquete de 22 persona-mes en la ruta crítica. La pregunta activa es: **si el equipo que lo va a operar tiene cuatro personas, ¿qué criterio de los que importan debería poder vetar una opción, sin importar cuánto puntaje sume?**

## Prerrequisitos

- Haber completado `SE-P51-C008` y conocer los estilos arquitectónicos de la [Parte 28](../../part-28-estilos-arquitectonicos/README.md).
- Saber qué es un atributo de calidad medible ([Parte 36](../../part-36-calidad-rendimiento-y-resiliencia/README.md)).
- Python 3.11 o posterior.

## Problema auténtico

El equipo de permisos de Valle Claro tiene cuatro personas, una persona de operaciones a media jornada y un presupuesto fijo. Una consultora sugiere microservicios «porque escalan». Otro asesor propone un monolito modular. Ambos tienen argumentos; la discusión dura tres semanas, se vuelve personal y termina con una votación en que gana quien habla más fuerte.

El problema no es técnico. Faltaba un procedimiento que hiciera explícitos los criterios (costo y mantenibilidad, escalado independiente, capacidad operacional, tiempo de entrega, evolución del dominio), les diera pesos acordados antes de mirar las opciones, puntuara cada opción y mostrara cuán sensible es el resultado. Y un registro que explicara, un año después, por qué se decidió así.

## Objetivos observables

Al terminar podrás:

1. definir criterios, pesos y escala y justificar cada peso antes de puntuar las opciones;
2. calcular el total ponderado de cada opción y la diferencia entre ellas;
3. hacer un análisis de sensibilidad: a partir de qué peso cambia la decisión y cuáles pesos no la cambian;
4. distinguir un criterio ponderado de un criterio excluyente y aplicar el segundo antes del primero;
5. escribir un ADR de trece campos que otra persona pueda auditar.

## Mapa conceptual

![Diagrama de flujo con 9 pasos. Recorrido: «Contexto y restricciones»; luego «Criterios excluyentes» y «Criterios ponderados y pesos»; luego «Opciones viables»; luego «Puntaje por opción 1-5»; luego «Total ponderado»; luego «Sensibilidad: pesos y puntajes inciertos»; luego «Decisión»; luego «ADR: contexto, alternativas, consecuencias, revisión».](../../../site/assets/figures/mermaid-b661516b04.svg)

**Cómo leer el diagrama:** empieza en «Contexto y restricciones» y sigue las flechas hasta el final del recorrido.

## Temas y por qué importan

- **Pesos antes que puntajes.** Fijarlos mirando las opciones sesga el resultado.
- **Escala y ancla.** Un 5 debe significar algo concreto.
- **Sensibilidad.** Lo que importa es qué tan lejos está la decisión de cambiar.
- **Criterios excluyentes.** Una puerta, no un peso.
- **ADR.** La decisión sin su contexto se vuelve un misterio.
- **Revisión.** Toda decisión tiene condiciones que la invalidarían.

## Conceptos y decisiones

### 1. Criterios y pesos

Cinco criterios para estructurar el módulo: **costo y mantenibilidad** (25 %), **escalado independiente** (20 %), **capacidad operacional** del equipo (25 %), **tiempo de entrega** (20 %) y **evolución del dominio** (10 %). Suman 100 %. Los pesos se acuerdan **antes** de puntuar: si se fijan después, se ajustan para que gane la opción favorita.

### 2. Puntajes con ancla

Cada opción recibe de 1 a 5 por criterio, con un ancla escrita («5 en capacidad operacional = lo opera una persona a media jornada con las herramientas actuales; 1 = exige un equipo dedicado»). En el caso, el monolito modular obtiene 4, 2, 4, 4 y 3; los microservicios, 2, 5, 2, 3 y 4. Los puntajes son juicios del autor.

### 3. Total ponderado

Cada puntaje se multiplica por el peso y se suma. Monolito modular: 1,00 + 0,40 + 1,00 + 0,80 + 0,30 = **3,50**. Microservicios: 0,50 + 1,00 + 0,50 + 0,60 + 0,40 = **3,00**. Diferencia: 0,50 a favor del monolito modular. La ventaja viene de dos criterios, costo y capacidad operacional, que juntos pesan la mitad.

### 4. Sensibilidad a un peso

Se barre el peso del escalado independiente de 0 a 100 %, repartiendo el resto proporcionalmente. Los microservicios pasan a ganar a partir de **32 %** (hoy 20 %); el criterio «evolución del dominio» los haría ganar a partir de **41 %** (hoy 10 %). Para los otros tres criterios (costo, operación y entrega), ningún peso entre 0 y 100 % cambia el resultado. Entonces la decisión es robusta: hace falta subir 12 puntos el peso del escalado para revertirla.

### 5. Sensibilidad a la incertidumbre

Los pesos y los puntajes son inciertos. En 10.000 sorteos con pesos aleatorios alrededor de los dados y cada puntaje variando en uno hacia arriba o abajo, los microservicios ganan en **18,8 %** de los casos y el monolito modular en el resto. La decisión es defendible, pero no inmune: casi una de cada cinco veces con otros juicios plausibles, ganan los servicios.

### 6. Criterio excluyente

Un criterio **excluyente** (*knockout*) es una condición que descarta una opción sin importar el total: «el equipo de operación tiene al menos tres personas». Los microservicios no la cumplen (la persona de operaciones es a media jornada), así que quedan descartados aunque sumaran 5,00 en todo lo demás. No es un peso muy alto: es una puerta.

### 7. El ADR de trece campos

Un registro completo lleva: (1) identificador, (2) título, (3) fecha, (4) estado (propuesto, aceptado, reemplazado), (5) contexto, (6) restricciones, (7) criterios y pesos, (8) alternativas consideradas, (9) decisión, (10) consecuencias positivas y negativas, (11) riesgos y mitigaciones, (12) condiciones de revisión (qué hecho haría reabrirla) y (13) responsables y aprobadores. Los trece campos son una plantilla de la clase, no un estándar.

### 8. Cuándo no usar una matriz

Cuando la decisión es reversible y barata (conviene probar), cuando hay una única opción viable, o cuando los criterios no se pueden acordar. En esos casos la matriz da una falsa objetividad.

## La matriz

La primera figura descompone el total de cada opción por criterio.

![Barras apiladas: el monolito modular suma 3,50 con costo 1,00, escalado 0,40, operación 1,00, entrega 0,80 y evolución 0,30; los microservicios suman 3,00 con 0,50, 1,00, 0,50, 0,60 y 0,40.](../../../content/part-51/figures/se-p51-c009-matriz.svg)

**Cómo leer la figura.** Cada barra es una opción; cada segmento, la contribución ponderada de un criterio. Mira dónde está la diferencia: costo y operación pesan más en la barra del monolito; el escalado y la evolución, en la de servicios. **Dónde deja de valer:** los puntajes son juicios; si se asignaron mirando el resultado, la figura solo ilustra un sesgo.

## Cuándo cambia la decisión

La segunda medida barre el peso del escalado independiente.

![Dos líneas con el puntaje de cada opción según el peso del escalado independiente: el monolito baja de 3,88 a 2,00 y los microservicios suben de 2,50 a 5,00; se cruzan cerca del 32 por ciento y el peso base es 20.](../../../content/part-51/figures/se-p51-c009-sensibilidad.svg)

**Cómo leer la figura.** El eje horizontal es el peso del escalado; las dos líneas son los totales. Las verticales marcan el peso base (20 %) y el cruce (32 %). Mira la distancia entre ambas: es el margen de la decisión. **Dónde deja de valer:** el barrido cambia un peso a la vez; si dos pesos cambian a la vez, el cruce puede estar más cerca.

## Con y sin criterio excluyente

La tercera medida compara el efecto de la incertidumbre con el de una puerta.

![Barras agrupadas con el porcentaje de 10.000 sorteos que gana cada opción: sin criterio excluyente el monolito gana 81,2 por ciento y los microservicios 18,8; con el criterio excluyente de al menos tres personas de operación gana el monolito en 100.](../../../content/part-51/figures/se-p51-c009-excluyente.svg)

**Cómo leer la figura.** Dos grupos: sin y con la puerta; las barras son el porcentaje de sorteos que gana cada opción. Mira que la puerta lleva la ventaja a 100 %, mientras la incertidumbre la deja en 81 %. **Dónde deja de valer:** el criterio excluyente es verdadero mientras el equipo no cambie; si se contratan tres personas de operación, la puerta se abre y la matriz vuelve a valer.

## Definiciones de trabajo

- **[Matriz de decisión ponderada](../../../glosario/entradas/m/matriz-de-decision-ponderada.md):** tabla de criterios con pesos y puntajes por opción.
- **[Peso](../../../glosario/entradas/p/peso.md):** importancia relativa de un criterio; suman 100 %.
- **[Criterio excluyente](../../../glosario/entradas/c/criterio-excluyente.md):** condición que descarta una opción sin importar el puntaje.
- **[Análisis de sensibilidad](../../../glosario/entradas/a/analisis-de-sensibilidad.md):** estudio de cuánto debe cambiar una entrada para que cambie el resultado.
- **[ADR](../../../glosario/entradas/a/adr.md):** registro de decisión de arquitectura.
- **[Monolito modular](../../../glosario/entradas/m/monolito-modular.md):** aplicación desplegada como una unidad con módulos de fronteras claras.
- **[Microservicios](../../../glosario/entradas/m/microservicio.md):** servicios pequeños desplegables de forma independiente.

## Ejemplo mínimo

Dos opciones, dos criterios con pesos 60/40:

```text
              Costo (60)  Escalado (40)  Total
Monolito          4            2          0,6*4 + 0,4*2 = 3,2
Microservicios    2            5          0,6*2 + 0,4*5 = 3,2
```

Empate. La matriz no decide: obliga a discutir el peso del escalado. Con 50/50 gana microservicios (3,5 contra 3,0); con 70/30, el monolito (3,4 contra 2,9). Cuando un empate depende del peso, esa es la conversación.

## Ejemplo profesional

Resultado del experimento:

```text
python scripts/experiments_part51_b.py 621
Monolito modular 3,50; Microservicios 3,00; diferencia 0,50
El peso de «Escalado independiente» a partir del cual ganan los servicios: 32 % (hoy 20 %)
   Evolución del dominio: cambia el resultado con peso 41 %
Con pesos aleatorios alrededor de los dados y puntajes ±1: servicios ganan en 18,8 % de 10000 sorteos
Criterio excluyente «Equipo de operación de al menos 3 personas»: cumplen ['Monolito modular']
```

El ADR resultante, resumido: **ADR-001, módulo de permisos como monolito modular**; estado aceptado; contexto: equipo de cuatro personas y operación a media jornada; criterios y pesos: los cinco de la clase; alternativas: monolito modular, microservicios, reescritura completa; decisión: monolito modular con módulos de fronteras explícitas; consecuencias: operación simple y entrega rápida, pero escalado conjunto; riesgos: acoplamiento entre módulos, mitigado con pruebas de arquitectura; **condición de revisión**: si la carga de un módulo supera cinco veces la del resto o si el equipo de operación llega a tres personas; responsables: arquitecto de software y jefa de informática.

## Práctica guiada

1. Elige una decisión tuya con dos o tres opciones.
2. Fija criterios y pesos **antes** de mirar las opciones; anótalos con fecha.
3. Asigna puntajes con ancla y calcula los totales.
4. Antes de ejecutar el barrido, predice a partir de qué peso cambia la decisión.
5. Ejecuta `python scripts/experiments_part51_b.py 621` sobre el caso y adapta el barrido a tus datos.
6. Escribe el ADR de trece campos y entrega `decision-con-adr.md`.

## Ejercicios

1. Explica por qué los pesos se fijan antes de puntuar.
2. En el barrido, el criterio «costo» nunca cambia el resultado. ¿Qué significa y qué te dice sobre la decisión?
3. Propón un criterio excluyente para elegir entre una base de datos gestionada y una propia, y justifica.
4. Los microservicios ganan en 18,8 % de los sorteos. Redacta una frase para el ADR que diga lo que eso implica.
5. Escribe tres condiciones de revisión para ADR-001.

## Reto verificable

Escribe una función que, dados criterios, pesos y puntajes, calcule los totales, el peso crítico de cada criterio (el valor que invierte la decisión, o «ninguno») y falle si los pesos no suman 100 %. Pruébala con el caso de la clase y con un empate.

## Caso conductor

Valle Claro aprobó ADR-001 con las dos condiciones de revisión. Un año después, la carga del módulo de pagos fue seis veces la del resto y el comité reabrió la decisión solo para ese módulo: extrajo un servicio, mantuvo el resto. La condición escrita evitó una discusión de principios.

## Preguntas frecuentes

### ¿Los microservicios son peores?

No: tienen otros compromisos. Con un equipo de operación grande y necesidades de escalado distintas por módulo, pueden dominar.

### ¿Quién fija los pesos?

Quien responde por la decisión, con las partes interesadas, antes de mirar las opciones.

### ¿Por qué escala de 1 a 5?

Es una convención sencilla. Importa más el ancla de cada valor que el rango.

### ¿Un ADR no es burocracia?

Lo es si se llena sin decidir. Un ADR corto con contexto, alternativas y condición de revisión ahorra discusiones.

## Fallo controlado y diagnóstico

**Fallo.** Seis meses después, un miembro nuevo propone microservicios «porque la matriz favorecía a los servicios» y nadie recuerda por qué se descartaron.

**Diagnóstico paso a paso.** (1) Se busca el ADR: existe, pero omite las alternativas. (2) La matriz está en una presentación que no está en el repositorio. (3) No hay registro del criterio excluyente. (4) La discusión se reabre desde cero.

**Corrección.** Se completa el ADR con los trece campos, se versiona la matriz junto al código y se enlaza desde el README del módulo. La lección es que una decisión sin registro caduca, y el costo de reabrirla aparece cuando alguien nuevo la cuestiona.

## Errores comunes y cómo corregirlos

- **Fijar los pesos después de puntuar.** Corrige anotándolos con fecha antes.
- **Puntajes sin ancla.** Corrige escribiendo qué significa cada valor.
- **Tratar la matriz como verdad.** Corrige con sensibilidad e incertidumbre.
- **Pesos altos en vez de criterios excluyentes.** Corrige separando las puertas.
- **ADR sin condiciones de revisión.** Corrige escribiendo qué hecho lo reabre.

## Entorno y archivos clave

- `scripts/experiments_part51_b.py`: funciones `CRIT`, `SCORE` y `e621`; se ejecuta con `python scripts/experiments_part51_b.py 621`.
- `scripts/experiments_part51_lab.py`: la función `weighted` y el generador con semilla 51.
- `scripts/figures_part51_b.py`: las tres figuras de la clase.
- Solo biblioteca estándar de Python.

## Seguridad, ética y accesibilidad

Una matriz con criterios solo técnicos omite a quien paga el costo de la decisión: la ciudadanía, el equipo de operación. Incluye criterios de seguridad, privacidad y accesibilidad, y revisa que no queden fuera por tener menos peso político. Documenta quién fijó los pesos. Las figuras escriben los valores y no dependen solo del color.

## Puente hacia el trabajo con agentes

Un agente puede producir una matriz convincente con puntajes que favorecen la conclusión pedida. Exige que los pesos estén fijados antes, que cada puntaje cite su ancla, que se ejecute el barrido de sensibilidad y que el ADR lo apruebe una persona. Desconfía de una matriz en que todos los puntajes de la opción preferida son 4 o 5.

## Transferencia

Reconstruye una decisión técnica reciente de tu organización con una matriz. Fija los pesos como los habrías puesto antes. Calcula a partir de qué peso cambiaría el resultado y escribe la condición de revisión que le habría faltado.

## Evaluación y evidencia

| Criterio | Evidencia aceptable | Rechazo |
|---|---|---|
| Pesos | Fijados antes, con fecha y justificación | Ajustados al final |
| Puntajes | Con ancla escrita | «Me pareció» |
| Sensibilidad | Peso crítico por criterio e incertidumbre | Solo el total |
| Criterio excluyente | Puerta separada del peso | Peso del 90 % |
| ADR | Trece campos, con condición de revisión | Resumen de una línea |

## Fuentes

- Software Engineering Institute. [The Architecture Tradeoff Analysis Method](https://www.sei.cmu.edu/library/the-architecture-tradeoff-analysis-method/).
- Nygard, M. [«Documenting Architecture Decisions»](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions).
- adr.github.io. [Architectural Decision Records](https://adr.github.io/).
- ISO/IEC. [25010:2023 Systems and software quality models](https://www.iso.org/standard/78176.html).

## Límites y siguiente paso

Los pesos, los puntajes y la distribución de incertidumbre son supuestos del autor para un equipo pequeño ficticio; la clase no recomienda un estilo para ninguna organización y la plantilla de trece campos es propia. No se midió ningún sistema. El siguiente paso, `SE-P51-C010`, lleva la decisión al gobierno de arquitectura: excepciones, portafolio y la pregunta de construir, comprar o reutilizar con costo de salida.

## Glosario

| Término | Definición breve |
|---|---|
| Matriz ponderada | Criterios con pesos y puntajes por opción |
| Criterio excluyente | Condición que descarta una opción sin importar el puntaje |
| Sensibilidad | Cuánto debe cambiar una entrada para cambiar el resultado |
| ADR | Registro de decisión de arquitectura |
| Condición de revisión | Hecho que obliga a reabrir la decisión |

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [ADR](../../../glosario/entradas/a/adr.md) · [Análisis de sensibilidad](../../../glosario/entradas/a/analisis-de-sensibilidad.md) · [Criterio excluyente](../../../glosario/entradas/c/criterio-excluyente.md) · [Matriz de decisión ponderada](../../../glosario/entradas/m/matriz-de-decision-ponderada.md) · [Microservicio](../../../glosario/entradas/m/microservicio.md) · [Monolito modular](../../../glosario/entradas/m/monolito-modular.md) · [Peso](../../../glosario/entradas/p/peso.md).

---

[← SE-P51-C008 — AS-IS, TO-BE, brechas y arquitecturas de transición](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C009.html) · [SE-P51-C010 — Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md)
