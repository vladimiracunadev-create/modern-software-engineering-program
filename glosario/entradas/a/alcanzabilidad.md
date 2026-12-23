# Alcanzabilidad

[↑ Glosario](../../README.md) · [← Alcance de un cambio](./alcance-de-un-cambio.md) · [Alerta de varias ventanas →](./alerta-de-varias-ventanas.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md)

## Definición

Propiedad de una vulnerabilidad cuyo código vulnerable puede ejecutarse desde la aplicación.

Definición de trabajo de [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P04-C003 — Conjuntos, relaciones, funciones y grafos](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c003-conjuntos-relaciones-funciones-y-grafos/README.md): Existencia de un camino entre vértices.

## Por qué importa

En [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md), el tema «Componentes vulnerables (A06)» importa porque el número de alertas cambia según se compare nombre, versión o alcanzabilidad.

## Cómo funciona

Según [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md):

La causa de la diferencia es que la dependencia transitiva queda fuera de la vista del equipo mientras no haya un inventario (un **SBOM**) que la liste. El límite: los avisos y las versiones son sintéticos y la alcanzabilidad se asigna al azar; en la práctica determinarla exige análisis del código, y una vulnerabilidad «no alcanzable» hoy puede serlo mañana tras un cambio.

Según [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md):

Puedes priorizarlo más bajo, no ignorarlo: la alcanzabilidad cambia con el código, y un aviso sin alcanzabilidad hoy puede alcanzarse mañana. Se registra la decisión y se revisa cuando cambia la dependencia o su uso.

## Ejemplo

Ejemplo de [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md) (sección «Preguntas frecuentes»):

Puedes priorizarlo más bajo, no ignorarlo: la alcanzabilidad cambia con el código, y un aviso sin alcanzabilidad hoy puede alcanzarse mañana. Se registra la decisión y se revisa cuando cambia la dependencia o su uso.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **El panel marca decenas de componentes sin importancia** — causa: comparación solo por nombre. Corrección: comparar versión y, si se puede, alcanzabilidad. ([SE-P38-C011](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- El límite: los avisos y las versiones son sintéticos y la alcanzabilidad se asigna al azar; en la práctica determinarla exige análisis del código, y una vulnerabilidad «no alcanzable» hoy puede serlo mañana tras un cambio. ([SE-P38-C011](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md))

## Relación con otros conceptos

- **Prerrequisito:** ninguno declarado en las clases.
- **Ver también:** [Propiedad](../p/propiedad.md), [Vulnerabilidad](../v/vulnerabilidad.md), [Archivo de bloqueo](./archivo-de-bloqueo.md), [Asignación masiva](./asignacion-masiva.md), [Caso de abuso](../c/caso-de-abuso.md), [Conjunto](../c/conjunto.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P04-C003 — Conjuntos, relaciones, funciones y grafos](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c003-conjuntos-relaciones-funciones-y-grafos/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.
- [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.

**También se usa en** (5 clases más lo mencionan; las que más):

[SE-P07-C005](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c005-grafos-y-recorridos/README.md), [SE-P39-C003](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c003-dependencias-directas-transitivas-y-vendorizacion/README.md), [SE-P01-C009](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c009-runtimes-maquinas-virtuales-y-recoleccion-de-basura/README.md), [SE-P19-C015](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c015-taller-construir-un-flujo-web-resiliente/README.md), [SE-P03-C003](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c003-ipv4-ipv6-subredes-rutas-y-nat/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [OWASP Top 10:2021](https://owasp.org/Top10/) — lista de diez categorías de riesgo de aplicaciones web y su metodología; autoridad: OWASP.
- [A01:2021 Broken Access Control](https://owasp.org/Top10/A01_2021-Broken_Access_Control/) — control de acceso roto: descripción, ejemplos y prevención; autoridad: OWASP.
- [A03:2021 Injection](https://owasp.org/Top10/A03_2021-Injection/) — inyección y consultas parametrizadas; autoridad: OWASP.
- [A05:2021 Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/) — configuración insegura; autoridad: OWASP.
- [A06:2021 Vulnerable and Outdated Components](https://owasp.org/Top10/A06_2021-Vulnerable_and_Outdated_Components/) — componentes vulnerables o desactualizados; autoridad: OWASP.

---

[↑ Glosario](../../README.md) · [← Alcance de un cambio](./alcance-de-un-cambio.md) · [Alerta de varias ventanas →](./alerta-de-varias-ventanas.md)
