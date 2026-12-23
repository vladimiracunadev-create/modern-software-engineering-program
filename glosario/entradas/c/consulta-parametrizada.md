# Consulta parametrizada

[↑ Glosario](../../README.md) · [← Consulta de contenedor](./consulta-de-contenedor.md) · [Consulta recursiva →](./consulta-recursiva.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Consulta cuya estructura se envía separada de los valores, de modo que un valor no puede cambiar la estructura.

Definición de trabajo de [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P20-C016 — Taller: reparar una API insegura e inconsistente](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-taller-reparar-una-api-insegura-e-inconsistente/README.md): Consulta en la que los datos se pasan separados de la instrucción SQL.
- En [SE-P38-C004 — Validación, codificación y clases de inyección](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c004-validacion-codificacion-y-clases-de-inyeccion/README.md): Sentencia SQL enviada al motor separada de los valores, de modo que los valores no pueden alterar su estructura.

## Por qué importa

La clase donde se define, [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md), existe con este propósito: la clase existe para que dejes de usar la lista OWASP Top 10 como un cartel de diez nombres y la uses como un instrumento: para cada categoría debes poder escribir los casos de abuso concretos, ejecutarlos contra la versión vulnerable y contra la corregida, y contar cuántos acepta cada una.

## Cómo funciona

Según [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md):

**Cómo leer la figura.** Las barras coral son la construcción vulnerable de cada situación y las verdes la defensa que corresponde. Obsérvese que la consulta «parametrizada» de la derecha acepta las 4 entradas: es parametrizada en los valores y vulnerable en la ordenación, y por eso un informe que diga «usamos consultas parametrizadas» sin más es incompleto. **Dónde deja de valer:** las cadenas son de manual y el motor es SQLite en memoria; el recuento no dice nada sobre otro motor, otro dialecto ni un marco de trabajo concreto.

Según [SE-P20-C016 — Taller: reparar una API insegura e inconsistente](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-taller-reparar-una-api-insegura-e-inconsistente/README.md):

Con SQL concatenado, **3 de 12** cargas devuelven filas de otro usuario y **2** provocan un error del motor; con consulta parametrizada, **0** y **0**. Los parámetros no sustituyen la autorización, y no protegen los nombres de columna u orden que vengan del cliente: esos se validan contra una lista cerrada.

## Ejemplo

Ejemplo de [SE-P38-C004 — Validación, codificación y clases de inyección](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c004-validacion-codificacion-y-clases-de-inyeccion/README.md) (sección «Preguntas frecuentes»):

Previenen la forma más común si se usan como están pensados (consultas parametrizadas, autoescape de plantillas). Fallan cuando se desactiva el autoescape, se arma una consulta a mano para un caso especial o se pasa un nombre de columna del cliente. Los frameworks reducen la superficie; no la eliminan.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **«Usamos consultas parametrizadas» y la ordenación se inyecta** — causa: el identificador no es un valor. Corrección: lista de columnas permitidas. ([SE-P38-C011](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Obsérvese que la consulta «parametrizada» de la derecha acepta las 4 entradas: es parametrizada en los valores y vulnerable en la ordenación, y por eso un informe que diga «usamos consultas parametrizadas» sin más es incompleto. ([SE-P38-C011](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C001](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c001-responsabilidades-y-fronteras-del-backend/README.md), [SE-P20-C010](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c010-health-readiness-y-shutdown-ordenado/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Estructura](../e/estructura.md), [Instrucción](../i/instruccion.md), [Motor](../m/motor.md), [Valor](../v/valor.md), [Asignación masiva](../a/asignacion-masiva.md), [Camino feliz](./camino-feliz.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C016 — Taller: reparar una API insegura e inconsistente](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-taller-reparar-una-api-insegura-e-inconsistente/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.
- [SE-P38-C004 — Validación, codificación y clases de inyección](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c004-validacion-codificacion-y-clases-de-inyeccion/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.
- [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.

**También se usa en** (2 clases más lo mencionan; las que más):

[SE-P20-C003](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c003-rpc-graphql-y-seleccion-de-interfaz/README.md), [SE-P27-C004](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c004-capas-hexagonal-clean-y-ports-and-adapters/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [A03:2021 Injection](https://owasp.org/Top10/A03_2021-Injection/) — inyección y consultas parametrizadas; autoridad: OWASP.
- [SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) — consultas parametrizadas y validación de identificadores; autoridad: OWASP (hoja de referencia, no norma).
- [OWASP: Injection Flaws](https://owasp.org/www-community/Injection_Flaws) — inyección y consultas parametrizadas; autoridad: OWASP.
- [Python: sqlite3](https://docs.python.org/3/library/sqlite3.html) — consultas parametrizadas; autoridad: Python Software Foundation.
- [OWASP Top 10:2021](https://owasp.org/Top10/) — lista de diez categorías de riesgo de aplicaciones web y su metodología; autoridad: OWASP.

---

[↑ Glosario](../../README.md) · [← Consulta de contenedor](./consulta-de-contenedor.md) · [Consulta recursiva →](./consulta-recursiva.md)
