# SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error

[← SE-P41-C012 — Costo y capacidad de la observabilidad](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md) · [↑ Parte 41](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P41-C013.html) · [SE-P41-C014 — Guardias y salud del equipo →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de decidir qué automatizar por molestia o por entusiasmo y de aplicar el presupuesto de error como un freno que se tira cuando ya es tarde. Debes poder calcular el retorno de automatizar una tarea repetitiva con su costo de construcción y de mantenimiento, medir qué estrategia de automatización devuelve horas al equipo y qué política de presupuesto de error reduce incumplimientos sin parar la entrega de valor.

**Por qué aparece aquí.** `SE-P41-C005` enseñó a convertir una promesa en un objetivo, un presupuesto y una política; `SE-P41-C006` a derivar alertas del consumo del presupuesto; `SE-P41-C007` a dimensionar la guardia. Esta clase cierra el círculo de la operación sostenida: el tiempo que consume el trabajo repetitivo es el que no se dedica a mejorar la fiabilidad, y la política es lo que convierte el presupuesto en una decisión de despliegue. Prepara `SE-P41-C014`, que mide el costo humano de la guardia.

**Error conceptual que debe corregir.** Creer que automatizar siempre ahorra tiempo y que una política de presupuesto de error consiste en congelar los despliegues cuando el presupuesto se acabó. La automatización tiene costo de construcción y de mantenimiento y puede devolver menos de lo que cuesta; y una política que solo actúa en el agotamiento llega después del daño.

**Secuencia de aprendizaje.** Antes de ejecutar, predices si automatizar las tareas que más horas consumen devuelve horas en tres años; luego mides cuatro estrategias sobre las mismas 30 tareas sintéticas; después comparas cuatro políticas de presupuesto de error sobre 4 800 ventanas de 28 días por los incumplimientos, los despliegues y los minutos de caída; por último pides a otra persona que cambie un umbral y prediga qué cambia. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación tras una demora; y [Education for Life and Work](https://nap.nationalacademies.org/resource/13398/dbasse_084153.pdf) exige devolución que explique la causa del error.

**Evidencia de aprendizaje.** `toil-log.md` con el inventario de tareas repetitivas con su retorno, las horas de cada estrategia a uno y a tres años, los resultados de cada política de presupuesto de error y una nota que diga qué tarea automatizarías primero en tu propio equipo y qué política escribirías.

**Límite de la conclusión.** Las 30 tareas, sus horas, costos y mantenimientos los sorteó el autor; el equipo de 5 personas, la inversión máxima del 20 % de la capacidad, las tasas de falla de los despliegues (6 % normal, 3 % prudente) y las caídas de infraestructura (0,225 por semana de 12 minutos) son supuestos. El experimento muestra el mecanismo y el orden de las estrategias, no la frecuencia con que ocurre en un equipo real, y no mide el valor de lo que se despliega ni el ánimo de las personas.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [Google SRE Book: Eliminating Toil](https://sre.google/sre-book/eliminating-toil/) | Define el trabajo repetitivo (toil) como manual, repetitivo, automatizable, táctico, sin valor duradero y que crece con el servicio, y propone limitarlo a una fracción del tiempo del equipo. | No dice qué fracción conviene a tu equipo ni demuestra el retorno de ninguna automatización. |
| [Google SRE Workbook: Error Budget Policy](https://sre.google/workbook/error-budget-policy/) | Presenta una política de ejemplo: qué se hace cuando el presupuesto se agota (detener cambios salvo correcciones) y quién decide las excepciones. | No es una política universal ni fija umbrales. |
| [Google SRE Book: Embracing Risk](https://sre.google/sre-book/embracing-risk/) | Presenta el presupuesto de error como forma de equilibrar fiabilidad y velocidad de entrega. | No mide el costo de una caída para tu negocio. |
| [Google SRE Workbook: Implementing SLOs](https://sre.google/workbook/implementing-slos/) | Explica cómo elegir indicadores y ventanas y cómo usar el presupuesto para decidir. | No fija el objetivo de tu servicio. |
| [Google SRE Book: Being On-Call](https://sre.google/sre-book/being-on-call/) | Vincula la carga operativa con el tiempo disponible para mejorar el sistema. | No cuantifica un equipo concreto. |

## Antes de empezar

Recupera `SE-P41-C005` (el presupuesto como minutos o peticiones) y `SE-P41-C007` (la carga de una guardia). La pregunta activa es: **si el equipo dedica un tercio de su semana a tareas que se repiten, ¿qué tareas conviene automatizar primero, y qué haría la política de presupuesto de error cuando la última versión consume la mitad del presupuesto en un día?**

## Prerrequisitos

- Haber completado `SE-P41-C005`, o poder calcular el presupuesto de un objetivo del 99,9 % en una ventana de 28 días (40,32 minutos).
- Haber completado `SE-P41-C007`, o conocer la noción de carga de guardia.
- Conocer despliegues y reversión ([Parte 40](../../part-40-ci-cd-iac-y-platform-engineering/README.md)).
- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar (`random`, `json`, `sys`).

## Problema auténtico

El equipo de la plataforma de entregas pasa cada semana horas en tareas que se repiten: reiniciar un trabajador que se atasca, ampliar un volumen, rotar un certificado, reasignar una cuota, copiar datos para soporte. Cada una «solo lleva diez minutos». Un trimestre decide automatizar y empieza por las que más molestan: tres personas pasan seis semanas construyendo una herramienta para una tarea de media hora al mes, y otra herramienta exige más mantenimiento que la tarea que sustituye. Al mismo tiempo, la versión de un jueves consume 28 minutos del presupuesto de error de 40; el equipo sigue desplegando el viernes porque «aún queda presupuesto», y un segundo despliegue lo agota. La política existía en una página; nadie la aplicó hasta que no quedó nada que proteger.

## Objetivos observables

Al terminar podrás:

1. identificar el trabajo repetitivo con su definición y calcular el retorno de automatizar una tarea con su costo de construcción y mantenimiento;
2. comparar estrategias de automatización por las horas totales a uno y a tres años;
3. escribir una política de presupuesto de error con umbrales, acciones y excepciones, y medir qué cambia sobre incumplimientos, despliegues y minutos de caída;
4. explicar por qué una política que solo congela al agotar el presupuesto actúa tarde;
5. declarar qué no mide un simulador de equipo ni uno de despliegues.

## Mapa conceptual

![Diagrama de flujo con 9 pasos. Recorrido: «Tareas repetitivas»; luego «Retorno neto»; luego «Automatizar o no»; luego «Horas liberadas»; luego «Mejoras de fiabilidad»; luego «Presupuesto de error»; luego «Política de umbrales»; luego «Despliegues: normales, prudentes o congelados»; luego «Incidentes y minutos de caída». Retornos: «Incidentes y minutos de caída» lleva a «Presupuesto de error».](../../../site/assets/figures/mermaid-58f13d8ada.svg)

El mapa se lee de las tareas a las horas y de las horas, por la fiabilidad, al presupuesto; el segundo bucle (despliegue, incidente, presupuesto) es la política. No es un proceso obligatorio: un equipo sin tareas repetitivas relevantes puede centrarse en la política y viceversa.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Definición de trabajo repetitivo | Sin definirlo, cualquier tarea molesta se considera automatizable. | Inventario con las cinco condiciones |
| Retorno de automatizar | Una automatización con mantenimiento alto puede costar más que la tarea. | Plazo de recuperación por tarea |
| Estrategias de automatización | Elegir por molestia, por retorno o todo a la vez tiene resultados distintos. | Horas a uno y a tres años por estrategia |
| Política de presupuesto de error | Convierte el presupuesto en una decisión de despliegue. | Umbrales, acciones y excepciones escritos |
| Congelar tarde o actuar antes | La acción en el agotamiento llega después del daño. | Incumplimientos por política |
| Velocidad frente a fiabilidad | Una política cuesta despliegues; hay que medir cuántos y qué se gana. | Despliegues y minutos de caída por ventana |

## Conceptos y decisiones

### 1. Qué es el trabajo repetitivo y qué no lo es

El libro de SRE de Google describe el trabajo repetitivo (*toil*) con cinco rasgos: es manual, se repite, es automatizable, es táctico (reacciona a un evento en lugar de mejorar el sistema) y no deja valor duradero; además, crece en proporción al tamaño del servicio. Reiniciar el mismo trabajador cada semana cumple los cinco; escribir un runbook o analizar un incidente no, aunque ocupen tiempo. La causa de definirlo es práctica: sin una definición, «trabajo repetitivo» se convierte en «lo que no me gusta». El límite: un rasgo puede ser discutible (una tarea manual por política de seguridad puede no ser automatizable) y el equipo debe acordar el criterio antes de medir.

### 2. Retorno neto y plazo de recuperación

Automatizar cuesta construir (horas, una vez) y mantener (horas por semana, siempre), y ahorra el tiempo de ejecutar la tarea. El retorno neto semanal es lo que ahorra menos lo que mantiene, y el **plazo de recuperación** es el costo de construcción dividido por ese retorno. Una tarea de 2,5 horas semanales con 40 horas de construcción y 0,5 de mantenimiento se recupera en 20 semanas; una de 0,5 horas semanales con 1 de mantenimiento no se recupera nunca, porque el mantenimiento supera lo que ahorra. La causa de que el mantenimiento importe es que una automatización es código con dependencias que cambian. El límite: el cálculo ignora los beneficios no horarios (menos errores humanos, menos interrupciones nocturnas) que a veces justifican automatizar una tarea de plazo largo.

### 3. Estrategias: por molestia, por retorno o todo a la vez

Con una inversión máxima limitada (aquí, el 20 % de la capacidad del equipo), el orden importa. Automatizar **por molestia** (las que más horas quitan por semana, sin mirar el costo) empieza por las que parecen mejores y deja el retorno al azar de lo que cuesten. Automatizar **por retorno neto** ordena por ahorro entre costo y descarta las que no se recuperan. Automatizar **todo desde el principio** consume la inversión en tareas de plazo largo antes de las rentables. La consecuencia, en el modelo, es que las dos primeras estrategias que no filtran por retorno pueden costar más horas totales que no hacer nada. El límite: el equipo real mantiene una lista que cambia, y la estrategia buena es la que se reevalúa cada trimestre, no la que se fija una vez.

### 4. La política de presupuesto de error

Un presupuesto de error (`SE-P41-C005`) es el número de minutos o peticiones fallidas que el objetivo permite; la **política** dice qué se hace según cuánto queda. Una política mínima tiene umbrales (por ejemplo, 50 % consumido y 100 %), acciones (a 50 %: lotes más pequeños y revisión de cada cambio; a 100 %: congelar salvo correcciones de fiabilidad y seguridad) y excepciones (quién puede autorizar un cambio urgente). La causa de escribirla es quitar la decisión del momento: sin ella, cada despliegue se discute con la presión de la fecha. El límite: una política es una hipótesis sobre cómo se comporta el sistema; si la fiabilidad depende sobre todo de la infraestructura, congelar despliegues no la recupera.

### 5. Actuar antes que congelar tarde

El presupuesto se consume por dos vías: las caídas ajenas a los despliegues y las que provocan los despliegues. Una política que solo actúa al agotar el presupuesto corta únicamente lo que ocurre después del agotamiento y el incumplimiento de la ventana ya está consumado. Una política gradual, que reduce el tamaño y el riesgo de los despliegues a mitad del consumo, evita que la ventana llegue al límite. La causa es temporal: el efecto de la política actúa sobre el consumo futuro, no sobre el pasado. El límite: reducir despliegues cuesta entrega de valor, y la política solo es mejor si ese costo es menor que el de los incumplimientos evitados.

### 6. La política también se mide

Una política que no se evalúa se convierte en ritual. Se miden los incumplimientos del objetivo, las semanas congeladas, los despliegues por ventana y los incidentes causados por despliegues. El resultado de la medición se compara con el de no tener política. Si congelar tres de cada diez semanas no baja los incumplimientos, la política cuesta y no protege, y hay que cambiar el umbral o la acción. Esto hace del presupuesto de error una decisión revisada con datos, no una regla fija.

### Cuatro estrategias de automatización

El simulador usa **30 tareas sintéticas** que suman **32,9 horas semanales** (el 16,4 % de la capacidad de un equipo de 5 personas de 40 horas) y una inversión máxima de 40 horas por semana (el 20 %). En **3 años**: **no automatizar** cuesta **5 135 h**; automatizar **por molestia** (las 30 tareas) cuesta **5 498 h** (3 786 de trabajo y 1 712 de inversión); automatizar **por retorno neto** (18 tareas) cuesta **3 441 h** (2 561 y 880); automatizar **todo desde el principio** cuesta **5 709 h** (3 997 y 1 712). El trabajo repetitivo por semana baja de 32,9 h a **15,8 h** con la estrategia por retorno y a **25,2 h** con las otras dos. En el **primer año**, la estrategia por retorno cuesta **1 793 h** frente a **1 711 h** de no automatizar.

```python
def plazo(coste, horas_semana, mantenimiento):
    neto = horas_semana - mantenimiento
    return coste / neto if neto > 0 else None   # semanas hasta recuperar la inversión
```

![Barras con las horas de un equipo de cinco personas en tres años entre trabajo repetitivo e inversión: 5 135 sin automatizar, 5 498 automatizando por molestia, 3 441 por retorno neto y 5 709 automatizándolo todo desde el principio.](../../../content/part-41/figures/se-p41-c013-horas-segun-la-estrategia-de-automatizacion.svg)

**Cómo leer la figura.** Cada barra suma, para una estrategia, las horas de trabajo repetitivo y las invertidas en automatizar durante tres años. Dos estrategias salen peores que no hacer nada, porque automatizan tareas cuyo costo y mantenimiento superan lo que ahorran. **Dónde deja de valer:** las horas, costos y mantenimientos son sorteados por el autor; el efecto en el ánimo y en los errores humanos no entra, y una estrategia real se reevalúa cada trimestre.

![Barras agrupadas con las horas acumuladas a uno y a tres años para cuatro estrategias: la de retorno neto cuesta 1 793 el primer año frente a 1 711 de no automatizar y 3 441 a tres años frente a 5 135.](../../../content/part-41/figures/se-p41-c013-horas-a-uno-y-a-tres-anos.svg)

**Cómo leer la figura.** Cada grupo compara el primer año con el acumulado de tres para una misma estrategia. Automatizar cuesta horas al principio y las devuelve después: la estrategia por retorno tarda poco más de un año en alcanzar a la de no hacer nada. **Dónde deja de valer:** el horizonte de tres años y la inversión máxima del 20 % son supuestos; con una rotación alta del equipo, el retorno puede no llegar.

### Cuatro políticas de presupuesto de error

El simulador recorre **4 800 ventanas** de 28 días (400 años) con un objetivo del 99,9 % (40,32 minutos de presupuesto por ventana). Cada semana puede haber caídas de infraestructura (0,225 por semana, 12 minutos de media) y despliegues: 5 normales con un 6 % de fallas de 18 minutos de media, o 3 prudentes con un 3 %. **Sin política**: **32,5 %** de las ventanas incumple, **20,0** despliegues y **33,3** minutos de caída por ventana. **Congelar al agotar**: **31,5 %**, **17,51** despliegues, **29,8** minutos y **12,5 %** de semanas congeladas. **Congelar al 80 %**: **28,6 %**, **16,61**, **29,3** y **16,9 %**. **Prudente al 50 % y congelar al 100 %**: **26,2 %**, **16,54**, **28,0** y **10,9 %**.

![Barras agrupadas con el porcentaje de ventanas de 28 días que incumplen un objetivo del 99,9 por ciento y el de semanas congeladas: sin política 32,5 y 0; congelar al agotar 31,5 y 12,5; congelar al 80 por ciento 28,6 y 16,9; prudente al 50 y congelar al 100, 26,2 y 10,9.](../../../content/part-41/figures/se-p41-c013-ventanas-incumplidas-segun-la-politica.svg)

**Cómo leer la figura.** Cada grupo es una política: la barra roja es el porcentaje de ventanas que incumplen el objetivo y la dorada, el de semanas con despliegues congelados. Congelar solo al agotar baja el incumplimiento un punto (32,5 a 31,5) porque el daño ya se ha producido; la política gradual lo baja 6,3 puntos y congela menos semanas que la del 80 %. **Dónde deja de valer:** las caídas de infraestructura no dependen de los despliegues y fijan un suelo; las tasas de falla son supuestos y cualquier cambio en ellas mueve los porcentajes.

![Barras agrupadas con los despliegues y los minutos de caída por ventana de 28 días: sin política 20,0 despliegues y 33,3 minutos; congelar al agotar 17,51 y 29,8; congelar al 80 por ciento 16,61 y 29,3; prudente y congelar 16,54 y 28,0.](../../../content/part-41/figures/se-p41-c013-velocidad-y-caida-segun-la-politica.svg)

**Cómo leer la figura.** Cada grupo muestra el precio de la política en despliegues (teal) y lo que se gana en minutos de caída (rojo). La política gradual cuesta 3,5 despliegues por ventana (el 17 %) y recupera 5,3 minutos de caída; aun así, el objetivo de 40,32 minutos queda superado en una ventana de cada cuatro. **Dónde deja de valer:** cada despliegue cuenta como una unidad de velocidad sin medir el valor de lo desplegado, y 28 minutos de caída medios dependen de los supuestos de infraestructura.

## Definiciones de trabajo

- **[trabajo repetitivo (toil)](../../../glosario/entradas/t/trabajo-repetitivo.md):** trabajo operativo manual, repetido, automatizable, táctico y sin valor duradero que crece con el servicio.
- **[retorno neto](../../../glosario/entradas/r/retorno-neto.md):** horas semanales que ahorra una automatización menos las que cuesta mantenerla.
- **[plazo de recuperación](../../../glosario/entradas/p/plazo-de-recuperacion.md):** semanas necesarias para que el retorno neto iguale el costo de construcción.
- **[política de presupuesto de error](../../../glosario/entradas/p/politica-de-presupuesto-de-error.md):** reglas escritas que ligan lo que queda del presupuesto con las acciones sobre los despliegues.
- **[lote prudente](../../../glosario/entradas/l/lote-prudente.md):** despliegue de menor tamaño y mayor revisión que se usa cuando el presupuesto está a medio consumir.

Las definiciones son operativas para la API de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El fragmento calcula el plazo de recuperación de tres tareas. Antes de ejecutarlo, predice cuál no se recupera nunca.

```python
def plazo(coste, horas_semana, mantenimiento):
    neto = horas_semana - mantenimiento
    return coste / neto if neto > 0 else None

print(plazo(40, 2.5, 0.5))     # reiniciar un trabajador cada semana
print(plazo(80, 0.5, 1.0))     # tarea de media hora con una herramienta que exige más mantenimiento
print(plazo(16, 1.0, 0.25))    # rotar un certificado
```

Resultado: imprime `20.0`, `None` y `21.333333333333332`. La primera se recupera en 20 semanas; la segunda no, porque la herramienta cuesta más de mantener que la tarea; la tercera, en unas 21 semanas. Es la decisión del problema auténtico reducida a cinco líneas.

## Ejemplo profesional

El equipo mantiene una hoja con cada tarea repetitiva, sus horas semanales, el costo estimado de automatizarla y el mantenimiento esperado, y recalcula los plazos cada trimestre; automatiza por plazo ascendente hasta agotar un 20 % de su capacidad y descarta las que no se recuperan. Su política de presupuesto de error tiene dos umbrales: al 50 % consumido, los despliegues pasan a lotes pequeños con revisión y una prueba de reversión, y al 100 % se congela todo salvo correcciones de fiabilidad y seguridad, con una excepción firmada por la persona responsable del producto. Cada trimestre compara incumplimientos, despliegues y minutos de caída con los del anterior. Compara esta organización con la original en tres casos: una herramienta que cuesta más de mantener que la tarea, un despliegue del jueves que consume el 70 % del presupuesto y un viernes con una corrección de seguridad urgente.

## Práctica guiada

1. Predice si automatizar por molestia devuelve horas en tres años; ejecuta `python scripts/experiments_part41_amp.py toil`.
2. Calcula a mano el plazo de recuperación de cinco tareas de tu equipo con su costo y su mantenimiento.
3. Cambia la inversión máxima del 20 % al 10 % y explica cómo cambian las horas de la estrategia por retorno.
4. Escribe una política de presupuesto de error con dos umbrales, sus acciones y su excepción.
5. Cambia la tasa de falla de los despliegues prudentes del 3 % al 5 % y explica cuántos incumplimientos se pierden.
6. Calcula el costo de una semana congelada en despliegues y compáralo con los minutos de caída que evita.
7. Entrega `toil-log.md` y pide a otra persona que cambie un umbral y prediga el efecto.

## Ejercicios

1. **Inventario:** lista diez tareas de tu equipo y marca cuáles cumplen las cinco condiciones del trabajo repetitivo.
2. **Retorno:** calcula el plazo de recuperación de tres tareas e indica cuál no automatizarías y por qué.
3. **Política:** escribe una política de dos umbrales con acción y excepción para un objetivo del 99,95 % en 28 días y calcula el presupuesto en minutos.
4. **Crítica:** explica con el experimento por qué congelar solo al agotar el presupuesto apenas baja los incumplimientos.

## Reto verificable

Entrega `toil-log.md` con el inventario de tareas y su retorno, las horas a uno y a tres años de cada estrategia, los resultados de cada política y una política propia con sus umbrales. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede indicar qué tarea no automatizar y qué umbral mover. No se aprueba por automatizar mucho: debe mostrarse el retorno de cada decisión.

## Caso conductor

La plataforma ya tiene objetivo, alertas, guardia y paquete operativo (`SE-P41-C005` a `SE-P41-C007`, `SE-P41-C016`). Ahora decide en qué gasta el tiempo y cuándo detiene los despliegues. Recupera `SE-P41-C015`: el taller presupone un equipo con tiempo para investigar; esta clase explica cómo se consigue ese tiempo y qué hace la política mientras tanto. Cambia después una sola decisión, el umbral de la política prudente del 50 % al 30 %, y observa cuántas ventanas dejan de incumplir y cuántos despliegues se pierden.

## Preguntas frecuentes

### ¿Qué fracción del tiempo debe ser trabajo repetitivo?

El libro de SRE propone un límite del 50 % para los equipos de SRE de Google; no es una cifra para cualquier equipo. En el modelo es el 16,4 %; lo útil es medirlo, ponerle un tope y vigilar la tendencia.

### ¿Un presupuesto agotado siempre exige congelar?

No necesariamente: la política puede permitir correcciones de fiabilidad y seguridad y exigir una aprobación para el resto. Lo que debe quedar escrito es quién decide la excepción y con qué criterio, antes de necesitarla.

### ¿Y si los incumplimientos vienen de la infraestructura y no de mis despliegues?

Entonces la política de despliegues tiene un suelo, como se ve en el modelo: no se baja del 26,2 %. La acción adecuada es sobre la causa (dependencias, capacidad, redundancia) y el presupuesto sirve para priorizarla.

### ¿Cómo se evita que la política frene la entrega de valor?

Midiendo lo que cuesta: despliegues perdidos y semanas congeladas frente a minutos de caída evitados. La política gradual de este modelo pierde un 17 % de despliegues; el equipo decide si ese precio compensa.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **una política que congela y no protege**. Activa la política «congelar al agotar» y compárala con no tener política. **Síntoma:** el 12,5 % de las semanas queda congelado y el incumplimiento solo baja de 32,5 % a 31,5 %. **Hipótesis rivales:** (a) la política no funciona; (b) actúa tarde. **Prueba:** cambia el umbral al 80 % (28,6 %) y a un esquema gradual (26,2 %). **Causa:** el consumo previo al umbral ya es parte del incumplimiento. **Corrección:** umbral intermedio con lotes prudentes. **Regresión:** una prueba que ejecuta las políticas sobre la misma semilla y falla si la gradual no reduce el incumplimiento respecto a la de congelar al agotar.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| La automatización cuesta más que la tarea | No se contó el mantenimiento | Calcular el plazo de recuperación con mantenimiento |
| Se automatiza lo que más molesta | Orden por molestia, no por retorno | Ordenar por retorno neto y descartar lo que no se recupera |
| La política se discute en cada despliegue | Umbrales y excepciones sin escribir | Escribir la política antes de necesitarla |
| Se congela y el objetivo se incumple igual | Acción en el agotamiento, tarde | Umbral intermedio con lotes prudentes |
| El equipo vive de apagar incendios | Trabajo repetitivo sin límite | Fijar un tope y vigilar su tendencia |

## Entorno y archivos clave

```text
work/SE-P41-C013/
├── README.md
├── toil/
│   ├── tareas.csv
│   └── retorno.py
├── politica/
│   └── presupuesto-de-error.md
└── evidence/toil-log.md
```

El `README` declara plataforma, versión de Python, semillas (4121 y 4131) y comandos. El experimento es `scripts/experiments_part41_amp.py toil` y usa `random`, `json` y `sys`; las cifras fueron idénticas en CPython 3.12.9 (Windows 11) y 3.12.3 (Ubuntu bajo WSL2); no se usan tiempos de ejecución como resultado.

## Seguridad, ética y accesibilidad

- una excepción a un congelamiento por seguridad debe quedar registrada con quién la autorizó y por qué;
- la presión por no congelar no debe llevar a ocultar o reclasificar incidentes para no consumir presupuesto;
- automatizar una tarea con permisos amplios amplía la superficie de ataque: aplica mínimo privilegio y revisión al código de la automatización;
- no uses datos personales de personas del equipo para medir la carga; trabaja con tareas y horas agregadas;
- escribe la política en un documento con texto claro y tablas, no solo en un diagrama, para que sea legible con un lector de pantalla.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «automatiza las tareas repetitivas del equipo» suele generar scripts para las tareas que se describen y declarar la mejora. Pídele que calcule primero el plazo de recuperación de cada tarea con su mantenimiento, que descarte las que no se recuperan y que escriba una prueba para cada automatización. Cuando le pidas una política de presupuesto de error, exige umbrales intermedios, acciones concretas y una excepción con responsable. Revisa especialmente que el agente no reduzca el presupuesto cambiando la definición de lo que cuenta como falla.

## Transferencia

Traslada el experimento a otro de los dominios persistentes (por ejemplo, un servicio de reservas ficticio): cambia las tareas, los costos y las tasas de falla y conserva el procedimiento de comparar estrategias de automatización por horas y políticas de presupuesto por incumplimientos y despliegues. La transferencia está lograda cuando explicas qué dependía de las 30 tareas sorteadas y qué es un principio general del retorno y de la política temprana.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de por qué el mantenimiento puede anular una automatización y por qué actuar antes supera a congelar tarde |
| corrección | horas, incumplimientos y despliegues reproducibles |
| diseño | estrategia y política justificadas por sus costos y por lo que protegen |
| diagnóstico | reproducción de una política que congela y no protege con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se midió: valor de lo desplegado, ánimo, tareas reales |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- [Google SRE Book: Eliminating Toil](https://sre.google/sre-book/eliminating-toil/) — definición y límite del trabajo repetitivo; autoridad: Google (libro técnico, no norma).
- [Google SRE Workbook: Error Budget Policy](https://sre.google/workbook/error-budget-policy/) — política de ejemplo con acciones al agotar el presupuesto; autoridad: Google (libro técnico, no norma).
- [Google SRE Book: Embracing Risk](https://sre.google/sre-book/embracing-risk/) — presupuesto de error como equilibrio entre fiabilidad y velocidad; autoridad: Google (libro técnico, no norma).
- [Google SRE Workbook: Implementing SLOs](https://sre.google/workbook/implementing-slos/) — indicadores, ventanas y decisiones con el presupuesto; autoridad: Google (libro técnico, no norma).
- [Google SRE Book: Being On-Call](https://sre.google/sre-book/being-on-call/) — carga operativa y tiempo para mejorar; autoridad: Google (libro técnico, no norma).

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un equipo real. Todos los enlaces se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron. La cifra de «50 % como límite» se atribuye al libro citado; releéla en el capítulo antes de usarla como referencia de tu equipo.

## Límites y siguiente paso

Se ejecutaron dos simuladores con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió ningún equipo ni ningún despliegue reales; las tareas, los costos y las tasas de falla son supuestos del autor, y las políticas se compararon sobre la misma semilla. El bloque continúa con `SE-P41-C014`, que mide el costo humano de la guardia, y después con el taller `SE-P41-C015`.

## Glosario

- **[trabajo repetitivo (toil)](../../../glosario/entradas/t/trabajo-repetitivo.md):** trabajo operativo manual, repetido y sin valor duradero que crece con el servicio.
- **[retorno neto](../../../glosario/entradas/r/retorno-neto.md):** horas ahorradas por una automatización menos las de su mantenimiento.
- **[plazo de recuperación](../../../glosario/entradas/p/plazo-de-recuperacion.md):** semanas hasta que el retorno iguala el costo de construcción.
- **[política de presupuesto de error](../../../glosario/entradas/p/politica-de-presupuesto-de-error.md):** reglas que ligan el presupuesto restante con acciones sobre los despliegues.
- **[congelamiento](../../../glosario/entradas/c/congelamiento.md):** detención de los despliegues no urgentes mientras el presupuesto está agotado.
- **[lote prudente](../../../glosario/entradas/l/lote-prudente.md):** despliegue de menor tamaño y mayor revisión usado con el presupuesto a medio consumir.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Congelamiento](../../../glosario/entradas/c/congelamiento.md) · [Lote prudente](../../../glosario/entradas/l/lote-prudente.md) · [Plazo de recuperación](../../../glosario/entradas/p/plazo-de-recuperacion.md) · [Política de presupuesto de error](../../../glosario/entradas/p/politica-de-presupuesto-de-error.md) · [Retorno neto](../../../glosario/entradas/r/retorno-neto.md) · [Trabajo repetitivo](../../../glosario/entradas/t/trabajo-repetitivo.md).

---

[← SE-P41-C012 — Costo y capacidad de la observabilidad](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md) · [↑ Parte 41](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P41-C013.html) · [SE-P41-C014 — Guardias y salud del equipo →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md)
