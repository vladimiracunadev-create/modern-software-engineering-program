# Punto de código

[↑ Glosario](../../README.md) · [← Punto de captura](./punto-de-captura.md) · [Punto de compromiso →](./punto-de-compromiso.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md)

## Definición

Valor del espacio Unicode.

Definición de trabajo de [SE-P01-C003 — Texto, Unicode, codificaciones y mojibake](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md): Número que identifica un carácter en Unicode; una letra visible puede ser varios.

## Por qué importa

En [SE-P01-C003 — Texto, Unicode, codificaciones y mojibake](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md), el tema «Modelo Unicode» importa porque asigna puntos de código a caracteres abstractos

## Cómo funciona

Según [SE-P01-C003 — Texto, Unicode, codificaciones y mojibake](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md):

Un carácter abstracto pertenece al repertorio Unicode. Un **punto de código** es su número. Una **unidad de código** es una unidad de una forma como UTF-16. Un **grafema** es una unidad que una persona percibe como carácter y puede reunir varios puntos. Por eso `len()` depende del modelo del lenguaje y no siempre cuenta símbolos percibidos.

Según [SE-P01-C003 — Texto, Unicode, codificaciones y mojibake](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md):

Porque cuentan unidades distintas. Python cuenta puntos de código y el emoji es uno; las cadenas de JavaScript se indexan por unidades UTF-16, y el emoji ocupa dos. Cuando una frontera entre sistemas usa índices o longitudes, hay que fijar qué se cuenta (puntos, unidades o bytes) o los cortes caerán en mitad de un carácter.

## Ejemplo

Ejemplo de [SE-P01-C003 — Texto, Unicode, codificaciones y mojibake](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md) (sección «Ejemplo mínimo»):

`'í'.encode('utf-8').hex()` devuelve `c3ad`. Decodificar esos bytes como latin-1 crea dos puntos de código; volver a codificar no recupera significado sin conocer el error.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P01-C003 — Texto, Unicode, codificaciones y mojibake](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md)) son:

- **`len()` se interpreta como caracteres visibles** — causa: puntos y grafemas confundidos. Corrección: declara la unidad que cuentas.
- **texto “arreglado” con reemplazos** — causa: se atacó apariencia. Corrección: reconstruye codificación y conserva original.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- UTF-8 reparte el número de un punto de código en uno a cuatro bytes con un esquema que permite reconocer, mirando solo los primeros bits, qué papel cumple cada byte: ([SE-P01-C003](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md))
- Python compara cadenas punto de código a punto de código, de modo que las dos escrituras no son iguales con `==` aunque se vean igual. ([SE-P05-C013](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P01-C002](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c002-bits-bytes-bases-numericas-y-representacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Valor](../v/valor.md), [Codificación](../c/codificacion.md), [Desfase](../d/desfase.md), [Fold](../f/fold.md), [Grafema](../g/grafema.md), [Hora local ambigua o inexistente](../h/hora-local-ambigua-o-inexistente.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P01-C003 — Texto, Unicode, codificaciones y mojibake](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.
- [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.

**También se usa en** (7 clases más lo mencionan; las que más):

[SE-P14-C009](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c009-internacionalizacion-localizacion-y-formatos-culturales/README.md), [SE-P19-C005](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c005-formularios-validacion-y-experiencia-de-error/README.md), [SE-P01-C011](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c011-taller-observar-un-programa-desde-el-codigo-hasta-la-maquina/README.md), [SE-P43-C006](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c006-migraciones-de-runtime-lenguaje-y-framework/README.md), [SE-P05-C006](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md), [SE-P07-C006](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c006-busqueda-ordenamiento-y-seleccion/README.md), [SE-P18-C005](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c005-tui-terminales-y-accesibilidad/README.md).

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

[↑ Glosario](../../README.md) · [← Punto de captura](./punto-de-captura.md) · [Punto de compromiso →](./punto-de-compromiso.md)
