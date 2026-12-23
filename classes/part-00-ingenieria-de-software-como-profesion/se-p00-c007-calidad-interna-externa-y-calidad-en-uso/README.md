# SE-P00-C007 — Calidad interna, externa y calidad en uso

[← SE-P00-C006](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-00-ingenieria-de-software-como-profesion/se-p00-c006-evidencia-incertidumbre-y-pensamiento-critico-en-ingenieria/README.md) · [↑ Parte 00](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-00-ingenieria-de-software-como-profesion/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [SE-P00-C008 →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-00-ingenieria-de-software-como-profesion/se-p00-c008-restricciones-riesgos-y-compromisos-entre-atributos/README.md)


## Antes de empezar

En `SE-P00-C006` aprendiste que una observación necesita contexto antes de sostener una
decisión. Aplícalo ahora a Campus Abierto: el equipo muestra cobertura alta y tiempos
de API aceptables, mientras estudiantes con conexiones lentas abandonan el flujo. Las
dos afirmaciones pueden ser verdaderas porque observan capas distintas.

Construirás una cadena entre estructura interna, comportamiento del producto y
resultado en uso. El artefacto principal será un conjunto de escenarios medibles, no
una lista de adjetivos. `SE-P00-C008` tomará esos escenarios y mostrará por qué no todos
pueden maximizarse al mismo tiempo.

## Prerrequisitos
Formular afirmaciones y evidencia (`SE-P00-C006`).

## Problema auténtico
Un equipo presume 90% de cobertura, baja complejidad y cero errores del linter. Usuarios abandonan el flujo y soporte recibe reclamos. Las métricas internas describen propiedades reales, pero no demuestran calidad en uso.

## Objetivos observables
Distinguirás calidad interna, comportamiento externo y consecuencias en contexto; convertirás atributos en escenarios medibles; evitarás usar una métrica como sustituto del resultado.

## Temas y por qué importan
| Perspectiva | Evidencia |
| --- | --- |
| Interna | estructura, dependencias, analizabilidad |
| Producto en ejecución | corrección, rendimiento, seguridad, compatibilidad |
| Calidad en uso | efectividad, eficiencia y consecuencias para stakeholders |

## Mapa conceptual
![Diagrama de flujo con 5 pasos. Recorrido: «Estructura interna»; luego «Comportamiento» y «Usuarios, tareas y entorno»; luego «Resultado en contexto»; luego «Feedback». Retornos: «Feedback» lleva a «Estructura interna».](../../../site/assets/figures/mermaid-003433e8db.svg)
Una cadena plausible no es garantía: código legible facilita cambio, pero no asegura una tarea útil.

## Conceptos y decisiones

### 1. Calidad es una relación entre propiedades, necesidades y contexto

Calidad no es una capa añadida después de implementar ni un sinónimo de “sin defectos”.
Una propiedad es valiosa porque permite satisfacer necesidades bajo condiciones y
riesgos concretos. La misma latencia puede ser aceptable para consultar un historial y
dañina para confirmar un cupo que expira. La evaluación necesita contexto, personas,
tarea y consecuencia.

ISO/IEC 25010:2023 ofrece un modelo para calidad de producto ICT e
ISO/IEC 25019:2023 trata calidad en uso. Los modelos aportan vocabulario y relaciones;
no eligen prioridades, umbrales ni métodos por el equipo. Decir “cumplimos ISO 25010”
sin declarar características, medidas y alcance convierte una referencia en eslogan.

### 2. Tres perspectivas conectadas, pero no intercambiables

La **calidad interna** observa propiedades sin ejecutar el producto: estructura,
dependencias, consistencia o analizabilidad. Influyen en la capacidad de comprender y
cambiar, pero una arquitectura elegante puede implementar la regla equivocada. La
**calidad del producto en ejecución** observa respuestas como corrección funcional,
rendimiento, interoperabilidad, seguridad o fiabilidad. Aun así, una respuesta correcta
puede no permitir completar la tarea real.

La **calidad en uso** considera resultados obtenidos por personas y otros stakeholders
en su contexto: efectividad, eficiencia, satisfacción, libertad respecto de riesgos y
cobertura del contexto. Depende del producto y también de conectividad, dispositivo,
conocimiento, apoyo y proceso organizativo.

La cadena interna → comportamiento → resultado formula una hipótesis, no una garantía.
Reducir acoplamiento puede facilitar corregir errores; no demuestra que se corregirán.
Mejorar tiempo de respuesta puede reducir abandono; no prueba que la persona comprenda
el resultado. Cada flecha necesita evidencia apropiada.

![Figura 1. Tres columnas de calidad interna, producto en ejecución y calidad en uso, con lo que el tablero muestra y lo que no observa en cada una](../../../content/part-00/figures/se-p00-c007-cadena-de-calidad.svg)

**Cómo leer la figura.** El tablero de Campus Abierto es verdadero en sus dos primeras
columnas: hay cobertura alta, el linter está limpio y el p95 cumple. Lo que ninguna de las
dos observa es la idempotencia de la confirmación, de modo que el daño aparece en la tercera
columna, tarde y sin causa. Las flechas con «¿evidencia?» son la tesis de la clase: el paso de
una capa a otra es una hipótesis que debe respaldarse con una medida propia. **Dónde deja de
valer:** la figura sugiere que las capas son tres cajas separadas. En la práctica se influyen
en ambos sentidos: el feedback de uso modifica la estructura interna, y una decisión interna
(un timeout) altera el comportamiento observado.

### 3. De un atributo abstracto a un escenario verificable

“El sistema debe ser rápido y fácil” no orienta diseño ni prueba. Un escenario de
calidad contiene:

1. **fuente** que origina el estímulo;
2. **estímulo** o evento relevante;
3. **entorno** en que sucede, incluido modo degradado;
4. **artefacto** afectado;
5. **respuesta** esperada;
6. **medida** que permite juzgarla.

“Durante la apertura de matrícula, con 2.000 sesiones y conectividad móvil inestable,
una confirmación repetida conserva un único cupo, muestra estado comprensible en diez
segundos y permite consultarlo después” une fiabilidad, rendimiento y uso. Los números
deben justificarse por necesidad, evidencia histórica, presupuesto técnico o prueba
con personas; copiar un umbral común no lo vuelve adecuado.

![Figura 2. Seis elementos de un escenario de calidad rellenados con el ejemplo de la confirmación repetida durante la apertura de matrícula](../../../content/part-00/figures/se-p00-c007-escenario-de-calidad.svg)

**Cómo leer la figura.** Los cuatro recuadros centrales son la secuencia causal (quién
origina qué, sobre qué artefacto, con qué respuesta); el recuadro punteado es el entorno, que
cambia el significado de todo lo demás: la misma confirmación repetida en un día tranquilo no
es el mismo escenario. El elemento 6, la medida, convierte el deseo en algo que otra persona
puede ejecutar o inspeccionar. **Dónde deja de valer:** un escenario describe *una*
situación. Un producto real necesita varios, y la elección de cuáles priorizar es una
decisión de riesgo (la tratará `SE-P00-C008`), no una propiedad del formato.

### 4. Métricas, proxies y comportamiento inducido

Una métrica representa una parte del fenómeno. Cobertura indica qué código ejecutaron
las pruebas, no la calidad de sus aserciones. Número de incidentes puede bajar porque
mejoró el producto o porque reportar es difícil. Disponibilidad anual puede ocultar que
el servicio cayó durante el único intervalo crítico.

Cuando una medida se convierte en objetivo, las personas adaptan conducta. La respuesta
no es abandonar medición, sino combinar señales, inspeccionar distribución y añadir
**guardrails**. Si se optimiza tiempo de finalización, se observa también error,
abandono, accesibilidad y carga de soporte. La revisión pregunta qué resultado podría
empeorar mientras el indicador mejora.

![Figura 3. Gráfico de líneas con datos sintéticos: el tiempo de finalización baja durante seis sprints mientras el abandono sube](../../../content/part-00/figures/se-p00-c007-medida-como-objetivo.svg)

**Cómo leer la figura.** Con los dos índices en base 100 en el sprint 0, el objetivo (tiempo de
finalización) mejora sprint a sprint y el guardrail (abandono) se deteriora. Un equipo que solo
mirara la línea continua celebraría. La línea discontinua es la razón de añadir
señales de protección: la pregunta de revisión es siempre qué resultado podría empeorar mientras
el indicador mejora. **Dónde deja de valer:** los datos son sintéticos y la relación entre
ambas líneas se construyó para ilustrar el mecanismo. En un caso real no se asume causalidad:
se investiga si el recorte del flujo expulsó a quienes necesitaban más pasos, y eso requiere
segmentar por grupo y contexto.

### 5. Priorizar calidad es aceptar responsabilidad por una pérdida

No todos los atributos pueden maximizarse ni toda mejora tiene el mismo valor. La
prioridad depende de consecuencia, contexto y capacidad de recuperación. La calidad no
funcional tampoco es “opcional”: rendimiento, seguridad o accesibilidad pueden cambiar
la función efectiva del sistema.

La decisión debe declarar lo que no cubre. Un escenario probado en escritorio no
demuestra uso móvil; un p95 no describe el peor caso; una auditoría automática no
demuestra comprensión. Los límites guían la siguiente evidencia en vez de disminuir el
valor del trabajo.

## Caso conductor: métricas verdes, matrícula fallida

El tablero de Campus Abierto muestra 90 % de cobertura, linter limpio y p95 de API por
debajo del objetivo. Sin embargo, personas con conexión intermitente repiten la
confirmación, reciben mensajes contradictorios y llaman a soporte. Las métricas internas
y externas son verdaderas, pero no observan idempotencia ni calidad en uso.

El equipo encadena tres escenarios: internamente, la lógica de confirmación tiene una
responsabilidad aislada y pruebas de propiedades; en ejecución, reintentos con la misma
clave no duplican cupo y el estado converge; en uso, la persona entiende si quedó
matriculada y puede recuperar confirmación sin reiniciar el proceso. Cada escenario
tiene método, umbral, señal de protección y limitación. El resultado deja de ser un
“score de calidad” único y se convierte en evidencia para decidir.

## Definiciones de trabajo
- **[calidad interna](../../../glosario/entradas/c/calidad-interna.md):** propiedades estáticas que influyen en evolución;
- **[calidad del producto](../../../glosario/entradas/c/calidad-del-producto.md):** características observables del producto;
- **[calidad en uso](../../../glosario/entradas/c/calidad-en-uso.md):** resultados al utilizarlo en contexto;
- **[escenario de calidad](../../../glosario/entradas/e/escenario-de-calidad.md):** situación y respuesta medible.

## Glosario
**[Atributo](../../../glosario/entradas/a/atributo.md)** es una dimensión evaluable. **[Guardrail](../../../glosario/entradas/g/guardrail.md)** limita daño mientras se optimiza otra métrica. **[p95](../../../glosario/entradas/p/p95.md)** es el valor bajo el cual cae 95% de observaciones.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Atributo](../../../glosario/entradas/a/atributo.md) · [Calidad del producto](../../../glosario/entradas/c/calidad-del-producto.md) · [Calidad en uso](../../../glosario/entradas/c/calidad-en-uso.md) · [Calidad interna](../../../glosario/entradas/c/calidad-interna.md) · [Escenario de calidad](../../../glosario/entradas/e/escenario-de-calidad.md) · [Guardrail](../../../glosario/entradas/g/guardrail.md) · [P95](../../../glosario/entradas/p/p95.md).

## Ejemplo mínimo
Renombrar variables mejora analizabilidad sin cambiar salida. Añadir validación cambia comportamiento externo. Simplificar el flujo puede mejorar efectividad en uso; debe probarse con tareas y personas representativas.

## Ejemplo profesional
Una API tiene disponibilidad 99,9%, pero falla durante cierre financiero. El escenario crítico pondera momento y consecuencia; el promedio anual era insuficiente.

## Práctica guiada
Crea `quality-scenarios.md` con un escenario interno, uno externo y uno en uso. Para cada uno define método, umbral, guardrail y limitación. Relaciona las tres perspectivas sin afirmar causalidad no medida.

## Ejercicios
1. Refuta «sin bugs» como objetivo de calidad.
2. Diseña una métrica que no premie ocultar incidentes.
3. Distingue accesibilidad del código y accesibilidad en uso.

## Reto verificable
Otra persona debe ejecutar o inspeccionar una medida y decir qué conclusión no permite. Si el umbral carece de contexto, no aprueba.

## Preguntas frecuentes
### ¿Calidad interna importa al usuario?
Indirectamente: afecta velocidad y riesgo de cambio, pero no sustituye evidencia de uso.
### ¿ISO 25010 incluye calidad en uso?
La edición 2023 define producto; el modelo de calidad en uso está en ISO/IEC 25019:2023.

### ¿Un escenario de calidad es lo mismo que un criterio de aceptación?

Se parecen, pero el escenario nace de un atributo de calidad y fija una medida bajo un entorno
determinado (carga, degradación, adversario). Un criterio de aceptación suele describir un
comportamiento funcional. Un buen escenario puede convertirse en criterio de aceptación o en
prueba automática cuando la medida lo permite.

### ¿Cómo elijo el umbral de un escenario si no tengo datos?

Con la mejor evidencia disponible, declarada como tal: una necesidad del negocio, un
historial parecido, un presupuesto técnico o una prueba con personas. Si ninguna existe, el
umbral es una hipótesis con fecha de revisión, no un hecho. Copiar un número común sin
contexto da una precisión falsa.

### ¿Medir calidad en uso exige recolectar datos personales?

No necesariamente. Muchas señales (abandono por paso, tiempos agregados, tasa de error) pueden
obtenerse sin identificar personas. Recolecta lo mínimo, declara el propósito y la retención, y
usa pruebas con participantes voluntarios cuando necesites observar comprensión.

## Fallo controlado y diagnóstico

Con una tabla de datos sintéticos de un flujo de matrícula, define como único objetivo el
«tiempo promedio de finalización» y simula tres intervenciones que lo reducen: eliminar un paso
de verificación, ocultar un mensaje de error y desviar los casos difíciles a soporte. **Síntoma
esperado:** el indicador mejora en las tres, mientras suben el abandono, los errores no
reportados o la carga de soporte. **Causa:** la métrica se volvió objetivo y el sistema se
adaptó a ella. **Corrección:** añade guardrails (abandono, errores, accesibilidad, carga de
soporte), observa la distribución por cohorte y fija una condición de revisión («si el
abandono sube más de X puntos, se revierte»). Registra además cuál de las tres intervenciones es
legítima: una mejora genuina del flujo también reduce el tiempo, y la métrica por sí sola no
las distingue.

## Errores comunes y cómo corregirlos

| Síntoma | Causa | Corrección |
| --- | --- | --- |
| lista de adjetivos sin contexto | atributo no convertido en escenario | añade estímulo, entorno, respuesta y medida |
| cobertura se usa como calidad total | proxy confundido con resultado | inspecciona aserciones y enlaza con comportamiento y uso |
| un promedio oculta hora crítica | agregación no representa consecuencia | segmenta por intervalo, cohorte y severidad |
| “cumple ISO” sin alcance | el modelo se usó como certificación | declara característica, edición, método y límite |
| accesibilidad se revisa solo en HTML | se redujo uso a propiedad técnica | prueba tarea, tecnología asistiva, canal y recuperación |

## Entorno y archivos clave
`quality-scenarios.md`, `measures.md`, `review.md`; datos sintéticos y método fechado.

## Seguridad, ética y accesibilidad
No excluyas experiencias minoritarias mediante promedios. Minimiza telemetría y declara propósito y retención.

## Puente hacia el trabajo con agentes

Un asistente de IA optimiza lo que se le mide. Si el criterio de éxito de su tarea es «las pruebas
pasan», puede lograrlo debilitando una aserción o borrando una prueba: sería la figura 3 a
escala de minutos. Por eso las tres perspectivas deben transformarse en comprobaciones
independientes: calidad interna (análisis estático y revisión del diff), comportamiento
(pruebas que el agente no puede modificar sin revisión) y uso (un escenario con persona,
tarea y entorno). La cobertura es especialmente frágil como objetivo de un agente, porque
se puede aumentar sin comprobar nada útil. Los guardrails de esta clase se vuelven
restricciones de la tarea: qué archivos no puede tocar, qué señal debe mantenerse y quién
revisa las excepciones.

## Transferencia
Aplica escenarios a biblioteca, servicio y dispositivo; observa qué cambia con el contexto.

## Evaluación y evidencia
Se exigen tres perspectivas, escenarios medibles, límites y guardrails.

## Fuentes
- [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html), modelo de calidad del producto.
- [ISO/IEC 25019:2023](https://www.iso.org/standard/78177.html), calidad en uso.
- [SWEBOK v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering/v4), fundamentos de calidad.
- Len Bass, Paul Clements y Rick Kazman, *Software Architecture in Practice*, 4.ª edición (Addison-Wesley, ISBN 978-0-13-688609-9): formato de escenarios de calidad; respalda la figura 2.
- [Google SRE Book: Service Level Objectives](https://sre.google/sre-book/service-level-objectives/): cómo elegir indicadores y objetivos con percentiles; respalda la crítica al promedio y al umbral copiado.

## Límites y siguiente paso
El modelo no elige prioridades. `SE-P00-C008` trata restricciones, riesgos y trade-offs.

---
[← SE-P00-C006](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-00-ingenieria-de-software-como-profesion/se-p00-c006-evidencia-incertidumbre-y-pensamiento-critico-en-ingenieria/README.md) · [↑ Parte 00](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-00-ingenieria-de-software-como-profesion/README.md) · [SE-P00-C008 →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-00-ingenieria-de-software-como-profesion/se-p00-c008-restricciones-riesgos-y-compromisos-entre-atributos/README.md)
