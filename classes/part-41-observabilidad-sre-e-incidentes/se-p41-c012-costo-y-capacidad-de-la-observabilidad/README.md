# SE-P41-C012 — Costo y capacidad de la observabilidad

[← SE-P41-C011 — OpenTelemetry en la práctica](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md) · [↑ Parte 41](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P41-C012.html) · [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de tratar la telemetría como un bien gratuito que siempre conviene aumentar y la trates como un presupuesto: series, bytes, retención y muestreo se pueden calcular antes de desplegar, y cada recorte tiene un precio en incidentes que dejan de ser detectables. Debes poder estimar el volumen de una métrica a partir de sus etiquetas, decidir qué agregación conserva los picos que importan y comparar políticas de muestreo de registros por lo que ven y por lo que cuestan.

**Por qué aparece aquí.** `SE-P41-C003` enseñó que las dimensiones multiplican las series y `SE-P41-C011` mostró que cada atributo y cada span cuestan. Esta clase pone cifras de bytes a esas ideas y responde a la pregunta que sigue en toda organización cuando llega la factura: qué recortar sin quedarse ciego. Prepara `SE-P41-C013`, donde el tiempo de las personas es el recurso escaso, y el taller de `SE-P41-C015`, que trabaja con datos que ya faltan.

**Error conceptual que debe corregir.** Creer que el costo de la observabilidad crece con el tráfico. En las métricas crece con el producto de las cardinalidades de las etiquetas, que no depende del tráfico; y en los registros el recorte uniforme reduce el costo y la capacidad de diagnóstico en la misma proporción, mientras que un recorte selectivo conserva lo que importa a un costo mucho menor.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántos gigabytes ocupa una métrica cuando se le añade el identificador de estudiante; luego calculas las series y los bytes de cinco diseños de etiquetas; después mides cuántos picos sobreviven a tres agregaciones; por último comparas cuatro políticas de muestreo de registros por los incidentes que dejan detectables y por sus megabytes por hora. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación tras una demora; y [Education for Life and Work](https://nap.nationalacademies.org/resource/13398/dbasse_084153.pdf) exige devolución que explique la causa del error.

**Evidencia de aprendizaje.** `costo-log.md` con la tabla de series y bytes por diseño de etiquetas, los picos visibles por agregación, los incidentes detectables y los megabytes por hora de cada política, y una nota que diga qué recortarías primero en tu propio servicio y qué incidente dejaría de ser detectable.

**Límite de la conclusión.** Los bytes por muestra (2), por registro (400), la duración de los picos, el tamaño del incidente (200 000 eventos) y el umbral de detección (20 eventos relevantes) son supuestos del autor. Los precios de un proveedor real, la memoria del índice de series y la compresión de una base concreta cambian las cifras absolutas; lo que el experimento muestra es la forma de las curvas y el orden de magnitud.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [Prometheus: prácticas de instrumentación](https://prometheus.io/docs/practices/instrumentation/) | Recomienda no usar etiquetas de alta cardinalidad (identificadores de usuario, direcciones) y advierte de que cada combinación de valores es una serie nueva. | No fija un número máximo de series. |
| [Prometheus: nombres y etiquetas](https://prometheus.io/docs/practices/naming/) | Explica que cada conjunto único de etiquetas es una serie temporal distinta y que conviene mantenerlas acotadas. | No dice cuánto cuesta una serie en tu almacén. |
| [Google SRE Book: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) | Recomienda medir con pocas señales útiles y advierte de que un sistema de monitoreo complejo es frágil y costoso de mantener. | No cuantifica el costo de ningún sistema concreto. |
| [OpenTelemetry: muestreo](https://opentelemetry.io/docs/concepts/sampling/) | Presenta el muestreo como la forma de reducir el volumen conservando datos representativos o los más valiosos. | No fija porcentajes. |
| [OpenTelemetry Collector](https://opentelemetry.io/docs/collector/) | Describe procesadores que filtran, agrupan o muestrean datos antes de exportarlos. | No mide el costo de operarlo. |
| [Google SRE Workbook: Implementing SLOs](https://sre.google/workbook/implementing-slos/) | Presenta agregar medidas y elegir la ventana como decisiones que condicionan lo que un objetivo ve. | No dice qué agregación usar para los registros. |

## Antes de empezar

Recupera `SE-P41-C003` (series como producto de cardinalidades) y `SE-P41-C011` (muestreo de cabeza y de cola). La pregunta activa es: **si el presupuesto de observabilidad se recorta a la mitad el lunes, ¿qué incidentes de los últimos seis meses dejarías de ver, y cómo lo sabrías antes de recortar?**

## Prerrequisitos

- Haber completado `SE-P41-C003`, o poder calcular el número de series como producto de cardinalidades.
- Haber completado `SE-P41-C011`, o poder explicar la diferencia entre muestreo de cabeza y de cola.
- Saber qué es una agregación por media y por máximo, y una ventana de tiempo.
- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar (`random`, `json`, `sys`, `math`).

## Problema auténtico

La API de entregas lleva un año ganando etiquetas: ruta, método y estado primero; luego el pod, para depurar; luego el curso, porque soporte lo pidió; un día, el identificador de estudiante, «solo para una investigación». La factura mensual se triplica y finanzas pide recortar. El primer recorte es el más fácil: guardar un registro de cada cien. Dos semanas después, un cliente pequeño reporta que sus entregas fallan desde hace tres días y nadie puede demostrarlo: los registros que había sobre su cuenta se descartaron al azar. Un tercer recorte, pasar la retención de las métricas de 15 segundos a promedios por hora, hizo invisibles los picos de dos minutos que antes disparaban la alerta. Los tres recortes ahorraron dinero y ninguno se evaluó por lo que dejaba de ver.

## Objetivos observables

Al terminar podrás:

1. calcular las series y los bytes de una métrica a partir de sus etiquetas y su intervalo de muestreo;
2. medir cuántos picos conserva una agregación y justificar cuándo guardar máximos además de medias;
3. comparar políticas de muestreo de registros por los incidentes que dejan detectables y por su costo en megabytes por hora;
4. reconocer qué incidentes ninguna política de muestreo recupera y qué señal complementaria los cubre;
5. declarar qué supuestos de costo son propios del autor y cuáles hay que medir en tu almacén.

## Mapa conceptual

![Diagrama de flujo con 10 pasos. Recorrido: «Etiquetas y atributos», «Intervalo y agregación» y «Registros»; luego «Series», «Picos visibles» y «Muestreo selectivo»; luego «Bytes por día y memoria» y «Incidentes detectables»; luego «Presupuesto»; luego «Qué recortar y qué dejar de ver».](../../../site/assets/figures/mermaid-b421af0c21.svg)

El mapa se lee de las decisiones de diseño (etiquetas, intervalo, muestreo) a la columna de presupuesto, que es donde se compara el costo con lo que se deja de ver. No es un proceso obligatorio: un servicio pequeño con pocas series puede no necesitar recortar nada.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Series y bytes | El costo de una métrica es el producto de sus etiquetas, no su tráfico. | Series y gigabytes de cinco diseños |
| Retención y agregación | La media oculta lo corto; el máximo lo conserva a otro costo. | Picos visibles por agregación |
| Muestreo de registros | El recorte uniforme pierde lo raro; el selectivo conserva lo malo. | Incidentes detectables por política |
| Incidentes que ningún muestreo ve | Un resultado incorrecto sin error ni lentitud solo se ve con una señal de negocio. | Tipo de incidente no detectado y señal que lo cubriría |
| Capacidad y memoria | El índice de series y el ingreso de datos tienen límites propios. | Cálculo de memoria y de tasa de ingreso |
| Costo como decisión explícita | Recortar sin medir lo que se pierde traslada el costo al próximo incidente. | Tabla de incidentes pasados y señal que los detectó |

## Conceptos y decisiones

### 1. Una serie es una combinación de etiquetas

Una métrica con etiquetas no es una serie, es una familia de ellas: cada combinación distinta de valores crea una serie temporal con sus propias muestras. Por eso el costo se calcula multiplicando las cardinalidades (12 rutas por 4 métodos por 5 estados son 240 series) y no sumándolas. Añadir una etiqueta de 40 valores multiplica por 40. La causa es que el almacén guarda cada serie con su propio índice y sus propias muestras. El límite: este cálculo es el máximo; no todas las combinaciones aparecen en el tráfico real, y una etiqueta que depende de otra (el pod depende del servicio) multiplica menos.

### 2. De series a bytes

El costo de almacenar una serie es lineal en el número de muestras: una muestra cada 15 segundos son 5 760 al día y, con 2 bytes por muestra comprimida, 11 520 bytes por serie y día. Multiplicado por el número de series y por los días de retención da el disco. Pero el disco suele ser la parte menor: cada serie activa ocupa además memoria en el índice del almacén, y esa memoria limita cuántas series admite un servidor. La consecuencia práctica es que el recorte más eficaz no es reducir la retención sino reducir las series. El límite: los 2 bytes por muestra son un supuesto; una base distinta puede ocupar el doble o la mitad.

### 3. Retención y agregación: lo que la media esconde

Para no guardar todo para siempre, las muestras antiguas se reemplazan por agregados (una por minuto, una por hora). Si el agregado es la media, un pico corto se diluye con el resto de la ventana: un pico de 30 segundos de cuatro veces la línea base, promediado en una ventana de 5 minutos, queda por debajo de un umbral de tres veces. La causa es aritmética: la media de la ventana pondera el pico por su fracción. Guardar además el máximo y algunos percentiles conserva los picos a un costo de dos o tres series por métrica en lugar de una. El límite: el máximo no dice cuánto duró ni cuántas veces ocurrió; para eso están las trazas y los registros.

### 4. Muestreo de registros: uniforme o selectivo

Un registro por incidente suele costar más que una muestra de métrica, y los registros dominan la factura. El muestreo **uniforme** descarta cada evento con la misma probabilidad, y por eso un incidente que genera pocos eventos relevantes (un cliente pequeño, un error raro) deja menos evidencia que el mínimo que hace falta para detectarlo. El muestreo **selectivo** decide por la clase del evento: conserva todos los errores y todas las lentitudes, y muestrea el resto con una fracción pequeña. Cuesta algo más y conserva lo que un diagnóstico necesita. La causa de la diferencia es que los eventos relevantes para un incidente son una fracción mínima del total, y el muestreo uniforme los reduce con la misma proporción que al ruido. El límite: la política selectiva exige clasificar el evento antes de guardarlo y esa clasificación puede fallar.

### 5. Lo que ningún muestreo recupera

Hay incidentes que no producen error ni lentitud: un cálculo que devuelve un resultado incorrecto, una nota que se guarda con el peso equivocado. Los eventos relevantes son iguales a los normales y ninguna política que decida por la clase del evento los conserva. Solo se ven con una señal propia del negocio (una comprobación de coherencia, una reconciliación periódica, una prueba sintética con resultado esperado) o guardando todo. La decisión es explícita: qué incidentes se aceptan como no detectables por registros y cuál es la señal que los cubre. El límite: añadir esa señal tiene su propio costo y es otra decisión de presupuesto.

### 6. El costo como decisión que se revisa

El presupuesto de observabilidad no se fija una vez. Cada trimestre se puede comparar lo gastado con lo que ayudó a detectar: qué señales aparecieron en el diagnóstico de los últimos incidentes y cuáles nunca se consultaron. Una etiqueta que nadie ha usado en seis meses es una candidata a eliminarse; una señal que detectó dos incidentes es una candidata a protegerse. Esto hace de la observabilidad un servicio con un propietario, un costo y un resultado, igual que cualquier otro.

### Series y gigabytes por diseño de etiquetas

El experimento calcula, para una métrica muestreada cada 15 segundos con 2 bytes por muestra (11 520 bytes por serie y día), cinco diseños de etiquetas. **Ruta, método y estado**: **240** series y **0,04 GB** en 15 días. Con el **pod** (40 valores): **9 600** series y **1,66 GB**. Con el **curso** (300): **72 000** y **12,44 GB**. Con **pod y curso**: **2 880 000** series y **497,66 GB**. Con el **identificador de estudiante** (20 000): **4 800 000** series y **829,44 GB**, es decir, **55,296 GB** por día.

```python
import math
etiquetas = [12, 4, 5]                          # ruta, método, estado
series = math.prod(etiquetas)                   # 240
print(series, series * 5760 * 2 / 1e6, "MB/día")
print(math.prod(etiquetas + [20000]) * 5760 * 2 / 1e9, "GB/día")   # con el estudiante
```

![Barras con los gigabytes que ocupa en 15 días una métrica según sus etiquetas: 0,04 con ruta, método y estado; 1,66 con el pod; 12,44 con el curso; 497,66 con pod y curso; 829,44 con el identificador de estudiante.](../../../content/part-41/figures/se-p41-c012-gigabytes-segun-las-etiquetas.svg)

**Cómo leer la figura.** Cada barra es el almacenamiento en 15 días de la misma métrica con un diseño de etiquetas distinto. Las dos barras últimas son las de la factura: añadir una etiqueta de 20 000 valores a una de 240 series multiplica el costo por 20 000. **Dónde deja de valer:** los 2 bytes por muestra son un supuesto de buena compresión, el producto es el máximo posible y la memoria del índice, que suele pesar más que el disco, no se modeló.

### Picos que sobreviven a la agregación

Se generan **400** picos sintéticos de entre 30 segundos y 30 minutos y de entre 4 y 10 veces la línea base, y se cuenta cuántos siguen superando el umbral de alerta (3 veces la base) tras guardar solo la media. Con las **muestras de 15 segundos** se ven **400**; con la **media por minuto**, **371**; con la **media por 5 minutos**, **218**; con la **media por hora**, **53**.

![Barras con los picos de 400 que superan el umbral tras agregar con la media: 400 con muestras de 15 segundos, 371 con la media por minuto, 218 con la media por cinco minutos y 53 con la media por hora.](../../../content/part-41/figures/se-p41-c012-picos-visibles-segun-la-agregacion.svg)

**Cómo leer la figura.** Cada barra cuenta, de 400 picos, los que conservan una media por encima del umbral con esa ventana. La caída es monótona: cuanto más larga la ventana, más pico se diluye; con la hora quedan 53 de 400, el 13 %. **Dónde deja de valer:** las duraciones, las alturas y el umbral son supuestos del autor, y guardar también el máximo daría otro resultado que no se midió.

### Incidentes detectables según el muestreo de registros

Se simulan **100 incidentes** de cada uno de cinco tipos, cada uno de 200 000 eventos, y se considera detectable el que deja al menos 20 eventos relevantes guardados. **Sin muestreo**, los cinco tipos se detectan 100 de 100 veces y cuestan **400 MB por hora**. El muestreo **uniforme al 1 %** (**4 MB** por hora) solo detecta la caída total (100 de 100); no detecta la falla de un cliente pequeño del 0,4 %, el error raro del 0,05 %, la degradación de latencia ni el resultado incorrecto (0 de 100). Con **errores completos y 1 % del resto** (**8 MB** por hora) se detectan, además, la falla del cliente pequeño y el error raro (100 de 100), pero no la latencia ni el resultado incorrecto. Con **errores y lentas completos y 0,1 % del resto** (**12,4 MB** por hora) se detecta también la degradación de latencia; el **resultado incorrecto** sigue en 0 de 100.

![Barras agrupadas con los incidentes detectables de 100 por tipo según la política: sin muestreo detecta todos; el uniforme al 1 por ciento solo la caída total; errores completos añade el cliente pequeño y el error raro; errores y lentas completos añade la latencia; el resultado incorrecto solo se detecta sin muestreo.](../../../content/part-41/figures/se-p41-c012-incidentes-detectables-segun-el-muestreo.svg)

**Cómo leer la figura.** Cada grupo es un tipo de incidente y cada barra, una política; la longitud es cuántos de 100 incidentes dejan al menos 20 eventos relevantes. La política de 12,4 MB por hora cuesta el 3,1 % de la de 400 MB y detecta cuatro tipos de cinco; la uniforme cuesta el 1 % y detecta uno. **Dónde deja de valer:** 200 000 eventos por incidente, 20 eventos como umbral y las proporciones de errores y lentas son supuestos; con otro umbral las barras cambian de tipo, no de orden.

## Definiciones de trabajo

- **[serie temporal](../../../glosario/entradas/s/serie-temporal.md):** secuencia de muestras de una métrica para una combinación concreta de etiquetas.
- **[cardinalidad](../../../glosario/entradas/c/cardinalidad.md):** número de valores distintos de una etiqueta o de una combinación de ellas.
- **[retención](../../../glosario/entradas/r/retencion.md):** tiempo durante el que se conservan los datos y con qué resolución.
- **[muestreo selectivo](../../../glosario/entradas/m/muestreo-selectivo.md):** descartar eventos con una probabilidad que depende de su clase (error, lenta, normal).
- **[evento relevante](../../../glosario/entradas/e/evento-relevante.md):** evento que prueba un incidente concreto y que hace falta para detectarlo.

Las definiciones son operativas para la API de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El fragmento calcula las series y los bytes de una métrica antes y después de añadir una etiqueta. Antes de ejecutarlo, predice cuántos gigabytes por día cuesta la última.

```python
import math

etiquetas = [12, 4, 5]                      # ruta, método, estado
muestras_dia = 86400 // 15                  # una muestra cada 15 s
bytes_serie_dia = muestras_dia * 2          # 2 bytes por muestra comprimida

base = math.prod(etiquetas)
con_estudiante = math.prod(etiquetas + [20000])
print(base, round(base * bytes_serie_dia / 1e6, 4), "MB/día")
print(con_estudiante, round(con_estudiante * bytes_serie_dia / 1e9, 3), "GB/día")
```

Resultado: la primera línea imprime `240 2.7648 MB/día` y la segunda, `4800000 55.296 GB/día`. Una etiqueta de 20 000 valores convierte una métrica de menos de tres megabytes diarios en una de 55 gigabytes diarios: es el defecto del problema auténtico, reducido a seis líneas.

## Ejemplo profesional

La plataforma fija una regla: toda métrica nueva declara sus etiquetas y su número máximo de series, y una revisión rechaza las que superan 10 000. Los identificadores de estudiante y de entrega van a los registros y a las trazas, no a las métricas. Las métricas guardan media, máximo y p99 por minuto durante 15 días y solo medias por hora después. Los registros usan muestreo selectivo (todo error, toda petición de más de un segundo y el 0,1 % del resto) y una comprobación de coherencia periódica de las calificaciones cubre los resultados incorrectos que ningún registro ve. Compara esta organización con la original en tres casos: un cliente pequeño que falla, un pico de dos minutos y una nueva etiqueta pedida por soporte.

## Práctica guiada

1. Predice cuántos gigabytes ocupa en 15 días la métrica con el identificador de estudiante; ejecuta `python scripts/experiments_part41_amp.py costo`.
2. Calcula a mano las series de los cinco diseños y compáralas con el experimento.
3. Cambia el intervalo de muestreo de 15 a 60 segundos y recalcula los bytes; explica qué picos dejas de ver.
4. Añade el máximo y el p99 a cada serie y calcula el nuevo costo de la retención de 15 días.
5. Diseña una política de muestreo de registros para tu servicio y calcula sus megabytes por hora y los incidentes que dejaría sin detectar.
6. Escribe una señal de negocio que detecte el tipo de incidente que ningún muestreo ve y calcula su costo.
7. Entrega `costo-log.md` y pide a otra persona que elija qué recortar primero con tus cifras.

## Ejercicios

1. **Series:** para una métrica de tu servicio, lista las etiquetas, sus valores posibles y calcula el máximo de series y los bytes por día.
2. **Agregación:** decide qué agregados guardar (media, máximo, percentiles) para una métrica de latencia y justifica con el pico más corto que debe verse.
3. **Muestreo:** define las clases de evento de tu registro y la probabilidad de conservar cada una; calcula el volumen.
4. **Incidentes ciegos:** lista tres incidentes que ningún registro muestreado vería y la señal que los cubriría.

## Reto verificable

Entrega `costo-log.md` con la tabla de series y bytes por diseño de etiquetas, los picos visibles por agregación, los incidentes detectables y los megabytes por hora de cada política, y la lista de incidentes que no verías tras tu recorte. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede decir qué incidente dejaría de detectarse con una política dada. No se aprueba por reducir el costo: debe mostrarse qué se deja de ver.

## Caso conductor

La plataforma ya dimensiona sus alertas (`SE-P41-C006`) y su guardia (`SE-P41-C007`) y mide con trazas (`SE-P41-C011`). Ahora presupuesta lo que mide. Recupera `SE-P41-C015`: el taller parte de telemetría con huecos; esta clase explica con una medida qué huecos introduce un recorte (picos diluidos, clientes pequeños sin evidencia, resultados incorrectos sin señal). Cambia después una sola decisión, guardar el máximo además de la media, y observa cuántos picos recuperas y cuánto cuesta.

## Preguntas frecuentes

### ¿Cuántas series son demasiadas?

Depende de la memoria y del almacén; la cifra útil es la de tu servidor, no una general. En el modelo, de 240 a 4,8 millones de series el costo se multiplica por 20 000; lo importante es que el equipo conozca el máximo antes de añadir la etiqueta.

### ¿Es mejor recortar la retención o las series?

Casi siempre las series: la retención reduce el disco linealmente, mientras que una etiqueta de alta cardinalidad multiplica el disco y la memoria. Recorta la retención de los datos de resolución alta y conserva los agregados.

### ¿El muestreo selectivo no sesga las estadísticas?

Sí, si se calculan tasas sobre los registros guardados: los errores quedan sobrerrepresentados. Las tasas se calculan con métricas, que no se muestrean, y los registros se usan para diagnosticar, no para contar. Para estimar una tasa desde la muestra hay que ponderar por la probabilidad de conservación.

### ¿Hay que guardar todo en los incidentes graves?

Una opción es subir temporalmente la probabilidad de conservar durante un incidente (guardar todo mientras dure) y volver a la política normal al cerrarlo. Debe estar escrita en el runbook y probada, porque el aumento de volumen puede saturar el ingreso justo cuando más se necesita.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **un recorte que ahorra y deja ciego**. Activa el muestreo uniforme al 1 % y reproduce la falla de un cliente pequeño. **Síntoma:** el cliente reporta fallos sostenidos y los registros guardados no tienen suficientes eventos para comprobarlo (0 de 100 incidentes detectados en el modelo). **Hipótesis rivales:** (a) el cliente se equivoca; (b) los registros que lo probarían se descartaron. **Prueba:** cuenta los eventos de su cuenta antes y después del muestreo; con 800 eventos relevantes y una probabilidad del 1 % quedan unos 8, menos de los 20 necesarios. **Causa:** el muestreo trata igual un error que un éxito. **Corrección:** conservar todos los errores. **Regresión:** una prueba que simula un incidente de un 0,4 % y falla si deja menos de 20 eventos guardados.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| La factura se triplica sin más tráfico | Etiqueta de alta cardinalidad | Quitar la etiqueta de la métrica y llevar el valor al registro o a la traza |
| Los picos cortos ya no disparan alertas | Agregación por media con ventana larga | Guardar el máximo y percentiles, y alertar sobre ellos |
| Un cliente pequeño no puede probar su falla | Muestreo uniforme | Conservar todos los errores y muestrear el resto |
| Un incidente de datos incorrectos pasa inadvertido | Ninguna señal de negocio | Añadir una reconciliación o una prueba sintética con resultado esperado |
| El almacén se cae al añadir una etiqueta | Memoria del índice de series agotada | Calcular series antes de desplegar y limitar por métrica |

## Entorno y archivos clave

```text
work/SE-P41-C012/
├── README.md
├── presupuesto/
│   ├── series.py
│   └── muestreo.py
└── evidence/costo-log.md
```

El `README` declara plataforma, versión de Python, semillas (4111 y 4112) y comandos. El experimento es `scripts/experiments_part41_amp.py costo` y usa `random`, `json`, `sys` y `math`; las cifras fueron idénticas en CPython 3.12.9 (Windows 11) y 3.12.3 (Ubuntu bajo WSL2); no se usan tiempos de ejecución como resultado.

## Seguridad, ética y accesibilidad

- los registros conservados completos para errores pueden contener datos personales: aplica redacción y retención corta antes de ampliar lo que se guarda;
- recortar la observabilidad de un servicio crítico es una decisión de riesgo y debe documentarse con quién la aprueba;
- el muestreo no debe usarse para ocultar fallos: los errores se conservan siempre y su recuento sale de métricas sin muestrear;
- usa datos sintéticos en los experimentos de costo y nunca copies registros reales de estudiantes;
- presenta las cifras de costo en tablas con texto, no solo en gráficos de color, para que sean legibles con un lector de pantalla.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «reduce el costo de observabilidad» suele proponer subir el muestreo y acortar la retención, y reportar el ahorro. Pídele que calcule primero las series de cada métrica, que enumere los incidentes de los últimos meses y diga cuáles dejarían de detectarse con cada recorte, y que proponga un muestreo selectivo con una señal para los incidentes ciegos. Revisa especialmente que el ahorro vaya acompañado de lo que se deja de ver: es la parte que se omite.

## Transferencia

Traslada el experimento a otro de los dominios persistentes (por ejemplo, un servicio de reservas ficticio): cambia las etiquetas, los tipos de incidente y los supuestos de bytes y conserva el procedimiento de calcular series, agregar picos y comparar políticas de muestreo. La transferencia está lograda cuando explicas qué dependía de los supuestos y qué es un principio general del presupuesto de observabilidad.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de por qué el costo depende del producto de etiquetas y de qué pierde cada recorte |
| corrección | series, bytes, picos e incidentes reproducibles |
| diseño | política de etiquetas, agregación y muestreo justificada por lo que deja ver y lo que cuesta |
| diagnóstico | reproducción de un recorte que deja ciego con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se midió: precios reales, memoria del índice, sesgo del muestreo |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- [Prometheus: prácticas de instrumentación](https://prometheus.io/docs/practices/instrumentation/) — etiquetas y cardinalidad; autoridad: proyecto Prometheus (CNCF).
- [Prometheus: nombres y etiquetas](https://prometheus.io/docs/practices/naming/) — cada combinación de etiquetas es una serie; autoridad: proyecto Prometheus.
- [Google SRE Book: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — pocas señales útiles y costo de mantenimiento; autoridad: Google (libro técnico, no norma).
- [Google SRE Workbook: Implementing SLOs](https://sre.google/workbook/implementing-slos/) — agregación y ventanas; autoridad: Google (libro técnico, no norma).
- [OpenTelemetry: muestreo](https://opentelemetry.io/docs/concepts/sampling/) — reducir volumen conservando lo valioso; autoridad: proyecto OpenTelemetry.
- [OpenTelemetry Collector](https://opentelemetry.io/docs/collector/) — procesadores que filtran y muestrean; autoridad: proyecto OpenTelemetry.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real. Todos los enlaces se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron. Los precios de un proveedor de observabilidad y la memoria por serie de un almacén concreto no se citan porque no se verificaron: mídelos en tu entorno.

## Límites y siguiente paso

Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió ningún almacén ni ninguna factura reales; los bytes, los tamaños de incidente y los umbrales son supuestos del autor. El bloque continúa con `SE-P41-C013`, que pasa del costo de los datos al costo del tiempo de las personas, y después con el taller `SE-P41-C015`.

## Glosario

- **[serie temporal](../../../glosario/entradas/s/serie-temporal.md):** secuencia de muestras de una métrica para una combinación de etiquetas.
- **[cardinalidad](../../../glosario/entradas/c/cardinalidad.md):** número de valores distintos de una etiqueta.
- **[retención](../../../glosario/entradas/r/retencion.md):** tiempo y resolución con que se conservan los datos.
- **[muestreo selectivo](../../../glosario/entradas/m/muestreo-selectivo.md):** descarte de eventos con probabilidad según su clase.
- **[agregación](../../../glosario/entradas/a/agregacion.md):** resumen de muchas muestras en una por ventana de tiempo.
- **[evento relevante](../../../glosario/entradas/e/evento-relevante.md):** evento que hace falta para probar un incidente.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Agregación](../../../glosario/entradas/a/agregacion.md) · [Cardinalidad](../../../glosario/entradas/c/cardinalidad.md) · [Evento relevante](../../../glosario/entradas/e/evento-relevante.md) · [Muestreo selectivo](../../../glosario/entradas/m/muestreo-selectivo.md) · [Retención](../../../glosario/entradas/r/retencion.md) · [Serie temporal](../../../glosario/entradas/s/serie-temporal.md).

---

[← SE-P41-C011 — OpenTelemetry en la práctica](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/se-p41-c011-opentelemetry-en-la-practica/README.md) · [↑ Parte 41](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P41-C012.html) · [SE-P41-C013 — Trabajo repetitivo, automatización y política de presupuesto de error →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/se-p41-c013-trabajo-repetitivo-automatizacion-y-politica-de-presupuesto-de-error/README.md)
