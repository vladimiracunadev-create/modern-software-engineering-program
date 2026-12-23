# SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen

[← SE-P32-C013 — Transacciones distribuidas y 2PC](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md) · [↑ Parte 32](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P32-C014.html) · [SE-P32-C015 — Taller: reproducir una carrera y un fallo parcial →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c015-taller-reproducir-una-carrera-y-un-fallo-parcial/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de afirmar «el almacén es consistente» por haber leído su documentación o por haber visto pasar unas pruebas, y empieces a comprobarlo: generar historias de operaciones concurrentes con fallos inyectados, registrar qué se invocó y qué se respondió, y preguntar a un verificador si existe algún orden único, compatible con el tiempo real, que explique lo observado. Debes poder escribir ese verificador para un registro, saber qué anomalías puede y no puede ver, y estimar su costo.

**Por qué aparece aquí.** Sigue a **Transacciones distribuidas y 2PC**: ya se sabe replicar con consenso (`SE-P32-C011`), sin coordinación (`SE-P32-C012`) y con transacciones (`SE-P32-C013`); cada mecanismo promete un modelo de consistencia. Esta clase pregunta cómo se comprueba la promesa y prepara el taller de `SE-P32-C015`, donde reproduces una carrera y un fallo parcial con un calendario controlado. El caso conductor es la plataforma de entregas: un contador de plazo y una nota se replican en tres nodos y alguien debe demostrar que una lectura posterior a una escritura confirmada no devuelve el valor viejo.

**Error conceptual que debe corregir.** Creer que, si todo lo que se leyó fue escrito alguna vez, el almacén se comporta bien. Una lectura vieja devuelve un valor real; lo que viola es el orden en el tiempo. Una comprobación que solo mira los valores acepta todas las historias defectuosas de esta clase.

**Secuencia de aprendizaje.** Antes de ejecutar, predices si dos historias de tres operaciones son linealizables y cuántos nodos explora un verificador; luego generas 1 500 historias por almacén (correcto y tres defectuosos) y comparas el verificador con una comprobación débil; después separas las anomalías ocurridas de las observadas; y por último mides cómo crece el costo con los clientes y con la memoria de estados. La secuencia usa predicción, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda volver a producir la explicación sin mirarla.

**Evidencia de aprendizaje.** `linealizabilidad-log.md` con las dos historias del ejemplo y su veredicto, la tabla de no linealizables por almacén, la comparación con la comprobación débil, el costo por número de clientes y una nota que diga qué fallo inyectarías primero en tu propio servicio y qué historia lo haría visible.

**Límite de la conclusión.** El registro, los almacenes defectuosos y los generadores los escribió el autor: no representan ningún sistema real ni la frecuencia de sus fallos. Las cifras dependen de 5 clientes, 6 operaciones por cliente y valores del 1 al 4; los costos son nodos explorados por esta implementación, no tiempo. Un verificador que no encuentra nada no demuestra que el sistema sea linealizable, solo que esas historias lo eran.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| Herlihy y Wing, «Linearizability: A Correctness Condition for Concurrent Objects» (TOPLAS, 1990) | Define la linealizabilidad: cada operación parece ocurrir de forma instantánea en algún punto entre su invocación y su respuesta, respetando el orden en tiempo real. | No dice cómo comprobarla de forma eficiente sobre un sistema real. |
| Wing y Gong, «Testing and verifying concurrent objects» (J. Parallel Distrib. Comput., 1993; enlace no verificado) | Origen de la búsqueda de un orden válido sobre una historia registrada. | No fija el costo de la búsqueda para historias grandes. |
| Lowe, «Testing for linearizability» | Mejora la búsqueda recordando los estados ya explorados. | No elimina el crecimiento exponencial del peor caso. |
| Jepsen (sitio y análisis publicados) | Describe el método: generar operaciones concurrentes, inyectar fallos de red y de procesos y comprobar la historia con un verificador. | No garantiza que un sistema sin hallazgos sea correcto. |
| Knossos y Porcupine (repositorios) | Son verificadores de linealizabilidad de código abierto para historias registradas. | No demuestran que las cifras sintéticas de esta clase se repitan con ellos. |
| Kingsbury y Alvaro, «Elle: Inferring Isolation Anomalies from Experimental Observations» (arXiv:2003.10554) | Existe un método distinto para detectar anomalías de aislamiento en historias de transacciones. | No sustituye al verificador de un registro ni se desarrolla aquí. |

## Antes de empezar

Recupera `SE-P32-C011` y `SE-P32-C012`: un clúster con consenso promete una sola historia, un CRDT promete convergencia sin orden. La pregunta activa es: **si un cliente confirma una escritura y otro, que empieza después, lee el valor anterior, ¿qué modelo de consistencia se rompió y cómo lo demuestras con datos y no con una opinión?**

## Prerrequisitos

- Haber completado `SE-P32-C011` a `SE-P32-C013` o poder explicar qué es una réplica obsoleta y un fallo parcial.
- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar (`random`, `statistics`, `json`, `sys`).
- Saber qué es una operación concurrente: dos operaciones cuyos intervalos de tiempo se solapan.
- Saber leer una tabla de historias: quién invocó qué, cuándo respondió y con qué valor.

## Problema auténtico

La plataforma de entregas guarda la nota de cada estudiante en tres réplicas. El equipo cree que el sistema es «fuertemente consistente» porque el proveedor lo dice. Un jueves, una docente publica una nota corregida; un segundo después, el portal de la estudiante muestra la nota anterior; otro segundo más tarde, la nueva. Nadie perdió datos, todos los valores leídos fueron escritos alguna vez y el monitor de errores está en verde. Pero hubo una lectura que empezó después de una escritura confirmada y no la vio. Sin un método que registre las historias y compruebe el orden, el equipo no puede ni afirmar ni negar la promesa del proveedor.

## Objetivos observables

Al terminar podrás:

1. decidir a mano si una historia corta de un registro es linealizable, colocando un punto en cada intervalo;
2. escribir un verificador que busque un orden válido y explicar qué hace la memoria de estados visitados;
3. diseñar una prueba al estilo Jepsen: generador de operaciones, fallo inyectado, historia registrada y verificador;
4. explicar por qué una comprobación débil de valores acepta todas las historias defectuosas y qué anomalías no deja huella;
5. estimar el costo de verificar y reducirlo acortando historias, limitando clientes y usando la memoria.

## Mapa conceptual

![Diagrama de flujo con 8 pasos. Recorrido: «Generador de operaciones» y «Fallo inyectado: particion, caida, lentitud»; luego «Sistema bajo prueba»; luego «Historia: invocaciones y respuestas»; luego «Verificador de linealizabilidad»; luego «Existe un orden valido?»; luego «Linealizable» y «Anomalia con historia minima».](../../../site/assets/figures/mermaid-7b845d6d35.svg)

El mapa se lee de izquierda a derecha: el generador y el fallo actúan sobre el sistema, lo que ocurre queda en una historia y el verificador responde si existe un orden único, compatible con el tiempo real, que la explique. Un «sí» no prueba el sistema, solo esa historia; un «no» es una prueba concreta de que el sistema no es linealizable.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Linealizabilidad | Es la promesa que se puede exigir a un registro replicado: lo confirmado se ve después. | Historia corta resuelta a mano y por programa |
| Historias y puntos de linealización | Convierte «parece consistente» en una pregunta con respuesta de sí o no. | Intervalos de invocación y respuesta |
| Operaciones sin respuesta | Una escritura con tiempo agotado pudo aplicarse o no. | Casos con una escritura indeterminada |
| Búsqueda con memoria | Hace posible verificar historias medianas. | Nodos con y sin memoria |
| Método Jepsen | Reproduce el fallo con un generador y un calendario, no con esperanza. | Almacenes defectuosos y detección |
| Comprobación débil | Muestra por qué mirar valores no basta. | 0 detecciones frente a verificador |

## Conceptos y decisiones

### 1. Qué promete la linealizabilidad

Herlihy y Wing definen la linealizabilidad para objetos concurrentes: cada operación parece ocurrir de forma instantánea en un punto entre su invocación y su respuesta, y el orden de esos puntos respeta el orden en tiempo real y la especificación secuencial del objeto. La causa de que sea la promesa útil es que coincide con la intuición de una sola copia: si una escritura terminó antes de que otra operación empezara, la segunda la ve. Si dos operaciones se solapan, el sistema puede ordenarlas de cualquier manera, pero debe elegir una y mantenerla para todos. El límite es que habla de un objeto cada vez: dos registros linealizables por separado no dan por sí solos una transacción sobre ambos, que es el terreno de `SE-P32-C013`.

### 2. Historias: invocación, respuesta e incertidumbre

Una historia es la lista de operaciones con el instante de invocación, el de respuesta y el valor observado. El instante en que el sistema aplicó la operación nunca se registra; por eso hay que buscarlo. Una operación cuyo cliente no recibió respuesta (tiempo agotado, caída) queda con respuesta «infinita»: es concurrente con todo lo que empieza después y pudo aplicarse o no. Una escritura así no se exige en el orden final, pero puede usarse para explicar una lectura posterior. Una lectura sin respuesta no devuelve nada que comprobar, y el modelo de esta clase la descarta. El límite es el contrario: si se descartan demasiadas operaciones indeterminadas, el verificador pierde la evidencia que podría delatar el fallo.

### 3. El verificador de Wing y Gong, y la memoria de Lowe

La búsqueda funciona así: de las operaciones sin colocar, solo puede ir ahora una cuya invocación no sea posterior a la respuesta más temprana de las que faltan (si no, alguna terminó antes y debería ir primero). Se prueba cada candidata: una escritura cambia el valor del registro; una lectura solo es válida si devuelve el valor actual. Si se coloca todo lo que respondió, la historia es linealizable; si ninguna rama funciona, no lo es. Sin memoria, la misma pareja (operaciones ya colocadas, valor del registro) se explora una y otra vez por caminos distintos; Lowe propone recordar los estados ya vistos y descartar los repetidos. El límite es que el peor caso sigue siendo exponencial en la concurrencia.

### 4. El método Jepsen

Una prueba al estilo Jepsen tiene cuatro piezas: un generador que produce operaciones concurrentes, un agente que inyecta fallos (particiones de red, caídas de procesos, relojes desviados), un registro de lo que cada cliente invocó y recibió, y un verificador. La causa de su utilidad es que el fallo se provoca de forma deliberada y repetible, en vez de esperar a que ocurra. Su límite es de cobertura: solo se prueban las operaciones y los calendarios que el generador y el agente producen, y un sistema sin hallazgos solo queda sin hallazgos para ellos.

### 5. Anomalías ocurridas y anomalías observables

Una escritura perdida que otra escritura posterior tapa, o una lectura vieja que casualmente coincide con el valor actual, ocurrieron pero no dejan huella en la historia. La consecuencia práctica es que la tasa de detección no es la tasa del fallo: depende de cuántas lecturas siguen a las escrituras y de la duración de las operaciones. Para subir la detección se aumentan las lecturas tras cada escritura, se acortan los intervalos entre operaciones y se repite con calendarios distintos.

### Qué detecta cada comprobación en 1 500 historias por almacén

El experimento genera historias de 5 clientes con 6 operaciones cada uno sobre un registro de un valor, y cada operación se aplica en un instante entre su invocación y su respuesta. Un almacén correcto es la referencia; tres defectuosos introducen lecturas viejas (20 % de las lecturas), escrituras perdidas (4 % de las escrituras) o un cerebro dividido durante una ventana. Antes de mirar la figura, predice cuál de los tres será más fácil de detectar.

```bash
python scripts/experiments_part32_amp.py linealizabilidad
```

En las 1 500 historias del almacén correcto el verificador declara 0 no linealizables, de modo que no inventa fallos; con lecturas viejas declara 962, con escrituras perdidas 21 y con cerebro dividido 404. La comprobación débil, que solo exige que cada lectura devuelva el valor inicial o alguno escrito, detecta 0 en los cuatro almacenes. Además, 7 de 7 autopruebas con historias escritas a mano dan el veredicto esperado.

![Barras agrupadas: en 1 500 historias por almacén, el almacén correcto produce 0 no linealizables; las lecturas viejas, 962; las escrituras perdidas, 21; y el cerebro dividido, 404; una comprobación débil que solo mira si cada lectura devuelve algún valor escrito no detecta ninguna en ningún almacén.](../../../content/part-32/figures/se-p32-c014-historias-no-linealizables-por-almacen.svg)

**Cómo leer la figura.** Cada grupo es un almacén y cada barra, cuántas de 1 500 historias se declaran no linealizables: la verde con el verificador y la coral con la comprobación débil. La coral queda en cero en los cuatro grupos porque todo valor leído fue escrito alguna vez; lo que falla es el orden, que solo el verificador examina.

**Dónde deja de valer:** las historias son sintéticas (5 clientes, 6 operaciones, valores del 1 al 4) y los almacenes defectuosos son modelos propios; no dicen con qué frecuencia falla un producto real.

### Anomalía ocurrida frente a anomalía visible

El experimento cuenta también las historias en que la anomalía realmente ocurrió: con lecturas viejas, 1 406 de 1 500 contienen una lectura que devolvió un valor distinto del actual y 962 se declaran no linealizables; con escrituras perdidas, 580 contienen una escritura perdida y solo 21 se declaran no linealizables; con cerebro dividido, 1 494 usaron la copia separada y 404 se declaran no linealizables.

![Barras agrupadas: con lecturas viejas, 1 406 de 1 500 historias contienen una lectura que devolvió un valor distinto del actual y 962 se declaran no linealizables; con escrituras perdidas, 580 contienen una escritura perdida y solo 21 se declaran no linealizables; con cerebro dividido, 1 494 usaron la copia separada y 404 se declaran no linealizables.](../../../content/part-32/figures/se-p32-c014-anomalias-ocurridas-y-detectadas.svg)

**Cómo leer la figura.** Cada grupo compara dos medidas de un mismo almacén: la barra dorada son las historias en que la anomalía ocurrió y la coral, las que el verificador pudo condenar. La distancia entre ambas es la anomalía que ocurrió sin dejar huella: casi total en las escrituras perdidas, que se tapan con la siguiente escritura.

**Dónde deja de valer:** la proporción depende del volumen de escrituras, de cuántas lecturas siguen a cada una y de la duración de las operaciones del modelo; con otro generador cambiaría.

### El costo de buscar un orden

Con la misma generación se mide cuántos nodos explora la búsqueda según el número de clientes, con y sin memoria de estados visitados, sobre 100 historias del almacén correcto por tamaño. Con 2 clientes (8 operaciones) la media es 9,4 nodos con y sin memoria; con 4, 24,4 y 27,8; con 6, 116,1 y 827,9; con 8, 845,2 y 5 776,9; y con 10 clientes (40 operaciones), 2 770,1 con memoria y 10 759,4 sin ella, donde además 46 de 100 historias agotan el tope de 20 000 nodos. El máximo con memoria llega a 26 346 nodos con 10 clientes.

![Barras agrupadas en escala logarítmica con los nodos explorados de media: con 2 clientes (8 operaciones) 9,4 con y sin memoria; con 4, 24,4 y 27,8; con 6, 116,1 y 827,9; con 8, 845,2 y 5 776,9; con 10 clientes (40 operaciones), 2 770,1 con memoria y 10 759,4 sin memoria, que además agota el tope de 20 000 nodos en 46 de 100 historias.](../../../content/part-32/figures/se-p32-c014-nodos-explorados-segun-los-clientes.svg)

**Cómo leer la figura.** El eje vertical es logarítmico: cada marca vale diez veces la anterior. Cada grupo es un número de clientes y las dos barras, la búsqueda con memoria (verde) y sin ella (coral). La brecha crece con la concurrencia porque más operaciones solapadas generan más caminos que llegan al mismo estado.

**Dónde deja de valer:** la media sin memoria está truncada en 20 000 nodos y por eso subestima el costo real; los nodos son los de esta implementación y no tiempo.

### Operaciones sin respuesta

Se repite la medición con 6 clientes y 5 operaciones cada uno, variando la proporción de operaciones sin respuesta: 0 %, 5 %, 15 % y 30 %. Los nodos medios son 132,2, 158,3, 129,6 y 97,2; los máximos, 950, 1 530, 2 841 y 1 437. No hay una tendencia monótona.

![Barras agrupadas con los nodos explorados de media y máximos para 0, 5, 15 y 30 por ciento de operaciones sin respuesta: medias de 132,2, 158,3, 129,6 y 97,2; máximos de 950, 1 530, 2 841 y 1 437; no crecen de forma sistemática porque las lecturas sin respuesta se descartan y quedan menos operaciones.](../../../content/part-32/figures/se-p32-c014-nodos-segun-las-operaciones-sin-respuesta.svg)

**Cómo leer la figura.** Cada grupo es una proporción de operaciones sin respuesta; la barra verde es la media de nodos y la coral, el máximo de 300 historias. Una escritura indeterminada abre más caminos, pero el modelo descarta las lecturas sin respuesta y hay menos operaciones que colocar: los dos efectos casi se compensan.

**Dónde deja de valer:** no prueba que las operaciones indeterminadas sean baratas; con más escrituras sin respuesta y más operaciones por cliente el costo sube.

## Definiciones de trabajo

- **[historia](../../../glosario/entradas/h/historia.md):** lista de operaciones con el instante de invocación, el de respuesta y el valor devuelto.
- **[linealizable](../../../glosario/entradas/l/linealizable.md):** historia para la que existe un orden total de las operaciones, que respeta el tiempo real y la especificación secuencial del objeto.
- **[operación indeterminada](../../../glosario/entradas/o/operacion-indeterminada.md):** operación sin respuesta, que pudo aplicarse o no.
- **[memoria de estados visitados](../../../glosario/entradas/m/memoria-de-estados-visitados.md):** conjunto de pares (operaciones colocadas, valor del registro) ya explorados y descartados.
- **[nemesis](../../../glosario/entradas/n/nemesis.md):** componente de una prueba Jepsen que inyecta fallos (particiones, caídas, relojes).

Las definiciones son operativas para un registro de la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El fragmento es un verificador completo para un registro con valor inicial 0. Antes de ejecutarlo, predice el veredicto de cada historia.

```python
INF = 10**9

def linealizable(ops):
    """ops: (invocacion, respuesta, 'w'|'r', valor). Registro con valor inicial 0."""
    n, vistos = len(ops), set()
    pedidas = sum(1 << i for i, o in enumerate(ops) if o[1] != INF)
    def buscar(mask, val):
        if mask & pedidas == pedidas:
            return True
        if (mask, val) in vistos:
            return False
        tope = min(ops[j][1] for j in range(n) if not mask >> j & 1)
        for i in range(n):
            if mask >> i & 1 or ops[i][0] > tope:
                continue
            _, _, tipo, v = ops[i]
            if tipo == "w" and buscar(mask | 1 << i, v):
                return True
            if tipo == "r" and v == val and buscar(mask | 1 << i, val):
                return True
        vistos.add((mask, val))
        return False
    return buscar(0, 0)

buena = [(0, 5, "w", 1), (1, 2, "r", 0), (3, 4, "r", 1)]
mala = [(0, 1, "w", 1), (2, 3, "r", 0)]
print("concurrente:", linealizable(buena))
print("lectura vieja tras escritura terminada:", linealizable(mala))
```

Resultado ejecutado: `concurrente: True` y `lectura vieja tras escritura terminada: False`. En la primera, la lectura que devuelve 0 cae antes del punto de la escritura y la que devuelve 1, después, ambas dentro de la escritura que dura de 0 a 5. En la segunda, la escritura terminó en 1 y la lectura empezó en 2: ningún orden válido puede poner la lectura antes.

## Ejemplo profesional

La plataforma prueba su almacén de notas con un ciclo: un generador lanza 5 clientes que escriben y leen un valor durante 30 segundos; una nemesis aísla un nodo, lo restaura y luego reinicia el líder; cada cliente registra invocaciones y respuestas, y las escrituras con tiempo agotado se marcan indeterminadas; al final un verificador revisa la historia y, si falla, extrae la ventana mínima de operaciones que no tiene orden. Antes de cada versión se repite con calendarios distintos y semillas guardadas. Compara con la práctica anterior en tres casos: una lectura vieja tras confirmar, una escritura perdida tras un cambio de líder y una división de la red.

## Práctica guiada

1. Dibuja a mano los intervalos de la historia `buena` y de la `mala` y decide cuál es linealizable antes de ejecutar el verificador.
2. Ejecuta el ejemplo mínimo y cambia la lectura de la primera historia a 2; explica el nuevo veredicto.
3. Añade a la segunda historia una escritura sin respuesta de valor 0 que empiece en 0 y comprueba si deja de fallar; explica por qué.
4. Ejecuta `python scripts/experiments_part32_amp.py linealizabilidad` y rellena la tabla de no linealizables por almacén.
5. Calcula, para cada almacén, la proporción entre historias con anomalía ocurrida y declaradas no linealizables y explica la menor.
6. Desactiva la memoria en tu verificador y mide los nodos con 8 y 10 clientes; compara con la figura de costo.
7. Entrega `linealizabilidad-log.md` y pide a otra persona que invente un defecto de almacén que tu verificador no detecte en 1 500 historias.

## Ejercicios

1. **Historias a mano:** decide si son linealizables tres historias de tres operaciones, una con dos lecturas concurrentes de valores distintos.
2. **Indeterminadas:** razona por qué una escritura sin respuesta no se exige en el orden final pero puede explicar una lectura.
3. **Generador:** diseña un generador que suba la detección de escrituras perdidas y justifica cada cambio con la figura de anomalías.
4. **Costo:** estima cuántas operaciones por cliente puedes permitir con 10 clientes si quieres menos de 5 000 nodos de media.

## Reto verificable

Entrega `linealizabilidad-log.md` con el veredicto de las dos historias del ejemplo, la tabla de 1 500 historias por almacén, la comparación con la comprobación débil y el costo con y sin memoria. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede nombrar un defecto cuya detección en esta carga sería baja. No se aprueba por mostrar que el almacén correcto pasa: debe mostrarse que los defectuosos fallan por el motivo correcto.

## Caso conductor

La plataforma de entregas guarda la nota y el plazo de cada estudiante en tres réplicas (`SE-P32-C009`) con consenso para el líder (`SE-P32-C011`). Ahora se comprueba la promesa: se registran las lecturas y escrituras del portal durante un calendario de caos (`SE-P32-C010`) y se verifica cada historia. Cambia después una sola decisión, permitir lecturas desde cualquier réplica, y revisa qué parte de la historia deja de ser linealizable. Recupera `SE-P32-C015`: el taller reproduce una carrera con un calendario fijo; esta clase explica con una medida por qué algunas anomalías aparecen en muchas historias y otras casi en ninguna.

## Preguntas frecuentes

### ¿Linealizable es lo mismo que consistente?

No. «Consistente» se usa para muchas cosas distintas. La linealizabilidad es una condición precisa sobre un objeto: orden total compatible con el tiempo real. Otros modelos, como la consistencia secuencial, exigen un orden total pero no que respete el tiempo real entre clientes distintos; son más débiles y por eso admiten lecturas viejas que la linealizabilidad prohíbe.

### ¿Cuántas historias hacen falta?

No hay un número universal. En el experimento, las lecturas viejas se detectaron en 962 de 1 500 historias y las escrituras perdidas en 21; con la segunda hacen falta miles de historias o un generador que lea tras cada escritura. Un cero es evidencia de las historias probadas, no del sistema.

### ¿Sirve para sistemas con transacciones?

No directamente. El verificador de esta clase trata un registro. Las historias de transacciones requieren otros métodos; Elle es un ejemplo citado en las fuentes, y no se desarrolla aquí.

### ¿Por qué no basta con un reloj global?

Porque los relojes de los nodos no están sincronizados con precisión. El verificador usa solo el orden que observan los clientes: una operación termina antes de que empiece otra desde el punto de vista de quien las registra.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **una comprobación de valores deja pasar un almacén que viola el orden**. Activa el almacén `lectura_vieja` (20 % de las lecturas devuelven un valor de hasta 12 pasos atrás) y compara los dos chequeos. **Síntoma:** la comprobación débil informa 0 de 1 500 historias con problema, mientras 1 406 contienen una lectura distinta del valor actual. **Hipótesis rivales:** (a) las lecturas viejas no ocurren; (b) ocurren pero el chequeo no mira el orden. **Prueba:** ejecuta el verificador sobre las mismas historias y obtén 962 no linealizables. **Causa:** el chequeo débil ignora el tiempo real, así que acepta valores reales en un orden imposible. **Corrección:** sustituirlo por el verificador y conservar el débil solo como filtro rápido. **Regresión:** las autopruebas, que fallan si la historia «lectura vieja tras escritura terminada» se acepta.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| El almacén «pasa» pero la lectura vieja llegó a producción | Se comprueba que el valor existió, no su orden | Verificar linealizabilidad sobre la historia con tiempo real |
| El verificador condena un almacén correcto | Se registró el instante de aplicación en lugar de invocación y respuesta | Registrar solo lo que ve el cliente |
| Una escritura con tiempo agotado se trata como fallida | Se ignora que pudo aplicarse | Marcarla como indeterminada, concurrente con todo lo posterior |
| La verificación no termina | Demasiados clientes u operaciones por historia | Acortar historias, usar memoria de estados y poner un tope |
| Cero hallazgos y confianza total | Pocas historias o pocas lecturas tras escribir | Subir las lecturas tras cada escritura y variar calendarios y semillas |

## Entorno y archivos clave

```text
work/SE-P32-C014/
├── README.md
├── jepsen_mini/
│   ├── generador.py
│   ├── almacenes.py
│   └── verificador.py
├── tests/test_autopruebas.py
└── evidence/linealizabilidad-log.md
```

El `README` declara plataforma, versión de Python, semillas (9000 a 9003 para los almacenes, 9500 más el número de clientes para el costo, 9700 más la proporción para las operaciones sin respuesta) y comandos. El experimento es `scripts/experiments_part32_amp.py linealizabilidad` y usa `random`, `statistics`, `json` y `sys`; los recuentos fueron idénticos en CPython en Windows y en Ubuntu bajo WSL2, y los nodos no son tiempo.

## Seguridad, ética y accesibilidad

- inyecta fallos solo en entornos de prueba aislados: una partición o un reinicio en producción afecta a personas reales;
- usa datos sintéticos en las historias y no registres notas ni identidades verdaderas de estudiantes;
- guarda las semillas y los calendarios para que otra persona reproduzca un hallazgo sin repetir el daño;
- documenta cada hallazgo con una historia mínima en texto y con los valores explicados, no solo con un gráfico o un color;
- no presentes como defecto de un producto concreto un resultado obtenido con un modelo propio.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «prueba que este almacén es consistente» suele escribir pruebas de valores o una sola ejecución secuencial. Pídele que genere un generador concurrente, registre invocaciones y respuestas, trate las escrituras sin respuesta como indeterminadas, pase un verificador contra un almacén correcto y contra uno defectuoso conocido y declare cuántas historias probó. Revisa especialmente si registró el instante de aplicación en lugar de lo observado por el cliente y si descarta operaciones difíciles de explicar: son los dos atajos que hacen que un verificador diga siempre que sí.

## Transferencia

Traslada el experimento a otro objeto con especificación secuencial simple, como una cola o un contador, o a otro dominio persistente (por ejemplo, un servicio de reservas ficticio): cambia las operaciones y la especificación y conserva el procedimiento de generar, registrar, verificar y medir el costo. La transferencia está lograda cuando explicas qué dependía del registro con valores del 1 al 4 y qué es un principio general de comprobar consistencia.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de por qué una lectura vieja usa un valor real y aun así viola el modelo |
| corrección | verificador que supera las siete autopruebas y reproduce las cifras |
| diseño | generador y fallos justificados por la anomalía que cada uno hace visible |
| diagnóstico | reproducción del caso en que el chequeo débil acepta un almacén defectuoso |
| incertidumbre | declaración de lo que no se probó: sistemas reales, transacciones y calendarios no generados |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- [Herlihy, M. P. y Wing, J. M., «Linearizability: A Correctness Condition for Concurrent Objects», ACM TOPLAS 12(3), 1990](https://cs.brown.edu/~mph/HerlihyW90/p463-herlihy.pdf) — definición de linealizabilidad; autoridad: autores del concepto (copia alojada por uno de ellos).
- Wing, J. M. y Gong, C., «Testing and verifying concurrent objects», Journal of Parallel and Distributed Computing 17(1–2), 1993 (enlace no verificado en esta ejecución; búscalo por título) — búsqueda de un orden válido sobre una historia; autoridad: revista científica.
- [Lowe, G., «Testing for linearizability»](https://www.cs.ox.ac.uk/people/gavin.lowe/LinearizabilityTesting/paper.pdf) — verificación con memoria de estados; autoridad: autor y Universidad de Oxford.
- [Jepsen: Analyses](https://jepsen.io/analyses) — análisis publicados de sistemas distribuidos con el método; autoridad: Jepsen.
- [Jepsen: Consistency Models](https://jepsen.io/consistency) — mapa de modelos de consistencia, entre ellos la linealizabilidad y la secuencial; autoridad: Jepsen.
- [Jepsen (repositorio)](https://github.com/jepsen-io/jepsen) — marco de pruebas con generadores y nemesis; autoridad: proyecto Jepsen.
- [Knossos (repositorio)](https://github.com/jepsen-io/knossos) — verificador de linealizabilidad de Jepsen; autoridad: proyecto Jepsen.
- [Porcupine (repositorio)](https://github.com/anishathalye/porcupine) — verificador de linealizabilidad en Go; autoridad: autor del proyecto.
- [Kingsbury, K. y Alvaro, P., «Elle: Inferring Isolation Anomalies from Experimental Observations»](https://arxiv.org/abs/2003.10554) — método para historias de transacciones; autoridad: preimpresión en arXiv.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real. Los enlaces con dirección se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron con código 200; la referencia de Wing y Gong se cita por título porque no se comprobó, y la página de la ACM de Herlihy y Wing respondió 403 a un cliente automatizado, por lo que se enlaza la copia alojada en cs.brown.edu.

## Límites y siguiente paso

Se ejecutaron cuatro experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se verificó ningún sistema real: el registro, los almacenes defectuosos, el generador y los calendarios los escribió el autor, y el verificador trata un solo registro, sin transacciones. El bloque continúa con el taller: `SE-P32-C015` reúne estas ideas en una carrera y un fallo parcial reproducibles, y `SE-P32-C016` las convierte en un servicio distribuido con degradación.

## Glosario

- **[punto de linealización](../../../glosario/entradas/p/punto-de-linealizacion.md):** instante, entre invocación y respuesta, en que una operación parece surtir efecto.
- **[tiempo real](../../../glosario/entradas/t/tiempo-real.md):** orden en que los clientes observan que una operación termina antes de que otra empiece.
- **[consistencia secuencial](../../../glosario/entradas/c/consistencia-secuencial.md):** modelo en que existe un orden total que respeta el orden de cada cliente, pero no necesariamente el tiempo real entre clientes.
- **[historia mínima](../../../glosario/entradas/h/historia-minima.md):** conjunto más pequeño de operaciones de una historia que sigue sin tener orden válido.
- **[prueba de leyes](../../../glosario/entradas/p/prueba-de-leyes.md):** comprobación de una propiedad con muchos casos aleatorios, que no es una demostración.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Consistencia secuencial](../../../glosario/entradas/c/consistencia-secuencial.md) · [Historia](../../../glosario/entradas/h/historia.md) · [Historia mínima](../../../glosario/entradas/h/historia-minima.md) · [Linealizabilidad](../../../glosario/entradas/l/linealizabilidad.md) · [Linealizable](../../../glosario/entradas/l/linealizable.md) · [Memoria de estados visitados](../../../glosario/entradas/m/memoria-de-estados-visitados.md) · [Nemesis](../../../glosario/entradas/n/nemesis.md) · [Operación indeterminada](../../../glosario/entradas/o/operacion-indeterminada.md) · [Prueba de leyes](../../../glosario/entradas/p/prueba-de-leyes.md) · [Punto de linealización](../../../glosario/entradas/p/punto-de-linealizacion.md) · [Tiempo real](../../../glosario/entradas/t/tiempo-real.md).

---

[← SE-P32-C013 — Transacciones distribuidas y 2PC](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md) · [↑ Parte 32](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P32-C014.html) · [SE-P32-C015 — Taller: reproducir una carrera y un fallo parcial →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c015-taller-reproducir-una-carrera-y-un-fallo-parcial/README.md)
