# Prueba de integración

[↑ Glosario](../../README.md) · [← Prueba de frontera](./prueba-de-frontera.md) · [Prueba de pares →](./prueba-de-pares.md)

> **Tipo:** práctica o técnica · **Nivel:** apoyo · **Profundidad:** desarrollada · **Familia:** F — Calidad, seguridad y entrega · **Primera aparición:** [Parte 35](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/README.md)

## Definición

Una **prueba de integración** ejecuta dos o más piezas reales juntas y comprueba el acuerdo entre ellas ([SE-P35-C003](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c003-integracion-componentes-y-contratos/README.md)).

## Por qué importa

Los componentes se comunican por interfaces (una respuesta JSON, una tabla compartida, una cola) y cada uno asume algo sobre la otra parte: nombres, tipos, valores posibles, orden, cuántos elementos por página. Un defecto de integración es una asunción que ya no se cumple. Ninguna prueba de una sola parte lo ve, porque cada una se comprueba contra su propia versión de la asunción.

## Cómo funciona

La prueba ejecuta las piezas reales y verifica que la asunción de una coincide con el comportamiento de la otra. Se complementa con **contratos por consumidor**: el proveedor ejecuta en su integración continua un archivo por consumidor que lista los campos, tipos y valores que ese consumidor usa, y falla con el nombre del consumidor afectado.

## Ejemplo

[SE-P35-C003](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c003-integracion-componentes-y-contratos/README.md): el servicio de notas guarda una carpeta `contratos/` con `panel.json`, `exportador.json` y `avisos.json`; su integración continua ejecuta los tres en cada propuesta de cambio. Los consumidores abren un contrato cuando empiezan a usar un campo y retiran cláusulas que dejaron de usar. Las pruebas de integración del panel lo ejecutan contra la respuesta real del servicio con una base sembrada.

## Errores y confusiones comunes

- **El consumidor falla en producción y sus pruebas pasan.** El doble refleja una versión antigua del proveedor; verificarlo con el mismo contrato.
- **El proveedor recibe alarmas por cambios que nadie usa.** Comparación de esquema completo; contratos por consumidor.

## Límites y cuándo no aplica

Las pruebas de integración siguen siendo necesarias para lo que el contrato no dice: transacciones, ordenamiento, efectos. Son más lentas y frágiles que las unitarias; se reserva su uso para las interfaces.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P13-C008](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c008-compatibilidad-versionado-y-evolucion-de-contratos/README.md), [SE-P20-C004](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c004-validacion-errores-y-contratos-consistentes/README.md), [SE-P35-C002](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c002-pruebas-unitarias-y-diseno-testable/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Cambio compatible](../c/cambio-compatible.md), [Contrato](../c/contrato.md), [Contrato dirigido por el consumidor](../c/contrato-dirigido-por-el-consumidor.md), [Interfaz](../i/interfaz.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P35-C003 — Integración, componentes y contratos](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c003-integracion-componentes-y-contratos/README.md) — [Parte 35](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/README.md), Estrategia y técnicas de prueba.

**También se usa en** (25 clases más lo mencionan; las que más):

[SE-P17-C005](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c005-diagramas-modelos-y-documentacion-visual/README.md), [SE-P27-C004](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c004-capas-hexagonal-clean-y-ports-and-adapters/README.md), [SE-P31-C010](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c010-observabilidad-y-seguridad-de-integraciones/README.md), [SE-P41-C003](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c003-metricas-dimensiones-y-cardinalidad/README.md), [SE-P42-C005](../../../classes/part-42-ingenieria-del-caos/se-p42-c005-caos-en-kubernetes-y-en-plataformas-cloud/README.md), [SE-P45-C007](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c007-diseno-por-contrato-y-pruebas-de-contrato-como-oraculo/README.md), [SE-P48-C008](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c008-multiagente-y-coordinacion-dentro-del-harness/README.md), [SE-P13-C010](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c010-especificaciones-ejecutables-y-pruebas-contractuales/README.md).

**Aparece en los casos de estudio:** [Spotify](../../../casos/exito/spotify.md), [HealthCare.gov](../../../casos/fallo/healthcare-gov.md), [CrowdStrike](../../../casos/fallo/crowdstrike.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Martin Fowler, «IntegrationTest»](https://martinfowler.com/bliki/IntegrationTest.html) — pruebas de integración; autoridad: autor del texto.
- [Martin Fowler, «ContractTest»](https://martinfowler.com/bliki/ContractTest.html) — pruebas de contrato; autoridad: autor del texto.
- [Ian Robinson, «Consumer-Driven Contracts»](https://martinfowler.com/articles/consumerDrivenContracts.html) — contratos por consumidor; autoridad: autor del texto.
- [Documentación de Pact](https://docs.pact.io/) — herramienta de contratos; autoridad: documentación oficial.
- [Especificación de JSON Schema](https://json-schema.org/specification) — descripción de documentos JSON; autoridad: especificación oficial.

---

[↑ Glosario](../../README.md) · [← Prueba de frontera](./prueba-de-frontera.md) · [Prueba de pares →](./prueba-de-pares.md)
