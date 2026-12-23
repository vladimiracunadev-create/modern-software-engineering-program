# Abstracción

[↑ Glosario](../../README.md) · [← Abstención](./abstencion.md) · [Abstracción de rama →](./abstraccion-de-rama.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md)

## Definición

Modelo que conserva solo propiedades relevantes.

Definición de trabajo de [SE-P04-C001 — Descomposición, abstracción y reconocimiento de patrones](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c001-descomposicion-abstraccion-y-reconocimiento-de-patrones/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P05-C010 — Legibilidad, nombres y mantenimiento básico](../../../classes/part-05-fundamentos-de-programacion/se-p05-c010-legibilidad-nombres-y-mantenimiento-basico/README.md): Concepto que oculta detalle bajo contrato.

## Por qué importa

La clase donde se define, [SE-P04-C001 — Descomposición, abstracción y reconocimiento de patrones](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c001-descomposicion-abstraccion-y-reconocimiento-de-patrones/README.md), existe con este propósito: la clase existe para descomponer un problema por responsabilidades y contratos sin perder restricciones transversales.

## Cómo funciona

Según [SE-P04-C001 — Descomposición, abstracción y reconocimiento de patrones](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c001-descomposicion-abstraccion-y-reconocimiento-de-patrones/README.md):

Abstraer es conservar propiedades relevantes para una pregunta y omitir las demás. Para ordenar diagnósticos basta una categoría de costo y poder discriminante; la marca del comando puede omitirse. Si el modelo decide permisos, omitir quién ejecuta sería una pérdida crítica. Toda abstracción declara propósito y exclusiones.

Según [SE-P05-C010 — Legibilidad, nombres y mantenimiento básico](../../../classes/part-05-fundamentos-de-programacion/se-p05-c010-legibilidad-nombres-y-mantenimiento-basico/README.md):

Un buen nombre también puede mentir. Si `cost` dejara de ser un entero de unidades abstractas y pasara a ser dinero, el nombre seguiría prometiendo lo anterior; y `timeout_seconds` frente a `t` hace visible la unidad, pero solo mientras sea cierta. Los nombres necesitan mantenimiento igual que el código. La función `select_next` dice lo que hace; `_partition_size` explica que mide el tamaño del grupo más grande; ambos mantienen un mismo nivel de abstracción en su cuerpo (no mezclan detalles de bajo nivel con decisiones de alto nivel).

## Ejemplo

Caso medido en la sección «Qué conserva y qué descarta la abstracción» de [SE-P04-C001 — Descomposición, abstracción y reconocimiento de patrones](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c001-descomposicion-abstraccion-y-reconocimiento-de-patrones/README.md):

Abstraer es decidir qué ignorar. El modelo conserva el conjunto cerrado de hipótesis, los costos, la autorización y el presupuesto, y descarta la distribución de latencias, los fallos parciales y las causas simultáneas. La Figura 3 pone el descarte junto al riesgo que introduce. La pregunta de control es: *¿qué descarte podría invalidar la conclusión y cómo me daría cuenta?* Si ninguna observación podría delatar el descarte, la abstracción no es una simplificación sino una apuesta.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P04-C001 — Descomposición, abstracción y reconocimiento de patrones](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c001-descomposicion-abstraccion-y-reconocimiento-de-patrones/README.md)) son:

- **El árbol enumera funciones del programa** — causa: se describe la implementación, no el problema. Corrección: reescribir con decisión, hipótesis, pruebas y restricciones.
- **Una prueba aparece sin resultado bajo alguna hipótesis** — causa: la matriz está incompleta. Corrección: completar cada celda o declarar `unknown` y puntuar en cero.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- *¿qué descarte podría invalidar la conclusión y cómo me daría cuenta?* Si ninguna observación podría delatar el descarte, la abstracción no es una simplificación sino una apuesta. ([SE-P04-C001](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c001-descomposicion-abstraccion-y-reconocimiento-de-patrones/README.md))

## Relación con otros conceptos

- **Prerrequisito:** ninguno declarado en las clases.
- **Ver también:** [Contrato](../c/contrato.md), [Modelo](../m/modelo.md), [Propiedad](../p/propiedad.md), [Caracterización](../c/caracterizacion.md), [Control](../c/control.md), [Descomposición](../d/descomposicion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P04-C001 — Descomposición, abstracción y reconocimiento de patrones](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c001-descomposicion-abstraccion-y-reconocimiento-de-patrones/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.
- [SE-P05-C010 — Legibilidad, nombres y mantenimiento básico](../../../classes/part-05-fundamentos-de-programacion/se-p05-c010-legibilidad-nombres-y-mantenimiento-basico/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.

**También se usa en** (27 clases más lo mencionan; las que más):

[SE-P43-C005](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c005-strangler-branch-by-abstraction-y-anticorruption/README.md), [SE-P25-C002](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c002-solid-y-sus-limites/README.md), [SE-P02-C001](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c001-windows-linux-macos-y-sus-modelos-operativos/README.md), [SE-P17-C005](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c005-diagramas-modelos-y-documentacion-visual/README.md), [SE-P21-C003](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c003-nativo-hibrido-web-wrapper-y-cross-platform/README.md), [SE-P06-C002](../../../classes/part-06-paradigmas-de-programacion/se-p06-c002-programacion-procedural-y-descomposicion-funcional/README.md), [SE-P03-C012](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c012-proyecto-servicio-observable-y-tolerante-a-fallos-de-red/README.md), [SE-P04-C002](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c002-logica-proposicional-predicados-e-inferencia/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) — sitúa la decisión dentro de construcción, diseño, pruebas y práctica profesional de ingeniería de software.
- [MIT 6.042J — Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/) — aporta lógica, inducción, relaciones, grafos y técnicas de demostración aplicadas.
- [Python Tutorial](https://docs.python.org/3/tutorial/) — define la semántica y los límites de la API de Python utilizada en el experimento.
- [Python Language Reference](https://docs.python.org/3/reference/) — define la semántica y los límites de la API de Python utilizada en el experimento.

---

[↑ Glosario](../../README.md) · [← Abstención](./abstencion.md) · [Abstracción de rama →](./abstraccion-de-rama.md)
