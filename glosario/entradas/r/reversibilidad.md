# Reversibilidad

[↑ Glosario](../../README.md) · [← Reverse proxy](./reverse-proxy.md) · [Reversión automática →](./reversion-automatica.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 00](../../../classes/part-00-ingenieria-de-software-como-profesion/README.md)

## Definición

La **reversibilidad** es una estimación de lo que cuesta deshacer una decisión ([SE-P28-C012](../../../classes/part-28-estilos-arquitectonicos/se-p28-c012-proyecto-decision-arquitectonica-defendida-con-adr/README.md)). [SE-P27-C009](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c009-trade-offs-adr-y-evaluacion-de-alternativas/README.md) la expresa como coste y plazo de volver atrás; [SE-P48-C006](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c006-sandboxes-reversibilidad-y-control-de-dano/README.md), como la posibilidad de volver al estado anterior; [SE-P02-C008](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c008-instalacion-de-software-y-gestores-de-paquetes-del-sistema/README.md), como la capacidad *demostrada* de retirar cambios o volver a un estado definido. [SE-P28-C012](../../../classes/part-28-estilos-arquitectonicos/se-p28-c012-proyecto-decision-arquitectonica-defendida-con-adr/README.md) insiste en que no es un adjetivo: es una estimación, con magnitud.

## Por qué importa

Decide cuánto cuidado merece un cambio. Una decisión barata de deshacer se toma rápido y se corrige después; una cara o imposible exige análisis, pruebas y aprobaciones antes. Con agentes que actúan ([SE-P48-C006](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c006-sandboxes-reversibilidad-y-control-de-dano/README.md), [SE-P49-C001](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c001-workflows-frente-a-agentes-cuando-no-usar-un-agente/README.md)), la reversibilidad de una acción es el criterio principal para permitirla sin confirmación.

## Cómo funciona

Se estima por tres elementos: qué hace falta para volver (una copia, un *commit*, una migración inversa), cuánto cuesta en tiempo y trabajo, y qué se pierde en el camino. [SE-P48-C006](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c006-sandboxes-reversibilidad-y-control-de-dano/README.md) la clasifica en tres niveles: se puede deshacer con una copia o un *commit*; se puede deshacer con esfuerzo; no se puede deshacer.

En migraciones de datos ([SE-P29-C006](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c006-migraciones-compatibles-y-evolucion-de-esquema/README.md)), una migración tiene un `up` y, por convención, un `down`; pero el `down` restaura la **estructura**, no necesariamente los **datos**: si el `up` quitó una columna, el `down` puede volver a crearla vacía. Hay operaciones totalmente reversibles (renombrar), parcialmente (convertir un decimal a entero pierde la parte decimal) y no reversibles (quitar datos). Declarar cuál es cada una, con una prueba de ida y vuelta sobre datos de ejemplo, es más honesto que escribir un `down` por rutina y presentarlo como garantía.

## Ejemplo

Para desplegar un cambio incompatible en un esquema, [SE-P29-C006](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c006-migraciones-compatibles-y-evolucion-de-esquema/README.md) aplica *expandir, migrar y contraer* en despliegues separados: primero se añade lo nuevo (reversible), luego se migran datos (reversible mientras lo viejo exista) y, mucho después, se elimina lo viejo (irreversible, con aprobación). Ilustración:

```text
1. expandir:  ADD COLUMN correo_nuevo        (reversible: DROP COLUMN)
2. migrar:    copiar y validar datos         (reversible: se conserva la columna vieja)
3. contraer:  DROP COLUMN correo_viejo       (irreversible: respaldo y segunda aprobación)
```

## Errores y confusiones comunes

- **Errores en las instancias viejas durante un despliegue.** Causa: cambio incompatible en un solo paso; corrección: expandir, migrar y contraer en despliegues separados ([SE-P29-C006](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c006-migraciones-compatibles-y-evolucion-de-esquema/README.md)).
- **El panel se congela al migrar.** Causa: actualización de muchas filas en una transacción; corrección: relleno por lotes idempotente y reanudable ([SE-P29-C006](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c006-migraciones-compatibles-y-evolucion-de-esquema/README.md)).
- **Un `down` escrito por rutina presentado como garantía.** Restaura estructura, no datos.

## Límites y cuándo no aplica

La reversibilidad se estima, no se mide con certeza: depende del estado y de lo que haya ocurrido después del cambio. Los efectos externos (correos enviados, cobros, datos leídos por terceros) no se revierten con un retroceso técnico. Y el coste de preservar reversibilidad (mantener lo viejo) es un precio real que hay que sopesar.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P00-C006](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c006-evidencia-incertidumbre-y-pensamiento-critico-en-ingenieria/README.md), [SE-P00-C007](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c007-calidad-interna-externa-y-calidad-en-uso/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Capacidad](../c/capacidad.md), [Estado](../e/estado.md), [Plazo](../p/plazo.md), [Alcance](../a/alcance.md), [Contingencia](../c/contingencia.md), [Dependencia](../d/dependencia.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P00-C008 — Restricciones, riesgos y compromisos entre atributos](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c008-restricciones-riesgos-y-compromisos-entre-atributos/README.md) — [Parte 00](../../../classes/part-00-ingenieria-de-software-como-profesion/README.md), Ingeniería de software como profesión.
- [SE-P02-C008 — Instalación de software y gestores de paquetes del sistema](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c008-instalacion-de-software-y-gestores-de-paquetes-del-sistema/README.md) — [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md), Sistemas operativos, terminal y automatización base.
- [SE-P27-C009 — Trade-offs, ADR y evaluación de alternativas](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c009-trade-offs-adr-y-evaluacion-de-alternativas/README.md) — [Parte 27](../../../classes/part-27-arquitectura-de-software-y-dominio/README.md), Arquitectura de software y dominio.
- [SE-P28-C012 — Proyecto: decisión arquitectónica defendida con ADR](../../../classes/part-28-estilos-arquitectonicos/se-p28-c012-proyecto-decision-arquitectonica-defendida-con-adr/README.md) — [Parte 28](../../../classes/part-28-estilos-arquitectonicos/README.md), Estilos arquitectónicos.
- [SE-P29-C006 — Migraciones compatibles y evolución de esquema](../../../classes/part-29-datos-persistencia-y-recuperacion/se-p29-c006-migraciones-compatibles-y-evolucion-de-esquema/README.md) — [Parte 29](../../../classes/part-29-datos-persistencia-y-recuperacion/README.md), Datos, persistencia y recuperación.
- [SE-P46-C012 — Proyecto: cambio real con trazabilidad y revisión humana](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c012-proyecto-cambio-real-con-trazabilidad-y-revision-humana/README.md) — [Parte 46](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/README.md), Desarrollo de software asistido por IA.
- [SE-P48-C006 — Sandboxes, reversibilidad y control de daño](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c006-sandboxes-reversibilidad-y-control-de-dano/README.md) — [Parte 48](../../../classes/part-48-harness-y-agentic-engineering/README.md), Harness y agentic engineering.
- [SE-P49-C001 — Workflows frente a agentes: cuándo no usar un agente](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c001-workflows-frente-a-agentes-cuando-no-usar-un-agente/README.md) — [Parte 49](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/README.md), Patrones agénticos y sistemas con LLM.

**También se usa en** (24 clases más lo mencionan; las que más):

[SE-P47-C009](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c009-human-in-the-loop-aprobacion-y-acciones-reversibles/README.md), [SE-P11-C010](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c010-decisiones-reversibles-e-irreversibles/README.md), [SE-P43-C012](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c012-proyecto-migracion-incremental-reversible/README.md), [SE-P00-C004](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c004-etica-interes-publico-y-consecuencias-de-las-decisiones-tecnicas/README.md), [SE-P11-C012](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c012-proyecto-caso-de-viabilidad-tecnico-economica/README.md), [SE-P44-C006](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c006-gestion-de-riesgos-y-decisiones-ejecutivas/README.md), [SE-P47-C012](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c012-proyecto-final-producto-operable-construido-desde-spec/README.md), [SE-P00-C006](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c006-evidencia-incertidumbre-y-pensamiento-critico-en-ingenieria/README.md).

**Aparece en los casos de estudio:** [TSB Bank](../../../casos/fallo/tsb.md), [Quibi](../../../casos/fallo/quibi.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Fowler y Sadalage, «Evolutionary Database Design»](https://martinfowler.com/articles/evodb.html) — diseño evolutivo del esquema; autoridad: autores del artículo.
- [Fowler, «Parallel Change»](https://martinfowler.com/bliki/ParallelChange.html) — expandir, migrar y contraer; autoridad: autor del texto.
- [SQLite: ALTER TABLE](https://www.sqlite.org/lang_altertable.html) — cambios admitidos y reconstrucción; autoridad: documentación oficial de SQLite.
- [PostgreSQL: ALTER TABLE](https://www.postgresql.org/docs/current/sql-altertable.html) — bloqueos y reescrituras; autoridad: documentación oficial de PostgreSQL.
- [PostgreSQL: CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html) — creación concurrente de índices; autoridad: documentación oficial de PostgreSQL.

---

[↑ Glosario](../../README.md) · [← Reverse proxy](./reverse-proxy.md) · [Reversión automática →](./reversion-automatica.md)
