# Glosario · vista: Patrones de diseño

[↑ Glosario](../README.md) · [Todas las vistas](README.md)

![Glosario del programa: conceptos y vistas de consulta](../../site/assets/program/glosario.svg)

> **Material de estudio, no es fuente.** Las definiciones resumen lo que enseñan las clases; para citar o decidir, abre la entrada y las fuentes que enlaza. No se afirma revisión humana independiente.

Patrones de diseño, empresariales y de resiliencia. 34 conceptos.

Criterio de pertenencia (determinista y reproducible): el nombre o una variante coincide con un patrón del catálogo de `DESIGN_NAMES`. Las entradas siguen siendo las del glosario único; esta vista no crea conceptos ni los duplica.

## A

- [Active Record](../entradas/a/active-record.md) — concepto · apoyo · [SE-P26-C006](../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c006-repository-unit-of-work-y-active-record/README.md). Objeto que encapsula una fila, el acceso a la base y lógica de dominio.
- [Adapter](../entradas/a/adapter.md) — concepto · apoyo · [SE-P26-C003](../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c003-gof-estructurales-adapter-decorator-facade-proxy-y-composite/README.md). Objeto que traduce una interfaz a otra que el cliente espera.
- [Ambassador](../entradas/a/ambassador.md) — concepto · apoyo · [SE-P26-C009](../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c009-resiliencia-bulkhead-sidecar-ambassador-y-degradacion/README.md). Proxy fuera de proceso que gestiona las conexiones salientes.

## B

- [Bandeja de salida](../entradas/b/bandeja-de-salida.md) — concepto · apoyo · [SE-P43-C008](../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c008-compatibilidad-coexistencia-y-doble-escritura/README.md). Tabla de eventos que se confirma en la misma transacción que el dato y que un proceso aparte aplica a otro sistema.
- [Builder](../entradas/b/builder.md) — concepto · apoyo · [SE-P26-C002](../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c002-gof-creacionales-factory-builder-singleton-y-prototype/README.md). Objeto o secuencia de pasos que construye un objeto complejo y valida al final.
- [Bulkhead](../entradas/b/bulkhead.md) — concepto · troncal · [SE-P26-C009](../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c009-resiliencia-bulkhead-sidecar-ambassador-y-degradacion/README.md). Un bulkhead (mamparo) reparte un recurso finito (hilos, conexiones, memoria) en compartimentos, uno por dependencia o por clase de solicitud, para que el fallo o la lentitud de…

## C

- [Capa anticorrupción](../entradas/c/capa-anticorrupcion.md) — concepto · troncal · [SE-P31-C009](../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c009-anti-corruption-layers-y-traduccion-de-modelos/README.md). La capa anticorrupción es un traductor entre dos modelos que impide que el modelo de un sistema se imponga al del otro. Es un concepto del diseño orientado…
- [Circuit breaker](../entradas/c/circuit-breaker.md) — concepto · troncal · [SE-P03-C012](../../classes/part-03-redes-internet-y-protocolos/se-p03-c012-proyecto-servicio-observable-y-tolerante-a-fallos-de-red/README.md). Un circuit breaker (interruptor de circuito) es un componente que deja de llamar a una dependencia que está fallando de forma persistente y la vuelve a probar después…
- [Comando](../entradas/c/comando.md) — concepto · troncal · [SE-P31-C002](../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c002-mensajes-eventos-comandos-y-documentos/README.md). Un comando es un mensaje que expresa una intención dirigida a un destinatario esperado y que puede ser rechazada ([SE-P31-C002](../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c002-mensajes-eventos-comandos-y-documentos/README.md)). Se nombra en imperativo («califica esta entrega») y…
- [Command](../entradas/c/command.md) — concepto · apoyo · [SE-P26-C004](../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c004-gof-conductuales-strategy-observer-command-state-y-template-method/README.md). Acción representada como objeto, con posibilidad de encolar y deshacer.
- [Composite](../entradas/c/composite.md) — concepto · apoyo · [SE-P26-C003](../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c003-gof-estructurales-adapter-decorator-facade-proxy-y-composite/README.md). Estructura en árbol donde grupos y elementos comparten interfaz.
- [Constructor de datos](../entradas/c/constructor-de-datos.md) — concepto · apoyo · [SE-P35-C008](../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c008-datos-deterministas-y-gestion-de-fixtures/README.md). Función que crea un dato de prueba con valores por defecto y permite cambiar solo lo relevante.

## D

- [Decorator](../entradas/d/decorator.md) — concepto · apoyo · [SE-P26-C003](../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c003-gof-estructurales-adapter-decorator-facade-proxy-y-composite/README.md). Envoltura con la misma interfaz que añade comportamiento.

## E

- [Estrangulamiento](../entradas/e/estrangulamiento.md) — concepto · apoyo · [SE-P28-C010](../../classes/part-28-estilos-arquitectonicos/se-p28-c010-evolucion-y-migracion-entre-estilos/README.md). Reemplazo de un sistema desviando su funcionalidad, rebanada por rebanada, hacia uno nuevo detrás de una fachada.
- [Estrategia](../entradas/e/estrategia.md) — práctica o técnica · troncal · [SE-P04-C001](../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c001-descomposicion-abstraccion-y-reconocimiento-de-patrones/README.md). Estrategia es, en las clases de razonamiento ([SE-P04-C001](../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c001-descomposicion-abstraccion-y-reconocimiento-de-patrones/README.md) a [SE-P04-C008](../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c008-heuristicas-aproximacion-y-limites-computacionales/README.md)), la forma de descomponer una afirmación o un problema en partes que se puedan resolver o demostrar; [SE-P37-C006](../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c006-casos-de-seguridad-y-trazabilidad/README.md)…

## F

- [Facade](../entradas/f/facade.md) — concepto · apoyo · [SE-P26-C003](../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c003-gof-estructurales-adapter-decorator-facade-proxy-y-composite/README.md). Interfaz simplificada a un subsistema.
- [Fachada](../entradas/f/fachada.md) — concepto · apoyo · [SE-P28-C010](../../classes/part-28-estilos-arquitectonicos/se-p28-c010-evolucion-y-migracion-entre-estilos/README.md). Componente que decide qué sistema atiende cada petición.
- [Factory](../entradas/f/factory.md) — concepto · apoyo · [SE-P26-C002](../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c002-gof-creacionales-factory-builder-singleton-y-prototype/README.md). Punto único que decide qué clase concreta crear.

## I

- [Inbox](../entradas/i/inbox.md) — concepto · apoyo · [SE-P31-C005](../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c005-outbox-inbox-sagas-y-compensacion/README.md). Tabla del receptor que registra los identificadores de los mensajes aplicados, con clave única, junto con el efecto.
- [Interruptor de circuito](../entradas/i/interruptor-de-circuito.md) — concepto · apoyo · [SE-P36-C007](../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c007-circuit-breakers-bulkheads-y-degradacion/README.md). Mecanismo que deja de llamar a un servicio que falla y prueba su recuperación.

## O

- [Observador](../entradas/o/observador.md) — concepto · apoyo · [SE-P25-C004](../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c004-patrones-creacionales-estructurales-y-conductuales/README.md). Patrón en que un objeto avisa a quienes se suscribieron cuando su estado cambia.
- [Observer](../entradas/o/observer.md) — concepto · apoyo · [SE-P26-C004](../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c004-gof-conductuales-strategy-observer-command-state-y-template-method/README.md). Emisor que notifica a receptores que no conoce.
- [Outbox transaccional](../entradas/o/outbox-transaccional.md) — concepto · troncal · [SE-P20-C001](../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c001-responsabilidades-y-fronteras-del-backend/README.md). El outbox transaccional es una tabla que vive en la misma base de datos que el cambio de negocio y en la que se guardan los mensajes que…

## P

- [Patrón de diseño](../entradas/p/patron-de-diseno.md) — práctica o técnica · apoyo · [SE-P25-C004](../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c004-patrones-creacionales-estructurales-y-conductuales/README.md). Solución nombrada a un problema recurrente de diseño, con su intención y sus consecuencias.
- [Proxy](../entradas/p/proxy.md) — concepto · troncal · [SE-P00-C006](../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c006-evidencia-incertidumbre-y-pensamiento-critico-en-ingenieria/README.md). Un proxy es un sustituto con la misma interfaz que controla el acceso al objeto real ([SE-P26-C003](../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c003-gof-estructurales-adapter-decorator-facade-proxy-y-composite/README.md)). Es uno de los patrones estructurales: el cliente cree hablar con…

## R

- [Reintentos](../entradas/r/reintentos.md) — concepto · troncal · [SE-P18-C004](../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c004-codigos-de-salida-errores-y-diagnostico/README.md). Los reintentos consisten en repetir una llamada fallida con la esperanza de que una falla transitoria no se repita. El programa lo trata en varios contextos: en pruebas…
- [Repository](../entradas/r/repository.md) — concepto · apoyo · [SE-P26-C006](../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c006-repository-unit-of-work-y-active-record/README.md). Colección de objetos de dominio que oculta el acceso a datos.

## S

- [Saga](../entradas/s/saga.md) — concepto · troncal · [SE-P27-C003](../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c003-monolito-modular-monolith-y-servicios/README.md). Una saga es una secuencia de transacciones locales, cada una en un servicio distinto, en la que cada paso tiene una compensación que contrarresta su efecto si un…
- [Sidecar](../entradas/s/sidecar.md) — concepto · apoyo · [SE-P26-C009](../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c009-resiliencia-bulkhead-sidecar-ambassador-y-degradacion/README.md). Proceso auxiliar desplegado junto a la aplicación.
- [Singleton](../entradas/s/singleton.md) — concepto · apoyo · [SE-P25-C004](../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c004-patrones-creacionales-estructurales-y-conductuales/README.md). Patrón que garantiza una única instancia con acceso global, con el costo del estado compartido.
- [State](../entradas/s/state.md) — concepto · apoyo · [SE-P26-C004](../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c004-gof-conductuales-strategy-observer-command-state-y-template-method/README.md). Comportamiento que depende de un estado nombrado y de transiciones explícitas.
- [Strategy](../entradas/s/strategy.md) — concepto · apoyo · [SE-P26-C004](../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c004-gof-conductuales-strategy-observer-command-state-y-template-method/README.md). Algoritmo intercambiable detrás de una interfaz.

## T

- [Template Method](../entradas/t/template-method.md) — concepto · apoyo · [SE-P26-C004](../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c004-gof-conductuales-strategy-observer-command-state-y-template-method/README.md). Esqueleto de un algoritmo con pasos que las subclases redefinen.

## U

- [Unit of Work](../entradas/u/unit-of-work.md) — concepto · apoyo · [SE-P26-C006](../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c006-repository-unit-of-work-y-active-record/README.md). Agrupación de los cambios de una operación de negocio en una transacción.
