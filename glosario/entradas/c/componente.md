# Componente

[↑ Glosario](../../README.md) · [← Compliance Engineer](./compliance-engineer.md) · [Componente fuertemente conexo →](./componente-fuertemente-conexo.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 00](../../../classes/part-00-ingenieria-de-software-como-profesion/README.md)

## Definición

Parte interna de un contenedor con una responsabilidad.

Definición de trabajo de [SE-P51-C005 — C4 y UML: del contexto al despliegue](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c005-c4-y-uml-del-contexto-al-despliegue/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P00-C001 — Software, sistemas y productos: fronteras de la disciplina](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c001-software-sistemas-y-productos-fronteras-de-la-disciplina/README.md): Elemento con responsabilidades e interfaces delimitadas.

## Por qué importa

La clase donde se define, [SE-P51-C005 — C4 y UML: del contexto al despliegue](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c005-c4-y-uml-del-contexto-al-despliegue/README.md), existe con este propósito: la clase existe para que puedas dibujar una arquitectura de modo que otra persona la lea sin que se la expliques, y para que sepas qué aporta cada lenguaje.

## Cómo funciona

Según [SE-P51-C005 — C4 y UML: del contexto al despliegue](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c005-c4-y-uml-del-contexto-al-despliegue/README.md):

Abre un contenedor en sus partes internas (controladores, servicios, repositorios). Se dibuja solo cuando alguien lo necesita: no por rutina. El caso modela un componente, el controlador de expedientes, para mostrar la regla de que una persona no llega a un componente sin pasar por su contenedor.

Según [SE-P51-C005 — C4 y UML: del contexto al despliegue](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c005-c4-y-uml-del-contexto-al-despliegue/README.md):

Los nueve hallazgos del modelo defectuoso son: base de datos sin tecnología (R5), cola de eventos fuera de un sistema (R6), un «contenedor Docker de nginx» (R9), relación web-API sin protocolo (R2), relación API-base sin descripción (R1), una persona que llega a un componente (R4), una relación con un extremo que no existe (R3) y dos elementos sin ninguna relación (R8, dos veces). El modelo corregido tiene 7 relaciones en el nivel de contenedores.

## Ejemplo

Ejemplo de [SE-P51-C005 — C4 y UML: del contexto al despliegue](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c005-c4-y-uml-del-contexto-al-despliegue/README.md) (sección «Ejemplo profesional»):

Los nueve hallazgos del modelo defectuoso son: base de datos sin tecnología (R5), cola de eventos fuera de un sistema (R6), un «contenedor Docker de nginx» (R9), relación web-API sin protocolo (R2), relación API-base sin descripción (R1), una persona que llega a un componente (R4), una relación con un extremo que no existe (R3) y dos elementos sin ninguna relación (R8, dos veces). El modelo corregido tiene 7 relaciones en el nivel de contenedores.

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- El caso modela un componente, el controlador de expedientes, para mostrar la regla de que una persona no llega a un componente sin pasar por su contenedor. ([SE-P51-C005](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c005-c4-y-uml-del-contexto-al-despliegue/README.md))

## Relación con otros conceptos

- **Prerrequisito:** ninguno declarado en las clases.
- **Ver también:** [Contenedor](./contenedor.md), [Interfaz](../i/interfaz.md), [Responsabilidad](../r/responsabilidad.md), [Capacidad](./capacidad.md), [Diagrama de estados](../d/diagrama-de-estados.md), [Diagrama de secuencia](../d/diagrama-de-secuencia.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P00-C001 — Software, sistemas y productos: fronteras de la disciplina](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c001-software-sistemas-y-productos-fronteras-de-la-disciplina/README.md) — [Parte 00](../../../classes/part-00-ingenieria-de-software-como-profesion/README.md), Ingeniería de software como profesión.
- [SE-P51-C005 — C4 y UML: del contexto al despliegue](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c005-c4-y-uml-del-contexto-al-despliegue/README.md) — [Parte 51](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/README.md), Arquitectura empresarial y de soluciones.

**También se usa en** (191 clases más lo mencionan; las que más):

[SE-P35-C001](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c001-calidad-por-riesgo-y-proposito-de-las-pruebas/README.md), [SE-P23-C002](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c002-webassembly-en-servidor-y-borde-component-model/README.md), [SE-P35-C012](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c012-proyecto-estrategia-ejecutable-por-riesgo/README.md), [SE-P27-C001](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c001-drivers-restricciones-y-atributos-de-arquitectura/README.md), [SE-P27-C011](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c011-taller-revisar-una-arquitectura-contra-escenarios/README.md), [SE-P39-C004](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c004-sbom-procedencia-y-atestaciones/README.md), [SE-P27-C002](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c002-vistas-logica-runtime-datos-y-despliegue/README.md), [SE-P37-C001](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c001-riesgo-peligro-y-seguridad-funcional-hara-fmea-fta-y-stpa/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md), [WhatsApp](../../../casos/exito/whatsapp.md), [Uber](../../../casos/exito/uber.md), [Mercado Libre](../../../casos/exito/mercado-libre.md), [Amazon](../../../casos/exito/amazon.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Compliance Engineer](./compliance-engineer.md) · [Componente fuertemente conexo →](./componente-fuertemente-conexo.md)
