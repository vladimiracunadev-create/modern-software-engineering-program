# SE-P32-C011 — Raft en la práctica

[← SE-P32-C010 — Caos controlado y pruebas de distribución](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c010-caos-controlado-y-pruebas-de-distribucion/README.md) · [↑ Parte 32](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P32-C011.html) · [SE-P32-C012 — CRDT y replicación sin coordinación →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de usar el consenso como una caja negra («lo resuelve etcd») y entiendas qué promete y qué no un algoritmo como Raft cuando la red pierde, duplica y retrasa mensajes y los nodos caen. Debes poder explicar con mecanismos cómo se elige un líder, cómo se replica y se compromete un registro, por qué un líder obsoleto es inofensivo, y comprobar con invariantes —no con una ejecución que salió bien— que una implementación respeta lo que promete.

**Por qué aparece aquí.** Las clases `SE-P32-C001` a `SE-P32-C010` llegaron a la replicación, el reparto y el caos controlado. Allí se usó el consenso como pieza («un quórum decide»); esta clase abre la pieza. Prepara las tres siguientes: los CRDT (`SE-P32-C012`) muestran qué se puede replicar sin consenso, las transacciones distribuidas (`SE-P32-C013`) lo usan para decidir un compromiso, y la comprobación de linealizabilidad (`SE-P32-C014`) mide si un sistema construido sobre consenso cumple lo que anuncia.

**Error conceptual que debe corregir.** Creer que «Raft elige un líder y por eso nunca hay dos líderes» o que una orden aceptada por el líder está a salvo. Puede haber dos nodos que se creen líderes a la vez (uno de un término viejo), y una orden aceptada solo está a salvo cuando una mayoría la ha guardado y el líder lo sabe.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántas ejecuciones con particiones y caídas rompen una invariante de Raft; luego ejecutas cien con un Raft correcto y cien por cada uno de seis defectos introducidos y comparas; después mides qué pasa con las órdenes y con los líderes obsoletos, y por último cambias la anchura del tiempo de espera de elección y observas el efecto. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación antes de mirarla.

**Evidencia de aprendizaje.** `raft-log.md` con la tabla de defectos por configuración, la lista de defectos que el simulador no detectó con su explicación, el recuento de órdenes aceptadas, reconocidas y sin reconocer, la comparación de ventanas de elección y una nota que diga qué invariante añadirías primero a un sistema propio.

**Límite de la conclusión.** El simulador es un modelo del autor: cinco nodos, tiempo en pasos, red que pierde, duplica y retrasa, y cuatro invariantes comprobadas. No es etcd ni otra implementación real, no mide tiempos y no cubre cambios de membresía, compactación del registro ni discos que mienten. Las cifras describen ese modelo, no la frecuencia de fallos de un sistema real.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| Ongaro y Ousterhout, «In Search of an Understandable Consensus Algorithm» (Raft) | Define términos, elección con tiempos aleatorios, replicación del registro, la regla de «registro al menos tan actualizado» y comprometer entradas de términos anteriores solo contando una entrada del término actual. | No dice cuánto tarda una elección en un sistema concreto. |
| Ongaro, tesis «Consensus: Bridging Theory and Practice» (repositorio de la disertación) | Desarrolla la especificación, la seguridad y las extensiones (membresía, compactación) que el artículo resume. | No es una garantía de la corrección de una implementación concreta. |
| Especificación TLA+ de Raft (`raft.tla`) | Muestra cómo se formaliza el protocolo para comprobarlo con un verificador de modelos. | No verifica por sí sola ningún código. |
| Biblioteca `etcd-io/raft` (repositorio) | Muestra una implementación real del protocolo usada por etcd. | No describe cómo se comporta etcd bajo una carga o un fallo concreto. |
| Documentación de aprendizaje de etcd | Explica qué ofrece etcd (almacén clave-valor consistente sobre Raft) y sus garantías declaradas. | No sustituye una prueba independiente de esas garantías. |
| Informe de Jepsen sobre etcd 3.4.3 | Es un ejemplo público de análisis independiente de un sistema basado en Raft; su existencia muestra que se prueba y no se asume. | Esta clase no resume sus hallazgos: solo se comprobó que el enlace responde. |

## Antes de empezar

Recupera `SE-P32-C009` (replicación) y `SE-P32-C010` (caos controlado): un cambio se copia a varias réplicas y se prueba rompiéndolas. La pregunta activa es: **si cinco nodos votan quién manda, ¿qué impide que dos nodos manden a la vez y que una orden aceptada se pierda?**

## Prerrequisitos

- Haber completado `SE-P32-C009` y `SE-P32-C010`, o poder explicar réplica, quórum y fallo parcial.
- Python 3.11 o posterior; el simulador usa solo la biblioteca estándar (`heapq`, `random`, `json`).
- Saber qué es un registro de operaciones (un log) y una máquina de estados que lo aplica.
- Saber qué es una mayoría de cinco (tres) y por qué dos mayorías cualesquiera comparten algún nodo.

## Problema auténtico

Un servicio de configuración con cinco réplicas guarda los plazos de entrega de la plataforma. Una noche se cae el líder y la réplica 3 se presenta a elecciones, pero una partición deja a dos réplicas aisladas con el líder anterior: ahora hay dos nodos que creen mandar. El equipo se pregunta si las dos órdenes que el líder aislado aceptó antes de la partición se perdieron o se aplicarán, y si la réplica reiniciada puede votar dos veces en el mismo término. «Usamos Raft» no responde ninguna de las dos preguntas; sí las responden las invariantes del protocolo y una forma de comprobarlas.

## Objetivos observables

Al terminar podrás:

1. describir cómo Raft elige un líder y por qué la ventana del tiempo de espera es aleatoria;
2. explicar la replicación del registro, la comprobación de coherencia y la regla para comprometer una entrada;
3. demostrar con un simulador que un líder obsoleto puede aceptar órdenes pero no comprometerlas;
4. comprobar cuatro invariantes (un líder por término, coincidencia de registros, completitud del líder y seguridad de la máquina de estados) en cada ejecución;
5. introducir un defecto en el protocolo, medir si las invariantes lo detectan y explicar los defectos que no detectan.

## Mapa conceptual

![Diagrama de flujo con 8 pasos. Recorrido: «Término y voto» y «Fallos: pérdida, duplicado, partición, caída»; luego «Elección con tiempo aleatorio»; luego «Líder»; luego «Replicación del registro»; luego «Mayoría guarda la entrada» y «Invariantes comprobadas»; luego «Entrada comprometida y reconocida».](../../../site/assets/figures/mermaid-a353a9ec88.svg)

El mapa se lee de izquierda a derecha como la vida de una orden: un término y un voto producen una elección, el líder replica, una mayoría guarda y solo entonces la entrada se compromete y se reconoce. Los fallos actúan sobre la elección y la replicación; las invariantes se comprueban sobre el resultado y no son parte del algoritmo, sino la forma de saber si una implementación lo respeta. No es una jerarquía de calidad.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Términos, votos y elección | Un voto por término y un reloj aleatorio evitan líderes duplicados y empates eternos. | Ventanas de elección medidas con y sin aleatoriedad |
| Replicación y compromiso | Aceptar no es comprometer: se reconoce lo que una mayoría guardó. | Órdenes aceptadas, reconocidas y sin reconocer |
| Líderes obsoletos | Dos nodos creen mandar y el sistema sigue seguro si el viejo no reúne mayoría. | Pasos con líder obsoleto sin violaciones |
| Invariantes comprobables | Una prueba que pasa no prueba nada; una invariante vigilada sí detecta defectos. | Defectos introducidos detectados por tipo |
| Defectos que las invariantes no ven | Un cero no es una garantía: algunos defectos exigen un calendario concreto. | Dos defectos no detectados y su explicación |

## Conceptos y decisiones

### 1. Término, voto y elección

**Mecanismo.** Cada nodo guarda un número de término que solo crece y el candidato al que votó en ese término. Un nodo que no oye a un líder durante un tiempo de espera aumenta su término, se vota a sí mismo y pide votos. Concede su voto el nodo que no ha votado ya en ese término y cuyo registro es menos actualizado o igual que el del candidato: el último término del registro gana y, a igualdad, gana el registro más largo. Quien reúne tres votos de cinco se convierte en líder.

**Causa.** Dos mayorías cualesquiera de cinco comparten al menos un nodo, y ese nodo vota una vez por término: no puede haber dos líderes en el mismo término. La regla del registro actualizado hace que un líder tenga siempre todas las entradas ya comprometidas, porque la mayoría que las guardó se solapa con la que lo eligió. La aleatoriedad rompe los empates: si todos esperaran lo mismo se presentarían a la vez.

**Ejemplo.** En el simulador, una ventana fija de 20 pasos con cinco nodos que arrancan juntos deja a los cinco como candidatos en el mismo término, cada uno con un voto: ninguna de 200 ejecuciones eligió líder en 200 pasos y el término llegó a 10. Con una ventana de 15 a 29 pasos, la mediana del primer líder fue 22 pasos.

**Límite.** El voto debe guardarse en almacenamiento duradero antes de responder; si un nodo lo olvida al reiniciar, puede votar dos veces en el mismo término. La clase lo comprueba más abajo y declara honestamente que el simulador no lo detectó.

### 2. Replicación, coherencia y compromiso

**Mecanismo.** El líder añade la orden a su registro y la envía a los demás con el índice y el término de la entrada anterior. El seguidor solo acepta si su registro tiene en esa posición una entrada con ese término (comprobación de coherencia); si no, responde que falla y el líder retrocede un paso. Una entrada se compromete cuando el líder sabe que una mayoría la tiene; solo entonces se reconoce al cliente y se aplica a la máquina de estados.

**Causa.** La comprobación de coherencia da la propiedad de coincidencia de registros: si dos registros tienen una entrada con el mismo índice y término, son idénticos hasta ese índice. Por inducción, cada entrada que llega pasó una comprobación sobre la anterior.

**Ejemplo.** Si se omite la comprobación del registro previo, 82 de 100 ejecuciones rompen la coincidencia de registros y 82 rompen la seguridad de la máquina de estados, porque dos nodos comprometen entradas distintas en el mismo índice.

**Límite.** El líder solo compromete por recuento de réplicas las entradas de su propio término; las anteriores se comprometen de rebote al comprometer una nueva. Por eso un líder recién elegido añade una entrada vacía de su término. Quitar esa regla abre el escenario de la figura 8 del artículo, que el simulador no alcanzó en 200 ejecuciones.

### 3. Líderes obsoletos y mensajes repetidos

**Mecanismo.** Un líder aislado en una partición minoritaria sigue creyéndose líder y puede aceptar órdenes, pero no logra que una mayoría las guarde. Al curarse la partición, ve un término mayor, se retira y su registro sin comprometer se trunca para coincidir con el del nuevo líder. Los mensajes duplicados o retrasados se descartan por el término y por la comprobación de coherencia.

**Causa.** Comprometer exige una mayoría; el líder obsoleto no la tiene. Aceptar y reconocer son dos pasos distintos.

**Ejemplo.** En 100 ejecuciones hubo 1 242 órdenes aceptadas por un nodo que creía ser líder; 1 140 se reconocieron (91,8 %) y 102 nunca (8,2 %). En 90 ejecuciones hubo un líder de término viejo, sin ninguna violación.

**Límite.** La orden sin reconocer no está perdida ni aplicada: está en duda. El cliente debe reintentar con una clave de idempotencia o consultar antes de reenviar.

### 4. Invariantes: qué se vigila y cómo

**Mecanismo.** El simulador anota en cada ejecución: los líderes de cada término (un conjunto de tamaño uno), cada entrada comprometida (si dos nodos comprometen entradas distintas en el mismo índice, es una violación), si cada líder nuevo contiene todas las entradas comprometidas y, cada 4 pasos, si dos registros que coinciden en un índice y un término coinciden en todo lo anterior.

**Causa.** Cada invariante corresponde a una propiedad del artículo: seguridad de la elección, completitud del líder, coincidencia de registros y seguridad de la máquina de estados. Vigilarlas en cada paso convierte un fallo escondido en un fallo con un instante y un tipo.

**Límite.** Cuatro invariantes no son una verificación formal. Una invariante que no se rompe en 200 ejecuciones aleatorias solo indica que esas ejecuciones no la alcanzaron.

### 5. Elegir la ventana y los latidos

**Mecanismo.** El latido del líder debe ser mucho menor que el tiempo de espera de elección, y la ventana debe ser lo bastante ancha para que los candidatos se separen y lo bastante estrecha para no retrasar la recuperación.

**Causa.** Una ventana estrecha repite elecciones; una ancha retrasa el primer líder: p95 de 52 pasos con 15 a 19, de 27 con 15 a 29 y de 38 con 15 a 59.

**Límite.** Estos pasos no son milisegundos y el modelo no tiene deriva de relojes; en un sistema real se miden con la latencia de su red y su disco.

### Defectos introducidos y qué detectan las invariantes

Se introduce un defecto por vez en el protocolo y se ejecutan 100 semillas con particiones, caídas, 10 % de mensajes perdidos y 5 % duplicados, y otras 100 con fallos de estrés. El Raft correcto no rompe ninguna invariante en ninguna de las 200.

![Barras agrupadas con las ejecuciones de cien en que se rompe una invariante según el defecto introducido, con fallos normales y de estrés.](../../../content/part-32/figures/se-p32-c011-ejecuciones-con-violacion-por-defecto.svg)

**Cómo leer la figura.** Cada grupo es un defecto y cada barra, cuántas de 100 ejecuciones rompen alguna invariante, con fallos normales (verde azulado) y de estrés (coral). El quórum de 2 y la omisión de la comprobación previa se detectan casi siempre; los dos últimos grupos de defectos y el Raft correcto son ceros.

**Dónde deja de valer:** un cero no prueba que el defecto sea inocuo. Olvidar el voto exige que el votante caiga justo después de votar y que otro candidato se presente en el mismo término; la regla de comprometer términos viejos exige el calendario de la figura 8 del artículo. Hacen falta ejecuciones dirigidas o una especificación formal.

### La ventana de elección

![Barras con los pasos hasta el primer líder según la anchura de la ventana del tiempo de espera de elección.](../../../content/part-32/figures/se-p32-c011-pasos-hasta-el-primer-lider-segun-la-ventana.svg)

**Cómo leer la figura.** Cada barra es una ventana de elección en 200 ejecuciones sin fallos; la longitud es el percentil 95 de los pasos hasta el primer líder, salvo la ventana fija, donde la barra es el máximo observado porque ninguna ejecución eligió líder.

**Dónde deja de valer:** el caso de la ventana fija es extremo a propósito (relojes que arrancan a la vez y sin pérdida de mensajes); en un sistema real la deriva rompe el empate, pero una ventana mal elegida sigue produciendo elecciones repetidas bajo carga.

### Qué pasa con las órdenes

![Barras con las órdenes enviadas a nodos que no eran líder, a nodos caídos, aceptadas, reconocidas y sin reconocer.](../../../content/part-32/figures/se-p32-c011-ordenes-aceptadas-reconocidas-y-redirigidas.svg)

**Cómo leer la figura.** Las dos barras grises de arriba cuentan las órdenes que llegaron a un nodo que no era líder (redirigidas) o a un nodo caído; las tres inferiores separan lo que un líder aceptó: lo reconocido (verde) y lo que nunca se reconoció (coral).

**Dónde deja de valer:** el 8,2 % de órdenes sin reconocer depende de la frecuencia de particiones del modelo (probabilidad de 0,012 por paso) y de enviar una orden cada 4 pasos a un nodo al azar; no es una tasa de pérdida de ningún producto.

### Disponibilidad y líderes obsoletos

![Barras con los pasos sin líder, los pasos con un líder obsoleto y las ejecuciones con violación.](../../../content/part-32/figures/se-p32-c011-pasos-sin-lider-y-con-lider-obsoleto.svg)

**Cómo leer la figura.** Cada barra cuenta pasos o ejecuciones: 11 095 de 36 000 pasos sin ningún líder vivo, 2 978 con un líder de término viejo, 90 ejecuciones con un líder obsoleto y 0 con violaciones.

**Dónde deja de valer:** el 30,8 % de pasos sin líder mezcla caídas, particiones y elecciones del modelo y no es la disponibilidad de un producto; lo que sí enseña es la relación entre dos columnas, líderes obsoletos y cero violaciones.

## Definiciones de trabajo

- **[término](../../../glosario/entradas/t/termino.md):** número que solo crece y ordena las épocas de liderazgo; identifica un voto y a un líder.
- **[quórum](../../../glosario/entradas/q/quorum.md):** mayoría de los nodos (tres de cinco); dos quórums cualesquiera comparten al menos un nodo.
- **[entrada comprometida](../../../glosario/entradas/e/entrada-comprometida.md):** entrada que una mayoría guardó y que el líder sabe segura; es la única que se reconoce y se aplica.
- **[líder obsoleto](../../../glosario/entradas/l/lider-obsoleto.md):** nodo que sigue creyéndose líder en un término ya superado por otro nodo.
- **[coincidencia de registros](../../../glosario/entradas/c/coincidencia-de-registros.md):** propiedad por la que dos registros con la misma entrada en un índice son idénticos hasta él.
- **[invariante](../../../glosario/entradas/i/invariante.md):** condición que debe cumplirse en cada paso de cada ejecución.

Las definiciones son operativas para el simulador de la clase. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con el artículo de Raft enlazado al final.

## Ejemplo mínimo

Primero, la regla de voto sobre el registro, reducida a una función. Antes de ejecutarla, predice las tres salidas.

```python
def al_dia(t_cand, i_cand, t_mio, i_mio):
    """El candidato es al menos tan actualizado: mayor último término, o igual y no más corto."""
    return t_cand > t_mio or (t_cand == t_mio and i_cand >= i_mio)

print(al_dia(2, 5, 3, 1), al_dia(3, 2, 3, 2), al_dia(3, 1, 3, 2))
```

Resultado: `False True False`. Un candidato con un registro largo pero de término viejo (2, 5) pierde frente a uno más corto de término nuevo (3, 1): importa el término, no la longitud.

Segundo, una ejecución completa del simulador. Desde la carpeta `scripts`:

```python
from experiments_part32_amp import run_raft

r = run_raft(7)
print({k: r[k] for k in ("viol", "elecciones", "terminos", "comprometidas", "aceptadas", "reconocidas", "aceptadas_sin_reconocer")})
print(run_raft(7, "quorum_menos_uno")["viol"])
```

Resultado de la ejecución real: el Raft correcto da `{'viol': {}, 'elecciones': 4, 'terminos': 8, 'comprometidas': 16, 'aceptadas': 12, 'reconocidas': 12, 'aceptadas_sin_reconocer': 0}`; con el quórum de 2, la misma semilla da `{'lider_sin_entrada_comprometida': 1, 'commit_divergente': 43}`. Mismos mensajes, mismos fallos: lo único que cambió es una constante.

## Ejemplo profesional

La plataforma guarda su configuración en un almacén coordinado con Raft de cinco nodos repartidos en tres zonas. El equipo define cuatro comprobaciones: que un reinicio no repita voto (el término y el voto se guardan antes de responder), que las pruebas de caos incluyan aislar al líder y mantener escrituras hacia él, que cada escritura se reintente con una clave de idempotencia porque «sin respuesta» no significa «no aplicada», y que se vigile el número de elecciones por hora como señal de un tiempo de espera mal ajustado. Compara con la organización inicial («tres nodos, los reiniciamos a mano») en tres casos: un reinicio simultáneo de dos nodos, una partición entre zonas y un disco que acepta escrituras sin vaciar sus búferes.

## Práctica guiada

1. Predice cuántas de 100 ejecuciones rompen alguna invariante con el Raft correcto y con cada defecto; ejecuta `python scripts/experiments_part32_amp.py raft`.
2. Compara tu predicción con la figura de defectos y explica los dos ceros.
3. Cambia la ventana de elección a `(18, 22)` en `run_raft` y mide el primer líder en 200 semillas sin fallos.
4. Busca una semilla en que una orden aceptada nunca se reconozca y sigue su registro hasta ver qué líder la truncó.
5. Escribe una invariante nueva (por ejemplo, «un nodo no reduce su término») e inclúyela en el simulador.
6. Diseña un calendario dirigido que alcance el defecto «voto sin persistir» y comprueba si el simulador lo detecta.
7. Entrega `raft-log.md` y pide a otra persona que introduzca un defecto sin decirte cuál; di qué invariante debería saltar.

## Ejercicios

1. **Quórum:** explica por qué con seis nodos hacen falta cuatro votos y qué pierdes frente a cinco.
2. **Regla de voto:** completa la tabla de `al_dia` con cuatro casos y marca cuál evitaría perder una entrada comprometida.
3. **Órdenes en duda:** escribe el procedimiento del cliente cuando una escritura no responde y por qué necesita una clave de idempotencia.
4. **Ventana:** propón una ventana para una red de 2 ms de ida y vuelta con latidos cada 10 ms y justifica la relación con el latido.

## Reto verificable

Entrega `raft-log.md` con la tabla de defectos por configuración, los dos que el simulador no detectó con su explicación, el recuento de órdenes aceptadas, reconocidas y sin reconocer y la comparación de ventanas. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede decir qué invariante añadir para el defecto de voto sin persistir. No se aprueba por mostrar cero violaciones del Raft correcto: debe mostrarse que los defectos sí saltan.

## Caso conductor

La plataforma de entregas guarda en un almacén coordinado los plazos de cada curso. Ya hay réplicas, reparto y caos controlado (`SE-P32-C009` y `SE-P32-C010`). Ahora el equipo elige cuántos nodos usar y cómo probar el almacén. Recupera `SE-P32-C015`: el taller reproduce una carrera y un fallo parcial; esta clase explica qué garantiza el consenso frente a ellos. Cambia una decisión, pasar de cinco a tres nodos, y revisa qué fallos tolera (uno en lugar de dos) y cuánto cuesta cada escritura (una mayoría de dos en lugar de tres).

## Preguntas frecuentes

### ¿Raft garantiza que no hay dos líderes?

No a la vez en el tiempo, sí en un mismo término. Puede haber un líder de término viejo que no sabe que ya no lo es; en el simulador ocurrió en 90 de 100 ejecuciones sin ninguna violación. Lo que impide el daño es que no reúne mayoría.

### ¿Una orden aceptada por el líder está segura?

No. Solo lo está la que una mayoría guardó y el líder reconoce. En el modelo, 102 de 1 242 órdenes aceptadas (8,2 %) nunca se reconocieron.

### ¿Para qué sirve la entrada vacía del nuevo líder?

Permite comprometer, por recuento de réplicas, una entrada del término actual y arrastrar con ella las anteriores; sin ella, el líder no puede comprometer entradas heredadas con seguridad.

### ¿Por qué usar cinco nodos y no tres?

Cinco toleran dos fallos y exigen tres confirmaciones; tres toleran uno y exigen dos. Más nodos no hacen más rápido el sistema: cada escritura espera a una mayoría y el líder es un cuello de botella.

### ¿Un cero en las invariantes prueba que la implementación es correcta?

No. Dos defectos del experimento tuvieron cero violaciones en 200 ejecuciones y eran defectos reales. Se necesitan ejecuciones dirigidas, especificación formal o ambas.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **un defecto de protocolo pasa desapercibido hasta que una invariante lo vigila**. Activa `sin_comprobar_previo` (el seguidor acepta entradas sin comprobar el registro previo) y ejecuta 100 semillas. **Síntoma:** 82 ejecuciones con registros incoherentes y entradas distintas comprometidas en un mismo índice, mientras la ejecución parece normal para un cliente que solo escribe y lee. **Hipótesis rivales:** (a) hay un error del simulador; (b) el defecto afecta solo con mensajes duplicados; (c) el defecto es real en el protocolo. **Prueba:** ejecuta el Raft correcto con las mismas semillas (0 violaciones) y repite con el defecto sin pérdidas ni duplicados. **Causa:** sin la comprobación, un seguidor con huecos o entradas viejas las acepta como suyas. **Corrección:** restaurar la comparación del término de la entrada anterior. **Regresión:** una prueba que ejecuta el defecto y exige que la invariante de coincidencia de registros salte.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| Se reinician nodos y se eligen dos líderes en un término | El voto no se guardó antes de responder | Persistir término y voto antes de contestar |
| Una orden aceptada desaparece | Se reconoció antes de comprometer | Reconocer solo tras la mayoría |
| Elecciones continuas sin líder | Ventana fija o latido casi igual al tiempo de espera | Ventana aleatoria y latido mucho menor |
| El cliente duplica una escritura tras un tiempo de espera | Reintento sin clave de idempotencia | Clave de idempotencia por operación |
| Se cree que cero violaciones prueba la corrección | Pocas ejecuciones aleatorias | Pruebas dirigidas y especificación formal |

## Entorno y archivos clave

```text
work/SE-P32-C011/
├── README.md
├── scripts/experiments_part32_amp.py
└── evidence/raft-log.md
```

El `README` declara plataforma, versión de Python, semillas (de 1 a 100 y de 1 a 200) y comandos. El experimento es `python scripts/experiments_part32_amp.py raft`, usa `heapq`, `random` y `json`, y sus recuentos fueron idénticos en CPython bajo Windows y Ubuntu (WSL2); no se usa ningún tiempo como resultado.

## Seguridad, ética y accesibilidad

- una réplica de consenso comprometida puede mentir sobre su voto o su registro: Raft supone nodos que fallan pero no mienten; con nodos hostiles hace falta tolerancia a fallos bizantinos, que esta clase no cubre;
- el tráfico entre nodos debe ir cifrado y autenticado, y los datos de prueba deben ser sintéticos;
- una orden «sin reconocer» no debe presentarse al usuario como «fallida» si puede haberse aplicado;
- las figuras llevan texto alternativo y los valores se escriben sobre las barras, no solo con color;
- no pruebes particiones o caídas en un sistema real sin radio de explosión acotado (`SE-P32-C010`).

## Puente hacia el trabajo con agentes

Un agente al que se le pide «implementa Raft» suele escribir la elección y la replicación felices, olvida persistir término y voto, o compromete entradas de términos anteriores por recuento. Pídele que enumere las cuatro invariantes, que las vigile en un simulador con pérdida, duplicados y particiones, que introduzca defectos y muestre cuáles detecta, y que declare los que no detectó. Revisa especialmente qué se guarda antes de responder y cuándo se reconoce una escritura.

## Transferencia

Traslada el simulador a otro protocolo de acuerdo con líder (por ejemplo, un grupo de tres réplicas de una cola) conservando el procedimiento: un modelo con red hostil, invariantes vigiladas, defectos introducidos y recuento de los que no se detectan. La transferencia está lograda cuando explicas qué dependía de las cifras de este modelo y qué es una propiedad general del consenso por mayoría.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de por qué un líder obsoleto no puede comprometer |
| corrección | recuentos reproducibles de defectos detectados y de órdenes |
| diseño | elección de ventana, número de nodos e invariantes justificada con las cifras |
| diagnóstico | reproducción de un defecto con hipótesis, prueba y regresión |
| incertidumbre | declaración de los dos defectos no detectados y de lo que el modelo omite |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- [Ongaro y Ousterhout, «In Search of an Understandable Consensus Algorithm»](https://raft.github.io/raft.pdf) — algoritmo Raft: términos, elección, replicación y seguridad; autoridad: autores del algoritmo (USENIX ATC 2014).
- [The Raft Consensus Algorithm](https://raft.github.io/) — página del proyecto con material, visualización e implementaciones; autoridad: autores del algoritmo.
- [Ongaro, «Consensus: Bridging Theory and Practice» (repositorio de la tesis)](https://github.com/ongardie/dissertation) — desarrollo completo del protocolo y sus extensiones; autoridad: autor del algoritmo.
- [`raft.tla` (especificación TLA+ de Raft)](https://github.com/ongardie/raft.tla) — formalización del protocolo para comprobarlo con un verificador de modelos; autoridad: autor del algoritmo.
- [`etcd-io/raft`](https://github.com/etcd-io/raft) — biblioteca Raft usada por etcd; autoridad: proyecto etcd.
- [etcd: learning](https://etcd.io/docs/latest/learning/) — qué ofrece etcd y cómo usa el consenso; autoridad: proyecto etcd.
- [Jepsen: etcd 3.4.3](https://jepsen.io/analyses/etcd-3.4.3) — ejemplo de análisis independiente de un sistema basado en Raft; autoridad: Jepsen.
- [Python: random](https://docs.python.org/3/library/random.html) — generador con semilla que hace reproducibles las ejecuciones del simulador; autoridad: Python Software Foundation.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real. Todos los enlaces con dirección se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron con 200. No se leyeron en esta ejecución los detalles internos del informe de Jepsen sobre etcd: solo se afirma que existe como ejemplo de análisis independiente.

## Límites y siguiente paso

Se ejecutaron cuatro experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con recuentos idénticos. No se midió ninguna implementación real de Raft, no se cubrieron cambios de membresía, compactación del registro ni discos que mienten, y dos defectos introducidos no fueron detectados. El bloque continúa con `SE-P32-C012`, que pregunta qué se puede replicar sin consenso, y `SE-P32-C013`, que lo usa para decidir un compromiso.

## Glosario

- **[latido](../../../glosario/entradas/l/latido.md):** mensaje periódico del líder que impide que los seguidores inicien una elección.
- **[seguidor](../../../glosario/entradas/s/seguidor.md):** nodo que replica el registro del líder y vota en las elecciones.
- **[candidato](../../../glosario/entradas/c/candidato.md):** nodo que pidió votos tras agotar su tiempo de espera.
- **[máquina de estados replicada](../../../glosario/entradas/m/maquina-de-estados-replicada.md):** servicio determinista que aplica en el mismo orden las mismas entradas en cada réplica.
- **[partición](../../../glosario/entradas/p/particion.md):** fallo de red que separa a los nodos en grupos que no se oyen.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Candidato](../../../glosario/entradas/c/candidato.md) · [Coincidencia de registros](../../../glosario/entradas/c/coincidencia-de-registros.md) · [Entrada comprometida](../../../glosario/entradas/e/entrada-comprometida.md) · [Invariante](../../../glosario/entradas/i/invariante.md) · [Latido](../../../glosario/entradas/l/latido.md) · [Líder obsoleto](../../../glosario/entradas/l/lider-obsoleto.md) · [Máquina de estados replicada](../../../glosario/entradas/m/maquina-de-estados-replicada.md) · [Partición](../../../glosario/entradas/p/particion.md) · [Quórum](../../../glosario/entradas/q/quorum.md) · [Seguidor](../../../glosario/entradas/s/seguidor.md) · [Término](../../../glosario/entradas/t/termino.md).

---

[← SE-P32-C010 — Caos controlado y pruebas de distribución](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c010-caos-controlado-y-pruebas-de-distribucion/README.md) · [↑ Parte 32](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P32-C011.html) · [SE-P32-C012 — CRDT y replicación sin coordinación →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md)
