# Plegado de mayúsculas

[↑ Glosario](../../README.md) · [← Plazo de visibilidad](./plazo-de-visibilidad.md) · [Poda →](./poda.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Conversión para comparar texto sin distinguir mayúsculas, más completa que `lower()`.

Definición de trabajo de [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P19-C005 — Formularios, validación y experiencia de error](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c005-formularios-validacion-y-experiencia-de-error/README.md): Transformación para comparar sin distinguir mayúsculas, más completa que pasar a minúsculas.

## Por qué importa

La clase donde se define, [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md), existe con este propósito: la clase existe para que trates el texto y el tiempo como datos con reglas propias y no como cadenas y números sin más.

## Cómo funciona

Según [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md):

**Cómo leer la figura.** Cada grupo es una operación; la barra coral es el resultado con formas mezcladas y la verde, tras normalizar. La figura muestra tres operaciones distintas (igualdad, búsqueda y tokenización) que fallan por la misma causa. **Dónde deja de valer:** normalizar a NFC no resuelve todo, porque no trata las mayúsculas (`casefold`), los espacios invisibles, los caracteres de aspecto parecido de otros alfabetos ni la comparación según el idioma; son 12 palabras españolas sintéticas, no un corpus.

Según [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md):

La CLI diagnóstica incorpora una función `normalizar_objetivo(texto)` en la frontera: `unicodedata.normalize("NFC", texto).strip().casefold()`, con un límite de 128 caracteres comprobado antes de aplicar el patrón de validación (`fullmatch` con una clase de caracteres y un solo cuantificador). El catálogo guarda la forma normalizada y la forma original para mostrarla. Para el inicio de una ventana de mantenimiento, el archivo de plan exige un instante con desfase (`2026-03-29T01:30:00+00:00`), se rechaza cualquier fecha ingenua con un mensaje que indica la regla, y las recurrentes se guardan como una regla con zona y política para inexistentes (adelantar a la primera hora válida) y ambiguas (ejecutar solo la primera). Una prueba recorre las dos madrugadas del experimento para comprobar que la ventana se ejecuta una vez por noche.

## Ejemplo

Ejemplo de [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md) (sección «Ejemplo profesional»):

La CLI diagnóstica incorpora una función `normalizar_objetivo(texto)` en la frontera: `unicodedata.normalize("NFC", texto).strip().casefold()`, con un límite de 128 caracteres comprobado antes de aplicar el patrón de validación (`fullmatch` con una clase de caracteres y un solo cuantificador). El catálogo guarda la forma normalizada y la forma original para mostrarla. Para el inicio de una ventana de mantenimiento, el archivo de plan exige un instante con desfase (`2026-03-29T01:30:00+00:00`), se rechaza cualquier fecha ingenua con un mensaje que indica la regla, y las recurrentes se guardan como una regla con zona y política para inexistentes (adelantar a la primera hora válida) y ambiguas (ejecutar solo la primera).

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Una comparación sin mayúsculas falla con «ß»** — causa: se usó `lower()`. Corrección: `casefold()`. ([SE-P05-C013](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- **Dónde deja de valer:** normalizar a NFC no resuelve todo, porque no trata las mayúsculas (`casefold`), los espacios invisibles, los caracteres de aspecto parecido de otros alfabetos ni la comparación según el idioma; son 12 palabras españolas sintéticas, no un corpus. ([SE-P05-C013](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C007](../../../classes/part-05-fundamentos-de-programacion/se-p05-c007-entrada-salida-y-serializacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Clave de idempotencia](../c/clave-de-idempotencia.md), [Desfase](../d/desfase.md), [Fold](../f/fold.md), [Hora local ambigua o inexistente](../h/hora-local-ambigua-o-inexistente.md), [Instante](../i/instante.md), [Marca combinante](../m/marca-combinante.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P19-C005 — Formularios, validación y experiencia de error](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c005-formularios-validacion-y-experiencia-de-error/README.md) — [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md), Web, frontend y aplicaciones progresivas.

**También se usa en** (3 clases más lo mencionan; las que más):

[SE-P14-C009](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c009-internacionalizacion-localizacion-y-formatos-culturales/README.md), [SE-P01-C003](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md), [SE-P02-C002](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c002-sistemas-de-archivos-rutas-enlaces-y-metadatos/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «casefold».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Python: tipos integrados (str.casefold)](https://docs.python.org/3/library/stdtypes.html) — conversión para comparar sin distinguir mayúsculas; autoridad: Python Software Foundation.
- [Unicode Standard Annex 15: Unicode Normalization Forms](https://www.unicode.org/reports/tr15/) — formas NFC y NFD y equivalencia canónica; autoridad: Consorcio Unicode.
- [Python: unicodedata](https://docs.python.org/3/library/unicodedata.html) — `normalize` y propiedades de caracteres; autoridad: Python Software Foundation.
- [Python: módulo re](https://docs.python.org/3/library/re.html) — sintaxis, `\w` y `fullmatch`; autoridad: Python Software Foundation.
- [Python: HOWTO de expresiones regulares](https://docs.python.org/3/howto/regex.html) — cómo retrocede el motor ante un cuantificador voraz; autoridad: Python Software Foundation.

---

[↑ Glosario](../../README.md) · [← Plazo de visibilidad](./plazo-de-visibilidad.md) · [Poda →](./poda.md)
