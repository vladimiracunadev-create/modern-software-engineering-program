# Normalización

[↑ Glosario](../../README.md) · [← Nonce](./nonce.md) · [Normalización por sintaxis →](./normalizacion-por-sintaxis.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md)

## Definición

**Normalización** es la transformación de datos hacia una forma canónica ([SE-P05-C006](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md)). El programa la usa con dos sentidos distintos:

- **Normalización de texto Unicode** ([SE-P01-C003](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md)): conversión a una forma definida (NFC, NFD…) para que cadenas que se ven iguales comparen iguales.
- **Normalización de datos relacionales** ([SE-P13-C004](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c004-modelos-estructurales-conductuales-y-de-informacion/README.md)): organización de los datos de modo que cada hecho se guarde en un único lugar.

Ambos persiguen una sola representación por cosa, pero operan en dominios distintos.

## Por qué importa

Sin normalizar, dos representaciones del mismo valor se tratan como distintas: búsquedas que fallan, duplicados, actualizaciones inconsistentes. [SE-P01-C003](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md) lo muestra con texto; [SE-P13-C004](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c004-modelos-estructurales-conductuales-y-de-informacion/README.md) con tablas, donde repetir un hecho en varios lugares permite que se contradigan.

## Cómo funciona

**Texto** ([SE-P01-C003](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md)): `"José"` compuesto y `"José"` (la `e` más un acento combinante) son canónicamente equivalentes; tras NFC comparan iguales. Pero la normalización resuelve solo una parte: `ß` en mayúsculas es `SS`, con lo que `len` cambia; para comparar sin distinguir mayúsculas conviene `casefold()` y no `lower()`; algunos pliegues dependen del idioma (la «i» turca), y ninguna función universal los resuelve sin contexto.

**Datos** ([SE-P13-C004](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c004-modelos-estructurales-conductuales-y-de-informacion/README.md)): se reorganizan las tablas para que cada hecho viva en un lugar: un dato de curso se guarda una vez y las entregas lo referencian, en lugar de repetirlo en cada fila.

## Ejemplo

```python
import unicodedata
a, b = "José", "José"
a == b                                     # False
unicodedata.normalize("NFC", a) == unicodedata.normalize("NFC", b)   # True
```

[SE-P01-C003](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md) corre ese fallo controlado: como claves de un diccionario, las dos cadenas se tratan como distintas y una búsqueda falla. Corrección: normalizar con NFC al entrar, comparar con la misma forma y documentar qué campos se normalizan.

## Errores y confusiones comunes

- **Normalización universal.** Causa: no considerar el dominio; corrección: elegir forma y campos con criterio explícito ([SE-P01-C003](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md)).
- **Creer que NFC unifica caracteres parecidos.** No unifica la `a` latina (U+0061) con la `а` cirílica (U+0430): eso exige una política de repertorio permitido, no de normalización ([SE-P01-C003](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md)).
- **Confundir los dos sentidos.** Normalizar texto no es normalizar tablas.

## Límites y cuándo no aplica

La normalización de texto no impide la suplantación visual (un nombre de usuario o un dominio puede suplantar a otro sin que una persona lo note). Normalizar tablas al máximo puede costar rendimiento en consultas que unen muchas tablas; a veces se desnormaliza con criterio. Y normalizar es una decisión por campo: aplicarla a contraseñas, identificadores o datos que deben conservarse tal cual puede ser incorrecto.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P01-C002](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c002-bits-bytes-bases-numericas-y-representacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Hecho](../h/hecho.md), [Organización](../o/organizacion.md), [Codificación](../c/codificacion.md), [Comprensión](../c/comprension.md), [Conjunto](../c/conjunto.md), [Contrato](../c/contrato.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P01-C003 — Texto, Unicode, codificaciones y mojibake](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c003-texto-unicode-codificaciones-y-mojibake/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.
- [SE-P05-C006 — Colecciones y transformación de datos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P13-C004 — Modelos estructurales, conductuales y de información](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c004-modelos-estructurales-conductuales-y-de-informacion/README.md) — [Parte 13](../../../classes/part-13-especificaciones-contratos-y-modelos/README.md), Especificaciones, contratos y modelos.

**También se usa en** (46 clases más lo mencionan; las que más):

[SE-P29-C013](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md), [SE-P14-C009](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c009-internacionalizacion-localizacion-y-formatos-culturales/README.md), [SE-P19-C006](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c006-navegacion-routing-y-urls-durables/README.md), [SE-P12-C009](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c009-gestion-de-cambios-y-lineas-base/README.md), [SE-P19-C005](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c005-formularios-validacion-y-experiencia-de-error/README.md), [SE-P36-C009](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c009-compatibilidad-portabilidad-e-interoperabilidad/README.md), [SE-P02-C002](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c002-sistemas-de-archivos-rutas-enlaces-y-metadatos/README.md), [SE-P18-C005](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c005-tui-terminales-y-accesibilidad/README.md).

**Aparece en los casos de estudio:** [Therac-25](../../../casos/fallo/therac-25.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Codd, «A relational model of data for large shared data banks» (CACM, 1970)](https://doi.org/10.1145/362384.362685) — modelo relacional y fundamento de la normalización; autoridad: Communications of the ACM.
- [Unicode Standard Annex 15: Unicode Normalization Forms](https://www.unicode.org/reports/tr15/) — formas NFC y NFD y equivalencia canónica; autoridad: Consorcio Unicode.
- [Python: unicodedata](https://docs.python.org/3/library/unicodedata.html) — `normalize` y propiedades de caracteres; autoridad: Python Software Foundation.
- [Python: tipos integrados (str.casefold)](https://docs.python.org/3/library/stdtypes.html) — conversión para comparar sin distinguir mayúsculas; autoridad: Python Software Foundation.
- [Python: módulo re](https://docs.python.org/3/library/re.html) — sintaxis, `\w` y `fullmatch`; autoridad: Python Software Foundation.

---

[↑ Glosario](../../README.md) · [← Nonce](./nonce.md) · [Normalización por sintaxis →](./normalizacion-por-sintaxis.md)
