# SE-613 — Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades

[← SE-612 — Proyecto: sistema de ML operable con evidencia](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-50-machine-learning-en-produccion-y-mlops/se-612-proyecto-sistema-de-ml-operable-con-evidencia/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-613.html) · [SE-614 — Estrategia, capacidades y cadena de valor →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-614-estrategia-capacidades-y-cadena-de-valor/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de usar «arquitecto» como un título genérico y lo uses como un conjunto de especialidades con decisiones distintas: quién decide qué capacidades necesita una institución, quién diseña una solución que las cumple, quién fija las tecnologías aprobadas, quién responde por los datos y quién por la seguridad. Un equipo en que nadie sabe quién decide una cosa decide por inercia; uno en que dos personas deciden lo mismo decide dos veces y se contradice. La clase te da un instrumento para ver esa frontera: una matriz de decisiones y responsables que se puede validar con un programa.

**Por qué aparece aquí.** Abre la [Parte 51](../README.md) y fija el caso conductor, la *Municipalidad de Valle Claro* (ficticia): 18 aplicaciones, 14 capacidades, un sistema de permisos escrito en PHP 5.6 sobre SQL Server 2012 y un equipo pequeño. Las Partes [27](../../part-27-arquitectura-de-software-y-dominio/README.md) y [28](../../part-28-estilos-arquitectonicos/README.md) enseñaron a diseñar la arquitectura de *un* software y a elegir un estilo; esta parte sube un nivel y pregunta cómo se decide cuando hay muchos sistemas, muchas áreas y un presupuesto compartido. Prepara `SE-614`, que define qué son las capacidades que esa decisión prioriza.

**Error conceptual que debe corregir.** Creer que la arquitectura empresarial es «la arquitectura más grande» o «la del jefe de los arquitectos». No es una escala de tamaño ni de jerarquía: es otra pregunta. La arquitectura de software pregunta cómo se construye este sistema; la empresarial pregunta qué sistemas, procesos y datos necesita la institución para cumplir su propósito y en qué orden se cambian. La segunda corrección: que los títulos coincidan entre organizaciones. Dos instituciones llaman «arquitecto de soluciones» a funciones distintas; lo que se compara es la decisión que se toma, no el nombre.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántas decisiones de un catálogo de 16 comparten dos especialidades cualesquiera y cuáles pares coinciden más. Después ejecutas la validación de la matriz, la rompes a propósito y comparas.

**Evidencia de aprendizaje.** `mapa-de-decisiones.md` con las decisiones de una organización tuya, una especialidad responsable final por decisión, quién ejecuta, y la lista de pares de especialidades que coinciden en la misma decisión.

**Límite de la conclusión.** Las 15 especialidades y las 16 decisiones son un catálogo del autor para una institución ficticia; el reparto de letras es una propuesta didáctica, no la práctica de una organización real. Los pares que «más coinciden» dependen de las 16 decisiones elegidas. No se midió ninguna organización.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [The Open Group, TOGAF Standard, 10.ª edición](https://pubs.opengroup.org/togaf-standard/) | Describe la arquitectura empresarial como práctica que abarca negocio, datos, aplicaciones y tecnología, con un método de desarrollo y gobierno. | No define cuántas especialidades debe tener una organización ni cómo repartirlas. |
| [IEEE Computer Society, SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) | Sitúa el diseño y la arquitectura de software dentro del cuerpo de conocimiento de la ingeniería de software. | No cubre la arquitectura empresarial ni reparte responsabilidades de una organización. |
| [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html) | Define la descripción de arquitectura como algo distinto de la arquitectura misma y habla de entidades de interés que pueden ser sistemas o empresas. | No prescribe procesos, métodos ni notaciones para crearla. |

## Antes de empezar

Recupera lo aprendido en la [Parte 27](../../part-27-arquitectura-de-software-y-dominio/README.md): una decisión de arquitectura se escribe con su contexto, sus alternativas y sus consecuencias. La pregunta activa es: **si mañana hay que elegir el motor de base de datos del sistema de permisos, ¿puedes nombrar a una persona o rol que responde por esa decisión y a otras tres que deben ser consultadas, o la respuesta depende de quién tenga más confianza?**

## Prerrequisitos

- Haber visto la idea de decisión de arquitectura y de ADR ([Parte 27](../../part-27-arquitectura-de-software-y-dominio/README.md)).
- Saber qué es una matriz RACI (responsable que ejecuta, responsable final, consultado, informado); se repasa en la clase.
- Python 3.11 o posterior; los experimentos usan solo la biblioteca estándar.

## Problema auténtico

La *Municipalidad de Valle Claro* aprobó el proyecto «permiso de edificación en línea». En la primera semana aparecen cinco conflictos: el equipo de seguridad exige un proveedor de identidad que el de nube ya descartó; el responsable de datos quiere clasificar los datos personales antes de elegir base de datos, y el arquitecto de soluciones ya la eligió; dos personas firman el contrato de la API; nadie se declara dueño de la plataforma de despliegue; y la jefa de informática descubre que la excepción a un estándar la aprobó alguien sin autoridad para hacerlo.

Nadie actuó de mala fe. Faltaba un documento breve que dijera, decisión por decisión, quién decide, quién ejecuta, quién opina y quién se entera. El problema no es de talento: es que la frontera entre especialidades nunca se escribió y cada persona la dibujó donde le convenía.

## Objetivos observables

Al terminar podrás:

1. distinguir la pregunta que responde cada una de 15 especialidades de arquitectura y dar un ejemplo de decisión propia de cada una;
2. construir una matriz de decisiones por especialidad con exactamente un responsable final por decisión y al menos un ejecutor;
3. validar la matriz con un programa y detectar una decisión con dos responsables finales y otra sin quién la ejecute;
4. identificar los pares de especialidades que más coinciden y proponer, para cada uno, un criterio escrito que evite la doble decisión;
5. distinguir arquitectura empresarial de arquitectura de software, de soluciones, de datos y de nube por la decisión que toman, no por el título.

## Mapa conceptual

![Diagrama de flujo con 9 pasos. Recorrido: «Propósito de la institución»; luego «Arquitectura empresarial: qué capacidades y en qué orden» y «Seguridad y plataforma»; luego «Arquitectura de negocio: procesos y servicios», «Arquitectura de información y datos», «Arquitectura de aplicaciones e integración» y «Arquitectura de tecnología, infraestructura y nube»; luego «Arquitectura de soluciones: un problema de punta a punta» y «Arquitectura de software: la estructura interna».](../../../site/assets/figures/mermaid-b2f7eb1eaf.svg)

**Cómo leer el diagrama:** empieza en «Propósito de la institución» y «Seguridad y plataforma» y sigue las flechas hasta el final del recorrido.

## Temas y por qué importan

- **Quince especialidades, quince preguntas distintas.** Cada una tiene una decisión que le es propia; sin ellas el título no dice nada.
- **Una decisión, un responsable final.** Si dos personas responden por lo mismo, nadie responde.
- **Ejecutar no es decidir.** Quien implementa puede no ser quien responde por la decisión.
- **Coincidencias previsibles.** Seguridad y nube, datos y seguridad, empresarial y tecnología se tocan en muchas decisiones; conviene escribir el criterio de desempate antes del conflicto.
- **Una matriz se valida.** Un RACI en una hoja de cálculo se rompe en silencio; un programa lo revisa en milisegundos.

## Conceptos y decisiones

### 1. Las especialidades, por la pregunta que responden

Arquitectura **empresarial**: ¿qué capacidades necesita la institución y en qué orden las desarrolla? Arquitectura de **negocio**: ¿cómo son los procesos y servicios que entregan valor? Arquitectura de **soluciones**: ¿cómo se resuelve este problema de punta a punta combinando sistemas existentes y nuevos? Arquitectura de **software**: ¿cómo se estructura internamente un sistema para que sea mantenible y cumpla sus atributos de calidad? Arquitectura de **aplicaciones**: ¿cómo se organiza el portafolio de aplicaciones y qué rol cumple cada una? Arquitectura de **tecnología**: ¿qué tecnologías se aprueban y con qué criterio? **Infraestructura**: ¿qué redes, servidores y almacenamiento sostienen los sistemas? **Datos**: ¿cómo se modelan, almacenan y gobiernan los datos? **Integración**: ¿cómo se hablan los sistemas? **Seguridad**: ¿qué amenazas se aceptan, se mitigan o se evitan? **Nube**: ¿qué se ejecuta en qué proveedor y bajo qué modelo de responsabilidad? **Información**: ¿qué significado y ciclo de vida tiene cada dato para la institución? **Transformación digital**: ¿qué hoja de ruta de cambio sigue la institución? **Sistemas**: ¿cómo se interrelacionan los componentes de hardware, software y personas de un sistema complejo? **Plataforma**: ¿qué capacidades comunes se ofrecen como producto a los equipos?

### 2. Frontera por decisión, no por título

Dos personas con el mismo título pueden decidir cosas distintas, y dos con títulos distintos pueden decidir lo mismo. La unidad de análisis es la decisión: *elegir el motor de base de datos*, *fijar las zonas de red*, *aprobar una excepción de estándar*. La matriz de esta clase lista 16 decisiones del proyecto de permisos y asigna una letra por especialidad.

### 3. El RACI, con sus reglas

R (responsable que ejecuta), A (responsable final, *accountable*), C (consultado) e I (informado). Dos reglas lo vuelven validable: cada decisión tiene **exactamente una A**, y al menos una R o A que ejecute. Con más de una A hay una disputa esperando; sin ejecutor, la decisión no se cumple.

### 4. Dónde coinciden las especialidades

Los pares que comparten más decisiones son los que más necesitan un criterio de desempate escrito. En el caso, seguridad y nube comparten 5 de 16 decisiones; datos y seguridad, empresarial y soluciones, empresarial y tecnología, infraestructura y nube, infraestructura y seguridad comparten 4 cada uno. Un par que coincide mucho no es un error: es un lugar donde conviene una regla.

### 5. Carga: cuánto decide cada una

Contar cuántas decisiones decide o ejecuta cada especialidad frente a cuántas solo comenta muestra los cuellos de botella. Seguridad participa en 11 de 16 decisiones y decide o ejecuta en 3: si sus criterios no están publicados, cada decisión espera a una persona. Plataforma aparece en una sola: o su rol es acotado o la frontera está mal trazada.

### 6. Cuándo no hace falta tanta especialidad

En una institución pequeña, una persona puede ocupar varios roles. La matriz no obliga a quince personas: obliga a que, cuando una persona usa dos sombreros, sepa con cuál decide. Eso evita confundir una consulta con una decisión.

## Quién actúa dónde

La primera figura ubica las especialidades por la capa en que deciden.

![Cinco capas apiladas, de la estrategia y el negocio a la operación del producto, con la pregunta que responde cada capa y las especialidades que deciden en ella; la seguridad cruza todas las capas.](../../../content/part-51/figures/se-613-capas.svg)

**Cómo leer la figura.** Cada fila es una capa; a la izquierda su nombre, al centro la pregunta que responde y a la derecha las especialidades que deciden ahí. El recuadro de la derecha, que abarca todas las filas, muestra que la seguridad no pertenece a una capa. Mira cuántas especialidades comparten la capa de aplicaciones y soluciones: es donde las fronteras se tocan más. **Dónde deja de valer:** el reparto por capas es una simplificación didáctica; en una organización pequeña una sola persona cubre varias filas, y en una grande una especialidad puede tener equipos en dos capas.

## Dónde coinciden las especialidades

La segunda medida cuenta cuántas decisiones comparten cada par de especialidades.

![Mapa de calor de 15 especialidades por 15 con las decisiones del proyecto de permisos que comparten; seguridad y nube comparten 5 de 16 y 41 de 105 pares no coinciden nunca.](../../../content/part-51/figures/se-613-solapes.svg)

**Cómo leer la figura.** Fila y columna son especialidades; el número es cuántas de las 16 decisiones las involucran a ambas, y la diagonal queda en blanco. El borde destaca el par que más coincide. Mira las celdas oscuras: son los pares que necesitan un criterio escrito. **Dónde deja de valer:** depende de las 16 decisiones elegidas; con otro catálogo, otros pares encabezarían la lista. No mide conflictos reales, solo oportunidades de conflicto.

## Quién decide y quién solo participa

La tercera medida separa decidir o ejecutar de participar.

![Barras apiladas por especialidad con las decisiones donde decide o ejecuta y donde solo es consultada o informada; seguridad participa en 11 de 16 y decide o ejecuta en 3.](../../../content/part-51/figures/se-613-carga.svg)

**Cómo leer la figura.** Cada barra es una especialidad; la parte oscura son las decisiones donde decide o ejecuta y la gris, donde solo opina o se entera. Mira la barra de seguridad, muy alta y con poca parte oscura: participa mucho y decide poco. **Dónde deja de valer:** cuenta decisiones sin pesarlas; una decisión de seguridad crítica pesa más que tres menores. Una barra baja no indica que el rol sobre.

## Definiciones de trabajo

- **[Arquitectura empresarial](../../../glosario/entradas/a/arquitectura-empresarial.md):** práctica que alinea capacidades, procesos, información, aplicaciones y tecnología con el propósito de una institución.
- **[Capacidad](../../../glosario/entradas/c/capacidad.md):** lo que la institución es capaz de hacer, independiente de cómo se organiza (se define en `SE-614`).
- **[Decisión de arquitectura](../../../glosario/entradas/d/decision-de-arquitectura.md):** elección con consecuencias duraderas entre alternativas, con un responsable final.
- **[RACI](../../../glosario/entradas/r/raci.md):** matriz con cuatro roles por decisión: responsable que ejecuta (R), responsable final (A), consultado (C) e informado (I).
- **[Responsable final](../../../glosario/entradas/r/responsable-final.md):** la persona o rol que responde por la decisión ante la institución; solo uno por decisión.
- **[Especialidad](../../../glosario/entradas/e/especialidad.md):** conjunto de decisiones que una función de arquitectura toma como propias.
- **[Criterio de desempate](../../../glosario/entradas/c/criterio-de-desempate.md):** regla escrita que dice quién decide cuando dos especialidades coinciden.

## Ejemplo mínimo

Tres decisiones y cuatro especialidades:

```text
D1 Elegir el motor de base de datos        DAT=A  SWA=C  INF=C
D2 Definir las zonas de red                INF=A  SEC=R  CLD=C
D3 Aprobar una excepción de estándar       EA=A   SEC=C  TEC=C
```

Cada decisión tiene exactamente una A, de modo que el verificador no reporta problemas. En D1 quien responde (DAT) también ejecuta, y el programa lo acepta: exige al menos una A o una R. Si DAT delegara la ejecución en el equipo de software, se anotaría `SWA=R` y SWA dejaría de ser solo consultado. Con `INF=C` se deja constancia de que infraestructura opina, pero no decide.

## Ejemplo profesional

El caso completo de Valle Claro tiene 16 decisiones (desde «priorizar capacidades donde invertir» hasta «definir las interfaces del sistema de emergencias») y 15 especialidades. El programa lo valida en milisegundos:

```text
python scripts/experiments_part51_a.py 613
Decisiones: 16; especialidades: 15
Problemas del RACI vigente: ninguno
Problemas de un RACI roto a propósito: ['D05: 2 responsables finales', 'D13: 0 responsables finales', 'D13: nadie ejecuta']
```

La carga por especialidad muestra a seguridad en 11 decisiones, 3 decididas o ejecutadas; a empresarial y software con 4 de 6. El conteo de pares muestra que 41 de 105 pares nunca coinciden: la mayoría de las especialidades se tocan poco, y la regla se concentra en unos pocos pares. El primer entregable de un arquitecto empresarial nuevo es esta matriz con firmas.

## Práctica guiada

1. Copia las 16 decisiones del caso y añade cuatro propias de tu organización.
2. Antes de ejecutar, predice cuáles dos especialidades comparten más decisiones y anota el número.
3. Ejecuta `python scripts/experiments_part51_a.py 613` y compara con tu predicción.
4. Rompe la matriz: pon dos A en una decisión y quita todos los R de otra; confirma que el verificador las reporta.
5. Para los tres pares que más coinciden, escribe una regla de una línea («si hay disputa entre seguridad y nube sobre el proveedor, decide X porque Y»).
6. Entrega `mapa-de-decisiones.md` con la matriz, los pares y las reglas.

## Ejercicios

1. Explica en dos líneas la diferencia entre arquitectura de soluciones y arquitectura de software usando una decisión de cada una.
2. En la matriz, ¿qué pasa si una decisión tiene la A en una especialidad y la única R en otra que no pertenece a su organización? ¿Qué hace el verificador y qué debería hacer un humano?
3. Un jefe pide que el «arquitecto principal» sea A de todas las decisiones. ¿Qué problema operativo crea y qué alternativa propones?
4. Elige un par que nunca coincide en el caso y explica por qué es razonable.
5. Rediseña la matriz para una institución de tres personas: ¿qué especialidades se funden y cómo se conserva el sombrero con que se decide?

## Reto verificable

Añade al verificador una comprobación que detecte una especialidad que es A de más de ocho decisiones y la informe como riesgo de cuello de botella. Pruébala con una matriz construida para activarla y otra para que no se active; ambas pruebas deben ser automáticas.

## Caso conductor

En Valle Claro, la matriz de 16 decisiones se firmó antes de elegir la base de datos. Cuando seguridad y nube discreparon sobre la región del proveedor, el criterio escrito («la ubicación de datos personales la decide seguridad; el costo, nube») resolvió la discusión en una reunión corta. La matriz no impidió el conflicto: dejó claro quién respondía por cada parte.

## Preguntas frecuentes

### ¿Es obligatorio tener las 15 especialidades?

No. La matriz sirve aunque una persona las cubra todas: lo que exige es que declare con qué sombrero decide cada cosa.

### ¿El arquitecto empresarial manda sobre las demás?

No por definición. Decide las preguntas que le son propias (capacidades, estándares, excepciones) y es consultado en las demás.

### ¿Dónde queda el arquitecto de soluciones en la nube?

Es una función con foco en una solución concreta de punta a punta; su relación con el arquitecto de nube se distingue en el rol correspondiente, que otra clase del programa desarrolla. Aquí basta saber que una decisión de proveedor no es lo mismo que diseñar la solución que lo usa.

### ¿Un RACI no es burocracia?

Lo es si se llena sin decidir nada. Lo útil es que obliga a escribir, antes del conflicto, quién responde.

## Fallo controlado y diagnóstico

**Fallo.** Tras dos meses, nadie sabe quién debe aprobar una excepción de estándar, y se acumulan cinco sin resolver.

**Diagnóstico paso a paso.** (1) Se abre la matriz: la decisión «aprobar una excepción» tiene A en empresarial. (2) Se verifica la bitácora de la última reunión: la excepción la aprobó una persona de infraestructura. (3) Se comprueba que no existe un documento que delegue esa autoridad. (4) Se concluye que la matriz decía una cosa y la práctica otra.

**Corrección.** O se delega por escrito con un límite (por ejemplo, excepciones de riesgo bajo) o se hace cumplir la matriz. La lección es que una matriz que no gobierna lo que ocurre es peor que no tenerla, porque da una falsa sensación de orden.

## Errores comunes y cómo corregirlos

- **Usar el título como unidad de análisis.** Corrige listando decisiones.
- **Dos responsables finales.** Corrige con una sola A y, si hace falta, un criterio de desempate.
- **Sin ejecutor.** Corrige exigiendo al menos una R o que la A ejecute.
- **Todo consultado a todos.** Corrige limitando C a quien aporta información que cambia la decisión.
- **Matriz que no se revisa.** Corrige con una revisión periódica y con el verificador en el repositorio.

## Entorno y archivos clave

- `scripts/experiments_part51_a.py`: función `e613` con el catálogo de 16 decisiones, el verificador y los conteos; se ejecuta con `python scripts/experiments_part51_a.py 613`.
- `scripts/experiments_part51_lab.py`: datos sintéticos de la Municipalidad de Valle Claro (semilla 51).
- `scripts/figures_part51_a.py`: las tres figuras de la clase.
- Solo biblioteca estándar de Python; el experimento se ejecuta en milisegundos.

## Seguridad, ética y accesibilidad

La matriz es un instrumento de poder: decide quién puede decidir. Revisa que no concentre toda la autoridad en un cargo por costumbre y que las decisiones sobre datos personales tengan a quien responde por la privacidad ([Parte 38](../../part-38-seguridad-privacidad-y-cumplimiento/README.md)). Los datos son sintéticos; en una organización real la matriz puede mostrar conflictos internos y debe tratarse con la sensibilidad que corresponde. Las figuras llevan texto alternativo con las cifras, y el mapa de calor escribe el número en cada celda para no depender del color.

## Puente hacia el trabajo con agentes

Un agente que ayuda a una institución puede proponer una decisión de arquitectura sin saber quién responde por ella. Exige que cada propuesta cite la fila de la matriz que la autoriza, que declare con qué especialidad se propone y que nombre a los consultados. Revisa que el agente no aprueba su propia propuesta ni se asigna una A: una persona responde.

## Transferencia

Elige una decisión reciente de tu organización que se discutió más de lo esperado. Reconstruye quién debía decidir, quién ejecutó y a quién se consultó. Escribe qué regla habría evitado la discusión y cuál es el costo de mantener esa regla.

## Evaluación y evidencia

| Criterio | Evidencia aceptable | Rechazo |
|---|---|---|
| Decisiones | Lista concreta con verbo y objeto | «Temas de arquitectura» |
| Responsable final | Una A por decisión | Dos A o ninguna |
| Ejecución | Al menos una R o A que ejecuta | «El equipo» |
| Coincidencias | Pares medidos y regla de desempate | «Nos coordinamos» |
| Verificación | Salida del programa con matriz buena y rota | Revisión visual solamente |

## Fuentes

- The Open Group. [The TOGAF Standard, 10th Edition](https://pubs.opengroup.org/togaf-standard/).
- IEEE Computer Society. [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering).
- ISO/IEC/IEEE. [42010:2022 Software, systems and enterprise — Architecture description](https://www.iso.org/standard/74393.html).

## Límites y siguiente paso

Las 15 especialidades, las 16 decisiones y las letras son una propuesta del autor para una institución ficticia; no describen la práctica de ninguna organización ni un reparto normativo. No se evaluó ningún marco de gobierno de TI. El siguiente paso, `SE-614`, define qué es una capacidad y cómo priorizarlas, que es la decisión que esta matriz asigna a la arquitectura empresarial.

## Glosario

| Término | Definición breve |
|---|---|
| Arquitectura empresarial | Alineación de capacidades, procesos, datos, aplicaciones y tecnología con el propósito |
| Decisión de arquitectura | Elección con consecuencias duraderas y un responsable final |
| RACI | Matriz R, A, C, I de roles por decisión |
| Responsable final | Quien responde por la decisión; uno solo |
| Criterio de desempate | Regla escrita para cuando dos especialidades coinciden |

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Arquitectura empresarial](../../../glosario/entradas/a/arquitectura-empresarial.md) · [Capacidad](../../../glosario/entradas/c/capacidad.md) · [Criterio de desempate](../../../glosario/entradas/c/criterio-de-desempate.md) · [Decisión de arquitectura](../../../glosario/entradas/d/decision-de-arquitectura.md) · [Especialidad](../../../glosario/entradas/e/especialidad.md) · [RACI](../../../glosario/entradas/r/raci.md) · [Responsable final](../../../glosario/entradas/r/responsable-final.md).

---

[← SE-612 — Proyecto: sistema de ML operable con evidencia](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-50-machine-learning-en-produccion-y-mlops/se-612-proyecto-sistema-de-ml-operable-con-evidencia/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-613.html) · [SE-614 — Estrategia, capacidades y cadena de valor →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-614-estrategia-capacidades-y-cadena-de-valor/README.md)
