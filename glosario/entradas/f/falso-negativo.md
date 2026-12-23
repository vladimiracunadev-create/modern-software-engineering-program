# Falso negativo

[↑ Glosario](../../README.md) · [← Falsificación de solicitudes del lado del servidor](./falsificacion-de-solicitudes-del-lado-del-servidor.md) · [Falso pase →](./falso-pase.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 34](../../../classes/part-34-saas-y-plataformas-de-producto/README.md)

## Definición

Defecto que ninguna prueba detecta.

Definición de trabajo de [SE-P34-C012 — Taller y proyecto integrador: producto SaaS mínimo con evidencia](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c012-taller-y-proyecto-integrador-producto-saas-minimo-con-evidencia/README.md).

## Por qué importa

La clase donde se define, [SE-P34-C012 — Taller y proyecto integrador: producto SaaS mínimo con evidencia](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c012-taller-y-proyecto-integrador-producto-saas-minimo-con-evidencia/README.md), existe con este propósito: la clase existe para que demuestres, con un producto pequeño y con evidencia que otra persona pueda repetir, que sabes sostener las invariantes que hacen sostenible a un SaaS: que un cliente no vea ni degrade a otro, que dar de alta sea repetible, que el estado de la suscripción y el uso medido sean exactos, que los derechos se hagan cumplir donde ocurre la operación, que el dinero deje un libro que cuadra y que la promesa de servicio se pueda medir.

## Cómo funciona

[SE-P34-C012 — Taller y proyecto integrador: producto SaaS mínimo con evidencia](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c012-taller-y-proyecto-integrador-producto-saas-minimo-con-evidencia/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: consulta la clase para el mecanismo completo.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P34-C012 — Taller y proyecto integrador: producto SaaS mínimo con evidencia](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c012-taller-y-proyecto-integrador-producto-saas-minimo-con-evidencia/README.md):

*Escenario ilustrativo: las cifras y los resultados de este ejemplo son supuestos de la narración, no mediciones.*

## Errores y confusiones comunes

Las clases no registran errores específicos de este término.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P34-C012 — Taller y proyecto integrador: producto SaaS mínimo con evidencia](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c012-taller-y-proyecto-integrador-producto-saas-minimo-con-evidencia/README.md)) son: El taller usa un producto mínimo en memoria con seis defectos elegidos por el autor, sqlite3, hilos reales y datos sintéticos; no incluye red, identidad, un procesador de pagos ni un despliegue, y la matriz no certifica ningún producto. Con esta clase se cierra la [Parte 34](../../../classes/part-34-saas-y-plataformas-de-producto/README.md).

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P34-C001](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c001-que-hace-distinto-a-un-producto-saas/README.md), [SE-P34-C011](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c011-sla-por-nivel-soporte-y-operacion-del-producto/README.md), [SE-P35-C001](../../../classes/part-35-estrategia-y-tecnicas-de-prueba/se-p35-c001-calidad-por-riesgo-y-proposito-de-las-pruebas/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Defecto sembrado](../d/defecto-sembrado.md), [Expediente](../e/expediente.md), [Falso positivo](./falso-positivo.md), [Invariante](../i/invariante.md), [Matriz defecto por prueba](../m/matriz-defecto-por-prueba.md), [Red de seguridad](../r/red-de-seguridad.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P34-C012 — Taller y proyecto integrador: producto SaaS mínimo con evidencia](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c012-taller-y-proyecto-integrador-producto-saas-minimo-con-evidencia/README.md) — [Parte 34](../../../classes/part-34-saas-y-plataformas-de-producto/README.md), SaaS y plataformas de producto.

**También se usa en** (24 clases más lo mencionan; las que más):

[SE-P07-C009](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c009-indices-probabilisticas-y-estructuras-persistentes/README.md), [SE-P12-C011](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c011-taller-reparar-requisitos-no-verificables/README.md), [SE-P26-C012](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c012-proyecto-catalogo-de-patrones-de-un-sistema-real/README.md), [SE-P10-C001](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c001-problemas-sintomas-necesidades-y-oportunidades/README.md), [SE-P13-C011](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c011-taller-convertir-intencion-en-contrato-comprobable/README.md), [SE-P04-C001](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c001-descomposicion-abstraccion-y-reconocimiento-de-patrones/README.md), [SE-P04-C002](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c002-logica-proposicional-predicados-e-inferencia/README.md), [SE-P04-C003](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c003-conjuntos-relaciones-funciones-y-grafos/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Falsificación de solicitudes del lado del servidor](./falsificacion-de-solicitudes-del-lado-del-servidor.md) · [Falso pase →](./falso-pase.md)
