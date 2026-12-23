# SE-P32-C013 — Transacciones distribuidas y 2PC

[← SE-P32-C012 — CRDT y replicación sin coordinación](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md) · [↑ Parte 32](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P32-C013.html) · [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que, cuando una operación de negocio toque tres servicios con tres bases de datos, sepas elegir entre confirmar todo o nada con un protocolo de compromiso en dos fases (2PC) y encadenar transacciones locales con compensaciones (una saga), y sepas decir qué se paga en cada caso: espera y bloqueo en el primero, estados intermedios visibles y código de compensación en el segundo. Debes poder señalar en qué instante exacto un coordinador caído deja a los participantes sin poder decidir.

**Por qué aparece aquí.** `SE-P32-C011` mostró cómo un grupo de nodos se pone de acuerdo con Raft y `SE-P32-C012` cómo renunciar a la coordinación cuando el dato lo permite. Esta clase trata el caso intermedio: varias partes con su propio almacenamiento deben acordar un único resultado para una operación. El caso conductor es la compra de un curso: cobrar, reservar un cupo y emitir la matrícula pertenecen a tres servicios distintos.

**Error conceptual que debe corregir.** Creer que «una transacción distribuida» es una transacción normal con más participantes, o que 2PC garantiza que el sistema sigue avanzando. 2PC garantiza atomicidad (o todos confirman o todos abortan) y la paga con bloqueo cuando el coordinador cae en un mal momento; una saga evita el bloqueo y deja a cambio estados intermedios que otros pueden ver.

**Secuencia de aprendizaje.** Antes de ejecutar, predices en qué puntos de la ejecución de 2PC puede quedar un participante sin saber qué hacer; luego enumeras 88 escenarios de caída y cuentas los bloqueados; después comparas, con 20 000 transacciones simuladas, el tiempo de cerrojo de 2PC con el de una saga; y por último comparas con una confirmación directa sin fase de preparación. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación sin mirar. Son apoyos del diseño didáctico, no pruebas de que esta clase produzca un resultado concreto.

**Evidencia de aprendizaje.** `compromiso-log.md` con la tabla de escenarios por punto de caída, la predicción previa y su corrección, las cifras de cerrojo de 2PC y de la saga, y una nota que diga qué operación de tu propio sistema usaría cada enfoque y por qué.

**Límite de la conclusión.** Los participantes, las probabilidades de fallo y los tiempos son un modelo del autor en pasos de simulación, no segundos. Las cifras comparan mecanismos, no productos, y no describen la frecuencia de caídas de ningún sistema real.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| PostgreSQL, documentación de `PREPARE TRANSACTION` | La orden prepara la transacción para el compromiso en dos fases; se cierra después con `COMMIT PREPARED` o `ROLLBACK PREPARED` desde cualquier sesión; la transacción preparada sigue reteniendo sus cerrojos; la propia documentación avisa de que está pensada para un gestor de transacciones externo y no para aplicaciones. | No describe ningún coordinador concreto ni cuánto tarda una recuperación. |
| microservices.io, patrón Saga | Una saga es una secuencia de transacciones locales; si una falla por una regla de negocio, las ya completadas se deshacen con transacciones compensatorias; se coordina por coreografía (eventos) o por orquestación (un orquestador). | No mide el costo de compensar ni garantiza aislamiento. |
| Microsoft Learn, patrón Saga | Describe la saga como alternativa a la transacción distribuida en arquitecturas de servicios y sus implicaciones de diseño. | No fija un número de pasos recomendable. |
| Gray y Lamport, «Consensus on Transaction Commit» (2006; enlace no verificado) | Relaciona el compromiso de transacciones con el consenso y presenta un compromiso tolerante a fallos del coordinador. | No dice que todo sistema deba usarlo ni cuánto cuesta. |
| Garcia-Molina y Salem, «Sagas» (SIGMOD 1987; enlace no verificado) | Origen del término: transacciones largas divididas en transacciones cortas con compensaciones. | No prueba que las sagas sean adecuadas para cualquier flujo. |
| Ongaro y Ousterhout, «In Search of an Understandable Consensus Algorithm» (Raft) | Un registro replicado por mayoría sobrevive a la caída de un nodo; sirve como base de un coordinador que no es un punto único de fallo. | No trata el compromiso entre bases de datos distintas. |

## Antes de empezar

Recupera `SE-P32-C011` (un grupo con mayoría decide aunque caiga un nodo) y `SE-P32-C009` (réplicas y reparto). La pregunta activa es: **si el coordinador cae justo después de que todos dijeron «sí», ¿qué puede hacer cada participante sin él?**

## Prerrequisitos

- Haber completado `SE-P32-C011` y `SE-P32-C012`, o poder explicar qué es una mayoría y por qué la unión de estados converge.
- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar (`itertools`, `random`).
- Saber qué es una transacción local con atomicidad y cerrojos de fila.
- Distinguir un fallo de caída (el proceso se detiene y luego vuelve) de un fallo de red (los mensajes se pierden o se retrasan).

## Problema auténtico

Comprar un curso exige cobrar, reservar un cupo y crear la matrícula. Un viernes, el servicio de cupos confirma, el de pagos rechaza la tarjeta y nadie deshace el cupo: queda un cupo ocupado sin pago. Al arreglarlo con un coordinador que pregunta a los tres servicios antes de confirmar, aparece el otro problema: una noche el coordinador se reinicia entre «todos dijeron sí» y «confirmar», y las filas de los tres servicios quedan bloqueadas hasta que alguien lo recupera. Ninguno de los dos fallos es un error de programación: cada uno es el precio de una elección.

## Objetivos observables

Al terminar podrás:

1. explicar por qué confirmar en cada participante sin preguntar antes rompe la atomicidad, con una cifra;
2. describir las dos fases de 2PC y qué debe estar escrito en disco antes de cada mensaje;
3. enumerar en qué puntos de caída del coordinador un participante queda en duda y en cuáles sigue bloqueado tras preguntar a los demás;
4. diseñar una saga con compensaciones idempotentes y declarar qué estados intermedios ve un lector;
5. comparar 2PC y saga con tiempo de cerrojo, esperas y compensaciones agotadas, y decir cuándo ninguno es adecuado.

## Mapa conceptual

![Diagrama de flujo con 9 pasos. Recorrido: «Operación en tres servicios»; luego «¿Todo o nada con aislamiento?»; luego «2PC: preparar y decidir» y «Saga: pasos y compensaciones»; luego «Participante en duda si cae el coordinador», «Coordinador replicado por consenso» y «Compensación idempotente»; luego «Terminación cooperativa o espera» y «Compensación agotada: intervención humana».](../../../site/assets/figures/mermaid-8ac37d400d.svg)

El mapa se lee de la operación a sus costos: 2PC conserva la atomicidad y convierte la caída del coordinador en espera; la saga conserva la disponibilidad y convierte el fallo en estados visibles y en compensaciones que también pueden fallar. No es una jerarquía: la elección depende de qué estado intermedio tolera el negocio.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Atomicidad y acuerdo de compromiso | Es el problema de que varias partes decidan lo mismo aunque una falle. | Confirmar sin preparar deja 6 de 8 combinaciones no atómicas |
| Dos fases y registro durable | Una promesa de preparar que no sobrevive a un reinicio no es una promesa. | 88 escenarios, 0 no atómicos |
| Estado en duda y bloqueo | Explica los cerrojos retenidos horas tras una caída. | 4 escenarios bloqueados con decisión enviada a dos y un informado caído |
| Terminación cooperativa y presunción de aborto | Reduce el bloqueo pero no lo elimina. | Escenarios en duda frente a bloqueados tras cooperar |
| Sagas y compensaciones | Evita cerrojos largos, pero exige diseñar el «deshacer». | 1 232 compensaciones, 11 agotadas |
| Alternativas | Hay coordinadores replicados y patrones de idempotencia que evitan el punto único. | Fuentes y límites declarados |

## Conceptos y decisiones

### 1. Atomicidad y acuerdo de compromiso

Una transacción local es atómica porque un solo motor decide y registra el resultado. Con tres bases de datos no hay un motor que decida por todas: cada una puede confirmar o abortar por su cuenta, y si una confirma mientras otra aborta, ningún motor puede deshacerlo sin ayuda. El problema se llama **acuerdo de compromiso**: todos los participantes deben terminar en el mismo estado, confirmado o abortado, aunque algunos fallen. La condición es más fuerte que la de una réplica: aquí basta que *uno* diga que no para que *todos* deban abortar, y un «sí» solo vale si quien lo dio puede cumplirlo después.

### 2. 2PC: preparar y decidir

El protocolo tiene dos fases. En la **fase de preparación** el coordinador pregunta a cada participante si puede confirmar; quien responde «sí» escribe en disco que está **preparado** (conserva sus cerrojos y sus cambios sin confirmar) y renuncia a abortar por su cuenta. En la **fase de decisión**, si todos dijeron «sí», el coordinador registra «confirmar» en disco y lo envía; si alguno dijo «no» o no contestó, registra «abortar». La regla de orden es la parte delicada: el coordinador escribe la decisión *antes* de enviarla, y el participante escribe «preparado» *antes* de decir «sí». Si esas escrituras no sobreviven a un reinicio, la atomicidad se rompe.

### 3. Estado en duda y bloqueo

Un participante preparado que no oye al coordinador está **en duda**: no puede abortar (quizá otro ya confirmó) ni confirmar (quizá otro votó «no»). Puede preguntar a los demás participantes (**terminación cooperativa**): si alguno no recibió «preparar», o votó «no», o ya conoce la decisión, el resto se resuelve. Si todos están preparados y nadie conoce la decisión, solo el coordinador puede resolverlo, y los cerrojos siguen retenidos hasta que vuelva. Es el motivo de que 2PC se llame *bloqueante*. Cuando el coordinador no tiene decisión registrada al recuperarse, la **presunción de aborto** permite abortar sin más; cuando la tiene, debe reenviarla.

### 4. Por qué no basta confirmar sin preparar

La alternativa ingenua es mandar «confirmar» a cada participante y esperar. Funciona mientras todos puedan. Si el éxito o el fallo local de cada uno es independiente, de las ocho combinaciones de tres participantes solo dos son uniformes (todos pueden o ninguno puede) y seis son mixtas: quedan unos confirmados y otros no. La fase de preparación mueve el «puedo» *antes* de que alguien confirme; la cifra de 6 de 8 (75 %) frente a 0 de 88 es lo que se compra con ella.

### 5. Sagas: compensar en lugar de esperar

Una **saga** divide la operación en transacciones locales que confirman cada una en su servicio. Si un paso falla por una regla de negocio, se ejecutan **compensaciones** de los pasos ya confirmados (cancelar el cupo, devolver el cobro). Se coordina por **coreografía** (cada servicio publica eventos que disparan al siguiente) o por **orquestación** (un orquestador ordena los pasos y guarda su estado). La saga no retiene cerrojos entre pasos, pero otras transacciones pueden leer el resultado de un paso antes de que la saga termine, y una compensación no es un retroceso: es una operación nueva, visible, que también puede fallar. Debe ser idempotente, porque el orquestador puede reintentarla.

### 6. Alternativas y combinaciones

Un coordinador que se replica por consenso (la línea de Gray y Lamport, y de Raft como base) elimina el punto único de fallo: la decisión queda registrada en una mayoría y sobrevive a la caída de un nodo, a cambio de más mensajes. PostgreSQL expone `PREPARE TRANSACTION` para que un gestor externo lo use como primitiva de 2PC, y su propia documentación recomienda no usarlo desde aplicaciones. Para publicar un cambio y un mensaje sin transacción distribuida se usa una tabla de salida (*outbox*): el cambio y el mensaje se escriben en la misma transacción local, y un proceso publica después; la entrega es *al menos una vez*, de modo que el receptor debe ser idempotente.

### Dónde puede quedar un participante sin decisión

El experimento enumera, para tres participantes, las 8 combinaciones de votos en cada punto en que el coordinador puede caer, más dos variantes en las que además cae un participante que ya conocía la decisión: 88 escenarios. Cuenta en cuáles hay participantes en duda antes de cooperar y en cuáles siguen bloqueados después. Ejecuta `python scripts/experiments_part32_amp.py dos_fases`.

![Barras agrupadas con las combinaciones de votos de tres participantes (de 8) en que alguno queda en duda sin cooperar y en que alguno sigue bloqueado tras preguntar a los demás: cero antes de preparar; entre cuatro y siete en duda entre la preparación y el envío de la decisión; uno bloqueado cuando todos votaron sí y el coordinador cae antes de enviar la decisión; y hasta cuatro cuando además cae un participante que ya conocía la decisión.](../../../content/part-32/figures/se-p32-c013-participantes-en-duda-segun-el-punto-de-caida.svg)

**Cómo leer la figura.** Cada par de barras es un punto de caída del coordinador; de 8 combinaciones de votos, la barra dorada cuenta en cuántas algún participante queda en duda sin cooperar y la coral en cuántas sigue bloqueado tras preguntar a los demás. Antes de preparar hay 0 y 0; tras preparar a todos hay 7 en duda y 1 bloqueada, la combinación en que todos votaron «sí». Si la decisión se envió a dos participantes y uno de ellos también cae, hay 4 combinaciones bloqueadas de 4 en duda: el que conoce la decisión no está.

**Dónde deja de valer:** se enumeran las caídas de un solo coordinador y, en dos puntos, de un participante; con particiones de red o varios fallos simultáneos hay más casos. Ningún escenario deja el resultado no atómico (0 de 88): lo que fallan son el avance y los cerrojos, no la atomicidad.

### Cuánto cuesta esperar

El segundo experimento simula 20 000 transacciones de tres participantes. Un 1 % de ellas sufre la caída del coordinador en un punto al azar, con recuperación de 100 a 1 000 pasos. De ellas, 186 dejan algún participante en duda y 90 siguen bloqueadas tras cooperar. Una transacción sana retiene su cerrojo 4 pasos; una bloqueada, hasta 1 000.

![Barras: con 2PC, 20 000 transacciones retienen cerrojos 380 384 pasos en total y el cerrojo más largo sobre una fila dura 1 000 pasos cuando el coordinador cae; con sagas, donde cada paso confirma localmente, son 60 000 pasos y como mucho 1 paso por fila.](../../../content/part-32/figures/se-p32-c013-pasos-de-cerrojo-con-2pc-y-con-saga.svg)

**Cómo leer la figura.** Cada barra es una suma de pasos de simulación durante los que alguna fila está retenida. 2PC acumula 380 384 pasos de cerrojo en tres participantes y su cerrojo más largo sobre una fila llega a 1 000 pasos; la saga acumula 60 000 (un paso por transacción local) y nunca retiene una fila más de un paso.

**Dónde deja de valer:** 4 pasos por ronda, recuperación de 100 a 1 000 pasos y caída del 1 % son supuestos del autor, y la barra de 1 paso es simbólica. El resultado muestra el mecanismo: un porcentaje pequeño de caídas domina el tiempo total de cerrojo.

### Qué se paga con una saga

La saga no espera, pero otros la ven a medias. En el mismo modelo, el 3 % de las sagas falla por una regla de negocio y compensa los pasos anteriores; cada compensación falla el 20 % de las veces por intento y se reintenta hasta tres veces. Con un 10 % de lecturas que tocan las mismas filas, el experimento cuenta las lecturas que ven un estado intermedio y las esperas que sufre 2PC.

![Barras: con 2PC, 186 de 20 000 transacciones tienen algún participante en duda, 90 siguen bloqueadas tras preguntar a los demás y 984 transacciones nuevas esperan por un cerrojo; con sagas no hay esperas, pero 4 703 lecturas ven un estado intermedio, se ejecutan 1 232 compensaciones y 11 agotan sus tres intentos y requieren a una persona.](../../../content/part-32/figures/se-p32-c013-esperas-frente-a-estados-intermedios.svg)

**Cómo leer la figura.** Cada barra es un recuento de una consecuencia distinta; no se comparan entre sí por altura sino por naturaleza. 2PC produce 90 transacciones bloqueadas y 984 llegadas que esperan; la saga produce 4 703 lecturas parciales, 1 232 compensaciones ejecutadas (de 616 sagas fallidas) y 11 compensaciones agotadas que exigen intervención humana.

**Dónde deja de valer:** el 3 % de fallos de negocio, el 20 % de fallo de compensación y el 10 % de lecturas conflictivas son supuestos. 2PC convierte el fallo en espera; la saga lo convierte en estados visibles y en código de compensación que también falla. Ninguno ofrece aislamiento gratis.

### Confirmar sin preparar

Para medir qué aporta la fase de preparación, el experimento cuenta cuántas de las 8 combinaciones de éxito y fallo local dejan un resultado no uniforme si el coordinador solo envía «confirmar».

![Barras: si el coordinador manda confirmar a tres participantes sin preguntarles antes si pueden, 6 de las 8 combinaciones de éxito y fallo local (75 por ciento) dejan a unos confirmados y a otros no; con 2PC ninguno de los 88 escenarios enumerados, caídas del coordinador incluidas, deja un resultado no atómico.](../../../content/part-32/figures/se-p32-c013-confirmar-sin-preparar-frente-a-2pc.svg)

**Cómo leer la figura.** La barra coral es el porcentaje de casos con confirmaciones parciales sin fase de preparación (6 de 8, 75 %); la verde, el de 2PC (0 de 88, 0 %). La diferencia no es de probabilidad de fallo sino de diseño: quien promete preparar ya no puede abortar solo.

**Dónde deja de valer:** la enumeración supone participantes que cumplen su promesa de preparar y registros duraderos; un participante que miente o pierde su registro rompe la atomicidad.

## Definiciones de trabajo

- **[atomicidad](../../../glosario/entradas/a/atomicidad.md):** propiedad de una operación que o se aplica entera o no se aplica.
- **[preparado](../../../glosario/entradas/p/preparado.md):** estado de un participante que votó «sí», registró su promesa y espera la decisión.
- **[en duda](../../../glosario/entradas/e/en-duda.md):** estado de un participante preparado que no conoce la decisión.
- **[terminación cooperativa](../../../glosario/entradas/t/terminacion-cooperativa.md):** consulta entre participantes para resolver un estado en duda sin el coordinador.
- **[compensación](../../../glosario/entradas/c/compensacion.md):** operación nueva que deshace el efecto de un paso ya confirmado de una saga.

Las definiciones son operativas para la plataforma de cursos. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El fragmento ejecuta 2PC con tres participantes y un coordinador que cae tras recoger los votos y antes de registrar la decisión. Antes de ejecutarlo, predice en qué estado quedan los participantes.

```python
class Participante:
    def __init__(self, nombre, puede):
        self.nombre, self.puede, self.estado = nombre, puede, "inicial"

    def preparar(self):
        self.estado = "preparado" if self.puede else "abortado"
        return self.puede

    def decidir(self, decision):
        self.estado = decision


def dos_fases(participantes, caer_tras_votos=False):
    votos = [p.preparar() for p in participantes]
    decision = "comprometido" if all(votos) else "abortado"
    if caer_tras_votos:
        return None  # cae sin registrar ni enviar la decisión
    for p in participantes:
        p.decidir(decision)
    return decision

for caer in (False, True):
    ps = [Participante("pagos", True), Participante("stock", True), Participante("envio", True)]
    d = dos_fases(ps, caer)
    print("caída:", caer, "decisión:", d, [(p.nombre, p.estado) for p in ps])
```

Resultado ejecutado: sin caída, `decisión: comprometido` y los tres participantes en `comprometido`; con la caída, `decisión: None` y los tres en `preparado`. Los tres votaron «sí», nadie conoce la decisión y ninguno puede abortar ni confirmar por su cuenta: es el escenario bloqueado de la figura. El ejemplo omite el registro en disco, los mensajes y la recuperación; es solo la forma del estado.

## Ejemplo profesional

La plataforma de cursos usa una saga orquestada para la compra: reservar cupo, cobrar, crear matrícula, con compensaciones idempotentes (liberar cupo, reembolsar) identificadas por la clave de la compra. Entre sus bases de datos de pagos y de matrículas, que comparten un gestor de transacciones externo, mantiene un 2PC solo para la única operación en que un estado intermedio sería inaceptable: asignar la matrícula y descontar el último cupo. Compara tres decisiones: qué ve un lector entre «cupo reservado» y «cobro hecho», qué ocurre si el orquestador cae a mitad, y qué pasa si el reembolso falla tres veces.

## Práctica guiada

1. Predice, para cada punto de caída del coordinador, cuántas de las 8 combinaciones de votos dejan a alguien en duda; ejecuta `python scripts/experiments_part32_amp.py dos_fases` y corrige.
2. Ejecuta el ejemplo mínimo y añade la caída tras enviar la decisión a un solo participante; explica el estado de cada uno.
3. Implementa la terminación cooperativa en el ejemplo: un participante preparado pregunta a los demás y resuelve cuando puede.
4. Cambia la probabilidad de caída del coordinador del experimento (de 1 % a 0,1 % y a 5 %) y anota cómo cambian los pasos de cerrojo totales.
5. Escribe una compensación idempotente para «cobrar» y pruébala ejecutándola dos veces.
6. Para tu servicio real o ficticio, lista las operaciones que tocan más de un almacén y clasifícalas: 2PC, saga o rediseño para que toquen uno solo.
7. Entrega `compromiso-log.md` y pide a otra persona que encuentre el punto de caída que más te sorprendió.

## Ejercicios

1. **Enumeración:** dibuja los estados de tres participantes cuando el coordinador cae tras enviar la decisión a uno, y explica por qué la terminación cooperativa lo resuelve solo si ese participante sigue vivo.
2. **Presunción de aborto:** explica qué ocurre si el coordinador se recupera sin decisión registrada y por qué abortar es seguro en ese caso y no si la decisión estaba registrada.
3. **Compensación:** diseña la compensación de «emitir matrícula» y decide qué hacer si el estudiante ya descargó material.
4. **Elección:** para tres operaciones (transferir saldo entre dos cuentas, reservar un asiento, publicar una nota) decide 2PC, saga o un solo almacén, y justifica con una cifra de la clase.

## Reto verificable

Entrega `compromiso-log.md` con la tabla de escenarios por punto de caída, la predicción previa, las cifras de cerrojo y de esperas, y una decisión razonada para una operación de tu servicio. Se aprueba si otra persona reproduce las cifras desde un checkout limpio y puede señalar qué participante queda bloqueado en el escenario «todos votaron sí y el coordinador cae antes de enviar». No se aprueba por afirmar que 2PC «no pierde datos»: debe mostrarse qué cuesta.

## Caso conductor

La compra de un curso combina cobro, cupo y matrícula (`SE-P32-C009` y `SE-P32-C011`). Mantén la saga para el flujo normal y revisa un solo cambio: añadir un cuarto paso, la factura electrónica. Reescribe la lista de compensaciones y el estado intermedio visible, y decide si ese paso va dentro de la saga o fuera, como evento posterior idempotente.

## Preguntas frecuentes

### ¿2PC pierde datos si el coordinador cae?

No pierde la atomicidad: en los 88 escenarios ninguno terminó con un resultado mixto. Lo que pierde es el avance: 90 de 20 000 transacciones simuladas quedaron bloqueadas hasta la recuperación, reteniendo cerrojos.

### ¿Una saga reemplaza a una transacción distribuida?

No en general. Reemplaza el cerrojo largo por estados visibles y compensaciones. Si el negocio no tolera que un lector vea «cupo reservado, cobro pendiente», la saga necesita medidas adicionales o no es adecuada.

### ¿Qué pasa si falla la compensación?

Se reintenta (por eso debe ser idempotente) y, si se agotan los intentos, la saga queda en un estado que requiere intervención humana: 11 de 1 232 compensaciones en el modelo. Hay que diseñar de antemano quién recibe ese aviso.

### ¿Por qué no usar `PREPARE TRANSACTION` desde la aplicación?

Porque la propia documentación lo desaconseja: está pensado para un gestor externo que cierre pronto cada transacción preparada, y una preparada olvidada retiene cerrojos e interfiere con la limpieza de la base.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **el coordinador cae tras recoger los votos y antes de enviar la decisión**. Ejecuta el ejemplo mínimo con `caer_tras_votos=True`. **Síntoma:** los tres participantes quedan en `preparado` y las filas siguen retenidas. **Hipótesis rivales:** (a) un participante falló; (b) el coordinador cayó antes de decidir. **Prueba:** consulta los estados: ninguno abortó y ninguno confirmó, y los tres votaron «sí». **Causa:** no hay decisión conocida y nadie puede inferirla. **Corrección:** recuperar el coordinador (que reenvía la decisión o aplica la presunción de aborto si no registró ninguna) o replicar su registro por consenso. **Regresión:** una prueba que cae el coordinador en cada punto de la tabla y comprueba que, al volver, todos terminan en el mismo estado.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| Un cupo queda ocupado sin pago | Se confirma en cada servicio sin preparar ni compensar | Preparar antes de confirmar o compensar el paso previo |
| Filas bloqueadas tras reiniciar el coordinador | Participantes preparados sin decisión | Registrar la decisión antes de enviarla y recuperar desde ese registro |
| La compensación se ejecuta dos veces y devuelve el doble | No es idempotente | Clave de operación y comprobación de estado |
| Un lector muestra «pagado» y luego «cancelado» | Estado intermedio visible de la saga | Estados explícitos («pendiente») y lecturas que los respeten |
| Transacciones preparadas olvidadas en la base | Gestor externo ausente o sin tiempo límite | Monitorizar y cerrar las preparadas; limitar su número |
| Se asume que «entregar al menos una vez» es exactamente una | Mensajes duplicados en la salida | Receptor idempotente con identificador de mensaje |

## Entorno y archivos clave

```text
work/SE-P32-C013/
├── README.md
├── dos_fases.py
├── saga.py
└── evidence/compromiso-log.md
```

El `README` declara plataforma, versión de Python, semillas (7474 y 8585) y comandos. El experimento es `scripts/experiments_part32_amp.py dos_fases` y usa `itertools` y `random`; los recuentos fueron idénticos en Windows y Ubuntu (WSL2); los pasos son de simulación y no se usan tiempos de reloj como resultado.

## Seguridad, ética y accesibilidad

- usa datos sintéticos: nunca copies cobros, tarjetas ni matrículas reales a las pruebas;
- una compensación que reembolsa dinero es una operación sensible: registra quién y cuándo la dispara y limita sus permisos;
- avisa a las personas afectadas cuando una saga queda en estado manual (compensación agotada): un cobro sin matrícula es un daño real;
- diseña los estados intermedios con texto claro («pendiente de confirmación»), no solo con color, para que un lector de pantalla los distinga;
- no pruebes caídas del coordinador en producción sin alcance acotado, hipótesis y condición de aborto (`SE-P32-C010`).

## Puente hacia el trabajo con agentes

Un agente al que se le pide «haz que estas tres escrituras sean atómicas» suele envolverlas en un `try/except` con reintentos o proponer una transacción distribuida sin hablar del bloqueo. Pídele que declare el punto de caída más dañino, qué queda retenido y por cuánto, qué estado intermedio verá un lector y si cada compensación es idempotente. Revisa que no afirme garantías («exactamente una vez», «sin bloqueo») que su diseño no respalda, y que enumere los escenarios de caída en lugar de probar el camino feliz.

## Transferencia

Traslada el análisis a otro dominio (una reserva de viaje con vuelo, hotel y pago, o un traspaso entre bancos ficticios): cambia los participantes y las compensaciones y conserva el procedimiento de enumerar puntos de caída, medir cerrojo y esperas y comparar con una saga. La transferencia está lograda cuando explicas qué dependía de los supuestos (1 %, 20 %, 3 %) y qué es un principio general.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de por qué un participante preparado no puede decidir solo |
| corrección | escenarios y cifras reproducibles |
| diseño | elección de 2PC, saga o un solo almacén justificada con una cifra |
| diagnóstico | reproducción del bloqueo con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se probó: particiones, varios fallos y sistemas reales |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- [PostgreSQL: PREPARE TRANSACTION](https://www.postgresql.org/docs/current/sql-prepare-transaction.html) — primitiva de compromiso en dos fases y sus avisos de uso; autoridad: proyecto PostgreSQL.
- [microservices.io: Saga](https://microservices.io/patterns/data/saga.html) — coreografía y orquestación y transacciones compensatorias; autoridad: Chris Richardson (patrón técnico, no norma).
- [Microsoft Learn: Saga distributed transactions pattern](https://learn.microsoft.com/en-us/azure/architecture/reference-architectures/saga/saga) — la saga como alternativa a la transacción distribuida; autoridad: Microsoft.
- [Raft: In Search of an Understandable Consensus Algorithm](https://raft.github.io/raft.pdf) — registro replicado por mayoría como base de un coordinador tolerante a fallos; autoridad: Ongaro y Ousterhout.
- Gray, J. y Lamport, L., «Consensus on Transaction Commit», ACM TODS 31(1), 2006 (enlace no verificado en esta ejecución: respondió 403; búscalo por título) — relación entre compromiso y consenso; autoridad: ACM.
- Garcia-Molina, H. y Salem, K., «Sagas», SIGMOD 1987 (enlace no verificado en esta ejecución; búscalo por título) — origen del término; autoridad: ACM.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real. Los enlaces con dirección se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron 200; de PostgreSQL y de microservices.io se leyó además el texto citado ese día. Las dos referencias académicas del compromiso y de las sagas se citan por título porque su enlace no pudo verificarse.

## Límites y siguiente paso

Se ejecutaron dos experimentos con datos sintéticos (enumeración de 88 escenarios y 20 000 transacciones simuladas) en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió ningún coordinador real, no se modelaron particiones de red ni más de un fallo simultáneo, y los porcentajes de fallo los fijó el autor. La clase siguiente, `SE-P32-C014`, pregunta cómo comprobar que un almacén replicado cumple de verdad la consistencia que promete, con el método de Jepsen.

## Glosario

- **[acuerdo de compromiso](../../../glosario/entradas/a/acuerdo-de-compromiso.md):** problema de que todos los participantes terminen confirmando o todos abortando.
- **[presunción de aborto](../../../glosario/entradas/p/presuncion-de-aborto.md):** regla por la que un coordinador sin decisión registrada aborta al recuperarse.
- **[coreografía](../../../glosario/entradas/c/coreografia.md):** coordinación de una saga en que cada servicio reacciona a eventos de otro.
- **[orquestación](../../../glosario/entradas/o/orquestacion.md):** coordinación de una saga por un orquestador que ordena los pasos.
- **[outbox](../../../glosario/entradas/o/outbox.md):** tabla en la que se escribe un mensaje junto con el cambio de datos para publicarlo después.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Acuerdo de compromiso](../../../glosario/entradas/a/acuerdo-de-compromiso.md) · [Atomicidad](../../../glosario/entradas/a/atomicidad.md) · [Compensación](../../../glosario/entradas/c/compensacion.md) · [Coreografía](../../../glosario/entradas/c/coreografia.md) · [En duda](../../../glosario/entradas/e/en-duda.md) · [Orquestación](../../../glosario/entradas/o/orquestacion.md) · [Outbox](../../../glosario/entradas/o/outbox.md) · [Preparado](../../../glosario/entradas/p/preparado.md) · [Presunción de aborto](../../../glosario/entradas/p/presuncion-de-aborto.md) · [Terminación cooperativa](../../../glosario/entradas/t/terminacion-cooperativa.md).

---

[← SE-P32-C012 — CRDT y replicación sin coordinación](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c012-crdt-y-replicacion-sin-coordinacion/README.md) · [↑ Parte 32](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P32-C013.html) · [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md)
