# Parte 09 — Bibliotecas, paquetes, SDK y automatización

<!-- visual-bloque:inicio -->
![Mapa del bloque 09: 12 clases con su tipo y sus horas.](../../site/assets/program/bloques/bloque-09.svg)
<!-- visual-bloque:fin -->

La biblioteca de estructuras y algoritmos resolvió estructuras y el entorno reproducible de diagnóstico hizo reproducible su diagnóstico. El producto reutilizable con SDK y CLI convierte esa capacidad en un paquete con API, SDK y CLI. La parte sigue al consumidor: descubre el producto, instala dependencias, ejecuta un primer caso, automatiza, amplía con plugins y actualiza. Cada paso hace visible compatibilidad, procedencia, error y recuperación.

## Pregunta rectora

> ¿Qué contrato consume otra persona y qué evidencia demuestra que una nueva versión no la rompe?

## Antes del recorrido clase por clase

Esta parte sigue a quien consume **producto reutilizable con SDK y CLI**, no solo a quien la construye. Cada
clase hace explícita una frontera pública —API, paquete, CLI, plugin o artefacto— y la
somete a instalación, error, actualización y retirada. Así se distingue reutilización
real de código que solo funciona dentro del repositorio original.

![Diagrama de flujo con 7 pasos. Recorrido: «Capacidad interna»; luego «Contrato público»; luego «Versión y dependencia»; luego «Artefacto publicado»; luego «API / SDK / CLI»; luego «Extensión y automatización»; luego «Consumidor y compatibilidad». Retornos: «Consumidor y compatibilidad» lleva a «Contrato público» (feedback o ruptura).](../../site/assets/figures/mermaid-56ffee34bb.svg)

El diagrama sigue el viaje del consumidor. La flecha de retorno indica que una ruptura,
una migración difícil o una nueva necesidad obligan a revisar el contrato público; no se
resuelven cambiando silenciosamente el artefacto ya publicado.

## Resultados acumulativos

Podrás distinguir biblioteca, framework, runtime, plataforma y SDK; declarar una API pública; razonar SemVer y resolución; construir y publicar paquetes; diseñar CLI y scripts idempotentes; aislar plugins y generación; verificar licencias, procedencia y experiencia de desarrollador con pruebas desde el consumidor.

Al finalizar podrás publicar y consumir la capacidad desde fuera del repositorio,
clasificar cambios compatibles, automatizar con recuperación y sostener procedencia,
licencias y experiencia mediante evidencia de consumidor.

## Prerrequisitos enlazados

- [Parte 4 — Pensamiento computacional y resolución de problemas](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/): modelado, invariantes, corrección y complejidad.
- [Parte 5 — Fundamentos de programación](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/): valores, control, funciones, errores, pruebas y la CLI diagnóstica.
- Python 3.11+, Git y terminal; runtimes adicionales son opcionales y deben declararse.

## Bloques y progresión

1. **Producto reusable y contrato:** las clases 109–112 delimitan producto, contrato, versión, resolución y publicación.
2. **Distribución e interfaz:** las clases 113–114 diseñan CLI, configuración y automatización idempotente.
3. **Extensión y procedencia:** las clases 115–117 gobiernan extensiones, generación, licencias y procedencia.
4. **Experiencia y compatibilidad:** las clases 118–120 prueban DX, empaquetan y verifican SDK+CLI entre versiones.

## Evidencia medida y límites

Las figuras y los ejemplos de esta parte usan experimentos ejecutados con CPython 3.12.9 en Windows 11 y repetidos con CPython 3.12.3 en Ubuntu 24.04 bajo WSL2: pila de
llamadas de biblioteca frente a framework, costo y efectos de importar, y el timeout por defecto de un cliente HTTP; orden de versiones de PEP 440 frente a SemVer, ocho
cambios de firma frente a cinco formas de llamar y una misma firma con otro contrato; un resolutor de dependencias con retroceso, `pip install --dry-run` sobre ruedas locales y
`--require-hashes` con una rueda alterada; ruedas construidas con y sin `package-data`, sombras en `sys.path` y etiquetas de compatibilidad; códigos de salida, precedencia de
configuración y tuberías con codificación; tareas idempotentes, escritura atómica y actualización perdida con dos procesos; descubrimiento y carga de plugins, aislamiento de fallos
y orden de `entry_points`; generación determinista, costo del dinamismo e inyección en plantillas; metadatos de licencia de 355 paquetes instalados, un validador SPDX y la
cobertura de cabeceras de este repositorio; tiempo hasta el primer éxito, calidad de errores y avisos de obsolescencia; siete defectos de empaquetado frente a tres detectores;
y doce mutantes de un SDK frente a un comparador de API y pruebas de contrato, el archivo de referencia de la CLI y compilaciones reproducibles.
Los experimentos son scripts autónomos que usan ruedas y entornos sintéticos en directorios temporales y un servidor en el bucle de retorno; no tocan datos reales y no hay nombres de
equipo, usuarios ni direcciones reales en las figuras. Los tiempos son de un equipo y se leen como razones. Límites declarados: el inventario de licencias y los 3 194 archivos son de
un solo entorno y del árbol de trabajo al medir; el validador SPDX conoce 24 identificadores y no es asesoría legal; setuptools 84.0.0 (Windows) y 68.1.2 (Linux) produjeron ruedas
distintas con el mismo `pyproject.toml`; la reproducibilidad de la rueda se logró dentro de cada plataforma y no entre ellas; no se midieron otros constructores (hatchling, flit),
otros gestores (uv, npm, Cargo), otro intérprete ni macOS, ni se ejecutó la herramienta `reuse`. Esta parte no tiene laboratorio propio en `labs/`; el proyecto integrador [SE-P09-C012](./se-p09-c012-proyecto-sdk-y-cli-con-compatibilidad-verificada/README.md)
define el contrato y la evidencia. Cada clase termina con un puente hacia el trabajo con agentes.

## Guía razonada clase por clase

El producto reutilizable con SDK y CLI transforma la capacidad de la biblioteca de estructuras y algoritmos en un producto reusable. El recorrido
avanza desde la definición de capas y contratos hasta un release candidato probado por
un consumidor externo; cada paso conserva compatibilidad, procedencia y recuperación
como obligaciones, no como documentación posterior.

### Bloque 1 — Delimitar producto, contrato y distribución

#### SE-P09-C001 — Biblioteca, framework, runtime, plataforma y SDK

Estos términos describen relaciones de control y responsabilidad, no tamaños del
repositorio. Una biblioteca es llamada por el consumidor; un framework suele invertir
el control; runtime y plataforma aportan servicios de ejecución; un SDK combina acceso,
modelos, herramientas y guía para una capacidad externa.

El estudiante dibuja el producto reutilizable con SDK y CLI como capas, marca quién llama a quién y qué debe
instalar u operar el consumidor. La evidencia incluye un caso donde una capa no se
justifica. Esa frontera permite que `SE-P09-C002` enumere la superficie pública y clasifique
cambios por su impacto observable.

#### SE-P09-C002 — SemVer, compatibilidad y contratos públicos

SemVer solo tiene significado después de definir API pública. La clase incluye firmas,
comportamiento, errores, formatos, CLI y extensiones; distingue compatibilidad de fuente,
binaria, datos y comportamiento. Agregar un parámetro opcional puede romper wrappers o
salidas parseadas aunque parezca aditivo.

El producto reutilizable con SDK y CLI publica un inventario de contrato y compara versiones con consumidores de
prueba. El estudiante clasifica cambios, escribe migración y rechaza promesas que no
puede verificar. `SE-P09-C003` estudia cómo restricciones de muchas dependencias se resuelven
en una instalación concreta.

#### SE-P09-C003 — Resolución de dependencias y lockfiles

Declarar rangos no instala versiones: el resolvedor combina restricciones, marcadores,
índices y plataforma. Un lock registra una solución para contextos definidos, pero no
garantiza disponibilidad, integridad ni compatibilidad fuera de ellos. La clase diferencia
dependencia directa, transitiva y opcional.

El estudiante reproduce un conflicto del producto reutilizable con SDK y CLI, explica por qué no existe solución
y genera una instalación fijada con hashes cuando el ecosistema lo permite. La evidencia
se prueba en más de un entorno. `SE-P09-C004` convierte el árbol fuente y su metadata en
artefactos que puedan instalarse sin el checkout.

#### SE-P09-C004 — Paquetes, módulos y publicación

Un módulo organiza nombres; un paquete distribuye artefactos con identidad, versión,
dependencias y contenido. La clase sigue fuente → build → wheel/sdist → índice →
instalación, y exige probar el artefacto construido, no el directorio de trabajo. La
publicación es inmutable y necesita procedencia y recuperación.

El producto reutilizable con SDK y CLI construye artefactos, inspecciona su contenido y los instala en un entorno
vacío. El estudiante detecta un archivo omitido o import accidental desde el checkout.
Con una capacidad instalable, `SE-P09-C005` diseña la interfaz de línea de comandos que
personas y automatizaciones usarán.

### Bloque 2 — Diseñar interfaces para personas y automatizaciones

#### SE-P09-C005 — CLI, flags, configuración y códigos de salida

Una CLI tiene contrato de argumentos, precedencia, `stdout`, `stderr`, códigos y
señales. La clase separa datos de diagnóstico, diseña ayuda y errores accionables, y
evita que color, prompts o logs rompan tuberías. Cambiar texto parseado puede ser una
ruptura pública.

El estudiante crea comandos del producto reutilizable con SDK y CLI para seleccionar y explicar, prueba terminal
interactiva y redirección, y conserva salida estructurada estable. `SE-P09-C006` compone esa
CLI en tareas repetibles que deben sobrevivir a repetición, interrupción y reanudación.

#### SE-P09-C006 — Scripting repetible y tareas idempotentes

Un script confiable parte de precondiciones, falla temprano, deja estado observable y
puede ejecutarse de nuevo. Idempotencia no significa ausencia de efectos: significa que
repetir bajo el mismo objetivo converge sin duplicar ni corromper. La clase trabaja
temporales, transacciones compensatorias y reanudación.

El producto reutilizable con SDK y CLI automatiza build, verificación e instalación local. El estudiante interrumpe
cada fase y demuestra recuperación o limpieza. Los códigos conservan causa. `SE-P09-C007`
abre el producto a extensiones sin entregar a cada plugin acceso implícito e ilimitado.

### Bloque 3 — Extender y reutilizar con procedencia

#### SE-P09-C007 — Plugins, extensiones y puntos de integración

Un plugin necesita descubrimiento, contrato, ciclo de vida, versión y aislamiento de
fallos. Cargar código de terceros dentro del proceso amplía privilegios; un punto de
extensión estable es una promesa de compatibilidad, no un import dinámico cualquiera.

El producto reutilizable con SDK y CLI define metadata y protocolo de plugin, rechaza incompatibles y conserva un
modo seguro sin extensiones. El estudiante prueba fallo al cargar y durante ejecución.
`SE-P09-C008` examina otra forma de extensión: producir código o configuración desde una
fuente declarativa.

#### SE-P09-C008 — Generación de código y metaprogramación

Generar reduce repetición cuando existe una fuente canónica, pero crea deriva si las
salidas se editan a mano o el generador no es determinista. La clase compara plantillas,
introspección y metaprogramación; exige trazabilidad, diff revisable y mensaje de error
en el nivel que la persona entiende.

El estudiante genera clientes o modelos del producto reutilizable con SDK y CLI dos veces y comprueba salida
idéntica, luego cambia el esquema y revisa el diff. Declara qué archivo se edita y cuál
se regenera. `SE-P09-C009` pregunta si todos los componentes y salidas pueden reutilizarse y
redistribuirse legalmente, con procedencia verificable.

#### SE-P09-C009 — Licencias, procedencia y reutilización

Código visible no equivale a permiso. La clase distingue licencia, copyright,
compatibilidad de obligaciones, avisos, datos y marcas; usa identificadores SPDX y
prácticas REUSE para conectar archivo, componente y evidencia. Un SBOM describe
componentes, pero no resuelve automáticamente compatibilidad ni riesgo.

El producto reutilizable con SDK y CLI inventaría dependencias y artefactos generados, conserva textos y atribución
y bloquea material sin licencia clara. El estudiante explica una decisión de uso y su
límite sin dar asesoría jurídica. `SE-P09-C010` vuelve al consumidor para medir si todo ese
contrato puede descubrirse y operarse.

### Bloque 4 — Verificar experiencia y compatibilidad desde fuera

#### SE-P09-C010 — Diseño de experiencia para desarrolladores

DX comprende descubrimiento, instalación, primer éxito, comprensión de errores,
depuración, extensión, migración y retirada. La clase mide tiempo y bloqueos sin reducir
experiencia a documentación bonita; defaults, tipos, ejemplos y observabilidad forman un
sistema de aprendizaje del producto.

Una persona que no participó en el producto reutilizable con SDK y CLI sigue el quickstart y piensa en voz alta.
El estudiante registra fricción, severidad y recuperación, y corrige el contrato o la
guía según evidencia. `SE-P09-C011` somete el paquete completo a build, instalación y uso en
un proyecto consumidor.

#### SE-P09-C011 — Taller: empaquetar una capacidad reusable

El taller parte de la lógica funcional de la biblioteca de estructuras y algoritmos y exige separar API pública, CLI, metadata
y artefactos. El estudiante construye en un entorno limpio, instala desde wheel y sdist,
ejecuta un consumidor externo y prueba una versión incompatible o plugin rechazado.

La entrega incluye hashes, inventario, quickstart, problemas conocidos y limpieza. Una
prueba que importa desde el repositorio no cuenta. `SE-P09-C012` convierte el resultado en un
release candidato con matriz de compatibilidad y migración.

#### SE-P09-C012 — Proyecto: SDK y CLI con compatibilidad verificada

El proyecto publica una API Python, una CLI y un protocolo de plugin alineados alrededor
de la misma capacidad. Define superficie pública, versión, errores y política de soporte;
construye artefactos inmutables y prueba consumidores anteriores frente al candidato.

La aceptación cubre runtime mínimo y máximo, wheel y sdist, ayuda, salida estructurada,
plugin compatible e incompatible, actualización y rollback. Changelog, hashes,
procedencia y límites acompañan los resultados. El producto reutilizable con SDK y CLI cierra la etapa con una
capacidad consumible; la [Parte 10](../part-10-descubrimiento-y-estrategia-de-producto/README.md) partirá de problemas y necesidades para decidir qué
producto merece construirse después.

## Resumen operativo del recorrido

| Clase | Capacidad que construye | Pregunta que resuelve | Evidencia acumulativa |
|---|---|---|---|
| [SE-P09-C001](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c001-biblioteca-framework-runtime-plataforma-y-sdk/) | Biblioteca, framework, runtime, plataforma y SDK | ¿Qué papel cumple cada capa reusable y quién controla el flujo? | Mapa de capas, control y responsabilidad |
| [SE-P09-C002](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c002-semver-compatibilidad-y-contratos-publicos/) | SemVer, compatibilidad y contratos públicos | ¿Qué constituye la API pública y cuándo un cambio exige migración? | Inventario público y clasificación de cambios |
| [SE-P09-C003](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c003-resolucion-de-dependencias-y-lockfiles/) | Resolución de dependencias y lockfiles | ¿Cómo convierte un resolvedor restricciones declaradas en una instalación concreta? | Grafo resuelto, conflicto y lock verificado |
| [SE-P09-C004](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c004-paquetes-modulos-y-publicacion/) | Paquetes, módulos y publicación | ¿Qué transforma un árbol fuente en artefactos instalables, inmutables y verificables? | Wheel/sdist inspeccionados e instalados externamente |
| [SE-P09-C005](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c005-cli-flags-configuracion-y-codigos-de-salida/) | CLI, flags, configuración y códigos de salida | ¿Cómo diseñar una CLI consumible por personas y automatizaciones sin mezclar datos con diagnóstico? | Contrato CLI con streams, ayuda y códigos |
| [SE-P09-C006](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c006-scripting-repetible-y-tareas-idempotentes/) | Scripting repetible y tareas idempotentes | ¿Qué debe ocurrir al ejecutar una automatización dos veces, interrumpirla o retomarla? | Tarea repetida, interrumpida y recuperada |
| [SE-P09-C007](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c007-plugins-extensiones-y-puntos-de-integracion/) | Plugins, extensiones y puntos de integración | ¿Cómo ampliar un sistema sin convertir cada extensión en dependencia privilegiada e incompatible? | Plugin compatible, rechazo y aislamiento de fallo |
| [SE-P09-C008](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c008-generacion-de-codigo-y-metaprogramacion/) | Generación de código y metaprogramación | ¿Cuándo generar código reduce duplicación y cuándo crea una segunda fuente imposible de reconciliar? | Generación determinista y diff trazable |
| [SE-P09-C009](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c009-licencias-procedencia-y-reutilizacion/) | Licencias, procedencia y reutilización | ¿Qué derecho permite reutilizar cada componente y qué evidencia conserva su procedencia? | Inventario SPDX/REUSE y decisión de reutilización |
| [SE-P09-C010](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c010-diseno-de-experiencia-para-desarrolladores/) | Diseño de experiencia para desarrolladores | ¿Qué fricción encuentra una persona desde el primer contacto hasta diagnosticar y migrar? | Ensayo de consumidor con tiempo y bloqueos |
| [SE-P09-C011](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c011-taller-empaquetar-una-capacidad-reusable/) | Taller: empaquetar una capacidad reusable | ¿Cómo demostrar que una capacidad reusable sobrevive a build, instalación y uso externo? | Artefactos, hashes y proyecto consumidor limpio |
| [SE-P09-C012](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c012-proyecto-sdk-y-cli-con-compatibilidad-verificada/) | Proyecto: SDK y CLI con compatibilidad verificada | ¿Qué conjunto mínimo de artefactos y pruebas sostiene un SDK y CLI listos para consumidores reales? | Release candidate y matriz de compatibilidad |

## Proyecto integrador

El proyecto **[SE-P09-C012](./se-p09-c012-proyecto-sdk-y-cli-con-compatibilidad-verificada/README.md)** entrega API, SDK, CLI y plugin de ejemplo; inventario de superficie
pública; artefactos wheel/sdist instalados desde fuera del checkout; matriz de
compatibilidad; pruebas de consumidor; changelog, migración, hashes y procedencia. El
release candidato solo respalda las combinaciones ejecutadas y conserva rollback.

## Criterios de salida

- las doce clases explican todos sus temas mediante mecanismos, ejemplos y límites;
- API, CLI y protocolo de plugin tienen contratos y versiones explícitos;
- build e instalación se prueban desde artefactos en entornos limpios;
- resolución, licencias, hashes y procedencia quedan inventariados;
- otra persona reproduce comandos y resultados desde checkout limpio;
- el informe declara lo observado, lo inferido y lo no ejecutado.

## Preguntas de control por bloque

- ¿Qué capa controla el flujo y qué obligación asume el consumidor?
- ¿Qué superficie es pública y qué cambio observable rompe compatibilidad?
- ¿Puede repetirse, interrumpirse y retirarse la automatización sin corromper estado?
- ¿Qué prueba desde un proyecto externo demuestra instalación, uso y migración?

## Fuentes de la parte

- [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html) — API pública, versiones, prereleases y compatibilidad declarada; autoridad: Semantic Versioning project.
- [Python Packaging User Guide: Specifications](https://packaging.python.org/en/latest/specifications/) — metadata, nombres, versiones, dependencias y artefactos de distribución; autoridad: Python Packaging Authority.
- [pylock.toml Specification](https://packaging.python.org/en/latest/specifications/pylock-toml/) — lock files para instalaciones reproducibles y selección por entorno; autoridad: Python Packaging Authority.
- [Python Standard Library](https://docs.python.org/3/library/index.html) — argparse, importlib.metadata, subprocess y APIs de automatización; autoridad: Python Software Foundation.
- [SPDX Specification 3.0](https://spdx.dev/use/specifications/) — identificadores, SBOM y procedencia legible por máquinas; autoridad: Linux Foundation.
- [REUSE Specification](https://reuse.software/spec-3.3/) — declaración inequívoca y verificable de copyright y licencias por archivo; autoridad: Free Software Foundation Europe.

Las fuentes se vinculan también dentro de cada clase. Definen semántica y mecanismos; la adecuación del producto reutilizable con SDK y CLI se demuestra con el caso, las pruebas y la comparación.
