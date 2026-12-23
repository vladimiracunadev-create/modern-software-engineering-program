# Prueba de contrato

[↑ Glosario](../../README.md) · [← Prueba de componente](./prueba-de-componente.md) · [Prueba de contrato dirigida por el consumidor →](./prueba-de-contrato-dirigida-por-el-consumidor.md)

> **Tipo:** práctica o técnica · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 18](../../../classes/part-18-cli-tui-servicios-y-automatizacion/README.md)

## Definición

Una **prueba de contrato** es una prueba, o una batería de pruebas, escrita contra una interfaz o un puerto y ejecutada contra todas sus implementaciones, para comprobar que cumplen lo mismo. [SE-P26-C003](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c003-gof-estructurales-adapter-decorator-facade-proxy-y-composite/README.md) la define como la batería común que debe pasar toda implementación de una interfaz, [SE-P25-C002](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c002-solid-y-sus-limites/README.md) como la prueba que se ejecuta contra todas las implementaciones y [SE-P27-C004](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c004-capas-hexagonal-clean-y-ports-and-adapters/README.md) como la escrita contra un puerto y ejecutada contra todas sus implementaciones. [SE-P18-C012](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c012-proyecto-herramienta-operable-multiplataforma/README.md) la usa con otro matiz: ejecutar la herramienta como lo haría un consumidor y comprobar código de salida, flujos y efectos. El núcleo común es comprobar lo que un consumidor puede esperar.

## Por qué importa

Sin ella, cada implementación es una promesa privada. [SE-P26-C003](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c003-gof-estructurales-adapter-decorator-facade-proxy-y-composite/README.md) lo ilustra con el patrón adaptador: la prueba de contrato es la pieza que mantiene honesto al patrón, porque obliga a que cualquier adaptador nuevo pase la misma batería. También protege a los dobles de prueba: un doble que no se contrasta con la implementación real acaba diciendo algo falso.

## Cómo funciona

Se escribe una sola batería contra el contrato (la interfaz o el puerto) y se parametriza por implementación. En [SE-P26-C003](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c003-gof-estructurales-adapter-decorator-facade-proxy-y-composite/README.md), la aplicación *Avisos* integra dos proveedores: uno expone `enviar(to, body)` y devuelve un diccionario con `id` y `status`; el otro, `push(destinatario, texto, prioridad)` y devuelve una tupla `(id, código HTTP)`. Dos adaptadores presentan a ambos la interfaz única `send(to, body)` que devuelve `(id, aceptado)`, y la prueba de contrato comprueba que con una misma llamada ambos devuelven la misma forma. La causa de su utilidad es que el contrato queda ejecutable: un cambio en un proveedor rompe la prueba y no al usuario.

## Ejemplo

[SE-P26-C003](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c003-gof-estructurales-adapter-decorator-facade-proxy-y-composite/README.md): con una misma llamada, los adaptadores devuelven `('a1', True)` y `('b1', True)`: forma idéntica, valores propios de cada proveedor. Si un tercer adaptador devolviera otra forma, la batería común lo detectaría antes de integrarlo. En [SE-P25-C002](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c002-solid-y-sus-limites/README.md), una subclase pasa los ejemplos y falla con datos reales; la corrección es ejecutar una prueba de contrato con azar y bordes contra todas las subclases.

## Errores y confusiones comunes

- **Contrato no escrito como prueba, o probado solo con el camino feliz.** Una subclase pasa los ejemplos y falla con datos reales ([SE-P25-C002](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c002-solid-y-sus-limites/README.md)).
- **Cada adaptador con su propia prueba.** Es una promesa privada sin una batería común ([SE-P26-C003](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c003-gof-estructurales-adapter-decorator-facade-proxy-y-composite/README.md)).
- **Confundirla con una prueba del consumidor.** [SE-P18-C012](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c012-proyecto-herramienta-operable-multiplataforma/README.md) y [SE-P35-C003](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c003-integracion-componentes-y-contratos/README.md) usan el término del lado del consumidor; lo común es que el contrato sea verificable.

## Límites y cuándo no aplica

La prueba de contrato comprueba lo que el contrato dice: si el contrato omite un comportamiento, ninguna implementación será juzgada por él. Los ejemplos de las clases son sintéticos (dos proveedores de mensajería ficticios). Y como el término se usa en sentidos cercanos (entre implementaciones, entre consumidor y proveedor, de una herramienta), conviene confirmar cuál aplica en cada clase.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P18-C001](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c001-diseno-de-interfaces-de-linea-de-comandos/README.md), [SE-P18-C011](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c011-taller-endurecer-una-automatizacion-fragil/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Doble](../d/doble.md), [Efecto](../e/efecto.md), [Flujo](../f/flujo.md), [Herramientas](../h/herramientas.md), [Aislamiento](../a/aislamiento.md), [Aislamiento de datos](../a/aislamiento-de-datos.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P18-C012 — Proyecto: herramienta operable multiplataforma](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c012-proyecto-herramienta-operable-multiplataforma/README.md) — [Parte 18](../../../classes/part-18-cli-tui-servicios-y-automatizacion/README.md), CLI, TUI, servicios y automatización.
- [SE-P20-C015 — Pruebas de API](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-pruebas-de-api/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.
- [SE-P25-C002 — SOLID y sus límites](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c002-solid-y-sus-limites/README.md) — [Parte 25](../../../classes/part-25-diseno-patrones-y-refactorizacion/README.md), Diseño, patrones y refactorización.
- [SE-P26-C003 — GoF estructurales: Adapter, Decorator, Facade, Proxy y Composite](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c003-gof-estructurales-adapter-decorator-facade-proxy-y-composite/README.md) — [Parte 26](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/README.md), Patrones de diseño, empresariales y de resiliencia.
- [SE-P27-C004 — Capas, hexagonal, clean y ports and adapters](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c004-capas-hexagonal-clean-y-ports-and-adapters/README.md) — [Parte 27](../../../classes/part-27-arquitectura-de-software-y-dominio/README.md), Arquitectura de software y dominio.
- [SE-P35-C007 — Dobles, virtualización y entornos de prueba](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c007-dobles-virtualizacion-y-entornos-de-prueba/README.md) — [Parte 35](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/README.md), Estrategia y técnicas de prueba.

**También se usa en** (35 clases más lo mencionan; las que más):

[SE-P09-C012](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c012-proyecto-sdk-y-cli-con-compatibilidad-verificada/README.md), [SE-P45-C007](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c007-diseno-por-contrato-y-pruebas-de-contrato-como-oraculo/README.md), [SE-P09-C002](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c002-semver-compatibilidad-y-contratos-publicos/README.md), [SE-P39-C006](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c006-versionado-compatibilidad-y-changelog/README.md), [SE-P25-C012](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c012-proyecto-evolucion-compatible-de-un-componente/README.md), [SE-P26-C006](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c006-repository-unit-of-work-y-active-record/README.md), [SE-P28-C002](../../../classes/part-28-estilos-arquitectonicos/se-p28-c002-microkernel-y-arquitecturas-de-plugins/README.md), [SE-P28-C004](../../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md).

**Aparece en los casos de estudio:** [CrowdStrike](../../../casos/fallo/crowdstrike.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «Pruebas de contrato».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Pact: documentation](https://docs.pact.io/) — pruebas de contrato dirigidas por el consumidor; autoridad: proyecto Pact.
- [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) — proporción entre pruebas de distinto nivel y pruebas de contrato; autoridad: Martin Fowler (artículo técnico, no norma).
- [Hypothesis: documentation](https://hypothesis.readthedocs.io/en/latest/) — pruebas basadas en propiedades en Python; autoridad: proyecto Hypothesis.
- [Schemathesis: documentation](https://schemathesis.readthedocs.io/en/stable/) — pruebas de una API generadas desde su esquema; autoridad: proyecto Schemathesis.
- [Eradicating Non-Determinism in Tests](https://martinfowler.com/articles/nonDeterminism.html) — causas de pruebas no deterministas; autoridad: Martin Fowler (artículo técnico, no norma).

---

[↑ Glosario](../../README.md) · [← Prueba de componente](./prueba-de-componente.md) · [Prueba de contrato dirigida por el consumidor →](./prueba-de-contrato-dirigida-por-el-consumidor.md)
