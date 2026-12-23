# SE-P04-C006 — Algoritmos, corrección y terminación

[← SE-P04-C005 — Recursión, inducción y razonamiento estructural](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c005-recursion-induccion-y-razonamiento-estructural/README.md) · [↑ Parte 04](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P04-C006.html) · [SE-P04-C007 — Complejidad temporal y espacial →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c007-complejidad-temporal-y-espacial/README.md)


## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para separar corrección parcial, terminación y adecuación del algoritmo al contrato.

**Por qué aparece aquí.** Se sitúa después de **Recursión, inducción y razonamiento estructural** y antes de **Complejidad temporal y espacial**: convierte el conocimiento anterior en una decisión observable que la clase siguiente podrá reutilizar. La continuidad se comprueba en el artefacto, no por compartir vocabulario.

**Error conceptual que debe corregir.** Declarar correcto un algoritmo porque produce una salida esperada.

**Secuencia de aprendizaje.** Antes de leer la solución, el estudiante predice el resultado del caso normal y del error conceptual anterior. Luego explica un caso resuelto paso a paso, construye un contraejemplo que cambie la decisión y, sin consultar el texto, reconstruye el mecanismo y lo aplica a una entrada nueva. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación tras una demora; y [Education for Life and Work](https://nap.nationalacademies.org/resource/13398/dbasse_084153.pdf) exige devolución que explique la causa del error.

**Evidencia de aprendizaje.** Correctness.md con especificación, invariante de bucle, terminación y caso límite. Debe contener predicción previa, observación, explicación causal, contraejemplo, criterio de aceptación y una nota de qué dato haría cambiar la conclusión.

**Límite de la conclusión.** El argumento cubre el modelo de entrada declarado, no datos arbitrarios.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [MIT 6.006 — Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) | aporta definiciones, invariantes y análisis de estructuras y algoritmos usados en la clase | No demuestra por sí sola que el artefacto del estudiante sea correcto. |
| [MIT 6.042J — Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/) | aporta lógica, inducción, relaciones, grafos y técnicas de demostración aplicadas | No demuestra por sí sola que el artefacto del estudiante sea correcto. |
| [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) | sitúa la decisión dentro de construcción, diseño, pruebas y práctica profesional de ingeniería de software | No demuestra por sí sola que el artefacto del estudiante sea correcto. |

## Antes de empezar

Esta clase continúa el **modelo de decisión diagnóstica**, que convierte la evidencia de la petición observable de extremo a extremo en una siguiente decisión explicable. Recupera `SE-P04-C005`: escribe qué artefacto dejó, qué supuesto permanece abierto y qué propiedad debe sobrevivir al nuevo modelo. La matemática se usa para restringir interpretaciones y encontrar errores; no como ornamentación.

## Prerrequisitos

- Poder separar hecho, interpretación, hipótesis y decisión.
- Manejar tablas, diagramas y pseudocódigo legible; Python es opcional.
- Trabajar con datos sintéticos del caso del modelo de decisión diagnóstica y conservar cada versión en Git.

## Problema auténtico

El modelo de decisión diagnóstica encuentra una secuencia de pruebas en los ejemplos, pero eso no demuestra que siempre conserve hipótesis correctas ni que termine. El equipo debe separar especificación, corrección parcial, terminación y corrección total.

## Objetivos observables

Al finalizar podrás explicar el mecanismo con ejemplo y contraejemplo; construir un modelo con dominio y límites; derivar una prueba que pueda refutarlo; comparar al menos dos representaciones; y entregar una decisión cuya evidencia pueda revisar otra persona.

## Mapa conceptual

![Diagrama de flujo con 6 pasos. Recorrido: «Problema situado»; luego «Abstracción explícita»; luego «Reglas e invariantes»; luego «Solución o estrategia»; luego «Casos y contraejemplos»; luego «Evidencia de aceptación». Retornos: «Evidencia de aceptación» lleva a «Abstracción explícita» (modelo insuficiente).](../../../site/assets/figures/mermaid-fdaaee394c.svg)

El mapa separa el problema de su representación. Los casos no reemplazan reglas; las reglas no prueban que el problema esté bien encuadrado. La pregunta de esta clase es: **¿Por qué el procedimiento termina y satisface el contrato para toda entrada válida?**

## Temas y por qué importan

| Lente | Pregunta | Evidencia |
|---|---|---|
| dominio | ¿qué entradas y estados existen? | vocabulario y particiones |
| estructura | ¿qué relaciones se conservan? | modelo interpretado |
| regla | ¿qué debe ser cierto? | contrato o invariante |
| estrategia | ¿qué pasos producen el resultado? | pseudocódigo y traza |
| límite | ¿dónde falla el argumento? | contraejemplo y caso límite |
## Conceptos y decisiones

### 1. Problema, instancia y algoritmo

El problema define entradas válidas y salidas aceptables; una instancia es un caso concreto; el algoritmo es un procedimiento finito y no ambiguo. Un programa incorpora representación, errores y recursos. Confundirlos hace que una limitación de implementación parezca imposibilidad del problema.

### 2. Corrección parcial

Si el algoritmo termina, la salida satisface la poscondición. Para un bucle se demuestra que el invariante inicia, se preserva y junto con la condición de salida implica el resultado. Probar cinco casos aporta evidencia, no universalidad.

### 3. Terminación

Una variante toma valores en un orden bien fundado y disminuye en cada iteración. `pendientes` puede servir si ningún paso vuelve a insertar indefinidamente. Un timeout detiene una ejecución, pero no demuestra que el algoritmo termine para cualquier entrada.

### 4. Corrección total

Combina corrección parcial y terminación. También requiere que operaciones primitivas cumplan sus contratos. Un argumento informal debe declarar dominio y supuestos; si el grafo es finito y acíclico, eso forma parte de la precondición.

### 5. Refinamiento y trazabilidad

Se parte de una especificación abstracta y se eligen pasos que la preservan. Cada optimización debe mantener invariantes y salida observable. El modelo de decisión diagnóstica vincula requisitos con lemas, casos límite y pruebas, de modo que cambiar una regla revele qué argumento revisar.

### Una medida que decrece garantiza terminación

El algoritmo de Euclides calcula el máximo común divisor con `gcd(a, b) = gcd(b, a mod b)`. Su **corrección** viene de esa igualdad, y su **terminación**, de que `b` decrece estrictamente en cada paso y no baja de 0. Se comprobó: `gcd(1071, 462) = 21` en 3 pasos; el peor caso son números de Fibonacci consecutivos, y `gcd(987, 610) = 1` necesitó 14 pasos. El costo es proporcional al *logaritmo* de la entrada, no a su valor. Esa estructura —regla de reducción, medida decreciente, costo acotado— es la plantilla de todo algoritmo que se pueda defender.

![Barras horizontales con los pasos de dos ejecuciones: gcd de 1071 y 462 da 21 en 3 pasos; gcd de 987 y 610, Fibonacci consecutivos, da 1 en 14 pasos, el peor caso. La medida b decrece estrictamente en cada paso.](../../../content/part-04/figures/se-p04-c006-euclides-y-medida.svg)

**Cómo leer la figura.** Cada barra son los pasos de una ejecución del algoritmo. Mira primero que el caso de números de Fibonacci consecutivos necesita 14 pasos y el caso común, 3: el peor caso de Euclides. **Dónde deja de valer:** el argumento supone enteros no negativos; con otros dominios (flotantes, enteros negativos) la regla puede no terminar o exigir una definición distinta.

### Cuando la terminación no se sabe demostrar

El procedimiento de Collatz (si n es par, dividir entre 2; si no, multiplicar por 3 y sumar 1) termina para todo n probado: entre 1 y 99 999, el que más pasos necesita es 77 031, con 350 pasos hasta llegar a 1. Pero no existe una demostración de que termine para *todo* n; es un problema abierto. La enseñanza para el software es directa: un programa cuya terminación depende de un problema no resuelto no puede garantizarse, y necesita un límite de pasos o un plazo, como el que protege cualquier bucle en producción. «Siempre ha terminado» no es lo mismo que «termina».

![Diagrama de cuatro pasos: en el rango de 1 a 99 999 el número que más pasos necesita es 77 031 con 350 pasos hasta llegar a 1; que todos terminen no está demostrado en general, así que la terminación es una conjetura.](../../../content/part-04/figures/se-p04-c006-collatz.svg)

**Cómo leer la figura.** Los cuatro pasos van de izquierda a derecha: el rango probado, el número más largo, sus pasos y la pregunta final. Mira primero la caja coral: lo probado hasta 99 999 no se convierte en demostración. **Dónde deja de valer:** el rango probado es finito; que no haya contraejemplos hasta 10^5 aporta confianza, no prueba. En el mundo real la medida decreciente existe cuando se diseña (un presupuesto, un contador), y se debe imponer.

### Probar contra un oráculo y lo que eso no demuestra

Comparar una implementación con una referencia fiable (un *oráculo*) es una técnica potente: una burbuja escrita a mano coincidió con `sorted` en 2000 casos aleatorios de longitud hasta 30. Esa coincidencia es evidencia sólida, pero no demuestra que el algoritmo sea correcto para todos los arreglos ni para tamaños grandes. La demostración por invariante (la cola del arreglo queda ordenada tras cada pasada) cubre todos los casos *si el código implementa el argumento*. Las pruebas exhiben fallos concretos; la demostración cubre las clases de entradas; se necesitan ambas.

![Diagrama de dos tipos de evidencia: 2000 casos aleatorios en que la burbuja coincidió con sorted aportan confianza en esos casos pero no garantía para todos los arreglos; un argumento de invariante prueba para toda entrada si es correcto, pero no que el código lo implemente.](../../../content/part-04/figures/se-p04-c006-oraculo-y-demostracion.svg)

**Cómo leer la figura.** Cada fila es un tipo de evidencia, lo que aporta (verde) y lo que no aporta (coral). Mira primero que cada aporte tiene un límite en la caja coral de su misma fila. **Dónde deja de valer:** un oráculo también puede estar equivocado, y una comprobación con datos aleatorios puede no ejercitar los casos raros (duplicados, vacíos, entradas ya ordenadas); se añaden casos deliberados además de los aleatorios.

## Definiciones de trabajo

- **[algoritmo](../../../glosario/entradas/a/algoritmo.md):** procedimiento finito y no ambiguo para un problema.
- **[corrección parcial](../../../glosario/entradas/c/correccion-parcial.md):** si termina, satisface la especificación.
- **[terminación](../../../glosario/entradas/t/terminacion.md):** propiedad de finalizar para toda entrada del dominio.
- **[variante](../../../glosario/entradas/v/variante.md):** medida bien fundada que disminuye.
- **[corrección total](../../../glosario/entradas/c/correccion-total.md):** corrección parcial más terminación.

Las definiciones fijan el uso en el modelo de decisión diagnóstica. Si una fuente usa otra convención, documenta la traducción. Una palabra definida no equivale a una propiedad demostrada.

## Ejemplo mínimo

Especifica búsqueda lineal de una prueba con cierto tag. Declara invariante sobre el prefijo revisado y variante `n-i`; demuestra resultado encontrado o ausencia al terminar.

Antes de resolver, predice el resultado y la propiedad que debería conservarse. Después marca qué parte del resultado procede de la regla y cuál depende del ejemplo.

## Ejemplo profesional

El planificador del modelo de decisión diagnóstica selecciona el nodo autorizado de menor costo entre candidatos. El argumento prueba que nunca retorna fuera del conjunto elegible y que elimina un candidato por paso. Las pruebas cubren empate, vacío, costo límite y datos inválidos.

La entrega profesional hace visible el costo de simplificar. Incluye al menos una alternativa descartada y la condición que obligaría a revisar la decisión.

## Práctica guiada

1. separa problema de implementación.
2. declara pre y poscondición.
3. formula invariante.
4. elige variante bien fundada.
5. mapea cada parte del argumento a un caso de prueba.
6. solicita una revisión adversarial y corrige el modelo sin borrar la versión que falló.

## Ejercicios

1. **Euclides:** calcula `gcd(2024, 748)` registrando cada paso y señala la medida que decrece.
2. **Peor caso:** explica por qué los números de Fibonacci consecutivos maximizan los pasos de Euclides.
3. **Terminación:** diseña un bucle de reintentos con medida decreciente y un tope, y enuncia ambos.
4. **Oráculo:** escribe una comprobación contra un oráculo para tu función de ordenamiento y añade tres bordes deliberados.

## Reto verificable

Entrega `problem.md`, `model.md` y `checks.md`. Una persona revisora debe poder reconstruir dominio, supuestos, regla, resultado y límite; además debe encontrar qué caso refutaría la solución sin preguntarte oralmente.

## Demostración guiada

1. Declara el dominio y selecciona un caso pequeño calculable a mano.
2. Ejecuta la estrategia paso a paso y conserva estados intermedios.
3. Comprueba el resultado contra la definición, no contra intuición.
4. Introduce el fallo controlado y localiza la primera regla violada.
5. Repara el modelo y repite el caso original y el contraejemplo.

## Preguntas frecuentes

### ¿Qué significa que un algoritmo sea «correcto»?

Que, para toda entrada que cumpla la precondición, termina y devuelve un resultado que cumple la poscondición. La corrección parcial (si termina, es correcto) y la terminación se demuestran por separado.

### ¿Cómo encuentro la medida que decrece?

Busca una cantidad entera no negativa que cada vuelta disminuya: el tamaño del intervalo, el segundo argumento, el número de elementos sin procesar. Si no la encuentras, probablemente no hay garantía de terminación.

### ¿Un caso de prueba que falla invalida el algoritmo?

Si la entrada cumple la precondición, sí: un contraejemplo refuta la afirmación de corrección. Si no la cumple, refuta que la precondición estuviera bien declarada.

### ¿Qué hago con una conjetura abierta como Collatz en producción?

Impón un límite de pasos o de tiempo y decide qué se hace al alcanzarlo. La conjetura no se puede asumir.
## Fallo controlado y diagnóstico

Permite que una prueba fallida se reinserte sin reducir intentos. El invariante puede conservarse y aun así no terminar. Añade presupuesto decreciente y explica por qué llega a cero.

Conserva el modelo fallido, la entrada que lo expone, la regla violada y la corrección. No ajustes solo el resultado esperado para hacer pasar el caso.


Verifica el borde de terminación con una variante defectuosa del algoritmo de Euclides: usa `a % b` sin intercambiar, de modo que `b` no decrece, y ejecútalo con un tope de 100 pasos. **Síntoma:** la ejecución alcanza el tope. **Hipótesis:** la medida no decrece. **Prueba:** imprime `a` y `b` en cada paso. **Conclusión:** el invariante gcd se conserva, pero sin medida decreciente no hay terminación; corregir el intercambio la restaura. Guarda el par de entradas, el tope y la corrección en `checks.md`. Además, compara tu burbuja con `sorted` en 200 casos y añade tres casos deliberados (vacío, duplicados, ya ordenado).

## Errores comunes y cómo corregirlos

| Síntoma | Causa | Corrección |
|---|---|---|
| El algoritmo «funciona» pero a veces no termina | Falta una medida decreciente | Identificar la medida o imponer un tope |
| Se afirma «correcto» tras pocos ejemplos | Evidencia confundida con demostración | Argumentar con invariante para toda la clase de entradas |
| El oráculo y la implementación coinciden y ambos fallan | La referencia es incorrecta | Validar el oráculo con casos independientes |
| Pruebas aleatorias nunca fallan | No ejercitan los bordes | Añadir vacío, duplicados y casos extremos |
| Un programa depende de un resultado abierto | Se asume una conjetura | Imponer límite y política de fallo |

## Entorno y archivos clave

```text
work/SE-P04-C006/
├── problem.md     # contexto, dominio, supuestos y exclusiones
├── model.md       # definiciones, reglas, diagrama y estrategia
├── checks.md      # ejemplos, contraejemplos y aceptación
└── review.md      # objeciones y revisión del modelo
```

El pseudocódigo debe ser independiente de lenguaje y cada diagrama necesita explicación textual. Si usas código para explorar, registra versión, entrada y salida; no lo presentes automáticamente como producto de la clase.

### Laboratorio integrado de la Parte 04

Argumenta `run_model()` de la [especificación contrastable](https://github.com/vladimiracunadev-create/modern-software-engineering-program/tree/main/labs/part-04-contrastable-spec): inicialización del conjunto candidato, preservación del subconjunto, variante de observaciones pendientes y condición de salida. Separa «termina con la lista suministrada» de «resuelve el incidente» y construye un caso inconcluso sin pruebas elegibles.

## Seguridad, ética y accesibilidad

- usa incidentes sintéticos y evita convertir direcciones o usuarios en datos de práctica;
- trata autorización y privacidad como invariantes, no como pasos opcionales;
- registra a quién perjudica un falso positivo, falso negativo o prioridad automática;
- ofrece tablas y texto alternativo para diagramas y símbolos;
- define mecanismo de revisión humana y apelación para recomendaciones;
- no uses un modelo parcial para justificar una decisión irreversible.

## Puente hacia el trabajo con agentes

Un agente en bucle («lee, actúa, observa») es un algoritmo cuya terminación debe diseñarse: una medida que decrece (presupuesto de pasos, de tokens, de tiempo) y una condición de salida. Sin ella, la terminación depende de que el modelo «decida parar», que es como depender de Collatz. Y el oráculo tiene una versión agentic: comparar la salida de un agente con una referencia independiente (un conjunto de casos con resultado conocido) es la base de la evaluación de agentes, con la misma advertencia: coincidir en una muestra no demuestra corrección general.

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



- [MIT 6.006 — Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) — aporta definiciones, invariantes y análisis de estructuras y algoritmos usados en la clase.
- [MIT 6.042J — Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/) — aporta lógica, inducción, relaciones, grafos y técnicas de demostración aplicadas.
- [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) — sitúa la decisión dentro de construcción, diseño, pruebas y práctica profesional de ingeniería de software.

Los cursos y SWEBOK aportan definiciones y métodos; no validan automáticamente el modelo del modelo de decisión diagnóstica. Cada aplicación se sostiene con el artefacto y sus casos.

- [Python: `math.gcd`](https://docs.python.org/3/library/math.html#math.gcd): implementación estándar del máximo común divisor, contrastada con el algoritmo de la Figura 1.
- [Jeffrey Lagarias, «The 3x+1 problem: an annotated bibliography»](https://arxiv.org/abs/math/0309224): estado de la conjetura de Collatz y de los resultados parciales.
- Donald Knuth, *The Art of Computer Programming*, vol. 1 y 2: análisis del algoritmo de Euclides y su peor caso.

## Límites y siguiente paso

Una demostración depende de un modelo preciso y no garantiza rendimiento adecuado. La siguiente clase analiza recursos conforme crece la entrada.

## Glosario

- **[algoritmo](../../../glosario/entradas/a/algoritmo.md):** procedimiento finito y no ambiguo para un problema.
- **[corrección parcial](../../../glosario/entradas/c/correccion-parcial.md):** si termina, satisface la especificación.
- **[terminación](../../../glosario/entradas/t/terminacion.md):** propiedad de finalizar para toda entrada del dominio.
- **[variante](../../../glosario/entradas/v/variante.md):** medida bien fundada que disminuye.
- **[corrección total](../../../glosario/entradas/c/correccion-total.md):** corrección parcial más terminación.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Algoritmo](../../../glosario/entradas/a/algoritmo.md) · [Corrección parcial](../../../glosario/entradas/c/correccion-parcial.md) · [Corrección total](../../../glosario/entradas/c/correccion-total.md) · [Dominio](../../../glosario/entradas/d/dominio.md) · [Estrategia](../../../glosario/entradas/e/estrategia.md) · [Estructura](../../../glosario/entradas/e/estructura.md) · [Regla](../../../glosario/entradas/r/regla.md) · [Terminación](../../../glosario/entradas/t/terminacion.md) · [Variante](../../../glosario/entradas/v/variante.md).

---

[← SE-P04-C005 — Recursión, inducción y razonamiento estructural](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c005-recursion-induccion-y-razonamiento-estructural/README.md) · [↑ Parte 04](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P04-C006.html) · [SE-P04-C007 — Complejidad temporal y espacial →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c007-complejidad-temporal-y-espacial/README.md)
