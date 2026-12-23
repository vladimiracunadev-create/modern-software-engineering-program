# Glosario · vista: Pares de conceptos comparados

[↑ Glosario](../README.md) · [Todas las vistas](README.md)

![Glosario del programa: conceptos y vistas de consulta](../../site/assets/program/glosario.svg)

> **Material de estudio, no es fuente.** Las definiciones resumen lo que enseñan las clases; para citar o decidir, abre la entrada y las fuentes que enlaza. No se afirma revisión humana independiente.

30 comparaciones con definiciones, diferencia fundamental, cuándo usar y cuándo no usar cada concepto, ejemplo, errores habituales y las clases donde se estudian. Las fuentes primarias de cada afirmación están en la sección «Fuentes» de las clases enlazadas.

## Biblioteca, framework, SDK y plataforma

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| [Biblioteca](../entradas/b/biblioteca.md) | Código reutilizable que tu programa llama cuando lo decide; tú controlas el flujo. | Cuando necesitas una capacidad concreta (parsear, calcular, formatear) sin ceder la estructura de la aplicación. | Cuando necesitas imponer una estructura común a muchos equipos: una biblioteca no la impone. |
| Framework | Estructura que llama a tu código en puntos de extensión definidos (inversión de control). | Cuando varios equipos construyen el mismo tipo de aplicación y conviene una forma única de hacerlo. | Cuando el problema es pequeño o no encaja con la forma que el framework impone: terminas peleando contra él. |
| SDK | Conjunto de herramientas, bibliotecas y documentación para construir contra una plataforma o un servicio concreto. | Cuando consumes un servicio de terceros y quieres un cliente tipado, autenticación y manejo de errores ya resueltos. | Cuando el contrato del servicio es simple y estable: llamar a la API directamente evita una dependencia más. |
| [Plataforma](../entradas/p/plataforma.md) | Entorno que ofrece capacidades gestionadas (ejecución, datos, identidad) sobre el que otros construyen y que impone sus propias reglas de operación. | Cuando quieres delegar operación y escalado a cambio de aceptar sus límites. | Cuando los límites de la plataforma chocan con requisitos que no puedes ceder (latencia, soberanía de datos, portabilidad). |

**Diferencia fundamental.** Se distinguen por quién controla el flujo y qué se compromete al adoptarlos: la biblioteca se llama, el framework llama, el SDK es un conjunto de acceso a un servicio y la plataforma es un entorno que además opera. Cuanto más a la derecha, mayor el acoplamiento y el costo de salir.

**Ejemplo.** Una aplicación usa una biblioteca de fechas (la llama), un framework web (que invoca sus controladores), el SDK del proveedor de pagos (para hablar con su API) y una plataforma gestionada que la ejecuta.

**Errores habituales.**

- Llamar «framework» a toda dependencia grande: lo que lo define es que invierte el control, no el tamaño.
- Adoptar un SDK sin medir cuánto lo expone tu dominio: cada llamada directa es un punto de acoplamiento al proveedor.

**Clases donde se estudian.** [SE-P09-C001](../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c001-biblioteca-framework-runtime-plataforma-y-sdk/README.md) (Biblioteca, framework, runtime, plataforma y SDK)

## Proceso e hilo

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| [Proceso](../entradas/p/proceso.md) | Programa en ejecución con su propio espacio de memoria y recursos del sistema operativo. | Cuando necesitas aislamiento: un fallo o una fuga no debe afectar a otros trabajos. | Cuando las tareas comparten muchos datos y el costo de comunicarlas entre procesos domina. |
| [Hilo](../entradas/h/hilo.md) | Línea de ejecución dentro de un proceso que comparte la memoria de ese proceso con los demás hilos. | Cuando varias tareas trabajan sobre los mismos datos y el costo de crearlas debe ser bajo. | Cuando el estado compartido no se puede proteger con disciplina: aparecen carreras de datos difíciles de reproducir. |

**Diferencia fundamental.** La diferencia fundamental es la memoria: los procesos están aislados y se comunican con mecanismos explícitos; los hilos comparten memoria y por eso son baratos pero exigen sincronización.

**Ejemplo.** Un navegador abre un proceso por pestaña para que una página colgada no arrastre a las demás, y dentro de cada proceso usa varios hilos para pintar y ejecutar scripts.

**Errores habituales.**

- Suponer que más hilos siempre aceleran: con trabajo ligado a CPU y un único núcleo, solo añaden cambios de contexto.
- Creer que los procesos no pueden compartir datos: pueden, pero mediante memoria compartida explícita, tuberías o sockets.

**Clases donde se estudian.** [SE-P01-C007](../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c007-procesos-hilos-interrupciones-y-entrada-salida/README.md) (Procesos, hilos, interrupciones y entrada/salida), [SE-P02-C004](../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c004-procesos-senales-servicios-y-tareas-programadas/README.md) (Procesos, señales, servicios y tareas programadas)

## Concurrencia, paralelismo y asincronía

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| [Concurrencia](../entradas/c/concurrencia.md) | Estructurar un programa como tareas que progresan de forma intercalada, aunque no corran al mismo instante. | Cuando hay esperas (red, disco) que se pueden solapar con otro trabajo. | Cuando el orden estricto es el requisito y las tareas dependen unas de otras. |
| [Paralelismo](../entradas/p/paralelismo.md) | Ejecutar varias tareas realmente a la vez en varios núcleos o máquinas. | Cuando el trabajo es divisible y limitado por CPU. | Cuando la coordinación cuesta más que el cálculo que se reparte. |
| Asincronía | Estilo en el que una operación se inicia y su resultado se atiende después, sin bloquear a quien la pidió. | Cuando la espera de entrada y salida domina y hay muchas operaciones en vuelo. | Cuando el flujo lineal es más claro y no hay espera que solapar. |

**Diferencia fundamental.** La concurrencia trata de estructura (varias cosas en progreso), el paralelismo de ejecución simultánea y la asincronía de no bloquear mientras se espera. Pueden darse por separado.

**Ejemplo.** Un servidor de un solo hilo con E/S asíncrona atiende miles de conexiones de forma concurrente sin paralelismo; un cálculo matricial dividido en núcleos es paralelo aunque no tenga E/S.

**Errores habituales.**

- Usar los tres términos como sinónimos y diseñar para el equivocado.
- Esperar que la asincronía acelere trabajo ligado a CPU.

**Clases donde se estudian.** [SE-P32-C001](../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c001-concurrencia-paralelismo-y-asincronia/README.md) (Concurrencia, paralelismo y asincronía)

## Autenticación y autorización

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| [Autenticación](../entradas/a/autenticacion.md) | Comprobar quién es quien hace la petición. | Al inicio de una sesión o en cada llamada a una API, antes de decidir nada más. | Como único control: saber quién es no dice qué puede hacer. |
| [Autorización](../entradas/a/autorizacion.md) | Decidir qué puede hacer una identidad ya conocida sobre un recurso concreto. | En cada acceso a un recurso, con el mínimo privilegio necesario. | Basarla solo en la interfaz: si el servidor no la comprueba, ocultar un botón no protege nada. |

**Diferencia fundamental.** La autenticación responde «¿quién eres?» y la autorización «¿qué puedes hacer aquí?». La segunda depende de la primera, pero se evalúa por separado y en el servidor.

**Ejemplo.** Un usuario inicia sesión con su contraseña y segundo factor (autenticación); al pedir la factura de otro cliente, el servidor la rechaza porque no es suya (autorización).

**Errores habituales.**

- Confundir un token válido con permiso para todo: el token identifica, los permisos se comprueban aparte.
- No verificar la pertenencia del recurso, lo que permite leer datos ajenos cambiando un identificador.

**Clases donde se estudian.** [SE-P38-C002](../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c002-identidad-autenticacion-y-sesiones/README.md) (Identidad, autenticación y sesiones), [SE-P38-C003](../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c003-autorizacion-recursos-y-minimo-privilegio/README.md) (Autorización, recursos y mínimo privilegio), [SE-P20-C005](../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c005-autenticacion-autorizacion-y-contexto/README.md) (Autenticación, autorización y contexto)

## Contenedor y máquina virtual

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| [Contenedor](../entradas/c/contenedor.md) | Proceso aislado con su propio sistema de archivos y límites de recursos que comparte el núcleo del sistema anfitrión. | Para empaquetar y desplegar aplicaciones con arranque rápido y alta densidad. | Cuando necesitas aislamiento fuerte entre cargas que no confían entre sí sin una capa adicional. |
| [Máquina virtual](../entradas/m/maquina-virtual.md) | Equipo completo emulado con su propio sistema operativo sobre un hipervisor. | Cuando necesitas otro sistema operativo o un aislamiento más fuerte. | Cuando el arranque lento y el consumo de recursos de cada instancia no se justifican. |

**Diferencia fundamental.** El contenedor aísla procesos sobre un núcleo compartido; la máquina virtual aísla equipos completos con su propio núcleo. Por eso el contenedor es más ligero y la máquina virtual, más aislada.

**Ejemplo.** Cien instancias de una API caben en un servidor como contenedores; una carga de terceros no confiable se ejecuta en una microVM para ganar aislamiento sin perder demasiada densidad.

**Errores habituales.**

- Tratar al contenedor como frontera de seguridad equivalente a una máquina virtual.
- Pensar que un contenedor incluye otro sistema operativo: comparte el núcleo del anfitrión.

**Clases donde se estudian.** [SE-P33-C002](../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c002-maquinas-virtuales-contenedores-y-aislamiento/README.md) (Máquinas virtuales, contenedores y aislamiento), [SE-P23-C006](../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c006-contenedores-microvm-y-sandboxes/README.md) (Contenedores, microVM y sandboxes)

## Escalabilidad y elasticidad

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| Escalabilidad | Capacidad de un sistema de sostener más carga al añadir recursos sin rediseñarlo. | Como propiedad de diseño: ¿qué parte limita el crecimiento y cómo se reparte? | Como etiqueta sin medir: sin una curva de carga contra recursos no es un dato. |
| Elasticidad | Capacidad de ajustar los recursos automáticamente a la demanda, hacia arriba y hacia abajo. | Cuando la carga varía y se paga por uso. | Cuando la carga es estable o el arranque tarda más que el pico: el ajuste llega tarde. |

**Diferencia fundamental.** La escalabilidad dice que se puede crecer; la elasticidad, que se crece y se encoge solo y a tiempo. Un sistema puede ser escalable sin ser elástico.

**Ejemplo.** Una base de datos particionada escala añadiendo nodos manualmente; un grupo de instancias que se duplica en el pico y se reduce de noche es elástico.

**Errores habituales.**

- Suponer que el escalado automático arregla un cuello de botella que no es horizontal, como una base de datos única.
- Ignorar el costo: elasticidad sin límites puede multiplicar la factura.

**Clases donde se estudian.** [SE-P33-C008](../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c008-escalado-capacidad-y-costos/README.md) (Escalado, capacidad y costos)

## Disponibilidad, durabilidad y recuperación

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| [Disponibilidad](../entradas/d/disponibilidad.md) | Fracción del tiempo en que el servicio responde correctamente. | Para fijar objetivos de servicio y presupuestos de error. | Como sustituto de la durabilidad: un servicio puede estar disponible y haber perdido datos. |
| [Durabilidad](../entradas/d/durabilidad.md) | Probabilidad de que un dato confirmado siga existiendo y sea legible más tarde. | Para decidir réplicas, copias y verificación de integridad. | Confundirla con tener una copia en el mismo fallo: dos réplicas en el mismo disco no aportan nada. |
| [Recuperación](../entradas/r/recuperacion.md) | Capacidad de volver a un estado de servicio aceptable tras una falla, medida por el tiempo (RTO) y la pérdida de datos tolerada (RPO). | Para dimensionar copias y ensayos de restauración. | Darla por buena sin haber restaurado nunca de verdad. |

**Diferencia fundamental.** La disponibilidad mide si responde, la durabilidad si los datos sobreviven y la recuperación cuánto cuesta volver tras una falla. Un diseño puede ser fuerte en una y débil en otra.

**Ejemplo.** Un servicio con 99,99 % de disponibilidad que confirma escrituras en memoria y cae pierde datos: disponible pero no durable.

**Errores habituales.**

- Prometer «cuatro nueves» sin definir qué cuenta como caída.
- Tener copias de seguridad que nunca se han restaurado.

**Clases donde se estudian.** [SE-P36-C008](../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c008-disponibilidad-durabilidad-y-recuperacion/README.md) (Disponibilidad, durabilidad y recuperación), [SE-P41-C010](../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c010-continuidad-disaster-recovery-y-ejercicios/README.md) (Continuidad, disaster recovery y ejercicios)

## Cohesión y acoplamiento

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| [Cohesión](../entradas/c/cohesion.md) | Grado en que las partes de un módulo trabajan por un mismo propósito. | Como criterio para decidir qué va junto: lo que cambia por la misma razón. | Perseguirla hasta fragmentar un módulo en piezas que ya nadie entiende por separado. |
| [Acoplamiento](../entradas/a/acoplamiento.md) | Grado en que un módulo depende de los detalles de otro. | Para medir cuánto cuesta cambiar una pieza sin tocar las demás. | Eliminarlo por completo: sin dependencias el sistema no hace nada; se trata de que sean explícitas y estrechas. |

**Diferencia fundamental.** La cohesión mira hacia dentro del módulo y el acoplamiento hacia fuera. Un buen diseño busca alta cohesión y acoplamiento bajo y explícito.

**Ejemplo.** Un módulo de facturación que solo factura y expone una interfaz pequeña es cohesivo y poco acoplado; uno que lee tablas de otro módulo directamente está acoplado a su esquema.

**Errores habituales.**

- Medir el acoplamiento solo por importaciones, sin ver el acoplamiento por datos compartidos.
- Separar por capas técnicas en lugar de por razones de cambio.

**Clases donde se estudian.** [SE-P25-C001](../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c001-cohesion-acoplamiento-y-encapsulacion/README.md) (Cohesión, acoplamiento y encapsulación)

## Integración continua, entrega continua y despliegue continuo

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| [Integración continua](../entradas/i/integracion-continua.md) | Integrar cambios pequeños a la rama principal con frecuencia y validarlos con compilación y pruebas automáticas. | Siempre que varias personas cambien el mismo código. | Reducirla a «tener un servidor de compilación»: sin integrar a menudo no hay integración continua. |
| [Entrega continua](../entradas/e/entrega-continua.md) | Mantener cada cambio aprobado listo para publicarse, con la decisión de publicar en manos humanas. | Cuando el negocio decide el momento de lanzar. | Si no hay pruebas ni despliegue automáticos que hagan creíble que todo está listo. |
| [Despliegue continuo](../entradas/d/despliegue-continuo.md) | Publicar automáticamente a producción cada cambio que pasa todas las comprobaciones. | Cuando hay pruebas confiables, indicadores en producción y reversión rápida. | Cuando una publicación exige aprobación regulatoria o coordinación que no se puede automatizar. |

**Diferencia fundamental.** Los tres son escalones: integrar con frecuencia, tener siempre un artefacto publicable y publicarlo sin intervención. Cada escalón exige confianza en el anterior.

**Ejemplo.** Un equipo integra varias veces al día (integración), cada integración genera una versión desplegable (entrega) y una regla publica sola las que pasan todos los controles (despliegue).

**Errores habituales.**

- Decir que se hace CI/CD porque hay un flujo de trabajo, aunque las ramas vivan semanas.
- Automatizar el despliegue sin automatizar la reversión.

**Clases donde se estudian.** [SE-P40-C001](../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c001-integracion-continua-y-feedback-temprano/README.md) (Integración continua y feedback temprano), [SE-P40-C005](../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c005-entrega-y-despliegue-continuos/README.md) (Entrega y despliegue continuos)

## SLI, SLO y SLA

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| SLI | Indicador medido del comportamiento del servicio, por ejemplo la proporción de peticiones correctas. | Para tener un número que refleje la experiencia de quien usa el servicio. | Elegir lo fácil de medir (CPU) en lugar de lo que el usuario nota. |
| SLO | Objetivo interno sobre un SLI durante una ventana, por ejemplo 99,9 % en 30 días. | Para decidir cuándo priorizar fiabilidad frente a funcionalidades mediante el presupuesto de error. | Fijarlo en 100 %: elimina el margen para cambiar y no es alcanzable. |
| SLA | Acuerdo con el cliente que fija consecuencias, como créditos, si no se cumple un nivel de servicio. | Cuando hay una relación contractual. | Usarlo como objetivo interno: debe ser menos exigente que el SLO. |

**Diferencia fundamental.** El SLI es la medición, el SLO la meta interna y el SLA el compromiso contractual con consecuencias. El SLO se fija por encima del SLA para reaccionar antes de incumplirlo.

**Ejemplo.** El SLI es el porcentaje de peticiones con respuesta correcta en menos de 300 ms; el SLO, 99,5 % mensual; el SLA con el cliente, 99 % con crédito si no se cumple.

**Errores habituales.**

- Usar «SLA» para todo objetivo de servicio.
- Definir un SLO sin ventana ni método de medición.

**Clases donde se estudian.** [SE-P41-C005](../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c005-sli-slo-sla-y-presupuestos-de-error/README.md) (SLI, SLO, SLA y presupuestos de error)

## ETL, ELT y captura de cambios

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| ETL | Extraer, transformar fuera del destino y cargar el resultado ya transformado. | Cuando el destino no debe recibir datos crudos (privacidad, formato) o no tiene capacidad de cómputo. | Cuando perder el dato original impide reprocesar con nuevas reglas. |
| ELT | Extraer, cargar el dato crudo en el destino y transformarlo allí. | Cuando el almacén analítico tiene cómputo elástico y se quiere conservar el dato original. | Cuando el dato crudo contiene información que no puede almacenarse en el destino. |
| [Captura de cambios (CDC)](../entradas/c/captura-de-cambios.md) | Propagar las modificaciones de una base de datos leyendo su registro de cambios en lugar de consultar tablas completas. | Para sincronizar con baja latencia sin recargar todo. | Cuando el registro de cambios no ofrece las garantías de orden que necesitas. |

**Diferencia fundamental.** ETL y ELT se distinguen por dónde ocurre la transformación; la captura de cambios resuelve cómo se obtienen los datos, y puede alimentar a cualquiera de los dos.

**Ejemplo.** Un flujo CDC copia cada cambio de pedidos al almacén (ELT) y allí se calculan las tablas de reporte; el flujo de nóminas, en cambio, anonimiza antes de cargar (ETL).

**Errores habituales.**

- Considerar ELT una moda y descartar ETL cuando hay requisitos de privacidad.
- Creer que CDC elimina la necesidad de tratar duplicados y reordenamientos.

**Clases donde se estudian.** [SE-P31-C006](../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c006-cdc-etl-elt-y-sincronizacion/README.md) (CDC, ETL, ELT y sincronización), [SE-P30-C002](../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c002-ingesta-batch-y-streaming/README.md) (Ingesta batch y streaming)

## Data warehouse, data lake y lakehouse

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| Data warehouse | Almacén analítico con esquema definido y datos curados para consulta. | Cuando hay preguntas de negocio estables y se necesita consistencia y rendimiento de consulta. | Cuando llegan datos sin estructura que aún no sabes cómo modelar. |
| Data lake | Repositorio de datos en su formato original, barato y flexible, con el esquema aplicado al leer. | Cuando se quiere conservar datos variados para usos futuros. | Sin catálogo ni gobierno: se convierte en un pantano de datos. |
| [Lakehouse](../entradas/l/lakehouse.md) | Arquitectura que añade a un lago formatos de tabla transaccionales y esquema para consultar como un almacén. | Cuando quieres un solo almacenamiento para análisis y aprendizaje automático. | Si el equipo no puede operar la complejidad de los formatos de tabla y sus metadatos. |

**Diferencia fundamental.** Se ordenan por cuánto esquema y garantía imponen: el almacén al escribir, el lago al leer y el lakehouse intenta ofrecer ambas cosas sobre almacenamiento abierto.

**Ejemplo.** Los pedidos limpios van a un almacén para los informes; los registros de clics se guardan crudos en un lago; un lakehouse permite que ambos conviven con transacciones sobre los mismos ficheros.

**Errores habituales.**

- Cargarlo todo en un lago sin catálogo.
- Tratar el lakehouse como un producto y no como una arquitectura con costos de operación.

**Clases donde se estudian.** [SE-P30-C008](../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c008-warehouse-lake-lakehouse-y-formatos-columnares/README.md) (Warehouse, lake, lakehouse y formatos columnares)

## Bot, flujo de trabajo y agente

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| Flujo de trabajo (workflow) | Secuencia de pasos con modelos y herramientas cuyo camino está decidido por código. | Cuando el problema tiene pasos conocidos y se quiere previsibilidad. | Cuando el camino depende de lo que se descubra por el camino. |
| [Agente](../entradas/a/agente.md) | Sistema en el que el modelo decide qué herramienta usar y cuándo parar, en un bucle con observaciones del entorno. | Cuando el problema es abierto y el valor compensa la menor previsibilidad. | Cuando un flujo fijo resuelve el caso: el agente añade costo, latencia y riesgo. |
| Bot | Programa automatizado que responde a mensajes o eventos con reglas o con un modelo, sin necesariamente decidir su propio plan. | Para tareas acotadas de atención o automatización. | Llamarlo agente sin que decida pasos ni herramientas. |

**Diferencia fundamental.** La frontera es quién decide el camino: en el flujo lo decide el código, en el agente el modelo. «Bot» describe un canal o una automatización y no implica autonomía.

**Ejemplo.** Un flujo clasifica un correo y lo enruta con reglas; un agente de soporte decide si consultar el pedido, reembolsar o escalar, según lo que encuentra.

**Errores habituales.**

- Construir un agente cuando un flujo bastaba.
- Dar permisos amplios a un agente sin límites de herramientas ni aprobación humana.

**Clases donde se estudian.** [SE-P47-C005](../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c005-agentes-herramientas-permisos-y-limites-de-autoridad/README.md) (Agentes, herramientas, permisos y límites de autoridad), [SE-P49-C001](../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c001-workflows-frente-a-agentes-cuando-no-usar-un-agente/README.md) (Workflows frente a agentes: cuándo no usar un agente)

## RAG y ajuste fino

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| RAG (generación aumentada por recuperación) | Recuperar documentos relevantes en tiempo de consulta y ofrecerlos al modelo como contexto. | Cuando el conocimiento cambia o debe citarse y controlarse el acceso. | Cuando el problema es de estilo o de comportamiento y no de falta de información. |
| [Ajuste fino](../entradas/a/ajuste-fino.md) | Entrenar un modelo ya preentrenado con ejemplos propios para modificar su comportamiento. | Para fijar formato, tono o una tarea estrecha con datos de calidad. | Para «enseñarle» hechos que cambian: es caro de actualizar y no ofrece citas. |

**Diferencia fundamental.** RAG aporta conocimiento en la consulta; el ajuste fino modifica el comportamiento del modelo. Se pueden combinar, pero resuelven problemas distintos.

**Ejemplo.** Un asistente que responde sobre políticas internas usa RAG para citar la versión vigente; uno que debe responder siempre en un formato JSON estricto puede beneficiarse de ajuste fino.

**Errores habituales.**

- Ajustar finamente para incorporar datos que cambian cada semana.
- Usar RAG sin evaluar la recuperación: un mal contexto produce respuestas confiadas y erróneas.

**Clases donde se estudian.** [SE-P49-C006](../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c006-embeddings-recuperacion-y-agentic-rag/README.md) (Embeddings, recuperación y agentic RAG), [SE-P50-C005](../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c005-ajuste-fino-adaptacion-y-costo/README.md) (Ajuste fino, adaptación y costo)

## MCP y API

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| API | Contrato por el que un programa ofrece capacidades a otros programas, pensado para quien lo integra. | Para integrar sistemas con un contrato estable. | Esperar que un agente la use bien sin descripciones, límites y permisos adaptados. |
| MCP (Model Context Protocol) | Protocolo abierto para exponer herramientas, recursos y prompts a aplicaciones con modelos de forma uniforme. | Cuando varias aplicaciones con agentes necesitan descubrir y usar las mismas capacidades. | Cuando una integración directa y fija es más simple, o sin tratar sus servidores como una frontera de confianza. |

**Diferencia fundamental.** Una API es el contrato de un servicio; MCP es una convención para que los modelos descubran y llamen herramientas, que a menudo se apoya en APIs. MCP no sustituye la seguridad de la API que envuelve.

**Ejemplo.** Un servidor MCP envuelve la API de incidencias y publica «buscar» y «crear» como herramientas con permisos; el agente las descubre sin integración a medida.

**Errores habituales.**

- Suponer que un servidor MCP es de confianza por el hecho de serlo.
- Exponer todas las operaciones de la API sin filtrar las destructivas.

**Clases donde se estudian.** [SE-P47-C007](../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c007-mcp-recursos-prompts-tools-y-confianza/README.md) (MCP, recursos, prompts, tools y confianza), [SE-P49-C007](../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c007-interoperabilidad-entre-agentes-mcp-y-a2a/README.md) (Interoperabilidad entre agentes: MCP y A2A)

## TDD, BDD y DDD

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| TDD | Escribir una prueba que falla, hacer que pase con lo mínimo y refactorizar, en ciclos cortos. | Para guiar el diseño de unidades pequeñas con retroalimentación inmediata. | Como sustituto del descubrimiento de requisitos. |
| BDD | Describir el comportamiento con ejemplos en lenguaje compartido entre negocio y equipo, que además se ejecutan. | Cuando el desacuerdo está en qué debe hacer el sistema. | Si nadie del negocio participa: queda como pruebas con sintaxis incómoda. |
| DDD | Modelar el software a partir del dominio con un lenguaje ubicuo y contextos delimitados. | Cuando la complejidad está en el negocio y no en la tecnología. | En dominios simples: el ceremonial supera al beneficio. |

**Diferencia fundamental.** TDD es una disciplina de programación guiada por pruebas, BDD una práctica de conversación y ejemplos y DDD un enfoque de modelado. Se complementan, pero responden a preguntas distintas.

**Ejemplo.** Un equipo modela el dominio de seguros con DDD, acuerda reglas con ejemplos BDD y las implementa con ciclos TDD.

**Errores habituales.**

- Pensar que BDD es una herramienta (Gherkin) y no una conversación.
- Aplicar DDD táctico (agregados, repositorios) sin haber definido el lenguaje y los contextos.

**Clases donde se estudian.** [SE-P45-C002](../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c002-tdd-ciclo-rojo-verde-refactor-y-diseno-emergente/README.md) (TDD: ciclo rojo-verde-refactor y diseño emergente), [SE-P45-C004](../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c004-bdd-ejemplos-conversacion-y-lenguaje-compartido/README.md) (BDD: ejemplos, conversación y lenguaje compartido), [SE-P45-C006](../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c006-ddd-como-lenguaje-ubicuo-y-contexto-para-agentes/README.md) (DDD como lenguaje ubicuo y contexto para agentes)

## Arquitectura empresarial, de soluciones y de software

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| [Arquitectura empresarial](../entradas/a/arquitectura-empresarial.md) | Describe cómo estrategia, capacidades, procesos, datos, aplicaciones y tecnología de toda una organización se alinean y evolucionan. | Para decidir portafolio, estándares y transformación a nivel organización. | Como sustituto del diseño de una solución concreta. |
| Arquitectura de soluciones | Diseña cómo una solución concreta cumple un requisito de negocio dentro de las restricciones de la organización. | Para una iniciativa que cruza sistemas, equipos y proveedores. | Ocupar el lugar del diseño interno detallado de cada componente. |
| Arquitectura de software | Organiza la estructura interna de un sistema: componentes, relaciones y decisiones que determinan sus atributos de calidad. | Para fijar fronteras y compromisos dentro de un sistema o producto. | Confundirla con un diagrama: es el conjunto de decisiones difíciles de cambiar. |

**Diferencia fundamental.** Cambia el alcance y el horizonte: la empresarial mira la organización y el largo plazo, la de soluciones una iniciativa y la de software la estructura interna de un sistema.

**Ejemplo.** La empresarial define que pagos será una capacidad única; la de soluciones diseña cómo integrarla en un lanzamiento; la de software decide cómo se estructura el servicio de pagos.

**Errores habituales.**

- Asignar a una sola persona los tres niveles sin distinguir sus decisiones.
- Producir documentos de arquitectura empresarial sin conexión con lo que se construye.

**Clases donde se estudian.** [SE-P51-C001](../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md) (Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades), [SE-P27-C001](../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c001-drivers-restricciones-y-atributos-de-arquitectura/README.md) (Drivers, restricciones y atributos de arquitectura), [SE-P27-C009](../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c009-trade-offs-adr-y-evaluacion-de-alternativas/README.md) (Trade-offs, ADR y evaluación de alternativas)

## Docker (contenedores) y Kubernetes (orquestación)

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| Docker | Herramienta y formato para construir y ejecutar imágenes de contenedores en una máquina. | Para empaquetar una aplicación y reproducir su entorno. | Como plataforma de producción a escala por sí sola. |
| Kubernetes | Sistema que orquesta contenedores en un clúster: los programa, reinicia, escala y conecta según un estado deseado. | Cuando hay muchos servicios y necesitas reconciliación continua, descubrimiento y despliegues progresivos. | Para pocas aplicaciones: el costo operativo puede superar el beneficio. |

**Diferencia fundamental.** Docker empaqueta y ejecuta un contenedor; Kubernetes decide dónde y cuántos correr y los mantiene en el estado declarado. No compiten: el segundo ejecuta contenedores que se construyen con el primero u otro formato compatible.

**Ejemplo.** Se construye la imagen con un Dockerfile y se declara en Kubernetes que deben existir tres réplicas; si una cae, el clúster la reemplaza.

**Errores habituales.**

- Pensar que Kubernetes reemplaza a las imágenes.
- Adoptar orquestación antes de que existan pruebas, observabilidad y despliegue automatizado.

**Clases donde se estudian.** [SE-P33-C002](../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c002-maquinas-virtuales-contenedores-y-aislamiento/README.md) (Máquinas virtuales, contenedores y aislamiento), [SE-P33-C003](../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c003-orquestacion-y-scheduling/README.md) (Orquestación y scheduling)

## Monolito, monolito modular y microservicios

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| [Monolito](../entradas/m/monolito.md) | Aplicación que se despliega como una sola unidad. | Cuando el equipo es pequeño y el dominio aún se está descubriendo. | Cuando el despliegue único frena a varios equipos independientes. |
| [Monolito modular](../entradas/m/monolito-modular.md) | Monolito con módulos de fronteras estrictas que se podrían separar después. | Para ganar límites claros sin pagar el costo de la distribución. | Si las fronteras no se hacen cumplir: se degrada en una masa de barro. |
| [Microservicios](../entradas/m/microservicio.md) | Servicios pequeños, desplegables de forma independiente y organizados en torno a capacidades de negocio. | Cuando hay equipos autónomos y necesidades de escalado o despliegue distintas. | Cuando no se dominan la observabilidad, los contratos y el manejo de fallos parciales. |

**Diferencia fundamental.** Cambia la unidad de despliegue y el costo de coordinación: el monolito comparte proceso y base, los microservicios intercambian la simplicidad local por la autonomía a costa de complejidad distribuida.

**Ejemplo.** Una tienda empieza como monolito modular; solo pagos, con requisitos de seguridad propios, se extrae como servicio.

**Errores habituales.**

- Distribuir un diseño mal delimitado y obtener un monolito distribuido.
- Elegir microservicios por moda y no por una restricción real.

**Clases donde se estudian.** [SE-P27-C003](../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c003-monolito-modular-monolith-y-servicios/README.md) (Monolito, modular monolith y servicios), [SE-P28-C004](../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md) (Microservicios y sus costes reales)

## Integración síncrona y asíncrona

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| Integración síncrona | El emisor espera la respuesta del receptor antes de continuar. | Cuando el resultado es necesario de inmediato y el receptor es fiable y rápido. | Cuando una caída o lentitud del receptor no debe detener al emisor. |
| Integración asíncrona | El emisor deja un mensaje o evento y continúa; el receptor lo procesa cuando puede. | Para absorber picos, desacoplar disponibilidad y repartir trabajo. | Cuando el emisor necesita la respuesta ya o el flujo exige garantías de orden difíciles de dar. |

**Diferencia fundamental.** La síncrona acopla en el tiempo y devuelve un resultado; la asíncrona lo desacopla y traslada la complejidad a la entrega, el orden, la duplicación y la consistencia eventual.

**Ejemplo.** Validar una tarjeta antes de confirmar un pago es síncrono; enviar el recibo por correo se encola de forma asíncrona.

**Errores habituales.**

- Hacer asíncrono lo que el usuario espera ver terminado y no informar del estado.
- Ignorar la duplicación de mensajes y no diseñar consumidores idempotentes.

**Clases donde se estudian.** [SE-P31-C001](../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c001-integracion-sincrona-y-asincrona/README.md) (Integración síncrona y asíncrona), [SE-P31-C004](../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c004-entrega-orden-duplicacion-y-semanticas/README.md) (Entrega, orden, duplicación y semánticas)

## Consistencia fuerte y consistencia eventual

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| Consistencia fuerte | Toda lectura ve la última escritura confirmada, como si hubiera una sola copia. | Cuando un dato desactualizado causa daño: saldos, inventario crítico. | Cuando la latencia entre regiones o la disponibilidad durante particiones pesan más. |
| [Consistencia eventual](../entradas/c/consistencia-eventual.md) | Si dejan de llegar escrituras, todas las copias convergen al mismo valor, pero las lecturas intermedias pueden ser antiguas. | Cuando la disponibilidad y la baja latencia importan y el desfase es tolerable. | Cuando una lectura antigua provoca decisiones incorrectas e irreversibles. |

**Diferencia fundamental.** Es un intercambio entre garantía de lectura, latencia y disponibilidad ante particiones: la fuerte coordina antes de responder, la eventual responde ya y reconcilia después.

**Ejemplo.** Un contador de «me gusta» puede ser eventual; el saldo de una cuenta que se debita exige una lectura consistente.

**Errores habituales.**

- Dar por eventual lo que la regla de negocio exige exacto.
- No diseñar la reconciliación de conflictos entre copias.

**Clases donde se estudian.** [SE-P32-C006](../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c006-consistencia-disponibilidad-y-particiones/README.md) (Consistencia, disponibilidad y particiones), [SE-P29-C008](../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c008-caches-y-consistencia-entre-capas/README.md) (Cachés y consistencia entre capas)

## Dobles de prueba: mock, stub, fake y espía

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| Stub | Doble que devuelve respuestas predefinidas para que la prueba controle las entradas del código bajo prueba. | Cuando solo importa qué devuelve la dependencia. | Si la prueba debe verificar cómo se usó la dependencia. |
| [Mock](../entradas/s/simulado.md) | Doble con expectativas sobre las llamadas que recibe; la prueba falla si no se cumplen. | Cuando la interacción es el comportamiento observable. | Para verificar detalles internos que cambiarán con una refactorización. |
| [Fake](../entradas/f/fake.md) | Implementación simplificada que funciona de verdad, como una base de datos en memoria. | Cuando necesitas comportamiento realista sin el costo de la dependencia real. | Si diverge del real y nadie lo contrasta con él. |

**Diferencia fundamental.** Se distinguen por lo que la prueba comprueba: el stub alimenta entradas, el mock verifica interacciones y el fake sustituye con una implementación liviana. En el uso diario se llama «mock» a todos, pero no son equivalentes.

**Ejemplo.** Un stub fija que el servicio de tarifas devuelve 10; un mock comprueba que se llamó una sola vez a enviar-correo; un fake repositorio en memoria sirve para flujos completos.

**Errores habituales.**

- Usar mocks para todo y acoplar las pruebas a la implementación.
- No tener pruebas de contrato que mantengan al fake alineado con la dependencia real.

**Clases donde se estudian.** [SE-P35-C007](../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c007-dobles-virtualizacion-y-entornos-de-prueba/README.md) (Dobles, virtualización y entornos de prueba), [SE-P35-C003](../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c003-integracion-componentes-y-contratos/README.md) (Integración, componentes y contratos)

## Pruebas unitarias, de integración y de extremo a extremo

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| [Prueba unitaria](../entradas/p/prueba-unitaria.md) | Comprueba una unidad pequeña de comportamiento de forma rápida y aislada. | Para lógica con reglas y casos límite. | Para verificar integración con sistemas externos. |
| [Prueba de integración](../entradas/p/prueba-de-integracion.md) | Comprueba que componentes reales trabajan juntos a través de sus fronteras. | Para detectar fallos de contrato, configuración y persistencia. | Como único medio de cubrir la lógica fina: son más lentas y difíciles de diagnosticar. |
| Prueba de extremo a extremo | Recorre un flujo completo como lo haría quien usa el sistema. | Para pocos recorridos críticos. | Como mayoría de la suite: son lentas y propensas a inestabilidad. |

**Diferencia fundamental.** Cambia el alcance y el costo: cuanto más amplia la prueba, más confianza de que el conjunto funciona y más lenta y frágil es. Una estrategia combina pocas amplias y muchas pequeñas según el riesgo.

**Ejemplo.** Se prueba el cálculo de descuentos con unitarias, la persistencia del pedido con una de integración y la compra completa con un único recorrido de extremo a extremo.

**Errores habituales.**

- Cubrirlo todo con pruebas de extremo a extremo.
- Decidir la proporción por una regla fija en lugar de por riesgo.

**Clases donde se estudian.** [SE-P35-C002](../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c002-pruebas-unitarias-y-diseno-testable/README.md) (Pruebas unitarias y diseño testable), [SE-P35-C003](../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c003-integracion-componentes-y-contratos/README.md) (Integración, componentes y contratos), [SE-P35-C004](../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c004-end-to-end-aceptacion-y-recorridos-criticos/README.md) (End-to-end, aceptación y recorridos críticos)

## Canary y blue-green

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| [Canary](../entradas/e/escalon-de-trafico.md) | Enviar la nueva versión a una fracción pequeña del tráfico y ampliarla si los indicadores son buenos. | Cuando quieres limitar el radio de impacto y detectar problemas con datos reales. | Si no puedes comparar versiones con indicadores fiables. |
| [Blue-green](../entradas/b/blue-green.md) | Mantener dos entornos completos y cambiar todo el tráfico del antiguo al nuevo de una vez. | Cuando necesitas conmutación y reversión casi instantáneas. | Si duplicar el entorno es caro o la base de datos no admite dos versiones. |

**Diferencia fundamental.** El canary reparte el riesgo de forma gradual; blue-green cambia en bloque y conserva el entorno anterior para revertir rápido.

**Ejemplo.** Un cambio de precios se prueba con 5 % del tráfico (canary); una migración de versión del runtime se conmuta entre entornos (blue-green).

**Errores habituales.**

- Hacer canary sin criterios de parada definidos antes.
- Olvidar que las migraciones de datos deben ser compatibles con ambas versiones.

**Clases donde se estudian.** [SE-P39-C008](../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c008-canary-blue-green-y-rollback/README.md) (Canary, blue-green y rollback), [SE-P39-C007](../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c007-feature-flags-y-entrega-progresiva/README.md) (Feature flags y entrega progresiva)

## ADR y RFC

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| ADR (registro de decisión de arquitectura) | Documento breve que registra una decisión tomada, su contexto, alternativas y consecuencias. | Para dejar constancia de por qué se eligió algo, de modo que se pueda revisar después. | Como espacio de debate: el debate ocurre antes. |
| RFC (solicitud de comentarios) | Propuesta que se circula para recibir críticas antes de decidir. | Cuando el cambio afecta a varios equipos y conviene recoger objeciones. | Para decisiones locales y reversibles. |

**Diferencia fundamental.** El RFC es una propuesta abierta que busca opinión; el ADR registra la decisión final. Un RFC puede terminar en uno o varios ADR.

**Ejemplo.** Un RFC propone migrar a mensajería asíncrona; tras la discusión se registra un ADR con la decisión, las alternativas descartadas y sus consecuencias.

**Errores habituales.**

- Escribir el ADR después de olvidar el contexto.
- Tratar el RFC como trámite cuando la decisión ya está tomada.

**Clases donde se estudian.** [SE-P17-C004](../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c004-adrs-rfcs-y-registro-de-decisiones/README.md) (ADRs, RFCs y registro de decisiones), [SE-P27-C009](../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c009-trade-offs-adr-y-evaluacion-de-alternativas/README.md) (Trade-offs, ADR y evaluación de alternativas)

## Orquestación y coreografía en sagas

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| [Orquestación](../entradas/o/orquestacion.md) | Un coordinador central indica qué paso sigue y gestiona las compensaciones. | Cuando el flujo es complejo y se necesita visibilidad de su estado. | Si el coordinador se convierte en un punto único de lógica de todo el dominio. |
| [Coreografía](../entradas/c/coreografia.md) | Cada servicio reacciona a eventos y emite los suyos, sin coordinador. | Para flujos cortos con pocos participantes y mínimo acoplamiento. | Cuando el flujo crece y nadie puede ver el estado de extremo a extremo. |

**Diferencia fundamental.** La orquestación centraliza la decisión del siguiente paso; la coreografía la distribuye entre los participantes. La primera facilita la observabilidad y la segunda reduce el acoplamiento a un coordinador.

**Ejemplo.** Una reserva con pago, inventario y envío puede ser una saga orquestada que compensa si el pago falla; una notificación posterior puede reaccionar a un evento sin coordinador.

**Errores habituales.**

- Coreografiar flujos largos y perder la capacidad de saber en qué paso están.
- No diseñar compensaciones idempotentes.

**Clases donde se estudian.** [SE-P31-C005](../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c005-outbox-inbox-sagas-y-compensacion/README.md) (Outbox, inbox, sagas y compensación)

## Cifrado, hash y firma

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| Cifrado | Transformar datos con una clave para que solo quien tenga la clave adecuada pueda recuperarlos. | Para confidencialidad de datos en tránsito o en reposo. | Para verificar integridad por sí solo, sin autenticación del mensaje. |
| [Hash](../entradas/h/huella.md) | Resumen de tamaño fijo, determinista y no reversible de unos datos. | Para comprobar integridad, indexar o, con función específica y sal, guardar contraseñas. | Como cifrado: no se puede recuperar el original ni protege por sí mismo contra suplantación. |
| [Firma digital](../entradas/f/firma-digital.md) | Valor que prueba con criptografía de clave pública quién generó unos datos y que no se alteraron. | Para autenticidad e integridad de artefactos y mensajes. | Sin gestionar bien las claves: una firma vale lo que la custodia de la clave privada. |

**Diferencia fundamental.** El cifrado protege la confidencialidad, el hash resume para detectar cambios y la firma añade autoría comprobable. Resuelven propiedades distintas y suelen combinarse.

**Ejemplo.** Un instalador se publica con su hash para detectar corrupción, firmado para demostrar quién lo emitió, y se transfiere cifrado por la red.

**Errores habituales.**

- Guardar contraseñas con un hash rápido y sin sal.
- Pensar que un hash publicado junto al archivo prueba autenticidad: quien cambia el archivo puede cambiar el hash.

**Clases donde se estudian.** [SE-P38-C005](../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c005-criptografia-aplicada-y-gestion-de-claves/README.md) (Criptografía aplicada y gestión de claves), [SE-P39-C005](../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c005-firmas-checksums-y-verificacion/README.md) (Firmas, checksums y verificación)

## RPO y RTO

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| [RPO (objetivo de punto de recuperación)](../entradas/r/rpo-objetivo-de-punto-de-recuperacion.md) | Máxima cantidad de datos, medida en tiempo, que se acepta perder tras una falla. | Para fijar la frecuencia de copias o replicación. | Declararlo sin que la estrategia de copia lo permita. |
| [RTO (objetivo de tiempo de recuperación)](../entradas/r/rto-objetivo-de-tiempo-de-recuperacion.md) | Máximo tiempo aceptable para restablecer el servicio tras una falla. | Para dimensionar automatización, redundancia y ensayos. | Fijarlo sin haber medido un ejercicio real de recuperación. |

**Diferencia fundamental.** El RPO mira hacia atrás (cuánto dato se pierde) y el RTO hacia adelante (cuánto tarda volver). Se negocian con costos distintos y ambos se verifican con ejercicios.

**Ejemplo.** Con copias cada hora el RPO es de una hora; si restaurar y reconectar toma 40 minutos medidos en un ensayo, el RTO es de 40 minutos.

**Errores habituales.**

- Fijar cifras optimistas sin ensayo.
- Olvidar dependencias que no se recuperan al mismo ritmo.

**Clases donde se estudian.** [SE-P41-C010](../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c010-continuidad-disaster-recovery-y-ejercicios/README.md) (Continuidad, disaster recovery y ejercicios), [SE-P29-C009](../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c009-backups-restauracion-y-pruebas-de-recuperacion/README.md) (Backups, restauración y pruebas de recuperación)

## Latencia, rendimiento (throughput) y saturación

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| [Latencia](../entradas/l/latencia.md) | Tiempo que tarda una operación individual desde la petición hasta la respuesta. | Para medir la experiencia de cada petición, mejor con percentiles que con promedios. | Resumirla solo con el promedio: oculta las colas lentas. |
| [Throughput](../entradas/t/throughput.md) | Cantidad de trabajo completado por unidad de tiempo. | Para dimensionar capacidad. | Optimizarlo a costa de la latencia sin comprobar el objetivo del usuario. |
| [Saturación](../entradas/s/saturacion.md) | Grado en que un recurso está al límite de su capacidad y empieza a formar colas. | Para anticipar el punto donde la latencia se dispara. | Confundirla con utilización media: puede haber colas con una utilización media aceptable. |

**Diferencia fundamental.** La latencia es por operación, el throughput es agregado y la saturación explica por qué al acercarse al límite la primera crece mientras el segundo deja de aumentar.

**Ejemplo.** Un servicio atiende 1.000 peticiones por segundo con 80 ms de latencia mediana; al subir la carga cerca del límite el throughput se estanca y la latencia del percentil 99 se multiplica.

**Errores habituales.**

- Reportar promedios que ocultan la cola.
- Probar con una carga que no representa la mezcla real de peticiones.

**Clases donde se estudian.** [SE-P36-C004](../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c004-latencia-throughput-saturacion-y-capacidad/README.md) (Latencia, throughput, saturación y capacidad), [SE-P36-C003](../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c003-carga-estres-picos-y-endurance/README.md) (Carga, estrés, picos y endurance)

## Deuda técnica y defecto

| Concepto | Definición | Cuándo usarlo | Cuándo no |
|---|---|---|---|
| [Deuda técnica](../entradas/d/deuda-tecnica.md) | Decisión de diseño o implementación que ahorra esfuerzo hoy a cambio de un costo creciente de cambio mañana. | Como metáfora para decidir cuándo pagar, mantener o aceptar el interés. | Como etiqueta de cualquier código feo o de errores sin consecuencia de diseño. |
| [Defecto](../entradas/d/defecto.md) | Comportamiento del software que no cumple lo esperado. | Para registrar y corregir fallos observables. | Mezclarlo con deuda: un defecto se corrige; la deuda se gestiona con una decisión. |

**Diferencia fundamental.** El defecto es una desviación del comportamiento esperado; la deuda es un costo futuro de cambio. Una puede causar el otro, pero tienen tratamiento distinto.

**Ejemplo.** Duplicar una regla en dos módulos por plazo es deuda; que en uno de ellos se calcule mal el impuesto es el defecto que la deuda facilita.

**Errores habituales.**

- Llamar deuda a trabajo no hecho que debía hacerse.
- No medir el interés y tratar toda la deuda como urgente.

**Clases donde se estudian.** [SE-P25-C010](../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c010-deuda-tecnica-interes-y-opciones/README.md) (Deuda técnica, interés y opciones), [SE-P25-C006](../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c006-code-smells-y-diagnostico-contextual/README.md) (Code smells y diagnóstico contextual)
