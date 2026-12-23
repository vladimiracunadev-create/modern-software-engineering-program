# SE-P41-C011 — OpenTelemetry en la práctica

[← SE-P41-C010 — Continuidad, disaster recovery y ejercicios](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/se-p41-c010-continuidad-disaster-recovery-y-ejercicios/README.md) · [↑ Parte 41](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P41-C011.html) · [SE-P41-C012 — Costo y capacidad de la observabilidad →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de tratar la instrumentación como «poner una biblioteca» y la trates como un conjunto de decisiones que se pueden medir: qué contexto cruza cada frontera, qué se muestrea y cuándo se decide, y qué atributos se ponen en cada span sin multiplicar las series. Debes poder medir cuántas trazas llegan completas, cuántos errores deja guardados una política de muestreo y cuántas series produce un atributo, antes de desplegarlo.

**Por qué aparece aquí.** `SE-P41-C004` enseñó qué es una traza, la cabecera `traceparent` y la diferencia entre muestreo de cabeza y de cola; `SE-P41-C003` enseñó que las dimensiones multiplican las series. Esta clase une ambas cosas con el estándar de instrumentación que usan casi todos los equipos, **OpenTelemetry**, y prepara el taller de `SE-P41-C015`, donde hay que diagnosticar con telemetría que ya llega incompleta: aquí se ve *por qué* llega incompleta.

**Error conceptual que debe corregir.** Creer que instalar el SDK y el recolector produce trazas útiles. El SDK crea spans, pero una traza solo existe donde el contexto viajó con la petición; una sola frontera sin propagación (una cola, un hilo, un cliente de mensajería) parte la traza en fragmentos que ninguna herramienta puede volver a unir.

**Secuencia de aprendizaje.** Antes de ejecutar, predices qué fracción de las trazas llega completa si la cola no propaga el contexto; luego mides la propagación con y sin cola instrumentada; después comparas tres políticas de muestreo por los errores que dejan guardados y por los spans que cuestan; por último cuentas las series que crean tres atributos distintos. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación tras una demora; y [Education for Life and Work](https://nap.nationalacademies.org/resource/13398/dbasse_084153.pdf) exige devolución que explique la causa del error.

**Evidencia de aprendizaje.** `otel-log.md` con la tabla de propagación por frontera, los errores guardados por cada política de muestreo y su costo en spans, las series de cada atributo candidato y una nota que diga qué frontera de tu propio servicio instrumentarías primero y cómo lo comprobarías.

**Límite de la conclusión.** El experimento es un modelo del autor: seis spans por petición, probabilidades de propagación supuestas, 1 % de errores y 2 % de trazas lentas, cuatro recolectores. No ejecuta el SDK de OpenTelemetry ni mide una aplicación real; muestra el mecanismo y su orden de magnitud, no la frecuencia con que ocurre en un sistema concreto.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [OpenTelemetry: trazas](https://opentelemetry.io/docs/concepts/signals/traces/) | Una traza es un conjunto de spans con relación padre-hijo; el span lleva nombre, tipo, atributos y estado. | No dice cuántos spans conviene crear por petición. |
| [OpenTelemetry: propagación de contexto](https://opentelemetry.io/docs/concepts/context-propagation/) | El contexto viaja entre procesos con propagadores y debe inyectarse en el portador (cabeceras, mensajes) y extraerse al recibir. | No resuelve la instrumentación de tu cliente de mensajería. |
| [OpenTelemetry: muestreo](https://opentelemetry.io/docs/concepts/sampling/) | Distingue muestreo de cabeza y de cola y avisa de que el de cola exige que todos los spans de una traza lleguen al mismo recolector. | No fija tasas de muestreo ni su costo. |
| [W3C Trace Context](https://www.w3.org/TR/trace-context/) | Define `traceparent` y `tracestate` y la bandera que indica si la traza se muestrea. | No obliga a ningún servicio a propagarlos. |
| [OpenTelemetry Collector](https://opentelemetry.io/docs/collector/) y su [guía de escalado](https://opentelemetry.io/docs/collector/scaling/) | Describe el recolector como pieza que recibe, procesa y exporta, y cómo repartir la carga entre instancias. | No mide el rendimiento de tu configuración. |
| [Convenciones semánticas de spans HTTP](https://opentelemetry.io/docs/specs/semconv/http/http-spans/) | Fija nombres de atributos (`http.route`, `http.request.method`) y distingue la ruta con plantilla de la URL completa. | No dice qué atributos aceptan tu almacén o tu presupuesto. |

## Antes de empezar

Recupera `SE-P41-C003` (las etiquetas multiplican las series) y `SE-P41-C004` (el contexto se pierde en las fronteras asíncronas). La pregunta activa es: **si mañana un cliente reporta que su entrega falló, ¿qué parte de las trazas que guardas contendrá esa petición entera, y qué política de muestreo habría decidido guardarla?**

## Prerrequisitos

- Haber completado `SE-P41-C003` y `SE-P41-C004`, o poder explicar el producto de cardinalidades y el significado de `traceparent`.
- Conocer colas y reintentos ([Parte 20](../../part-20-backend-apis-y-procesamiento-asincrono/README.md)) y fronteras asíncronas ([Parte 32](../../part-32-concurrencia-y-sistemas-distribuidos/README.md)), o la diferencia entre una llamada síncrona y un mensaje.
- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar (`random`, `json`, `sys`).
- Saber leer un diagrama de trazas: un span raíz, hijos y su duración.

## Problema auténtico

La API de entregas recibe una subida, la valida en el servicio `api`, la deja en una cola y un `worker` la procesa, escribe en la base y avisa a notificaciones. Tras instalar OpenTelemetry en todos los servicios, el panel muestra trazas de tres spans que terminan en la cola y otras de tres spans que empiezan en el `worker`: ninguna tiene los seis. Un martes, una entrega de un curso pequeño falla; el error aparece en el `worker`, pero la traza que lo contiene no dice qué petición lo originó. Además, el equipo guarda el 10 % de las trazas, y el error de esa entrega estaba en el 90 % que se descartó al empezar. La instrumentación existe; lo que falta es contexto en la cola y una decisión de muestreo que mire el resultado.

## Objetivos observables

Al terminar podrás:

1. inyectar y extraer el contexto de traza en un mensaje de una cola y medir cuántas trazas llegan completas con y sin esa propagación;
2. explicar cuándo decide cada política de muestreo y qué errores y trazas lentas deja guardados;
3. calcular el costo en spans de un muestreo y qué exige el muestreo por cola al enrutar los spans;
4. elegir atributos de span de baja cardinalidad y contar las series que crea un atributo mal elegido;
5. declarar qué no demuestra un modelo de instrumentación frente a una medición del servicio real.

## Mapa conceptual

![Diagrama de flujo con 10 pasos. Recorrido: «Petición»; luego «Spans con atributos»; luego «Contexto propagado en cada frontera», «Muestreo de cabeza o de cola» y «Atributos y métricas derivadas»; luego «Traza completa o fragmentos», «Recolector enrutado por traza» y «Series y costo»; luego «Almacén de trazas»; luego «Diagnóstico».](../../../site/assets/figures/mermaid-3bf6f271aa.svg)

El mapa se lee de la petición al diagnóstico por dos caminos: el contexto decide si los spans forman una traza, y el muestreo y el enrutado deciden si esa traza se guarda entera. La rama inferior recuerda que los atributos tienen un costo propio. No es un proceso obligatorio: una aplicación pequeña puede guardar todas las trazas y omitir el recolector.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Modelo de instrumentación | Distinguir API, SDK, procesador, exportador y recolector evita instalar piezas que no hacen lo que se espera. | Un diagrama con quién crea, quién agrupa y quién envía los spans |
| Propagación en fronteras | Una frontera sin contexto parte la traza y no se repara después. | Trazas completas con y sin la cola instrumentada |
| Spans en mensajería | Productor y consumidor tienen tipos de span propios y el vínculo puede ser padre-hijo o un enlace. | Un mensaje con `traceparent` inyectado y extraído |
| Muestreo de cabeza y de cola | Decidir antes de conocer el resultado descarta los errores; decidir después cuesta memoria y enrutado. | Errores guardados y spans guardados por política |
| Atributos y cardinalidad | Un atributo con identificadores crea una serie por petición en las métricas derivadas. | Series de tres atributos candidatos |
| Costo de la propia instrumentación | Cada span cuesta CPU, red y almacenamiento aunque nadie lo mire. | Spans guardados por petición y por política |

## Conceptos y decisiones

### 1. Las piezas de OpenTelemetry y quién hace qué

OpenTelemetry separa la **API** (lo que llama el código de la aplicación: crear un span, poner un atributo) del **SDK** (la implementación: procesa y exporta). Un proveedor de trazas (`TracerProvider`) crea trazadores; cada span se entrega a un **procesador** (por lotes o simple), que lo pasa a un **exportador** (normalmente por el protocolo OTLP) que lo envía a un **recolector** o a un almacén. El recolector es un proceso aparte con receptores, procesadores y exportadores propios: puede agrupar, filtrar, muestrear y enrutar. La causa de separar API y SDK es que una biblioteca puede instrumentarse con la API sin imponer un SDK a quien la usa; sin SDK, las llamadas no hacen nada. El límite: la separación obliga a configurar el SDK en cada servicio, y un servicio sin SDK configurado es una frontera silenciosa donde el contexto no se crea ni se transmite.

### 2. Contexto, portadores y fronteras

El **contexto** es lo que identifica la traza y el span actual; viaja dentro del proceso por el mecanismo del lenguaje y entre procesos dentro de un **portador** (una cabecera HTTP, un campo de un mensaje). Un **propagador** sabe escribir (`inject`) y leer (`extract`) ese contexto; el predeterminado sigue W3C Trace Context y escribe `traceparent`. Las llamadas HTTP con bibliotecas instrumentadas lo hacen solas, y por eso la mayoría de las trazas parten bien. Una cola es otra cosa: el mensaje es el portador y nadie lo inyecta si el productor no usa una biblioteca instrumentada o escribe el mensaje a mano. La consecuencia medible es binaria por frontera: con ella cortada, ninguna traza llega entera, por alta que sea la calidad del resto.

### 3. Spans de mensajería: padre-hijo o enlace

Un span tiene **tipo**: servidor, cliente, productor, consumidor o interno. Quien publica en una cola crea un span *productor*; quien consume crea un span *consumidor*. Si el consumidor extrae el contexto del mensaje, su span puede ser hijo del productor y la traza continúa. Cuando un consumidor procesa un lote de mensajes de trazas distintas no puede tener un solo padre: se usan **enlaces** (`links`) que apuntan a cada contexto de origen. La decisión depende de la relación real: un mensaje, una traza; un lote, enlaces. El límite: algunos almacenes dibujan los enlaces peor que las relaciones padre-hijo y el equipo debe comprobarlo con su herramienta.

### 4. Muestreo: cuándo se decide

El muestreo de **cabeza** decide al crear el span raíz, antes de saber qué ocurrirá: barato y sin estado, pero ciego al resultado, de modo que descarta con la misma probabilidad los errores y los éxitos. La decisión viaja en la bandera de `traceparent` y las demás partes la respetan (un muestreador «basado en el padre»). El muestreo de **cola** decide cuando la traza terminó, con todos los spans a la vista, y puede conservar todo error y toda traza lenta. Su costo es doble: hay que retener los spans en memoria hasta decidir, y todos los spans de una traza deben llegar al **mismo** recolector; si el tráfico se reparte al azar entre varios recolectores, cada uno ve un fragmento y decide con información parcial. La solución habitual es un primer nivel que enrute por identificador de traza y un segundo que muestree. Ninguno de los dos corrige un contexto perdido: muestrear una traza rota guarda fragmentos.

### 5. Atributos: baja cardinalidad en lo que se agrega, alta en lo que se consulta

Un span puede llevar muchos atributos y cada uno es útil para buscar una traza concreta. Pero cuando se derivan métricas de los spans (latencia por ruta, tasa de error) cada combinación distinta de atributos es una serie, y el producto de cardinalidades de `SE-P41-C003` vuelve a aparecer. La convención es poner en la dimensión de la métrica la **ruta con plantilla** (`/entregas/{id}`) y dejar el identificador concreto en el span, donde se puede buscar sin multiplicar series. El límite: lo que cabe en el span depende de la política de retención y del muestreo; un identificador en un span que se descartó no se puede buscar.

### 6. La instrumentación también se mide

Cada span consume CPU al crearse, red al exportarse y almacenamiento al guardarse, y el SDK puede perder spans si su cola interna se llena. Esto significa que la telemetría tiene su propia disponibilidad y su propio costo. La clase siguiente, `SE-P41-C012`, lo cuantifica. Aquí basta una regla: ningún cambio de instrumentación se despliega sin la medida de cuántos spans por petición añade.

### Seis spans, cinco fronteras y cuatro recolectores

El experimento modela 20 000 peticiones que atraviesan `gateway`, `api`, una cola, `worker`, la base y las notificaciones: seis spans y cinco fronteras. Cada frontera propaga el contexto con una probabilidad supuesta (99 % la mayoría, 97 % la notificación). Con la **cola sin instrumentar**, **0 de 20 000** trazas llegan completas y la petición media se reparte en **3,052 fragmentos**. Con el `traceparent` inyectado en el mensaje, llegan completas **18 628** y quedan rotas **1 372**, con **1,071** fragmentos por petición.

```python
# productor y consumidor: el mensaje es el portador del contexto
def inyectar(mensaje, traza, span):
    mensaje["traceparent"] = f"00-{traza}-{span}-01"
    return mensaje

def extraer(mensaje):
    t = mensaje.get("traceparent")
    return None if t is None else tuple(t.split("-")[1:3])
```

![Barras con las trazas completas y rotas de 20 000 peticiones: sin propagar en la cola ninguna llega completa y 20 000 están rotas; con el traceparent en el mensaje 18 628 llegan completas y 1 372 rotas.](../../../content/part-41/figures/se-p41-c011-trazas-completas-segun-la-cola.svg)

**Cómo leer la figura.** Cada grupo es una configuración y cada barra, el número de peticiones de 20 000 cuya traza llega completa o rota. La cola instrumentada no deja las trazas perfectas: las 1 372 rotas vienen de las demás fronteras, que fallan con su 1 % o 3 %. **Dónde deja de valer:** las probabilidades de propagación son supuestos del autor; en un servicio real cada frontera tiene su propia tasa y se mide, por ejemplo, contando spans consumidores sin padre.

### Qué guarda cada política de muestreo

Entre las 20 000 peticiones hay **232** errores y **398** trazas lentas. El muestreo de **cabeza al 10 %** guarda **2 004** trazas (**12 024** spans) y deja **22** errores y **46** lentas. El muestreo de **cola**, que conserva todo error, toda traza lenta y el 1 % del resto, guarda **831** trazas (**4 986** spans) y conserva **232** errores y **398** lentas, el 100 %. Si los cuatro recolectores reciben los spans **sin enrutado por traza**, ninguna traza guardada tiene sus seis spans: guardan **1 874** spans sueltos y los **232** errores quedan en fragmentos.

![Barras con los errores y las trazas lentas que quedan guardados con la traza completa: la cabeza al 10 por ciento guarda 22 de 232 errores y 46 de 398 lentas; la cola con enrutado por traza guarda todos; la cola sin enrutado por traza no guarda ninguna traza completa.](../../../content/part-41/figures/se-p41-c011-errores-vistos-segun-el-muestreo.svg)

**Cómo leer la figura.** Cada grupo es una política y cada barra cuenta las trazas completas que contienen un error o una lentitud. La cabeza guarda más del doble de spans que la cola y aun así conserva el 9,5 % de los errores, aproximadamente su tasa de muestreo. **Dónde deja de valer:** el 1 % de errores, el 2 % de lentas y los cuatro recolectores son supuestos; la cola, además, retiene los spans hasta decidir y esa memoria no se midió.

### Atributos y series

Con las mismas 20 000 peticiones se cuentan las series de una métrica derivada de los spans según el atributo que se use como dimensión. La **ruta con plantilla**, el método y el estado producen **60** series. La **URL cruda** con el identificador produce **9 955**. La ruta con plantilla más el **identificador de usuario** produce **18 840**, casi una serie por petición.

![Barras con las series distintas de una métrica derivada de spans: 60 con la ruta como plantilla, 9 955 con la URL cruda y 18 840 con la ruta plantilla y el identificador de usuario.](../../../content/part-41/figures/se-p41-c011-series-segun-el-atributo.svg)

**Cómo leer la figura.** Cada barra es el número de series que aparece al agregar 20 000 peticiones con un atributo distinto. Los 400 000 posibles identificadores y los 9 000 usuarios hacen que casi cada petición cree una serie nueva. **Dónde deja de valer:** son supuestos de la población; con menos identificadores distintos la cifra baja, pero la serie crece con cada valor nuevo y la métrica deja de ser acotada.

## Definiciones de trabajo

- **[span](../../../glosario/entradas/s/span.md):** unidad de trabajo con nombre, tipo, inicio, duración, atributos y estado, que pertenece a una traza.
- **[portador](../../../glosario/entradas/p/portador.md):** estructura que transporta el contexto entre procesos (una cabecera, un campo de mensaje).
- **[propagador](../../../glosario/entradas/p/propagador.md):** componente que inyecta y extrae el contexto de un portador.
- **[muestreo de cola](../../../glosario/entradas/m/muestreo-de-cola.md):** decisión de guardar o descartar una traza cuando ya se conocen todos sus spans.
- **[enlace de span](../../../glosario/entradas/e/enlace-de-span.md):** referencia a otro contexto sin relación padre-hijo, usada por ejemplo para lotes de mensajes.

Las definiciones son operativas para la API de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El fragmento reproduce una frontera de cola con y sin portador. Antes de ejecutarlo, predice qué devuelve la extracción de un mensaje sin cabecera.

```python
def inyectar(mensaje, traza, span):
    mensaje["traceparent"] = f"00-{traza}-{span}-01"
    return mensaje

def extraer(mensaje):
    t = mensaje.get("traceparent")
    return None if t is None else tuple(t.split("-")[1:3])

traza, span = "4bf92f3577b34da6a3ce929d0e0e4736", "00f067aa0ba902b7"
m = inyectar({"entrega": 42}, traza, span)
print(m)
print(extraer(m))
print(extraer({"entrega": 43}))
```

Resultado: el primer mensaje contiene `'traceparent': '00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01'`; la segunda línea imprime `('4bf92f3577b34da6a3ce929d0e0e4736', '00f067aa0ba902b7')` y la tercera, `None`. Un consumidor que recibe `None` no tiene padre: abre una traza nueva y la petición queda partida en dos. Es la frontera de la cola del experimento, reducida a diez líneas.

## Ejemplo profesional

El equipo de la plataforma instrumenta primero el productor y el consumidor de la cola, porque es la frontera con peor propagación, y añade una métrica de calidad de la propia telemetría: la fracción de spans consumidores sin padre. Pone un recolector de primer nivel que enruta por identificador de traza y uno de segundo nivel con la política «guardar todo error, toda traza de más de un segundo y el 1 % del resto». En las métricas derivadas usa la ruta con plantilla y deja el identificador de entrega en el span. Compara esta organización con la original en tres casos: un error de un curso pequeño, una subida lenta en hora punta y un cambio que añade el identificador de usuario como dimensión.

## Práctica guiada

1. Predice cuántas trazas llegan completas si la cola no propaga el contexto; ejecuta `python scripts/experiments_part41_amp.py otel`.
2. Dibuja las cinco fronteras de la cadena y escribe, para cada una, quién inyecta y quién extrae el contexto.
3. Calcula a mano los spans guardados por la cabeza al 10 % y compáralos con los de la cola.
4. Cambia en el experimento la probabilidad de propagación de la notificación a 0,90 y explica cuántas trazas completas quedan.
5. Añade un atributo candidato (el identificador de curso) y cuenta las series que crea.
6. Escribe la métrica que vigila la salud de la propia instrumentación (spans consumidores sin padre) y su umbral.
7. Entrega `otel-log.md` y pide a otra persona que localice una frontera sin propagación a partir de tus cifras.

## Ejercicios

1. **Fronteras:** lista las fronteras de un servicio que conozcas y marca cuáles son asíncronas; para cada una, di cómo se transporta el contexto.
2. **Enlaces:** decide si un consumidor que procesa lotes de 50 mensajes usa padre-hijo o enlaces y justifica con la relación entre mensaje y traza.
3. **Muestreo:** diseña una política que conserve todo error, toda traza lenta y una muestra del resto, y calcula su costo en spans para 1 000 000 de peticiones con 1 % de errores.
4. **Atributos:** clasifica diez atributos (ruta, método, curso, usuario, versión, región) entre «dimensión de métrica» y «solo en el span».

## Reto verificable

Entrega `otel-log.md` con la tabla de propagación por frontera, los errores guardados por política y su costo en spans, las series por atributo y una frontera de tu propio servicio con su medida de propagación. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede decir qué frontera revisar primero. No se aprueba por mostrar un panel con trazas: debe mostrarse qué fracción llega completa y qué errores guarda la política.

## Caso conductor

La plataforma ya mide, registra y traza (`SE-P41-C001` a `SE-P41-C004`) y tiene objetivo, alertas y guardia (`SE-P41-C005` a `SE-P41-C007`). Ahora comprueba si su telemetría sirve el día que importa. Recupera `SE-P41-C015`: el taller parte de datos que faltan; esta clase explica con una medida qué faltas son habituales (una cola sin portador, un muestreo ciego, un recolector sin enrutado). Cambia después una sola decisión, enrutar por identificador de traza, y observa cuántos errores pasan de fragmento a traza completa.

## Preguntas frecuentes

### ¿Hay que guardar todas las trazas?

No hace falta si el muestreo es de cola y conserva errores y lentitudes. En el modelo, guardar el 100 % cuesta 120 000 spans por cada 20 000 peticiones; la cola guarda 4 986 y conserva el 100 % de lo malo. El costo exacto en un servicio real se mide.

### ¿El muestreo de cabeza es siempre peor?

No. Es simple, no necesita memoria y mantiene la decisión coherente entre servicios. Es peor para encontrar errores raros y suficiente para estimar tendencias. Se pueden combinar: cabeza para el volumen y cola para lo que no se puede perder.

### ¿Por qué no basta con el identificador de correlación de los registros?

Sirve para unir líneas, no para reconstruir la relación padre-hijo ni la duración de cada tramo. Una traza añade la estructura; el registro, el detalle. `SE-P41-C002` y esta clase se complementan.

### ¿Qué hago con una frontera que no puedo instrumentar?

Registra el límite: crea un span en el lado que sí controlas, anota la frontera como «sin contexto» y mide cuántas trazas parte. Es mejor un hueco declarado que una traza que parece completa.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **una traza rota que parece sana**. Desactiva la inyección del `traceparent` en el productor de la cola. **Síntoma:** el panel muestra trazas cortas y ningún error de la subida llega al `worker` con su origen. **Hipótesis rivales:** (a) el `worker` está caído; (b) el contexto se pierde en la cola. **Prueba:** cuenta los spans consumidores sin padre y compara con los mensajes publicados; en el modelo, 20 000 de 20 000 peticiones quedan rotas. **Causa:** el mensaje no lleva portador. **Corrección:** inyectar y extraer el contexto. **Regresión:** una prueba que publica un mensaje, lo consume y comprueba que el identificador de traza del consumidor coincide con el del productor.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| Trazas que terminan en la cola | El mensaje no lleva el contexto | Inyectar `traceparent` al publicar y extraerlo al consumir |
| Los errores raros nunca aparecen | Muestreo de cabeza ciego al resultado | Muestreo de cola que conserve errores y lentitudes |
| El muestreo de cola guarda fragmentos | Spans de una traza repartidos entre recolectores | Enrutar por identificador de traza en el primer nivel |
| La métrica de latencia crece sin parar | Identificador como dimensión | Usar la ruta con plantilla y dejar el identificador en el span |
| Spans que desaparecen en picos | La cola del SDK se llena | Medir los spans descartados y dimensionar el procesador por lotes |

## Entorno y archivos clave

```text
work/SE-P41-C011/
├── README.md
├── instrumentacion/
│   ├── cola.py
│   └── propagacion.py
├── muestreo/
│   └── politicas.py
└── evidence/otel-log.md
```

El `README` declara plataforma, versión de Python, semillas (4101 a 4105) y comandos. El experimento es `scripts/experiments_part41_amp.py otel` y usa `random`, `json` y `sys`; las cuentas fueron idénticas en CPython 3.12.9 (Windows 11) y 3.12.3 (Ubuntu bajo WSL2); no se usan tiempos de ejecución como resultado.

## Seguridad, ética y accesibilidad

- los atributos de span y el contexto transportado no deben contener datos personales ni secretos: un identificador de estudiante en un atributo se replica en cada almacén de trazas;
- el contexto de un mensaje procede de otro proceso: valida el formato de `traceparent` antes de usarlo y no confíes en una bandera de muestreo recibida de fuera;
- aplica retención y control de acceso a las trazas, que pueden reconstruir el comportamiento de una persona;
- usa datos sintéticos en las pruebas de propagación;
- describe los diagramas de trazas con texto alternativo y no dependas solo del color para marcar spans con error.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «instrumenta este servicio con OpenTelemetry» suele añadir el SDK, instrumentar las llamadas HTTP y declarar el trabajo terminado. Pídele que enumere las fronteras asíncronas, que inyecte y extraiga el contexto en cada una, que ponga la ruta con plantilla en las métricas derivadas y que escriba una prueba que falle si un consumidor abre una traza nueva. Revisa especialmente si propone muestrear al 10 % en la cabeza: es la política que descarta el error que más importa.

## Transferencia

Traslada el experimento a otro de los dominios persistentes (por ejemplo, un servicio de reservas ficticio): cambia la cadena de servicios y las probabilidades de propagación y conserva el procedimiento de contar trazas completas, errores guardados por política y series por atributo. La transferencia está lograda cuando explicas qué dependía de las probabilidades supuestas y qué es un principio general de la propagación de contexto.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de por qué una frontera sin contexto parte todas las trazas y de cuándo decide cada muestreo |
| corrección | trazas completas, errores guardados y series reproducibles |
| diseño | política de muestreo y atributos justificados por lo que dejan ver y lo que cuestan |
| diagnóstico | reproducción de una traza rota con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se midió: SDK real, memoria de la cola, frecuencia de fallas |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- [OpenTelemetry: trazas](https://opentelemetry.io/docs/concepts/signals/traces/) — spans, tipos y relaciones; autoridad: proyecto OpenTelemetry (CNCF).
- [OpenTelemetry: propagación de contexto](https://opentelemetry.io/docs/concepts/context-propagation/) — portadores, inyección y extracción; autoridad: proyecto OpenTelemetry.
- [OpenTelemetry: muestreo](https://opentelemetry.io/docs/concepts/sampling/) — cabeza, cola y sus requisitos; autoridad: proyecto OpenTelemetry.
- [W3C Trace Context](https://www.w3.org/TR/trace-context/) — `traceparent`, `tracestate` y bandera de muestreo; autoridad: W3C (recomendación).
- [OpenTelemetry Collector](https://opentelemetry.io/docs/collector/) — receptores, procesadores y exportadores; autoridad: proyecto OpenTelemetry.
- [Escalado del Collector](https://opentelemetry.io/docs/collector/scaling/) — reparto entre instancias; autoridad: proyecto OpenTelemetry.
- [SDK de trazas: especificación](https://opentelemetry.io/docs/specs/otel/trace/sdk/) — procesadores, exportadores y muestreadores; autoridad: proyecto OpenTelemetry.
- [Convenciones semánticas de spans HTTP](https://opentelemetry.io/docs/specs/semconv/http/http-spans/) — `http.route` frente a la URL completa; autoridad: proyecto OpenTelemetry.
- [OpenTelemetry para Python](https://opentelemetry.io/docs/languages/python/) — API y SDK en Python; autoridad: proyecto OpenTelemetry.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real. Todos los enlaces se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron. Los nombres concretos de procesadores del recolector que enrutan por traza o muestrean por cola no se verificaron aquí: búscalos en la documentación del componente de tu versión.

## Límites y siguiente paso

Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se instrumentó ningún servicio real, no se usó el SDK de OpenTelemetry y los supuestos son del autor. El bloque continúa con `SE-P41-C012`, que cuantifica lo que cuesta la telemetría que esta clase hace crecer, y después con el taller `SE-P41-C015`.

## Glosario

- **[portador](../../../glosario/entradas/p/portador.md):** estructura que lleva el contexto de una traza entre procesos.
- **[propagador](../../../glosario/entradas/p/propagador.md):** componente que escribe y lee el contexto en un portador.
- **[muestreo de cabeza](../../../glosario/entradas/m/muestreo-de-cabeza.md):** decisión de guardar una traza al iniciarla, sin conocer el resultado.
- **[muestreo de cola](../../../glosario/entradas/m/muestreo-de-cola.md):** decisión de guardar una traza cuando ya está completa.
- **[recolector](../../../glosario/entradas/r/recolector.md):** proceso que recibe, procesa y reenvía la telemetría.
- **[enlace de span](../../../glosario/entradas/e/enlace-de-span.md):** referencia entre spans sin relación padre-hijo.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Enlace de span](../../../glosario/entradas/e/enlace-de-span.md) · [Muestreo de cabeza](../../../glosario/entradas/m/muestreo-de-cabeza.md) · [Muestreo de cola](../../../glosario/entradas/m/muestreo-de-cola.md) · [Portador](../../../glosario/entradas/p/portador.md) · [Propagador](../../../glosario/entradas/p/propagador.md) · [Recolector](../../../glosario/entradas/r/recolector.md) · [Span](../../../glosario/entradas/s/span.md).

---

[← SE-P41-C010 — Continuidad, disaster recovery y ejercicios](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/se-p41-c010-continuidad-disaster-recovery-y-ejercicios/README.md) · [↑ Parte 41](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P41-C011.html) · [SE-P41-C012 — Costo y capacidad de la observabilidad →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md)
