# SE-P51-C002 — Estrategia, capacidades y cadena de valor

[← SE-P51-C001 — Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C002.html) · [SE-P51-C003 — TOGAF: ADM, repositorio, bloques de arquitectura y contratos →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c003-togaf-adm-repositorio-bloques-de-arquitectura-y-contratos/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que puedas responder, con una medida y no con una opinión, la pregunta con que empieza toda arquitectura empresarial: ¿dónde conviene invertir primero? Una **capacidad** describe lo que la institución sabe hacer (por ejemplo, autorizar permisos de edificación) sin decir con qué sistema, en qué área ni con qué proceso. Esa abstracción permite comparar cosas distintas, priorizarlas por importancia y por brecha de madurez, y ver qué aplicaciones las sostienen.

**Por qué aparece aquí.** `SE-P51-C001` repartió las decisiones entre especialidades; la primera, «priorizar capacidades donde invertir», es de arquitectura empresarial. Esta clase la hace ejecutable sobre la *Municipalidad de Valle Claro*: 14 capacidades, 18 aplicaciones y una pregunta de presupuesto. Prepara `SE-P51-C003`, donde el método TOGAF usa esta priorización como entrada de su fase de visión.

**Error conceptual que debe corregir.** Confundir capacidad con departamento, con sistema o con proceso. «Dirección de obras» es un área; «Sistema de permisos» es una aplicación; «Tramitar un permiso» es un proceso; «Permisos de edificación» es la capacidad que los tres sirven. La segunda corrección: creer que el puntaje de prioridad decide. Ordena la conversación, pero un empate (aquí hay tres capacidades con 10 puntos) se resuelve con dependencias, riesgo y plazo, no con el número.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántas de las 14 capacidades concentran dos tercios de la prioridad. Después ejecutas el cálculo, comparas y cruzas la prioridad con el estado de las aplicaciones.

**Evidencia de aprendizaje.** `mapa-de-capacidades.md` con las capacidades de una organización tuya, importancia, madurez actual y meta, prioridad calculada, aplicaciones que las sostienen y las tres que dependen de sistemas legados.

**Límite de la conclusión.** Las 14 capacidades, sus importancias y sus madureces son supuestos del autor para una institución ficticia. La prioridad es una fórmula de ordenamiento (importancia por brecha), no una medida de valor. No se estimó ningún costo ni beneficio.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [The Open Group, TOGAF Standard, 10.ª edición](https://pubs.opengroup.org/togaf-standard/) | Usa la capacidad de negocio como elemento de la arquitectura de negocio y describe la planificación basada en capacidades. | No fija una escala de madurez ni una fórmula de prioridad. |
| [The Open Group, ArchiMate 3.2](https://pubs.opengroup.org/architecture/archimate3-doc/) | Define la capacidad como un elemento de estrategia y la relaciona con los procesos y servicios que la realizan. | No indica cómo medirla ni priorizarla. |
| [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html) | Pide que la descripción de arquitectura parta de las preocupaciones de las partes interesadas. | No dice cuáles son las capacidades de una institución. |

## Antes de empezar

Recupera lo aprendido en `SE-P51-C001`: las decisiones tienen un responsable final. La pregunta activa es: **si el presupuesto alcanzara solo para mejorar tres cosas de tu organización este año, ¿cuáles serían, qué criterio usaste y qué sistema sostiene cada una?**

## Prerrequisitos

- Haber completado `SE-P51-C001` (decisión y responsable final).
- Saber leer una tabla de doble entrada y sacar un porcentaje.
- Python 3.11 o posterior.

## Problema auténtico

El alcalde de Valle Claro pregunta qué se debe mejorar primero. Obras dice permisos; informática, el bus de integración; transparencia, los datos abiertos; atención ciudadana, el CRM. Cada área tiene razón desde su lugar y cada una trae su propia lista de sistemas. Sin un lenguaje común no se pueden comparar: «reemplazar el bus» y «publicar datos abiertos» no son del mismo tipo.

La arquitectura empresarial propone mirar un nivel más arriba: ¿qué capacidades necesita la municipalidad, cuánto importa cada una, qué tan madura es hoy y qué tan madura debería ser? Con eso se calcula una prioridad y, aparte, se anota qué aplicaciones sostienen cada capacidad. El bus de integración, por ejemplo, no sostiene ninguna capacidad de negocio por sí mismo: es infraestructura que otras usan.

## Objetivos observables

Al terminar podrás:

1. distinguir capacidad, proceso, aplicación y área con ejemplos de una misma institución;
2. calcular una prioridad como importancia por brecha de madurez y explicar qué ordena y qué no;
3. cruzar capacidades con aplicaciones y detectar capacidades sin sistema, con muchos sistemas y sistemas sin capacidad;
4. identificar las capacidades importantes que dependen de sistemas legados o de planillas;
5. dibujar una cadena de valor que ubique las capacidades y marque las de mayor prioridad.

## Mapa conceptual

![Diagrama de flujo con 8 pasos. Recorrido: «Estrategia: propósito y metas»; luego «Capacidades»; luego «Importancia 1-5», «Madurez hoy y meta» y «Aplicaciones que la sostienen»; luego «Prioridad = importancia × brecha» y «Estado: vigente, legado o planilla»; luego «Hoja de ruta».](../../../site/assets/figures/mermaid-9c71820b31.svg)

**Cómo leer el diagrama:** empieza en «Estrategia: propósito y metas» y sigue las flechas hasta el final del recorrido.

## Temas y por qué importan

- **Capacidad frente a proceso y sistema.** Permite comparar áreas distintas con el mismo lenguaje.
- **Importancia y brecha.** La importancia dice cuánto pesa; la brecha dice cuánto falta.
- **Concentración.** Pocas capacidades suelen concentrar la mayoría de la prioridad.
- **Cobertura de aplicaciones.** Una capacidad con cuatro aplicaciones suele tener duplicidad; una sin ninguna, un vacío.
- **Estado de las aplicaciones.** Una capacidad importante que descansa en una planilla es un riesgo.

## Conceptos y decisiones

### 1. Capacidad, proceso, aplicación y área

Una capacidad es una habilidad estable de la institución: *Permisos de edificación*, *Recaudación y tributos*, *Atención ciudadana*. Cambian poco aunque cambien los sistemas y la organización. Un proceso es una secuencia concreta de pasos que la realiza; una aplicación es software que automatiza parte; un área es una unidad organizacional. Una capacidad puede cruzar varias áreas.

### 2. Importancia, madurez y prioridad

Cada capacidad recibe una **importancia** de 1 a 5 (cuánto depende la institución de ella), una **madurez actual** y una **meta** también de 1 a 5. La brecha es meta menos actual. La **prioridad** es importancia por brecha: una capacidad muy importante y muy atrasada sube; una importante pero ya madura no. En el caso, el total es de 70 puntos y las tres primeras (atención ciudadana, permisos de edificación y emergencias) tienen 10 cada una.

### 3. Concentración de la prioridad

Las cinco capacidades de mayor prioridad suman 46 de 70 puntos, 65,7 %: las tres de 10 y dos de las tres de 8 (catastro y gestión territorial, transparencia y datos abiertos, gestión documental; el corte entre las tres de 8 lo decide el orden del identificador, no un criterio de negocio). Esto es útil porque muestra que una hoja de ruta no necesita tocar las 14: cinco concentran dos tercios. Pero cuidado: los tres empates en 10 no se resuelven con el número.

### 4. Qué aplicaciones sostienen cada capacidad

Cada aplicación se asocia a las capacidades que apoya. Tres resultados salen del cruce: ninguna capacidad queda sin aplicación; tres capacidades tienen tres o más aplicaciones (permisos de edificación con 4, patentes comerciales con 4 y tránsito con 3), lo que sugiere duplicidad o fragmentación; y una aplicación, el bus de integración, no sostiene ninguna capacidad de negocio porque es infraestructura compartida.

### 5. Estado y riesgo

Las 18 aplicaciones se clasifican como vigentes (11), legadas (5) o planillas (2). Cuatro capacidades de importancia 4 o 5 dependen de al menos una aplicación legada o planilla: permisos de edificación, patentes comerciales, servicios sociales y gestión documental. Una capacidad importante apoyada en una planilla no es un problema técnico solamente: es un riesgo de continuidad y de control.

### 6. Cadena de valor

La cadena de valor ordena las actividades que crean valor (primarias) y las que las sostienen (de apoyo). Ubicar las capacidades sobre ella muestra qué parte del flujo hacia el ciudadano está más atrasada. Una capacidad de apoyo, como gestión documental, puede frenar una primaria, como permisos, aunque no tenga contacto con el público.

### 7. Cuándo no basta

Una fórmula simple sirve para abrir la conversación. Cuando las capacidades son pocas y las decisiones muy políticas, o cuando las importancias las asigna una sola persona, el cálculo da una precisión aparente. Conviene que dos o tres personas asignen importancia por separado y se registre la dispersión.

## Qué priorizar primero

La primera medida ordena las capacidades por prioridad.

![Barras horizontales con las diez capacidades de mayor prioridad: atención ciudadana, permisos de edificación y emergencias con 10, catastro, transparencia y gestión documental con 8; las cinco primeras concentran 46 de 70 puntos.](../../../content/part-51/figures/se-p51-c002-prioridad.svg)

**Cómo leer la figura.** Cada barra es una capacidad; su largo es importancia por brecha. Mira el escalón entre las tres primeras (10) y las siguientes (8, 5, 4): hay una meseta de empates arriba y una cola después. **Dónde deja de valer:** la prioridad depende de las importancias y madureces asignadas, que son supuestos; con otras personas asignándolas, el orden podría cambiar. Un empate no se desempata con el puntaje.

## Qué sostiene cada capacidad

La segunda medida cruza capacidades con el estado de las aplicaciones.

![Mapa de calor de 14 capacidades por tres estados de aplicación; permisos de edificación se apoya en una aplicación vigente, dos legadas y una planilla, y patentes comerciales en dos vigentes, una legada y una planilla.](../../../content/part-51/figures/se-p51-c002-estado.svg)

**Cómo leer la figura.** Cada fila es una capacidad; cada columna, un estado; el número es cuántas aplicaciones de ese estado la sostienen. Los bordes destacan las celdas de legado y planilla de las dos capacidades con más de tres aplicaciones. Mira las filas con celdas oscuras en «Legado» y «Planilla». **Dónde deja de valer:** cuenta aplicaciones, no cuánto del proceso soporta cada una; una planilla puede sostener el 5 % o el 80 % de una capacidad.

## La cadena de valor

La tercera figura ubica las capacidades en la cadena.

![Cadena de valor con cinco actividades primarias y cinco de apoyo; en coral las capacidades de prioridad 10 u 8 y en gris las de prioridad cero.](../../../content/part-51/figures/se-p51-c002-cadena.svg)

**Cómo leer la figura.** Arriba van las actividades primarias, que producen el servicio al ciudadano; abajo las de apoyo. El color indica la prioridad de la capacidad. Mira cómo gestión documental y transparencia, de apoyo, están en coral junto a tres primarias. **Dónde deja de valer:** la cadena de valor es una forma de ordenar, no un proceso; no muestra dependencias ni flujo de información.

## Definiciones de trabajo

- **[Capacidad](../../../glosario/entradas/c/capacidad.md):** lo que la institución sabe hacer, independiente de áreas, procesos y sistemas.
- **[Importancia](../../../glosario/entradas/i/importancia.md):** valor de 1 a 5 que expresa cuánto depende la institución de la capacidad.
- **[Madurez](../../../glosario/entradas/m/madurez.md):** valor de 1 a 5 de qué tan bien se ejerce hoy (actual) o se pretende ejercer (meta).
- **[Brecha](../../../glosario/entradas/b/brecha.md):** meta menos madurez actual.
- **[Prioridad](../../../glosario/entradas/p/prioridad.md):** importancia por brecha; una ordenación, no un valor económico.
- **[Cadena de valor](../../../glosario/entradas/c/cadena-de-valor.md):** modelo que separa actividades primarias y de apoyo.
- **[Aplicación legada](../../../glosario/entradas/a/aplicacion-legada.md):** software que sigue en uso pero está fuera de soporte, sin responsables claros o difícil de cambiar.

## Ejemplo mínimo

Tres capacidades con importancia (I), madurez actual (H) y meta (M):

```text
Atención ciudadana     I=5  H=2  M=4  -> brecha 2 -> prioridad 10
Gestión de personas    I=3  H=3  M=3  -> brecha 0 -> prioridad 0
Transparencia          I=4  H=1  M=3  -> brecha 2 -> prioridad 8
```

Atención ciudadana y transparencia suben; gestión de personas queda en cero: no necesita inversión, pero se registra para no olvidarla. Si atención ciudadana descansa en una sola aplicación vigente y transparencia en un CMS, el trabajo de la primera no tiene riesgo de plataforma; el de la segunda depende de si el CMS recibe soporte.

## Ejemplo profesional

El cálculo completo de Valle Claro:

```text
python scripts/experiments_part51_a.py 614
Prioridad total: 70
Las 5 capacidades de mayor prioridad concentran 46 de 70 puntos (65,7 %)
Capacidades sin aplicación: ninguna
Capacidades con 3 o más aplicaciones: {'C02': 4, 'C03': 4, 'C08': 3}
Aplicaciones sin capacidad de negocio: ['Bus de integración']
Aplicaciones por estado: {'vigente': 11, 'legado': 5, 'planilla': 2}
```

La conclusión útil no es el orden, sino el cruce: permisos de edificación tiene prioridad 10 y se apoya en cuatro aplicaciones, tres de ellas legadas o planilla; es donde invertir y donde primero hay que reducir la fragmentación. El bus de integración, aunque sin capacidad propia, es lo que une varias; por eso aparece en la hoja de ruta como habilitador, no como destino.

## Práctica guiada

1. Lista 10 a 15 capacidades de una organización tuya (con verbos nominalizados, no áreas).
2. Pide a dos personas que asignen importancia de 1 a 5 por separado; registra las diferencias.
3. Asigna madurez actual y meta; calcula prioridad.
4. Antes de ejecutar el experimento, predice cuántas capacidades concentran dos tercios de la prioridad.
5. Ejecuta `python scripts/experiments_part51_a.py 614` y compara con tu predicción.
6. Cruza con las aplicaciones y marca capacidades importantes que descansan en legado o planilla.
7. Entrega `mapa-de-capacidades.md`.

## Ejercicios

1. Reescribe tres áreas de tu organización como capacidades.
2. Explica por qué «Sistema de permisos» no es una capacidad aunque se parezca a una.
3. Si dos personas asignan importancias muy distintas a una capacidad, ¿qué haces antes de calcular la prioridad?
4. Dos capacidades empatan en 10 puntos: una se apoya en una aplicación vigente, la otra en una planilla. ¿Cuál abordas primero y por qué?
5. Una aplicación no sostiene ninguna capacidad en el cruce. Enumera tres explicaciones posibles y cómo averiguar cuál es.

## Reto verificable

Escribe una función que, dada la lista de capacidades y aplicaciones, devuelva las capacidades con prioridad empatada en el máximo y, para cada una, la cantidad de aplicaciones legadas o planillas que la sostienen, ordenadas por esa cantidad descendente. Pruébala con un caso sin empates y otro con tres.

## Caso conductor

Valle Claro eligió abordar primero atención ciudadana, permisos de edificación y emergencias. El orden entre ellas lo fijó la dependencia: emergencias necesita el catastro, y permisos necesita antes clasificar datos. La prioridad abrió la conversación y las dependencias la cerraron.

## Preguntas frecuentes

### ¿Cuántas capacidades debe tener un mapa?

Las que permitan decidir. Entre 10 y 40 suele ser manejable; más de eso, se agrupan en niveles.

### ¿La capacidad cambia si cambio el sistema?

No. Cambia cómo se realiza, no qué es. Esa estabilidad es lo que la hace útil para planificar.

### ¿Cómo asigno la importancia sin que sea un capricho?

Con criterios escritos (impacto en ciudadanía, obligación legal, ingresos) y con más de una persona. Se registra la dispersión.

### ¿El bus de integración no es importante?

Lo es, pero su importancia viene de lo que habilita; se modela como parte de la tecnología, no como capacidad de negocio.

## Fallo controlado y diagnóstico

**Fallo.** La hoja de ruta prioriza «reemplazar el gestor documental» por su alto puntaje, pero tres meses después los permisos siguen lentos.

**Diagnóstico paso a paso.** (1) Se revisa la tabla: gestión documental tiene prioridad 8; permisos de edificación, 10. (2) Se cruza: permisos se apoya en el sistema de permisos, el gestor y una planilla de inspecciones. (3) Se comprueba que el cuello de botella medido es la revisión técnica, que no depende del gestor. (4) Se concluye que se optimizó un apoyo que no era el límite.

**Corrección.** Se añade a la prioridad una columna de «cuello de botella medido» y se exige, antes de invertir, medir dónde está el límite (se verá con BPMN en `SE-P51-C006`). La lección es que la prioridad por capacidad indica dónde mirar, no qué cambiar.

## Errores comunes y cómo corregirlos

- **Listar áreas como capacidades.** Corrige reescribiendo con nombres de lo que se hace.
- **Importancia asignada por una persona.** Corrige con dos o tres evaluadores y se registra la dispersión.
- **Tomar el puntaje como valor económico.** Corrige diciendo que ordena, no valora.
- **Ignorar las capacidades en cero.** Corrige registrándolas: definen qué no se toca.
- **No cruzar con aplicaciones.** Corrige con la tabla de apoyo y su estado.

## Entorno y archivos clave

- `scripts/experiments_part51_a.py`: función `e614`; se ejecuta con `python scripts/experiments_part51_a.py 614`.
- `scripts/experiments_part51_lab.py`: 14 capacidades, 18 aplicaciones y la tabla de apoyo.
- `scripts/figures_part51_a.py`: las tres figuras de la clase.
- Solo biblioteca estándar de Python.

## Seguridad, ética y accesibilidad

Priorizar capacidades reparte recursos públicos: quien asigna importancias decide quién espera. Documenta los criterios y quién los asignó, y revisa que capacidades de servicios sociales o accesibilidad no queden relegadas por tener menos peso político. Los datos son sintéticos. Las figuras escriben los valores y no dependen solo del color.

## Puente hacia el trabajo con agentes

Un agente puede proponer una lista de capacidades a partir de documentos, pero las importancias y metas son decisiones de personas. Exige que el agente cite el párrafo de que sacó cada capacidad, que no asigne importancia sin criterio escrito y que marque como supuesto lo que no encontró. Revisa especialmente que no invente aplicaciones para completar el cruce.

## Transferencia

Haz el cruce de capacidades y aplicaciones de tu organización. Marca las capacidades con más de tres aplicaciones y las aplicaciones sin capacidad. Escribe qué decisión cambia si esas aplicaciones sin capacidad desaparecieran.

## Evaluación y evidencia

| Criterio | Evidencia aceptable | Rechazo |
|---|---|---|
| Capacidades | Nombres de lo que se hace, no áreas | Lista de departamentos |
| Prioridad | Importancia, madurez, meta y cálculo | Orden sin criterio |
| Cruce | Tabla de aplicaciones con su estado | «Los sistemas están en el CMDB» |
| Riesgo | Capacidades importantes con legado o planilla | Sin análisis |
| Límite | Declara supuestos y dispersión de las importancias | «Valores validados» |

## Fuentes

- The Open Group. [The TOGAF Standard, 10th Edition](https://pubs.opengroup.org/togaf-standard/).
- The Open Group. [ArchiMate 3.2 Specification](https://pubs.opengroup.org/architecture/archimate3-doc/).
- ISO/IEC/IEEE. [42010:2022 Architecture description](https://www.iso.org/standard/74393.html).

## Límites y siguiente paso

Las capacidades, sus importancias, madureces y el estado de las aplicaciones son supuestos del autor sobre una institución ficticia; la fórmula de prioridad es una convención didáctica y no un método normado. No se estimó costo ni beneficio. El siguiente paso, `SE-P51-C003`, presenta el método de desarrollo de arquitectura de TOGAF y usa esta priorización como entrada de su fase de visión.

## Glosario

| Término | Definición breve |
|---|---|
| Capacidad | Lo que la institución sabe hacer, independiente de cómo |
| Brecha de madurez | Meta menos madurez actual |
| Prioridad | Importancia por brecha; ordena, no valora |
| Cadena de valor | Actividades primarias y de apoyo que crean valor |
| Aplicación legada | Software en uso fuera de soporte o difícil de cambiar |

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Aplicación legada](../../../glosario/entradas/a/aplicacion-legada.md) · [Brecha](../../../glosario/entradas/b/brecha.md) · [Cadena de valor](../../../glosario/entradas/c/cadena-de-valor.md) · [Capacidad](../../../glosario/entradas/c/capacidad.md) · [Importancia](../../../glosario/entradas/i/importancia.md) · [Madurez](../../../glosario/entradas/m/madurez.md) · [Prioridad](../../../glosario/entradas/p/prioridad.md).

---

[← SE-P51-C001 — Qué es la arquitectura empresarial y en qué se distingue de las demás especialidades](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C002.html) · [SE-P51-C003 — TOGAF: ADM, repositorio, bloques de arquitectura y contratos →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c003-togaf-adm-repositorio-bloques-de-arquitectura-y-contratos/README.md)
