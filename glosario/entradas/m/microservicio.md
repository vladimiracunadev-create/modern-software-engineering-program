# Microservicio

[↑ Glosario](../../README.md) · [← Microkernel](./microkernel.md) · [Microtarea →](./microtarea.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md)

## Definición

Servicios pequeños desplegables de forma independiente.

Definición de trabajo de [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P28-C004 — Microservicios y sus costes reales](../../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md): Servicio desplegable de forma independiente, organizado alrededor de una capacidad de negocio y dueño de sus datos.

## Por qué importa

La clase donde se define, [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md), existe con este propósito: la clase existe para que puedas tomar una decisión de arquitectura de modo que otra persona pueda revisarla, repetirla y discutirla sin tener que confiar en tu autoridad.

## Cómo funciona

Según [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md):

Cada opción recibe de 1 a 5 por criterio, con un ancla escrita («5 en capacidad operacional = lo opera una persona a media jornada con las herramientas actuales; 1 = exige un equipo dedicado»). En el caso, el monolito modular obtiene 4, 2, 4, 4 y 3; los microservicios, 2, 5, 2, 3 y 4. Los puntajes son juicios del autor.

Según [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md):

El ADR resultante, resumido: **ADR-001, módulo de permisos como monolito modular**; estado aceptado; contexto: equipo de cuatro personas y operación a media jornada; criterios y pesos: los cinco de la clase; alternativas: monolito modular, microservicios, reescritura completa; decisión: monolito modular con módulos de fronteras explícitas; consecuencias: operación simple y entrega rápida, pero escalado conjunto; riesgos: acoplamiento entre módulos, mitigado con pruebas de arquitectura; **condición de revisión**: si la carga de un módulo supera cinco veces la del resto o si el equipo de operación llega a tres personas; responsables: arquitecto de software y jefa de informática.

## Ejemplo

Ejemplo de [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md) (sección «Ejemplo mínimo»):

Empate. La matriz no decide: obliga a discutir el peso del escalado. Con 50/50 gana microservicios (3,5 contra 3,0); con 70/30, el monolito (3,4 contra 2,9). Cuando un empate depende del peso, esa es la conversación.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- En 10.000 sorteos con pesos aleatorios alrededor de los dados y cada puntaje variando en uno hacia arriba o abajo, los microservicios ganan en **18,8 %** de los casos y el monolito modular en el resto. ([SE-P51-C009](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md))

## Relación con otros conceptos

- **Prerrequisito:** [Servicio](../s/servicio.md).
- **Ver también:** [Capacidad](../c/capacidad.md), [ADR](../a/adr.md), [Análisis de sensibilidad](../a/analisis-de-sensibilidad.md), [Camino crítico](../c/camino-critico.md), [Contrato compatible](../c/contrato-compatible.md), [Criterio excluyente](../c/criterio-excluyente.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P28-C004 — Microservicios y sus costes reales](../../../classes/part-28-estilos-arquitectonicos/se-p28-c004-microservicios-y-sus-costes-reales/README.md) — [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md), Estilos arquitectónicos.
- [SE-P51-C009 — Decisión arquitectónica: matriz ponderada, sensibilidad y ADR](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md) — [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md), Arquitectura empresarial y de soluciones.

**También se usa en** (16 clases más lo mencionan; las que más):

[SE-P28-C011](../../../classes/part-28-estilos-arquitectonicos/se-p28-c011-taller-seleccionar-un-estilo-con-escenarios-de-calidad/README.md), [SE-P28-C001](../../../classes/part-28-estilos-arquitectonicos/se-p28-c001-estilos-como-respuestas-a-fuerzas-de-calidad/README.md), [SE-P27-C001](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c001-drivers-restricciones-y-atributos-de-arquitectura/README.md), [SE-P27-C003](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c003-monolito-modular-monolith-y-servicios/README.md), [SE-P33-C004](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c004-serverless-y-ejecucion-gestionada/README.md), [SE-P28-C005](../../../classes/part-28-estilos-arquitectonicos/se-p28-c005-bff-api-gateway-y-service-mesh/README.md), [SE-P42-C011](../../../classes/part-42-ingenieria-del-caos/se-p42-c011-taller-ejecutar-un-experimento-de-caos-acotado-con-criterio-de-aborto/README.md), [SE-P00-C002](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c002-historia-de-la-crisis-del-software-a-la-ingenieria-continua/README.md).

**Aparece en los casos de estudio:** [Uber](../../../casos/exito/uber.md), [Amazon](../../../casos/exito/amazon.md), [Spotify](../../../casos/exito/spotify.md), [Shopify](../../../casos/exito/shopify.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «Microservicios».

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Microkernel](./microkernel.md) · [Microtarea →](./microtarea.md)
