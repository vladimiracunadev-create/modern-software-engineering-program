# Delegación

[↑ Glosario](../../README.md) · [← Degraded path](./degraded-path.md) · [Delegación de eventos →](./delegacion-de-eventos.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 25](../../../classes/part-25-diseno-patrones-y-refactorizacion/README.md)

## Definición

Reenvío de una operación del objeto a otro objeto que la realiza.

Definición de trabajo de [SE-P25-C003 — Composición, herencia y delegación](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c003-composicion-herencia-y-delegacion/README.md).

## Por qué importa

En [SE-P25-C003 — Composición, herencia y delegación](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c003-composicion-herencia-y-delegacion/README.md), el tema «Composición y delegación» importa porque dependen solo de lo prometido y obligan a escribir el reenvío.

## Cómo funciona

Según [SE-P25-C003 — Composición, herencia y delegación](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c003-composicion-herencia-y-delegacion/README.md):

En composición, el objeto contiene a otro y le reenvía lo que necesita (delegación). Depende solo de lo que el contenido promete en su interfaz. Cuesta escribir el reenvío y decidir qué parte de la interfaz se expone. Gana en dos cosas: la implementación interna puede cambiar sin que lo note quien contiene, y el contenido se puede sustituir en ejecución (un doble de prueba, otra estrategia).

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P25-C003 — Composición, herencia y delegación](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c003-composicion-herencia-y-delegacion/README.md):

El equipo decide opción por opción. `Fragil`, `Seguro`, `Urgente` y `Refrigerado` se vuelven decoradores de un `CalculadoraEnvio` con la interfaz `costo(envio)`, y el orden se fija por una regla escrita: primero los recargos fijos, después los porcentuales. Una prueba recorre los 24 órdenes y comprueba que solo el orden de la regla es válido. La colección contadora se reescribe por composición. Se deja la herencia para `EnvioInternacional(Envio)`, que sí es un «es un» sustituible, vive en el mismo paquete y comparte el contrato de `SE-P25-C002`.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P25-C003 — Composición, herencia y delegación](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c003-composicion-herencia-y-delegacion/README.md)) son:

- **Un contador cuenta doble tras un cambio interno de la base** — causa: herencia que sobrescribe métodos que la base también usa. Corrección: componer y reenviar solo lo prometido.
- **Cada nueva opción duplica las subclases** — causa: herencia por combinación. Corrección: componer con decoradores o con una lista de recargos.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P25-C003 — Composición, herencia y delegación](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c003-composicion-herencia-y-delegacion/README.md)) son: Las definiciones son operativas para `tarifas`. No convierten términos con una historia más amplia en sinónimos y deben contrastarse con la bibliografía enlazada al final. Se ejecutaron tres análisis con clases reales de Python y datos sintéticos en Windows y Ubuntu (WSL2) con resultados idénticos. No se midió ninguna base de código real; las colecciones, los recargos y las jerarquías aleatorias son construcciones del autor. La siguiente clase nombra patrones que combinan herencia, composición y delegación y examina cuándo describen un problema que existe.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P25-C002](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c002-solid-y-sus-limites/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Objeto](../o/objeto.md), [Operación](../o/operacion.md), [Clase base frágil](../c/clase-base-fragil.md), [Composición](../c/composicion.md), [Herencia](../h/herencia.md), [Orden de resolución de métodos](../o/orden-de-resolucion-de-metodos.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P25-C003 — Composición, herencia y delegación](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c003-composicion-herencia-y-delegacion/README.md) — [Parte 25](../../../classes/part-25-diseno-patrones-y-refactorizacion/README.md), Diseño, patrones y refactorización.

**También se usa en** (16 clases más lo mencionan; las que más):

[SE-P19-C002](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c002-javascript-dom-y-eventos-del-navegador/README.md), [SE-P47-C008](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c008-delegacion-subagentes-y-sistemas-multiagente/README.md), [SE-P44-C001](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c001-liderazgo-tecnico-sin-autoridad-formal/README.md), [SE-P03-C005](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c005-dns-nombres-resolucion-y-fallos/README.md), [SE-P25-C004](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c004-patrones-creacionales-estructurales-y-conductuales/README.md), [SE-P47-C009](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c009-human-in-the-loop-aprobacion-y-acciones-reversibles/README.md), [SE-P25-C002](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c002-solid-y-sus-limites/README.md), [SE-P47-C012](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c012-proyecto-final-producto-operable-construido-desde-spec/README.md).

**Aparece en los casos de estudio:** [Boeing 737 MAX y MCAS](../../../casos/fallo/boeing-737-max-mcas.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Fowler, «Replace Superclass with Delegate»](https://refactoring.com/catalog/replaceSuperclassWithDelegate.html) — paso de herencia a delegación; autoridad: Martin Fowler.
- [Gamma, Helm, Johnson y Vlissides, «Design Patterns» (1994)](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780201633610) — composición frente a herencia de clases; autoridad: los autores (Addison-Wesley).
- [Python: «The Python 2.3 Method Resolution Order»](https://docs.python.org/3/howto/mro.html) — linealización de bases en Python; autoridad: documentación de Python.
- [Fowler, «Replace Subclass with Delegate»](https://refactoring.com/catalog/replaceSubclassWithDelegate.html) — subclases sustituidas por un colaborador; autoridad: Martin Fowler.
- [Liskov y Wing (1994)](https://doi.org/10.1145/197320.197383) — subtipos que preservan el comportamiento; autoridad: ACM TOPLAS.

---

[↑ Glosario](../../README.md) · [← Degraded path](./degraded-path.md) · [Delegación de eventos →](./delegacion-de-eventos.md)
