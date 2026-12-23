# SE-P20-C016 — Webhooks y eventos salientes

[← SE-P20-C015 — Versionado y retiro de APIs](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md) · [↑ Parte 20](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P20-C016.html) · [SE-P20-C017 — Pruebas de API →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que diseñes el sentido contrario de una API: la plataforma que llama al cliente cuando algo ocurre. Debes poder explicar qué garantiza y qué no una entrega por HTTP, firmar un evento de modo que el receptor pueda confiar en él, reintentar sin que una caída del receptor se convierta en una avalancha, y construir un receptor que absorba duplicados y desorden en vez de suponer que no ocurren.

**Por qué aparece aquí.** `SE-P20-C006` trató la idempotencia de las solicitudes que recibe el servicio y `SE-P20-C007` los trabajos diferidos con colas. Un webhook combina ambas ideas, pero con un destinatario que no controlas. Es una ampliación del bloque y se apoya en `SE-P20-C005` (verificar quién habla) y en `SE-P20-C015` (el contrato de los eventos también cambia y se versiona).

**Error conceptual que debe corregir.** Creer que «el webhook llega una vez, en orden y con datos de la plataforma». Llega al menos una vez si se reintenta, puede llegar dos, puede llegar desordenado, puede no llegar, y cualquiera que conozca la dirección del receptor puede enviarle un evento falso si no se verifica.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántos eventos se pierden con un receptor caído media hora según la política de reintento; luego cuentas cuántos se procesan más de una vez; comparas las entidades que acaban en un estado incorrecto cuando los reintentos reordenan los eventos; y por último lanzas cinco ataques contra cuatro verificadores de firma. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación tras una demora; y [Education for Life and Work](https://nap.nationalacademies.org/resource/13398/dbasse_084153.pdf) exige devolución que explique la causa del error.

**Evidencia de aprendizaje.** `webhooks-log.md` con la tabla de tres políticas de reintento (perdidos, repetidos, intentos y llegadas por minuto), la comparación de dos estrategias de orden, la matriz de cinco ataques por verificador y el diseño del receptor con su regla de deduplicación.

**Límite de la conclusión.** El emisor, el receptor y los eventos son sintéticos. La caída de 30 minutos, el 5 % de errores y el 3 % de respuestas perdidas son supuestos del autor; el secreto y los cuerpos son constantes de laboratorio. El experimento no mide canales laterales de tiempo ni la gestión real de secretos compartidos.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| Standard Webhooks (especificación) | Propone firmar identificador, marca de tiempo y cuerpo, y que el receptor verifique la firma y rechace marcas de tiempo fuera de una ventana. | No es un estándar de un organismo reconocido: es una convención de varios proveedores. |
| GitHub Docs: validar entregas de webhooks | Describe la firma HMAC SHA-256 del cuerpo en una cabecera y la recomendación de comparar en tiempo constante. | No describe los controles de otros proveedores. |
| Stripe Docs: webhooks | Describe una cabecera con marca de tiempo y firma, una tolerancia por defecto de cinco minutos y que los eventos pueden llegar repetidos y desordenados. | No es una norma ni garantiza el comportamiento de otros emisores. |
| Exponential Backoff and Jitter (AWS Architecture Blog) | Muestra que el retroceso exponencial con aleatoriedad reduce la carga sincronizada sobre un servicio que se recupera. | No mide el comportamiento de cada receptor concreto. |
| HMAC: Keyed-Hashing for Message Authentication (RFC 2104) | Define el mecanismo de firma con una clave compartida y una función hash. | No dice cómo guardar ni rotar el secreto compartido. |
| OWASP API Security Top 10 (2023) | Incluye la falsificación de solicitudes del lado del servidor, riesgo de cualquier emisor que llame a direcciones dadas por clientes. | No mide su frecuencia en esta plataforma. |

## Antes de empezar

Recupera `SE-P20-C006` y `SE-P20-C007`: sabes que reintentar crea duplicados y que un trabajo diferido necesita una clave para no repetirse. La pregunta activa es: **si la plataforma avisa a un tercero de que una entrega cambió y el tercero no responde, ¿qué hace la plataforma, y qué hace el tercero cuando el mismo aviso le llega dos veces o fuera de orden?**

## Prerrequisitos

- Haber completado `SE-P20-C006` y `SE-P20-C007`, o poder explicar la idempotencia y la entrega al menos una vez.
- Python 3.11 o posterior; el experimento usa `hmac`, `hashlib`, `random` y `json`.
- Saber qué es una firma HMAC de forma conceptual (un código que solo puede calcular quien conoce la clave).
- Saber qué es una llamada HTTP con una respuesta 2xx, 4xx o 5xx.

## Problema auténtico

La secretaría de una universidad se integra con la plataforma de entregas mediante un webhook: cada vez que una entrega se califica, la plataforma envía un `POST` a la dirección que la secretaría registró. En un mes ocurre lo siguiente. La secretaría actualiza su sistema y está media hora caída; al volver, recibe una avalancha y su servicio se cae otra vez. Una nota aparece dos veces en el expediente de una estudiante. Una calificación corregida queda sobrescrita por la anterior porque el evento viejo llegó después. Y un compañero de otra institución descubre que la dirección del receptor es pública y envía un evento falso que cambia una nota. La plataforma «envió el evento» en los cuatro casos.

## Objetivos observables

Al terminar podrás:

1. explicar qué garantiza una entrega por webhook y qué no (al menos una vez, sin orden, sin autenticación por sí sola);
2. medir eventos perdidos y repetidos con tres políticas de reintento y observar la carga sobre el receptor al recuperarse;
3. diseñar un receptor que absorba duplicados con un identificador y desorden con una versión;
4. implementar y atacar la verificación de una firma con marca de tiempo, ventana e identificador visto;
5. declarar la política de reconciliación que corrige lo que ningún reintento recupera.

## Mapa conceptual

![Diagrama de flujo con 10 pasos. Recorrido: «Evento en la plataforma»; luego «Cola de salida»; luego «Firmar identificador, hora y cuerpo»; luego «Enviar con tiempo máximo»; luego «Receptor» y «Reintentar con retroceso y jitter»; luego «Verificado» y «Reconciliar con la API»; luego «Responder 2xx sin repetir el efecto» y «Encolar y responder 2xx rápido». Retornos: «Reintentar con retroceso y jitter» lleva a «Enviar con tiempo máximo».](../../../site/assets/figures/mermaid-1cfca8cf01.svg)

El mapa se lee de izquierda a derecha: el emisor firma y envía desde una cola; el receptor verifica, descarta lo ya visto y responde rápido; el emisor reintenta con retroceso aleatorio mientras no reciba un 2xx y, si se agotan los intentos, la diferencia se corrige consultando la API. No es una garantía de entrega: es un conjunto de decisiones que reducen lo que se pierde y hacen seguro lo que se repite.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Semántica de entrega | Sin saber que es «al menos una vez», el receptor asume una sola. | Duplicados con la política de reintento |
| Política de reintento | Un reintento fijo sincroniza a todos y no sobrevive a una caída larga. | Perdidos y carga tras la recuperación |
| Orden y versión | Los reintentos reordenan; sin versión, un evento viejo pisa a uno nuevo. | Entidades en estado erróneo según la estrategia |
| Autenticación del emisor | La dirección del receptor no es un secreto; sin firma, cualquiera envía eventos. | Ataques aceptados por verificador |
| Reconciliación | Ningún reintento acotado recupera todo; hay que poder consultar el estado verdadero. | Procedimiento y frecuencia declarados |

## Conceptos y decisiones

### 1. Qué garantiza una entrega por HTTP

El emisor envía un `POST` y espera una respuesta 2xx. Si la recibe, da el evento por entregado. Si no la recibe (error 5xx, tiempo agotado, conexión rota), no sabe si el receptor lo procesó: la respuesta pudo perderse *después* de que el receptor actuara. La única política segura para el emisor es reintentar, y por eso la entrega es **al menos una vez**: puede haber duplicados. Tampoco hay orden: un evento viejo cuyo primer intento falló puede llegar después de uno nuevo. Y no hay autenticación: cualquiera que conozca la dirección puede enviar algo con la forma de un evento.

### 2. Reintentar sin crear una avalancha

Una política de reintento define cuántas veces y con qué espaciado. Con un **espaciado fijo** (un minuto), todos los eventos que fallaron durante una caída se reintentan al mismo ritmo: la carga se acumula y cae sobre el receptor en el momento en que se recupera. Además, ocho intentos a un minuto no cubren una caída de 30 minutos. El **retroceso exponencial con jitter** (cada espera crece de forma exponencial hasta un tope y se elige al azar dentro de un intervalo) reparte los reintentos en el tiempo y llega más lejos con el mismo número de intentos. El emisor también debe poner un tiempo máximo a cada llamada y suspender la entrega a un destino que falla de forma persistente, para no gastar sus propios recursos.

### 3. Un receptor que tolera duplicados y desorden

El receptor responde pronto con un 2xx después de validar y encolar, y procesa fuera de la solicitud (así evita que el emisor reintente por lentitud). Para absorber los **duplicados**, guarda el identificador del evento y no repite el efecto de uno ya visto (idempotencia, como en `SE-P20-C006`). Para el **desorden**, cada evento de una entidad lleva un número de versión o de secuencia, y el receptor aplica un evento solo si su versión es mayor que la última que aplicó para esa entidad; un evento viejo que llega tarde se descarta. Con eventos que solo avisan («la entrega 7 cambió») y no llevan el estado completo, el receptor consulta la API para obtener el estado actual, que evita el problema del orden a cambio de una llamada.

### 4. Firmar y verificar

El emisor calcula una firma HMAC sobre un mensaje que incluye una **marca de tiempo** y el **cuerpo** (y, según la especificación, el identificador) con un secreto compartido, y la envía en una cabecera junto con la marca de tiempo. El receptor recalcula la firma con la marca de tiempo recibida, la compara en tiempo constante, y rechaza la entrega si la marca de tiempo está fuera de una **ventana** (por ejemplo, cinco minutos). Cada pieza cierra un ataque: la firma impide fabricar o alterar un evento; la marca de tiempo firmada y la ventana impiden reenviar una entrega capturada horas después; el identificador visto impide repetirla dentro de la ventana. Para rotar el secreto sin interrumpir, el receptor acepta temporalmente dos secretos. Un emisor que llama a direcciones que registran los clientes debe además validarlas y bloquear destinos internos, porque, si no, un webhook sirve para hacer que el servidor del emisor llame a su propia red (falsificación de solicitudes del lado del servidor).

### 5. Reconciliar

Ninguna política de reintento acotada garantiza la entrega: tras el último intento el evento se pierde. La respuesta práctica es ofrecer una forma de recuperar el estado verdadero: un endpoint que lista los eventos desde un punto (con cursor, como en `SE-P20-C014`) o la consulta directa de la entidad. El receptor lo ejecuta de forma periódica y tras una caída. Así el webhook queda como un aviso rápido y la API como la fuente de verdad.

### Tres políticas de reintento frente a una caída de 30 minutos

El experimento envía 5 000 eventos distribuidos en 120 minutos a un receptor que está caído entre los minutos 40 y 70, falla el 5 % del resto de las veces y, en el 3 % de las entregas que procesa, la respuesta se pierde (semilla 1616). **Sin reintentos** se pierden **1 444** eventos y ninguno se repite. Con **reintento fijo cada minuto y ocho intentos** se pierden **949** y **116** se procesan más de una vez; los intentos suman 13 214 y en los diez minutos posteriores a la recuperación llegan hasta 345 solicitudes por minuto. Con **retroceso exponencial con jitter y ocho intentos** se pierden **56**, **149** se procesan más de una vez, hay 12 143 intentos y el máximo tras la recuperación es de 245 por minuto.

```python
# retroceso exponencial con jitter completo, base de un minuto y tope de 30
t += rng.uniform(0, min(30.0, 1.0 * 2 ** k))
```

![Barras agrupadas con cinco mil eventos y un receptor caído treinta minutos: sin reintentos se pierden 1 444 y ninguno se repite; con reintento fijo se pierden 949 y 116 se procesan más de una vez; con retroceso exponencial y jitter se pierden 56 y 149 se repiten.](../../../content/part-20/figures/se-p20-c016-eventos-perdidos-y-repetidos.svg)

**Cómo leer la figura.** Cada grupo es una política; la barra coral son los eventos perdidos y la dorada, los que el receptor procesó más de una vez. Reintentar baja los perdidos y sube los repetidos: la recuperación se paga con duplicados, y por eso el receptor debe absorberlos. **Dónde deja de valer:** la caída de 30 minutos, el 5 % y el 3 % son supuestos del autor, y el receptor del modelo no limita su propia capacidad; en uno real, la avalancha del reintento fijo podría tumbarlo de nuevo. Con ocho intentos el jitter llega más lejos, pero no recupera el 100 %: por eso existe la reconciliación.

### Eventos desordenados

Se simulan 1 000 entidades que reciben tres eventos (creada, actualizada, eliminada) y a las que el 30 % de los eventos llega con un retraso aleatorio de hasta 2,2 unidades de tiempo (semilla 1717). Si el receptor **aplica los eventos en el orden de llegada**, **150** entidades terminan en un estado distinto de «eliminada». Si **aplica solo eventos con una versión mayor que la ya vista**, **0**.

![Barras: aplicando los eventos en el orden de llegada, 150 de 1 000 entidades terminan en un estado erróneo; aplicando solo si la versión es mayor, ninguna.](../../../content/part-20/figures/se-p20-c016-estado-final-segun-el-orden.svg)

**Cómo leer la figura.** Cada barra son las entidades de las 1 000 cuyo estado final no es el correcto. **Dónde deja de valer:** el retraso aleatorio es un supuesto; el experimento no considera eventos que se pierden del todo (los recupera la reconciliación) ni versiones por entidad que no sean monótonas, y supone que el emisor numera los eventos de una entidad de forma consecutiva.

### Cinco ataques y cuatro verificadores

El receptor se prueba contra cinco entregas hostiles: un cuerpo **fabricado** sin conocer el secreto; un cuerpo **alterado** con la firma de otro; una **repetición inmediata** de una entrega válida; una **repetición un día después**; y una entrega con la **marca de tiempo cambiada** cuando la firma solo cubre el cuerpo. Resultado: **sin firma** acepta los **5**; con **firma solo del cuerpo**, **3** (las dos repeticiones y la marca de tiempo cambiada); con **firma de marca de tiempo y cuerpo, sin ventana**, **2** (las dos repeticiones); con **ventana de cinco minutos e identificador ya visto**, **0**.

![Barras con cinco ataques: el receptor sin firma acepta los cinco; con firma solo del cuerpo, tres; con firma de marca de tiempo y cuerpo pero sin ventana, dos; con ventana de cinco minutos e identificador visto, ninguno.](../../../content/part-20/figures/se-p20-c016-ataques-aceptados-por-verificador.svg)

**Cómo leer la figura.** Cada barra es un verificador y su longitud, los ataques que acepta; los controles se acumulan de arriba abajo. La marca de tiempo solo ayuda si está dentro de lo que se firma, y solo corta la repetición con una ventana. **Dónde deja de valer:** el secreto y los cuerpos son sintéticos, y el experimento no mide canales laterales de tiempo ni qué ocurre con un secreto filtrado, que invalida todos los controles.

## Definiciones de trabajo

- **[webhook](../../../glosario/entradas/w/webhook.md):** llamada HTTP que la plataforma hace a una dirección registrada por un cliente cuando ocurre un evento.
- **[entrega al menos una vez](../../../glosario/entradas/e/entrega-al-menos-una-vez.md):** garantía de que un evento se intenta hasta recibir una confirmación, a costa de posibles duplicados.
- **[jitter](../../../glosario/entradas/d/dispersion.md):** aleatoriedad añadida a un tiempo de espera para que varios reintentos no coincidan.
- **[ventana de tolerancia](../../../glosario/entradas/v/ventana-de-tolerancia.md):** diferencia máxima aceptada entre la marca de tiempo firmada y la hora del receptor.
- **[reconciliación](../../../glosario/entradas/r/reconciliacion.md):** consulta periódica del estado verdadero para corregir lo que los eventos no entregaron.

Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El fragmento firma un cuerpo con una marca de tiempo. Antes de ejecutarlo, predice si la firma cambia al variar un solo carácter de la marca de tiempo.

```python
import hmac, hashlib
secreto, cuerpo = b"secreto-sintetico", b'{"evento":"entrega.calificada","id":"evt_1"}'
def firma(ts: int) -> str:
    return hmac.new(secreto, f"{ts}.".encode() + cuerpo, hashlib.sha256).hexdigest()
print(firma(1700000000)[:16], firma(1700000001)[:16])
```

Resultado: dos valores completamente distintos. La marca de tiempo forma parte del mensaje firmado, así que alterarla invalida la firma. Cambia el secreto y comprueba que ninguna de las dos firmas coincide con las anteriores.

## Ejemplo profesional

La plataforma publica los eventos de calificación a la secretaría con un identificador, una versión por entrega, una marca de tiempo y la firma de esos tres datos. La cola de salida reintenta ocho veces con retroceso exponencial y jitter, con un tiempo máximo de cinco segundos por llamada, y marca el destino como degradado tras una racha de fallos. La secretaría verifica la firma y la ventana, responde 2xx tras encolar, descarta los identificadores ya vistos y aplica solo versiones mayores. Un endpoint lista los eventos desde un cursor y la secretaría lo consulta cada hora. Compara este diseño con el original en tres casos: una caída de una hora, un evento repetido y un evento falso.

## Práctica guiada

1. Predice cuántos eventos se perderán sin reintentos, con reintento fijo y con retroceso; ejecuta `python scripts/experiments_part20_ext.py webhooks`.
2. Cambia la duración de la caída a 90 minutos y encuentra cuántos intentos necesita el retroceso para no perder más del 1 %.
3. Implementa el receptor con deduplicación por identificador y demuestra que un duplicado no repite el efecto.
4. Añade la versión por entidad y demuestra que el evento viejo se descarta.
5. Implementa los cuatro verificadores y comprueba la matriz de cinco ataques.
6. Escribe el procedimiento de reconciliación: qué consulta, con qué frecuencia y qué hace con una diferencia.
7. Entrega `webhooks-log.md` y pide a otra persona que añada un sexto ataque y que diga qué control lo detiene.

## Ejercicios

1. **Reintento:** calcula cuánto tiempo total cubren ocho intentos con espera fija de un minuto y con retroceso hasta 30; ¿cuál sobrevive a una caída de una hora?
2. **Duplicados:** diseña el almacén de identificadores vistos y decide cuánto tiempo conserva cada uno; ¿qué pasa si lo borras antes que el último reintento?
3. **Orden:** propón qué hacer cuando llega una versión mayor que la siguiente esperada (un hueco): ¿aplicar, esperar o reconciliar?
4. **Firma:** explica por qué firmar solo el cuerpo permite cambiar la marca de tiempo y qué rompería rotar el secreto sin periodo de solapamiento.

## Reto verificable

Entrega `webhooks-log.md` con la tabla de tres políticas de reintento, las dos estrategias de orden, la matriz de cinco ataques por verificador y el diseño del receptor. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede señalar qué evento quedaría sin recuperar si no existiera la reconciliación. No se aprueba por reintentar: debe mostrarse qué costo en duplicados trae cada política.

## Caso conductor

La plataforma de entregas ya autentica, pagina y versiona (`SE-P20-C005`, `SE-P20-C013` a `SE-P20-C015`). Ahora avisa a terceros sin perder ni repetir efectos. Recupera `SE-P20-C006`: la clave de idempotencia del receptor es el identificador del evento, y `SE-P20-C007`: la cola de salida es una cola como cualquier otra, con sus mensajes venenosos y su cola de errores. Cambia después una sola decisión, el tiempo máximo por llamada de 5 a 30 segundos, y revisa qué artefactos hay que tocar: los hilos ocupados, el retroceso y la alerta de destinos degradados.

## Preguntas frecuentes

### ¿Por qué no entregar exactamente una vez?

Porque no se puede garantizar sobre una red que puede perder la confirmación: el emisor nunca sabe con certeza si el receptor actuó. Lo que sí se puede es lograr un *efecto* único: entrega al menos una vez más un receptor que ignora los duplicados.

### ¿Hay que firmar si el webhook usa HTTPS?

Sí. HTTPS protege el canal entre dos extremos, pero no demuestra que quien envía sea la plataforma: cualquiera puede conectarse con HTTPS a la dirección del receptor. La firma demuestra que el emisor conoce el secreto.

### ¿Por qué responder 2xx antes de procesar?

Porque el emisor mide el tiempo de respuesta y reintenta si tarda. Si el receptor procesa dentro de la solicitud y es lento, provoca reintentos y duplicados. Validar, encolar y responder rápido separa la confirmación del trabajo.

### ¿Un evento «ligero» (solo el identificador) es mejor que uno completo?

Evita problemas de orden y de datos obsoletos, porque el receptor consulta el estado actual, a cambio de una llamada por evento y de depender de la disponibilidad de la API. Con eventos completos conviene la versión; con ligeros, la consulta. Es una decisión de diseño que se documenta.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **una calificación corregida queda sobrescrita por la anterior**. Aplica los eventos en el orden de llegada y retrasa uno. **Síntoma:** la secretaría muestra una nota que ya no es la vigente. **Hipótesis rivales:** (a) la plataforma envió la nota antigua en último lugar; (b) el evento viejo llegó tarde por un reintento. **Prueba:** compara las marcas de tiempo de emisión con las de llegada y los números de versión. **Causa:** el receptor aplicó por orden de llegada y no por versión. **Corrección:** guardar la última versión aplicada por entidad y descartar eventos con versión menor o igual. **Regresión:** una prueba que entrega la versión 2 antes que la 1 y comprueba que el estado final es el de la 2.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| Un efecto ocurre dos veces | El receptor no deduplica por identificador | Almacén de identificadores vistos con vida mayor que el último reintento |
| La nota vieja pisa a la nueva | Aplicación por orden de llegada | Versión por entidad y descarte de lo viejo |
| El receptor cae al recuperarse | Reintentos sincronizados | Retroceso exponencial con jitter y límite de concurrencia |
| Un evento falso cambia datos | Sin firma o con firma solo del cuerpo | Firmar marca de tiempo y cuerpo, con ventana |
| Faltan eventos tras una caída larga | Se agotaron los intentos | Reconciliación periódica con la API |

## Entorno y archivos clave

```text
work/SE-P20-C016/
├── README.md
├── webhooks/
│   ├── emisor.py
│   ├── receptor.py
│   └── firma.py
├── tests/test_receptor.py
└── evidence/webhooks-log.md
```

El `README` declara plataforma, versión de Python, semillas (1616 y 1717) y comandos. El experimento es `scripts/experiments_part20_ext.py webhooks` y usa `hmac`, `hashlib`, `random` y `json`; las salidas fueron idénticas en CPython 3.12.9 (Windows 11) y 3.12.3 (Ubuntu bajo WSL2). El secreto del laboratorio es una constante sintética: nunca uses secretos reales en ejemplos.

## Seguridad, ética y accesibilidad

- valida y restringe las direcciones de destino (esquema, resolución y bloqueo de redes internas) antes de llamarlas;
- guarda el secreto de cada cliente como un secreto, nunca en el registro ni en el cuerpo del evento, y permite rotarlo con periodo de solapamiento;
- no incluyas datos personales innecesarios en el cuerpo: un webhook viaja por redes que no controlas;
- registra cada entrega (identificador, destino, resultado, intento) sin guardar el cuerpo sensible;
- ofrece al cliente una consola para ver entregas fallidas y reenviarlas, con texto claro y accesible con lector de pantalla.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «añade webhooks» suele escribir el envío y un reintento fijo, y omitir la firma con ventana, el identificador, la versión y la reconciliación. Pídele la política de reintento con sus números, la matriz de ataques y un receptor con una prueba de duplicado y otra de desorden. Revisa especialmente si el receptor aplica por orden de llegada: es el mismo defecto que sobrescribió la nota corregida.

## Transferencia

Traslada el experimento a otro de los dominios persistentes (por ejemplo, un sistema de reservas ficticio): cambia los eventos y conserva el procedimiento de contar perdidos y repetidos con tres políticas, medir el desorden y atacar la verificación. La transferencia está lograda cuando explicas qué dependía de los supuestos de la simulación y qué es un principio general de la entrega por reintento.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de la entrega al menos una vez y de qué pasa si se pierde la respuesta |
| corrección | perdidos, repetidos, estados erróneos y ataques aceptados reproducibles |
| diseño | receptor con deduplicación, versión, verificación y reconciliación |
| diagnóstico | reproducción de la nota sobrescrita con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se probó: un receptor real, secretos filtrados y la capacidad del receptor |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- [Standard Webhooks](https://www.standardwebhooks.com/) — convención de identificador, marca de tiempo y firma; autoridad: iniciativa de varios proveedores (convención, no norma).
- [GitHub Docs: validating webhook deliveries](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries) — firma HMAC SHA-256 y comparación en tiempo constante; autoridad: GitHub.
- [Stripe Docs: webhooks](https://docs.stripe.com/webhooks) — marca de tiempo, tolerancia, repetidos y desorden; autoridad: Stripe.
- [Exponential Backoff and Jitter (AWS Architecture Blog)](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/) — retroceso exponencial con aleatoriedad; autoridad: AWS.
- [HMAC (RFC 2104)](https://www.rfc-editor.org/rfc/rfc2104) — mecanismo de código de autenticación con clave; autoridad: IETF.
- [OWASP API Security Top 10 (2023)](https://owasp.org/API-Security/editions/2023/en/0x11-t10/) — falsificación de solicitudes del lado del servidor; autoridad: OWASP.
- [HTTP Semantics (RFC 9110)](https://www.rfc-editor.org/rfc/rfc9110) — métodos y códigos de estado; autoridad: IETF.
- [Python: hmac](https://docs.python.org/3/library/hmac.html) — HMAC y comparación en tiempo constante; autoridad: Python Software Foundation.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real. Los enlaces se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron; eso no verifica que cada afirmación esté en el pasaje citado. Los detalles de cada proveedor (nombres de cabeceras, tolerancia por defecto) deben releerse en su documentación antes de implementarlos.

## Límites y siguiente paso

Se ejecutaron tres experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió ningún receptor real, ni la capacidad de un receptor para sostener una avalancha, ni el comportamiento ante un secreto filtrado. La siguiente clase pregunta cómo se prueba todo lo anterior: qué defectos detecta una suite de pruebas de una API y qué no.

## Glosario

- **[emisor](../../../glosario/entradas/e/emisor.md):** sistema que genera y envía los eventos.
- **[receptor](../../../glosario/entradas/r/receptor.md):** sistema que expone la dirección y procesa los eventos.
- **[identificador de evento](../../../glosario/entradas/i/identificador-de-evento.md):** valor único que permite al receptor reconocer un evento repetido.
- **[cola de errores](../../../glosario/entradas/c/cola-de-errores.md):** destino de los eventos que agotaron sus intentos para revisarlos y reenviarlos.
- **[falsificación de solicitudes del lado del servidor](../../../glosario/entradas/f/falsificacion-de-solicitudes-del-lado-del-servidor.md):** ataque que hace que un servidor llame a direcciones elegidas por el atacante.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Cola de errores](../../../glosario/entradas/c/cola-de-errores.md) · [Dispersión](../../../glosario/entradas/d/dispersion.md) · [Emisor](../../../glosario/entradas/e/emisor.md) · [Entrega al menos una vez](../../../glosario/entradas/e/entrega-al-menos-una-vez.md) · [Falsificación de solicitudes del lado del servidor](../../../glosario/entradas/f/falsificacion-de-solicitudes-del-lado-del-servidor.md) · [Identificador de evento](../../../glosario/entradas/i/identificador-de-evento.md) · [Receptor](../../../glosario/entradas/r/receptor.md) · [Reconciliación](../../../glosario/entradas/r/reconciliacion.md) · [Semánticas de entrega](../../../glosario/entradas/s/semanticas-de-entrega.md) · [Ventana de tolerancia](../../../glosario/entradas/v/ventana-de-tolerancia.md) · [Webhook](../../../glosario/entradas/w/webhook.md).

---

[← SE-P20-C015 — Versionado y retiro de APIs](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md) · [↑ Parte 20](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P20-C016.html) · [SE-P20-C017 — Pruebas de API →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/README.md)
