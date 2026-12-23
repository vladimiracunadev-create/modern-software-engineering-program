# Ingeniería del caos

[↑ Glosario](../../README.md) · [← Ingeniería continua](./ingenieria-continua.md) · [Inmutabilidad →](./inmutabilidad.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** desarrollada · **Familia:** G — Operación, evolución y liderazgo · **Primera aparición:** [Parte 42](../../../classes/part-42-ingenieria-del-caos/README.md)

## Definición

La **ingeniería del caos** es la disciplina de experimentar sobre un sistema para ganar confianza en su capacidad de resistir condiciones turbulentas ([SE-P42-C003](../../../classes/part-42-ingenieria-del-caos/se-p42-c003-inyeccion-de-fallos-de-red-latencia-y-dependencias/README.md), que toma la definición oficial del campo y subraya la palabra «confianza»).

## Por qué importa

Un sistema declarado resiliente en un documento no es un sistema probado resiliente. Los experimentos sacan a la luz debilidades antes de que lo haga una caída real.

## Cómo funciona

[SE-P42-C003](../../../classes/part-42-ingenieria-del-caos/se-p42-c003-inyeccion-de-fallos-de-red-latencia-y-dependencias/README.md) fija el vocabulario: una **falla** es un evento o condición que se aparta del funcionamiento normal (un proceso que cae, un disco que se detiene, una dependencia lenta); una **debilidad sistémica** es una propiedad que convierte esa falla en daño visible para las personas usuarias; un **experimento** es una intervención controlada que busca *refutar* una afirmación sobre esa propiedad. Esa afirmación es la hipótesis de estado estable, y el experimento se detiene con una condición de parada si el daño crece. Se inyectan fallas de red, latencia, dependencias y datos.

## Ejemplo

[SE-P42-C003](../../../classes/part-42-ingenieria-del-caos/se-p42-c003-inyeccion-de-fallos-de-red-latencia-y-dependencias/README.md) ejecuta tres experimentos con tiempo virtual y semillas fijas sobre el cliente de la API de entregas, mostrando que los reintentos sin protección amplifican la carga y que el cortacircuitos la contiene.

## Errores y confusiones comunes

- **Todo parece resiliente en el documento.** Se revisó la presencia de mecanismos, no su comportamiento; inyectar la falla que cada mecanismo dice cubrir.
- **El servicio no se recupera tras la falla.** Reintentos y cola mantienen la sobrecarga; cortacircuitos, descarte de carga o pausa con azar.
- **Confundirlo con romper cosas al azar.** Es un experimento con hipótesis, radio acotado y parada.

## Límites y cuándo no aplica

Los experimentos de la clase no se inyectaron en un sistema real. Ejecutarlos en producción exige observabilidad, radio de impacto acotado y capacidad de abortar.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P36-C006](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c006-timeouts-retries-backoff-y-jitter/README.md), [SE-P36-C007](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c007-circuit-breakers-bulkheads-y-degradacion/README.md), [SE-P41-C005](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c005-sli-slo-sla-y-presupuestos-de-error/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Capacidad](../c/capacidad.md), [Condición](../c/condicion.md), [Confianza](../c/confianza.md), [Sobre](../s/sobre.md), [Amplificación por reintentos](../a/amplificacion-por-reintentos.md), [Debilidad sistémica](../d/debilidad-sistemica.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P42-C003 — Inyección de fallos de red, latencia y dependencias](../../../classes/part-42-ingenieria-del-caos/se-p42-c003-inyeccion-de-fallos-de-red-latencia-y-dependencias/README.md) — [Parte 42](../../../classes/part-42-ingenieria-del-caos/README.md), Ingeniería del caos.

**También se usa en** (13 clases más lo mencionan; las que más):

[SE-P42-C009](../../../classes/part-42-ingenieria-del-caos/se-p42-c009-seguridad-y-gobernanza-de-los-experimentos-abortar-autorizar-y-registrar/README.md), [SE-P42-C001](../../../classes/part-42-ingenieria-del-caos/se-p42-c001-principios-de-la-ingenieria-del-caos-estado-estable-e-hipotesis/README.md), [SE-P42-C002](../../../classes/part-42-ingenieria-del-caos/se-p42-c002-disenar-experimentos-de-fallo-alcance-y-radio-de-impacto/README.md), [SE-P42-C010](../../../classes/part-42-ingenieria-del-caos/se-p42-c010-aprender-de-los-experimentos-hallazgos-metricas-y-mejora/README.md), [SE-P42-C005](../../../classes/part-42-ingenieria-del-caos/se-p42-c005-caos-en-kubernetes-y-en-plataformas-cloud/README.md), [SE-P42-C008](../../../classes/part-42-ingenieria-del-caos/se-p42-c008-caos-continuo-automatizacion-en-ci-cd-y-en-produccion/README.md), [SE-P32-C010](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c010-caos-controlado-y-pruebas-de-distribucion/README.md), [SE-P36-C011](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c011-taller-someter-un-sistema-a-presion-controlada/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md), [Ariane 5, vuelo 501](../../../casos/fallo/ariane-5-vuelo-501.md), [Boeing 737 MAX y MCAS](../../../casos/fallo/boeing-737-max-mcas.md), [Post Office Horizon](../../../casos/fallo/post-office-horizon.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Principles of Chaos Engineering](https://principlesofchaos.org/) — definición, pasos y principios avanzados; autoridad: documento vivo de la comunidad de ingeniería del caos.
- [Basiri et al., «Chaos Engineering»](https://arxiv.org/abs/1702.05843) — IEEE Software 33(3), 2016; autoridad: artículo revisado de ingenieros de Netflix.
- [Google SRE: Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/) — sobrecarga, reintentos y cascadas; autoridad: libro de ingeniería de confiabilidad de Google.
- [Google SRE: Handling Overload](https://sre.google/sre-book/handling-overload/) — descarte de carga y respuestas degradadas; autoridad: libro de ingeniería de confiabilidad de Google.
- [AWS Builders' Library: Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) — reintentos y pausa con azar; autoridad: biblioteca de ingeniería de Amazon Web Services.

---

[↑ Glosario](../../README.md) · [← Ingeniería continua](./ingenieria-continua.md) · [Inmutabilidad →](./inmutabilidad.md)
