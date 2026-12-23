# Contrato de datos

[↑ Glosario](../../README.md) · [← Contrato de consumidor](./contrato-de-consumidor.md) · [Contrato de delegación →](./contrato-de-delegacion.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md)

## Definición

Un **contrato de datos** es un acuerdo versionado entre un productor y sus consumidores sobre el esquema, la semántica, la calidad y el servicio de un conjunto de datos ([SE-P30-C006](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c006-contratos-de-datos-y-evolucion-de-esquemas/README.md)). [SE-P28-C007](../../../classes/part-28-estilos-arquitectonicos/se-p28-c007-data-mesh-y-propiedad-de-los-datos/README.md) lo usa en un sentido algo más acotado: el esquema y las garantías de calidad y frescura que el productor ofrece. Es la contraparte, para los datos, del contrato de una interfaz.

## Por qué importa

Los consumidores de datos (informes, modelos, otros equipos) dependen de campos que el productor puede cambiar sin saberlo. Sin un acuerdo explícito, un cambio incompatible rompe aguas abajo, y el productor se entera después. La decisión que cambia es quién es responsable de qué: el productor se compromete a lo que publica y a cómo lo cambia; el consumidor sabe en qué puede confiar.

## Cómo funciona

El contrato tiene cuatro partes, siguiendo la definición de [SE-P30-C006](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c006-contratos-de-datos-y-evolucion-de-esquemas/README.md):

- **Esquema**: campos, tipos y obligatoriedad.
- **Semántica**: qué significa cada campo. Un cambio de significado sin cambio de tipo es el más difícil de detectar (cambio semántico).
- **Calidad**: reglas que los datos cumplen, como unicidad o rangos.
- **Servicio**: garantías como la frescura, es decir, cuánto retraso máximo tiene el dato.

Está **versionado**: los cambios se rigen por reglas de promoción y de compatibilidad (hacia atrás y hacia adelante). La clase [SE-P30-C006](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c006-contratos-de-datos-y-evolucion-de-esquemas/README.md) lo trabaja con un verificador y un registro de esquemas, que comparan una versión propuesta con la vigente y rechazan cambios incompatibles. La causa de que funcione es que convierte una convención informal en algo comprobable de forma automática antes de publicar.

Un detalle de alcance: [SE-P30-C006](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c006-contratos-de-datos-y-evolucion-de-esquemas/README.md) usa el término dentro de otro tema, sin una sección propia; el mecanismo completo (registro, compatibilidad) es el de esa clase. El paso siguiente, [SE-P30-C007](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c007-linaje-catalogo-y-metadatos/README.md), construye el linaje y el catálogo que dicen quién consume cada campo, pieza necesaria para saber a quién afecta un cambio.

## Ejemplo

El productor publica `entregas` v1 con `nota` entero y frescura máxima de una hora. Quiere cambiar `nota` a decimal. El verificador compara con la versión vigente y marca el cambio como incompatible para consumidores que esperan entero; el productor debe publicar v2 y dar un plazo de convivencia. Escenario construido en la línea de [SE-P30-C006](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c006-contratos-de-datos-y-evolucion-de-esquemas/README.md).

## Errores y confusiones comunes

- **Reducirlo al esquema**: sin semántica ni calidad, un cambio de significado pasa inadvertido.
- **No versionarlo**: no hay forma de cambiar sin romper.
- **Confundirlo con la documentación**: un contrato se comprueba automáticamente; una documentación se lee.
- **Creer que lo cumple quien consume**: obliga al productor.

## Límites y cuándo no aplica

[SE-P30-C006](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c006-contratos-de-datos-y-evolucion-de-esquemas/README.md) declara que sus esquemas, reglas de promoción y registros son construcciones del autor y que el verificador es una simplificación: no cubre tipos anidados, enumeraciones ni uniones. No se ejecutó un registro de esquemas real ni se midió el costo de un cambio incompatible en una organización. Para datos con un único productor y consumidor dentro del mismo equipo, el costo formal puede ser mayor que el beneficio.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P28-C004](../../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md), [SE-P28-C006](../../../classes/part-28-estilos-arquitectonicos/se-p28-c006-multi-tenancy-y-aislamiento/README.md), [SE-P45-C007](../../../classes/part-45-metodologias-de-desarrollo-de-tdd-a-odd/se-p45-c007-diseno-por-contrato-y-pruebas-de-contrato-como-oraculo/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Esquema](../e/esquema.md), [Frescura](../f/frescura.md), [Garantía](../g/garantia.md), [Semántica](../s/semantica.md), [Cambio semántico](./cambio-semantico.md), [Compatibilidad hacia adelante](./compatibilidad-hacia-adelante.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P28-C007 — Data mesh y propiedad de los datos](../../../classes/part-28-estilos-arquitectonicos/se-p28-c007-data-mesh-y-propiedad-de-los-datos/README.md) — [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md), Estilos arquitectónicos.
- [SE-P30-C006 — Contratos de datos y evolución de esquemas](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c006-contratos-de-datos-y-evolucion-de-esquemas/README.md) — [Parte 30](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/README.md), Ingeniería de datos y plataformas de datos.

**También se usa en** (8 clases más lo mencionan; las que más):

[SE-P50-C002](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c002-datos-de-entrenamiento-etiquetas-y-feature-stores/README.md), [SE-P50-C009](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c009-seguridad-y-robustez-de-sistemas-de-ml/README.md), [SE-P02-C005](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c005-terminales-shells-y-composicion-de-comandos/README.md), [SE-P10-C001](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c001-problemas-sintomas-necesidades-y-oportunidades/README.md), [SE-P24-C002](../../../classes/part-24-software-especializado-y-dominios/se-p24-c002-ingenieria-de-datos-y-procesamiento-analitico/README.md), [SE-P31-C006](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c006-cdc-etl-elt-y-sincronizacion/README.md), [SE-P43-C008](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c008-compatibilidad-coexistencia-y-doble-escritura/README.md), [SE-P50-C011](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c011-taller-degradar-y-recuperar-un-modelo/README.md).

**Aparece en los casos de estudio:** [Cloudflare](../../../casos/exito/cloudflare.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Contrato de consumidor](./contrato-de-consumidor.md) · [Contrato de delegación →](./contrato-de-delegacion.md)
