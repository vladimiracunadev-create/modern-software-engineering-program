# SE-P32-C012 — CRDT y replicación sin coordinación

[← SE-P32-C011 — Raft en la práctica](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md) · [↑ Parte 32](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P32-C012.html) · [SE-P32-C013 — Transacciones distribuidas y 2PC →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de resolver los conflictos de réplicas escribiendo «gana el último» por reflejo, y puedas elegir con evidencia entre coordinar (consenso, como en Raft), sobrescribir (último escritor gana) o diseñar el dato para que cualquier orden de mensajes converja (tipos de datos replicados sin conflicto, CRDT). Debes poder explicar qué leyes hacen que un CRDT converja, medir cuántas escrituras pierde cada estrategia y reconocer las invariantes que un CRDT no puede proteger.

**Por qué aparece aquí.** `SE-P32-C011` mostró cómo un clúster Raft logra un orden único de operaciones a cambio de una mayoría disponible. Esta clase pregunta qué pasa cuando no hay mayoría, o no se quiere pagar su latencia: réplicas que aceptan escrituras por separado y se reconcilian después. Prepara a `SE-P32-C013`, donde el compromiso en dos fases vuelve a coordinar, y a `SE-P32-C014`, donde se comprueba qué garantía ofrece de verdad un almacén.

**Error conceptual que debe corregir.** Creer que «consistencia eventual» significa «al final el resultado es correcto». Que las réplicas acaben iguales (convergencia) no dice nada sobre si conservan lo que los clientes escribieron: un contador con último-escritor-gana converge y pierde más de la mitad de los incrementos.

**Secuencia de aprendizaje.** Antes de ejecutar, predices qué fracción de incrementos pierde un contador replicado con último-escritor-gana; luego mides ese contador frente a un contador G con los mismos mensajes; después compruebas con estados aleatorios las tres leyes de la unión de varias definiciones de `merge`; a continuación comparas un conjunto con último-escritor-gana y un OR-Set; y por último intentas mantener «saldo no negativo» con un contador PN y con cupos. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación sin mirarla.

**Evidencia de aprendizaje.** `crdt-log.md` con tu predicción y la cifra medida de incrementos perdidos, la tabla de leyes incumplidas por cada `merge`, la comparación entre conjuntos, el resultado del experimento de saldo y una nota que diga para qué dato de tu propio servicio usarías un CRDT y para cuál exigirías coordinación.

**Límite de la conclusión.** Las réplicas, los mensajes y los relojes son un modelo del autor con semillas fijas: 5 réplicas, 30 % de pérdida y 20 % de duplicados de mensajes, relojes lógicos. No miden ninguna base de datos real ni su latencia, y los porcentajes dependen de cuántas operaciones concurren entre sincronizaciones.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| Shapiro, Preguiça, Baquero y Zawirski, «Conflict-free Replicated Data Types» (informe de investigación, 2011; copia en HAL) | Define los CRDT y la convergencia fuerte eventual, y presenta variantes basadas en estado y en operaciones, con ejemplos como contadores y conjuntos. | No dice cuánto metadato cuesta un diseño concreto en tu servicio. |
| crdt.tech | Reúne la bibliografía, las implementaciones y los recursos de la comunidad sobre CRDT. | No es una norma ni valida ninguna implementación. |
| Jepsen, «Consistency Models» | Presenta un mapa de modelos de consistencia y sus relaciones, útil para situar la convergencia eventual frente a otros modelos. | No mide el comportamiento de un producto concreto. |
| Lamport, «Time, Clocks, and the Ordering of Events in a Distributed System» (CACM, 1978; no verificado) | Introduce el reloj lógico y la relación «ocurre antes», base de las marcas de tiempo del experimento. | No justifica que un reloj lógico decida bien qué escritura «merece» ganar. |
| Python, documentación de `random` | Explica el generador con semilla que hace reproducibles los experimentos. | No garantiza resultados idénticos entre versiones de Python distintas del modelo declarado. |

## Antes de empezar

Recupera `SE-P32-C009` (replicación) y `SE-P32-C011` (Raft): hay un registro único y ordenado que todas las réplicas aplican. La pregunta activa es: **si dos réplicas aceptan cada una un incremento al mismo tiempo y luego se sincronizan, ¿cuántos incrementos cuenta el contador?**

## Prerrequisitos

- Haber completado `SE-P32-C009` y `SE-P32-C011`, o poder explicar qué es una réplica y qué garantiza un registro replicado por consenso.
- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar (`random`, `json`, `sys`).
- Entender la diferencia entre un orden total de operaciones y un orden parcial («ocurre antes»).
- Saber qué es un conjunto y el máximo de dos números; la unión de estados se construye con ambos.

## Problema auténtico

La plataforma de entregas muestra un contador de «entregas recibidas hoy» y una lista de «etiquetas de curso». Tres réplicas, en tres regiones, aceptan escrituras aunque la red entre ellas se corte. Cada una guarda el valor del contador y una marca de tiempo; al sincronizarse, gana la marca más alta. Una semana después, el contador marca la mitad de lo que muestran los registros del servidor, y una etiqueta que alguien añadió reaparece borrada cuando otra persona quitó una versión anterior. Las réplicas están de acuerdo entre sí: el defecto no es que diverjan, sino que acuerdan un valor equivocado.

## Objetivos observables

Al terminar podrás:

1. explicar por qué un contador de leer-sumar-escribir con último-escritor-gana pierde incrementos y medir cuántos;
2. enunciar las tres leyes de la unión (conmutativa, asociativa, idempotente) y comprobarlas con estados aleatorios para varias definiciones de `merge`;
3. construir un contador G y un OR-Set y explicar qué metadato guarda cada uno y qué cuesta;
4. comparar un conjunto con último-escritor-gana y un OR-Set, y decir qué intención del usuario protege cada uno;
5. reconocer una invariante que un CRDT no protege (saldo no negativo) y proponer una coordinación mínima (cupos).

## Mapa conceptual

![Diagrama de flujo con 8 pasos. Recorrido: «Operación local»; luego «Estado de la réplica»; luego «Envío de estado o de operaciones»; luego «Red: pérdida, duplicados, desorden» y «Leyes: conmutativa, asociativa, idempotente»; luego «Unión merge en otra réplica» y «Invariante no local»; luego «Convergencia».](../../../site/assets/figures/mermaid-4ccead5042.svg)

El mapa se lee de izquierda a derecha: cada réplica opera sin consultar a las demás, los estados viajan por una red que falla, y la unión los recibe en cualquier orden y cualquier número de veces. Las leyes son la condición para que la unión sea segura; la flecha punteada marca el límite: converger no garantiza una invariante que involucre a varias réplicas.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Convergencia frente a conservación | Un valor único no es un valor correcto. | Incrementos perdidos por un contador LWW |
| Leyes de la unión | Son lo que permite ignorar el orden y los duplicados. | Pruebas de leyes por cada `merge` |
| Contadores G y PN | Muestran cómo repartir el estado por réplica evita sobrescribir. | Contador G exacto en 300 ejecuciones |
| Conjuntos OR-Set | Muestran qué es «quitar solo lo visto» y su costo en metadatos. | Altas perdidas y etiquetas acumuladas |
| Invariantes no locales | Fijan el límite de lo que se puede hacer sin coordinar. | Saldo negativo con contador PN |

## Conceptos y decisiones

### 1. Convergencia no es corrección

Las réplicas convergen cuando, al recibir los mismos mensajes, acaban en el mismo estado. Es una propiedad de acuerdo, no de contenido. Un registro con último-escritor-gana converge siempre porque la regla «gana la marca más alta» es determinista; por eso es tan popular. Su causa de pérdida es mecánica: en un contador, la operación «incrementar» se implementa como leer el valor, sumar uno y escribir el resultado con una marca nueva. Dos réplicas que parten de 7 escriben las dos 8; una gana y la otra se descarta, aunque había dos incrementos. El efecto no depende de que los mensajes se pierdan, sino de que concurran. El límite: con una sola réplica que escribe, la regla no pierde nada.

### 2. Unión de estados y las tres leyes

Un CRDT basado en estado define un conjunto de estados con una unión `merge(a, b)` que debe cumplir tres leyes: conmutativa (`merge(a,b) = merge(b,a)`), asociativa (`merge(merge(a,b),c) = merge(a,merge(b,c))`) e idempotente (`merge(a,a) = a`). La causa de pedirlas es la red: el desorden exige la conmutatividad y la asociatividad, los reenvíos exigen la idempotencia. Con ellas, cualquier orden y cualquier cantidad de copias de los mismos estados dan el mismo resultado. Un ejemplo de lo que falla: sumar los estados como unión no es idempotente, porque recibir el mismo estado dos veces lo cuenta dos veces. El límite: comprobar las leyes con muestras aleatorias detecta defectos, no demuestra su ausencia.

### 3. Contador G y contador PN

El contador G (solo crece) guarda un componente por réplica; cada réplica solo incrementa el suyo, y la unión toma el máximo de cada componente. El valor es la suma de los componentes. Como nadie escribe el componente de otra réplica, no hay escrituras que se pisen, y como el máximo es conmutativo, asociativo e idempotente, los duplicados y el desorden son inofensivos. El contador PN usa dos contadores G, uno para sumas y otro para restas. El costo es un componente por réplica, que crece con el número de réplicas que alguna vez escribieron. El límite: el valor puede ser cualquier número, también uno negativo.

### 4. Conjuntos: LWW por elemento frente a OR-Set

Un conjunto con último-escritor-gana guarda por elemento una marca de alta y una de baja y decide por comparación. Un OR-Set (observado y eliminado) etiqueta cada alta con un identificador único; una baja elimina solo las etiquetas que la réplica que la ejecutó había visto. Si otra réplica añade el mismo elemento al mismo tiempo, su etiqueta nueva no estaba en la baja y sobrevive: «un alta concurrente gana». Esa semántica es una elección de diseño, no la verdad: otro diseño podría preferir que la baja gane. El costo es que las etiquetas eliminadas deben recordarse para que un estado viejo que aún las contiene no las resucite, así que los metadatos crecen hasta que se pueden podar.

### 5. Invariantes no locales y coordinación mínima

Una invariante local se comprueba con el estado de una réplica («el título tiene menos de 120 caracteres»). Una no local depende de lo que todas hayan hecho («el saldo no es negativo»). Un CRDT garantiza que las réplicas coincidan, no que cada decisión local fuera compatible con las demás: dos réplicas pueden aceptar retiros que juntos superan el saldo. Para protegerla hay que coordinar, aunque sea poco: repartir el saldo en cupos por réplica convierte una comprobación global en una local, a cambio de rechazar peticiones que el saldo total habría cubierto. El límite: reasignar cupos entre réplicas vuelve a pedir coordinación.

### Incrementos perdidos con LWW

El experimento ejecuta 300 veces un contador de 5 réplicas con 100 incrementos cada vez (30 000 en total); cada incremento se difunde con 30 % de pérdida, 20 % de duplicados y orden aleatorio, y al final hay una sincronización completa. Se usan tres implementaciones con los mismos mensajes: último-escritor-gana, contador G y una suma sin identificador de operación (cada copia recibida suma).

![Barras con el porcentaje de incrementos perdidos tras sincronizar del todo: un contador que guarda el valor con la marca de tiempo más alta pierde el 53,93 por ciento (16 179 de 30 000), el 51,69 por ciento incluso sin pérdida ni duplicados de mensajes; un contador G con un componente por réplica no pierde ninguno y acierta el total en las 300 ejecuciones.](../../../content/part-32/figures/se-p32-c012-incrementos-perdidos-con-lww-y-contador-g.svg)

**Cómo leer la figura.** Cada barra es un contador y su longitud, el porcentaje de incrementos que no aparece en el valor final. El contador G cuenta los 30 000 sin errores en las 300 ejecuciones; el LWW pierde 16 179. Que el porcentaje apenas baje (51,69 %) sin pérdida ni duplicados de mensajes indica que la causa es la concurrencia y no la red. La suma sin identificador no se dibuja porque su error es otro: en las 300 ejecuciones las réplicas terminaron con valores distintos entre sí y se aplicaron 16 819 copias repetidas de operaciones ya vistas.

**Dónde deja de valer:** el porcentaje depende de cuántas operaciones concurren entre sincronizaciones (unas 3 por ronda entre 5 réplicas) y de que cada incremento sea leer, sumar y escribir; con una sola réplica que escribe, LWW no pierde nada, y los relojes lógicos del modelo no son los relojes de pared de un producto.

### Las leyes de la unión

Se generan 2 000 tríos de estados pequeños y aleatorios por cada definición de `merge` y se cuentan los casos que incumplen cada ley.

![Barras agrupadas: la unión por máximo del contador G y la unión de etiquetas del OR-Set no incumplen ninguna ley en 2 000 pruebas; la suma como unión no es idempotente en 1 991 de 2 000; el último-escritor-gana que resuelve los empates por orden de llegada no es conmutativo en 390 de 2 000, y el que los resuelve por mayor valor no incumple ninguna.](../../../content/part-32/figures/se-p32-c012-leyes-de-la-union-incumplidas.svg)

**Cómo leer la figura.** Cada grupo es una definición de `merge` y cada barra, una ley; la altura es el número de pruebas, de 2 000, que la incumplen. Lo que interesa son las barras que no son cero: la suma falla la idempotencia en 1 991 casos y el último-escritor-gana con empate «gana el segundo argumento» falla la conmutatividad en 390, porque con marcas iguales el resultado depende del orden de llegada. Cambiar el desempate a «el valor mayor» lo arregla sin tocar nada más.

**Dónde deja de valer:** se comprueban estados aleatorios pequeños; una prueba de leyes no es una demostración y 2 000 muestras podrían no tocar un caso raro. Tampoco comprueba que la semántica del tipo sea la que el usuario espera.

### Conjuntos: lo que protege cada diseño

Se ejecutan 500 veces tres réplicas con 40 operaciones de alta y baja sobre 8 elementos, con sincronizaciones parciales, y se comparan los dos diseños.

![Barras: en 500 ejecuciones de 40 operaciones, el último-escritor-gana por elemento pierde un alta que el OR-Set conserva en 349 ejecuciones (566 elementos) y nunca ignora una baja; ninguna de las dos estructuras deja de converger; para ello el OR-Set guarda 5 143 etiquetas eliminadas junto a 6 788 vivas.](../../../content/part-32/figures/se-p32-c012-conjunto-lww-frente-a-or-set.svg)

**Cómo leer la figura.** Las tres primeras barras cuentan ejecuciones y las dos últimas, etiquetas acumuladas, por eso se leen por separado. LWW pierde un alta en 349 de 500 ejecuciones (566 elementos en total) respecto de lo que conserva el OR-Set, y en ninguna ignora una baja. Ambos convergen en las 500: el desacuerdo es de intención. El OR-Set paga recordando 5 143 etiquetas eliminadas junto a 6 788 vivas.

**Dónde deja de valer:** «alta perdida» se mide contra la semántica del OR-Set, que es una elección y no la verdad; la poda de etiquetas exige saber qué vieron todas las réplicas, lo que es en sí una forma de coordinación, y las cifras son de 40 operaciones sobre 8 elementos.

### Saldo no negativo: lo que un CRDT no protege

Se simulan 1 000 cuentas con 100 unidades de saldo y entre 3 y 6 retiros de 20 a 60 unidades que llegan a réplicas al azar, con sincronización parcial del 30 %. Cada réplica con contador PN acepta un retiro si, con lo que ella sabe, el saldo alcanza; el diseño alternativo reparte el saldo en tres cupos fijos.

![Barras: con un contador PN y 100 unidades de saldo repartidas entre tres réplicas, 587 de 1 000 ejecuciones terminan con saldo negativo y se aceptan 3 023 retiros; con un cupo local fijo por réplica ninguna termina negativa, pero se aceptan solo 1 219 retiros y se rechazan 3 114 que el saldo global habría cubierto.](../../../content/part-32/figures/se-p32-c012-saldo-negativo-con-contador-pn-y-cupos.svg)

**Cómo leer la figura.** Las dos primeras barras son ejecuciones con saldo final negativo (de 1 000): 587 con contador PN, ninguna con cupos. Las tres siguientes son retiros: el contador PN acepta 3 023 y los cupos solo 1 219, y de los rechazados por cupo 3 114 habrían cabido en el saldo global. La invariante se protege rechazando peticiones legítimas.

**Dónde deja de valer:** los montos, las frecuencias de sincronización y los cupos iguales son supuestos; un cupo se puede reasignar entre réplicas, lo que reduce los rechazos pero reintroduce coordinación, y el conteo de rechazos evitables se mide solo frente a los retiros que los cupos aceptaron.

## Definiciones de trabajo

- **[réplica](../../../glosario/entradas/r/replica.md):** copia de un dato que acepta operaciones locales.
- **[convergencia](../../../glosario/entradas/c/convergencia.md):** propiedad de que réplicas que recibieron los mismos mensajes tienen el mismo estado.
- **[CRDT](../../../glosario/entradas/c/crdt.md):** tipo de dato replicado cuya unión cumple las tres leyes y por ello converge sin coordinación.
- **[unión (`merge`)](../../../glosario/entradas/u/union.md):** función que combina dos estados de un CRDT.
- **[OR-Set](../../../glosario/entradas/o/or-set.md):** conjunto en que cada alta lleva una etiqueta única y una baja elimina solo las etiquetas que había visto.
- **[invariante no local](../../../glosario/entradas/i/invariante-no-local.md):** condición que depende del estado de varias réplicas a la vez.

Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El fragmento implementa un contador G y un OR-Set de pocas líneas. Antes de ejecutarlo, predice qué valor ve cada réplica del contador tras recibir dos veces el mismo estado y si el elemento «p» sobrevive a una baja concurrente con un alta.

```python
class GCounter:
    def __init__(self, n):
        self.v = [0] * n
    def inc(self, i):
        self.v[i] += 1
    def merge(self, o):
        self.v = [max(a, b) for a, b in zip(self.v, o.v)]
    def value(self):
        return sum(self.v)

class ORSet:
    def __init__(self, rid):
        self.rid, self.n, self.vivas, self.muertas = rid, 0, set(), set()
    def add(self, e):
        self.n += 1
        self.vivas.add((e, (self.rid, self.n)))
    def remove(self, e):
        vistas = {t for t in self.vivas if t[0] == e}
        self.vivas -= vistas
        self.muertas |= vistas
    def merge(self, o):
        self.muertas |= o.muertas
        self.vivas = (self.vivas | o.vivas) - self.muertas
    def elementos(self):
        return sorted({e for e, _ in self.vivas})

a, b = GCounter(2), GCounter(2)
a.inc(0); a.inc(0); b.inc(1)
a.merge(b); a.merge(b); b.merge(a)
print("contador:", a.value(), b.value())

x, y = ORSet(0), ORSet(1)
x.add("p"); y.merge(x)
y.remove("p"); x.add("p")
x.merge(y); y.merge(x)
print("conjunto:", x.elementos(), y.elementos())
```

Resultado ejecutado: `contador: 3 3` y `conjunto: ['p'] ['p']`. La réplica `a` recibió dos veces el estado de `b` y el valor sigue siendo 3: el máximo es idempotente. La réplica `y` quitó la etiqueta que había visto; la `x` añadió otra etiqueta que `y` no conocía, así que «p» sobrevive en ambas. Es el comportamiento que el último-escritor-gana por elemento no garantiza.

## Ejemplo profesional

La plataforma separa sus datos replicados en tres grupos: contadores de uso (entregas recibidas, visitas) como contadores G; etiquetas y listas de seguimiento como OR-Set, con una poda programada cuando todas las réplicas confirman haber visto una baja; y las notas y el saldo de créditos, que tienen invariantes no locales, como datos coordinados con un registro por consenso (`SE-P32-C011`). Cada tipo declara su `merge`, sus tres pruebas de leyes y qué intención protege. Compara esta organización con la original en tres casos: dos incrementos concurrentes, una baja concurrente con un alta y un retiro que alcanzaba en cada réplica pero no en el total.

## Práctica guiada

1. Predice qué porcentaje de incrementos pierde el contador LWW y ejecuta `python scripts/experiments_part32_amp.py crdt`.
2. Localiza en la salida las 300 ejecuciones con pérdida del LWW y las 300 exactas del contador G.
3. Cambia la pérdida de mensajes a 0 y los duplicados a 0 en tu copia del experimento y explica por qué el LWW sigue perdiendo más de la mitad.
4. Escribe tu propia unión para un registro con marca y valor, pruébala con 2 000 estados aleatorios y corrige el desempate hasta que cumpla las tres leyes.
5. Implementa una baja que gane sobre un alta concurrente y explica qué intención de usuario protege frente al OR-Set.
6. Reproduce el saldo negativo con un contador PN y añade cupos; cuenta los rechazos evitables.
7. Entrega `crdt-log.md` y pide a otra persona que diga, para un dato de su servicio, si necesita coordinación.

## Ejercicios

1. **Contador:** escribe el contador PN con dos contadores G y comprueba que el valor puede ser negativo.
2. **Leyes:** diseña una unión que cumpla conmutativa y asociativa pero no idempotente, y encuentra un estado que la rompa.
3. **Conjunto:** explica qué pasa con el OR-Set si una réplica nunca recibe las etiquetas eliminadas y nunca se poda.
4. **Invariante:** propón una invariante de la plataforma que un CRDT no pueda proteger y la coordinación mínima que exigiría.

## Reto verificable

Entrega `crdt-log.md` con tu predicción y la cifra medida de incrementos perdidos, la tabla de leyes incumplidas, la comparación de conjuntos y el resultado del saldo. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede señalar un dato de su servicio que no debe replicarse sin coordinación. No se aprueba por afirmar que «converge»: debe mostrarse qué conserva y qué pierde.

## Caso conductor

La plataforma de entregas reparte contadores, etiquetas y créditos entre regiones. Recupera `SE-P32-C011`: el registro replicado por consenso da el orden único que aquí se evita. Cambia una sola decisión, permitir que una región cuente entregas mientras está aislada, y revisa qué tipo de dato la soporta sin pérdida (contador G), cuál exige una semántica de conflicto declarada (etiquetas) y cuál debe rechazar escrituras mientras no tenga mayoría (créditos).

## Preguntas frecuentes

### ¿Un CRDT reemplaza al consenso?

No. Resuelve los datos cuyas operaciones se pueden combinar sin importar el orden; no protege invariantes que dependan de varias réplicas, como el saldo no negativo del experimento (587 de 1 000 ejecuciones terminaron negativas con un contador PN).

### ¿Por qué no usar siempre último-escritor-gana?

Porque sobrescribe: en el experimento un contador así perdió el 53,93 % de los incrementos. Sirve para datos donde solo importa el valor más reciente y las escrituras concurrentes son raras o intercambiables.

### ¿Los CRDT basados en operaciones y en estado son equivalentes?

Resuelven el mismo problema con costos distintos: el estado se reenvía entero o por diferencias y tolera duplicados; las operaciones son pequeñas pero exigen que la entrega no repita ni pierda mensajes. La suma sin identificador del experimento aplicó 16 819 copias repetidas.

### ¿El metadato de un OR-Set siempre crece?

Crece hasta que se pueda podar con seguridad, lo que exige saber qué ha visto cada réplica. En el experimento acumuló 5 143 etiquetas eliminadas junto a 6 788 vivas.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **las réplicas coinciden y falta la mitad de los incrementos**. Ejecuta el contador LWW con 5 réplicas. **Síntoma:** todas las réplicas muestran el mismo valor y es muy inferior al número de operaciones. **Hipótesis rivales:** (a) se perdieron mensajes; (b) los incrementos concurrentes se sobrescriben. **Prueba:** repite con 0 % de pérdida y 0 % de duplicados: sigue perdiendo el 51,69 %. **Causa:** leer-sumar-escribir con marca más alta descarta una de dos escrituras concurrentes. **Corrección:** contador G con un componente por réplica. **Regresión:** una prueba que ejecute las operaciones en varias réplicas y compruebe que el valor final es el total.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| Faltan incrementos aunque las réplicas coinciden | Se confunde convergencia con conservación | Un componente por réplica y unión por máximo |
| Un contador crece al reenviar mensajes | Unión no idempotente (suma) | Máximo por componente o deduplicación por identificador |
| Dos réplicas difieren con marcas iguales | Desempate que depende del orden de llegada | Desempate determinista (identificador de réplica o valor) |
| Una etiqueta reaparece tras borrarla | Se olvidaron las etiquetas eliminadas | Recordar las etiquetas hasta podarlas con seguridad |
| El saldo queda negativo | Invariante no local sin coordinación | Cupos o consenso para esa operación |

## Entorno y archivos clave

```text
work/SE-P32-C012/
├── README.md
├── crdt/
│   ├── contador_g.py
│   └── or_set.py
├── tests/
│   └── test_leyes.py
└── evidence/crdt-log.md
```

El `README` declara plataforma, versión de Python, semillas y comandos. El experimento es `scripts/experiments_part32_amp.py crdt` y usa `random`, `json` y `sys`; los recuentos fueron idénticos en Windows y en Ubuntu bajo WSL2 y no se usan tiempos como resultado. Las semillas del experimento son 4141 y 4142 (contador), 5252 (conjunto), 6363 (saldo) y 3232 (leyes).

## Seguridad, ética y accesibilidad

- usa datos sintéticos: los contadores y las etiquetas del experimento no contienen datos de estudiantes;
- una baja que «reaparece» puede ser un problema de privacidad: un dato borrado a petición de una persona debe borrarse también de los metadatos, no solo ocultarse;
- no uses un contador sin invariante para decisiones con consecuencias económicas o académicas (notas, créditos);
- documenta qué intención protege cada tipo de dato para que quien resulte afectado por un conflicto pueda entender la decisión;
- describe las figuras con texto equivalente, como las de esta clase, para que no dependan del color.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «sincroniza estas réplicas» suele elegir último-escritor-gana por ser lo más corto de escribir. Pídele que declare qué ocurre con dos escrituras concurrentes, que escriba pruebas de las tres leyes para cada unión y que liste las invariantes no locales del dato. Revisa especialmente si el contador lee, suma y escribe: es el mismo defecto que perdió el 53,93 % de los incrementos.

## Transferencia

Traslada el experimento a otro dominio persistente (por ejemplo, un servicio ficticio de reservas con un contador de plazas y una lista de espera): cambia los datos y conserva el procedimiento de medir pérdidas, comprobar leyes y buscar invariantes no locales. La transferencia está lograda cuando explicas qué dependía del modelo de 5 réplicas y qué es un principio general.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de la diferencia entre converger y conservar escrituras |
| corrección | cifras de pérdidas, leyes y saldo reproducibles |
| diseño | elección del tipo de dato justificada por la intención que protege |
| diagnóstico | reproducción del contador que pierde incrementos con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se probó: bases reales, latencia y poda de metadatos |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- [Shapiro, M., Preguiça, N., Baquero, C. y Zawirski, M., «Conflict-free Replicated Data Types» (informe de investigación RR-7687, 2011, en HAL)](https://inria.hal.science/inria-00555588) — definición de CRDT, convergencia fuerte eventual, variantes por estado y por operaciones; autoridad: autores del concepto, repositorio HAL de Inria.
- [crdt.tech](https://crdt.tech/) — bibliografía e implementaciones sobre CRDT; autoridad: sitio de la comunidad (no es una norma).
- [Jepsen: Consistency Models](https://jepsen.io/consistency) — mapa de modelos de consistencia; autoridad: proyecto Jepsen.
- [Python: random](https://docs.python.org/3/library/random.html) — generador con semilla usado en el experimento; autoridad: Python Software Foundation.
- Lamport, L., «Time, Clocks, and the Ordering of Events in a Distributed System», Communications of the ACM 21(7), 1978 (enlace no verificado en esta ejecución; búscalo por título) — relojes lógicos; autoridad: ACM.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real. Los enlaces con dirección se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron; la referencia de Lamport se cita por título porque su enlace no pudo verificarse en esta ejecución. El PDF alojado en el sitio de Shapiro no respondió en esa comprobación y se sustituyó por la copia en HAL.

## Límites y siguiente paso

Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió ninguna base de datos real, no se probaron CRDT de secuencias para texto colaborativo ni la poda de metadatos, y los supuestos de red son del autor. La clase siguiente, `SE-P32-C013`, vuelve a coordinar con compromiso en dos fases y lo compara con las sagas.

## Glosario

- **[convergencia fuerte eventual](../../../glosario/entradas/c/convergencia-fuerte-eventual.md):** réplicas que recibieron los mismos mensajes tienen el mismo estado, sin importar el orden.
- **[conmutativa](../../../glosario/entradas/c/conmutativa.md):** el orden de los dos argumentos no cambia el resultado.
- **[asociativa](../../../glosario/entradas/a/asociativa.md):** el agrupamiento de tres argumentos no cambia el resultado.
- **[idempotente](../../../glosario/entradas/i/idempotente.md):** aplicar el mismo estado dos veces equivale a aplicarlo una vez.
- **[cupo (escrow)](../../../glosario/entradas/c/cupo.md):** parte del saldo asignada a una réplica para que decida sola.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Asociativa](../../../glosario/entradas/a/asociativa.md) · [Conmutativa](../../../glosario/entradas/c/conmutativa.md) · [Convergencia](../../../glosario/entradas/c/convergencia.md) · [Convergencia fuerte eventual](../../../glosario/entradas/c/convergencia-fuerte-eventual.md) · [CRDT](../../../glosario/entradas/c/crdt.md) · [Cupo](../../../glosario/entradas/c/cupo.md) · [Idempotente](../../../glosario/entradas/i/idempotente.md) · [Invariante no local](../../../glosario/entradas/i/invariante-no-local.md) · [OR-Set](../../../glosario/entradas/o/or-set.md) · [Réplica](../../../glosario/entradas/r/replica.md) · [Unión](../../../glosario/entradas/u/union.md).

---

[← SE-P32-C011 — Raft en la práctica](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md) · [↑ Parte 32](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P32-C012.html) · [SE-P32-C013 — Transacciones distribuidas y 2PC →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md)
