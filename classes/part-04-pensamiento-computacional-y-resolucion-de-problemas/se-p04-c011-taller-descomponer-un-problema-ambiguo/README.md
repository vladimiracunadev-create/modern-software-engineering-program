# SE-P04-C011 — Taller: descomponer un problema ambiguo

[← SE-P04-C010 — Resolución sistemática y registro de hipótesis](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c010-resolucion-sistematica-y-registro-de-hipotesis/README.md) · [↑ Parte 04](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P04-C011.html) · [SE-P04-C012 — Proyecto: especificación y solución contrastable →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c012-proyecto-especificacion-y-solucion-contrastable/README.md)


## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para convertir un problema ambiguo en contratos, riesgos, preguntas y evidencia de aceptación.

**Por qué aparece aquí.** Se sitúa después de **Resolución sistemática y registro de hipótesis** y antes de **Proyecto: especificación y solución contrastable**: convierte el conocimiento anterior en una decisión observable que la clase siguiente podrá reutilizar. La continuidad se comprueba en el artefacto, no por compartir vocabulario.

**Error conceptual que debe corregir.** Empezar por implementar la interpretación más cómoda.

**Secuencia de aprendizaje.** Antes de leer la solución, el estudiante predice el resultado del caso normal y del error conceptual anterior. Luego explica un caso resuelto paso a paso, construye un contraejemplo que cambie la decisión y, sin consultar el texto, reconstruye el mecanismo y lo aplica a una entrada nueva. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación tras una demora; y [Education for Life and Work](https://nap.nationalacademies.org/resource/13398/dbasse_084153.pdf) exige devolución que explique la causa del error.

**Evidencia de aprendizaje.** Ambiguity-map.md con actores, términos, decisiones, pruebas y preguntas abiertas. Debe contener predicción previa, observación, explicación causal, contraejemplo, criterio de aceptación y una nota de qué dato haría cambiar la conclusión.

**Límite de la conclusión.** La especificación conserva incertidumbre explícita; no la inventa.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) | sitúa la decisión dentro de construcción, diseño, pruebas y práctica profesional de ingeniería de software | No demuestra por sí sola que el artefacto del estudiante sea correcto. |
| [MIT 6.042J — Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/) | aporta lógica, inducción, relaciones, grafos y técnicas de demostración aplicadas | No demuestra por sí sola que el artefacto del estudiante sea correcto. |

## Antes de empezar

Esta clase continúa el **modelo de decisión diagnóstica**, que convierte la evidencia de la petición observable de extremo a extremo en una siguiente decisión explicable. Recupera `SE-P04-C010`: escribe qué artefacto dejó, qué supuesto permanece abierto y qué propiedad debe sobrevivir al nuevo modelo. La matemática se usa para restringir interpretaciones y encontrar errores; no como ornamentación.

## Prerrequisitos

- Poder separar hecho, interpretación, hipótesis y decisión.
- Manejar tablas, diagramas y pseudocódigo legible; Python es opcional.
- Trabajar con datos sintéticos del caso del modelo de decisión diagnóstica y conservar cada versión en Git.

## Problema auténtico

Una organización pide a el modelo de decisión diagnóstica: «haz que el soporte sea inteligente y rápido». No define persona, decisión, datos, tiempo, error tolerable ni daño. El taller no permite saltar a funciones o IA: debe reducir ambigüedad sin inventar necesidades.

## Objetivos observables

Al finalizar podrás explicar el mecanismo con ejemplo y contraejemplo; construir un modelo con dominio y límites; derivar una prueba que pueda refutarlo; comparar al menos dos representaciones; y entregar una decisión cuya evidencia pueda revisar otra persona.

## Mapa conceptual

![Diagrama de flujo con 6 pasos. Recorrido: «Problema situado»; luego «Abstracción explícita»; luego «Reglas e invariantes»; luego «Solución o estrategia»; luego «Casos y contraejemplos»; luego «Evidencia de aceptación». Retornos: «Evidencia de aceptación» lleva a «Abstracción explícita» (modelo insuficiente).](../../../site/assets/figures/mermaid-fdaaee394c.svg)

El mapa separa el problema de su representación. Los casos no reemplazan reglas; las reglas no prueban que el problema esté bien encuadrado. La pregunta de esta clase es: **¿Cómo convertir lenguaje ambiguo en una decisión que pueda revisarse?**

## Temas y por qué importan

| Lente | Pregunta | Evidencia |
|---|---|---|
| dominio | ¿qué entradas y estados existen? | vocabulario y particiones |
| estructura | ¿qué relaciones se conservan? | modelo interpretado |
| regla | ¿qué debe ser cierto? | contrato o invariante |
| estrategia | ¿qué pasos producen el resultado? | pseudocódigo y traza |
| límite | ¿dónde falla el argumento? | contraejemplo y caso límite |
## Conceptos y decisiones

### 1. Ambigüedad, incertidumbre y conflicto

Ambigüedad admite múltiples interpretaciones; incertidumbre indica información faltante; conflicto enfrenta objetivos incompatibles. Cada una exige tratamiento distinto: definir términos, investigar evidencia o tomar una decisión explícita con trade-offs.

### 2. Pregunta de decisión

El problema se formula como quién decide qué, para lograr qué resultado, bajo qué contexto y restricciones. «Clasificar incidentes» se vuelve «ayudar a soporte a elegir la siguiente prueba autorizada en menos de dos minutos sin exponer datos».

### 3. Mapa de actores y efectos

Usuario directo, persona afectada, operador y dueño de datos pueden ser distintos. Automatizar priorización redistribuye espera y poder. El mapa registra beneficio, carga, capacidad de apelación y responsabilidad cuando la recomendación es errónea.

### 4. Supuestos y preguntas abiertas

Un supuesto se escribe como afirmación que puede cambiar la solución y se asocia a evidencia necesaria. Una pregunta abierta tiene owner y deadline. El modelo de decisión diagnóstica no convierte la ausencia de respuesta en aceptación tácita.

### 5. Criterio de salida del taller

El resultado no es una solución detallada. Es un modelo del problema con alcance, exclusiones, ejemplos, invariantes, opciones y plan de validación. Debe permitir que dos propuestas se comparen sobre el mismo contrato.

### Tres requisitos que juntos no tienen solución

Hay contradicciones que no son defectos de implementación sino del conjunto de requisitos. Ejemplo: (1) cifrado extremo a extremo, (2) búsqueda en el servidor y (3) ningún índice en claro en el servidor. De las cuatro configuraciones posibles (cifrado extremo a extremo o solo de transporte, índice en servidor o en cliente), ninguna cumple los tres. La Figura 1 lo enumera. Detectar esto antes de construir cuesta una tabla; descubrirlo en una revisión de seguridad o con el cliente, semanas de trabajo.

![Barras horizontales con cuántos de los tres requisitos (cifrado extremo a extremo, búsqueda en el servidor y sin índice en claro en el servidor) cumple cada una de las cuatro configuraciones: e2e con índice en servidor cumple 2, e2e con índice en cliente cumple 2, transporte con índice en servidor cumple 2 y transporte con índice en cliente cumple 1; ninguna llega a 3.](../../../content/part-04/figures/se-p04-c011-requisitos-contradictorios.svg)

**Cómo leer la figura.** Cada barra son los requisitos, de tres, que cumple una configuración; la línea marca el objetivo de cumplir los tres. Mira primero que ninguna barra llega a la línea. **Dónde deja de valer:** la enumeración es exacta porque se acotaron las opciones. Existen técnicas (cifrado buscable, enclaves) que cambian las opciones, y cada una trae supuestos y costos que deben analizarse como una configuración nueva.

### Relajar un requisito es una decisión, no un detalle

Si se relaja la búsqueda en el servidor, queda una configuración válida: extremo a extremo con índice en el cliente, a costa de que la búsqueda ocurra en el dispositivo (más datos locales y más tiempo). Si se relaja el cifrado extremo a extremo, el servidor puede leer los datos. El análisis muestra qué se gana y qué se pierde con cada opción; la decisión corresponde a quien tiene la autoridad y debe consultar a las personas afectadas. Una contradicción que se resuelve en silencio, escogiendo por conveniencia, traslada el costo a quienes usan el sistema.

![Diagrama de dos relajaciones posibles: al relajar la búsqueda en el servidor queda una única configuración válida, cifrado extremo a extremo con el índice en el cliente, a costa de más datos locales y más tiempo; al relajar el cifrado quedan más de una, pero el servidor puede leer los datos.](../../../content/part-04/figures/se-p04-c011-relajar-un-requisito.svg)

**Cómo leer la figura.** Cada fila es un requisito que se relaja, las configuraciones que quedan válidas (verde) y el costo para la persona usuaria (coral). Mira primero que relajar la búsqueda deja una sola configuración y traslada el costo al dispositivo. **Dónde deja de valer:** el análisis no incluye costo económico ni plazos; son parte de la decisión real.

### Registrar la decisión

Una contradicción detectada se registra con: el conflicto (0 de 4 configuraciones cumplen), las opciones, quién decide, las preguntas abiertas (¿qué dato necesita realmente buscarse?, ¿con qué latencia?, ¿qué riesgo se acepta?) y el plazo. Un registro así convierte un hallazgo en una decisión revisable. El laboratorio de la [Parte 04](../README.md) refleja la misma idea: ante observaciones contradictorias, el modelo falla en voz alta con el conflicto en lugar de ocultarlo.

![Diagrama de cuatro elementos del registro de una contradicción: la contradicción de los tres requisitos sin solución conjunta, las opciones, quién decide y las preguntas abiertas; no se escoge en silencio.](../../../content/part-04/figures/se-p04-c011-registro-de-la-decision.svg)

**Cómo leer la figura.** Los cuatro elementos van de izquierda a derecha en el orden del registro: contradicción, opciones, quién decide y preguntas abiertas. Mira primero la caja coral, el punto de partida: se registra la contradicción antes de escoger nada. **Dónde deja de valer:** el registro no decide por nadie ni reemplaza una conversación con las personas afectadas.

## Definiciones de trabajo

- **[ambigüedad](../../../glosario/entradas/a/ambiguedad.md):** pluralidad de interpretaciones posibles.
- **[incertidumbre](../../../glosario/entradas/i/incertidumbre.md):** falta de conocimiento relevante.
- **[conflicto](../../../glosario/entradas/c/conflicto.md):** objetivos o restricciones incompatibles.
- **[actor](../../../glosario/entradas/a/actor.md):** persona o sistema afectado o participante.
- **[criterio de salida](../../../glosario/entradas/c/criterio-de-salida.md):** condición observable para cerrar una fase.

Las definiciones fijan el uso en el modelo de decisión diagnóstica. Si una fuente usa otra convención, documenta la traducción. Una palabra definida no equivale a una propiedad demostrada.

## Ejemplo mínimo

Toma «debe ser rápido» y produce tres interpretaciones medibles: latencia de recomendación, tiempo de resolución y tiempo humano activo. Explica por qué optimizar una puede empeorar otra.

Antes de resolver, predice el resultado y la propiedad que debería conservarse. Después marca qué parte del resultado procede de la regla y cuál depende del ejemplo.

## Ejemplo profesional

El taller reúne soporte, ingeniería, seguridad y una persona afectada por priorización. Genera un glosario, mapa de decisiones, eventos, riesgos y cinco ejemplos. Las contradicciones permanecen visibles con owner; no se suavizan en prosa.

La entrega profesional hace visible el costo de simplificar. Incluye al menos una alternativa descartada y la condición que obligaría a revisar la decisión.

## Práctica guiada

1. subraya términos interpretables.
2. clasifica ambigüedad, incertidumbre o conflicto.
3. formula pregunta de decisión.
4. mapea actores y efectos.
5. crea ejemplos y contraejemplos.
6. somete el modelo a revisión adversarial.
7. solicita una revisión adversarial y corrige el modelo sin borrar la versión que falló.

## Ejercicios

1. **Enumeración:** construye la tabla de configuraciones para tres requisitos propios y marca cuáles se cumplen.
2. **Relajación:** para cada requisito, escribe el costo de relajarlo y para quién.
3. **Registro:** redacta el registro de decisión con conflicto, opciones, responsable y plazo.
4. **Observaciones:** diseña dos observaciones contradictorias para el laboratorio y el mensaje esperado.

## Reto verificable

Entrega `problem.md`, `model.md` y `checks.md`. Una persona revisora debe poder reconstruir dominio, supuestos, regla, resultado y límite; además debe encontrar qué caso refutaría la solución sin preguntarte oralmente.

## Demostración guiada

1. Declara el dominio y selecciona un caso pequeño calculable a mano.
2. Ejecuta la estrategia paso a paso y conserva estados intermedios.
3. Comprueba el resultado contra la definición, no contra intuición.
4. Introduce el fallo controlado y localiza la primera regla violada.
5. Repara el modelo y repite el caso original y el contraejemplo.

## Preguntas frecuentes

### ¿Cómo sé que los requisitos se contradicen y no que me falta ingenio?

Si el espacio de opciones es pequeño, se enumera y se comprueba. Si es grande, se busca una demostración de imposibilidad o se acota por casos; mientras no exista, se declara como sospecha.

### ¿Quién decide qué requisito se relaja?

Quien tenga la autoridad sobre el producto y sus riesgos, con asesoría técnica y de seguridad, y consultando a las personas afectadas. El equipo técnico informa las consecuencias, no oculta la elección.

### ¿Es una contradicción lo mismo que un conflicto de prioridades?

No. En una contradicción ninguna implementación cumple todo; en un conflicto de prioridades sí se puede, pero con recursos que no alcanzan. Se tratan distinto.

### ¿Qué hago si el cliente insiste en los tres?

Mostrar la tabla, las consecuencias de cada opción y registrar la decisión. Prometer lo imposible es el error más caro.
## Fallo controlado y diagnóstico

Diseña inmediatamente un chatbot y luego intenta justificarlo. Compara con al menos dos opciones —guía estática y planificador— y una opción de no automatizar; reabre el problema.

Conserva el modelo fallido, la entrada que lo expone, la regla violada y la corrección. No ajustes solo el resultado esperado para hacer pasar el caso.


Aplica el método a una contradicción propia. Escribe tres requisitos de un producto ficticio (por ejemplo, «los datos nunca salen del dispositivo», «el soporte puede ver el historial de la persona» y «el sistema funciona sin conexión») y enumera las configuraciones. **Síntoma:** ninguna cumple los tres. **Hipótesis:** hay una contradicción entre requisitos. **Prueba:** enumera las opciones y marca qué requisito falla en cada una. **Conclusión:** hay que relajar uno; escribe las preguntas abiertas y quién decide. Además, añade al laboratorio una observación que contradiga a otra y confirma que el modelo falla con un mensaje que nombra el conflicto.

## Errores comunes y cómo corregirlos

| Síntoma | Causa | Corrección |
|---|---|---|
| Se promete cumplir todo | Contradicción sin detectar | Enumerar configuraciones antes de comprometerse |
| Un requisito se relaja sin avisar | Decisión técnica tomada a escondidas | Registrar y consultar a quien decide |
| Se oculta una observación contradictoria | Se prefiere un resultado limpio | Hacer fallar el modelo con el conflicto |
| El registro no tiene dueño ni plazo | Decisión flotante | Asignar responsable y fecha |
| Se trata un conflicto de recursos como contradicción | Confusión de conceptos | Comprobar si existe alguna implementación válida |

## Entorno y archivos clave

```text
work/SE-P04-C011/
├── problem.md     # contexto, dominio, supuestos y exclusiones
├── model.md       # definiciones, reglas, diagrama y estrategia
├── checks.md      # ejemplos, contraejemplos y aceptación
└── review.md      # objeciones y revisión del modelo
```

El pseudocódigo debe ser independiente de lenguaje y cada diagrama necesita explicación textual. Si usas código para explorar, registra versión, entrada y salida; no lo presentes automáticamente como producto de la clase.

### Laboratorio integrado de la Parte 04

Añade a la [especificación contrastable](https://github.com/vladimiracunadev-create/modern-software-engineering-program/tree/main/labs/part-04-contrastable-spec) dos requisitos incompatibles —por ejemplo, validar el comportamiento vivo y no contactar ningún sistema— y registra el conflicto. El taller no se aprueba eligiendo uno en silencio: identifica actor, efecto, decisión pendiente, experimento seguro y criterio de salida.

## Seguridad, ética y accesibilidad

- usa incidentes sintéticos y evita convertir direcciones o usuarios en datos de práctica;
- trata autorización y privacidad como invariantes, no como pasos opcionales;
- registra a quién perjudica un falso positivo, falso negativo o prioridad automática;
- ofrece tablas y texto alternativo para diagramas y símbolos;
- define mecanismo de revisión humana y apelación para recomendaciones;
- no uses un modelo parcial para justificar una decisión irreversible.

## Puente hacia el trabajo con agentes

Las instrucciones que se le dan a un agente también pueden contradecirse: «sé exhaustivo» y «responde en tres líneas»; «nunca modifiques archivos» y «arregla el error». Ante una contradicción, un agente tiende a elegir una en silencio. Un harness bien diseñado revisa las reglas antes de ejecutar, hace visible el conflicto y escala a una persona. Documentar qué regla gana cuando chocan (precedencia) es parte de la especificación, no un detalle del prompt.

## Transferencia

Aplica el mecanismo a otro dominio y conserva la estructura del argumento, no los nombres del modelo de decisión diagnóstica. Explica qué dominio, invariante o medida cambia. Si el razonamiento deja de funcionar, identifica el supuesto que pertenecía al caso original.

## Evaluación y evidencia

| Criterio | Para aprobar |
|---|---|
| precisión | dominio, términos y cuantificadores explícitos |
| mecanismo | pasos y relaciones explican el resultado |
| corrección | invariantes, casos o argumento adecuados a la afirmación |
| límites | contraejemplo, costo y supuestos visibles |
| revisión | trazabilidad y objeciones preservadas |

Completar archivos no concede aprobación. La evidencia debe sostener la afirmación exacta, y la revisión de otra persona debe poder contradecirla.

## Fuentes



- [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) — sitúa la decisión dentro de construcción, diseño, pruebas y práctica profesional de ingeniería de software.
- [MIT 6.042J — Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/) — aporta lógica, inducción, relaciones, grafos y técnicas de demostración aplicadas.

Los cursos y SWEBOK aportan definiciones y métodos; no validan automáticamente el modelo del modelo de decisión diagnóstica. Cada aplicación se sostiene con el artefacto y sus casos.

- [SWEBOK Guide v4.0a: requisitos de software](https://www.computer.org/education/bodies-of-knowledge/software-engineering): gestión de requisitos y detección de conflictos.
- [Daniel Jackson, *Software Abstractions*: sitio del libro](https://alloytools.org/book.html): modelado y comprobación de especificaciones con Alloy, incluyendo búsqueda de contraejemplos.
- [ISO/IEC/IEEE 29148, ingeniería de requisitos](https://www.iso.org/standard/72089.html): características de buenos requisitos, incluida la consistencia.

## Límites y siguiente paso

El taller produce una base contrastable, no consenso automático ni validación de mercado. El proyecto final la transforma en especificación y solución evaluable.

## Glosario

- **[ambigüedad](../../../glosario/entradas/a/ambiguedad.md):** pluralidad de interpretaciones posibles.
- **[incertidumbre](../../../glosario/entradas/i/incertidumbre.md):** falta de conocimiento relevante.
- **[conflicto](../../../glosario/entradas/c/conflicto.md):** objetivos o restricciones incompatibles.
- **[actor](../../../glosario/entradas/a/actor.md):** persona o sistema afectado o participante.
- **[criterio de salida](../../../glosario/entradas/c/criterio-de-salida.md):** condición observable para cerrar una fase.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Actor](../../../glosario/entradas/a/actor.md) · [Ambigüedad](../../../glosario/entradas/a/ambiguedad.md) · [Conflicto](../../../glosario/entradas/c/conflicto.md) · [Criterio de salida](../../../glosario/entradas/c/criterio-de-salida.md) · [Dominio](../../../glosario/entradas/d/dominio.md) · [Estrategia](../../../glosario/entradas/e/estrategia.md) · [Estructura](../../../glosario/entradas/e/estructura.md) · [Incertidumbre](../../../glosario/entradas/i/incertidumbre.md) · [Regla](../../../glosario/entradas/r/regla.md).

---

[← SE-P04-C010 — Resolución sistemática y registro de hipótesis](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c010-resolucion-sistematica-y-registro-de-hipotesis/README.md) · [↑ Parte 04](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P04-C011.html) · [SE-P04-C012 — Proyecto: especificación y solución contrastable →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c012-proyecto-especificacion-y-solucion-contrastable/README.md)
