# Desfase

[↑ Glosario](../../README.md) · [← Desempate](./desempate.md) · [Desfase de reloj →](./desfase-de-reloj.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Diferencia respecto de UTC que acompaña a un instante.

Definición de trabajo de [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md).

## Por qué importa

En [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md), el tema «Instantes e intercambio» importa porque un instante se guarda con desfase explícito para no adivinar.

## Cómo funciona

Según [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md):

Un `datetime` **ingenuo** (sin `tzinfo`) es una fecha y hora de reloj sin zona: puede significar cualquier instante. Uno **consciente** lleva una zona o desfase y designa un instante concreto. Python se niega a ordenar uno frente al otro (`datetime(2026, 1, 1) < datetime(2026, 1, 1, tzinfo=timezone.utc)` lanza `TypeError`; el experimento lo confirmó), lo cual protege de un error silencioso, pero no protege de usar ingenuas en todas partes. La regla de ingeniería es **guardar y comparar instantes** (UTC o desfase explícito, como en el perfil RFC 3339: `2026-03-28T12:00:00+01:00`) y **convertir a hora local solo para mostrar**.

Según [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md):

La CLI diagnóstica incorpora una función `normalizar_objetivo(texto)` en la frontera: `unicodedata.normalize("NFC", texto).strip().casefold()`, con un límite de 128 caracteres comprobado antes de aplicar el patrón de validación (`fullmatch` con una clase de caracteres y un solo cuantificador). El catálogo guarda la forma normalizada y la forma original para mostrarla. Para el inicio de una ventana de mantenimiento, el archivo de plan exige un instante con desfase (`2026-03-29T01:30:00+00:00`), se rechaza cualquier fecha ingenua con un mensaje que indica la regla, y las recurrentes se guardan como una regla con zona y política para inexistentes (adelantar a la primera hora válida) y ambiguas (ejecutar solo la primera). Una prueba recorre las dos madrugadas del experimento para comprobar que la ventana se ejecuta una vez por noche.

## Ejemplo

Ejemplo de [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md) (sección «Ejemplo profesional»):

La CLI diagnóstica incorpora una función `normalizar_objetivo(texto)` en la frontera: `unicodedata.normalize("NFC", texto).strip().casefold()`, con un límite de 128 caracteres comprobado antes de aplicar el patrón de validación (`fullmatch` con una clase de caracteres y un solo cuantificador). El catálogo guarda la forma normalizada y la forma original para mostrarla. Para el inicio de una ventana de mantenimiento, el archivo de plan exige un instante con desfase (`2026-03-29T01:30:00+00:00`), se rechaza cualquier fecha ingenua con un mensaje que indica la regla, y las recurrentes se guardan como una regla con zona y política para inexistentes (adelantar a la primera hora válida) y ambiguas (ejecutar solo la primera).

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md)) son:

- **Un texto no se encuentra aunque se ve igual** — causa: formas Unicode distintas. Corrección: normalizar a NFC en la frontera.
- **Un servicio se paraliza con una línea** — causa: patrón con cuantificadores anidados. Corrección: quitar el anidamiento, limitar longitud, `fullmatch`.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Uno **consciente** lleva una zona o desfase y designa un instante concreto. ([SE-P05-C013](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P05-C007](../../../classes/part-05-fundamentos-de-programacion/se-p05-c007-entrada-salida-y-serializacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Instante](../i/instante.md), [Fold](../f/fold.md), [Hora local ambigua o inexistente](../h/hora-local-ambigua-o-inexistente.md), [Marca combinante](../m/marca-combinante.md), [NFC y NFD](../n/nfc-y-nfd.md), [Normalización](../n/normalizacion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias](../../../classes/part-05-fundamentos-de-programacion/se-p05-c013-texto-expresiones-regulares-fechas-y-zonas-horarias/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.

**También se usa en** (23 clases más lo mencionan; las que más):

[SE-P32-C004](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c004-tiempo-relojes-y-orden-parcial/README.md), [SE-P42-C004](../../../classes/part-42-ingenieria-del-caos/se-p42-c004-fallos-de-recursos-e-infraestructura-cpu-memoria-disco-y-nodos/README.md), [SE-P38-C014](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c014-respuesta-a-incidentes-de-seguridad-y-analisis-forense/README.md), [SE-P22-C008](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c008-identidad-de-dispositivo-y-gestion-de-claves/README.md), [SE-P29-C014](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c014-recuperacion-a-un-punto-en-el-tiempo/README.md), [SE-P21-C008](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c008-offline-first-y-resolucion-de-conflictos/README.md), [SE-P02-C009](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c009-logs-del-sistema-y-diagnostico-de-fallos/README.md), [SE-P16-C008](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c008-contribucion-gobernanza-y-comunidades-abiertas/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «offset».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [RFC 3339: Date and Time on the Internet: Timestamps](https://www.rfc-editor.org/rfc/rfc3339) — formato de instantes con desfase explícito; autoridad: IETF.
- [Unicode Standard Annex 15: Unicode Normalization Forms](https://www.unicode.org/reports/tr15/) — formas NFC y NFD y equivalencia canónica; autoridad: Consorcio Unicode.
- [Python: unicodedata](https://docs.python.org/3/library/unicodedata.html) — `normalize` y propiedades de caracteres; autoridad: Python Software Foundation.
- [Python: tipos integrados (str.casefold)](https://docs.python.org/3/library/stdtypes.html) — conversión para comparar sin distinguir mayúsculas; autoridad: Python Software Foundation.
- [Python: módulo re](https://docs.python.org/3/library/re.html) — sintaxis, `\w` y `fullmatch`; autoridad: Python Software Foundation.

---

[↑ Glosario](../../README.md) · [← Desempate](./desempate.md) · [Desfase de reloj →](./desfase-de-reloj.md)
