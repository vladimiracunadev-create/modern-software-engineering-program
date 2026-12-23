# Reserva

[↑ Glosario](../../README.md) · [← Rerere](./rerere.md) · [Resiliencia declarada →](./resiliencia-declarada.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 34](../../../classes/part-34-saas-y-plataformas-de-producto/README.md)

## Definición

Retención temporal de una unidad para un comprador, con vencimiento.

Definición de trabajo de [SE-P34-C010 — Comercio electrónico: carrito, inventario, pagos y devoluciones](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c010-comercio-electronico-carrito-inventario-pagos-y-devoluciones/README.md).

## Por qué importa

En [SE-P34-C010 — Comercio electrónico: carrito, inventario, pagos y devoluciones](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c010-comercio-electronico-carrito-inventario-pagos-y-devoluciones/README.md), el tema «Reserva con vencimiento» importa porque protege al que paga y puede bloquear a todos.

## Cómo funciona

Según [SE-P34-C010 — Comercio electrónico: carrito, inventario, pagos y devoluciones](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c010-comercio-electronico-carrito-inventario-pagos-y-devoluciones/README.md):

El **físico** es lo que hay en el almacén. El **reservado** es lo que está comprometido con pedidos en curso (reservas vivas más ventas pendientes de enviar). El **vendible** es lo que se puede ofrecer ahora: físico menos reservado menos un colchón de seguridad. Mezclarlos produce errores en ambos sentidos: mostrar «agotado» porque el físico está reservado por abandonos, o vender lo que está dañado o en tránsito. Cada operación (reservar, confirmar, enviar, recibir una devolución, ajustar por conteo) cambia números concretos y se registra como un movimiento con motivo, de modo que el inventario sea un libro y no solo un contador.

Según [SE-P34-C010 — Comercio electrónico: carrito, inventario, pagos y devoluciones](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c010-comercio-electronico-carrito-inventario-pagos-y-devoluciones/README.md):

El equipo de *Tablero* rediseña la tienda tras el lanzamiento fallido. Define los tres números de inventario y un movimiento por cada cambio (reserva, venta, envío, devolución, ajuste) con un motivo, y la operación de reserva como una actualización condicional con una restricción `CHECK` de respaldo. La reserva dura 3 minutos y se extiende 10 más mientras haya un pago en curso, con un trabajo que libera las vencidas cada 30 segundos. Antes de lanzar, una prueba de concurrencia lanza 300 compradores contra 50 unidades y comprueba tres cosas: pedidos aceptados igual a 50, ningún saldo negativo y ninguna unidad reservada más de 13 minutos.

## Ejemplo

Ejemplo de [SE-P34-C010 — Comercio electrónico: carrito, inventario, pagos y devoluciones](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c010-comercio-electronico-carrito-inventario-pagos-y-devoluciones/README.md) (sección «Ejemplo profesional»):

El equipo de *Tablero* rediseña la tienda tras el lanzamiento fallido. Define los tres números de inventario y un movimiento por cada cambio (reserva, venta, envío, devolución, ajuste) con un motivo, y la operación de reserva como una actualización condicional con una restricción `CHECK` de respaldo. La reserva dura 3 minutos y se extiende 10 más mientras haya un pago en curso, con un trabajo que libera las vencidas cada 30 segundos. Antes de lanzar, una prueba de concurrencia lanza 300 compradores contra 50 unidades y comprueba tres cosas: pedidos aceptados igual a 50, ningún saldo negativo y ninguna unidad reservada más de 13 minutos.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Pero una reserva que dura más que el pago bloquea el stock a quienes no pagarán. ([SE-P34-C010](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c010-comercio-electronico-carrito-inventario-pagos-y-devoluciones/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C003](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c003-transacciones-aislamiento-y-concurrencia/README.md), [SE-P29-C004](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c004-restricciones-invariantes-y-consistencia/README.md), [SE-P34-C004](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c004-suscripciones-ciclos-de-facturacion-y-dunning/README.md), [SE-P34-C009](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c009-pagos-idempotencia-y-conciliacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Retención](./retencion.md), [Actualización condicional atómica](../a/actualizacion-condicional-atomica.md), [Captura](../c/captura.md), [Condición de carrera](../c/condicion-de-carrera.md), [Inventario físico / reservado / vendible](../i/inventario-fisico-reservado-vendible.md), [Reposición](./reposicion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P34-C010 — Comercio electrónico: carrito, inventario, pagos y devoluciones](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c010-comercio-electronico-carrito-inventario-pagos-y-devoluciones/README.md) — [Parte 34](../../../classes/part-34-saas-y-plataformas-de-producto/README.md), SaaS y plataformas de producto.

**También se usa en** (100 clases más lo mencionan; las que más):

[SE-P43-C001](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c001-mantenimiento-correctivo-adaptativo-y-perfectivo/README.md), [SE-P42-C006](../../../classes/part-42-ingenieria-del-caos/se-p42-c006-fallos-de-datos-y-de-estado-replicas-particiones-y-corrupcion/README.md), [SE-P32-C003](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c003-actores-canales-y-structured-concurrency/README.md), [SE-P29-C003](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c003-transacciones-aislamiento-y-concurrencia/README.md), [SE-P00-C008](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c008-restricciones-riesgos-y-compromisos-entre-atributos/README.md), [SE-P33-C003](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c003-orquestacion-y-scheduling/README.md), [SE-P00-C001](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c001-software-sistemas-y-productos-fronteras-de-la-disciplina/README.md), [SE-P07-C001](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c001-arreglos-listas-y-secuencias/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md), [Uber](../../../casos/exito/uber.md), [Mercado Libre](../../../casos/exito/mercado-libre.md), [Amazon](../../../casos/exito/amazon.md), [Airbnb](../../../casos/exito/airbnb.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Rerere](./rerere.md) · [Resiliencia declarada →](./resiliencia-declarada.md)
