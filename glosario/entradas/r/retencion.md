# Retención

[↑ Glosario](../../README.md) · [← Retardo de replicación](./retardo-de-replicacion.md) · [Retención bruta y neta →](./retencion-bruta-y-neta.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md)

## Definición

La **retención** es el plazo durante el cual se conserva cada tipo de dato ([SE-P29-C010](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md)). El programa lo usa con matices cercanos: plazo máximo de conservación ([SE-P30-C009](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c009-gobierno-privacidad-y-retencion-de-datos/README.md)), plazo con su costo en TB-mes ([SE-P30-C010](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c010-costos-y-operacion-de-plataformas-de-datos/README.md)), tiempo con su fundamento ([SE-P43-C009](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c009-retiro-archivado-y-disposicion-de-sistemas/README.md)) y, en construcción y releases, la política que decide qué artefactos se conservan y cuánto tiempo ([SE-P39-C002](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c002-artefactos-repositorios-y-promocion/README.md)).

## Por qué importa

Conservar datos para siempre «por si acaso» tiene costos: almacenamiento, riesgo en una filtración y a veces falta de base legal para seguir guardándolos. Borrar demasiado pronto destruye lo que debía conservarse. La decisión que cambia es que el plazo de cada tipo de dato se fija con una justificación, no por inercia.

## Cómo funciona

[SE-P29-C010](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md) fija cuatro reglas:

1. El plazo depende de la **finalidad** y de las **obligaciones aplicables**, y lo decide la institución con asesoría, no el equipo técnico solo.
2. Una retención sin ejecución es un deseo: hace falta un **trabajo programado de purga**, una **medida de cuánto hay vencido** y un plazo para cada copia.
3. Un registro de accesos conservado «por si acaso» crece sin límite, aumenta el daño de una filtración y puede dejar de tener base para conservarse.
4. El plazo también cubre los **respaldos**: una copia con datos vencidos los conserva hasta que ella misma expira.

[SE-P43-C009](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c009-retiro-archivado-y-disposicion-de-sistemas/README.md) añade matiz de modernización: un corte único de retención borra actas que debían conservarse; la corrección son reglas por tipo con fundamento y retención legal, y una tabla de retención con proceso de borrado verificado. [SE-P30-C010](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c010-costos-y-operacion-de-plataformas-de-datos/README.md) pone el costo (TB-mes) como parte de la decisión, y [SE-P39-C002](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c002-artefactos-repositorios-y-promocion/README.md) aplica la idea a artefactos: la retención de los artefactos se justifica con la profundidad de los retrocesos que se quieran poder hacer.

Lo que se compra con retención es frente a la compactación: retener descarta por antigüedad, compactar conserva el último valor por clave.

## Ejemplo

La tabla de eventos crece sin parar porque nadie purga. Se define: eventos de depuración, 30 días; registros de acceso, un plazo fijado con asesoría; actas, retención legal. Un trabajo programado borra lo vencido, mide cuánto queda fuera de plazo y alerta si crece. Los respaldos tienen su propio plazo para que los datos vencidos no sobrevivan en ellos. Aplicación de [SE-P29-C010](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md).

## Errores y confusiones comunes

- **La tabla de eventos crece sin parar**: retención sin purga programada; se corrige con un trabajo de purga y medida de lo vencido.
- **Se borran actas que debían conservarse**: corte único de retención; se corrige con reglas por tipo con fundamento.
- **Se guardan datos personales de hace diez años**: no hay retención ni disposición.
- **Olvidar las copias**: el dato vencido sigue vivo en los respaldos.

## Límites y cuándo no aplica

Los plazos concretos son decisiones de cada institución y de la normativa que le aplique; las clases no fijan cifras generales. Retención y borrado deben coordinarse con las obligaciones de conservación (legales o contractuales), que pueden pedir lo contrario de reducir. En un entorno desechable de pruebas sin datos reales, la política formal es innecesaria.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P29-C001](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c001-modelado-conceptual-logico-y-fisico/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Artefacto](../a/artefacto.md), [Costo](../c/costo.md), [Plazo](../p/plazo.md), [Registro](./registro.md), [Ciclo](../c/ciclo.md), [Consulta recursiva](../c/consulta-recursiva.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P29-C002 — Relacional, documental, clave-valor, grafos y series](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c002-relacional-documental-clave-valor-grafos-y-series/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.
- [SE-P29-C010 — Privacidad, retención y ciclo de vida del dato](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c010-privacidad-retencion-y-ciclo-de-vida-del-dato/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.
- [SE-P30-C009 — Gobierno, privacidad y retención de datos](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c009-gobierno-privacidad-y-retencion-de-datos/README.md) — [Parte 30](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/README.md), Ingeniería de datos y plataformas de datos.
- [SE-P30-C010 — Costos y operación de plataformas de datos](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c010-costos-y-operacion-de-plataformas-de-datos/README.md) — [Parte 30](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/README.md), Ingeniería de datos y plataformas de datos.
- [SE-P34-C001 — Qué hace distinto a un producto SaaS](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c001-que-hace-distinto-a-un-producto-saas/README.md) — [Parte 34](../../../classes/part-34-saas-y-plataformas-de-producto/README.md), SaaS y plataformas de producto.
- [SE-P39-C002 — Artefactos, repositorios y promoción](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c002-artefactos-repositorios-y-promocion/README.md) — [Parte 39](../../../classes/part-39-build-release-y-cadena-de-suministro/README.md), Build, release y cadena de suministro.
- [SE-P41-C002 — Logs estructurados y correlación](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c002-logs-estructurados-y-correlacion/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.
- [SE-P41-C012 — Costo y capacidad de la observabilidad](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-costo-y-capacidad-de-la-observabilidad/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.
- [SE-P43-C009 — Retiro, archivado y disposición de sistemas](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c009-retiro-archivado-y-disposicion-de-sistemas/README.md) — [Parte 43](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/README.md), Mantenimiento y modernización legacy.

**También se usa en** (94 clases más lo mencionan; las que más):

[SE-P11-C004](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c004-metricas-de-adopcion-retencion-y-tarea-util/README.md), [SE-P12-C008](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c008-requisitos-regulatorios-de-datos-y-seguridad/README.md), [SE-P31-C003](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c003-brokers-colas-topics-y-logs-distribuidos/README.md), [SE-P29-C016](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c016-proyecto-capa-de-datos-recuperable/README.md), [SE-P32-C008](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c008-idempotencia-y-procesamiento-distribuido/README.md), [SE-P30-C012](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c012-proyecto-plataforma-de-datos-minima-gobernada/README.md), [SE-P29-C013](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c013-series-temporales-y-busqueda/README.md), [SE-P10-C009](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c009-etica-del-descubrimiento-y-proteccion-de-participantes/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md), [WhatsApp](../../../casos/exito/whatsapp.md), [Spotify](../../../casos/exito/spotify.md), [Stripe](../../../casos/exito/stripe.md), [Slack](../../../casos/exito/slack.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Reglamento (UE) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj) — principios de minimización, limitación del plazo y supresión; autoridad: texto oficial de la Unión Europea.
- [NIST SP 800-88 Rev. 1](https://csrc.nist.gov/pubs/sp/800/88/r1/final) — saneamiento de medios; autoridad: NIST.
- [SQLite: PRAGMA](https://www.sqlite.org/pragma.html) — `secure_delete`; autoridad: documentación oficial de SQLite.
- [SQLite: VACUUM](https://www.sqlite.org/lang_vacuum.html) — reconstrucción del archivo; autoridad: documentación oficial de SQLite.
- [Sweeney, «k-anonymity»](https://doi.org/10.1142/S0218488502001648) — k-anonimato; autoridad: artículo original (2002).

---

[↑ Glosario](../../README.md) · [← Retardo de replicación](./retardo-de-replicacion.md) · [Retención bruta y neta →](./retencion-bruta-y-neta.md)
