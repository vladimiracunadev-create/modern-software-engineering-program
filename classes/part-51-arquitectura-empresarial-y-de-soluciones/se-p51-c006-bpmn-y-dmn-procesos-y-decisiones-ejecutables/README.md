# SE-P51-C006 — BPMN y DMN: procesos y decisiones ejecutables

[← SE-P51-C005 — C4 y UML: del contexto al despliegue](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c005-c4-y-uml-del-contexto-al-despliegue/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C006.html) · [SE-P51-C007 — ArchiMate y la comparación de notaciones →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c007-archimate-y-la-comparacion-de-notaciones/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que puedas separar dos cosas que las organizaciones mezclan: **cómo fluye un trabajo** (el proceso) y **cómo se decide una cosa dentro de él** (la regla). BPMN (*Business Process Model and Notation*) dibuja el proceso: actividades, compuertas, eventos y esperas. DMN (*Decision Model and Notation*) escribe las reglas de decisión como tablas que se pueden revisar y ejecutar. Lo que sabrás hacer es modelar un trámite, medir dónde se va el tiempo con una simulación y comprobar que una tabla de decisión no tiene huecos ni contradicciones.

**Por qué aparece aquí.** `SE-P51-C005` trató la estructura del software; un proceso es la otra mitad del problema: cómo se usa. En `SE-P51-C002` se vio que permisos de edificación tiene prioridad 10; aquí se pregunta por qué tarda lo que tarda y qué reglas aplica. El resultado alimentará la hoja de ruta de `SE-P51-C008` y la decisión de `SE-P51-C009`.

**Error conceptual que debe corregir.** Creer que mejorar un proceso es automatizarlo. Un proceso mal diseñado y automatizado es un proceso mal diseñado más rápido; lo primero es medir dónde está el tiempo. La segunda corrección: creer que las reglas de negocio van dentro del diagrama de proceso como una cascada de compuertas. Cuando las reglas crecen, se sacan a una tabla de decisión, donde se pueden verificar completitud y consistencia.

**Secuencia de aprendizaje.** Antes de ejecutar, predices qué actividad consume más tiempo en el trámite de un permiso y qué porcentaje. Después simulas 20.000 expedientes y analizas una tabla de decisión con seis reglas.

**Evidencia de aprendizaje.** `proceso-y-decisiones.md` con el proceso modelado de un trámite tuyo, los tiempos medidos o estimados por actividad, la tabla de decisión de una regla clave y la salida del verificador.

**Límite de la conclusión.** Los tiempos de la simulación salen de distribuciones lognormales con parámetros elegidos por el autor y la probabilidad de devolución y de observaciones son supuestos; no son mediciones de ningún municipio. La tabla de decisión es un ejemplo didáctico y no refleja la ordenanza de ninguna comuna.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [OMG, BPMN 2.0.2](https://www.omg.org/spec/BPMN/2.0.2/) | Especifica actividades, compuertas, eventos (incluidos temporizadores) y flujos de una notación de procesos. | No dice cuánto tarda un proceso ni cómo mejorarlo. |
| [OMG, DMN](https://www.omg.org/spec/DMN/) | Especifica tablas de decisión con reglas, condiciones de entrada y políticas de aciertos. | No garantiza que las reglas sean correctas respecto de una norma. |
| [The Open Group, ArchiMate 3.2](https://pubs.opengroup.org/architecture/archimate3-doc/) | Incluye elementos de proceso y de servicio de negocio compatibles con lo que BPMN detalla. | No sustituye a BPMN para modelar el flujo en detalle. |

## Antes de empezar

Recupera lo aprendido en `SE-P51-C002`: la prioridad indica dónde mirar, no qué cambiar. La pregunta activa es: **si tu trámite principal tarda 16 días en la mediana y 31 en el percentil 90, ¿qué actividad atacarías primero y qué medida necesitas para saberlo?**

## Prerrequisitos

- Haber completado `SE-P51-C002`.
- Conocer la idea de percentil (mediana, p90, p99).
- Python 3.11 o posterior.

## Problema auténtico

La directora de obras sostiene que los permisos tardan porque «falta personal en revisión». Informática dice que es el sistema. Los ciudadanos dicen que es burocracia. Nadie ha medido. La municipalidad decide modelar el proceso: recepción, revisión de admisibilidad, revisión técnica, respuesta del solicitante, pago y emisión, con dos ciclos (un expediente incompleto vuelve, y una observación técnica pide respuesta) y un temporizador que cierra el trámite si el solicitante no responde en 15 días.

La simulación de 20.000 expedientes muestra algo que nadie había dicho: casi la mitad del tiempo es la revisión técnica, pero también hay 12 % de expedientes que vuelven por incompletos y 1,87 % que se cierran por inactividad. Y las reglas de admisibilidad, escritas como compuertas dentro del proceso, tienen huecos: ciertos destinos no tienen regla y otros tienen dos que se contradicen.

## Objetivos observables

Al terminar podrás:

1. modelar un trámite con actividades, compuertas, eventos de temporizador y ciclos en BPMN;
2. simular el proceso con tiempos aleatorios y reportar mediana, percentil 90 y 99 y la participación de cada actividad;
3. distinguir qué parte del tiempo es trabajo y cuál es espera del solicitante;
4. escribir una regla de decisión como tabla DMN y comprobar huecos y contradicciones;
5. explicar cuándo conviene sacar una regla del proceso y llevarla a una tabla.

## Mapa conceptual

![Diagrama de flujo con 13 pasos. Recorrido: «Inicio: solicitud»; luego «Recepción»; luego «Revisión de admisibilidad»; luego «¿Completo?» y «Tabla de decisión DMN»; luego «Solicitante completa» y «Revisión técnica»; luego «¿Observaciones?»; luego «Solicitante responde» y «Pago de derechos»; luego «Cierre por inactividad» y «Emisión»; luego «Fin». Retornos: «Solicitante completa» lleva a «Revisión de admisibilidad»; «Solicitante responde» lleva a «Revisión técnica».](../../../site/assets/figures/mermaid-4d8f125d9c.svg)

**Cómo leer el diagrama:** empieza en «Inicio: solicitud» y sigue las flechas hasta el final del recorrido. Los rombos son decisiones: cada salida lleva escrito su criterio. Las flechas discontinuas de color coral son retornos: «Solicitante completa» lleva a «Revisión de admisibilidad»; «Solicitante responde» lleva a «Revisión técnica».

## Temas y por qué importan

- **BPMN.** Actividades, compuertas, eventos y flujos; un lenguaje común entre negocio y técnica.
- **Esperas.** Gran parte del tiempo de un trámite es espera, no trabajo.
- **Simulación.** Permite estimar tiempos y colas con supuestos explícitos.
- **Percentiles.** La mediana y la cola cuentan historias distintas.
- **DMN.** Las reglas en tabla se revisan, se versionan y se ejecutan.
- **Huecos y contradicciones.** Una tabla se puede validar mecánicamente.

## Conceptos y decisiones

### 1. BPMN: lo que sí y lo que no dibuja

Una **actividad** es un trabajo (rectángulo redondeado); una **compuerta** bifurca o une caminos según una condición; un **evento** es algo que ocurre (inicio, fin, un temporizador, un mensaje). BPMN dibuja el flujo, los participantes y los tiempos de espera. No dibuja la estructura del software (C4) ni la organización (ArchiMate). Un proceso no es un organigrama.

### 2. Dos ciclos y un temporizador

El trámite tiene dos ciclos: el expediente incompleto vuelve al solicitante, y las observaciones técnicas lo devuelven a la revisión. Un evento de temporizador de 15 días cierra el trámite si el solicitante no responde. Los ciclos son la causa de la cola larga: unos pocos expedientes dan varias vueltas.

### 3. Simular para medir

Sin datos reales, se simula con supuestos explícitos: cada actividad tiene un tiempo lognormal (muchos casos cortos, pocos muy largos), el 12 % de los expedientes vuelve por incompleto y tras la revisión técnica hay un 25 % de probabilidad de observaciones en cada vuelta. Con 20.000 expedientes y semilla 51, la **mediana** es 16,4 días, el **percentil 90**, 30,9 y el **percentil 99**, 49,7.

### 4. Dónde se va el tiempo

El tiempo acumulado se reparte así: revisión técnica 45,9 %, revisión de admisibilidad 14,7 %, pago de derechos 13,6 %, respuesta del solicitante 12,6 %, emisión 7,1 % y recepción 6,1 %. La revisión técnica es casi la mitad; el pago y la respuesta, que no son trabajo del municipio, suman un cuarto. Optimizar admisibilidad o recepción tiene techo bajo.

### 5. Cola larga y cierre por inactividad

La diferencia entre 16 días de mediana y 50 de p99 es la cola: expedientes que dan varias vueltas. Un 1,87 % se cierra por el temporizador; es un caso de la cola, pero también un riesgo de pérdida de derechos del solicitante, que merece un aviso antes de cerrar.

### 6. DMN: la regla como tabla

Una **tabla de decisión** tiene condiciones de entrada (destino y superficie), una salida (tipo de revisión) y una fila por regla. Con seis reglas y un barrido de 240 combinaciones de destino y superficie, el análisis encuentra 60 combinaciones sin regla (todas del destino «equipamiento») y 50 en que dos reglas dan resultados distintos (el destino «industrial» entre 100 y 1.000 m²).

### 7. Completitud y consistencia

Una tabla es **completa** si toda combinación posible tiene una regla; es **consistente** si ninguna combinación tiene dos reglas con resultados distintos. Tras eliminar la regla contradictoria y añadir las de equipamiento, la tabla queda con cero huecos y cero conflictos. Eso no significa que sea correcta respecto de la ordenanza: significa que es completa y no ambigua.

### 8. Cuándo llevar la regla a una tabla

Cuando una compuerta tiene más de tres condiciones o cuando la regla cambia con frecuencia (por ordenanza, por valor de la UF), conviene una tabla separada del proceso: el diagrama sigue igual y la regla se modifica y se prueba aparte.

## El proceso modelado

La primera figura es el proceso con sus ciclos y el temporizador.

![Proceso de permiso en notación BPMN simplificada: recepción, revisión de admisibilidad, compuerta de completitud con devolución al solicitante, revisión técnica con ciclo de observaciones, temporizador de 15 días que cierra por inactividad, pago de derechos y emisión.](../../../content/part-51/figures/se-p51-c006-proceso.svg)

**Cómo leer la figura.** Las cajas teal son actividades; las doradas, compuertas; las blancas, esperas del solicitante; las coral, el temporizador y el cierre. Las etiquetas «12 %» y «25 %» son las probabilidades de la simulación. Mira los dos ciclos: son los que generan la cola larga. **Dónde deja de valer:** es una versión simplificada de BPMN (sin carriles ni eventos de mensaje) y las probabilidades son supuestos, no mediciones.

## Dónde se va el tiempo

La segunda medida reparte el tiempo acumulado entre actividades.

![Barras horizontales con el porcentaje del tiempo acumulado de 20.000 expedientes simulados: revisión técnica 45,9, admisibilidad 14,7, pago 13,6, respuesta del solicitante 12,6, emisión 7,1 y recepción 6,1; mediana 16,4 días y p90 30,9.](../../../content/part-51/figures/se-p51-c006-tiempos.svg)

**Cómo leer la figura.** Cada barra es una actividad; su largo, el porcentaje del tiempo total acumulado. Mira que una actividad pesa casi tanto como las tres siguientes juntas. **Dónde deja de valer:** el reparto depende de las distribuciones elegidas; con otras, otra actividad sería la mayor. Muestra el método, no el municipio.

## La tabla de decisión, antes de corregirla

La tercera figura muestra dónde falla la tabla DMN original.

![Mapa de calor de cuatro destinos por cuatro tramos de superficie: 1 si una regla única aplica, 0 si ninguna aplica y 2 si dos reglas dan resultados distintos; equipamiento queda sin regla en los cuatro tramos e industrial entra en conflicto en superficies mayores.](../../../content/part-51/figures/se-p51-c006-dmn.svg)

**Cómo leer la figura.** Cada fila es un destino; cada columna, un tramo de superficie. El 1 es lo correcto; el 0, un hueco; el 2, una contradicción. Los bordes marcan los problemas. Mira la fila de equipamiento, toda en 0, y las celdas de industrial en 2. **Dónde deja de valer:** el barrido usa pasos de 10 m² y cuatro destinos; una regla con un límite en un valor intermedio podría escaparse. Es un ejemplo didáctico.

## Definiciones de trabajo

- **[BPMN](../../../glosario/entradas/b/bpmn.md):** notación estándar para modelar procesos de negocio.
- **[Actividad](../../../glosario/entradas/a/actividad.md):** trabajo que se realiza dentro de un proceso.
- **[Compuerta](../../../glosario/entradas/c/compuerta.md):** punto donde el flujo se bifurca o une según una condición.
- **[Evento de temporizador](../../../glosario/entradas/e/evento-de-temporizador.md):** evento que ocurre al cumplirse un plazo.
- **[DMN](../../../glosario/entradas/d/dmn.md):** notación estándar para modelar decisiones como tablas.
- **[Hueco](../../../glosario/entradas/h/hueco.md):** combinación de entradas sin regla.
- **[Contradicción](../../../glosario/entradas/c/contradiccion.md):** combinación con dos reglas de resultados distintos.
- **[Percentil](../../../glosario/entradas/p/percentil.md):** valor bajo el cual cae una fracción dada de los casos.

## Ejemplo mínimo

Tabla de tres reglas para el tipo de revisión:

```text
destino    superficie   -> revisión
vivienda   < 50         -> simplificada
vivienda   50 a 140     -> estándar
vivienda   >= 140       -> completa
```

Probar los casos de borde (49, 50, 139, 140) muestra que cada uno cae en una sola regla. Si la segunda dijera «50 a 140 inclusive», el valor 140 caería en dos: contradicción. Probar los bordes es la manera más barata de encontrarlo.

## Ejemplo profesional

Resultado de la simulación y del análisis de la tabla:

```text
python scripts/experiments_part51_a.py 618
20000 expedientes simulados (semilla 51): mediana 16,4 d, p90 30,9 d, p99 49,7 d
Devueltos por incompletos: 2407 (12,0 %); cerrados por el temporizador de 15 días: 374 (1,87 %)
Revisión técnica 45,9 %, admisibilidad 14,7 %, pago 13,6 %, respuesta del solicitante 12,6 %, emisión 7,1 %, recepción 6,1 %
Tabla DMN original: 60 huecos y 50 contradicciones; corregida: 0 y 0
```

La decisión que se desprende no es «automatizar la admisibilidad», que pesa 14,7 %, sino dos cosas: medir la revisión técnica real y avisar al solicitante antes del cierre por inactividad. El 12 % de devoluciones sugiere además revisar qué falta con más frecuencia en los expedientes incompletos, y si un formulario con validación evitaría la vuelta.

## Práctica guiada

1. Modela un trámite de tu organización con sus ciclos y esperas.
2. Antes de ejecutar, predice qué actividad pesa más y qué porcentaje del tiempo.
3. Ejecuta `python scripts/experiments_part51_a.py 618` y compara con tu predicción.
4. Cambia la probabilidad de observaciones de 25 % a 40 % y repite; anota cuánto sube el p90.
5. Escribe una regla clave como tabla de decisión y pruébala con los casos de borde.
6. Entrega `proceso-y-decisiones.md`.

## Ejercicios

1. Explica por qué la mediana no basta para prometer un plazo a la ciudadanía.
2. En la simulación, ¿qué pasa con el p99 si el temporizador se baja de 15 a 10 días? Razona antes de probar.
3. Convierte tres compuertas anidadas en una tabla DMN.
4. Una tabla tiene una regla «cualquier otro caso». ¿Qué problema evita y cuál puede ocultar?
5. Propón un aviso previo al cierre por inactividad y describe cómo mediría si reduce los cierres.

## Reto verificable

Escribe una función que, dada una tabla de decisión con rangos, devuelva las combinaciones sin regla y las contradictorias y que además verifique que los bordes de cada rango caen en exactamente una regla. Pruébala con la tabla original y con la corregida.

## Caso conductor

Valle Claro publicó la tabla corregida como anexo de su procedimiento interno y la sometió a revisión jurídica antes de usarla. La simulación sirvió para convencer a la dirección de obras de medir los tiempos reales de revisión técnica antes de contratar personal: el 45,9 % simulado se convirtió en una hipótesis que verificar, no en una conclusión.

## Preguntas frecuentes

### ¿Necesito una herramienta para BPMN?

Para aprender, basta papel. Para mantener modelos, hay herramientas gratuitas y comerciales; el archivo del modelo debe poder versionarse.

### ¿DMN se ejecuta?

Sí, hay motores que ejecutan tablas DMN. Esta clase solo las analiza; ejecutar es otra decisión.

### ¿Simular no es adivinar?

Es hacer explícitos los supuestos. Si los parámetros son inventados, el resultado muestra el método y no la realidad; por eso se declara.

### ¿Cuándo basta una compuerta?

Con una o dos condiciones estables; más allá, una tabla.

## Fallo controlado y diagnóstico

**Fallo.** Dos funcionarios aplican reglas distintas al mismo expediente industrial de 500 m².

**Diagnóstico paso a paso.** (1) Se consulta la tabla de decisión vigente. (2) Se prueba el caso (industrial, 500): dos reglas lo cubren, «estándar» y «completa». (3) Cada funcionario aplicó una distinta. (4) Se verifica que la tabla se publicó sin análisis de contradicciones.

**Corrección.** Se elimina la regla contradictoria tras la revisión jurídica y se añade al pipeline la comprobación de huecos y contradicciones. La lección es que una regla ambigua produce decisiones arbitrarias, y que ese riesgo se detecta con una función corta antes de publicar.

## Errores comunes y cómo corregirlos

- **Automatizar antes de medir.** Corrige midiendo el reparto del tiempo.
- **Reportar solo la mediana.** Corrige con p90 y p99.
- **Compuertas anidadas para reglas.** Corrige con una tabla DMN.
- **Tablas sin probar bordes.** Corrige con casos de borde automáticos.
- **Dibujar el proceso sin las esperas.** Corrige modelando al solicitante como participante.

## Entorno y archivos clave

- `scripts/experiments_part51_a.py`: funciones `simulate_process`, `dmn_analyze` y `e618`; se ejecuta con `python scripts/experiments_part51_a.py 618`.
- `scripts/figures_part51_a.py`: las tres figuras de la clase.
- Solo biblioteca estándar de Python; semilla 51.

## Seguridad, ética y accesibilidad

Las reglas de decisión afectan derechos: un hueco puede dejar a una persona sin trámite y una contradicción puede tratarla distinto de otra. Toda regla de una tabla debe poder rastrearse a la norma que la funda. Un cierre automático por inactividad exige aviso previo accesible. Las figuras escriben cada valor y no dependen solo del color.

## Puente hacia el trabajo con agentes

Un agente puede traducir un procedimiento escrito a un diagrama o a una tabla con fluidez y errores sutiles. Exige que cada regla cite el artículo de la norma, que se ejecute la verificación de huecos y contradicciones y que una persona con competencia jurídica apruebe la tabla. Revisa que el agente no complete una regla ausente «por sentido común».

## Transferencia

Elige un trámite de tu organización. Mide o estima el tiempo por actividad y calcula qué porcentaje del total pesa cada una. Escribe una regla del trámite como tabla y prueba sus bordes.

## Evaluación y evidencia

| Criterio | Evidencia aceptable | Rechazo |
|---|---|---|
| Proceso | Actividades, compuertas, ciclos y esperas | Lista de pasos |
| Tiempos | Mediana, p90, p99 y reparto por actividad | Solo el promedio |
| Supuestos | Parámetros declarados | «Datos de la simulación» |
| Tabla | Sin huecos ni contradicciones, con bordes probados | Reglas en prosa |
| Límite | Dice qué es supuesto y qué es medido | «Validado» |

## Fuentes

- Object Management Group. [Business Process Model and Notation 2.0.2](https://www.omg.org/spec/BPMN/2.0.2/).
- Object Management Group. [Decision Model and Notation](https://www.omg.org/spec/DMN/).
- The Open Group. [ArchiMate 3.2 Specification](https://pubs.opengroup.org/architecture/archimate3-doc/).

## Límites y siguiente paso

Los tiempos, las probabilidades y la tabla de decisión son supuestos del autor sobre una institución ficticia; la simulación no mide ningún municipio y la tabla no refleja una ordenanza. No se evaluó ninguna herramienta de modelado ni motor de reglas. El siguiente paso, `SE-P51-C007`, junta las notaciones: describe el mismo sistema con ArchiMate y compara qué hechos expresa cada una.

## Glosario

| Término | Definición breve |
|---|---|
| BPMN | Notación para modelar procesos de negocio |
| DMN | Notación para modelar decisiones como tablas |
| Compuerta | Bifurcación del flujo según una condición |
| Percentil | Valor bajo el que cae una fracción de los casos |
| Contradicción | Dos reglas con resultados distintos para la misma entrada |

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Actividad](../../../glosario/entradas/a/actividad.md) · [BPMN](../../../glosario/entradas/b/bpmn.md) · [Compuerta](../../../glosario/entradas/c/compuerta.md) · [Contradicción](../../../glosario/entradas/c/contradiccion.md) · [DMN](../../../glosario/entradas/d/dmn.md) · [Evento de temporizador](../../../glosario/entradas/e/evento-de-temporizador.md) · [Hueco](../../../glosario/entradas/h/hueco.md) · [Percentil](../../../glosario/entradas/p/percentil.md).

---

[← SE-P51-C005 — C4 y UML: del contexto al despliegue](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c005-c4-y-uml-del-contexto-al-despliegue/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C006.html) · [SE-P51-C007 — ArchiMate y la comparación de notaciones →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c007-archimate-y-la-comparacion-de-notaciones/README.md)
