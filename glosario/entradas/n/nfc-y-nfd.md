# NFC y NFD

[↑ Glosario](../../README.md) · [← Nemesis](./nemesis.md) · [Nibble →](./nibble.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Formas de normalización que componen o descomponen los caracteres con marcas.

Definición de trabajo de [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md).

## Por qué importa

La clase donde se define, [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md), existe con este propósito: la clase existe para que trates el texto y el tiempo como datos con reglas propias y no como cadenas y números sin más.

## Cómo funciona

[SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: Las definiciones describen el uso en la CLI diagnóstica. Los estándares enlazados al final fijan los detalles de Unicode, de las zonas horarias y del intercambio de fechas.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md):

La CLI diagnóstica incorpora una función `normalizar_objetivo(texto)` en la frontera: `unicodedata.normalize("NFC", texto).strip().casefold()`, con un límite de 128 caracteres comprobado antes de aplicar el patrón de validación (`fullmatch` con una clase de caracteres y un solo cuantificador). El catálogo guarda la forma normalizada y la forma original para mostrarla.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md)) son:

- **Un texto no se encuentra aunque se ve igual** — causa: formas Unicode distintas. Corrección: normalizar a NFC en la frontera.
- **Un servicio se paraliza con una línea** — causa: patrón con cuantificadores anidados. Corrección: quitar el anidamiento, limitar longitud, `fullmatch`.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md)) son: Las definiciones describen el uso en la CLI diagnóstica. Los estándares enlazados al final fijan los detalles de Unicode, de las zonas horarias y del intercambio de fechas. Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió tiempo de ninguna expresión regular en el motor `re`, no se probaron otras zonas, años ni calendarios y la normalización se limitó a NFC y NFD. El bloque continúa con `SE-P05-C014`, que hace que los tipos del programa no puedan representar un texto sin validar ni una fecha ingenua.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C007](../../../classes/part-05-fundamentos-de-programacion/se-p05-c007-entrada-salida-y-serializacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Normalización](./normalizacion.md), [Desfase](../d/desfase.md), [Fold](../f/fold.md), [Hora local ambigua o inexistente](../h/hora-local-ambigua-o-inexistente.md), [Instante](../i/instante.md), [Marca combinante](../m/marca-combinante.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.

**También se usa en** (3 clases más lo mencionan; las que más):

[SE-P18-C005](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c005-tui-terminales-y-accesibilidad/README.md), [SE-P01-C003](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md), [SE-P14-C009](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c009-internacionalizacion-localizacion-y-formatos-culturales/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Unicode Standard Annex 15: Unicode Normalization Forms](https://www.unicode.org/reports/tr15/) — formas NFC y NFD y equivalencia canónica; autoridad: Consorcio Unicode.
- [Python: unicodedata](https://docs.python.org/3/library/unicodedata.html) — `normalize` y propiedades de caracteres; autoridad: Python Software Foundation.
- [Python: tipos integrados (str.casefold)](https://docs.python.org/3/library/stdtypes.html) — conversión para comparar sin distinguir mayúsculas; autoridad: Python Software Foundation.
- [Python: módulo re](https://docs.python.org/3/library/re.html) — sintaxis, `\w` y `fullmatch`; autoridad: Python Software Foundation.
- [Python: HOWTO de expresiones regulares](https://docs.python.org/3/howto/regex.html) — cómo retrocede el motor ante un cuantificador voraz; autoridad: Python Software Foundation.

---

[↑ Glosario](../../README.md) · [← Nemesis](./nemesis.md) · [Nibble →](./nibble.md)
