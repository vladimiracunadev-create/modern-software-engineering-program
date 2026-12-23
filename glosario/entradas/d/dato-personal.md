# Dato personal

[↑ Glosario](../../README.md) · [← Datagrama](./datagrama.md) · [Dato tardío →](./dato-tardio.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

Información sobre una persona identificada o que puede identificarse.

Definición de trabajo de [SE-P29-C010 — Privacidad, retención y ciclo de vida del dato](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P30-C009 — Gobierno, privacidad y retención de datos](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c009-gobierno-privacidad-y-retencion-de-datos/README.md): Información sobre una persona identificada o identificable.

## Por qué importa

La clase donde se define, [SE-P29-C010 — Privacidad, retención y ciclo de vida del dato](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md), existe con este propósito: la clase existe para que diseñes el ciclo de vida de los datos personales de la plataforma (qué se recoge, cuánto se conserva, cómo se borra y cómo se reduce el riesgo de lo que queda), y para que verifiques con una medida si un dato «borrado» o «anonimizado» realmente dejó de ser recuperable o identificable.

## Cómo funciona

Según [SE-P29-C010 — Privacidad, retención y ciclo de vida del dato](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md):

El equipo de la plataforma mantiene un inventario con cada dato personal, su finalidad, su plazo y las copias donde vive: el correo (acceso, mientras la cuenta esté activa y 12 meses después), las entregas (finalidad académica, 5 años por la normativa de la institución), los eventos de acceso (seguridad, 12 meses) y las exportaciones (solo bajo petición y 30 días). Un trabajo mensual purga lo vencido y publica cuántas filas borró y cuántas quedan fuera de plazo; si el número no es cero, avisa.

Según [SE-P29-C010 — Privacidad, retención y ciclo de vida del dato](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md):

No: sin clave, se invierte con una lista de candidatos y sigue siendo un identificador estable que permite enlazar registros. Con una clave guardada aparte reduce el riesgo, pero sigue siendo un seudónimo, es decir, un dato personal.

## Ejemplo

Ejemplo de [SE-P29-C010 — Privacidad, retención y ciclo de vida del dato](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md) (sección «Ejemplo profesional»):

El equipo de la plataforma mantiene un inventario con cada dato personal, su finalidad, su plazo y las copias donde vive: el correo (acceso, mientras la cuenta esté activa y 12 meses después), las entregas (finalidad académica, 5 años por la normativa de la institución), los eventos de acceso (seguridad, 12 meses) y las exportaciones (solo bajo petición y 30 días). Un trabajo mensual purga lo vencido y publica cuántas filas borró y cuántas quedan fuera de plazo; si el número no es cero, avisa.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P29-C010 — Privacidad, retención y ciclo de vida del dato](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md)) son:

- **El dato borrado aparece en el archivo o en un respaldo** — causa: borrado lógico y copias no tratadas. Corrección: `secure_delete`, `VACUUM` si procede y plazo de expiración de las copias.
- **La tabla de eventos crece sin parar** — causa: retención sin purga programada. Corrección: trabajo de purga con medida de lo vencido.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P29-C010 — Privacidad, retención y ciclo de vida del dato](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia más amplia ni con definiciones legales en sinónimos y deben contrastarse con la normativa y con la documentación primaria enlazada al final. Se ejecutaron tres experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con resultados idénticos. El análisis de retención es aritmético y su plazo es un supuesto; el de unicidad usa atributos uniformes e independientes; el del borrado es de SQLite y de una cadena fija; y el del diccionario usa correos predecibles.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C009](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c009-backups-restauracion-y-pruebas-de-recuperacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Sobre](../s/sobre.md), [Cuasi-identificador](../c/cuasi-identificador.md), [HMAC](../h/hmac.md), [K-anonimato](../k/k-anonimato.md), [Minimización](../m/minimizacion.md), [Retención](../r/retencion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C010 — Privacidad, retención y ciclo de vida del dato](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.
- [SE-P30-C009 — Gobierno, privacidad y retención de datos](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c009-gobierno-privacidad-y-retencion-de-datos/README.md) — [Parte 30](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/README.md), Ingeniería de datos y plataformas de datos.

**También se usa en** (25 clases más lo mencionan; las que más):

[SE-P41-C001](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c001-senales-eventos-y-observabilidad-util/README.md), [SE-P10-C009](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c009-etica-del-descubrimiento-y-proteccion-de-participantes/README.md), [SE-P24-C007](../../../classes/part-24-software-especializado-y-dominios/se-p24-c007-salud-datos-sensibles-y-sistemas-regulados/README.md), [SE-P24-C009](../../../classes/part-24-software-especializado-y-dominios/se-p24-c009-sistemas-geoespaciales-y-temporales/README.md), [SE-P30-C012](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c012-proyecto-plataforma-de-datos-minima-gobernada/README.md), [SE-P11-C005](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c005-telemetria-de-producto-y-consentimiento/README.md), [SE-P21-C001](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c001-modelos-de-aplicacion-movil-y-de-escritorio/README.md), [SE-P21-C004](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c004-almacenamiento-local-y-sincronizacion/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Reglamento (UE) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj) — principios de minimización, limitación del plazo y supresión; autoridad: texto oficial de la Unión Europea.
- [NIST SP 800-88 Rev. 1](https://csrc.nist.gov/pubs/sp/800/88/r1/final) — saneamiento de medios; autoridad: NIST.
- [SQLite: PRAGMA](https://www.sqlite.org/pragma.html) — `secure_delete`; autoridad: documentación oficial de SQLite.
- [SQLite: VACUUM](https://www.sqlite.org/lang_vacuum.html) — reconstrucción del archivo; autoridad: documentación oficial de SQLite.
- [Sweeney, «k-anonymity»](https://doi.org/10.1142/S0218488502001648) — k-anonimato; autoridad: artículo original (2002).

---

[↑ Glosario](../../README.md) · [← Datagrama](./datagrama.md) · [Dato tardío →](./dato-tardio.md)
