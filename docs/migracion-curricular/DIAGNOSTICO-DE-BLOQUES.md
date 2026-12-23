# Diagnóstico de bloques: qué falta en cada tema y cuántas clases necesita

> Estado: **propuesta de trabajo, nada de lo que sigue está publicado como clase**. Los 52 bloques tienen hoy doce clases
> porque la migración (ADR-009) conservó el reparto heredado de `12 × parte`; esa uniformidad es un artefacto de la
> numeración antigua, no una decisión pedagógica. Este documento corrige el diagnóstico: cada bloque es un tema
> independiente y su tamaño debe salir de lo que hay que enseñar.

## Método

1. Se leyó el título de las doce clases de cada bloque y se contrastó con el alcance que anuncia el bloque.
2. Se buscó lo que un profesional espera encontrar en ese tema y no está (cuerpos de conocimiento como SWEBOK, normas citadas por el
   propio programa y la práctica corriente del oficio).
3. Se descartó añadir una clase si otro bloque ya la desarrolla; en ese caso se enlaza en vez de duplicar.
4. Cada propuesta se publicará como **clase completa** (estándar pedagógico: mecanismos, causas, ejemplos, límites, fuentes reales,
   figuras y práctica reproducible), un bloque por commit y solo con validación estructural y cualitativa. Hasta entonces la
   propuesta figura aquí y en el [ROADMAP](../../ROADMAP.md), no en los conteos.

Reglas de numeración (ADR-009, con la enmienda del 2026-12-23): el código local es el número de la clase en el orden pedagógico del bloque, sin
huecos. Al insertar clases, el taller y el proyecto siguen cerrando el bloque y sus códigos pasan a los últimos números
(`scripts/renumber_block.py`); el `uid` permanente y los alias `SE-nnn` no cambian.

## Resultado esperado por etapa

| Etapa | Bloques | Clases hoy | Clases nuevas propuestas | Clases resultantes |
| --- | ---: | ---: | ---: | ---: |
| A · Fundamentos de la profesión | 5 | 60 | 16 | 76 |
| B · Programación y construcción | 5 | 60 | 17 | 77 |
| C · Producto, requisitos y especificación | 8 | 96 | 24 | 120 |
| D · Superficies y formas de software | 7 | 84 | 22 | 106 |
| E · Diseño, arquitectura, datos e integración | 11 | 132 | 35 | 167 |
| F · Calidad, seguridad y entrega | 6 | 72 | 16 | 88 |
| G · Operación, evolución y liderazgo | 4 | 48 | 9 | 57 |
| H · Ingeniería de software nativa con IA | 6 | 72 | 15 | 87 |
| **Total** | **52** | **624** | **154** | **778** |

## Etapa A · Fundamentos de la profesión

| Bloque | Hoy | Falta | Propuesta (nuevas clases) | Quedaría |
| --- | ---: | --- | --- | ---: |
| 00 Ingeniería de software como profesión | 12 | Los dominios de aplicación y la relación con los cuerpos de conocimiento solo se mencionan de pasada | Dominios de software y qué cambia entre ellos; SWEBOK, ISO/IEC 12207 y 25010 como mapa de la disciplina | 14 |
| 01 Computadores y representación de información | 12 | No hay lógica digital, conjuntos de instrucciones ni canales laterales | De la puerta lógica a la instrucción; ARM, x86 y RISC-V: ISA y ABI; Spectre, Meltdown y canales laterales; Compresión y teoría de la información | 16 |
| 02 Sistemas operativos, terminal y automatización base | 12 | Memoria virtual, planificación y seguridad del SO se tratan de forma indirecta | Memoria virtual y paginación; Planificación de procesos y E/S; Seguridad del SO: capacidades, SELinux y AppArmor | 15 |
| 03 Redes, Internet y protocolos | 12 | Faltan la seguridad de red, las redes de la nube y los protocolos de aplicación fuera de HTTP | Firewalls, VPN y segmentación; Redes en la nube: VPC, peering y DNS privado; SSH, correo y otros protocolos de aplicación; HTTP/2, HTTP/3 y flujos en tiempo real | 16 |
| 04 Pensamiento computacional y resolución de problemas | 12 | Sin probabilidad y estadística, sin autómatas ni lenguajes formales | Probabilidad y estadística para ingenieros; Autómatas, lenguajes formales y expresiones regulares; Teoría de la información aplicada | 15 |

## Etapa B · Programación y construcción

| Bloque | Hoy | Falta | Propuesta (nuevas clases) | Quedaría |
| --- | ---: | --- | --- | ---: |
| 05 Fundamentos de programación ✅ | 12 → **17 (ampliado el 2026-12-23)** | Memoria y referencias, depuración básica, texto y fechas, tipos y concurrencia elemental | Memoria, referencias y ciclo de vida de los valores; Depuración y programación defensiva; Texto, expresiones regulares, fechas y zonas horarias; Tipos algebraicos y genéricos; Concurrencia elemental | 17 |
| 06 Paradigmas de programación | 12 | No hay sistemas de tipos ni genericidad como tema propio | Sistemas de tipos: estáticos, dinámicos y graduales; Programación genérica y polimorfismo; Metaprogramación, macros y lenguajes de dominio | 15 |
| 07 Estructuras de datos y algoritmos | 12 | Texto, grafos avanzados, estructuras concurrentes, algoritmos aleatorizados | Cadenas y búsqueda de texto; Grafos avanzados: caminos mínimos y flujos; Estructuras concurrentes y sin bloqueos; Algoritmos aleatorizados y aproximados | 16 |
| 08 Entornos, herramientas y depuración | 12 | Hooks y automatización local, trazado del sistema | Hooks, tareas y automatización del entorno local; Trazado del sistema: strace, dtrace y eBPF para desarrolladores | 14 |
| 09 Bibliotecas, paquetes, SDK y automatización | 12 | Empaquetado por ecosistema, compatibilidad binaria y monorepos | Empaquetado por ecosistema: wheels, npm, crates y Maven; Compatibilidad binaria, ABI y FFI; Monorepos y espacios de trabajo | 15 |

## Etapa C · Producto, requisitos y especificación

| Bloque | Hoy | Falta | Propuesta (nuevas clases) | Quedaría |
| --- | ---: | --- | --- | ---: |
| 10 Descubrimiento y estrategia de producto | 12 | Discovery continuo, análisis competitivo, adopción | Discovery continuo y cadencia de investigación; Análisis competitivo y posicionamiento; Modelos de adopción y difusión | 15 |
| 11 Economía, métricas y decisiones de producto | 12 | Precios, unit economics, opciones reales | Precios y disposición a pagar; Unit economics: CAC, LTV y recuperación; Decisiones bajo incertidumbre: valor esperado y opciones reales | 15 |
| 12 Ingeniería de requisitos | 12 | Requisitos no funcionales medibles, abuso, sistemas con IA | Requisitos medibles: SLO como requisito; Casos de abuso y requisitos de seguridad; Requisitos de sistemas con IA | 15 |
| 13 Especificaciones, contratos y modelos | 12 | Especificación formal práctica, esquemas y contratos entre servicios | TLA+ y especificación formal práctica; JSON Schema, Protobuf y evolución de esquemas; Pruebas de contrato entre servicios | 15 |
| 14 Experiencia, accesibilidad e internacionalización | 12 | Sistemas de diseño, interacción con IA, lenguaje claro | Sistemas de diseño y componentes de interfaz; Interacción con IA: transparencia, control y error; Lenguaje claro y microtextos | 15 |
| 15 Procesos, planificación y estimación | 12 | Roadmaps y OKR, agilidad a escala, teoría de restricciones | Roadmaps, OKR y gestión de producto frente a proyecto; Agilidad a escala y topologías de equipos; Capacidad y teoría de restricciones | 15 |
| 16 Git, colaboración y código abierto | 12 | Monorepos a escala, revisión de código como práctica, mantenimiento sostenible | Ramas y monorepos a gran escala; Revisión de código: ergonomía, sesgos y métricas; Mantener un proyecto abierto: triage y sostenibilidad | 15 |
| 17 Documentación y conocimiento técnico | 12 | Escritura técnica y gestión del conocimiento | Escritura técnica: claridad, estilo y revisión; Gestión del conocimiento: onboarding, archivo y obsolescencia; Documentación de APIs generada y mantenida | 15 |

## Etapa D · Superficies y formas de software

| Bloque | Hoy | Falta | Propuesta (nuevas clases) | Quedaría |
| --- | ---: | --- | --- | ---: |
| 18 CLI, TUI, servicios y automatización | 12 | Supervisión de servicios y distribución multiplataforma | Servicios de larga vida: señales, systemd y supervisión; Distribución y empaquetado multiplataforma de herramientas | 14 |
| 19 Web, frontend y aplicaciones progresivas ✅ | 12 → **16 (ampliado el 2026-12-23)** | CSS de layout, construcción, pruebas, componentes | Layout moderno y diseño adaptable; Compilación y empaquetado: módulos, bundlers y tree-shaking; Pruebas de frontend: componente, visual y de extremo a extremo; Web Components, microfrontends y límites | 16 |
| 20 Backend, APIs y procesamiento asíncrono ✅ | 12 → **17 (ampliado el 2026-12-23)** | OAuth2 y OIDC a fondo, paginación, versionado, webhooks, pruebas de API | OAuth 2 y OpenID Connect a fondo; Paginación, filtros y diseño de consultas; Versionado y retiro de APIs; Webhooks y eventos salientes; Pruebas de API | 17 |
| 21 Software móvil, escritorio y multiplataforma | 12 | Arquitectura de interfaz, notificaciones, pruebas en dispositivo | Arquitecturas de interfaz: MVVM y flujo unidireccional; Notificaciones y trabajo en segundo plano; Pruebas en dispositivos y calidad de tiendas | 15 |
| 22 Embedded, IoT y tiempo real | 12 | Depuración de hardware, radio y bajo consumo | Depuración de hardware: JTAG, analizador lógico y trazas; Conectividad de bajo consumo: BLE, LoRa y Matter; Diseño de energía y modos de suspensión | 15 |
| 23 Runtimes y plataformas modernas | 12 | Aislamiento ligero y E/S moderna | Unikernels, gVisor y Firecracker; E/S moderna: io_uring y E/S asíncrona del kernel | 14 |
| 24 Software especializado y dominios | 12 | Búsqueda y recomendación, robótica, automoción | Búsqueda y sistemas de recomendación; Robótica y ROS; Software definido por vehículo | 15 |

## Etapa E · Diseño, arquitectura, datos e integración

| Bloque | Hoy | Falta | Propuesta (nuevas clases) | Quedaría |
| --- | ---: | --- | --- | ---: |
| 25 Diseño, patrones y refactorización | 12 | Diseño de módulos y APIs internas, refactorización a gran escala | Diseño de módulos y APIs internas; KISS, DRY y YAGNI y sus trampas; Refactorización a gran escala: Mikado y cambio paralelo | 15 |
| 26 Patrones de diseño, empresariales y de resiliencia | 12 | Patrones de interfaz y de concurrencia | Patrones de interfaz: MVC, MVP y MVVM; Patrones de concurrencia: reactor, proactor y pools; Configuración y plugins como patrón | 15 |
| 27 Arquitectura de software y dominio | 12 | Documentar la arquitectura, seguridad arquitectónica | Documentar arquitectura: C4 y arc42; Seguridad arquitectónica y amenazas; Arquitectura de datos y APIs | 15 |
| 28 Estilos arquitectónicos | 12 | SOA, funciones como estilo, arquitecturas para IA | SOA, ESB y por qué se abandonaron; Arquitectura basada en funciones y eventos; Arquitecturas para inferencia y sistemas de IA | 15 |
| 29 Datos, persistencia y recuperación ✅ | 12 → **16 (ampliado el 2026-12-23)** | Almacenamiento interno, planes de ejecución, series temporales, PITR | Almacenamiento interno: B-trees, LSM y WAL; Optimización de consultas y planes de ejecución; Series temporales y búsqueda; Recuperación a un punto en el tiempo | 16 |
| 30 Ingeniería de datos y plataformas de datos | 12 | Orquestación, streaming con estado, datos para ML | Orquestación de flujos de datos; Procesamiento de flujos con estado; Datos para ML: conjuntos, versionado y etiquetas | 15 |
| 31 Integración, eventos y mensajería | 12 | gRPC y APIs federadas, log distribuido a fondo, event sourcing práctico, mensajería IoT | gRPC y federación de APIs; Kafka a fondo: particiones, offsets y compactación; Event sourcing en la práctica; MQTT y mensajería para dispositivos | 16 |
| 32 Concurrencia y sistemas distribuidos ✅ | 12 → **16 (ampliado el 2026-12-23)** | Consenso práctico, CRDT, transacciones distribuidas, linealizabilidad | Raft en la práctica; CRDT y replicación sin coordinación; Transacciones distribuidas y 2PC; Comprobar linealizabilidad: el método Jepsen | 16 |
| 33 Cloud, plataforma e infraestructura | 12 | Kubernetes a fondo, redes, costos | Kubernetes a fondo: control, recursos y red; Seguridad en Kubernetes; FinOps y optimización de costos en cloud | 15 |
| 34 SaaS y plataformas de producto | 12 | Crecimiento y cumplimiento del producto | Onboarding y crecimiento guiado por producto; Cumplimiento SaaS: SOC 2 y controles | 14 |
| 51 Arquitectura empresarial y de soluciones | 12 | Datos empresariales, gestión del cambio, contratación de arquitectura | Arquitectura de datos empresarial; Hoja de ruta y gestión del cambio de arquitectura; Arquitectura y proveedores: evaluación y contratación | 15 |

## Etapa F · Calidad, seguridad y entrega

| Bloque | Hoy | Falta | Propuesta (nuevas clases) | Quedaría |
| --- | ---: | --- | --- | ---: |
| 35 Estrategia y técnicas de prueba | 12 | Pruebas de accesibilidad, seguridad, producción y de datos | Pruebas de seguridad: SAST, DAST y fuzzing dirigido; Pruebas en producción y observación de lanzamientos; Pruebas de datos y de sistemas con ML | 15 |
| 36 Calidad, rendimiento y resiliencia | 12 | Capacidad, eficiencia energética | Planificación de capacidad; Software eficiente en energía: medir y reducir | 14 |
| 37 Sistemas críticos, tiempo real y normas de seguridad | 12 | Ciberseguridad industrial, ferrocarril y espacio | Ciberseguridad industrial: IEC 62443; Ferrocarril: EN 50128 y EN 50657; Espacio: ECSS y software de vuelo | 15 |
| 38 Seguridad, privacidad y cumplimiento ✅ | 12 → **16 (ampliado el 2026-12-23)** | Seguridad web a fondo, identidades federadas, nube, respuesta a incidentes | OWASP Top 10 a fondo; Identidad federada: SAML y OIDC; Seguridad en la nube; Respuesta a incidentes de seguridad y análisis forense | 16 |
| 39 Build, release y cadena de suministro | 12 | Bazel y Nix, gestión automática de dependencias | Compilaciones reproducibles con Nix y Bazel; Actualización automática de dependencias y su riesgo | 14 |
| 40 CI/CD, IaC y platform engineering | 12 | Monorepos en CI, plataforma como producto | Pipelines para monorepos; Plataforma como producto interno | 14 |

## Etapa G · Operación, evolución y liderazgo

| Bloque | Hoy | Falta | Propuesta (nuevas clases) | Quedaría |
| --- | ---: | --- | --- | ---: |
| 41 Observabilidad, SRE e incidentes ✅ | 12 → **16 (ampliado el 2026-12-23)** | OpenTelemetry práctico, costo de observabilidad, trabajo repetitivo, guardias | OpenTelemetry en la práctica; Costo y capacidad de la observabilidad; Trabajo repetitivo, automatización y política de presupuesto de error; Guardias y salud del equipo | 16 |
| 42 Ingeniería del caos | 12 | El bloque es específico y completo; se conserva | — | 12 |
| 43 Mantenimiento y modernización legacy | 12 | Mainframes y COBOL, seis estrategias de migración a la nube | Sistemas de mainframe y COBOL: entender antes de tocar; Las seis erres de la migración a la nube | 14 |
| 44 Gestión, liderazgo y práctica profesional | 12 | Gestión de proyectos y contratos, cultura de ingeniería, negociación | Gestión de proyectos y contratos; Cultura de ingeniería y gestión del cambio; Negociación y gestión de interesados | 15 |

## Etapa H · Ingeniería de software nativa con IA

| Bloque | Hoy | Falta | Propuesta (nuevas clases) | Quedaría |
| --- | ---: | --- | --- | ---: |
| 45 Metodologías de desarrollo: de TDD a ODD | 12 | Programación en pareja y en grupo, desarrollo sobre tronco | Programación en pareja y en grupo; Desarrollo sobre tronco y entrega continua como práctica | 14 |
| 46 Desarrollo de software asistido por IA | 12 | Adopción en equipos, pérdida de habilidades, evaluación de herramientas | Evaluar y adoptar herramientas de IA en un equipo; Habilidades, deuda y cuándo no usar IA; Código generado: licencias, procedencia y auditoría | 15 |
| 47 SPEC, agentes y ciclo de vida agentic | 12 | Evolución de especificaciones y costo de agentes | Evolución de especificaciones con agentes; Costos, cuotas y límites de operación de agentes | 14 |
| 48 Harness y agentic engineering | 12 | Persistencia del harness y recuperación | Memoria y estado persistente del harness; Recuperación y reanudación de ejecuciones largas | 14 |
| 49 Patrones agénticos y sistemas con LLM | 12 | Salidas estructuradas, caché y evaluación de recuperación | Salidas estructuradas y validación; Caché, enrutamiento y control de costo; Evaluar la recuperación de información | 15 |
| 50 Machine learning en producción y MLOps | 12 | Datos de referencia, explicabilidad, privacidad | Explicabilidad y auditoría de modelos; Privacidad en ML: diferencial y federado; Catálogo y registro de modelos | 15 |

## Qué significa esto para los conteos

- Hoy: **624 clases en 52 bloques**, todas de doce por bloque.
- Propuesta: **778 clases**, con bloques de 12 (el de ingeniería del caos, que ya es un tema cerrado) a 17 clases.
- Las cifras de arriba son una **hoja de ruta de trabajo**: hasta que cada clase esté escrita y validada no cambian los
  conteos publicados en el README, el portal, el PDF ni las apps.
- Las propuestas pueden fusionarse, dividirse o descartarse al revisar el bloque; si cambian, se actualiza este documento.

## Orden de trabajo

1. Bloques donde la ausencia es más visible para quien los estudia: 20, 19, 05, 38, 29, 32, 41.
2. Los que cierran vacíos de dominio (01, 02, 03, 04, 07).
3. El resto por etapa, un bloque por commit.

Cada commit actualiza el manifiesto, el contenido, las figuras, las fuentes y los conteos derivados, y pasa la integración continua
antes de llegar a `main`.
