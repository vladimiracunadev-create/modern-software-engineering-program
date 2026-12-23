# Tipo

[↑ Glosario](../../README.md) · [← Timeout](./timeout.md) · [Tipo de programa →](./tipo-de-programa.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Conjunto de valores y operaciones asociadas.

Definición de trabajo de [SE-P05-C001 — Valores, expresiones, tipos y variables](../../../classes/part-05-fundamentos-de-programacion/se-p05-c001-valores-expresiones-tipos-y-variables/README.md).

## Por qué importa

En [SE-P05-C001 — Valores, expresiones, tipos y variables](../../../classes/part-05-fundamentos-de-programacion/se-p05-c001-valores-expresiones-tipos-y-variables/README.md), el tema «valor» importa porque ¿qué representa y qué tipo tiene?

## Cómo funciona

Según [SE-P05-C001 — Valores, expresiones, tipos y variables](../../../classes/part-05-fundamentos-de-programacion/se-p05-c001-valores-expresiones-tipos-y-variables/README.md):

Un valor es información concreta interpretada según un tipo: `800`, `800.0` y `'800'` no son intercambiables. Enteros de Python tienen precisión arbitraria práctica limitada por memoria; `float` aproxima números binarios y no representa exactamente muchos decimales. Unidades y dominio no vienen incluidos en el tipo incorporado.

Según [SE-P05-C001 — Valores, expresiones, tipos y variables](../../../classes/part-05-fundamentos-de-programacion/se-p05-c001-valores-expresiones-tipos-y-variables/README.md):

Prueba el parser con `budget: true`. Predice el resultado antes de ejecutarlo, ejecútalo con `python -m diagnostic_cli` y observa `invalid_budget` y el código de salida 3. Después sustituye en una copia `type(value) is int` por `isinstance(value, int)` y repite: el JSON `true` pasa como presupuesto 1 y el informe sale con un estado que parece válido. La prueba `test_parse_rejects_boolean_budget_without_silent_integer_coercion` falla en la copia modificada; es el único guardián de esa regla. Registra la causa (`bool` es subtipo de `int`), la regla que debe permanecer (tipo exacto) y la prueba de regresión.

## Ejemplo

Ejemplo de [SE-P05-C001 — Valores, expresiones, tipos y variables](../../../classes/part-05-fundamentos-de-programacion/se-p05-c001-valores-expresiones-tipos-y-variables/README.md) (sección «Ejemplo mínimo»):

Evalúa `0.1 + 0.2`, `bool('false')`, `3 / 2`, `3 // 2` y `'3' * 2`. Antes de ejecutar predice valor y tipo; después explica qué interpretación sería peligrosa en la CLI diagnóstica.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P05-C001 — Valores, expresiones, tipos y variables](../../../classes/part-05-fundamentos-de-programacion/se-p05-c001-valores-expresiones-tipos-y-variables/README.md)) son:

- **`0.1 + 0.2 == 0.3` es `False`** — causa: los floats guardan aproximaciones binarias. Corrección: comparar con tolerancia (`math.isclose`) o trabajar con enteros/`Decimal`.
- **`--enabled false` queda activado** — causa: `bool('false')` es `True` (cadena no vacía). Corrección: parser explícito que acepte solo valores documentados.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Unidades y dominio no vienen incluidos en el tipo incorporado. ([SE-P05-C001](../../../classes/part-05-fundamentos-de-programacion/se-p05-c001-valores-expresiones-tipos-y-variables/README.md))

## Relación con otros conceptos

- **Prerrequisito:** ninguno declarado en las clases.
- **Ver también:** [Conjunto](../c/conjunto.md), [Operación](../o/operacion.md), [Valor](../v/valor.md), [Contrato](../c/contrato.md), [Control](../c/control.md), [Efecto](../e/efecto.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C001 — Valores, expresiones, tipos y variables](../../../classes/part-05-fundamentos-de-programacion/se-p05-c001-valores-expresiones-tipos-y-variables/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.

**También se usa en** (375 clases más lo mencionan; las que más):

[SE-P17-C002](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c002-tutoriales-how-to-referencia-y-explicacion/README.md), [SE-P43-C009](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c009-retiro-archivado-y-disposicion-de-sistemas/README.md), [SE-P31-C008](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c008-compatibilidad-de-esquemas-y-registros/README.md), [SE-P13-C004](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c004-modelos-estructurales-conductuales-y-de-informacion/README.md), [SE-P49-C001](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c001-workflows-frente-a-agentes-cuando-no-usar-un-agente/README.md), [SE-P08-C004](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c004-compiladores-linters-formatters-y-analisis-estatico/README.md), [SE-P32-C006](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c006-consistencia-disponibilidad-y-particiones/README.md), [SE-P13-C012](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c012-proyecto-paquete-de-especificaciones-trazables/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md), [WhatsApp](../../../casos/exito/whatsapp.md), [Uber](../../../casos/exito/uber.md), [Mercado Libre](../../../casos/exito/mercado-libre.md), [Amazon](../../../casos/exito/amazon.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Python Tutorial](https://docs.python.org/3/tutorial/) — define la semántica y los límites de la API de Python utilizada en el experimento.
- [Python Language Reference](https://docs.python.org/3/reference/) — define la semántica y los límites de la API de Python utilizada en el experimento.

---

[↑ Glosario](../../README.md) · [← Timeout](./timeout.md) · [Tipo de programa →](./tipo-de-programa.md)
