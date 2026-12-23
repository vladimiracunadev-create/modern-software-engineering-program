# Lector tolerante

[↑ Glosario](../../README.md) · [← Lector estricto](./lector-estricto.md) · [Lectura de la propia escritura →](./lectura-de-la-propia-escritura.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** C — Producto, requisitos y especificación · **Primera aparición:** [Parte 13](../../../classes/part-13-especificaciones-contratos-y-modelos/README.md)

## Definición

Un **lector tolerante** es un consumidor que usa los campos que conoce e ignora los demás ([SE-P31-C008](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c008-compatibilidad-de-esquemas-y-registros/README.md)). [SE-P13-C008](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c008-compatibilidad-versionado-y-evolucion-de-contratos/README.md), [SE-P36-C009](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c009-compatibilidad-portabilidad-e-interoperabilidad/README.md) y [SE-P25-C012](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c012-proyecto-evolucion-compatible-de-un-componente/README.md) lo formulan igual; [SE-P43-C008](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c008-compatibilidad-coexistencia-y-doble-escritura/README.md) añade que aplica valores por defecto a lo ausente. Se opone al lector estricto, que rechaza cualquier campo que no esté en su esquema.

## Por qué importa

La compatibilidad no es una propiedad solo del esquema: depende de **cómo** lee el consumidor. La misma evolución (añadir un campo) es compatible o no según el lector. Cambia cómo se escriben los consumidores y cómo se prueba la evolución de un contrato.

## Cómo funciona

[SE-P31-C008](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c008-compatibilidad-de-esquemas-y-registros/README.md) explica que, con un lector tolerante, **añadir un campo es compatible hacia adelante**: el lector viejo ignora el campo nuevo y sigue funcionando. Con un lector estricto, no lo es: falla ante lo desconocido. La recomendación de Fowler (la «ley de Postel» aplicada a datos: sé liberal en lo que aceptas) es leer lo que se necesita y no más.

La clase incluye un fragmento que prueba si añadir un campo opcional rompe a un lector estricto viejo, y pide predecir el resultado para el tolerante y para el estricto. El resultado esperado: el tolerante sigue funcionando; el estricto falla.

[SE-P31-C008](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c008-compatibilidad-de-esquemas-y-registros/README.md) precisa que el lector tolerante **no es una excusa para no validar**: tolerar campos desconocidos no significa aceptar datos incorrectos en los campos que sí se usan. Y se complementa con valores por defecto para campos ausentes, de modo que los datos viejos (sin el campo nuevo) se lean bien (compatibilidad hacia atrás).

El equipo de la plataforma fija las reglas de evolución del evento `EntregaRecibida`: modo de compatibilidad completa, porque el log se retiene 14 días y hay consumidores que se despliegan con semanas de desfase; se permite añadir campos opcionales con valor por defecto y quitar campos opcionales; se prohíbe renombrar, cambiar tipos y volver obligatorio un campo. Los lectores deben ser tolerantes por contrato, y se verifica con una prueba que añade un campo y comprueba que los consumidores siguen funcionando.

## Ejemplo

Evento versión 1: `{id, estudiante, archivo}`. Versión 2 añade `comentario`. Un consumidor tolerante extrae `id`, `estudiante` y `archivo` e ignora `comentario`. Uno estricto, que valida contra el esquema cerrado de la versión 1, lanza un error con la versión 2 y deja de procesar eventos. (Ilustración del mecanismo de [SE-P31-C008](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c008-compatibilidad-de-esquemas-y-registros/README.md) y [SE-P13-C008](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c008-compatibilidad-versionado-y-evolucion-de-contratos/README.md).)

## Errores y confusiones comunes

- **«Solo agrega, no puede romper»**: rompe a lectores estrictos.
- **Tolerar datos inválidos en campos usados**: tolerancia no es falta de validación.
- **No probar con un campo nuevo.**
- **Esquemas cerrados por defecto** en bibliotecas de deserialización.

## Límites y cuándo no aplica

La tolerancia solo cubre campos añadidos; renombrar o cambiar tipos rompe igual. Si el sistema debe rechazar mensajes sospechosos (por seguridad), cierta rigidez es deseable. Y para ignorar un campo hay que saber que no es crítico: ignorar silenciosamente una restricción nueva puede ser un defecto.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P13-C007](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c007-openapi-asyncapi-graphql-y-contratos-de-eventos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Valor por defecto](../v/valor-por-defecto.md), [Valor](../v/valor.md), [Cambio aditivo](../c/cambio-aditivo.md), [Cambio compatible](../c/cambio-compatible.md), [Compatibilidad hacia adelante](../c/compatibilidad-hacia-adelante.md), [Compatibilidad hacia atrás](../c/compatibilidad-hacia-atras.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P13-C008 — Compatibilidad, versionado y evolución de contratos](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c008-compatibilidad-versionado-y-evolucion-de-contratos/README.md) — [Parte 13](../../../classes/part-13-especificaciones-contratos-y-modelos/README.md), Especificaciones, contratos y modelos.
- [SE-P20-C015 — Versionado y retiro de APIs](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c015-versionado-y-retiro-de-apis/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.
- [SE-P25-C012 — Proyecto: evolución compatible de un componente](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c012-proyecto-evolucion-compatible-de-un-componente/README.md) — [Parte 25](../../../classes/part-25-diseno-patrones-y-refactorizacion/README.md), Diseño, patrones y refactorización.
- [SE-P28-C004 — Microservicios y sus costes reales](../../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md) — [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md), Estilos arquitectónicos.
- [SE-P31-C008 — Compatibilidad de esquemas y registros](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c008-compatibilidad-de-esquemas-y-registros/README.md) — [Parte 31](../../../classes/part-31-integracion-eventos-y-mensajeria/README.md), Integración, eventos y mensajería.
- [SE-P36-C009 — Compatibilidad, portabilidad e interoperabilidad](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c009-compatibilidad-portabilidad-e-interoperabilidad/README.md) — [Parte 36](../../../classes/part-36-calidad-rendimiento-y-resiliencia/README.md), Calidad, rendimiento y resiliencia.
- [SE-P43-C008 — Compatibilidad, coexistencia y doble escritura](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c008-compatibilidad-coexistencia-y-doble-escritura/README.md) — [Parte 43](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/README.md), Mantenimiento y modernización legacy.

**También se usa en** (3 clases más lo mencionan; las que más):

[SE-P31-C009](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c009-anti-corruption-layers-y-traduccion-de-modelos/README.md), [SE-P13-C006](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c006-esquemas-de-datos-y-validacion/README.md), [SE-P28-C007](../../../classes/part-28-estilos-arquitectonicos/se-p28-c007-data-mesh-y-propiedad-de-los-datos/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Confluent: evolución de esquemas y compatibilidad](https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html) — modos de compatibilidad y su verificación en un registro; autoridad: documentación de Confluent.
- [Apache Avro: especificación](https://avro.apache.org/docs/current/specification/) — resolución de esquemas entre escritor y lector; autoridad: proyecto Apache Avro.
- [Fowler, «Tolerant Reader»](https://martinfowler.com/bliki/TolerantReader.html) — lector que ignora lo que no necesita; autoridad: autor del texto.
- [Versionado semántico](https://semver.org/) — distinguir cambios compatibles e incompatibles; autoridad: especificación del proyecto.
- [CloudEvents: especificación](https://github.com/cloudevents/spec/blob/main/cloudevents/spec.md) — tipo del evento y esquema de datos como atributos; autoridad: proyecto CloudEvents de la CNCF.

---

[↑ Glosario](../../README.md) · [← Lector estricto](./lector-estricto.md) · [Lectura de la propia escritura →](./lectura-de-la-propia-escritura.md)
