# Glosario · vista: Patrones y estilos de arquitectura

[↑ Glosario](../README.md) · [Todas las vistas](README.md)

![Glosario del programa: conceptos y vistas de consulta](../../site/assets/program/glosario.svg)

> **Material de estudio, no es fuente.** Las definiciones resumen lo que enseñan las clases; para citar o decidir, abre la entrada y las fuentes que enlaza. No se afirma revisión humana independiente.

Estilos y patrones que organizan un sistema completo. 19 conceptos.

Criterio de pertenencia (determinista y reproducible): el nombre o una variante coincide con un estilo de `ARCH_NAMES` o empieza por «arquitectura». Las entradas siguen siendo las del glosario único; esta vista no crea conceptos ni los duplica.

## A

- [API gateway](../entradas/a/api-gateway.md) — concepto · apoyo · [SE-P28-C005](../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md). Punto de entrada que centraliza enrutamiento, autenticación y límites para clientes externos.
- [Arquitectura](../entradas/a/arquitectura.md) — concepto · apoyo · [SE-P01-C001](../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c001-arquitectura-basica-de-un-computador-moderno/README.md). Propiedades e interfaces visibles de un sistema.
- [Arquitectura de información](../entradas/a/arquitectura-de-informacion.md) — concepto · apoyo · [SE-P14-C002](../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c002-arquitectura-de-informacion-y-navegacion/README.md). Organización, etiquetado y enlazado de la información para que las personas la encuentren y la entiendan.
- [Arquitectura de transición](../entradas/a/arquitectura-de-transicion.md) — concepto · apoyo · [SE-P51-C008](../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md). Estado intermedio estable y operable entre AS-IS y TO-BE.
- [Arquitectura empresarial](../entradas/a/arquitectura-empresarial.md) — concepto · apoyo · [SE-P51-C001](../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c001-que-es-la-arquitectura-empresarial-y-en-que-se-distingue-de-las-demas-especialidades/README.md). Práctica que alinea capacidades, procesos, información, aplicaciones y tecnología con el propósito de una institución.
- [Arquitectura MooN](../entradas/a/arquitectura-moon.md) — concepto · apoyo · [SE-P37-C002](../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c002-iec-61508-y-niveles-de-integridad-de-seguridad/README.md). M canales de N deben coincidir para actuar (1oo2, 2oo3).

## B

- [BFF](../entradas/b/bff.md) — sigla · apoyo · [SE-P28-C005](../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md). Backend propio de un tipo de cliente, que proyecta lo que su interfaz necesita.

## D

- [Data mesh](../entradas/d/data-mesh.md) — concepto · apoyo · [SE-P28-C007](../../classes/part-28-estilos-arquitectonicos/se-p28-c007-data-mesh-y-propiedad-de-los-datos/README.md). Enfoque organizativo y técnico que reparte la propiedad de los datos entre los dominios que los producen.

## E

- [Estilo arquitectónico](../entradas/e/estilo-arquitectonico.md) — concepto · apoyo · [SE-P28-C001](../../classes/part-28-estilos-arquitectonicos/se-p28-c001-estilos-como-respuestas-a-fuerzas-de-calidad/README.md). Conjunto de restricciones sobre las unidades, sus conexiones y su despliegue que favorece unos atributos de calidad.

## G

- [Gateway](../entradas/g/gateway.md) — concepto · apoyo · [SE-P03-C002](../../classes/part-03-redes-internet-y-protocolos/se-p03-c002-ethernet-wi-fi-direccionamiento-y-redes-locales/README.md). Siguiente salto usado para alcanzar otras redes.

## M

- [Malla de servicios](../entradas/m/malla-de-servicios.md) — concepto · apoyo · [SE-P28-C005](../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md). Capa de proxies y control que gobierna el tráfico entre servicios.
- [Microkernel](../entradas/m/microkernel.md) — concepto · apoyo · [SE-P28-C002](../../classes/part-28-estilos-arquitectonicos/se-p28-c002-microkernel-y-arquitecturas-de-plugins/README.md). Estilo con un núcleo mínimo que registra y despacha, y extensiones que viven fuera de él.
- [Microservicio](../entradas/m/microservicio.md) — concepto · apoyo · [SE-P28-C004](../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md). Servicios pequeños desplegables de forma independiente.
- [Monolito](../entradas/m/monolito.md) — concepto · troncal · [SE-P27-C003](../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c003-monolito-modular-monolith-y-servicios/README.md). Un monolito es un sistema que se despliega como una sola unidad ([SE-P27-C003](../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c003-monolito-modular-monolith-y-servicios/README.md)). El término no habla del tamaño del código sino de la unidad de despliegue. [SE-P27-C003](../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c003-monolito-modular-monolith-y-servicios/README.md)…
- [Monolito distribuido](../entradas/m/monolito-distribuido.md) — concepto · apoyo · [SE-P28-C004](../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md). Sistema de servicios que debe desplegarse en conjunto por acoplamiento de contratos.
- [Monolito modular](../entradas/m/monolito-modular.md) — concepto · troncal · [SE-P27-C003](../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c003-monolito-modular-monolith-y-servicios/README.md). Un monolito modular es un monolito (una sola unidad de despliegue) con fronteras entre módulos que se verifican, de modo que cada módulo expone una API pública y…
- [Multi-tenancy](../entradas/m/multi-tenancy.md) — concepto · apoyo · [SE-P28-C006](../../classes/part-28-estilos-arquitectonicos/se-p28-c006-multi-tenancy-y-aislamiento/README.md). Servir a varios clientes (inquilinos) con infraestructura compartida.

## P

- [Pasarela](../entradas/p/pasarela.md) — concepto · troncal · [SE-P22-C009](../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c009-edge-gateways-y-procesamiento-local/README.md). Una pasarela (*gateway*) es un equipo que conecta dispositivos de una red local con una red mayor, traduciendo protocolos y agregando datos. Es el sentido de [SE-P22-C009](../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c009-edge-gateways-y-procesamiento-local/README.md) (edge,…

## S

- [Serverless](../entradas/s/serverless.md) — concepto · apoyo · [SE-P27-C007](../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c007-arquitecturas-serverless-edge-y-peer-to-peer/README.md). Modelo en el que el proveedor ejecuta código bajo demanda, escala a cero y cobra por uso.
