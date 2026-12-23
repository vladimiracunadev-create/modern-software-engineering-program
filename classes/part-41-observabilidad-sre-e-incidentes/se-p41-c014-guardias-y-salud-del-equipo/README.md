# SE-P41-C014 — Guardias y salud del equipo

[← SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md) · [↑ Parte 41](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P41-C014.html) · [SE-P41-C015 — Taller: diagnosticar con telemetría incompleta →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/se-p41-c015-taller-diagnosticar-con-telemetria-incompleta/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de discutir la guardia con anécdotas («esta semana fue horrible») y empieces a dimensionarla con una simulación: cuántas páginas recibe cada persona, cuántas noches se interrumpen, cuántos turnos se sobrecargan y qué cambia al ampliar el equipo, recortar alertas ruidosas o añadir un secundario. Debes poder predecir el efecto de una decisión sobre la carga humana antes de tomarla y declarar qué efectos no se midieron.

**Por qué aparece aquí.** `SE-P41-C006` midió el ruido de las alertas y `SE-P41-C007` calculó la carga de una guardia según el tamaño del equipo; `SE-P41-C013` mostró que el tiempo del equipo es un recurso escaso. Esta clase añade lo que esas clases dejaban fuera: el reparto por horas del día, las noches, los solapes entre páginas y el relevo. Prepara el taller de `SE-P41-C015`, que se hace con una persona cansada al otro lado del teclado.

**Error conceptual que debe corregir.** Creer que ampliar el equipo de guardia alivia la sobrecarga. Ampliar el equipo reparte las mismas páginas entre más personas y reduce lo que recibe cada una al año, pero no cambia lo que recibe quien está de guardia una semana concreta: esa semana sigue siendo igual de mala. Lo que reduce la sobrecarga del turno es recibir menos páginas, y la causa más barata de páginas es el ruido.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántas noches al año se interrumpen a una persona en un equipo de dos con diez alertas ruidosas por semana; luego mides cinco escenarios (tamaño del equipo, ruido, secundario) por noches, turnos sobrecargados y horas perdidas; después separas lo que cambia por persona y año de lo que cambia por semana de guardia; por último pruebas el efecto de una nota de relevo. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación tras una demora; y [Education for Life and Work](https://nap.nationalacademies.org/resource/13398/dbasse_084153.pdf) exige devolución que explique la causa del error.

**Evidencia de aprendizaje.** `guardia-log.md` con la tabla de los cinco escenarios (páginas, noches, turnos sobrecargados, semanas con tres o más noches, horas perdidas), la lectura de qué cambia por persona y qué por semana, una decisión justificada para tu propio equipo y la lista de lo que el modelo no mide.

**Límite de la conclusión.** No hay personas en este experimento. Las páginas se distribuyen al azar y por igual en las 168 horas de la semana (sin picos de uso), con cuatro accionables por semana, una duración lognormal de las páginas, media hora para volver a dormir y criterios de sobrecarga fijados por el autor (más de 2 páginas en un turno de 12 horas, 3 o más noches interrumpidas en una semana). El experimento muestra qué decisiones mueven qué medida; no estima la salud de una persona ni la carga de un equipo real.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [Google SRE Book: Being On-Call](https://sre.google/sre-book/being-on-call/) | Trata la guardia como una carga a limitar: el número de incidentes por turno, el tiempo del equipo dedicado a la guardia y el tamaño del equipo necesario. | No fija un número válido para tu equipo ni mide la salud de nadie. |
| [Google SRE Workbook: On-Call](https://sre.google/workbook/on-call/) | Describe cómo organizar y evaluar una rotación, y cómo reducir el ruido de las páginas. | No demuestra el efecto de sus consejos en otros equipos. |
| [Google SRE Book: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) | Pide que cada página sea accionable y urgente, y que las demás señales no despierten a nadie. | No cuantifica el ruido de tu sistema. |
| [Google SRE Book: Eliminating Toil](https://sre.google/sre-book/eliminating-toil/) | Relaciona la carga operativa con el tiempo disponible para mejorar el sistema. | No mide el desgaste de las personas. |
| [Google SRE Workbook: Error Budget Policy](https://sre.google/workbook/error-budget-policy/) | Muestra cómo el presupuesto puede reducir la presión de cambios cuando la carga operativa es alta. | No es una política universal. |

## Antes de empezar

Recupera `SE-P41-C006` (qué páginas son ruido) y `SE-P41-C007` (la carga según el equipo). La pregunta activa es: **si el equipo pasa de dos a seis personas en la rotación pero las alertas ruidosas siguen igual, ¿qué mejora para la persona que está de guardia esta semana y qué mejora solo en el total del año?**

## Prerrequisitos

- Haber completado `SE-P41-C006` y `SE-P41-C007`, o poder explicar qué es una página accionable y cómo se reparte una rotación.
- Haber completado `SE-P41-C013`, o conocer el límite del trabajo repetitivo.
- Saber leer una distribución de Poisson de forma intuitiva: eventos independientes con una tasa media por semana.
- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar (`random`, `json`, `sys`, `math`).

## Problema auténtico

El equipo de la plataforma de entregas tiene dos personas en la guardia semanal. Cada semana llegan unas cuatro alertas accionables y unas diez que, mirándolas después, no pedían ninguna acción: un disco al 80 % que no se llenaría, una alerta de latencia que se resolvía sola. La persona de guardia duerme mal: casi cada noche suena el teléfono. Un miércoles de madrugada llegan dos páginas con diez minutos de diferencia; la segunda se atiende con la primera aún abierta. La dirección propone contratar a cuatro personas más para alargar la rotación. El equipo no sabe si eso arreglaría la semana mala, solo el año, o ninguna de las dos cosas, ni si añadir un secundario o limpiar las alertas ruidosas sería más barato.

## Objetivos observables

Al terminar podrás:

1. calcular la probabilidad de que una noche se interrumpa a partir de la tasa de páginas y modelar una rotación semanal;
2. distinguir qué medidas de carga cambian con el tamaño del equipo (por persona y año) y cuáles con el ruido (por semana de guardia);
3. medir el efecto de recortar alertas ruidosas y de añadir un secundario sobre noches, turnos sobrecargados, esperas y horas perdidas;
4. explicar qué hace un relevo y por qué su efecto en este modelo es pequeño y en un incidente largo puede no serlo;
5. declarar qué no mide una simulación de guardia.

## Mapa conceptual

![Diagrama de flujo con 11 pasos. Recorrido: «Alertas accionables» y «Alertas ruidosas»; luego «Páginas por semana»; luego «Hora del día» y «Solapes entre páginas»; luego «Tamaño del equipo», «Noches interrumpidas», «Secundario» y «Relevo»; luego «Reparto por persona y año» y «Sobrecarga de la semana de guardia».](../../../site/assets/figures/mermaid-b2f8464f32.svg)

El mapa se lee de las alertas a dos tipos de resultado: lo que recibe cada persona al año (que depende del tamaño del equipo) y lo que recibe quien está de guardia en una semana (que depende del número de páginas y de cuándo llegan). No es un proceso obligatorio: un servicio con pocas páginas puede tener una rotación informal.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Tasa de páginas y noches | La probabilidad de una noche interrumpida sale de la tasa y no de la intuición. | Cálculo de Poisson y simulación |
| Tamaño del equipo | Reparte las páginas entre más personas pero no cambia una semana de guardia. | Noches por persona y año para dos y seis personas |
| Ruido de las alertas | Es la palanca que reduce las páginas de cada semana. | Escenarios con 10 y con 2 ruidosas por semana |
| Secundario | Absorbe los solapes pero no reduce las páginas totales. | Páginas que esperan con y sin secundario |
| Relevo | Un incidente abierto al cambiar de guardia pierde contexto. | Incidentes que cruzan el relevo y horas extra |
| Criterios de sobrecarga | Sin criterio escrito, la sobrecarga es una opinión. | Turnos de más de 2 páginas y semanas de 3 o más noches |

## Conceptos y decisiones

### 1. Cuántas noches se interrumpen: una cuenta, no una impresión

Si las páginas llegan al azar con una tasa media de λ por semana, la probabilidad de que una noche de nueve horas (de 22:00 a 07:00) reciba al menos una es 1 − e^(−λ·9/168). Con 4 accionables por semana, es el 19,3 %; con 14 páginas (4 más 10 ruidosas), el 52,8 %; con 6 (4 más 2), el 27,5 %. Multiplicado por las siete noches, 14 páginas dejan unas 3,7 noches interrumpidas por semana de guardia. La causa es aritmética: el ruido triplica casi las noches porque se reparte igual de día y de noche. El límite: la distribución uniforme es una simplificación; en la práctica las páginas se concentran en la hora punta y en los despliegues, y las noches pueden ser más tranquilas.

### 2. Por persona y año frente a por semana de guardia

Hay dos formas de medir la carga y responden a decisiones distintas. **Por persona y año** es el total de páginas o noches dividido entre quienes están en la rotación: baja al ampliarla (de 99 a 33 noches al año de dos a seis personas) porque cada una pasa menos semanas de guardia. **Por semana de guardia** es lo que recibe quien está de turno: no cambia con el tamaño del equipo, porque en una semana llegan las mismas páginas esté quien esté. La causa es que añadir personas reparte el tiempo y no las páginas. Esto significa que ampliar el equipo protege el año y no la semana, y que lo segundo exige reducir las páginas. El límite: más personas también reducen el riesgo de ausencias y mejoran la recuperación entre semanas de guardia; el modelo no lo mide.

### 3. El ruido: la palanca que cambia la semana

Una alerta ruidosa no pide acción, pero despierta igual. Recortar el ruido de 10 a 2 por semana baja las páginas de cada semana de 14 a 6 y, con ellas, los turnos de 12 horas con más de dos páginas del 8,1 % al 1,1 % y las semanas de guardia con tres o más noches interrumpidas del 82,7 % al 31,1 %. La causa es que cada página ruidosa es una oportunidad de despertar. Recortarlas cuesta trabajo previo (decidir qué alerta es accionable, derivarla del presupuesto como en `SE-P41-C006`) y se paga una vez. El límite: eliminar una alerta es aceptar no enterarse de ese evento, y hay que decidir cuál es la señal que lo sustituye.

### 4. El secundario: absorbe solapes, no reduce páginas

Un secundario es una segunda persona que recibe lo que la primaria no puede atender. En el modelo recibe las páginas que llegan mientras la primaria atiende otra. El efecto es que esas páginas dejan de esperar a una persona ocupada (de 10,4 a 0,1 por año con mucho ruido y de 3,0 a 0,1 con poco), y los turnos con más de dos páginas de la primaria bajan algo (8,1 % a 7,4 %). Pero las páginas totales no cambian, y las noches interrumpidas por persona suben un poco porque la secundaria también se despierta. La causa es que el secundario redistribuye, no elimina. El límite: un secundario también es una persona que está de guardia otra semana y cuenta en el tamaño del equipo; solo se justifica si el costo de una página que espera es alto.

### 5. El relevo: lo que se pierde al cambiar de persona

Cuando una guardia cambia de manos con un incidente abierto, la persona entrante necesita el contexto: qué ocurre, qué se probó, qué falta. Con una nota de relevo estructurada, la recuperación cuesta unos minutos; sin ella, el modelo supone 25 en lugar de 5. En este modelo solo unos 0,4 incidentes por año cruzan el relevo y la diferencia anual es de 0,17 horas sin nota frente a 0,03 con nota. Es pequeña porque los incidentes son cortos y el cambio ocurre una vez por semana. El límite: un incidente largo (horas) que cruza el cambio de guardia cuesta mucho más que el modelo, y la nota importa precisamente en esos casos, que el experimento no incluye.

### 6. Criterios escritos de sobrecarga

«Demasiado» sin cifra es una opinión. El libro de SRE de Google propone limitar el número de incidentes por turno (alrededor de dos por turno de 12 horas) y el porcentaje del tiempo del equipo dedicado a la guardia; son referencias, no normas. Escribir los criterios propios (más de dos páginas en un turno, tres o más noches interrumpidas en una semana, un máximo de semanas de guardia por trimestre) permite medirlos, vigilar su tendencia y actuar antes de que alguien se queme. El límite: los criterios cuantitativos no sustituyen preguntar a las personas cómo duermen y cómo se sienten.

### Cinco escenarios de guardia

El simulador recorre **1 040 semanas** (20 años) de una rotación semanal con 4 accionables por semana y una duración lognormal de cada página. **A. dos personas y 10 ruidosas por semana:** **363,5** páginas y **99,0** noches interrumpidas por persona y año; **8,1 %** de turnos de 12 horas con más de 2 páginas; **82,7 %** de las semanas de guardia con tres o más noches interrumpidas; **132** horas perdidas por persona y año. **B. seis personas y 10 ruidosas:** **121,2** páginas, **33,0** noches y **44** horas por persona y año, y los mismos **8,1 %** y **82,7 %** por turno y por semana. **C. seis personas y 2 ruidosas:** **52,9** páginas, **17,4** noches, **25** horas, **1,1 %** de turnos y **31,1 %** de semanas. **D. seis personas, 10 ruidosas y secundario:** **33,6** noches, **7,4 %** de turnos, **82,7 %** de semanas y **0,1** páginas por año que esperan a una persona ocupada. **E. seis personas, 2 ruidosas y secundario:** **17,6** noches, **1,0 %** de turnos y **31,1 %** de semanas.

```python
import math
lam = 14                                     # páginas por semana: 4 accionables y 10 ruidosas
print(round(1 - math.exp(-lam * 9 / 168), 3))   # probabilidad de que una noche de 9 h se interrumpa
```

![Barras con las noches interrumpidas por persona y año según el tamaño del equipo, el ruido y el secundario: 99,0 con dos personas y diez ruidosas, 33,0 con seis, 17,4 con seis y dos ruidosas, 33,6 con seis, diez ruidosas y secundario y 17,6 con seis, dos ruidosas y secundario.](../../../content/part-41/figures/se-p41-c014-noches-interrumpidas-por-persona.svg)

**Cómo leer la figura.** Cada barra es el promedio de noches con al menos una página entre las 22:00 y las 07:00, por persona y año, en un escenario. Pasar de dos a seis personas divide las noches por tres (99,0 a 33,0); recortar el ruido de 10 a 2 las reduce casi a la mitad (33,0 a 17,4). El secundario no las baja, porque solo redistribuye. **Dónde deja de valer:** cuatro alertas accionables por semana repartidas por igual en las 168 horas es un supuesto del autor; las páginas reales se concentran, y el reparto entre noches y días cambiaría las cifras.

![Barras agrupadas con el porcentaje de turnos de 12 horas con más de 2 páginas y el de semanas de guardia con 3 o más noches interrumpidas por escenario: con diez alertas ruidosas 8,1 y 82,7 por ciento, con secundario 7,4 y 82,7, y con dos ruidosas 1,1 y 31,1, o 1,0 y 31,1 con secundario.](../../../content/part-41/figures/se-p41-c014-sobrecarga-de-turnos-y-semanas.svg)

**Cómo leer la figura.** Cada grupo es un escenario y las dos barras son las medidas por semana de guardia, no por persona. A y B comparten las mismas cifras (8,1 % y 82,7 %) con dos y con seis personas, porque cada semana de guardia recibe las mismas páginas; solo el ruido las mueve. **Dónde deja de valer:** los umbrales de 2 páginas por turno y de 3 noches son criterios del autor, no medidas clínicas, y las dos medidas no capturan el cansancio acumulado entre semanas.

![Barras con las horas de atención y de sueño perdidas por persona y año y las páginas que esperan a una persona ocupada: 132 horas y 10,4 esperas con dos personas y diez ruidosas, 44 y 10,4 con seis, 25 y 3,0 con seis y dos ruidosas, 44 y 0,1 con secundario y diez ruidosas, y 25 y 0,1 con secundario y dos ruidosas.](../../../content/part-41/figures/se-p41-c014-horas-perdidas-y-esperas.svg)

**Cómo leer la figura.** Cada barra es la suma de la atención de las páginas y media hora por cada noche interrumpida, por persona y año; la etiqueta añade cuántas páginas por año llegan a una persona ya ocupada. El secundario baja las esperas de 10,4 a 0,1 sin cambiar las horas perdidas. **Dónde deja de valer:** media hora para volver a dormirse y una mediana de 20 minutos por página accionable son supuestos; el cansancio acumulado y el impacto sobre la vida de las personas no se modelan.

## Definiciones de trabajo

- **[página](../../../glosario/entradas/p/pagina.md):** aviso que exige que una persona atienda de inmediato.
- **[página accionable](../../../glosario/entradas/p/pagina-accionable.md):** página que pide una acción humana urgente que ningún sistema hace solo.
- **[alerta ruidosa](../../../glosario/entradas/a/alerta-ruidosa.md):** página que no pide acción o que se resuelve sola.
- **[noche interrumpida](../../../glosario/entradas/n/noche-interrumpida.md):** noche (22:00 a 07:00) con al menos una página atendida.
- **[secundario](../../../glosario/entradas/s/secundario.md):** persona que recibe lo que la primaria no puede atender.
- **[relevo](../../../glosario/entradas/r/relevo.md):** traspaso de la guardia, con el estado de lo que está abierto.

Las definiciones son operativas para la API de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El fragmento calcula la probabilidad de que una noche se interrumpa con tres tasas de páginas. Antes de ejecutarlo, predice cuál es la probabilidad con 14 páginas por semana.

```python
import math

def p_noche(paginas_semana, horas_noche=9):
    return 1 - math.exp(-paginas_semana * horas_noche / 168)

for nombre, lam in (("solo accionables", 4), ("con 2 ruidosas", 6), ("con 10 ruidosas", 14)):
    print(nombre, round(p_noche(lam), 3))
```

Resultado: imprime `solo accionables 0.193`, `con 2 ruidosas 0.275` y `con 10 ruidosas 0.528`. Con 14 páginas por semana, más de la mitad de las noches se interrumpen, unas 3,7 noches por semana de guardia. Es el problema auténtico reducido a cinco líneas.

## Ejemplo profesional

La plataforma fija criterios escritos: no más de dos páginas por turno de 12 horas, no más de dos noches interrumpidas por semana de guardia y una semana de guardia como máximo cada seis. Revisa mensualmente cada página: si no fue accionable, se elimina, se baja a un aviso sin despertar o se deriva del consumo del presupuesto. Tiene un secundario para las semanas de despliegues grandes, no todo el año. Exige una nota de relevo con tres campos (qué ocurre, qué se probó, qué falta) para todo incidente abierto. Compara esta organización con la original en tres casos: una madrugada con dos páginas solapadas, una semana de despliegue grande y un incidente que cruza el cambio de guardia.

## Práctica guiada

1. Predice cuántas noches al año se interrumpen a una persona con dos de equipo y diez ruidosas; ejecuta `python scripts/experiments_part41_amp.py guardias`.
2. Calcula a mano la probabilidad de una noche interrumpida para cuatro tasas de páginas y compárala con el simulador.
3. Separa en una tabla lo que cambia por persona y año y lo que cambia por semana de guardia al pasar de dos a seis personas.
4. Cambia el ruido de 10 a 5 por semana y estima el efecto sobre turnos y semanas antes de ejecutar.
5. Simula un secundario solo en las semanas de despliegue y compara con el modelo anual.
6. Escribe una nota de relevo de tres campos para un incidente abierto de tu servicio.
7. Entrega `guardia-log.md` y pide a otra persona que decida entre ampliar el equipo, recortar ruido y añadir un secundario con tus cifras.

## Ejercicios

1. **Probabilidad:** calcula la probabilidad de una noche interrumpida con 8 páginas por semana y explica la hipótesis de uniformidad.
2. **Dos medidas:** explica por qué el 82,7 % de semanas con 3 o más noches no cambia entre dos y seis personas.
3. **Ruido:** lista cinco alertas de un servicio que conozcas, clasifícalas como accionables o ruidosas y calcula cuántas páginas por semana desaparecen.
4. **Secundario:** decide cuándo un secundario compensa y cuándo no, a partir de lo que cuesta una página que espera.

## Reto verificable

Entrega `guardia-log.md` con la tabla de cinco escenarios, la separación entre lo que cambia por persona y por semana, una decisión justificada y la lista de lo que el modelo no mide. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede decir qué decisión reduce más la sobrecarga de la semana de guardia. No se aprueba por proponer más personas: debe mostrarse qué medida mejora.

## Caso conductor

La plataforma ya tiene alertas derivadas del presupuesto (`SE-P41-C006`), runbooks y guardia (`SE-P41-C007`) y política de presupuesto (`SE-P41-C013`). Ahora comprueba qué cuesta todo eso a quien responde. Recupera `SE-P41-C015`: el taller supone una persona con la cabeza despejada; esta clase explica cuántas noches llegan sin haber dormido. Cambia después una sola decisión, eliminar cinco alertas ruidosas, y observa cuántas noches y turnos se recuperan frente a ampliar el equipo.

## Preguntas frecuentes

### ¿Más personas en la guardia no resuelve la sobrecarga?

Resuelve la del año de cada persona (de 99 a 33 noches en el modelo), no la de una semana de guardia (8,1 % de turnos y 82,7 % de semanas iguales). Para la semana hay que reducir las páginas.

### ¿Cuántas alertas ruidosas son aceptables?

Ninguna que despierte. Una alerta que no pide acción urgente debe ser un aviso para horario de trabajo. El modelo pasa de 14 a 6 páginas por semana al recortar 8 y mejora todas las medidas; el número aceptable es el que cumple los criterios escritos de tu equipo.

### ¿Cuándo conviene un secundario?

Cuando el costo de que una página espere a una persona ocupada es alto (una caída con clientes afectados) y los solapes son frecuentes. En el modelo ocurren 10,4 veces al año con mucho ruido y 3,0 con poco; con un servicio de menor riesgo, no compensa.

### ¿Se puede medir la salud de las personas con esto?

No. El modelo mide páginas, noches y horas, no cansancio, salud ni vida personal. Úsalo para prever carga y complétalo preguntando a las personas, con un canal para que puedan decir que no están bien sin consecuencias.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **se amplía el equipo y la semana de guardia sigue igual de mala**. Pasa del escenario A al B. **Síntoma:** las noches por persona y año bajan de 99,0 a 33,0, pero quien está de guardia sigue teniendo semanas con 3 o más noches interrumpidas en el 82,7 % de los casos. **Hipótesis rivales:** (a) el equipo nuevo no tiene la formación; (b) el cambio actúa sobre otra medida. **Prueba:** compara las medidas por semana de guardia entre A y B: son idénticas (8,1 % y 82,7 %). **Causa:** el tamaño del equipo reparte semanas, no páginas. **Corrección:** reducir las páginas recortando el ruido. **Regresión:** una prueba que ejecuta ambos escenarios con la misma semilla y falla si el porcentaje de semanas con tres noches no baja al reducir las alertas ruidosas.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| La guardia sigue agotadora tras ampliar el equipo | Se midió por persona y año, no por semana | Medir las dos y actuar sobre las páginas |
| Despiertan alertas que no piden acción | Páginas sin criterio de accionable | Revisar cada página y bajar o eliminar las que no lo son |
| Dos páginas simultáneas con una sola persona | Sin secundario ni escalamiento | Secundario para periodos de riesgo o escalamiento automático |
| Un incidente se alarga al cambiar de guardia | Relevo sin nota estructurada | Nota de tres campos para todo incidente abierto |
| La sobrecarga se discute sin cifras | Criterios sin escribir | Escribir umbrales y medirlos cada mes |

## Entorno y archivos clave

```text
work/SE-P41-C014/
├── README.md
├── guardia/
│   ├── simulador.py
│   └── criterios.md
├── relevo/
│   └── nota-de-relevo.md
└── evidence/guardia-log.md
```

El `README` declara plataforma, versión de Python, semilla (4141) y comandos. El experimento es `scripts/experiments_part41_amp.py guardias` y usa `random`, `json`, `sys` y `math`; las cifras fueron idénticas en CPython 3.12.9 (Windows 11) y 3.12.3 (Ubuntu bajo WSL2); no se usan tiempos de ejecución como resultado.

## Seguridad, ética y accesibilidad

- una guardia es trabajo y debe compensarse y limitarse según la normativa laboral y los acuerdos de tu organización: este modelo no sustituye ese marco;
- no uses datos de personas reales (horarios de sueño, páginas por persona) para evaluar desempeño: mide la carga del sistema de guardia, no a quienes la hacen;
- ofrece un canal para que las personas digan que no pueden cubrir una guardia, sin penalización;
- no reduzcas el ruido silenciando alertas que protegen datos o seguridad: reclasifícalas con un responsable;
- las notas de relevo y los runbooks deben ser legibles con un lector de pantalla y a las tres de la madrugada: texto claro, pasos numerados y sin depender del color.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «mejora la guardia» suele proponer más personas en la rotación y alertas con mejores textos. Pídele que separe lo que cambia por persona y año de lo que cambia por semana de guardia, que clasifique cada alerta como accionable o ruidosa con su evidencia y que calcule la probabilidad de noches interrumpidas antes y después. Revisa especialmente que no proponga silenciar alertas sin una señal sustituta ni que use datos de personas concretas.

## Transferencia

Traslada el experimento a otro de los dominios persistentes (por ejemplo, un servicio de reservas ficticio): cambia la tasa de páginas accionables, el ruido y el tamaño del equipo y conserva el procedimiento de medir noches, turnos, semanas de guardia y esperas. La transferencia está lograda cuando explicas qué dependía de la uniformidad de las páginas y qué es un principio general sobre reparto y reducción de páginas.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de la diferencia entre carga por persona y año y por semana de guardia |
| corrección | probabilidades, noches y turnos reproducibles |
| diseño | decisión sobre ruido, tamaño del equipo y secundario justificada por las medidas |
| diagnóstico | reproducción de una ampliación que no alivia la semana, con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se midió: salud, concentración horaria de páginas, incidentes largos |
| reproducibilidad | versiones, semilla, comandos, salida y límites declarados |

## Fuentes

- [Google SRE Book: Being On-Call](https://sre.google/sre-book/being-on-call/) — carga de la guardia, incidentes por turno y tamaño del equipo; autoridad: Google (libro técnico, no norma).
- [Google SRE Workbook: On-Call](https://sre.google/workbook/on-call/) — organización y evaluación de una rotación; autoridad: Google (libro técnico, no norma).
- [Google SRE Book: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — páginas accionables y urgentes; autoridad: Google (libro técnico, no norma).
- [Google SRE Book: Eliminating Toil](https://sre.google/sre-book/eliminating-toil/) — carga operativa y tiempo de mejora; autoridad: Google (libro técnico, no norma).
- [Google SRE Workbook: Error Budget Policy](https://sre.google/workbook/error-budget-policy/) — presupuesto y presión de cambios; autoridad: Google (libro técnico, no norma).

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan una guardia real. Todos los enlaces se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron. La cifra de «unos dos incidentes por turno de 12 horas» se atribuye al libro citado; releéla en el capítulo antes de usarla como referencia, y no se citan estudios clínicos sobre sueño porque no se consultaron.

## Límites y siguiente paso

Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió ninguna guardia real ni a ninguna persona; las páginas son uniformes en el tiempo y los criterios de sobrecarga son del autor. El bloque continúa con el taller `SE-P41-C015`, que lleva estas ideas a un diagnóstico con telemetría incompleta, y con el proyecto `SE-P41-C016`.

## Glosario

- **[página](../../../glosario/entradas/p/pagina.md):** aviso que exige atención humana inmediata.
- **[alerta ruidosa](../../../glosario/entradas/a/alerta-ruidosa.md):** página que no pide acción o que se resuelve sola.
- **[noche interrumpida](../../../glosario/entradas/n/noche-interrumpida.md):** noche con al menos una página atendida.
- **[secundario](../../../glosario/entradas/s/secundario.md):** persona que recibe lo que la primaria no puede atender.
- **[relevo](../../../glosario/entradas/r/relevo.md):** traspaso de la guardia con el estado de lo que está abierto.
- **[rotación](../../../glosario/entradas/r/rotacion.md):** orden en que las personas asumen la guardia.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Alerta ruidosa](../../../glosario/entradas/a/alerta-ruidosa.md) · [Noche interrumpida](../../../glosario/entradas/n/noche-interrumpida.md) · [Página](../../../glosario/entradas/p/pagina.md) · [Página accionable](../../../glosario/entradas/p/pagina-accionable.md) · [Relevo](../../../glosario/entradas/r/relevo.md) · [Rotación](../../../glosario/entradas/r/rotacion.md) · [Secundario](../../../glosario/entradas/s/secundario.md).

---

[← SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md) · [↑ Parte 41](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P41-C014.html) · [SE-P41-C015 — Taller: diagnosticar con telemetría incompleta →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/se-p41-c015-taller-diagnosticar-con-telemetria-incompleta/README.md)
