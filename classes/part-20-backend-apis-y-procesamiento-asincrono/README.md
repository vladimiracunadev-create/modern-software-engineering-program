# Parte 20 — Backend, APIs y procesamiento asíncrono

<!-- visual-bloque:inicio -->
![Mapa del bloque 20: 17 clases con su tipo y sus horas.](../../site/assets/program/bloques/bloque-20.svg)
<!-- visual-bloque:fin -->

La [Parte 19](../part-19-web-frontend-y-aplicaciones-progresivas/README.md) terminó con una aplicación web que se comporta bien sin red. La pregunta cambia de «qué hace el cliente» a «qué hay al otro lado y qué promete». Esta parte trabaja sobre el **backend de la plataforma de entregas de tareas**, un caso sintético que recorre las diecisiete clases: una frontera entre lo que se confirma ahora y lo que se completa después, recursos con métodos de semántica conocida, una interfaz elegida por su costo, errores con una sola forma, identidad y autorización por objeto, operaciones que se pueden repetir, trabajo diferido que se entrega al menos una vez, archivos que no caben en memoria, protección contra la avalancha, sondeos y apagado ordenado, cómo se emite la identidad y cómo se listan, versionan y notifican los recursos, qué defectos detectan las pruebas de una API, una API defectuosa que reparar y un servicio contractual cuya promesa se comprueba.

## Pregunta rectora

> ¿Qué efecto se promete, cuándo se confirma y cómo se evita duplicarlo o perderlo?

## Antes del recorrido clase por clase

Esta parte no enseña un framework. Enseña a medir qué ocurre cuando algo cae entre dos pasos, a elegir métodos por sus garantías, a contar consultas y bytes de una pantalla, a validar con cargas límite, a atacar un verificador de tokens, a diseñar claves de idempotencia, a dimensionar una cola, a procesar archivos por trozos, a cachear sabiendo qué se sirve obsoleto, a separar vida de disponibilidad y a comprobar un contrato con mutaciones. Cada clase ejecuta experimentos con datos sintéticos que muestran un mecanismo (10 de 24 escenarios de caída con una violación grave, 984 filas ajenas leídas con identificadores secuenciales, 184 entregas duplicadas bajo caídas inyectadas) y declara lo que ese experimento no demuestra.

![Diagrama de flujo con 11 pasos. Recorrido: «Frontera de confirmación»; luego «Recursos y métodos»; luego «Estilo de interfaz»; luego «Validación y errores»; luego «Identidad y política»; luego «Idempotencia y reintentos»; luego «Trabajo diferido»; luego «Archivos y límites»; luego «Caché y protección»; luego «Sondeos y apagado»; luego «Servicio contractual». Retornos: «Servicio contractual» lleva a «Frontera de confirmación» (incidente o deriva).](../../site/assets/figures/mermaid-9440374f99.svg)

El diagrama se lee de izquierda a derecha y no es un proceso obligatorio. El retorno indica que un incidente, una deriva entre contrato e implementación o un defecto hallado reabre la frontera de confirmación; un servicio que pasa su evidencia no cierra el contrato, lo fecha.

## Resultados acumulativos

Podrás decidir qué paso va antes o después de la respuesta y medir qué estado deja cada punto de caída; clasificar operaciones por método y evitar la actualización perdida y la paginación inestable; elegir un estilo de interfaz y contar bytes, viajes y consultas; escribir un validador con lista de permitidos y medir su deriva con mutaciones; verificar un token con todas sus comprobaciones y proteger cada objeto por dueño; hacer repetible una operación con una clave y una política de reintento con jitter; dimensionar una cola y aislar un mensaje venenoso; procesar archivos por trozos con límites de nombre, tamaño y descompresión; cachear y limitar sabiendo qué deja pasar cada algoritmo; separar vida y disponibilidad y apagar sin cortar solicitudes; reparar una API con pruebas de regresión; y entregar un servicio con contrato comprobable, invariantes bajo fallos y alertas por tasa de consumo.

Al finalizar podrás defender un servicio con una frontera declarada, una política de acceso con denegación por defecto, operaciones repetibles, trabajo diferido con garantías, límites medidos y un contrato cuya deriva se detecta, y podrás indicar qué parte de tu conclusión es observación, cuál es inferencia y cuál es suposición.

## Prerrequisitos enlazados

- [Parte 3 — Redes, Internet y protocolos](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-03-redes-internet-y-protocolos/): solicitudes, respuestas, tiempos agotados y pérdida de paquetes.
- [Parte 13 — Especificaciones, contratos y modelos](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-13-especificaciones-contratos-y-modelos/): contratos, esquemas, compatibilidad y pruebas contractuales que esta parte pone en un servicio.
- [Parte 19 — Web, frontend y aplicaciones progresivas](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-19-web-frontend-y-aplicaciones-progresivas/): el cliente que envía las solicitudes que aquí se reciben.
- Python 3.11+ y terminal; los experimentos usan solo la biblioteca estándar y datos sintéticos.

## Bloques y progresión

1. **Fronteras e interfaces:** las clases 241–243 fijan qué se confirma y cuándo, cómo se nombran los recursos y qué estilo de interfaz conviene a cada pantalla.
2. **Contratos e identidad:** las clases 244–245 definen qué se rechaza, cómo se comunican los errores y quién puede hacer qué.
3. **Repetición y trabajo diferido:** las clases 246–248 hacen repetibles las operaciones, aceptan trabajo que se completa después y tratan los archivos extensos.
4. **Protección y operación:** las clases 249–250 limitan la carga, cachean y separan vida de disponibilidad con apagado ordenado.
5. **Ampliación profesional de la API:** las clases `SE-P20-C013` a `SE-P20-C017` profundizan en la emisión de identidad con OAuth 2 y OpenID Connect, el diseño de listas con filtros y cursores, el versionado y retiro de contratos, los webhooks y las pruebas de una API.
6. **Aplicar e integrar:** las clases 251–252 reparan una API defectuosa y entregan un servicio contractual y operable.

## Evidencia medida y límites

Las figuras y los ejemplos de esta parte usan experimentos ejecutados con CPython 3.12.9 en Windows 11 y repetidos con CPython 3.12.3 en Ubuntu bajo WSL2. Los datos son **sintéticos** y las semillas están fijadas: las salidas deterministas fueron idénticas en ambos sistemas. Las diferencias que se informan como resultados son cinco: los tiempos de servidor local y de lectura de archivos (por ejemplo, 40 solicitudes de 50 ms tardaron 3,42 s en Windows y 2,60 s en Ubuntu con un solo hilo, y 0,16 s y 0,14 s con un hilo por solicitud), las consultas al origen sin protección en una estampida de 200 hilos (169 a 189 en Windows y 46 a 129 en Ubuntu, frente a 1 con una sola carga en vuelo), el resultado de la prueba de nombres de archivo hostiles (3 de 12 escapan del directorio en Windows y 2 de 12 en Ubuntu porque Windows trata la barra invertida como separador), el orden de impresión de una carrera de ocho hilos y los tiempos de comparación de firmas, que son ruido de un intérprete y no prueban nada sobre canales laterales.

Los experimentos son: latencia de una cadena síncrona frente a una diferida, 24 escenarios de caída de un alta con y sin outbox y tres servidores HTTP locales (`SE-P20-C001`); un GET con efecto frente a un rastreador, la actualización perdida con y sin `If-Match` y la paginación por desplazamiento frente a la paginación por clave (`SE-P20-C002`); bytes y viajes de una pantalla en tres estilos, consultas N+1 y coste de consultas anidadas (`SE-P20-C003`); 14 cargas JSON límite contra dos validadores, 283 mutaciones de una respuesta y reintentos según la clasificación del error (`SE-P20-C004`); ocho ataques a un token, identificadores secuenciales y aleatorios con y sin comprobación de dueño y cobertura de una política de 48 decisiones (`SE-P20-C005`); duplicados con y sin clave de idempotencia, una tormenta de reintentos y la ventana de la clave (`SE-P20-C006`); efectos duplicados en una cola con visibilidad, espera frente a la teoría M/M/1 y un mensaje venenoso (`SE-P20-C007`); memoria por trozos, subida reanudable y nombres hostiles con bombas de descompresión (`SE-P20-C008`); aciertos y obsolescencia de una caché, una estampida y cuatro limitadores (`SE-P20-C009`); sondeos de vida, apagado con drenaje y calentamiento (`SE-P20-C010`); tres suites contra una API con diez defectos, reintroducción de cada defecto e inyección SQL (`SE-P20-C011`); y caídas inyectadas, alertas por tasa de consumo y deriva de un contrato de 12 rutas (`SE-P20-C012`). La ampliación añade: ocho ataques a un servidor de autorización con cinco configuraciones, un código interceptado con y sin PKCE y tres políticas de refresh token (`SE-P20-C013`); costo de `offset` y cursor en cinco profundidades, filas duplicadas y omitidas bajo escritura, un cursor con empates y el plan de ocho combinaciones de filtro y orden (`SE-P20-C014`); nueve cambios de contrato con dos tipos de lector, tres maneras de anunciar un retiro y las versiones vivas (`SE-P20-C015`); tres políticas de reintento, el orden de los eventos y cinco ataques a cuatro verificadores de firma (`SE-P20-C016`); y 14 defectos introducidos contra cuatro suites, su cobertura y 200 órdenes de ejecución (`SE-P20-C017`). Esos cinco experimentos están en `scripts/experiments_part20_ext.py` y sus salidas lógicas fueron idénticas en Windows y Ubuntu (SQLite 3.45.3 y 3.45.1).

Los parámetros (las latencias de 8, 400 y 150 ms, los porcentajes de caída del 5, 8 y 20 %, la capacidad de 400 solicitudes por segundo, el 1 % de mensajes venenosos, la popularidad Zipf, el SLO de 99,5 %, los diez defectos de la API del taller y las 200 mutaciones de un contrato) son supuestos del autor, no datos de un producto, una institución ni de personas reales. Los validadores, las suites y las comprobaciones se escribieron mirando los casos que miden, así que su acierto es optimista. No se usó ninguna herramienta de producción (un corredor de mensajes, un orquestador, un proxy, un proveedor de identidad, un servidor GraphQL), no se auditó ninguna API y no se midió a nadie. Algunas fuentes citadas por título no tienen enlace porque no se pudo verificar su dirección en esta ejecución (sin acceso de red autorizado): RFC 9457, RFC 6585, RFC 7519, RFC 8725, RFC 5789, el OWASP API Security Top 10, la guía de subida de archivos de OWASP, la documentación de claves de idempotencia de Stripe y de Amazon, los borradores del IETF sobre `Idempotency-Key` y `RateLimit`, la documentación de sondeos y terminación de Kubernetes, el principio de desechabilidad de Twelve-Factor, el patrón outbox, el protocolo tus, la tesis de Fielding, la documentación de gRPC y de colas de AWS, el artículo de estampida de caché y el de la fórmula de Little. Esta parte no tiene laboratorio propio en `labs/`; el proyecto integrador `SE-P20-C012` define el servicio y la evidencia. Cada clase termina con un puente hacia el trabajo con agentes.

## Guía razonada clase por clase

La plataforma de entregas mantiene una pregunta estable mientras cambian los mecanismos. Cada clase explica qué riesgo reduce, qué experimento lo muestra, qué no demuestra y qué evidencia permite abandonar la conclusión.

### Bloque 1 — Fronteras e interfaces

#### SE-P20-C001 — Responsabilidades y fronteras del backend

Qué hace el servidor antes y después de responder decide la latencia que ve el cliente y los estados que quedan tras una caída. La clase mide cuántas solicitudes superan un tiempo máximo en una cadena síncrona y en una que guarda y encola, enumera los 24 puntos de caída de un alta de tres pasos y compara tres servidores locales reales.

El estudiante entrega el reparto de responsabilidades del alta y su frontera de confirmación. `SE-P20-C002` pregunta cómo se nombran los recursos que esa frontera expone.

#### SE-P20-C002 — REST y semántica de recursos

Un método HTTP es una promesa que los intermediarios asumen sin preguntar. La clase mide qué borra un rastreador de enlaces si el borrado es un GET, qué pierde un PUT sin precondición frente a `If-Match` y qué repite la paginación por desplazamiento frente a la paginación por clave.

El estudiante entrega la tabla método × propiedad de cada operación. `SE-P20-C003` pregunta cuándo REST deja de ser la forma adecuada.

#### SE-P20-C003 — RPC, GraphQL y selección de interfaz

Cada estilo de interfaz mueve el costo de sitio. La clase mide los bytes y viajes de una pantalla en tres estilos, cuenta las consultas SQL de un resolvedor con y sin lotes y calcula cuántos nodos permite resolver un límite de profundidad y cuánto tráfico legítimo rechaza.

El estudiante entrega la decisión de estilo por superficie con una condición que la revertiría. `SE-P20-C004` pregunta cómo se valida lo que llega por cualquiera de ellas.

### Bloque 2 — Contratos e identidad

#### SE-P20-C004 — Validación, errores y contratos consistentes

Una validación que no cuenta los casos límite deja pasar lo que parece válido. La clase mide 14 cargas JSON contra un validador ingenuo y uno estricto, 283 mutaciones de una respuesta contra cuatro capas de comprobación y la carga adicional de reintentar todo frente a clasificar los errores.

El estudiante entrega la lista de permitidos, la forma única de error y la clasificación de reintentos. `SE-P20-C005` pregunta quién hace la solicitud.

#### SE-P20-C005 — Autenticación, autorización y contexto

Un token válido solo dice quién lo emitió. La clase ataca un verificador con ocho tokens, mide las filas ajenas que obtiene un alumno con identificadores secuenciales y aleatorios con y sin comprobación de dueño y calcula qué decisiones de una política de 48 celdas protege cada suite.

El estudiante entrega la política con denegación por defecto y el origen de cada dato de identidad. `SE-P20-C006` pregunta qué ocurre cuando una solicitud autorizada se repite.

### Bloque 3 — Repetición y trabajo diferido

#### SE-P20-C006 — Idempotencia, reintentos y deduplicación

Un tiempo agotado no dice si la operación ocurrió. La clase mide los duplicados tras perder la respuesta con y sin clave de idempotencia, simula una tormenta de reintentos con tres políticas y calcula qué fracción de los reintentos llega tras caducar la clave.

El estudiante entrega la clave, su huella y su retención con la política de reintento. `SE-P20-C007` aplica la idea al trabajo diferido.

#### SE-P20-C007 — Jobs, colas y procesamiento diferido

Ninguna cola entrega exactamente una vez. La clase mide los efectos duplicados de dos handlers cuando los trabajadores caen, compara la espera simulada con la teoría de una cola M/M/1 y observa cómo un mensaje venenoso acapara a los trabajadores según la política de reintento.

El estudiante entrega el contrato del trabajo con estados, intentos, plazo y cola de muertos. `SE-P20-C008` trata el trabajo más pesado, los archivos.

#### SE-P20-C008 — Archivos, streaming y cargas extensas

Un archivo es la entrada más grande y menos fiable. La clase mide el pico de memoria al leer un archivo entero y por trozos, compara reiniciar con reanudar una subida con caídas frecuentes, detecta un archivo truncado y prueba doce nombres hostiles y una bomba de descompresión en dos sistemas.

El estudiante entrega el contrato de la subida con trozo, plazo y límites. `SE-P20-C009` protege el servicio de la avalancha de solicitudes.

### Bloque 4 — Protección y operación

#### SE-P20-C009 — Caching, rate limiting y protección

Cachear compra velocidad con obsolescencia y limitar compra disponibilidad con rechazos. La clase mide aciertos y lecturas obsoletas en nueve configuraciones, reproduce una estampida de 200 hilos y compara cuatro limitadores ante una ráfaga en el borde de la ventana.

El estudiante entrega la política de caché y de límites por identidad. `SE-P20-C010` pregunta cómo se sabe que el servicio está listo y cómo se apaga.

#### SE-P20-C010 — Health, readiness y shutdown ordenado

Un sondeo de vida que consulta una dependencia convierte su caída en una cascada de reinicios. La clase mide los reinicios de dos diseños de sondeos, cuenta las solicitudes perdidas al apagar un servidor local con y sin drenaje y compara tres criterios para recibir tráfico con la caché fría.

El estudiante entrega los tres sondeos y el contrato de apagado. `SE-P20-C013` abre la ampliación profesional: cómo llega a la API el token que `SE-P20-C005` aprendió a verificar.

### Bloque 5 — Ampliación profesional de la API

#### SE-P20-C013 — OAuth 2 y OpenID Connect a fondo

OAuth 2 es un marco con decisiones que el servidor y el cliente deben tomar bien, y cada omisión deja un ataque abierto. La clase implementa un servidor y un cliente mínimos con controles que se activan de uno en uno, mide que de ocho ataques el atacante logra 8, 6, 5, 4 y 0 al añadir redirect exacto, `state`, PKCE y la validación del `id_token` y de la audiencia, cuenta 289 cuentas tomadas con un código interceptado en 1 000 sesiones sin PKCE y ninguna con él, y compara tres políticas de refresh token (1 435, 1 224 y 28 minutos de acceso tras un robo).

El estudiante entrega la matriz de ataques por configuración y la comparación de políticas de refresh token. `SE-P20-C014` pasa de cómo se emite la identidad a cómo se entregan listas grandes.

#### SE-P20-C014 — Paginación, filtros y diseño de consultas

Paginar con `offset` cobra por filas que nadie recibe, repite u omite filas si otros escriben y no sabe qué consulta dispara cada filtro. La clase mide 6 003 pasos con `offset` frente a 7 con cursor en la página 4 000 de 200 000 filas, 100 filas duplicadas y 80 omitidas con `offset` frente a 0 con cursor, 400 de 12 000 filas entregadas por un cursor sin desempate y el plan de ocho combinaciones de filtro y orden con y sin índices.

El estudiante entrega la tabla de combinaciones permitidas con su índice y el contrato del cursor. `SE-P20-C015` pregunta qué pasa cuando ese contrato cambia con clientes en uso.

#### SE-P20-C015 — Versionado y retiro de APIs

Un cambio es incompatible según quién lo lee y en qué dirección, no según si añade o quita. La clase clasifica nueve cambios de contrato con un lector estricto y uno tolerante (rompen 7 y 6; la regla «añadir es seguro» clasifica mal 3), compara tres maneras de anunciar un retiro (100 %, 36,9 % y 4,9 % del tráfico sigue en la versión antigua en la semana 26) y cuenta las versiones que mantiene el equipo con y sin política de retiro (7 frente a 2 o 3).

El estudiante entrega la tabla de cambios por tipo de lector y un plan de retiro con fechas, señales y criterio de apagado. `SE-P20-C016` mira el sentido contrario de la comunicación: la plataforma que llama al cliente.

#### SE-P20-C016 — Webhooks y eventos salientes

Una entrega por HTTP es al menos una vez, sin orden y sin autenticación propia. La clase compara tres políticas de reintento frente a una caída de 30 minutos (1 444, 949 y 56 eventos perdidos de 5 000; 0, 116 y 149 procesados más de una vez), mide que aplicar eventos por orden de llegada deja 150 de 1 000 entidades en un estado erróneo frente a 0 con versión, y ataca cuatro verificadores de firma con cinco entregas hostiles (5, 3, 2 y 0 aceptadas).

El estudiante entrega el diseño del receptor con deduplicación, versión, verificación y reconciliación. `SE-P20-C017` pregunta cómo se comprueba todo lo anterior.

#### SE-P20-C017 — Pruebas de API

Una suite en verde no demuestra que detecte defectos. La clase introduce 14 defectos en un manejador y mide cuántos detecta cada suite (2, 5, 10 y 13 de 14 con ejemplos, contrato, bordes y propiedades), contrasta la cobertura de líneas con la detección (dos suites con el 100 % ejecutado detectan el 71 % y el 93 %), identifica un mutante equivalente y mide que cuatro pruebas con datos compartidos fallan en 193 de 200 órdenes frente a 0 con datos aislados.

El estudiante entrega la tabla de defectos por suite, la cobertura y los supervivientes explicados. `SE-P20-C011` aplica todo el recorrido a una API defectuosa.

### Bloque 6 — Aplicar e integrar

#### SE-P20-C011 — Taller: reparar una API insegura e inconsistente

Una API puede superar su camino feliz con diez defectos. El taller mide qué ven tres suites, reintroduce cada defecto tras repararlo para saber qué suite lo detecta, descubre un defecto dormido que ninguna ve y mide doce cargas de inyección contra SQL concatenado y parametrizado.

El estudiante entrega el registro de reparación con pruebas de regresión y la lista de defectos dormidos. `SE-P20-C012` integra todo en un servicio contractual.

#### SE-P20-C012 — Proyecto: servicio contractual operable

Un contrato solo vale si una comprobación detecta la deriva, y la operabilidad solo vale si las alertas saltan a tiempo. El proyecto inyecta caídas en dos diseños y comprueba cuatro invariantes, calcula alertas por tasa de consumo en tres incidentes y mide qué capas detectan 189 mutaciones de un contrato de 12 rutas.

El estudiante entrega el contrato, la inyección de caídas, las alertas y la lista de promesas comprobadas, declaradas y supuestas. La [Parte 21](../part-21-software-movil-escritorio-y-multiplataforma/README.md) lleva el producto a móviles y escritorio.

## Resumen operativo del recorrido

| Clase | Capacidad que construye | Pregunta que resuelve | Evidencia acumulativa |
|---|---|---|---|
| [SE-P20-C001](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c001-responsabilidades-y-fronteras-del-backend/) | Responsabilidades y fronteras del backend | ¿Qué se confirma ahora y qué después? | `boundary-log.md` con fronteras, caídas y servidores |
| [SE-P20-C002](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c002-rest-y-semantica-de-recursos/) | REST y semántica de recursos | ¿Qué garantiza cada método a quien lo repite o lo cachea? | `rest-log.md` con métodos, concurrencia y paginación |
| [SE-P20-C003](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c003-rpc-graphql-y-seleccion-de-interfaz/) | RPC, GraphQL y selección de interfaz | ¿Cuántos viajes, bytes y consultas cuesta una pantalla? | `interface-log.md` con estilos, N+1 y coste |
| [SE-P20-C004](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c004-validacion-errores-y-contratos-consistentes/) | Validación, errores y contratos consistentes | ¿Qué se rechaza, cómo se cuenta y qué se reintenta? | `contract-log.md` con cargas, deriva y reintentos |
| [SE-P20-C005](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c005-autenticacion-autorizacion-y-contexto/) | Autenticación, autorización y contexto | ¿Quién pide, qué le corresponde y en qué contexto? | `access-log.md` con ataques, objetos y política |
| [SE-P20-C006](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c006-idempotencia-reintentos-y-deduplicacion/) | Idempotencia, reintentos y deduplicación | ¿Cómo sabe el servidor que esta solicitud ya ocurrió? | `retry-log.md` con duplicados, tormenta y ventana |
| [SE-P20-C007](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c007-jobs-colas-y-procesamiento-diferido/) | Jobs, colas y procesamiento diferido | ¿Qué pasa si el trabajador cae, si hay más trabajo que trabajadores o si un trabajo nunca termina? | `queue-log.md` con duplicados, espera y venenosos |
| [SE-P20-C008](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c008-archivos-streaming-y-cargas-extensas/) | Archivos, streaming y cargas extensas | ¿Qué pasa cuando el archivo es enorme, se corta o es hostil? | `files-log.md` con memoria, reanudación y límites |
| [SE-P20-C009](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c009-caching-rate-limiting-y-proteccion/) | Caching, rate limiting y protección | ¿Qué se reutiliza, qué se limita y qué ocurre en el borde? | `protection-log.md` con caché, estampida y limitadores |
| [SE-P20-C010](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c010-health-readiness-y-shutdown-ordenado/) | Health, readiness y shutdown ordenado | ¿Está vivo, está listo y cómo se retira sin cortar nada? | `ops-log.md` con sondeos, apagado y calentamiento |
| [SE-P20-C013](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c013-oauth-2-y-openid-connect-a-fondo/) | OAuth 2 y OpenID Connect a fondo | ¿Qué cierra cada control del flujo y cuánto dura el daño de un robo? | `oauth-log.md` con ataques, PKCE y refresh tokens |
| [SE-P20-C014](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/) | Paginación, filtros y diseño de consultas | ¿Qué cuesta una página profunda y qué consulta dispara cada filtro? | `paginacion-log.md` con pasos, consistencia y planes |
| [SE-P20-C015](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/) | Versionado y retiro de APIs | ¿Qué cambios rompen a qué cliente y cuándo se puede apagar una versión? | `versionado-log.md` con cambios, curvas de migración y versiones vivas |
| [SE-P20-C016](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/) | Webhooks y eventos salientes | ¿Qué pasa si el evento no llega, llega dos veces, llega desordenado o es falso? | `webhooks-log.md` con reintentos, orden y firmas |
| [SE-P20-C017](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c017-pruebas-de-api/) | Pruebas de API | ¿Qué defectos detecta una suite y cuáles deja pasar? | `pruebas-log.md` con defectos por suite, cobertura y órdenes |
| [SE-P20-C011](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c011-taller-reparar-una-api-insegura-e-inconsistente/) | Taller: reparar una API insegura e inconsistente | ¿Qué defectos ve cada tipo de prueba y cuáles ninguna? | `workshop-log.md` con la matriz defecto × suite |
| [SE-P20-C012](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c012-proyecto-servicio-contractual-operable/) | Proyecto: servicio contractual operable | ¿Qué promete el servicio y cómo demuestro que lo cumple aun si algo cae? | `service-log.md`, contrato y comprobador |

## Proyecto integrador

El proyecto **[SE-P20-C012](./se-p20-c012-proyecto-servicio-contractual-operable/README.md)** entrega un servicio con contrato comprobable: alta con clave de idempotencia y outbox, trabajo diferido con handler idempotente, errores de forma única, política de acceso con denegación por defecto, límites, sondeos y apagado ordenado. Lo acompañan la inyección de caídas con cuatro invariantes en dos diseños, un SLO con alertas por tasa de consumo, un comprobador de conformidad con sus mutaciones y la lista de promesas comprobadas, declaradas y supuestas. Se acompaña de los límites declarados: qué fallos no se inyectaron y qué cambios de significado no detecta el comprobador.

## Criterios de salida

- las diecisiete clases explican todos sus temas mediante mecanismos, ejemplos y límites;
- cada operación de escritura tiene una clave de idempotencia o una justificación de por qué no la necesita;
- cada acceso por identificador comprueba el dueño y la política tiene una prueba por cada celda denegada;
- los trabajos diferidos tienen estados consultables, intentos acotados, plazo y cola de muertos;
- las cifras, los porcentajes y las capacidades se declaran como supuestos y nunca como mediciones de un producto;
- el servicio separa vida, disponibilidad y arranque y declara su plazo de apagado;
- otra persona reproduce comandos y resultados desde un checkout limpio;
- el informe declara lo observado, lo inferido y lo no ejecutado.

## Preguntas de control por bloque

- ¿Qué paso va antes de la respuesta y qué estado deja una caída entre dos pasos?
- ¿Qué garantiza este método a un intermediario que lo repite o lo cachea?
- ¿Qué rechaza esta frontera sin explicar y cómo sabe el cliente si reintentar?
- ¿Quién hace la solicitud, qué le corresponde y qué dato de identidad viene del cliente?
- ¿Qué ocurre si esta operación llega dos veces, si el trabajador cae después del efecto o si la clave caducó?
- ¿Qué límite protege el servicio y qué patrón legítimo deja pasar en el borde?
- ¿Qué promete el servicio, cómo lo compruebo y qué incidente no dispararía ninguna alerta?

## Fuentes de la parte

- [HTTP Semantics (RFC 9110)](https://www.rfc-editor.org/rfc/rfc9110) — métodos, códigos de estado y precondiciones; autoridad: IETF.
- [HTTP Caching (RFC 9111)](https://www.rfc-editor.org/rfc/rfc9111) — frescura y revalidación; autoridad: IETF.
- [The JSON Data Interchange Format (RFC 8259)](https://www.rfc-editor.org/rfc/rfc8259) — sintaxis JSON; autoridad: IETF.
- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html) — descripción de interfaces HTTP; autoridad: OpenAPI Initiative.
- [GraphQL Specification](https://spec.graphql.org/) — consulta con selección de campos; autoridad: GraphQL Foundation.
- [JSON Schema 2020-12: Validation](https://json-schema.org/draft/2020-12/json-schema-validation) — validación de datos; autoridad: proyecto JSON Schema.
- [OWASP Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) — validación en el servidor; autoridad: OWASP.
- [OWASP Application Security Verification Standard](https://owasp.org/www-project-application-security-verification-standard/) — requisitos verificables; autoridad: OWASP.
- [Timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) — reintentos con retroceso; autoridad: Amazon Builders' Library.
- [Google SRE Book: Service Level Objectives](https://sre.google/sre-book/service-level-objectives/) — SLO y presupuesto de error; autoridad: Google.
- [Google SRE Book: Handling Overload](https://sre.google/sre-book/handling-overload/) — sobrecarga y degradación; autoridad: Google.
- [Dean y Barroso, «The tail at scale» (CACM, 2013)](https://doi.org/10.1145/2408776.2408794) — latencia de cola en servicios compuestos; autoridad: Communications of the ACM.
- [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) — diseño, pruebas y operación como áreas de conocimiento; autoridad: IEEE Computer Society.

Las fuentes se vinculan también dentro de cada clase. Definen vocabulario y mecanismos; la adecuación de las decisiones de la plataforma de entregas se demuestra con el caso, la evidencia trazable y la revisión de otra persona, no con la autoridad de la fuente.
