# Glosario · vista: Antipatrones y olores

[↑ Glosario](../README.md) · [Todas las vistas](README.md)

![Glosario del programa: conceptos y vistas de consulta](../../site/assets/program/glosario.svg)

> **Material de estudio, no es fuente.** Las definiciones resumen lo que enseñan las clases; para citar o decidir, abre la entrada y las fuentes que enlaza. No se afirma revisión humana independiente.

Malas soluciones recurrentes y señales de diseño que las delatan. 11 conceptos.

Criterio de pertenencia (determinista y reproducible): el nombre o una variante coincide con `ANTI_NAMES` o empieza por «deuda». Las entradas siguen siendo las del glosario único; esta vista no crea conceptos ni los duplica.

## A

- [Acoplamiento temporal](../entradas/a/acoplamiento-temporal.md) — concepto · apoyo · [SE-P31-C001](../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c001-integracion-sincrona-y-asincrona/README.md). Dependencia de que dos componentes estén disponibles al mismo tiempo para completar una operación.
- [Antipatrón](../entradas/a/antipatron.md) — concepto · apoyo · [SE-P26-C010](../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c010-antipatrones-y-deuda-de-diseno/README.md). Estructura recurrente con un daño conocido.

## D

- [Deuda](../entradas/d/deuda.md) — concepto · apoyo · [SE-P00-C002](../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c002-historia-de-la-crisis-del-software-a-la-ingenieria-continua/README.md). Deuda es costo futuro creado por una decisión, no sinónimo de código viejo.
- [Deuda de banderas](../entradas/d/deuda-de-banderas.md) — concepto · apoyo · [SE-P39-C007](../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c007-feature-flags-y-entrega-progresiva/README.md). Banderas que ya no cumplen su propósito y siguen en el código.
- [Deuda de diseño](../entradas/d/deuda-de-diseno.md) — concepto · apoyo · [SE-P26-C010](../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c010-antipatrones-y-deuda-de-diseno/README.md). Diferencia entre el diseño que se tiene y el que haría barato el próximo cambio.
- [Deuda deliberada](../entradas/d/deuda-deliberada.md) — concepto · apoyo · [SE-P25-C010](../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c010-deuda-tecnica-interes-y-opciones/README.md). Deuda contraída con conocimiento de que lo es y de su costo.
- [Deuda técnica](../entradas/d/deuda-tecnica.md) — concepto · apoyo · [SE-P25-C010](../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c010-deuda-tecnica-interes-y-opciones/README.md). Costo futuro adicional que se acepta al elegir una solución más rápida o más incompleta hoy.

## M

- [Métrica de vanidad](../entradas/m/metrica-de-vanidad.md) — métrica · troncal · [SE-P11-C003](../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c003-resultados-outputs-actividad-y-vanity-metrics/README.md). Una métrica de vanidad es una cifra que sube sin que ninguna decisión cambie si baja, a menudo porque es acumulada ([SE-P11-C003](../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c003-resultados-outputs-actividad-y-vanity-metrics/README.md)). Ejemplos de la clase: registros acumulados,…
- [Monolito distribuido](../entradas/m/monolito-distribuido.md) — concepto · apoyo · [SE-P28-C004](../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md). Sistema de servicios que debe desplegarse en conjunto por acoplamiento de contratos.

## O

- [Olor de código](../entradas/o/olor-de-codigo.md) — concepto · apoyo · [SE-P25-C006](../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c006-code-smells-y-diagnostico-contextual/README.md). Característica de la estructura que sugiere un problema más profundo, sin demostrarlo.

## P

- [Patrón oscuro](../entradas/p/patron-oscuro.md) — práctica o técnica · apoyo · [SE-P44-C008](../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c008-propiedad-intelectual-contratos-y-etica/README.md). Decisión de diseño que induce a las personas usuarias a actuar contra su interés mediante engaño o fricción deliberada.
