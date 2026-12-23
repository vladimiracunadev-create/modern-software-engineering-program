# Autorización, captura, liquidación

[↑ Glosario](../../README.md) · [← Autorización a nivel de objeto](./autorizacion-a-nivel-de-objeto.md) · [Autoservicio →](./autoservicio.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 34](../../../classes/part-34-saas-y-plataformas-de-producto/README.md)

## Definición

Reserva de un importe, reclamo de lo reservado y transferencia efectiva de fondos.

Definición de trabajo de [SE-P34-C009 — Pagos, idempotencia y conciliación](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c009-pagos-idempotencia-y-conciliacion/README.md).

## Por qué importa

La clase donde se define, [SE-P34-C009 — Pagos, idempotencia y conciliación](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c009-pagos-idempotencia-y-conciliacion/README.md), existe con este propósito: la clase existe para que construyas la parte del sistema donde un error cuesta dinero de verdad y casi nunca se ve en el momento: cobrar sin duplicar, registrar cada movimiento de modo que siempre cuadre y comprobar periódicamente que lo que dice tu libro es lo que el procesador y el banco dicen.

## Cómo funciona

[SE-P34-C009 — Pagos, idempotencia y conciliación](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c009-pagos-idempotencia-y-conciliacion/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: consulta la clase para el mecanismo completo.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P34-C009 — Pagos, idempotencia y conciliación](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c009-pagos-idempotencia-y-conciliacion/README.md):

*Escenario ilustrativo: las cifras y los resultados de este ejemplo son supuestos de la narración, no mediciones.*

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P34-C009 — Pagos, idempotencia y conciliación](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c009-pagos-idempotencia-y-conciliacion/README.md)) son: Se ejecutaron un procesador simulado, un libro de partida doble con sqlite3 y una conciliación con diferencias sembradas por el autor; no se llamó a ningún procesador real, no se movió dinero, no se evaluó PCI DSS ni normas fiscales o contables, y las comisiones son del autor.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P20-C006](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c006-idempotencia-reintentos-y-deduplicacion/README.md), [SE-P29-C004](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c004-restricciones-invariantes-y-consistencia/README.md), [SE-P32-C008](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c008-idempotencia-y-procesamiento-distribuido/README.md), [SE-P34-C001](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c001-que-hace-distinto-a-un-producto-saas/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Reserva](../r/reserva.md), [Transferencia](../t/transferencia.md), [Asiento](./asiento.md), [Clave de idempotencia](../c/clave-de-idempotencia.md), [Conciliación](../c/conciliacion.md), [Contracargo](../c/contracargo.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P34-C009 — Pagos, idempotencia y conciliación](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c009-pagos-idempotencia-y-conciliacion/README.md) — [Parte 34](../../../classes/part-34-saas-y-plataformas-de-producto/README.md), SaaS y plataformas de producto.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Autorización a nivel de objeto](./autorizacion-a-nivel-de-objeto.md) · [Autoservicio →](./autoservicio.md)
