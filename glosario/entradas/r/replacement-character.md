# Replacement character

[↑ Glosario](../../README.md) · [← Repl y ciclo de realimentación](./repl-y-ciclo-de-realimentacion.md) · [Replanificación →](./replanificacion.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md)

## Definición

Replacement character U+FFFD hace visible una decodificación no
recuperada.

Tomado del glosario de [SE-P01-C003 — Texto, Unicode, codificaciones y mojibake](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md).

## Por qué importa

La clase donde se define, [SE-P01-C003 — Texto, Unicode, codificaciones y mojibake](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md), existe con este propósito: la clase existe para distinguir carácter, punto de código, unidades de código, bytes y glifo al diagnosticar texto.

## Cómo funciona

[SE-P01-C003 — Texto, Unicode, codificaciones y mojibake](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: consulta la clase para el mecanismo completo.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P01-C003 — Texto, Unicode, codificaciones y mojibake](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md):

Una importación recibe CSV sin charset. En vez de probar hasta “verse bien”, se obtiene metadato del productor, se conserva original, se valida muestra multilingüe y se rechazan secuencias inválidas con informe de fila.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P01-C003 — Texto, Unicode, codificaciones y mojibake](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md)) son:

- **`len()` se interpreta como caracteres visibles** — causa: puntos y grafemas confundidos. Corrección: declara la unidad que cuentas.
- **texto “arreglado” con reemplazos** — causa: se atacó apariencia. Corrección: reconstruye codificación y conserva original.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P01-C003 — Texto, Unicode, codificaciones y mojibake](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md)) son: No cubre segmentación completa ni seguridad de identificadores. `SE-P01-C004` estudia números y precisión.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P01-C002](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c002-bits-bytes-bases-numericas-y-representacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Codificación](../c/codificacion.md), [Grafema](../g/grafema.md), [Mojibake](../m/mojibake.md), [Normalización](../n/normalizacion.md), [Punto de código](../p/punto-de-codigo.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P01-C003 — Texto, Unicode, codificaciones y mojibake](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Repl y ciclo de realimentación](./repl-y-ciclo-de-realimentacion.md) · [Replanificación →](./replanificacion.md)
