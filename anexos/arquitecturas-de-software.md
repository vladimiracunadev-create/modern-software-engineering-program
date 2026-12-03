# Arquitecturas de software: estilos, patrones y decisiones

[↑ Anexos](README.md) · [← Costo, planificación y precio](costo-planificacion-y-precio.md) · [Servicio e incidentes →](servicio-incidentes-y-continuidad.md)

## Propósito y límites

Este anexo enseña a **reconocer, explicar, comparar, combinar y rechazar** arquitecturas de software. Reúne en un
solo lugar los estilos, patrones, topologías y prácticas estructurales que aparecen repartidos por el programa, y
parte de una colección concreta de veintiuna etiquetas que suelen publicarse juntas como «arquitecturas» en un
portafolio profesional.

No existe un censo oficial ni cerrado de arquitecturas de software: cada comunidad nombra variantes y los nombres
cambian. Este catálogo cubre las familias de uso reconocido en la literatura y en la práctica industrial; su
promesa es amplitud razonada, no exhaustividad matemática. La sección [Límites](#límites) explica qué quedó fuera.

## Capacidad que construye

Al terminar podrás convertir una necesidad con atributos de calidad medibles en una arquitectura compuesta, decir
qué decisión pertenece a cada nivel, mostrar la evidencia que la sostiene y declarar bajo qué condiciones habría
que cambiarla.

**Resultados observables:**

1. Distinguir estilo, patrón, táctica, propiedad, práctica y organización del repositorio.
2. Explicar el mecanismo de cada arquitectura sin recurrir a su nombre como justificación.
3. Elegir a partir de escenarios de calidad y no de popularidad.
4. Anticipar el modo de fallo que cada elección introduce.
5. Registrar la decisión en un ADR con alternativas, consecuencias y condición de revisión.
6. Comprobar en código, despliegue y telemetría que la arquitectura declarada es la que existe.

**Prerrequisitos:** saber leer un diagrama de componentes, entender una petición y una respuesta por red, distinguir
proceso de máquina y conocer qué es una transacción. Nada más; cada término adicional se define al usarse.

## Glosario contextual

- **Componente:** unidad con una responsabilidad y una interfaz; puede ser un módulo, un proceso o un servicio.
- **Conector:** el medio por el que dos componentes interactúan: llamada local, HTTP, cola, archivo o tabla.
- **Atributo de calidad:** propiedad medible del sistema, como latencia, disponibilidad o modificabilidad.
- **Acoplamiento:** cuánto obliga un cambio en una parte a cambiar, desplegar o esperar a otra.
- **Cohesión:** cuánto pertenecen juntas las cosas que una parte contiene.
- **Consistencia:** qué garantías tiene quien lee respecto de lo que otros ya escribieron.
- **Idempotente:** operación que repetida con la misma intención produce el mismo efecto que una sola vez.
- **Contrapresión:** mecanismo por el que un consumidor lento frena o rechaza al productor rápido.
- **Dominio:** el área de negocio cuyas reglas el software representa.

## Escenario conductor

**Taller Sur** repara maquinaria agrícola en zonas con conectividad intermitente. Sus técnicos registran órdenes
de trabajo en terreno desde un teléfono; la oficina factura, descuenta repuestos del inventario y cobra. Hoy usan
planillas y mensajes. Piden un sistema que:

- permita registrar una orden completa **sin conexión**;
- nunca cobre ni descuente un repuesto dos veces aunque el teléfono reintente;
- envíe la factura electrónica a un proveedor externo que a veces cae durante horas;
- deje a una persona aprobar descuentos mayores que un umbral;
- pueda mantenerlo un equipo de tres personas.

Antes de seguir, anota qué arquitectura elegirías y qué métrica te haría cambiar de opinión. Al final del anexo la
práctica guiada reconstruye la decisión.

## Mapa conceptual

![Pirámide de cinco niveles de decisión arquitectónica donde el estilo del sistema condiciona la organización interna, esta la comunicación, esta los datos y todos se apoyan en prácticas de entrega](figures/anexo-arq-niveles.svg)

**Cómo leer la figura.** Cada nivel responde una pregunta distinta y admite su propia elección. «Monolito modular»,
«hexagonal», «orientado a eventos», «outbox» e «IaC» no compiten entre sí: pueden convivir en el mismo producto.
Lee de arriba hacia abajo para diseñar y de abajo hacia arriba para comprobar que la promesa es operable.

**Dónde deja de valer.** Los niveles no son estancos. Una decisión de datos, como separar bases por servicio, puede
forzar la topología completa; en ese caso se decide primero lo más difícil de revertir.

## Mecanismo: qué es exactamente una arquitectura

La arquitectura de un sistema es el conjunto de **estructuras necesarias para razonar sobre él**: componentes,
conectores, relaciones y las propiedades que se derivan de ellos. No es el diagrama ni la lista de tecnologías. Dos
sistemas pueden usar las mismas herramientas y tener arquitecturas opuestas, y la misma arquitectura puede
implementarse con herramientas diferentes.

Conviene separar seis clases de cosas que el lenguaje cotidiano llama «arquitectura»:

- **Estilo arquitectónico:** forma global del sistema y sus restricciones; por ejemplo microservicios o tuberías.
- **Patrón:** solución recurrente a un problema local dentro de un estilo; por ejemplo outbox o circuit breaker.
- **Táctica:** decisión puntual que mejora un atributo de calidad; por ejemplo un tiempo límite.
- **Propiedad:** característica que el diseño garantiza; por ejemplo idempotencia o funcionamiento sin conexión.
- **Práctica:** forma de trabajar que condiciona la arquitectura; por ejemplo ADR o infraestructura como código.
- **Organización:** dónde vive el código; por ejemplo monorepo. No determina cómo se ejecuta.

La distinción no es pedantería. Decir «tenemos arquitectura monorepo» no responde cómo se despliega, qué falla
junto ni quién es dueño de los datos.

El **mecanismo de decisión** es siempre el mismo:

1. Se identifica quién necesita qué (el *driver* de negocio).
2. Se escribe un **escenario de calidad** con estímulo, entorno, respuesta y medida: «con el proveedor de
   facturación caído seis horas, el técnico cierra órdenes en menos de dos segundos y ninguna factura se pierde».
3. Se proponen estructuras que respondan, junto con lo que cada una empeora.
4. Se construye la prueba más barata que pueda refutar la elegida.
5. Se registra la decisión y la señal que obligaría a revisarla.

![Ciclo de decisión que va del driver de negocio al escenario medible, las alternativas, el experimento y el registro, y regresa desde la telemetría de producción](figures/anexo-arq-decision.svg)

**Cómo leer la figura.** El retorno desde la operación es parte del diseño: una arquitectura es una hipótesis sobre
carga, equipo y fallos, y la telemetría puede desmentirla. Sin escenario medible no hay experimento posible y la
discusión se convierte en preferencia.

**Dónde deja de valer.** En un prototipo desechable el ciclo completo cuesta más que equivocarse. Declara el
carácter desechable y una fecha; sin ellos, el prototipo se vuelve producción con las decisiones sin tomar.

## Las veintiuna del Stack, una por una

Cada ficha sigue el mismo orden: qué es, qué problema la activa, cómo funciona, qué cuesta, cuándo sí y cuándo no,
ejemplo y contraejemplo, error frecuente y evidencia que permite afirmar que existe. La primera línea dice qué clase
de cosa es, porque solo una parte de estas etiquetas son estilos arquitectónicos en sentido estricto.

### 1. Local-first

*Clase: estilo de distribución de datos y propiedad.*

**Qué es.** La copia principal de los datos del usuario vive en su dispositivo; la red y el servidor son
acompañantes que sincronizan, respaldan o conectan, no la condición para trabajar.

**Problema que la activa.** Conectividad poco fiable, datos sensibles que no deben salir del equipo, latencia que
arruina la interacción, o el requisito de que el producto siga sirviendo aunque el proveedor desaparezca.

**Cómo funciona.** La aplicación lee y escribe en un almacén local (archivo, SQLite, IndexedDB) y responde sin
esperar red. Si hay colaboración, cada réplica registra sus cambios y los intercambia; los conflictos se resuelven
con reglas de dominio o con estructuras diseñadas para converger, como los CRDT (tipos de datos replicados sin
conflictos).

**Qué cuesta.** Hay que resolver respaldo, migraciones sobre datos que no controlas, cifrado en el dispositivo,
borrado remoto y soporte sin poder inspeccionar el estado. La sincronización multiusuario es un problema distribuido
completo.

**Cuándo sí y cuándo no.** Sí en herramientas personales, trabajo de campo, análisis privado. No cuando la verdad
debe ser única e inmediata, como saldo disponible o la última butaca de un vuelo.

**Ejemplo y contraejemplo.** Un editor de notas que guarda en disco y sincroniza cuando puede es local-first. Una
aplicación web que guarda en caché la última pantalla pero no permite escribir sin servidor no lo es.

**Error frecuente.** Se pierden datos al cambiar de teléfono → se confundió «local» con «no necesita respaldo» →
exportación, copia cifrada y restauración probada desde el primer release.

**Evidencia y aplicación.** Prueba con la red deshabilitada desde el primer arranque, prueba de restauración en un
equipo limpio e inventario de lo que sale del dispositivo. En Taller Sur define dónde nace la orden de trabajo.

### 2. Offline-first y PWA

*Clase: propiedad de experiencia (offline-first) y tecnología de entrega web (PWA).*

**Qué es.** *Offline-first* diseña el flujo suponiendo que no hay red y trata la conexión como mejora. Una PWA es
una aplicación web instalable que usa un manifiesto y un *service worker* (programa que intercepta peticiones en
segundo plano) para ofrecer ese comportamiento. No son sinónimos: una PWA puede no funcionar sin red.

**Problema que la activa.** Usuarios en movimiento, zonas sin señal, o necesidad de distribuir sin tienda de
aplicaciones.

**Cómo funciona.** El *service worker* sirve la interfaz desde una caché versionada. Las escrituras se anotan en una
cola local con un identificador único y se reenvían al recuperar conexión. El servidor las acepta de forma
idempotente.

**Qué cuesta.** Invalidar cachés es difícil: un usuario puede ejecutar semanas una versión vieja. El navegador puede
desalojar almacenamiento y las capacidades de segundo plano varían entre plataformas.

**Cuándo sí y cuándo no.** Sí para captura de datos y consulta de catálogos. No si cada acción requiere validación
actual del servidor y aceptar a ciegas causaría daño.

**Ejemplo y contraejemplo.** Registrar una inspección y verla «pendiente de enviar» es correcto. Mostrar
«guardado» cuando solo está en memoria es un falso offline.

**Error frecuente.** Aparecen órdenes duplicadas → la cola reenvía sin clave estable → generar el identificador al
crear la intención, no en cada envío.

**Evidencia y aplicación.** Prueba automatizada que corta la red, escribe, recarga y reconecta; indicador visible de
estado de sincronización; estrategia de actualización del *service worker*.

### 3. Event-driven (orientada a eventos, con n8n como orquestador visual)

*Clase: estilo de comunicación.*

**Qué es.** Los componentes reaccionan a **eventos**, hechos ya ocurridos como `OrdenCerrada`. El productor no
conoce a los consumidores. n8n es una herramienta de automatización de flujos que se dispara por eventos; usarla no
convierte por sí solo un sistema en orientado a eventos.

**Problema que la activa.** Varios efectos independientes ante un mismo hecho, integraciones lentas o inestables y
necesidad de añadir consumidores sin modificar el productor.

**Cómo funciona.** El productor publica en un intermediario (cola o registro de eventos). Cada consumidor procesa a
su ritmo y confirma. La entrega habitual es *al menos una vez*, de modo que los duplicados son normales. El orden
solo suele garantizarse dentro de una partición o cola.

**Qué cuesta.** Consistencia eventual, flujo difícil de seguir sin trazas, versionado de esquemas de eventos y
operación del intermediario.

**Cuándo sí y cuándo no.** Sí para notificar, proyectar y desacoplar picos. No cuando quien llama necesita la
respuesta para continuar: eso es una consulta, no un evento.

**Ejemplo y contraejemplo.** `OrdenCerrada` dispara factura e inventario por separado. Publicar
`CalcularPrecio` y quedarse esperando la respuesta es una llamada remota disfrazada.

**Error frecuente.** Un flujo visual crece hasta contener las reglas del negocio sin pruebas → la herramienta de
automatización se usó como núcleo → dejar las reglas en código versionado y el flujo como integración.

**Evidencia y aplicación.** Catálogo de eventos con esquema y dueño, métrica de retraso del consumidor, trazas con
identificador de correlación y prueba de reentrega.

### 4. Idempotency (idempotencia)

*Clase: propiedad de las operaciones.*

**Qué es.** Repetir una operación con la misma intención produce un solo efecto observable.

**Problema que la activa.** Toda red puede perder la respuesta: quien llama no sabe si el cobro se hizo y reintenta.

**Cómo funciona.** El cliente genera una **clave de idempotencia** por intención. El servidor guarda, en la misma
transacción que el efecto, la clave, una huella del cuerpo y el resultado. Una repetición devuelve el resultado
guardado; la misma clave con otro cuerpo se rechaza. Operaciones como «fijar estado en pagado» son naturalmente
idempotentes; «sumar 10» no.

**Qué cuesta.** Almacenamiento, política de caducidad, manejo de peticiones concurrentes con la misma clave y
coordinación con sistemas externos que quizá no la admitan.

**Cuándo sí y cuándo no.** Imprescindible en pagos, pedidos, consumo de mensajes y trabajos reintentables. Es
innecesaria en lecturas sin efecto.

**Ejemplo y contraejemplo.** Una restricción única sobre `(cliente, clave)` protege bajo concurrencia. «Consultar
si existe y luego insertar» sin restricción deja una carrera.

**Error frecuente.** Cobro doble en un reintento → la clave se regeneró por intento → generarla una vez y
persistirla antes de llamar.

**Evidencia y aplicación.** Prueba concurrente con N peticiones idénticas y una sola fila resultante; prueba de
caída entre el efecto y la respuesta.

### 5. Circuit breaker (cortacircuitos)

*Clase: patrón de resiliencia.*

**Qué es.** Un intermediario deja de llamar a una dependencia que está fallando y responde de inmediato.

**Problema que la activa.** Una dependencia lenta retiene hilos y conexiones hasta tumbar a quien la llama.

**Cómo funciona.** Tiene tres estados. *Cerrado*: deja pasar y mide fallos. *Abierto*: al superar un umbral rechaza
sin llamar durante un tiempo. *Semiabierto*: permite pocas pruebas; si tienen éxito cierra y si fallan vuelve a
abrir.

**Qué cuesta.** Umbrales que hay que calibrar, una respuesta alternativa que diseñar y el riesgo de cortar tráfico
sano si se agrupan destinos con salud distinta.

**Cuándo sí y cuándo no.** Sí en llamadas remotas con tiempo límite. No sustituye al tiempo límite ni sirve para
errores de negocio, como una tarjeta rechazada.

**Ejemplo y contraejemplo.** Ante la caída del facturador se encola y se muestra «factura pendiente». Abrir el
circuito porque llegan datos inválidos castiga a todos por el error de uno.

**Error frecuente.** El sistema nunca se recupera → las pruebas en semiabierto usan el mismo tráfico masivo →
limitar sondas y añadir variación aleatoria.

**Evidencia y aplicación.** Métrica de estado y transiciones, inyección de latencia y de errores, y definición
escrita de la respuesta degradada.

### 6. Dead-letter queue (cola de mensajes fallidos)

*Clase: patrón de mensajería.*

**Qué es.** Destino aparte para los mensajes que no pudieron procesarse tras los intentos permitidos.

**Problema que la activa.** Un mensaje «venenoso» se reintenta sin fin y bloquea a los demás.

**Cómo funciona.** Se cuentan intentos, se espera cada vez más entre ellos y al agotar el límite el mensaje se mueve
con su causa, hora y contexto. Una persona o proceso lo corrige, lo descarta o lo **reinyecta**.

**Qué cuesta.** Hay que vigilarla, definir retención, proteger los datos que contiene y probar la reinyección, que
puede alterar el orden o repetir efectos.

**Cuándo sí y cuándo no.** Sí en cualquier consumo asíncrono importante. No es un archivo de olvido: sin alerta ni
dueño equivale a perder datos lentamente.

**Ejemplo y contraejemplo.** Factura con un RUT inválido queda apartada con motivo legible. Enviar allí fallos
transitorios al primer intento llena la cola de ruido.

**Error frecuente.** Meses de mensajes sin revisar → nadie es dueño → alerta por antigüedad del más viejo y
procedimiento de reproceso.

**Evidencia y aplicación.** Prueba con mensaje corrupto, alerta configurada y ensayo de reinyección idempotente.

### 7. Outbox (bandeja de salida transaccional)

*Clase: patrón de integración de datos.*

**Qué es.** El cambio de negocio y la intención de publicarlo se guardan juntos en la misma transacción de la base.

**Problema que la activa.** La **doble escritura**: guardar en la base y publicar en un intermediario son dos
sistemas; una caída entre ambos deja uno sin el otro.

**Cómo funciona.** Se inserta el pedido y una fila en la tabla `outbox`. Un publicador lee filas pendientes, o el
registro de cambios de la base (*change data capture*), publica y marca. Como puede repetir, el consumidor debe ser
idempotente.

**Qué cuesta.** Tabla que limpiar, retraso adicional, orden por clave que preservar y un proceso más que vigilar.

**Cuándo sí y cuándo no.** Sí cuando perder un evento rompe el negocio. Innecesario si el consumidor lee la misma
base o si el evento es una métrica desechable.

**Ejemplo y contraejemplo.** Orden y `OrdenCerrada` confirman o fallan juntas. Publicar dentro de la transacción,
antes del *commit*, puede anunciar algo que nunca ocurrió.

**Error frecuente.** La tabla crece y degrada la base → no hay purga ni índice sobre pendientes → particionar o
borrar publicados y medir la antigüedad.

**Evidencia y aplicación.** Prueba que mata el proceso en cada frontera y verifica que no hay pérdida; métrica del
pendiente más antiguo.

### 8. Backpressure (contrapresión)

*Clase: táctica de estabilidad en flujos.*

**Qué es.** La capacidad del consumidor limita explícitamente el ritmo del productor.

**Problema que la activa.** Si llegan más tareas de las que se procesan, las colas crecen, la latencia se dispara y
la memoria se agota.

**Cómo funciona.** Colas **acotadas**, créditos o demanda pedida por el consumidor, ventanas del protocolo, límites
de concurrencia y rechazo con indicación de cuándo reintentar. Cuando no se puede frenar al origen se descarta con
criterio (*load shedding*).

**Qué cuesta.** Hay que decidir qué se rechaza y comunicarlo; el cliente debe reaccionar sin crear una tormenta de
reintentos.

**Cuándo sí y cuándo no.** Siempre que productor y consumidor tengan ritmos independientes. Un búfer más grande no
es contrapresión: solo retrasa el fallo.

**Ejemplo y contraejemplo.** Responder 429 con `Retry-After` al llenarse la cola. Una cola ilimitada «para no perder
nada» acumula trabajo que ya nadie espera.

**Error frecuente.** Latencia de minutos sin errores → la cola absorbe la saturación → acotar y alertar sobre la edad
del trabajo, no solo su cantidad.

**Evidencia y aplicación.** Prueba de carga por encima de la capacidad que muestre degradación estable.

### 9. State machines (máquinas de estados)

*Clase: modelo de comportamiento.*

**Qué es.** El ciclo de vida se declara como estados, eventos, transiciones permitidas y efectos.

**Problema que la activa.** Banderas combinadas como `pagado`, `anulado` y `enviado` permiten combinaciones
imposibles.

**Cómo funciona.** Desde un estado, un evento válido —y una condición opcional— lleva a otro. Lo no declarado se
rechaza. La transición se persiste con comprobación del estado anterior para evitar carreras.

**Qué cuesta.** Diseñar excepciones, migrar instancias en curso al cambiar el modelo y contener la explosión de
estados, que se aborda con estados jerárquicos o paralelos.

**Cuándo sí y cuándo no.** Sí en pedidos, pagos, aprobaciones, dispositivos y sesiones. Un registro sin ciclo de
vida no la necesita.

**Ejemplo y contraejemplo.** `borrador → cerrada → facturada → pagada`, con anulación explícita. Actualizar un campo
`estado` desde cualquier lugar no es una máquina de estados.

**Error frecuente.** Órdenes atascadas → no se modeló el tiempo → añadir plazos y transiciones de expiración.

**Evidencia y aplicación.** Tabla de transiciones ejecutable, pruebas de transiciones prohibidas e historial.

### 10. Agent graphs (grafos de agentes)

*Clase: estilo de orquestación de sistemas con modelos de lenguaje.*

**Qué es.** El trabajo se organiza como un grafo cuyos nodos son llamadas a modelos, herramientas o reglas, y cuyas
aristas deciden el siguiente paso según un estado compartido.

**Problema que la activa.** Tareas con varios pasos, herramientas y bifurcaciones donde una sola instrucción no es
controlable.

**Cómo funciona.** Cada nodo lee el estado, actúa y devuelve cambios. Las aristas condicionales permiten ciclos, que
deben tener tope. Se guardan puntos de control para reanudar o esperar aprobación.

**Qué cuesta.** No determinismo, costo y latencia acumulados, evaluación difícil e inyección de instrucciones a
través de contenido leído por herramientas.

**Cuándo sí y cuándo no.** Sí cuando el camino depende de lo que se va descubriendo. Si los pasos son fijos, un flujo
determinista es más barato y fiable.

**Ejemplo y contraejemplo.** Clasificar una consulta, buscar, redactar y exigir aprobación antes de enviar. Cinco
agentes conversando para sumar una factura es complejidad sin beneficio.

**Error frecuente.** Bucle que consume presupuesto → no hay condición de término → límite de pasos, tiempo y gasto.

**Evidencia y aplicación.** Trazas por nodo, conjunto de evaluación, permisos mínimos por herramienta y registro de
decisiones.

### 11. Human-in-the-loop (persona en el circuito)

*Clase: patrón sociotécnico de control.*

**Qué es.** Una persona con información y autoridad debe aprobar, corregir o detener una acción antes de su efecto.

**Problema que la activa.** Acciones irreversibles, de alto impacto, ambiguas o reguladas.

**Cómo funciona.** El flujo se detiene en un estado persistente, presenta evidencia y alternativas, registra quién
decidió y por qué, y continúa o compensa. Se distingue de *human-on-the-loop*, donde la persona supervisa y puede
intervenir pero no autoriza cada caso.

**Qué cuesta.** Latencia, carga operativa, fatiga de aprobación y necesidad de suplentes.

**Cuándo sí y cuándo no.** Sí si la persona puede detectar el error. Aprobar cientos de casos idénticos sin
contexto no es control, es una firma automática lenta.

**Ejemplo y contraejemplo.** Descuento sobre el umbral muestra historial y margen antes de aprobar. Un botón
«aceptar» sin saber qué cambia no cumple el patrón.

**Error frecuente.** Se aprueba todo → demasiadas solicitudes de bajo riesgo → automatizar lo seguro, muestrear y
medir la tasa de rechazo.

**Evidencia y aplicación.** Registro de auditoría, tiempo de decisión, tasa de corrección y ruta de escalamiento.

### 12. Plugin architecture (microkernel o de complementos)

*Clase: estilo estructural.*

**Qué es.** Un núcleo pequeño ofrece puntos de extensión y los complementos aportan capacidades sin modificarlo.

**Problema que la activa.** Variantes por cliente, integraciones de terceros o un ecosistema que crece más rápido que
el equipo del núcleo.

**Cómo funciona.** El núcleo publica un contrato, descubre complementos, comprueba compatibilidad de versión, los
carga con permisos y gestiona su ciclo de vida.

**Qué cuesta.** El contrato de extensión es una API pública difícil de cambiar; un complemento defectuoso o malicioso
puede comprometer todo si comparte proceso.

**Cuándo sí y cuándo no.** Sí cuando hay extensiones reales y distintas. Crear un sistema de complementos para una
sola implementación es especulación.

**Ejemplo y contraejemplo.** Un editor con extensiones aisladas y manifiesto de permisos. Un `if cliente == "X"`
disperso es lo contrario.

**Error frecuente.** Actualizar el núcleo rompe complementos → no hay rango de compatibilidad → versionar el contrato
y probarlo con complementos de referencia.

**Evidencia y aplicación.** Contrato documentado, pruebas de contrato, aislamiento y política de firma.

### 13. Domain-first (el dominio primero)

*Clase: criterio de organización del diseño, emparentado con Domain-Driven Design.*

**Qué es.** El código se estructura alrededor de capacidades y lenguaje del negocio, no de capas técnicas o del
framework.

**Problema que la activa.** Las reglas se dispersan entre controladores, consultas y pantallas.

**Cómo funciona.** Se acuerda un lenguaje compartido, se delimitan **contextos** donde cada término tiene un
significado, se concentran las reglas en modelos del dominio y la infraestructura se conecta desde fuera.

**Qué cuesta.** Exige conversar con quienes conocen el negocio y traducir entre contextos.

**Cuándo sí y cuándo no.** Sí en reglas ricas y cambiantes. Un CRUD simple no gana nada con capas ceremoniales.

**Ejemplo y contraejemplo.** Carpetas `ordenes/`, `inventario/`, `cobranza/`. Carpetas `controllers/`, `models/`,
`services/` obligan a tocar todas por cada cambio.

**Error frecuente.** Un `Cliente` gigante que sirve a todos → se mezclaron contextos → un modelo por contexto y
traducción explícita.

**Evidencia y aplicación.** Reglas probables sin base ni red, glosario del dominio y dependencias verificadas.

### 14. Monorepo

*Clase: organización del código fuente.*

**Qué es.** Varios proyectos viven en un mismo repositorio con historia compartida. No dice si se despliegan juntos.

**Problema que la activa.** Cambios que cruzan bibliotecas y consumidores, versiones internas desalineadas y
herramientas duplicadas.

**Cómo funciona.** Espacios de trabajo, grafo de dependencias, construcción solo de lo afectado, caché y dueños por
carpeta.

**Qué cuesta.** Sin herramientas, la integración continua se vuelve lenta; los permisos finos y el tamaño requieren
atención.

**Cuándo sí y cuándo no.** Sí con equipos que comparten código y cambian juntos. No si hay fronteras legales o de
acceso estrictas entre proyectos.

**Ejemplo y contraejemplo.** Un cambio atómico de contrato y sus clientes. Un monorepo no es un monolito, y copiar
repositorios en carpetas sin grafo no aporta sus ventajas.

**Error frecuente.** Todo se construye siempre → no se calcula lo afectado → declarar dependencias y cachear.

**Evidencia y aplicación.** Tiempo de integración, reglas de propiedad y prohibición de ciclos.

### 15. Micro-apps

*Clase: estilo de composición de producto.*

**Qué es.** Un conjunto de aplicaciones pequeñas, cada una con un propósito acotado, a menudo bajo un lanzador o
identidad común. El término no está estandarizado: en la web se llama también a veces así a los microfrontends.

**Problema que la activa.** Funciones independientes que no justifican una aplicación grande.

**Cómo funciona.** Cada una se construye y publica por separado; comparten convenciones, autenticación o datos solo
cuando se necesita.

**Qué cuesta.** Duplicación, experiencia inconsistente, muchas dependencias que actualizar.

**Cuándo sí y cuándo no.** Sí para utilidades autónomas. No cuando el usuario debe saltar entre ellas para completar
una sola tarea.

**Ejemplo y contraejemplo.** Un conversor, un lector y un generador independientes. Diez apps que escriben la misma
tabla sin contrato forman un monolito frágil distribuido.

**Error frecuente.** Un parche de seguridad se aplica a medias → no hay inventario → plantilla común y
automatización.

**Evidencia y aplicación.** Inventario con dueño, versión y dependencias de cada app.

### 16. Embedded database (base de datos embebida)

*Clase: decisión de datos y despliegue.*

**Qué es.** El motor de base de datos es una biblioteca dentro del proceso de la aplicación, sin servidor aparte.

**Problema que la activa.** Aplicaciones de escritorio, móviles, dispositivos y servicios de un solo nodo que
necesitan transacciones sin administrar un servidor.

**Cómo funciona.** El proceso lee y escribe archivos; transacciones y registro anticipado (*write-ahead log*) dan
atomicidad y recuperación. SQLite, DuckDB y RocksDB son ejemplos con objetivos distintos.

**Qué cuesta.** Concurrencia de escritura limitada, alta disponibilidad no incluida, respaldo a cargo de la
aplicación y migraciones en equipos ajenos.

**Cuándo sí y cuándo no.** Sí para datos cercanos a un proceso. No para muchas máquinas escribiendo, ni sobre
sistemas de archivos de red sin garantías.

**Ejemplo y contraejemplo.** El teléfono guarda órdenes en SQLite. Compartir ese archivo por una carpeta de red entre
cinco oficinas invita a la corrupción.

**Error frecuente.** Copia de respaldo corrupta → se copió el archivo en plena escritura → usar la interfaz de
respaldo del motor y verificar la restauración.

**Evidencia y aplicación.** Pruebas de corte de energía o proceso, migración desde versiones antiguas y
restauración.

### 17. Read-only by default (solo lectura por defecto)

*Clase: principio de seguridad, aplicación del mínimo privilegio.*

**Qué es.** Una herramienta observa y propone; modificar requiere habilitación explícita, acotada y registrada.

**Problema que la activa.** Automatizaciones, agentes y consolas de administración que pueden dañar con un error.

**Cómo funciona.** Credenciales sin escritura, modo de simulación (*dry run*), confirmación que muestra el alcance y
elevación temporal.

**Qué cuesta.** Fricción y una segunda ruta de permisos que mantener.

**Cuándo sí y cuándo no.** Sí en diagnóstico, inventario y auditoría. No tiene sentido literal en una aplicación
cuya función es registrar datos; allí se aplica el mínimo privilegio por operación.

**Ejemplo y contraejemplo.** Rol de base sin permisos de escritura. Ocultar el botón «borrar» mientras la credencial
puede borrar no es solo lectura.

**Error frecuente.** «Simulación» que modifica → la rama de simulación no cubre un efecto → centralizar los efectos
en un adaptador que pueda sustituirse.

**Evidencia y aplicación.** Prueba negativa: con la credencial por defecto la escritura es rechazada por el sistema,
no por la interfaz.

### 18. Double-entry ledger (libro de partida doble)

*Clase: patrón de modelado de datos contables.*

**Qué es.** Cada movimiento se registra como asientos cuyas cargas y abonos suman cero; el saldo se deriva.

**Problema que la activa.** Sobrescribir un saldo borra la historia e impide explicar diferencias.

**Cómo funciona.** Asientos inmutables agrupados en una transacción balanceada, cuentas por moneda, correcciones
mediante asientos inversos, claves de idempotencia y saldos materializados que se pueden reconstruir.

**Qué cuesta.** Modelado contable, volumen creciente, control de concurrencia en cuentas muy activas y
conciliación con terceros.

**Cuándo sí y cuándo no.** Sí en dinero, puntos canjeables o existencias valorizadas. No para un contador de
visitas.

**Ejemplo y contraejemplo.** Un pago abona ingresos y carga caja. `saldo = saldo - 10` sin asiento no es un libro.

**Error frecuente.** Diferencias de centavos → se usó coma flotante o se mezclaron monedas → enteros en unidad menor
y balance por moneda.

**Evidencia y aplicación.** Invariante verificada continuamente (suma cero), conciliación y pruebas de reversión.

### 19. ADRs (registros de decisiones de arquitectura)

*Clase: práctica de documentación y gobierno. No es una arquitectura.*

**Qué es.** Un documento corto por decisión significativa: contexto, decisión, alternativas, consecuencias y estado.

**Problema que la activa.** Meses después nadie sabe por qué se eligió algo, y se revierte sin conocer la
restricción.

**Cómo funciona.** Se numeran, se versionan junto al código y no se reescribe la historia: una decisión nueva
reemplaza a la anterior y lo declara.

**Qué cuesta.** Disciplina y criterio para decidir qué merece registro.

**Cuándo sí y cuándo no.** Sí en decisiones costosas de revertir. No para cada elección de nombres.

**Ejemplo y contraejemplo.** «Usamos outbox porque no podemos perder facturas; aceptamos segundos de retraso».
Un acta que solo dice «se acordó usar Kafka» no permite revisar nada.

**Error frecuente.** ADR contradichos por el código → no hay vínculo ni revisión → enlazar desde el código y añadir
verificaciones automáticas.

**Evidencia y aplicación.** Historial de decisiones con estados y condición de revisión.

### 20. IaC y CI/CD (infraestructura como código, integración y entrega continuas)

*Clase: prácticas de entrega que condicionan la arquitectura.*

**Qué es.** La infraestructura se declara en archivos versionados; cada cambio se integra, prueba y entrega mediante
un recorrido automatizado.

**Problema que la activa.** Entornos irreproducibles y despliegues manuales que dependen de una persona.

**Cómo funciona.** Una herramienta compara el estado deseado con el real y aplica diferencias. La integración
construye una vez un artefacto inmutable que se promueve entre entornos con gates y reversión.

**Qué cuesta.** Estado de infraestructura que proteger, secretos, desviaciones manuales y mantenimiento de la propia
canalización, que es un objetivo de ataque.

**Cuándo sí y cuándo no.** Sí en casi todo sistema con más de un despliegue. Un guion que crea recursos sin poder
repetirse no es IaC.

**Ejemplo y contraejemplo.** Un plan revisado antes de aplicar. Cambiar la consola «solo esta vez» crea deriva.

**Error frecuente.** Producción difiere de pruebas → se reconstruye por entorno → promover el mismo artefacto y
externalizar configuración.

**Evidencia y aplicación.** Recreación de un entorno desde cero, detección de deriva y procedencia del artefacto.

### 21. Docker-first

*Clase: práctica de empaquetado y desarrollo basada en contenedores.*

**Qué es.** El contenedor es la unidad principal para desarrollar, probar y distribuir.

**Problema que la activa.** Diferencias de dependencias entre máquinas.

**Cómo funciona.** Un archivo de construcción produce una imagen por capas identificada por su resumen
criptográfico (*digest*); el entorno de ejecución crea procesos aislados que comparten el núcleo del anfitrión.

**Qué cuesta.** Vulnerabilidades heredadas de la imagen base, volúmenes y redes que comprender, rendimiento de
archivos en algunos sistemas y una falsa sensación de aislamiento.

**Cuándo sí y cuándo no.** Sí en servicios de servidor. Menos útil en aplicaciones móviles o de escritorio nativas.
Un contenedor no es una máquina virtual ni, por sí solo, una frontera de seguridad fuerte.

**Ejemplo y contraejemplo.** Imagen multietapa, sin privilegios y fijada por *digest*. Desplegar `latest` impide
saber qué corre.

**Error frecuente.** Datos perdidos al recrear → se guardaban dentro del contenedor → volumen o servicio externo con
respaldo.

**Evidencia y aplicación.** Construcción desde cero, escaneo, SBOM (inventario de componentes) y *digest* desplegado.

### Qué enseña esta lista

De las veintiuna, pocas son estilos de sistema (local-first, orientado a eventos, microkernel, grafos de agentes,
micro-apps). Otras son patrones (circuit breaker, outbox, cola de fallidos), propiedades (idempotencia),
principios (solo lectura), modelos (estados, libro contable), organización (monorepo) o prácticas (ADR, IaC,
Docker). Un portafolio gana precisión si las agrupa así; un diseño gana claridad si sabe que se **combinan**.

![Composición de arquitecturas en Taller Sur donde el teléfono local-first envía órdenes idempotentes a un monolito modular que publica por outbox hacia facturación protegida por circuito y cola de fallidos](figures/anexo-arq-composicion.svg)

**Cómo leer la figura.** Sigue la orden de izquierda a derecha: cada patrón aparece en el punto exacto donde existe
el fallo que resuelve. La clave de idempotencia nace en el teléfono, el outbox cierra la doble escritura y el
circuito protege la única dependencia externa inestable.

**Dónde deja de valer.** Es una composición para tres personas y una sola empresa. Con muchos equipos, carga alta o
exigencias de aislamiento por cliente habría que reconsiderar el monolito y la base única.

## Catálogo ampliado: las arquitecturas que faltaban

A partir de aquí las fichas son más compactas, pero conservan la misma lógica: **qué es y cómo funciona**,
**úsala cuando**, **precio y límite**, **ejemplo y error** y **evidencia**. Están ordenadas por la pregunta de
diseño que responden.

![Mapa de familias arquitectónicas agrupadas en seis preguntas de diseño sobre despliegue, organización interna, comunicación, datos, cómputo y resiliencia](figures/anexo-arq-familias.svg)

**Cómo leer la figura.** Elige primero la pregunta que realmente tienes abierta y solo después una familia. Un
sistema toma una respuesta, o varias, de cada bloque.

**Dónde deja de valer.** Algunas entradas responden dos preguntas a la vez; la agrupación es una ayuda de estudio,
no una taxonomía normativa.

### A. Topología y despliegue: ¿cuántas piezas se ejecutan y publican?

#### Monolito
**Qué es y cómo funciona.** Una sola unidad de despliegue; las partes se llaman en memoria y suelen compartir base.
**Úsala cuando** el equipo es pequeño y el dominio aún se descubre. **Precio y límite.** Todo se publica y escala
junto; un defecto grave puede detener el conjunto. **Ejemplo y error.** Una aplicación de gestión en un proceso; el
error es confundir monolito con desorden. **Evidencia.** Tiempo de despliegue, reversión probada y dependencias.

#### Monolito modular
**Qué es y cómo funciona.** Un despliegue con módulos de fronteras verificadas, interfaces internas y datos con
dueño. **Úsala cuando** quieres separar responsabilidades sin pagar la red. **Precio y límite.** La disciplina debe
automatizarse o las fronteras se erosionan. **Ejemplo y error.** `cobranza` no lee tablas de `inventario`; el error
es crear carpetas sin prohibir imports. **Evidencia.** Pruebas de arquitectura que fallan ante dependencias vetadas.

#### Microservicios
**Qué es y cómo funciona.** Servicios desplegables por separado, alineados con capacidades, cada uno dueño de sus
datos y comunicados por red. **Úsala cuando** varios equipos necesitan cambiar y escalar con independencia.
**Precio y límite.** Fallos parciales, consistencia distribuida, observabilidad y plataforma. **Ejemplo y error.**
Catálogo y pagos con ciclos propios; compartir una base produce un **monolito distribuido**. **Evidencia.**
Despliegues independientes medidos, contratos y trazas.

#### Arquitectura orientada a servicios (SOA)
**Qué es y cómo funciona.** Capacidades empresariales expuestas como servicios reutilizables, a menudo con
intermediario, contratos formales y gobierno central. **Úsala cuando** hay que integrar sistemas corporativos
heterogéneos. **Precio y límite.** El bus puede concentrar lógica y volverse cuello de botella. **Ejemplo y
error.** Servicio de identidad común a varias áreas; poner reglas de negocio en el bus. **Evidencia.** Registro de
servicios, contratos y dueños.

#### Basada en servicios (service-based)
**Qué es y cómo funciona.** Pocos servicios de dominio gruesos, normalmente con base compartida y gobierno de
esquema. **Úsala cuando** un monolito necesita despliegues separados sin fragmentar datos. **Precio y límite.** La
base común acopla. **Ejemplo y error.** Cuatro servicios y una base particionada por esquema; permitir escrituras
cruzadas. **Evidencia.** Propiedad de tablas verificada.

#### Cliente-servidor
**Qué es y cómo funciona.** Clientes inician peticiones a un servidor que custodia recursos. **Úsala cuando** hace
falta control central. **Precio y límite.** El servidor es punto de saturación y fallo. **Ejemplo y error.** Correo
o base de datos; confiar en validaciones hechas solo en el cliente. **Evidencia.** Contrato y controles en
servidor.

#### Tres niveles y N niveles
**Qué es y cómo funciona.** Presentación, lógica y datos separados físicamente (*tiers*), distintos de las capas
lógicas. **Úsala cuando** cada nivel requiere escalado o seguridad propios. **Precio y límite.** Más saltos de red.
**Ejemplo y error.** Web, aplicación y base en redes separadas; añadir niveles que solo reenvían. **Evidencia.**
Diagrama de despliegue y reglas de red.

#### Peer-to-peer
**Qué es y cómo funciona.** Los nodos son a la vez clientes y servidores y se descubren entre sí. **Úsala cuando**
se busca distribuir carga o evitar un centro. **Precio y límite.** Rotación de nodos, confianza y NAT. **Ejemplo y
error.** Intercambio de archivos; suponer nodos honestos. **Evidencia.** Pruebas de partición y modelo de abuso.

#### Serverless y FaaS
**Qué es y cómo funciona.** El proveedor administra servidores; funciones o servicios escalan por demanda y se
cobran por uso. **Úsala cuando** la carga es irregular y las tareas cortas. **Precio y límite.** Arranques en frío,
límites de duración, estado externo y dependencia del proveedor. **Ejemplo y error.** Redimensionar una imagen al
subirla; encadenar funciones síncronas. **Evidencia.** Costo por operación, concurrencia máxima y reintentos.

#### Arquitectura basada en celdas
**Qué es y cómo funciona.** Copias completas e independientes del sistema («celdas»), cada una con parte de los
clientes; un enrutador delgado asigna. **Úsala cuando** hay que limitar el radio de un fallo. **Precio y límite.**
Más infraestructura y migración entre celdas. **Ejemplo y error.** Una celda por grupo de clientes; compartir una
dependencia que las derriba a todas. **Evidencia.** Inyección de fallo confinada a una celda.

#### Multi-tenant (multiinquilino)
**Qué es y cómo funciona.** Una instalación sirve a varias organizaciones aisladas en modelo compartido, por
esquema o dedicado. **Úsala cuando** vendes el mismo producto a muchos clientes. **Precio y límite.** Fuga entre
inquilinos y «vecino ruidoso». **Ejemplo y error.** `tenant_id` aplicado por políticas de la base; filtrar solo en
la interfaz. **Evidencia.** Pruebas negativas de acceso cruzado y cuotas.

#### Multirregión: activo-pasivo y activo-activo
**Qué es y cómo funciona.** Réplicas en regiones distintas; en activo-pasivo una atiende y otra espera, en
activo-activo todas atienden. **Úsala cuando** la caída regional o la latencia global son inaceptables. **Precio y
límite.** Costo, conflictos de escritura y conmutación. **Ejemplo y error.** Conmutación ensayada; tener respaldo
nunca probado. **Evidencia.** RTO y RPO (tiempo y datos que se toleran perder) medidos en simulacro.

#### Edge computing
**Qué es y cómo funciona.** Cómputo cerca del usuario o dispositivo, coordinado con un centro. **Úsala cuando**
latencia, ancho de banda o autonomía lo exigen. **Precio y límite.** Despliegue y seguridad de muchos puntos.
**Ejemplo y error.** Filtrar video en planta; dar por hecho que todos actualizan a la vez. **Evidencia.** Inventario
de versiones por sitio.

#### Híbrida y multinube
**Qué es y cómo funciona.** Combina infraestructura propia y de nube, o varias nubes. **Úsala cuando** regulación,
adquisiciones o continuidad lo imponen. **Precio y límite.** Complejidad y mínimo común denominador. **Ejemplo y
error.** Datos locales y analítica en nube; duplicar proveedores sin plan de conmutación. **Evidencia.** Ejercicio
de salida y costo de transferencia.

### B. Organización interna: ¿qué depende de qué dentro de una aplicación?

#### En capas (layered)
**Qué es y cómo funciona.** Presentación, aplicación, dominio y persistencia; cada capa usa la inferior. **Úsala
cuando** se busca una estructura conocida. **Precio y límite.** Capas que solo delegan. **Ejemplo y error.** La
interfaz no consulta la base; saltarse capas «por rapidez». **Evidencia.** Reglas de dependencia.

#### Hexagonal (puertos y adaptadores)
**Qué es y cómo funciona.** El núcleo declara puertos (interfaces) y los adaptadores conectan base, red o interfaz.
**Úsala cuando** quieres probar reglas sin infraestructura. **Precio y límite.** Indirección. **Ejemplo y error.**
`RepositorioOrdenes` con versión en memoria; puertos que copian la API del proveedor. **Evidencia.** El núcleo
compila sin frameworks.

#### Onion
**Qué es y cómo funciona.** Anillos concéntricos con el modelo de dominio al centro; las dependencias apuntan
hacia dentro. **Úsala cuando** el dominio es el activo principal. **Precio y límite.** Ceremonia en proyectos
simples. **Ejemplo y error.** Servicios de dominio sin ORM; filtrar entidades de persistencia. **Evidencia.**
Análisis de dependencias.

#### Clean Architecture
**Qué es y cómo funciona.** Entidades, casos de uso, adaptadores y detalles; la **regla de dependencia** apunta
hacia las políticas. **Úsala cuando** los casos de uso deben sobrevivir a cambios técnicos. **Precio y límite.**
Muchos mapeos. **Ejemplo y error.** Un caso de uso `CerrarOrden`; crear cuatro clases por cada campo. **Evidencia.**
Pruebas de casos de uso sin red.

#### Slices verticales
**Qué es y cómo funciona.** El código se agrupa por funcionalidad completa, de la entrada a los datos. **Úsala
cuando** los cambios llegan por funciones. **Precio y límite.** Duplicación que hay que vigilar. **Ejemplo y
error.** Carpeta `cerrar-orden/`; compartir demasiado «por no repetir». **Evidencia.** Cambios localizados en el
historial.

#### Model-View-Controller (MVC)
**Qué es y cómo funciona.** El controlador interpreta la entrada, el modelo contiene estado y reglas, la vista
presenta. **Úsala cuando** hay interfaces con entradas y varias vistas. **Precio y límite.** Controladores obesos.
**Ejemplo y error.** Aplicación web clásica; reglas de negocio en la vista. **Evidencia.** Modelo probado aparte.

#### Model-View-Presenter (MVP)
**Qué es y cómo funciona.** Un presentador media y actualiza una vista pasiva. **Úsala cuando** la vista es difícil
de probar. **Precio y límite.** Interfaces verbosas. **Ejemplo y error.** Pantalla Android clásica; presentador
atado al ciclo de vida. **Evidencia.** Pruebas del presentador.

#### Model-View-ViewModel (MVVM)
**Qué es y cómo funciona.** La vista se enlaza a un modelo de presentación observable. **Úsala cuando** la
plataforma ofrece enlace de datos. **Precio y límite.** Fugas y flujos difíciles de depurar. **Ejemplo y error.**
Escritorio o móvil declarativo; lógica de negocio en el *ViewModel*. **Evidencia.** Estados comprobables.

#### Flux y flujo unidireccional (MVU, Redux, Elm)
**Qué es y cómo funciona.** Una acción produce un nuevo estado mediante una función; la vista se deriva del estado.
**Úsala cuando** el estado compartido es complejo. **Precio y límite.** Código repetitivo. **Ejemplo y error.**
Carrito visible en varias pantallas; meter todo el estado local en el almacén global. **Evidencia.** Reductores
puros probados.

#### Component-based
**Qué es y cómo funciona.** La interfaz o el sistema se compone de piezas con interfaz explícita y reemplazables.
**Úsala cuando** hay reutilización real. **Precio y límite.** Versionado de componentes. **Ejemplo y error.**
Sistema de diseño; componentes con decenas de opciones. **Evidencia.** Catálogo y pruebas por componente.

#### Microfrontends
**Qué es y cómo funciona.** Partes de una interfaz web construidas y desplegadas por equipos distintos, integradas
en cliente, servidor o compilación. **Úsala cuando** muchos equipos se bloquean en un mismo frontend. **Precio y
límite.** Peso, consistencia y fallos de integración. **Ejemplo y error.** Un equipo publica «pagos» solo; adoptarlo
con un único equipo. **Evidencia.** Presupuesto de rendimiento y contratos.

#### Pipes and filters
**Qué es y cómo funciona.** Etapas independientes transforman un flujo y lo pasan por tuberías. **Úsala cuando** el
trabajo es una secuencia de transformaciones. **Precio y límite.** Formato intermedio y manejo de errores.
**Ejemplo y error.** Compilador o canal de imágenes; filtros con estado oculto. **Evidencia.** Pruebas por etapa y
datos rechazados.

#### Blackboard (pizarra)
**Qué es y cómo funciona.** Especialistas leen y enriquecen una estructura compartida hasta resolver un problema.
**Úsala cuando** no hay secuencia determinista, como en reconocimiento o diagnóstico. **Precio y límite.** Control
y terminación difíciles. **Ejemplo y error.** Fusión de sensores; sin árbitro. **Evidencia.** Trazabilidad de cada
aporte.

#### Intérprete y motor de reglas
**Qué es y cómo funciona.** Reglas o programas expresados como datos que un motor evalúa. **Úsala cuando** expertos
cambian reglas con frecuencia. **Precio y límite.** Depuración y seguridad del lenguaje. **Ejemplo y error.** Tabla
de elegibilidad versionada; permitir código arbitrario. **Evidencia.** Pruebas de reglas y auditoría de versión.

#### Entity Component System (ECS)
**Qué es y cómo funciona.** Entidades como identificadores, componentes como datos y sistemas que procesan grupos.
**Úsala cuando** hay muchos objetos con comportamiento combinable, típico en juegos. **Precio y límite.** Relaciones
y depuración menos obvias. **Ejemplo y error.** Miles de proyectiles; usarlo en un formulario. **Evidencia.**
Perfil de rendimiento.

#### Arquitectura reflexiva y de metadatos
**Qué es y cómo funciona.** El sistema describe parte de su estructura como metadatos y adapta su comportamiento.
**Úsala cuando** clientes definen campos o formularios. **Precio y límite.** Se pierde verificación estática.
**Ejemplo y error.** Formularios declarativos; reinventar una base dentro de la base. **Evidencia.** Validación de
esquemas.

### C. Comunicación e integración: ¿cómo se hablan las piezas?

#### Petición-respuesta síncrona
**Qué es y cómo funciona.** El llamador espera el resultado. **Úsala cuando** se necesita respuesta para seguir.
**Precio y límite.** Acoplamiento temporal y latencias encadenadas. **Ejemplo y error.** Consultar precio; llamar
sin tiempo límite. **Evidencia.** Percentiles de latencia y presupuesto.

#### REST
**Qué es y cómo funciona.** Estilo con recursos identificados, representaciones, interfaz uniforme, sin estado de
sesión en servidor y respuestas cacheables. **Úsala cuando** quieres interoperar en la web. **Precio y límite.**
Exceso o falta de datos por respuesta. **Ejemplo y error.** `GET /ordenes/7`; llamar REST a cualquier JSON sobre
HTTP. **Evidencia.** Contrato OpenAPI y semántica de métodos.

#### RPC y gRPC
**Qué es y cómo funciona.** Invocar operaciones remotas con contrato definido; gRPC usa HTTP/2 y Protocol Buffers.
**Úsala cuando** servicios internos necesitan eficiencia y tipos. **Precio y límite.** Acoplamiento y menor
visibilidad. **Ejemplo y error.** Flujo bidireccional; tratar la llamada remota como local. **Evidencia.** Plazos,
reintentos y compatibilidad del esquema.

#### GraphQL
**Qué es y cómo funciona.** El cliente describe los campos que necesita contra un esquema tipado. **Úsala cuando**
clientes variados combinan datos. **Precio y límite.** Consultas costosas, N+1 y caché. **Ejemplo y error.** App
móvil con vistas distintas; no limitar complejidad. **Evidencia.** Límites de costo y autorización por campo.

#### SOAP y servicios web con contrato
**Qué es y cómo funciona.** Mensajes XML con contrato WSDL y extensiones de seguridad. **Úsala cuando** el sistema
contraparte o la norma lo exige. **Precio y límite.** Verbosidad y herramientas pesadas. **Ejemplo y error.**
Integración bancaria o tributaria; reescribirla sin acuerdo de la contraparte. **Evidencia.** Pruebas contra WSDL.

#### Publicación-suscripción
**Qué es y cómo funciona.** El emisor publica en un tema y todos los suscriptores reciben copia. **Úsala cuando**
varios reaccionan al mismo hecho. **Precio y límite.** No se sabe quién depende. **Ejemplo y error.** Aviso de
stock; cambiar el esquema sin versionar. **Evidencia.** Registro de suscriptores y esquemas.

#### Cola de trabajo y consumidores en competencia
**Qué es y cómo funciona.** Cada mensaje lo toma uno de varios trabajadores. **Úsala cuando** hay tareas que
repartir y absorber picos. **Precio y límite.** Sin orden global. **Ejemplo y error.** Generar informes; confirmar
antes de terminar. **Evidencia.** Edad de la cola.

#### Streaming y registro de eventos (log)
**Qué es y cómo funciona.** Eventos añadidos a un registro particionado que se puede releer; cada grupo lleva su
posición. **Úsala cuando** hay alto volumen o reprocesamiento. **Precio y límite.** Particionado y retención.
**Ejemplo y error.** Telemetría; clave que concentra todo en una partición. **Evidencia.** Retraso por partición.

#### Arquitectura reactiva
**Qué es y cómo funciona.** Mensajería asíncrona para lograr respuesta, resiliencia y elasticidad, con
contrapresión. **Úsala cuando** hay mucha concurrencia de espera. **Precio y límite.** Depuración y curva de
aprendizaje. **Ejemplo y error.** Pasarela de conexiones; bloquear dentro del flujo. **Evidencia.** Pruebas de
carga.

#### Modelo de actores
**Qué es y cómo funciona.** Actores aislados con estado propio procesan mensajes de su buzón y supervisan a otros.
**Úsala cuando** hay muchas entidades concurrentes con estado. **Precio y límite.** Buzones sin límite y orden
parcial. **Ejemplo y error.** Un actor por partida; compartir memoria entre actores. **Evidencia.** Política de
supervisión probada.

#### API Gateway
**Qué es y cómo funciona.** Punto de entrada que enruta y aplica autenticación, límites y observación. **Úsala
cuando** hay varios servicios expuestos. **Precio y límite.** Punto central de fallo y de lógica acumulada.
**Ejemplo y error.** Límite por cliente; poner reglas de dominio. **Evidencia.** Configuración versionada.

#### Backend for Frontend (BFF)
**Qué es y cómo funciona.** Un backend a medida de cada tipo de cliente. **Úsala cuando** web y móvil divergen.
**Precio y límite.** Duplicación. **Ejemplo y error.** BFF móvil que agrega datos; autorizar solo allí.
**Evidencia.** Controles en los servicios finales.

#### Service mesh y sidecar
**Qué es y cómo funciona.** Un proxy junto a cada servicio, o en el nodo, aplica cifrado, reintentos y telemetría.
**Úsala cuando** muchos servicios necesitan políticas uniformes. **Precio y límite.** Complejidad y latencia.
**Ejemplo y error.** TLS mutuo automático; reintentos duplicados en app y malla. **Evidencia.** Política observable.

#### Ambassador y adapter
**Qué es y cómo funciona.** Un proceso auxiliar intermedia la salida (*ambassador*) o normaliza la interfaz
(*adapter*). **Úsala cuando** no puedes modificar la aplicación. **Precio y límite.** Otro proceso que operar.
**Ejemplo y error.** Exportar métricas de un sistema antiguo; ocultar errores. **Evidencia.** Salud de ambos.

#### Anti-corruption layer
**Qué es y cómo funciona.** Capa que traduce el modelo de un sistema externo al propio. **Úsala cuando** integras
un legado sin contaminar tu dominio. **Precio y límite.** Mantener traducciones. **Ejemplo y error.** Códigos del
ERP convertidos a estados propios; dejar pasar sus tipos. **Evidencia.** Pruebas de traducción.

#### Enterprise Service Bus (ESB)
**Qué es y cómo funciona.** Bus central que enruta y transforma mensajes. **Úsala cuando** ya existe y gobierna
integraciones. **Precio y límite.** Centraliza cambios. **Ejemplo y error.** Conversión de formatos; lógica crítica
sin pruebas en el bus. **Evidencia.** Catálogo de rutas.

#### Broker y service discovery
**Qué es y cómo funciona.** Un intermediario o registro localiza proveedores y desacopla direcciones. **Úsala
cuando** las instancias cambian. **Precio y límite.** El registro es crítico. **Ejemplo y error.** Descubrimiento
por DNS; cachear direcciones indefinidamente. **Evidencia.** Prueba de rotación de instancias.

#### Choreography (coreografía)
**Qué es y cómo funciona.** Cada servicio reacciona a eventos sin director. **Úsala cuando** el flujo es corto y los
equipos autónomos. **Precio y límite.** El proceso completo queda implícito. **Ejemplo y error.** Pedido → pago →
envío por eventos; ciclos accidentales. **Evidencia.** Trazas de extremo a extremo.

#### Orchestration (orquestación)
**Qué es y cómo funciona.** Un coordinador ordena los pasos y guarda su avance. **Úsala cuando** el proceso es largo
y debe verse. **Precio y límite.** El orquestador puede absorber reglas. **Ejemplo y error.** Motor de flujos de
alta de cliente; no persistir estado. **Evidencia.** Historial reanudable.

#### Webhooks
**Qué es y cómo funciona.** Un sistema llama a una URL tuya cuando ocurre un hecho. **Úsala cuando** un tercero
debe avisarte. **Precio y límite.** Duplicados, desorden y suplantación. **Ejemplo y error.** Aviso de pago firmado;
confiar sin verificar firma. **Evidencia.** Verificación, idempotencia y reconciliación.

### D. Datos: ¿quién es dueño de la verdad y cómo se mueve?

#### Base de datos por servicio
**Qué es y cómo funciona.** Cada servicio accede solo a su almacén. **Úsala cuando** necesita evolucionar solo.
**Precio y límite.** No hay uniones ni transacciones globales. **Ejemplo y error.** Pagos expone API; leer su tabla
«solo para un informe». **Evidencia.** Permisos de base.

#### Base de datos compartida
**Qué es y cómo funciona.** Varias aplicaciones usan el mismo esquema. **Úsala cuando** se necesita consistencia
simple y hay un solo equipo. **Precio y límite.** Cambiar el esquema rompe consumidores. **Ejemplo y error.** Panel
interno de lectura; varios escritores sin dueño. **Evidencia.** Inventario de consumidores.

#### CQRS
**Qué es y cómo funciona.** Separa el modelo que escribe del que lee. **Úsala cuando** lecturas y escrituras tienen
formas o cargas muy distintas. **Precio y límite.** Retraso de proyección. **Ejemplo y error.** Tablero precalculado;
aplicarlo a todo el sistema. **Evidencia.** Retraso medido y reconstrucción.

#### Event sourcing
**Qué es y cómo funciona.** El estado se obtiene reproduciendo una secuencia inmutable de eventos. **Úsala cuando**
la historia es el negocio. **Precio y límite.** Evolución de eventos, instantáneas y borrado de datos personales.
**Ejemplo y error.** Historial de una cuenta; confundirlo con usar una cola. **Evidencia.** Reconstrucción completa
verificada.

#### Saga
**Qué es y cómo funciona.** Transacciones locales encadenadas con **compensaciones** si falla un paso. **Úsala
cuando** un proceso cruza servicios. **Precio y límite.** No hay aislamiento; una compensación no borra efectos ya
vistos. **Ejemplo y error.** Reserva y cobro con anulación; compensar sin idempotencia. **Evidencia.** Fallo
inyectado en cada paso.

#### Two-phase commit (2PC)
**Qué es y cómo funciona.** Un coordinador pide preparar y luego confirmar a todos. **Úsala cuando** los recursos lo
admiten y se exige atomicidad. **Precio y límite.** Bloqueo si el coordinador falla. **Ejemplo y error.** Dos
recursos transaccionales; usarlo sobre APIs de terceros. **Evidencia.** Prueba de recuperación.

#### Replicación líder-seguidor
**Qué es y cómo funciona.** Un nodo recibe escrituras y otros replican. **Úsala cuando** predominan lecturas o se
necesita respaldo caliente. **Precio y límite.** Lecturas atrasadas y conmutación. **Ejemplo y error.** Réplica de
consulta; leer del seguidor justo después de escribir. **Evidencia.** Retraso de réplica.

#### Multilíder y sin líder
**Qué es y cómo funciona.** Varios nodos aceptan escrituras; los conflictos se resuelven con versiones o quórums.
**Úsala cuando** pesa la disponibilidad geográfica. **Precio y límite.** Divergencia. **Ejemplo y error.** Almacén
tipo Dynamo; «gana el último» sin entender relojes. **Evidencia.** Pruebas de partición.

#### Sharding (particionado)
**Qué es y cómo funciona.** Los datos se reparten por clave entre nodos. **Úsala cuando** un nodo ya no basta.
**Precio y límite.** Consultas cruzadas y rebalanceo. **Ejemplo y error.** Por cliente; elegir una clave creciente
que crea punto caliente. **Evidencia.** Distribución de carga.

#### Consenso y máquina de estados replicada
**Qué es y cómo funciona.** Nodos acuerdan un orden de operaciones mediante algoritmos como Raft o Paxos. **Úsala
cuando** se necesita una decisión única tolerante a fallos. **Precio y límite.** Requiere mayoría disponible.
**Ejemplo y error.** Elección de líder; implementarlo a mano. **Evidencia.** Pruebas con nodos caídos.

#### Caché: cache-aside, read-through, write-through, write-behind
**Qué es y cómo funciona.** Copias rápidas llenadas por la aplicación, por la caché o escritas en distintos
momentos. **Úsala cuando** hay lecturas repetidas. **Precio y límite.** Obsolescencia, estampidas y, en escritura
diferida, pérdida. **Ejemplo y error.** Catálogo con caducidad; cachear permisos sin invalidar. **Evidencia.** Tasa
de aciertos y edad máxima.

#### Vista materializada y proyección
**Qué es y cómo funciona.** Resultado precalculado a partir de otra fuente. **Úsala cuando** la consulta es cara.
**Precio y límite.** Actualización. **Ejemplo y error.** Saldo por cliente; editar la vista a mano. **Evidencia.**
Reconstrucción y comparación.

#### Change Data Capture (CDC)
**Qué es y cómo funciona.** Lee el registro de cambios de la base y los publica. **Úsala cuando** hay que propagar
datos sin modificar la aplicación. **Precio y límite.** Expone el esquema interno. **Ejemplo y error.** Alimentar
búsqueda; tratar filas como eventos de dominio. **Evidencia.** Retraso y esquema versionado.

#### Data warehouse
**Qué es y cómo funciona.** Datos integrados y modelados para análisis, a menudo en estrella. **Úsala cuando** el
negocio necesita historia consistente. **Precio y límite.** Latencia y modelado. **Ejemplo y error.** Ventas por
período; analizar sobre producción. **Evidencia.** Linaje y controles de calidad.

#### Data lake y lakehouse
**Qué es y cómo funciona.** Almacén de objetos con datos crudos; el *lakehouse* añade tablas transaccionales.
**Úsala cuando** hay formatos y consumidores diversos. **Precio y límite.** Sin catálogo se vuelve pantano.
**Ejemplo y error.** Capas crudo, depurado y consumo; guardar todo sin dueño. **Evidencia.** Catálogo y retención.

#### Lambda (datos)
**Qué es y cómo funciona.** Una ruta por lotes y otra en tiempo real que se combinan al consultar. Distinta de AWS
Lambda. **Úsala cuando** necesitas exactitud histórica y baja latencia. **Precio y límite.** Lógica duplicada.
**Ejemplo y error.** Métricas diarias más recientes; que ambas rutas diverjan. **Evidencia.** Conciliación.

#### Kappa
**Qué es y cómo funciona.** Todo se procesa como flujo y el histórico se recalcula releyendo el registro. **Úsala
cuando** el motor de flujos basta. **Precio y límite.** Retención larga. **Ejemplo y error.** Reprocesar con nueva
versión; no conservar eventos. **Evidencia.** Reproceso ensayado.

#### Data mesh
**Qué es y cómo funciona.** Dominios publican datos como productos sobre una plataforma de autoservicio con
gobierno federado. **Úsala cuando** el equipo central de datos es cuello de botella en una organización grande.
**Precio y límite.** Exige madurez. **Ejemplo y error.** Contrato de datos con dueño; renombrar el lago.
**Evidencia.** Acuerdos de calidad por producto.

#### Data fabric
**Qué es y cómo funciona.** Capa que integra fuentes dispersas usando metadatos, catálogo y automatización.
**Úsala cuando** mover todo no es viable. **Precio y límite.** Depende de la calidad de metadatos. **Ejemplo y
error.** Consulta federada gobernada; creer que una herramienta lo resuelve. **Evidencia.** Linaje.

#### Persistencia políglota
**Qué es y cómo funciona.** Distintos motores según la forma de acceso. **Úsala cuando** las necesidades difieren de
verdad. **Precio y límite.** Operación y sincronización multiplicadas. **Ejemplo y error.** Relacional más índice de
búsqueda; un motor por moda. **Evidencia.** Patrón de acceso que lo justifica.

#### Space-based (cuadrícula en memoria)
**Qué es y cómo funciona.** Unidades de proceso comparten datos replicados en memoria y persisten de forma
diferida. **Úsala cuando** hay picos extremos. **Precio y límite.** Conflictos y costo de memoria. **Ejemplo y
error.** Venta de entradas; ignorar colisiones. **Evidencia.** Prueba de pico y recuperación.

#### Master-worker (primario y trabajadores)
**Qué es y cómo funciona.** Un coordinador divide trabajo y reúne resultados. **Úsala cuando** la tarea es
paralelizable. **Precio y límite.** El coordinador es crítico. **Ejemplo y error.** Render por lotes; no reasignar
tareas de un trabajador caído. **Evidencia.** Reintentos.

#### MapReduce y scatter-gather
**Qué es y cómo funciona.** Repartir, procesar en paralelo y combinar. **Úsala cuando** hay grandes volúmenes o
consultas a varias fuentes. **Precio y límite.** El más lento marca el tiempo. **Ejemplo y error.** Comparador de
precios con plazo; esperar indefinidamente. **Evidencia.** Respuestas parciales definidas.

### E. Resiliencia, operación y evolución

#### Timeout, retry con backoff y jitter
**Qué es y cómo funciona.** Plazo máximo y reintentos espaciados con variación aleatoria. **Úsala cuando** el fallo
es transitorio. **Precio y límite.** Multiplica carga. **Ejemplo y error.** Presupuesto de reintentos; reintentar
operaciones no idempotentes. **Evidencia.** Intentos por operación.

#### Bulkhead (mamparo)
**Qué es y cómo funciona.** Recursos separados para que un fallo no agote todo. **Úsala cuando** conviven cargas
críticas y secundarias. **Precio y límite.** Capacidad ociosa. **Ejemplo y error.** Grupo de conexiones propio para
informes; un único grupo. **Evidencia.** Saturación aislada.

#### Rate limiting y throttling
**Qué es y cómo funciona.** Cuotas por cliente o recurso con algoritmos como cubo de fichas. **Úsala cuando** hay
que proteger capacidad y repartir. **Precio y límite.** Contadores distribuidos. **Ejemplo y error.** 429 con
espera; límite solo por IP. **Evidencia.** Rechazos y cuotas visibles.

#### Fallback y degradación elegante
**Qué es y cómo funciona.** Respuesta reducida pero honesta cuando falta una dependencia. **Úsala cuando** hay
funciones prescindibles. **Precio y límite.** Rutas poco ejercitadas. **Ejemplo y error.** Ocultar
recomendaciones; mostrar datos viejos como actuales. **Evidencia.** Pruebas de degradación.

#### Redundancia N+1 y failover
**Qué es y cómo funciona.** Capacidad de reserva y conmutación ante fallo. **Úsala cuando** la disponibilidad lo
exige. **Precio y límite.** Costo y fallos comunes. **Ejemplo y error.** Dos zonas; ambas dependen de un mismo
secreto. **Evidencia.** Simulacro.

#### Health checks, watchdog y autorreparación
**Qué es y cómo funciona.** Sondas detectan y reemplazan instancias. **Úsala cuando** hay orquestador. **Precio y
límite.** Reinicios en cadena. **Ejemplo y error.** Distinguir vivo de listo; que la sonda dependa de la base.
**Evidencia.** Registro de reinicios.

#### Arquitectura tolerante a fallos con votación (TMR)
**Qué es y cómo funciona.** Tres unidades calculan y un votante elige la mayoría. **Úsala cuando** el fallo pone
vidas o misiones en riesgo. **Precio y límite.** El votante y los errores comunes de diseño. **Ejemplo y error.**
Control aeroespacial; copiar el mismo software defectuoso tres veces. **Evidencia.** Análisis de modos de fallo.

#### Strangler Fig
**Qué es y cómo funciona.** Se reemplaza un legado por partes, desviando tráfico gradualmente. **Úsala cuando**
reescribir de golpe es demasiado arriesgado. **Precio y límite.** Dos sistemas conviven. **Ejemplo y error.**
Facturación migrada primero; no retirar nunca lo antiguo. **Evidencia.** Tráfico por ruta y criterio de retiro.

#### Branch by abstraction y parallel run
**Qué es y cómo funciona.** Una abstracción permite dos implementaciones; la ejecución paralela compara resultados.
**Úsala cuando** la sustitución es interna o de alto riesgo. **Precio y límite.** Efectos que no deben duplicarse.
**Ejemplo y error.** Nuevo cálculo en sombra; que la sombra envíe correos. **Evidencia.** Tasa de discrepancias.

#### Arquitectura evolutiva y fitness functions
**Qué es y cómo funciona.** Objetivos arquitectónicos comprobados automáticamente durante el cambio. **Úsala
cuando** el sistema vivirá años. **Precio y límite.** Mantener las comprobaciones. **Ejemplo y error.** Límite de
latencia en integración; métricas que nadie atiende. **Evidencia.** Historial de la función.

#### GitOps e infraestructura inmutable
**Qué es y cómo funciona.** El repositorio declara el estado y un agente lo reconcilia; los servidores se
reemplazan, no se editan. **Úsala cuando** hay entornos que deben coincidir. **Precio y límite.** Gestión de
secretos. **Ejemplo y error.** Reversión por *commit*; cambios manuales. **Evidencia.** Deriva nula.

#### Platform engineering y plataforma interna
**Qué es y cómo funciona.** Un equipo ofrece capacidades de autoservicio como producto. **Úsala cuando** muchos
equipos repiten infraestructura. **Precio y límite.** Puede imponer sin ayudar. **Ejemplo y error.** Plantilla de
servicio observable; no medir adopción. **Evidencia.** Tiempo hasta el primer despliegue.

#### Zero Trust
**Qué es y cómo funciona.** Cada acceso se verifica por identidad y contexto, sin confiar por ubicación de red.
**Úsala cuando** el perímetro ya no delimita. **Precio y límite.** Identidad y políticas maduras. **Ejemplo y
error.** Credenciales cortas entre servicios; comprar un producto y llamarlo así. **Evidencia.** Decisiones de
acceso registradas.

#### Defensa en profundidad y zonas segmentadas
**Qué es y cómo funciona.** Controles independientes en red, identidad, aplicación y datos. **Úsala** siempre en
sistemas expuestos. **Precio y límite.** Operación. **Ejemplo y error.** DMZ más autorización en la aplicación;
confiar todo al cortafuegos. **Evidencia.** Modelo de amenazas.

### F. Cómputo especializado: IA, tiempo real, dispositivos y otros dominios

#### Retrieval-Augmented Generation (RAG)
**Qué es y cómo funciona.** Se recuperan fragmentos pertinentes y se entregan al modelo junto con la pregunta.
**Úsala cuando** las respuestas dependen de conocimiento propio y cambiante. **Precio y límite.** Recuperación
deficiente, permisos e inyección. **Ejemplo y error.** Respuestas citando el manual; indexar sin respetar accesos.
**Evidencia.** Evaluación de recuperación y fidelidad.

#### Agente único con herramientas
**Qué es y cómo funciona.** Un modelo decide en bucle qué herramienta usar hasta terminar. **Úsala cuando** la tarea
es abierta pero acotada. **Precio y límite.** Acciones erróneas y costo. **Ejemplo y error.** Diagnóstico de solo
lectura; dar permisos amplios. **Evidencia.** Trazas y límites.

#### Multiagente: supervisor, jerárquico o enjambre
**Qué es y cómo funciona.** Varios agentes especializados coordinados por uno o entre pares. **Úsala cuando** hay
contextos o permisos separables. **Precio y límite.** Más costo y errores propagados. **Ejemplo y error.** Autor y
verificador independientes; añadir agentes sin tarea distinta. **Evidencia.** Comparación contra un agente solo.

#### Arquitectura de inferencia y MLOps
**Qué es y cómo funciona.** Entrenamiento, registro de modelos, servicio y monitoreo separados y versionados.
**Úsala cuando** hay modelos en producción. **Precio y límite.** Deriva de datos. **Ejemplo y error.** Modelo en
sombra antes de promover; no versionar datos. **Evidencia.** Linaje y métricas en producción.

#### Feature store
**Qué es y cómo funciona.** Variables calculadas una vez y servidas igual en entrenamiento e inferencia. **Úsala
cuando** varios modelos las comparten. **Precio y límite.** Otra plataforma. **Ejemplo y error.** Evitar sesgo entre
ambos; fugas temporales. **Evidencia.** Consistencia en el tiempo.

#### Procesamiento por lotes
**Qué es y cómo funciona.** Conjuntos de datos procesados en ventanas programadas. **Úsala cuando** la latencia de
horas es aceptable. **Precio y límite.** Ventanas que crecen. **Ejemplo y error.** Cierre diario reanudable; no
poder reejecutar. **Evidencia.** Duración e idempotencia.

#### Tiempo real: ejecutivo cíclico y guiada por tiempo
**Qué es y cómo funciona.** Tareas en ciclos o instantes preasignados. **Úsala cuando** los plazos deben ser
predecibles. **Precio y límite.** Poca flexibilidad. **Ejemplo y error.** Control de un actuador; añadir trabajo
sin recalcular el peor caso. **Evidencia.** Análisis de tiempo de peor caso.

#### Dirigida por interrupciones y RTOS
**Qué es y cómo funciona.** Eventos de hardware y un planificador con prioridades. **Úsala cuando** hay estímulos
asíncronos con plazo. **Precio y límite.** Inversión de prioridad y carreras. **Ejemplo y error.** Rutina breve que
delega; hacer trabajo largo en la interrupción. **Evidencia.** Latencia máxima medida.

#### Sense-Plan-Act, subsunción y lazo de control
**Qué es y cómo funciona.** Percibir, decidir y actuar, o capas reactivas que se priorizan. **Úsala cuando** el
software controla algo físico. **Precio y límite.** Estabilidad y seguridad. **Ejemplo y error.** Robot que frena
por una capa reactiva; esperar al planificador para evitar un choque. **Evidencia.** Simulación y límites físicos.

#### IoT: dispositivo, pasarela y nube con gemelo digital
**Qué es y cómo funciona.** Sensores, concentrador y servicios; el gemelo representa estado deseado y reportado.
**Úsala cuando** hay flotas físicas. **Precio y límite.** Actualizaciones y desconexión. **Ejemplo y error.** OTA con
dos particiones; credencial común a toda la flota. **Evidencia.** Versión e identidad por equipo.

#### ISA-95 y modelo Purdue (industrial)
**Qué es y cómo funciona.** Niveles desde el proceso físico hasta la gestión empresarial, con fronteras. **Úsala
cuando** integras planta y negocio. **Precio y límite.** Rigidez ante IoT. **Ejemplo y error.** Zona intermedia;
conectar un controlador a internet. **Evidencia.** Flujos permitidos.

#### AUTOSAR y arquitecturas automotrices
**Qué es y cómo funciona.** Plataforma estandarizada de capas y componentes para unidades de control. **Úsala
cuando** la industria lo exige. **Precio y límite.** Herramientas y certificación. **Ejemplo y error.** Componentes
con interfaces definidas; ignorar seguridad funcional. **Evidencia.** Trazabilidad de requisitos.

#### Núcleo de sistema operativo: monolítico, microkernel y unikernel
**Qué es y cómo funciona.** Servicios del sistema dentro del núcleo, en procesos aparte, o compilados con la
aplicación. **Úsala cuando** eliges plataforma. **Precio y límite.** Rendimiento frente a aislamiento y
herramientas. **Ejemplo y error.** Unikernel para una función; esperar depuración convencional. **Evidencia.**
Mediciones y superficie de ataque.

#### Contenedores y orquestación
**Qué es y cómo funciona.** Procesos aislados programados sobre un grupo de nodos que mantienen el estado deseado.
**Úsala cuando** hay muchos servicios. **Precio y límite.** Operar la plataforma. **Ejemplo y error.** Réplicas con
sondas; adoptar Kubernetes para un sitio estático. **Evidencia.** Manifiestos y recursos.

#### Máquina virtual e hipervisor
**Qué es y cómo funciona.** Sistemas completos aislados sobre hardware compartido. **Úsala cuando** se requieren
núcleos distintos o aislamiento fuerte. **Precio y límite.** Peso. **Ejemplo y error.** Legado encapsulado; olvidar
parchearlo. **Evidencia.** Inventario.

#### Jamstack y generación estática
**Qué es y cómo funciona.** Páginas preconstruidas servidas por CDN, con datos dinámicos vía API. **Úsala cuando**
el contenido cambia poco por usuario. **Precio y límite.** Tiempo de construcción. **Ejemplo y error.** Portal de
documentación; secretos en el paquete del cliente. **Evidencia.** Reconstrucción reproducible.

#### SPA, SSR, islas y renderizado híbrido
**Qué es y cómo funciona.** La interfaz se genera en navegador, en servidor, o solo se activan zonas interactivas.
**Úsala** según primera carga, SEO e interactividad. **Precio y límite.** Hidratación y caché. **Ejemplo y error.**
Catálogo en servidor; enviar megabytes para leer un texto. **Evidencia.** Métricas de experiencia.

#### Blockchain y libro distribuido
**Qué es y cómo funciona.** Registro replicado con reglas de consenso entre partes que no confían. **Úsala cuando**
no existe un operador aceptable. **Precio y límite.** Costo, latencia, privacidad e irreversibilidad. **Ejemplo y
error.** Liquidación entre organizaciones; guardar datos personales en cadena. **Evidencia.** Modelo de amenaza y
auditoría de contratos.

#### HPC: memoria compartida, paso de mensajes y GPU
**Qué es y cómo funciona.** Paralelismo por hilos, procesos que se envían mensajes o aceleradores. **Úsala cuando**
el cálculo domina. **Precio y límite.** La parte secuencial limita la aceleración. **Ejemplo y error.** Simulación
por dominios; ignorar la transferencia de memoria. **Evidencia.** Curvas de escalado.

#### Big ball of mud (antiarquitectura)
**Qué es y cómo funciona.** Sistema sin estructura reconocible donde todo depende de todo. **No se elige:** emerge
de urgencias sin revisión. **Precio y límite.** Cambios impredecibles. **Ejemplo y error.** Copias y accesos
globales; responder con una reescritura total. **Evidencia.** Ciclos de dependencia y archivos que siempre cambian
juntos; se corrige con fronteras incrementales.

## Decisiones y trade-offs

Ninguna arquitectura gana en todos los atributos. La tabla resume tensiones; el desarrollo está en las fichas.

| Decisión | Se gana | Se paga | Señal para revisarla |
|---|---|---|---|
| Monolito modular → microservicios | Autonomía de equipos y escalado | Red, consistencia, plataforma | Los equipos esperan unos a otros para publicar |
| Síncrono → eventos | Desacoplamiento temporal | Consistencia eventual y trazas | La disponibilidad de un tercero detiene la tarea |
| Base única → base por servicio | Evolución independiente | Sagas y proyecciones | Un cambio de esquema rompe a varios |
| Servidor central → local-first | Autonomía y latencia | Conflictos y respaldo | El usuario no puede trabajar sin señal |
| Servidores propios → serverless | Menos operación | Límites y dependencia | Carga irregular o costo ocioso |
| Una región → varias | Continuidad | Costo y conflictos | El RTO exigido no se cumple |

![Matriz de acoplamiento y complejidad operativa que ubica monolito, monolito modular, servicios, microservicios y serverless sin que ninguno ocupe la esquina ideal](figures/anexo-arq-tradeoffs.svg)

**Cómo leer la figura.** El eje horizontal es la complejidad de operar y el vertical la independencia de cambio. Las
posiciones son **cualitativas**: muestran que la independencia se compra con operación, y que un monolito modular
obtiene buena parte del orden sin pagar la distribución.

**Dónde deja de valer.** No son mediciones. Un equipo con una plataforma madura opera microservicios con menor
esfuerzo relativo; uno sin pruebas puede tener un monolito más difícil que varios servicios.

## Ejemplos y contraejemplos de combinación

**Coherente:** monolito modular + hexagonal + outbox + cola de fallidos + local-first en el cliente. Cada pieza
responde a un fallo identificado y el equipo puede operarlas.

**Incoherente:** microservicios + base compartida + llamadas síncronas encadenadas + despliegue conjunto. Paga la
red y conserva el acoplamiento: es un monolito distribuido.

**Engañoso:** «event sourcing» porque existe una cola, «clean architecture» porque hay carpetas con esos nombres,
«zero trust» porque se compró una VPN. La prueba es el comportamiento y las dependencias, no la etiqueta.

## Práctica guiada: la arquitectura de Taller Sur

1. **Escribe cinco escenarios de calidad.** Ejemplo: «sin señal, cerrar una orden tarda menos de 2 s y sobrevive al
   reinicio del teléfono».
2. **Decide la distribución.** Local-first en el teléfono con SQLite; servidor como verdad de inventario y cobro.
3. **Decide la organización.** Monolito modular con módulos `ordenes`, `inventario`, `cobranza`; puertos para el
   facturador.
4. **Decide la comunicación.** Cola local → API idempotente; dentro del servidor, outbox para `OrdenCerrada`.
5. **Diseña los fallos.** Tiempo límite, reintentos con variación, circuito hacia el facturador y cola de fallidos.
6. **Modela el ciclo de vida.** Máquina de estados de la orden y aprobación humana de descuentos.
7. **Registra tres ADR:** monolito modular, outbox y resolución de conflictos de inventario.
8. **Prueba que puede refutarla.** Corta la red en cada frontera, envía la misma orden veinte veces en paralelo y
   mata el publicador entre publicar y marcar.

**Reproducción mínima de la idempotencia** con la biblioteca estándar de Python:

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE orden (clave TEXT PRIMARY KEY, total INTEGER NOT NULL)")
db.execute("CREATE TABLE outbox (clave TEXT PRIMARY KEY, evento TEXT NOT NULL)")

def cerrar(clave: str, total: int) -> int:
    with db:  # una sola transacción: negocio e intención de publicar
        nuevo = db.execute("INSERT OR IGNORE INTO orden VALUES (?, ?)", (clave, total)).rowcount
        if nuevo:
            db.execute("INSERT INTO outbox VALUES (?, 'OrdenCerrada')", (clave,))
    guardado = db.execute("SELECT total FROM orden WHERE clave = ?", (clave,)).fetchone()[0]
    if guardado != total:
        raise ValueError("misma clave con otro contenido")
    return guardado

for _ in range(3):
    cerrar("tel7-0001", 45000)
print(db.execute("SELECT COUNT(*) FROM orden").fetchone()[0],
      db.execute("SELECT COUNT(*) FROM outbox").fetchone()[0])  # 1 1
```

Debe imprimir `1 1`: tres intentos, una orden y una intención de publicar.

## Artefactos que debes producir

- Escenarios de calidad con medida.
- Diagrama de contexto, contenedores y despliegue.
- Matriz de patrón → fallo que resuelve → fallo que introduce → prueba.
- Tres ADR con condición de revisión.
- Evidencia de las pruebas de refutación.

## Ejercicios graduados

**Básicos**

1. Clasifica las veintiuna etiquetas como estilo, patrón, propiedad, práctica u organización y justifica dos casos
   discutibles.
2. Explica por qué una PWA no es necesariamente offline-first.
3. Distingue capas lógicas de niveles físicos con un ejemplo.

**Intermedios**

4. Dibuja la doble escritura y muestra tres puntos de caída con y sin outbox.
5. Diseña la máquina de estados de un reembolso, incluidas las transiciones prohibidas.
6. Para un catálogo con diez lecturas por escritura, compara caché, vista materializada y CQRS.

**Avanzados**

7. Propón la migración de un monolito sin fronteras con Strangler Fig y define el criterio de retiro.
8. Rediseña Taller Sur para cuarenta empresas con aislamiento estricto y calcula qué cambia.
9. Define dos *fitness functions* ejecutables que detecten erosión de tu arquitectura.

## Reto integrador

Elige un sistema real que conozcas. Reconstruye su arquitectura **observada** (dependencias, despliegue y datos),
compárala con la declarada, nombra la mayor divergencia, propone un cambio incremental con experimento de
refutación y escribe el ADR. Incluye costo de operación y un plan de reversión.

## Preguntas frecuentes

**¿Cuál es la mejor arquitectura?** La pregunta no es respondible sin escenarios de calidad, equipo y restricciones.

**¿Debo empezar con microservicios para no migrar después?** Empezar con fronteras verificadas en un solo despliegue
conserva la opción y cuesta mucho menos.

**¿Se puede mezclar?** Siempre se mezcla. Lo importante es que cada elección esté en su nivel y tenga una razón.

**¿Un diagrama basta como documentación?** No: faltan decisiones, supuestos y la comprobación contra el sistema real.

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| Cada cambio exige desplegar varios servicios | Fronteras por capa técnica, no por capacidad | Reagrupar por dominio o fusionar servicios |
| Duplicados tras un corte | Reintentos sin idempotencia | Clave estable y restricción única |
| Eventos perdidos | Doble escritura | Outbox o CDC |
| Caída en cascada | Sin plazos ni aislamiento | Timeout, bulkhead y circuito |
| Nadie sabe por qué existe una pieza | Decisión sin registro | ADR retrospectivo marcado como reconstrucción |
| Diagrama y código discrepan | Sin verificación | Pruebas de arquitectura y revisión periódica |

## Criterio de aceptación

La decisión está aceptada cuando: (1) cada patrón se vincula a un escenario medible; (2) para cada uno se nombra el
fallo que introduce; (3) las pruebas de red, duplicado y caída pasan y se conservan; (4) existe diagrama de
despliegue y propiedad de datos; (5) hay ADR con alternativas y condición de revisión; (6) el equipo puede explicar
cómo revierte.

## Seguridad, ética, accesibilidad y aspectos legales

- **Seguridad:** cada frontera nueva es superficie de ataque; define identidad, autorización y cifrado por conector.
- **Privacidad:** local-first, event sourcing, lagos y cachés multiplican copias de datos personales; planifica
  retención y borrado en todas.
- **Ética:** un humano en el circuito sin tiempo ni autoridad traslada responsabilidad sin dar control.
- **Accesibilidad:** el estado «pendiente de sincronizar» debe comunicarse con texto, no solo con color o icono.
- **Legal:** la residencia de datos, la facturación electrónica y las obligaciones sectoriales pueden descartar
  topologías; confírmalas con quien corresponda en tu jurisdicción.

## Límites

- No hay lista universal. Quedan fuera variantes de proveedor, marcas comerciales y nombres que renombran algo ya
  descrito.
- Las fichas compactas sirven para reconocer y decidir qué estudiar; adoptar una en producción exige su
  documentación específica y pruebas propias.
- Los ejemplos son didácticos y las posiciones de las figuras de comparación son cualitativas, no mediciones.

## Fuentes verificadas

Verificadas el 2026-12-03.

- [SEI, Software Architecture](https://www.sei.cmu.edu/our-work/software-architecture/): arquitectura como
  estructuras para razonar y atributos de calidad.
- [C4 model](https://c4model.com/): niveles de diagrama de contexto, contenedores, componentes y código.
- [Local-first software, Ink & Switch](https://www.inkandswitch.com/essay/local-first/): ideales de local-first y
  CRDT.
- [MDN, Progressive web apps](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps): PWA, manifiesto y
  *service workers*.
- [Azure Architecture Center, patrones de diseño en la nube](https://learn.microsoft.com/en-us/azure/architecture/patterns/):
  circuit breaker, bulkhead, CQRS, event sourcing, saga, strangler fig, sidecar y otros.
- [microservices.io, Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html): doble
  escritura y bandeja de salida.
- [Martin Fowler, Microservices](https://martinfowler.com/articles/microservices.html): rasgos de microservicios.
- [Reactive Streams](https://www.reactive-streams.org/): contrapresión asíncrona.
- [ADR](https://adr.github.io/): registros de decisiones.
- [AWS Builders' Library, timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/):
  reintentos y variación aleatoria.
- [SQLite, Appropriate uses](https://www.sqlite.org/whentouse.html): alcance de una base embebida.
- [NIST SP 800-207, Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final): principios de Zero
  Trust.
- [Raft](https://raft.github.io/): consenso y máquina de estados replicada.
- [Data Mesh principles](https://martinfowler.com/articles/data-mesh-principles.html): cuatro principios de data
  mesh.
- [Roy Fielding, capítulo REST](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm):
  restricciones de REST.

[↑ Anexos](README.md) · [← Costo, planificación y precio](costo-planificacion-y-precio.md) · [Servicio e incidentes →](servicio-incidentes-y-continuidad.md)
