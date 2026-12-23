# SE-P51-C003 — TOGAF: ADM, repositorio, bloques de arquitectura y contratos

[← SE-P51-C002 — Estrategia, capacidades y cadena de valor](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c002-estrategia-capacidades-y-cadena-de-valor/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C003.html) · [SE-P51-C004 — Marcos y estándares comparados: Zachman, FEAF, ISO 42010, 4+1 y ATAM →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c004-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que puedas leer TOGAF como lo que es, una caja de herramientas con un método central, y no como un recetario ni como un sinónimo de «arquitectura empresarial». Su pieza más conocida es el **ADM** (*Architecture Development Method*, método de desarrollo de la arquitectura): un ciclo de fases que va de la visión a la gestión del cambio, con los requisitos en el centro. Lo que sabrás hacer es adaptarlo a una institución concreta, reconocer cuándo se usa como cascada (error frecuente) y comprobar con un programa que una bitácora de trabajo respeta sus dependencias mínimas.

**Por qué aparece aquí.** `SE-P51-C001` repartió decisiones y `SE-P51-C002` priorizó capacidades; TOGAF ofrece un método para convertir esa priorización en una arquitectura objetivo, una hoja de ruta y un gobierno. Es el marco más citado en ofertas de arquitectura empresarial y también el más mal usado: se adopta completo, se produce papel y no cambia nada. La clase muestra cómo tomar de él lo útil. Prepara `SE-P51-C004`, que lo compara con otros marcos.

**Error conceptual que debe corregir.** Creer que el ADM es una secuencia que se recorre una vez de la A a la H. El propio estándar lo presenta como un ciclo que se itera, que se puede recorrer parcialmente y que se adapta; la cascada es una lectura posible pero no la única. La segunda corrección: creer que TOGAF «certifica» una arquitectura. Es un marco de método; no define qué arquitectura es buena para tu institución.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántos hallazgos produce una bitácora que salta de la visión directamente a las soluciones. Después ejecutas un verificador sobre tres bitácoras y analizas una tabla de bloques de arquitectura.

**Evidencia de aprendizaje.** `adm-adaptado.md` con las fases que tu organización usaría y por qué, la bitácora de un ciclo con iteraciones, y una tabla de bloques de arquitectura con su solución candidata.

**Límite de la conclusión.** El verificador implementa un subconjunto didáctico de dependencias del ADM (qué fases deben haberse hecho antes de otra y que los requisitos se actualicen), definido por el autor a partir de la lectura del método; no es una conformidad oficial con TOGAF ni sustituye al estándar. No se evaluó la certificación TOGAF.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [The Open Group, TOGAF Standard, 10.ª edición](https://pubs.opengroup.org/togaf-standard/) | Describe el ADM como ciclo de fases con gestión de requisitos central, el repositorio de arquitectura, los bloques de arquitectura y los contratos de arquitectura y el gobierno. | No obliga a seguir todas las fases ni valida que una arquitectura sea adecuada. |
| [The Open Group, ArchiMate 3.2](https://pubs.opengroup.org/architecture/archimate3-doc/) | Es el lenguaje de modelado con el que The Open Group acompaña a TOGAF. | No es parte obligatoria del método. |
| [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html) | Pide describir la arquitectura con puntos de vista y vistas relacionados con partes interesadas. | No es un método de desarrollo. |

## Antes de empezar

Recupera lo aprendido en `SE-P51-C002`: las capacidades priorizadas. La pregunta activa es: **si pudieras volver una vez a la fase anterior en medio de un proyecto de arquitectura, ¿qué señal te haría hacerlo y quién lo autorizaría?**

## Prerrequisitos

- Haber completado `SE-P51-C001` y `SE-P51-C002`.
- Saber qué es un ciclo iterativo frente a una cascada.
- Python 3.11 o posterior.

## Problema auténtico

La municipalidad contrató una consultora que entregó un documento de 240 páginas titulado «Arquitectura objetivo TOGAF». Tenía las fases A a H, un diagrama por fase y ninguna decisión. Seis meses después nada cambió: los requisitos del documento no coincidían con los del equipo y nadie volvió a abrirlo. El método se aplicó como entrega y no como práctica.

El ADM no pide documentos; pide un ciclo en que cada fase produce una salida que alimenta a la siguiente, los requisitos se mantienen vivos y el gobierno compara lo construido con lo previsto. La diferencia entre usarlo bien o mal se ve en la bitácora: si el trabajo vuelve atrás cuando aparece un hallazgo, si los requisitos cambian cuando cambia el mundo, y si cada decisión deja un rastro.

## Objetivos observables

Al terminar podrás:

1. nombrar las fases del ADM y explicar qué produce cada una y qué la alimenta;
2. explicar qué papel cumple la gestión de requisitos y por qué está en el centro del ciclo;
3. distinguir un bloque de arquitectura (ABB) de un bloque de solución (SBB) y emparejarlos para detectar necesidades sin solución;
4. verificar con un programa que una bitácora de fases respeta dependencias mínimas y actualiza requisitos;
5. adaptar el ADM a una institución, justificando qué fases se omiten o se acortan.

## Mapa conceptual

![Diagrama de flujo con 10 pasos. Recorrido: «Preliminar: principios y capacidad de arquitectura» y «Gestión de requisitos»; luego «A Visión»; luego «B Negocio»; luego «C Sistemas de información: datos y aplicaciones»; luego «D Tecnología»; luego «E Oportunidades y soluciones»; luego «F Planificación de la migración»; luego «G Gobierno de la implementación»; luego «H Gestión del cambio». Retornos: «H Gestión del cambio» lleva a «A Visión».](../../../site/assets/figures/mermaid-1aeb3bc064.svg)

**Cómo leer el diagrama:** empieza en «Preliminar: principios y capacidad de arquitectura» y «Gestión de requisitos» y sigue las flechas hasta el final del recorrido. Las flechas discontinuas de color coral son retornos: «H Gestión del cambio» lleva a «A Visión».

## Temas y por qué importan

- **Fases con salidas.** Cada fase tiene entradas, salidas y pasos; su valor está en lo que se decide, no en el documento.
- **Requisitos en el centro.** Si no se actualizan, el ciclo describe una institución que ya no existe.
- **Iteración.** Volver a una fase anterior es parte del método.
- **Repositorio y contratos.** El repositorio guarda lo producido; los contratos obligan a quien implementa.
- **ABB y SBB.** Separar lo que se necesita de lo que lo cumple evita comprar una solución antes de definir el problema.
- **Adaptación.** El propio marco prevé adaptarlo; una institución pequeña no necesita todo.

## Conceptos y decisiones

### 1. Las fases y lo que cada una responde

**Preliminar:** ¿qué principios y qué capacidad de arquitectura tiene la institución? **A, Visión:** ¿qué se quiere lograr y para quién? **B, Negocio:** ¿cómo opera y cómo debería? **C, Sistemas de información:** ¿qué datos y qué aplicaciones? **D, Tecnología:** ¿sobre qué se ejecuta? **E, Oportunidades y soluciones:** ¿qué proyectos cierran las brechas? **F, Planificación de la migración:** ¿en qué orden y con qué costo? **G, Gobierno de la implementación:** ¿cómo se asegura que lo construido sigue la arquitectura? **H, Gestión del cambio:** ¿qué cambia en el mundo que obliga a revisar?

### 2. La gestión de requisitos

Está en el centro porque todas las fases la consultan y la modifican. Si una fase produce un hallazgo que cambia un requisito y no se anota, la siguiente trabaja sobre uno obsoleto. El verificador de la clase lo trata como regla: una fase (salvo la preliminar) debe actualizar o confirmar requisitos.

### 3. Dependencias mínimas

Hay un orden mínimo que no se debe saltar: no tiene sentido planificar oportunidades y soluciones (E) sin haber descrito el negocio (B), los sistemas (C) y la tecnología (D); ni planificar la migración (F) sin E; ni gobernar la implementación (G) sin F. El verificador lo expresa como un conjunto de fases necesarias previas por fase. Es una simplificación del autor: el estándar admite recorridos distintos con justificación.

### 4. Iteración legítima

La bitácora iterativa de la clase hace Preliminar, A, B, C, D, vuelve a B (porque el diseño de sistemas reveló un proceso mal descrito), sigue con E, F, G, H y abre un nuevo ciclo con A y B. Tiene 12 pasos y ningún hallazgo. Volver atrás no rompe nada; sí lo rompe saltar sin base.

### 5. Bloques de arquitectura y de solución

Un **bloque de arquitectura** (ABB) describe una capacidad requerida de forma abstracta («gestionar identidad ciudadana»); un **bloque de solución** (SBB) describe lo que la cumple («plataforma de identidad X»). La tabla de emparejamiento muestra necesidades sin solución (identidad ciudadana), con solución solo legada (permisos de edificación, integración de sistemas) y cumplidas con solución vigente (atención en línea, datos abiertos).

### 6. Repositorio y contratos

El **repositorio de arquitectura** guarda lo producido (principios, modelos, decisiones, normas). El **contrato de arquitectura** es un acuerdo entre quien gobierna y quien implementa: qué debe cumplir el proyecto, qué desvíos se admiten y quién los aprueba. Sin contrato, el gobierno es una opinión.

### 7. Cuándo no usarlo

Con un equipo de tres personas y un solo sistema, el ADM completo es desproporcionado. Se toman tres piezas: la visión, el registro de decisiones y una revisión periódica. Adoptar todo el marco sin necesidad es una forma de burocracia.

## El ciclo y sus fases

La primera figura muestra las fases y su relación con los requisitos.

![Ciclo de nueve fases alrededor de la gestión de requisitos: preliminar, visión, negocio, sistemas de información, tecnología, oportunidades, migración, gobierno de la implementación y gestión del cambio.](../../../content/part-51/figures/se-p51-c003-adm.svg)

**Cómo leer la figura.** Las cajas son fases; las flechas, el orden habitual. El recuadro central es la gestión de requisitos, que no es una fase más sino una actividad continua que toca a todas. Mira que la flecha vuelve de H a la fase preliminar: el ciclo no termina. **Dónde deja de valer:** la figura es una simplificación; el estándar permite recorridos parciales y paralelos que un anillo no muestra.

## Una bitácora que respeta el método

La segunda medida revisa tres bitácoras con el verificador.

![Línea de tiempo con una fila por fase y los doce pasos de una bitácora iterativa: preliminar, A, B, C, D, vuelta a B, E, F, G, H, nueva vuelta a A y B.](../../../content/part-51/figures/se-p51-c003-bitacoras.svg)

**Cómo leer la figura.** Cada fila es una fase y cada segmento un paso, de izquierda a derecha. Mira la fase B: aparece tres veces, dos de ellas como vuelta. La bitácora no tiene hallazgos; la que salta de A a E tiene 3 y la que no gestiona requisitos, 5. **Dónde deja de valer:** una bitácora limpia no prueba que el contenido de cada fase sea bueno; el verificador comprueba orden y gestión de requisitos, no calidad.

## Necesidades y soluciones

La tercera figura empareja bloques de arquitectura con bloques de solución.

![Cinco bloques de arquitectura emparejados con sus soluciones candidatas: dos con solución vigente, dos que dependen solo de aplicaciones legadas y uno sin ninguna solución, la identidad ciudadana.](../../../content/part-51/figures/se-p51-c003-bloques.svg)

**Cómo leer la figura.** A la izquierda, lo que se necesita; a la derecha, lo que lo cumple hoy; el color indica el estado. La línea discontinua marca la necesidad sin solución. **Dónde deja de valer:** el emparejamiento se hizo por inspección de un inventario ficticio; una solución puede cumplir solo en parte una necesidad y la figura no lo muestra. 13 de las 18 aplicaciones quedan fuera del alcance de la tabla.

## Definiciones de trabajo

- **[ADM](../../../glosario/entradas/a/adm.md):** método de desarrollo de arquitectura de TOGAF, un ciclo de fases con requisitos en el centro.
- **[Fase](../../../glosario/entradas/f/fase.md):** etapa del ciclo con entradas, pasos y salidas definidos.
- **[Bloque de arquitectura (ABB)](../../../glosario/entradas/b/bloque-de-arquitectura.md):** capacidad requerida descrita de forma abstracta.
- **[Bloque de solución (SBB)](../../../glosario/entradas/b/bloque-de-solucion.md):** producto o componente concreto que cumple un ABB.
- **[Repositorio de arquitectura](../../../glosario/entradas/r/repositorio-de-arquitectura.md):** almacén de lo producido por el trabajo de arquitectura.
- **[Contrato de arquitectura](../../../glosario/entradas/c/contrato-de-arquitectura.md):** acuerdo entre gobierno e implementación sobre qué debe cumplirse y qué desvíos se aceptan.
- **[Iteración](../../../glosario/entradas/i/iteracion.md):** volver a una fase anterior por un hallazgo posterior.

## Ejemplo mínimo

Un verificador de cinco líneas de lógica:

```text
NEEDS = {"B": ["A"], "C": ["A","B"], "D": ["A"], "E": ["B","C","D"], "F": ["E"], "G": ["F"], "H": ["G"]}
log = [("Preliminar", True), ("A", True), ("E", True)]
-> paso 3: fase E sin la fase B previa
-> paso 3: fase E sin la fase C previa
-> paso 3: fase E sin la fase D previa
```

La bitácora salta de A a E; el verificador la rechaza con tres hallazgos. Si se añaden B, C y D antes de E, pasa. Si una de esas fases se hizo con «requisitos sin actualizar» (`False`), el verificador agrega otro hallazgo.

## Ejemplo profesional

Resultado de ejecutar los tres casos:

```text
python scripts/experiments_part51_a.py 615
- iterativo con vuelta a B: 12 pasos, 0 hallazgos
- salta de A a E: 5 pasos, 3 hallazgos
- sin gestión de requisitos: 6 pasos, 5 hallazgos
SBB sin ABB en este alcance: 13 de 18
```

La tabla de bloques muestra que «gestionar identidad ciudadana» no tiene solución y que «gestionar permisos de edificación» y «integrar sistemas» dependen solo del sistema de permisos y del bus, ambos legados. Eso ordena la fase E: cerrar la brecha de identidad primero (es nueva y sin deuda) y encapsular lo legado antes de reemplazarlo. El número que más importa es 13 de 18: el alcance de esta visión deja fuera casi tres cuartos del inventario, y eso debe quedar escrito.

## Práctica guiada

1. Escribe la bitácora de un ciclo real o planeado de tu organización con al menos una iteración.
2. Antes de ejecutar, predice cuántos hallazgos tendrá una bitácora que omite la fase D.
3. Ejecuta `python scripts/experiments_part51_a.py 615` y compara.
4. Rompe una bitácora a propósito de dos formas distintas y confirma los hallazgos.
5. Arma la tabla de ABB y SBB para tres capacidades de la clase anterior.
6. Entrega `adm-adaptado.md`.

## Ejercicios

1. Explica en dos líneas por qué la gestión de requisitos está en el centro.
2. Una institución de cinco personas quiere adoptar «TOGAF completo». Propón una adaptación de tres fases.
3. En la tabla de bloques, ¿qué haces con un SBB que no tiene ABB?
4. Dibuja el ciclo para un proyecto en que el diseño de tecnología (D) cambia un requisito de negocio (B). ¿Qué fases se repiten y cuáles no?
5. Redacta tres cláusulas de un contrato de arquitectura para el proyecto de permisos.

## Reto verificable

Amplía el verificador para que reporte una bitácora que nunca vuelve a la fase A tras la H (el ciclo no se cierra) como advertencia, no como error. Pruébalo con una bitácora que cierra y otra que no.

## Caso conductor

Valle Claro adaptó el ADM a seis pasos: visión, negocio, sistemas y tecnología en una sola sesión, oportunidades, migración y gobierno, con una revisión trimestral que hace de fase H. Mantuvo el repositorio en una carpeta compartida y firmó un contrato de arquitectura con cada proyecto. El resultado verificable es la bitácora, no el tamaño del documento.

## Preguntas frecuentes

### ¿Debo certificarme en TOGAF?

La certificación acredita conocimiento del marco, no la calidad de tu arquitectura. Puede ser un requisito de empleo; no lo es para aplicar el método.

### ¿ADM significa cascada?

No. El ciclo se itera y se puede recorrer parcialmente.

### ¿Qué es un contrato de arquitectura?

Un acuerdo entre quien gobierna la arquitectura y quien implementa un proyecto sobre lo que debe cumplirse y quién aprueba los desvíos.

### ¿Se puede usar TOGAF con metodologías ágiles?

Sí, adaptándolo: ciclos cortos, decisiones registradas y revisión continua. La adaptación es parte del marco.

## Fallo controlado y diagnóstico

**Fallo.** La arquitectura objetivo aprobada no refleja un cambio legal ocurrido tres meses antes.

**Diagnóstico paso a paso.** (1) Se revisa la bitácora: la última actualización de requisitos es previa al cambio. (2) La fase H (gestión del cambio) no se ejecutó. (3) El repositorio no registra el cambio legal. (4) Se concluye que el ciclo se cerró sin vigilar el entorno.

**Corrección.** Se agrega un disparador de fase H: cualquier cambio legal o presupuestario relevante abre una iteración. La lección es que el ADM no se protege solo; sin esa vigilancia la arquitectura envejece sin que nadie lo note.

## Errores comunes y cómo corregirlos

- **Usarlo como cascada.** Corrige iterando y registrando el motivo de cada vuelta.
- **Producir documentos sin decisiones.** Corrige exigiendo una decisión y un responsable por fase.
- **Requisitos sin actualizar.** Corrige con una regla verificable.
- **Adoptarlo completo en una organización pequeña.** Corrige con una adaptación justificada.
- **Confundir ABB con SBB.** Corrige separando lo necesario de lo que lo cumple.

## Entorno y archivos clave

- `scripts/experiments_part51_a.py`: función `e615` y el verificador `adm_check`; se ejecuta con `python scripts/experiments_part51_a.py 615`.
- `scripts/figures_part51_a.py`: las tres figuras de la clase.
- Solo biblioteca estándar de Python.

## Seguridad, ética y accesibilidad

Las decisiones de arquitectura afectan a personas que no participan en ellas. Registra en la fase A quién queda fuera de la conversación (ciudadanía, personas con discapacidad, funcionarios de base) y cómo se los consulta. El repositorio de arquitectura puede contener detalles que ayudan a un atacante: clasifica su acceso ([Parte 38](../../part-38-seguridad-privacidad-y-cumplimiento/README.md)). Las figuras llevan texto alternativo y no dependen solo del color.

## Puente hacia el trabajo con agentes

Un agente puede redactar documentos de fase con fluidez y vacío. Exige que cada salida cite el requisito que atiende, que la bitácora registre quién aprobó, y que el agente no marque una fase como terminada: lo hace la persona que responde. Ejecuta el verificador sobre lo que el agente propone antes de leerlo.

## Transferencia

Escribe la bitácora de la última vez que tu organización tomó una decisión de arquitectura grande, aunque no usara TOGAF. Pásala por el verificador. Anota qué fase no se hizo y qué costó.

## Evaluación y evidencia

| Criterio | Evidencia aceptable | Rechazo |
|---|---|---|
| Fases | Salidas y decisiones por fase | Diagrama sin contenido |
| Requisitos | Actualización registrada en cada fase | «Se mantienen» |
| Iteración | Motivo de cada vuelta | Cascada sin vueltas |
| Bloques | Tabla de ABB y SBB con estado | Lista de productos |
| Verificación | Salida del programa sobre bitácora buena y rota | Revisión visual |

## Fuentes

- The Open Group. [The TOGAF Standard, 10th Edition](https://pubs.opengroup.org/togaf-standard/).
- The Open Group. [ArchiMate 3.2 Specification](https://pubs.opengroup.org/architecture/archimate3-doc/).
- ISO/IEC/IEEE. [42010:2022 Architecture description](https://www.iso.org/standard/74393.html).

## Límites y siguiente paso

El verificador codifica un subconjunto de dependencias entre fases definido por el autor; no es una prueba de conformidad con TOGAF. Las bitácoras y la tabla de bloques son ficticias. No se evaluó ninguna herramienta ni certificación. El siguiente paso, `SE-P51-C004`, compara TOGAF con otros marcos y estándares para distinguir qué es un marco, un estándar, un método, una notación y una herramienta.

## Glosario

| Término | Definición breve |
|---|---|
| ADM | Método de desarrollo de arquitectura de TOGAF, en ciclo |
| ABB | Bloque de arquitectura: capacidad requerida, abstracta |
| SBB | Bloque de solución: lo concreto que la cumple |
| Repositorio de arquitectura | Almacén de lo producido |
| Contrato de arquitectura | Acuerdo entre gobierno e implementación |

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [ADM](../../../glosario/entradas/a/adm.md) · [Bloque de arquitectura](../../../glosario/entradas/b/bloque-de-arquitectura.md) · [Bloque de solución](../../../glosario/entradas/b/bloque-de-solucion.md) · [Contrato de arquitectura](../../../glosario/entradas/c/contrato-de-arquitectura.md) · [Fase](../../../glosario/entradas/f/fase.md) · [Iteración](../../../glosario/entradas/i/iteracion.md) · [Repositorio de arquitectura](../../../glosario/entradas/r/repositorio-de-arquitectura.md).

---

[← SE-P51-C002 — Estrategia, capacidades y cadena de valor](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c002-estrategia-capacidades-y-cadena-de-valor/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C003.html) · [SE-P51-C004 — Marcos y estándares comparados: Zachman, FEAF, ISO 42010, 4+1 y ATAM →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c004-marcos-y-estandares-comparados-zachman-feaf-iso-42010-4-1-y-atam/README.md)
