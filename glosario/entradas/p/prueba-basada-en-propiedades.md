# Prueba basada en propiedades

[↑ Glosario](../../README.md) · [← Prueba A/A](./prueba-a-a.md) · [Prueba basada en requisitos →](./prueba-basada-en-requisitos.md)

> **Tipo:** práctica o técnica · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Prueba que comprueba un invariante con muchas entradas generadas.

Definición de trabajo de [SE-P20-C015 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-pruebas-de-api/README.md).

## Por qué importa

La clase donde se define, [SE-P20-C015 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-pruebas-de-api/README.md), existe con este propósito: la clase existe para que dejes de medir una suite de pruebas por cuántas pruebas tiene o cuántas líneas ejecuta, y empieces a medirla por los defectos que detecta.

## Cómo funciona

[SE-P20-C015 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-pruebas-de-api/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P20-C015 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-pruebas-de-api/README.md):

La plataforma organiza sus pruebas de API en cuatro capas: ejemplos que documentan el uso, bordes escritos para cada regla de validación, propiedades que comprueban que ninguna entrada inválida devuelve 2xx y que toda válida se puede repetir con 409, y una comprobación del esquema de cada respuesta contra el contrato. Una vez por trimestre, y antes de un cambio grande, se introducen defectos en el manejador y se mira cuáles sobreviven. Cada prueba construye sus datos y se ejecuta en un orden aleatorio en la integración continua.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P20-C015 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-pruebas-de-api/README.md)) son:

- **La suite pasa y el defecto llega a producción** — causa: se mide cobertura, no detección. Corrección: introducir defectos y revisar los supervivientes.
- **Un límite se desplaza sin que falle nada** — causa: faltan pruebas de borde. Corrección: probar el valor límite y el siguiente.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P20-C015 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-pruebas-de-api/README.md)) son: Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron tres experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió ninguna suite ni ningún servicio reales, y los catorce defectos los escribió el autor. El bloque continúa con el taller: `SE-P20-C016` reúne estas ideas en una API defectuosa que hay que reparar, y `SE-P20-C017` las convierte en un servicio contractual operable.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C004](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c004-validacion-errores-y-contratos-consistentes/README.md), [SE-P20-C005](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c005-autenticacion-autorizacion-y-contexto/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Invariante](../i/invariante.md), [Aislamiento](../a/aislamiento.md), [Aislamiento de datos](../a/aislamiento-de-datos.md), [Defectos introducidos](../d/defectos-introducidos.md), [Mutante equivalente](../m/mutante-equivalente.md), [No determinismo](../n/no-determinismo.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C015 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-pruebas-de-api/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.

**También se usa en** (9 clases más lo mencionan; las que más):

[SE-P35-C005](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c005-pruebas-basadas-en-propiedades-y-modelos/README.md), [SE-P35-C006](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c006-mutacion-fuzzing-y-generacion-de-casos/README.md), [SE-P13-C010](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c010-especificaciones-ejecutables-y-pruebas-contractuales/README.md), [SE-P35-C004](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c004-end-to-end-aceptacion-y-recorridos-criticos/README.md), [SE-P07-C012](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c012-proyecto-biblioteca-comparada-con-casos-limite/README.md), [SE-P28-C003](../../../classes/part-28-estilos-arquitectonicos/se-p28-c003-pipes-and-filters-y-arquitecturas-de-flujo/README.md), [SE-P37-C004](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c004-aviacion-do-178c-do-254-y-arp4754/README.md), [SE-P46-C007](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c007-revision-refactorizacion-y-explicacion-asistidas/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Hypothesis: documentation](https://hypothesis.readthedocs.io/en/latest/) — pruebas basadas en propiedades en Python; autoridad: proyecto Hypothesis.
- [Schemathesis: documentation](https://schemathesis.readthedocs.io/en/stable/) — pruebas de una API generadas desde su esquema; autoridad: proyecto Schemathesis.
- [Pact: documentation](https://docs.pact.io/) — pruebas de contrato dirigidas por el consumidor; autoridad: proyecto Pact.
- [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) — proporción entre pruebas de distinto nivel y pruebas de contrato; autoridad: Martin Fowler (artículo técnico, no norma).
- [Eradicating Non-Determinism in Tests](https://martinfowler.com/articles/nonDeterminism.html) — causas de pruebas no deterministas; autoridad: Martin Fowler (artículo técnico, no norma).

---

[↑ Glosario](../../README.md) · [← Prueba A/A](./prueba-a-a.md) · [Prueba basada en requisitos →](./prueba-basada-en-requisitos.md)
