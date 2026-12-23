# SE-P51-C011 — Taller: evaluar una institución de punta a punta

[← SE-P51-C010 — Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C011.html) · [SE-P51-C012 — Proyecto: dossier de arquitectura empresarial trazable →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c012-proyecto-dossier-de-arquitectura-empresarial-trazable/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** El taller existe para que juntes en una sola evaluación las herramientas de las diez clases anteriores y descubras lo que ninguna muestra por separado: dónde coinciden los hallazgos. Una evaluación de arquitectura de una institución es un trabajo corto y acotado: se levanta un inventario, se calcula una prioridad, se revisan las vistas contra las preocupaciones, se valida el reparto de decisiones, se ordenan los hallazgos por gravedad y se redacta un informe que separa lo medido de lo supuesto. El entregable es un informe que otra persona pueda repetir.

**Por qué aparece aquí.** Es la clase 11 de la parte: un taller de seis horas. Aplica `SE-P51-C001` (decisiones y responsables), `SE-P51-C002` (capacidades), `SE-P51-C004` (partes interesadas y vistas), `SE-P51-C007` (impacto y comparación de notaciones) y `SE-P51-C010` (gobierno), sobre los datos de la *Municipalidad de Valle Claro*. Prepara `SE-P51-C012`, el proyecto que exige un dossier trazable.

**Error conceptual que debe corregir.** Creer que una evaluación es una lista de problemas. Es un argumento: un conjunto de hallazgos con evidencia, ordenados por una regla declarada, de modo que quien lo lea pueda estar en desacuerdo con la regla sin dudar de los hechos. La segunda corrección: tomar la gravedad como verdad. Es una fórmula; cambiar la fórmula cambia el orden.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántos hallazgos tendrá la evaluación y cuál será el más grave. Después ejecutas el taller, discutes la regla de gravedad y escribes el informe.

**Evidencia de aprendizaje.** `informe-de-evaluacion.md` con el inventario, los hallazgos ordenados, la regla de gravedad y una sección «qué no se midió».

**Límite de la conclusión.** Los datos son los sintéticos de una institución ficticia y la gravedad es una fórmula del autor (importancia por brecha más apoyos legados, dos veces el número de aplicaciones en duplicidad, 3 por huérfano, 4 por preocupación sin punto de vista y 5 por problema de RACI). No se evaluó ninguna institución real.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [The Open Group, TOGAF Standard, 10.ª edición](https://pubs.opengroup.org/togaf-standard/) | Respalda el análisis de brechas, el gobierno y el uso de capacidades para estructurar una evaluación. | No fija una fórmula de gravedad. |
| [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html) | Respalda revisar las preocupaciones de las partes interesadas contra puntos de vista y vistas. | No define cómo ordenar hallazgos. |
| [SEI, The Architecture Tradeoff Analysis Method](https://www.sei.cmu.edu/library/the-architecture-tradeoff-analysis-method/) | Respalda evaluar una arquitectura con escenarios y exponer riesgos y puntos de sensibilidad. | No se ejecutó aquí una evaluación ATAM completa. |

## Antes de empezar

Recupera lo aprendido en `SE-P51-C001` a `SE-P51-C010`. La pregunta activa es: **si tuvieras una tarde para evaluar la arquitectura de una institución, ¿qué cuatro cosas mirarías primero y qué evidencia pedirías de cada una?**

## Prerrequisitos

- Haber completado `SE-P51-C001` a `SE-P51-C010`.
- Python 3.11 o posterior.
- Los archivos `scripts/experiments_part51_a.py`, `scripts/experiments_part51_b.py` y `scripts/experiments_part51_lab.py`.

## Problema auténtico

La alcaldía de Valle Claro pide una evaluación de dos páginas de la arquitectura de la institución para decidir el presupuesto del próximo año. Dispone de un inventario de 18 aplicaciones y 14 capacidades, la matriz de decisiones, las seis partes interesadas con sus preocupaciones, los cinco puntos de vista y el estado de los estándares. Nadie ha cruzado esas fuentes.

La evaluación debe responder tres preguntas: ¿dónde están los mayores riesgos?, ¿qué parte del problema es de estructura (aplicaciones) y qué parte de gobierno (decisiones, vistas, estándares)? y ¿qué no se pudo evaluar? La tercera suele omitirse y es la que protege a quien lee.

## Objetivos observables

Al terminar podrás:

1. combinar fuentes de distinta naturaleza (inventario, matriz, vistas) en una lista única de hallazgos;
2. declarar una regla de gravedad y aplicarla de forma reproducible;
3. separar hallazgos de estructura, de duplicidad, de gobierno y de cobertura;
4. detectar cuándo contar hallazgos y sumar gravedad dan prioridades distintas;
5. redactar un informe que distinga lo medido, lo supuesto y lo no evaluado.

## Mapa conceptual

![Diagrama de flujo con 8 pasos. Recorrido: «Inventario: capacidades y aplicaciones», «Matriz de decisiones», «Preocupaciones y vistas» y «Estándares y excepciones»; luego «Hallazgos»; luego «Regla de gravedad»; luego «Orden»; luego «Informe: medido, supuesto, no evaluado».](../../../site/assets/figures/mermaid-f71e9149e4.svg)

**Cómo leer el diagrama:** empieza en «Inventario: capacidades y aplicaciones», «Matriz de decisiones» y «Preocupaciones y vistas» y sigue las flechas hasta el final del recorrido.

## Temas y por qué importan

- **Fuentes cruzadas.** Un hallazgo fuerte suele aparecer en más de una.
- **Regla declarada.** Quien lee puede cuestionar la regla sin cuestionar los hechos.
- **Tipos de hallazgo.** Legado, duplicidad, huérfanos, preocupaciones sin vista y problemas de reparto.
- **Gravedad y cantidad.** No son lo mismo.
- **Qué no se midió.** Sin esa sección, el informe sugiere más certeza de la que tiene.

## Conceptos y decisiones

### 1. Seis pasos

(1) Inventario: 18 aplicaciones y 14 capacidades. (2) Prioridad y apoyo (`SE-P51-C002`). (3) Vistas: nueve preocupaciones contra cinco puntos de vista (`SE-P51-C004`). (4) Decisiones: el RACI de 16 decisiones (`SE-P51-C001`). (5) Hallazgos con gravedad. (6) Informe con límites.

### 2. La regla de gravedad

Para una capacidad de importancia 4 o 5 que dependa de aplicaciones legadas o planillas: importancia por (brecha de madurez más número de aplicaciones no vigentes). Para una capacidad con tres o más aplicaciones: el doble del número de aplicaciones (posible duplicidad). Para una aplicación sin capacidad de negocio: 3. Para una preocupación sin punto de vista: 4. Para un problema de reparto de decisiones: 5 por cada uno. Es una regla del autor, escrita para ser discutida.

### 3. Resultado

Once hallazgos. Los ocho más graves: permisos de edificación depende de legado (25), gestión documental (12), patentes comerciales (12), duplicidad en patentes (8), duplicidad en permisos (8), servicios sociales (8), duplicidad en tránsito (6) y una preocupación sin punto de vista (4). Tres tienen gravedad 10 o más. La matriz de decisiones no aporta hallazgos: está bien.

### 4. Tipos y cuenta

Por tipo, el legado concentra 4 hallazgos y 57 de los 94 puntos (61 %); la duplicidad, 3 hallazgos y 22 puntos; las preocupaciones sin punto de vista, 3 y 12; los huérfanos, 1 y 3. Contar hallazgos (4, 3, 3, 1) y sumar gravedad (57, 22, 12, 3) da órdenes casi iguales aquí, pero la brecha cambia: el legado pesa más del doble por hallazgo.

### 5. La concentración

El hallazgo más grave (25) pesa más que los dos siguientes juntos (24). Eso dice dónde empezar, no si el resto puede esperar. En la evaluación aparece también una conclusión que ninguna clase por separado mostraba: permisos de edificación es, a la vez, de prioridad 10 (`SE-P51-C002`), apoyado en tres sistemas legados o planilla, con cuatro aplicaciones en duplicidad y con el sistema de permisos cumpliendo 1 de 6 estándares (`SE-P51-C010`).

### 6. Lo que no se midió

El informe declara: no se midió el uso real de ninguna aplicación; no se evaluó el costo; las importancias y las madureces son supuestos; el reparto de decisiones se validó en su estructura y no en su cumplimiento; no se entrevistó a ninguna persona. Esta sección es la que permite confiar en el resto.

### 7. Cuándo la evaluación engaña

Cuando se presenta la gravedad como un número objetivo, cuando se omiten las áreas que no cooperaron o cuando se mezcla lo medido con lo opinado. Una buena evaluación reconoce lo que no vio.

## Los hallazgos más graves

La primera figura ordena los ocho principales.

![Barras horizontales con la gravedad de los ocho primeros de 11 hallazgos: permisos de edificación por legado 25, gestión documental 12, patentes 12, duplicidades de patentes y permisos 8 cada una, servicios sociales 8, tránsito 6 y una preocupación sin punto de vista 4.](../../../content/part-51/figures/se-p51-c011-hallazgos.svg)

**Cómo leer la figura.** Cada barra es un hallazgo; su largo, la gravedad. Mira la distancia entre la primera y las demás. **Dónde deja de valer:** la gravedad es una fórmula del autor; con otras ponderaciones, el orden de los intermedios cambia.

## De dónde vienen

La segunda medida agrupa los hallazgos por tipo.

![Barras apiladas con 11 hallazgos y su gravedad según el tipo: legado 4 y 57 puntos, duplicidad 3 y 22, huérfano 1 y 3, preocupación sin punto de vista 3 y 12; el RACI no aporta hallazgos.](../../../content/part-51/figures/se-p51-c011-fuentes.svg)

**Cómo leer la figura.** Dos barras: la cantidad de hallazgos y su gravedad total, divididas por tipo. Mira cómo el legado ocupa una porción mayor en la segunda. **Dónde deja de valer:** mezcla dos unidades (hallazgos y puntos) en un mismo eje; sirve para comparar proporciones, no valores absolutos.

## El flujo del taller

La tercera figura resume los seis pasos.

![Seis pasos encadenados: inventario, prioridad, vistas, decisiones, hallazgos con gravedad e informe con límites.](../../../content/part-51/figures/se-p51-c011-flujo.svg)

**Cómo leer la figura.** Los pasos se leen de izquierda a derecha y de arriba abajo; la flecha larga marca el paso de la fila superior a la inferior. Mira que el último paso es el informe con límites, no los hallazgos. **Dónde deja de valer:** el taller es lineal por claridad; en un caso real, un hallazgo del paso cinco puede reabrir el inventario.

## Definiciones de trabajo

- **[Evaluación de arquitectura](../../../glosario/entradas/e/evaluacion-de-arquitectura.md):** análisis acotado de una arquitectura que produce hallazgos con evidencia.
- **[Hallazgo](../../../glosario/entradas/h/hallazgo.md):** hecho comprobable que representa un riesgo o una oportunidad.
- **[Gravedad](../../../glosario/entradas/g/gravedad.md):** puntaje de ordenamiento que sigue una regla declarada.
- **[Duplicidad](../../../glosario/entradas/d/duplicidad.md):** varias aplicaciones sosteniendo la misma capacidad.
- **[Aplicación huérfana](../../../glosario/entradas/a/aplicacion-huerfana.md):** aplicación sin capacidad de negocio asociada.
- **[Alcance](../../../glosario/entradas/a/alcance.md):** lo que la evaluación cubrió y lo que dejó fuera.

## Ejemplo mínimo

Tres hallazgos con la regla de la clase:

```text
Capacidad C (importancia 5, brecha 2, 2 aplicaciones no vigentes)  -> 5 * (2 + 2) = 20
Capacidad D con 3 aplicaciones                                    -> 2 * 3 = 6
Aplicación sin capacidad                                          -> 3
```

Orden: 20, 6, 3. Si la regla duplicara el peso de la duplicidad, D pasaría a 12 y seguiría detrás de C, pero adelante de la huérfana. Toda regla debe probarse así: ¿qué hallazgo cambia de posición si se cambia el peso?

## Ejemplo profesional

Resultado del taller:

```text
python scripts/experiments_part51_b.py 623
11 hallazgos; los 8 más graves:
25  Permisos de edificación: depende de Sistema de permisos, Gestor documental, Inspecciones en planilla
12  Gestión documental: depende de Gestor documental
12  Patentes comerciales: depende de Sistema de patentes, Inspecciones en planilla
...
Hallazgos de gravedad ≥10: 3
```

El informe de dos páginas dice: (1) permisos de edificación concentra el mayor riesgo y la mayor prioridad: invertir ahí primero; (2) el 61 % de la gravedad viene de dependencias de sistemas legados; (3) la matriz de decisiones está bien definida, pero tres preocupaciones no tienen punto de vista; (4) lo no evaluado: uso real, costos, entrevistas. La alcaldía puede discrepar con la regla de gravedad sin discrepar con los hechos, porque están separados.

## Práctica guiada

1. Ejecuta `python scripts/experiments_part51_b.py 623` y lee los hallazgos.
2. Antes de leer el resultado, predice cuántos hay y cuál es el más grave.
3. Cambia la regla: duplica el peso de la duplicidad. ¿Qué hallazgos cambian de posición?
4. Añade un hallazgo propio (por ejemplo, una excepción vencida de `SE-P51-C010`) y define su gravedad.
5. Redacta el informe de dos páginas con una sección «qué no se midió».
6. Entrega `informe-de-evaluacion.md`.

## Ejercicios

1. Explica por qué la regla de gravedad se declara en el informe.
2. Propón una regla distinta que ponga el costo en la fórmula. ¿Qué dato necesitarías?
3. Dos hallazgos empatan en 12. ¿Cómo los ordenas y por qué?
4. La alcaldía discrepa con el hallazgo de gestión documental. ¿Qué parte discute y cuál no?
5. Escribe cinco cosas que esta evaluación no pudo medir.

## Reto verificable

Escribe una función que reciba los hallazgos y una lista de pesos por tipo y devuelva el orden. Compárala con el orden base: reporta qué hallazgos cambian de posición. Pruébala con pesos iguales (sin cambios) y con la duplicidad duplicada.

## Caso conductor

Valle Claro publicó el informe con una nota: «La gravedad es una ordenación de este informe y no una medida de riesgo». La alcaldía aprobó invertir primero en permisos de edificación y pidió otra evaluación con costos para el siguiente ciclo. Pidieron además que el informe incluyera una persona de cada área como revisora de los hechos de su ámbito.

## Preguntas frecuentes

### ¿Cuánto debe durar una evaluación como esta?

Una a dos semanas con datos disponibles. Con entrevistas, más.

### ¿Quién debe revisarla?

Alguien de cada área evaluada, para los hechos; una persona externa, para la regla.

### ¿Por qué no hay recomendaciones?

La clase evalúa; recomendar exige costos, que esta evaluación no tiene.

### ¿Puedo usar otra fórmula?

Sí, mientras la declares y pruebes cómo cambia el orden.

## Fallo controlado y diagnóstico

**Fallo.** Un jefe de área rechaza el informe: dice que su aplicación «no es duplicada».

**Diagnóstico paso a paso.** (1) Se revisa el cruce: la capacidad tiene cuatro aplicaciones. (2) El jefe señala que una de ellas ya no se usa. (3) Se verifica: está en el inventario pero sin usuarios. (4) Se concluye que el inventario estaba desactualizado y el hallazgo era correcto respecto de él.

**Corrección.** Se corrige el inventario, se recalcula y se añade al informe la fecha de corte del inventario. La lección es que el informe es tan bueno como sus datos de entrada, y que declararlos protege la credibilidad.

## Errores comunes y cómo corregirlos

- **Presentar la gravedad como verdad.** Corrige declarando la regla.
- **Omitir lo no medido.** Corrige con una sección explícita.
- **Mezclar hechos y opiniones.** Corrige separándolos.
- **No probar la sensibilidad de la regla.** Corrige cambiando pesos y viendo qué se mueve.
- **Informe sin fecha de corte.** Corrige fechando los datos.

## Entorno y archivos clave

- `scripts/experiments_part51_b.py`: función `e623`, que reutiliza `experiments_part51_a.py` y `experiments_part51_lab.py`; se ejecuta con `python scripts/experiments_part51_b.py 623`.
- `scripts/figures_part51_b.py`: las tres figuras de la clase.
- Solo biblioteca estándar de Python.

## Seguridad, ética y accesibilidad

Una evaluación puede señalar a personas o equipos; redacta sobre sistemas y decisiones, no sobre individuos. Trata el informe como confidencial si describe debilidades. Revisa que las partes interesadas con menos poder (ciudadanía, personas con discapacidad) estén representadas en las preocupaciones. Las figuras escriben los valores y no dependen solo del color.

## Puente hacia el trabajo con agentes

Un agente puede redactar el informe con fluidez. Exige que cada hallazgo cite el dato de origen, que la regla de gravedad esté escrita antes, que lo no evaluado figure y que una persona firme. Revisa que el agente no complete datos faltantes del inventario por inferencia.

## Transferencia

Haz una evaluación de una hora de un sistema tuyo con tres tipos de hallazgo. Declara la regla de gravedad, cambia un peso y anota qué cambia. Redacta la sección «qué no se midió».

## Evaluación y evidencia

| Criterio | Evidencia aceptable | Rechazo |
|---|---|---|
| Fuentes | Inventario, vistas y decisiones cruzadas | Una sola fuente |
| Regla | Declarada y probada | «Gravedad según criterio» |
| Hallazgos | Dato de origen en cada uno | Lista sin evidencia |
| Sensibilidad | Qué cambia al variar un peso | Sin análisis |
| Límites | Sección «qué no se midió» | Ausente |

## Fuentes

- The Open Group. [The TOGAF Standard, 10th Edition](https://pubs.opengroup.org/togaf-standard/).
- ISO/IEC/IEEE. [42010:2022 Architecture description](https://www.iso.org/standard/74393.html).
- Software Engineering Institute. [The Architecture Tradeoff Analysis Method](https://www.sei.cmu.edu/library/the-architecture-tradeoff-analysis-method/).

## Límites y siguiente paso

La regla de gravedad y los datos son del autor sobre una institución ficticia; no se evaluó ninguna organización ni se ejecutó un ATAM completo. El siguiente paso, `SE-P51-C012`, es el proyecto: un dossier de arquitectura trazable en que cada requisito, decisión, brecha, paquete y riesgo se conecta y un programa lo verifica.

## Glosario

| Término | Definición breve |
|---|---|
| Hallazgo | Hecho comprobable que es riesgo u oportunidad |
| Gravedad | Puntaje de ordenamiento con regla declarada |
| Duplicidad | Varias aplicaciones sostienen la misma capacidad |
| Aplicación huérfana | Aplicación sin capacidad de negocio |
| Alcance | Lo que la evaluación cubrió y lo que dejó fuera |

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Alcance](../../../glosario/entradas/a/alcance.md) · [Aplicación huérfana](../../../glosario/entradas/a/aplicacion-huerfana.md) · [Duplicidad](../../../glosario/entradas/d/duplicidad.md) · [Evaluación de arquitectura](../../../glosario/entradas/e/evaluacion-de-arquitectura.md) · [Gravedad](../../../glosario/entradas/g/gravedad.md) · [Hallazgo](../../../glosario/entradas/h/hallazgo.md) · [Resultado](../../../glosario/entradas/r/resultado.md).

---

[← SE-P51-C010 — Gobierno de arquitectura: excepciones, portafolio y construir, comprar o reutilizar](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c010-gobierno-de-arquitectura-excepciones-portafolio-y-construir-comprar-o-reutilizar/README.md) · [↑ Parte 51](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P51-C011.html) · [SE-P51-C012 — Proyecto: dossier de arquitectura empresarial trazable →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c012-proyecto-dossier-de-arquitectura-empresarial-trazable/README.md)
