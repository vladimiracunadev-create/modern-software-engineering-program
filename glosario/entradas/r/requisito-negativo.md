# Requisito negativo

[↑ Glosario](../../README.md) · [← Requisito funcional](./requisito-funcional.md) · [Requisitos de datos →](./requisitos-de-datos.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** F — Calidad, seguridad y entrega · **Primera aparición:** [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md)

## Definición

Requisito que declara lo que el sistema debe rechazar o impedir, comprobable con una prueba que falle si la defensa se rompe.

Definición de trabajo de [SE-P38-C008 — Secure SDLC, abuso y pruebas negativas](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/README.md).

## Por qué importa

La clase donde se define, [SE-P38-C008 — Secure SDLC, abuso y pruebas negativas](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/README.md), existe con este propósito: la clase existe para que puedas integrar la seguridad en el trabajo diario de un equipo sin convertirla en un trámite al final: escribir lo que un abusador intentaría hacer con cada historia de usuario, convertir esos intentos en pruebas que fallen cuando la defensa falla, y saber qué ve y qué no ve cada herramienta automática.

## Cómo funciona

Según [SE-P38-C008 — Secure SDLC, abuso y pruebas negativas](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/README.md):

Una historia de usuario describe el uso previsto («como estudiante, subo una entrega con un adjunto para el curso»). Un **caso de abuso** describe qué haría alguien que quiere dañar el sistema con esa misma funcionalidad. Para la subida de la plataforma: un archivo de tamaño cero o de 20 MB, un nombre con separadores de ruta o NUL, una extensión doble, un tipo MIME que no coincide con la extensión, un identificador de curso ajeno, un adjunto con contenido activo (HTML, script), la misma entrega repetida diez mil veces, un nombre de 10 000 caracteres, una subida concurrente que supera la cuota, una subida después del plazo. Cada abuso se convierte en un **requisito negativo** («el sistema rechaza…») y en una prueba que falla si la defensa se rompe.

Según [SE-P38-C008 — Secure SDLC, abuso y pruebas negativas](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/README.md):

El equipo toma la historia «subir una entrega con un adjunto», escribe doce casos de abuso con otra persona que no la implementó y los convierte en requisitos negativos con pruebas parametrizadas. Mide la suite con una lista de mutantes del validador y exige que la integración continua falle si el número de mutantes vivos sube. Añade las reglas de `ast` que impiden volver a los patrones que ya causaron incidentes (`shell=True`, `yaml.load`, `eval`) con una guía de supresión que exige una razón escrita; mantiene la revisión de cambios con una pregunta de abuso por cambio, no con una casilla. Prueba cada expresión regular que reciba entrada de usuario con una cadena que casi coincide y fija un límite de longitud y de tiempo.

## Ejemplo

Ejemplo de [SE-P38-C008 — Secure SDLC, abuso y pruebas negativas](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/README.md) (sección «Ejemplo profesional»):

El equipo toma la historia «subir una entrega con un adjunto», escribe doce casos de abuso con otra persona que no la implementó y los convierte en requisitos negativos con pruebas parametrizadas. Mide la suite con una lista de mutantes del validador y exige que la integración continua falle si el número de mutantes vivos sube. Añade las reglas de `ast` que impiden volver a los patrones que ya causaron incidentes (`shell=True`, `yaml.load`, `eval`) con una guía de supresión que exige una razón escrita; mantiene la revisión de cambios con una pregunta de abuso por cambio, no con una casilla.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P38-C008 — Secure SDLC, abuso y pruebas negativas](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/README.md)) son:

- **La suite pasa con un validador roto** — causa: solo ejemplos válidos. Corrección: negativos, bordes y mutantes.
- **El analizador estático está limpio y hay un defecto** — causa: el defecto no tiene forma local reconocible. Corrección: pruebas negativas y revisión de diseño.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P38-C008 — Secure SDLC, abuso y pruebas negativas](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron tres experimentos en Windows y Ubuntu (WSL2): validador y reglas con cifras idénticas; la medición de la expresión regular es una lectura de reloj de cada equipo. No se usó ninguna herramienta de análisis comercial ni se evaluó el proceso de un equipo; el validador, los mutantes, los fragmentos y las reglas son construcciones del autor y los porcentajes marcan una frontera, no una tasa.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P38-C007](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c007-privacidad-por-diseno-y-minimizacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Requisito](./requisito.md), [Análisis estático](../a/analisis-estatico.md), [Caso de abuso](../c/caso-de-abuso.md), [Fuzzing](../f/fuzzing.md), [Mutante equivalente](../m/mutante-equivalente.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P38-C008 — Secure SDLC, abuso y pruebas negativas](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c008-secure-sdlc-abuso-y-pruebas-negativas/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [NIST SP 800-218 (SSDF)](https://csrc.nist.gov/pubs/sp/800/218/final) — prácticas de desarrollo seguro; autoridad: NIST.
- [OWASP SAMM](https://owaspsamm.org/) — modelo de madurez del software seguro; autoridad: OWASP.
- [OWASP Abuse Case Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Abuse_Case_Cheat_Sheet.html) — casos de abuso; autoridad: OWASP.
- [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/) — procedimientos de prueba; autoridad: OWASP.
- [Jia y Harman, 2011](https://doi.org/10.1109/TSE.2010.62) — pruebas de mutación; autoridad: IEEE Transactions on Software Engineering.

---

[↑ Glosario](../../README.md) · [← Requisito funcional](./requisito-funcional.md) · [Requisitos de datos →](./requisitos-de-datos.md)
