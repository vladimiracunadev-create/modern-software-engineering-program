# Fold

[↑ Glosario](../../README.md) · [← Flujos estándar](./flujos-estandar.md) · [Fork →](./fork.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Atributo que elige la primera o la segunda ocurrencia de una hora local ambigua.

Definición de trabajo de [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md).

## Por qué importa

La clase donde se define, [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md), existe con este propósito: la clase existe para que trates el texto y el tiempo como datos con reglas propias y no como cadenas y números sin más.

## Cómo funciona

Según [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md):

Una **zona horaria** de la base IANA (`Europe/Madrid`) no es un desfase fijo: es un conjunto de reglas que cambian el desfase en ciertas fechas. En el cambio de primavera, el reloj salta y una franja de horas locales **no existe**; en el de otoño, retrocede y una franja ocurre **dos veces** (**ambigua**; PEP 495 añadió `fold` para elegir cuál). El experimento recorrió 20 horas locales (de 00:00 a 04:45 cada 15 minutos) de dos noches de 2026 en Europe/Madrid: el 29 de marzo, **16** eran únicas y **4** inexistentes (02:00–02:45); el 25 de octubre, **16** únicas y **4** ambiguas. Sobre los 365 días de 2026, **363** duraron 24 horas, **1** duró 23 y **1** duró 25.

Según [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md):

Una política explícita: elegir la primera o la segunda ocurrencia (`fold`), o pedir el desfase. Lo inaceptable es no haber decidido.

## Ejemplo

Ejemplo de [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md) (sección «Preguntas frecuentes»):

Una política explícita: elegir la primera o la segunda ocurrencia (`fold`), o pedir el desfase. Lo inaceptable es no haber decidido.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md)) son:

- **Un texto no se encuentra aunque se ve igual** — causa: formas Unicode distintas. Corrección: normalizar a NFC en la frontera.
- **Un servicio se paraliza con una línea** — causa: patrón con cuantificadores anidados. Corrección: quitar el anidamiento, limitar longitud, `fullmatch`.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md)) son: Las definiciones describen el uso en la CLI diagnóstica. Los estándares enlazados al final fijan los detalles de Unicode, de las zonas horarias y del intercambio de fechas. Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió tiempo de ninguna expresión regular en el motor `re`, no se probaron otras zonas, años ni calendarios y la normalización se limitó a NFC y NFD. El bloque continúa con `SE-P05-C014`, que hace que los tipos del programa no puedan representar un texto sin validar ni una fecha ingenua.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C007](../../../classes/part-05-fundamentos-de-programacion/se-p05-c007-entrada-salida-y-serializacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Atributo](../a/atributo.md), [Desfase](../d/desfase.md), [Hora local ambigua o inexistente](../h/hora-local-ambigua-o-inexistente.md), [Instante](../i/instante.md), [Marca combinante](../m/marca-combinante.md), [NFC y NFD](../n/nfc-y-nfd.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.

**También se usa en** (1 clases más lo mencionan; las que más):

[SE-P12-C002](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c002-requisitos-funcionales-y-reglas-de-negocio/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [PEP 495: Local Time Disambiguation](https://peps.python.org/pep-0495/) — atributo `fold` para horas ambiguas; autoridad: Python Software Foundation.
- [Unicode Standard Annex 15: Unicode Normalization Forms](https://www.unicode.org/reports/tr15/) — formas NFC y NFD y equivalencia canónica; autoridad: Consorcio Unicode.
- [Python: unicodedata](https://docs.python.org/3/library/unicodedata.html) — `normalize` y propiedades de caracteres; autoridad: Python Software Foundation.
- [Python: tipos integrados (str.casefold)](https://docs.python.org/3/library/stdtypes.html) — conversión para comparar sin distinguir mayúsculas; autoridad: Python Software Foundation.
- [Python: módulo re](https://docs.python.org/3/library/re.html) — sintaxis, `\w` y `fullmatch`; autoridad: Python Software Foundation.

---

[↑ Glosario](../../README.md) · [← Flujos estándar](./flujos-estandar.md) · [Fork →](./fork.md)
