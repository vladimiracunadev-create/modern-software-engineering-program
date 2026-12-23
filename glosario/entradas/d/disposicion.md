# Disposición

[↑ Glosario](../../README.md) · [← Disponibilidad en cadena](./disponibilidad-en-cadena.md) · [Disposición a pagar →](./disposicion-a-pagar.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** G — Operación, evolución y liderazgo · **Primera aparición:** [Parte 43](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/README.md)

## Definición

Conjunto de acciones finales sobre datos y soportes (borrado, destrucción, saneamiento) cuando ya no se necesitan.

Definición de trabajo de [SE-P43-C009 — Retiro, archivado y disposición de sistemas](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c009-retiro-archivado-y-disposicion-de-sistemas/README.md).

## Por qué importa

En [SE-P43-C009 — Retiro, archivado y disposición de sistemas](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c009-retiro-archivado-y-disposicion-de-sistemas/README.md), el tema «Retención y disposición» importa porque conservar demasiado y borrar demasiado pronto son riesgos opuestos.

## Cómo funciona

Según [SE-P43-C009 — Retiro, archivado y disposición de sistemas](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c009-retiro-archivado-y-disposicion-de-sistemas/README.md):

La retención responde cuánto tiempo se guarda cada tipo de dato y por qué. Hay obligaciones de **conservar** (actas académicas, registros contables) y de **no conservar más de lo necesario** (datos personales sin finalidad vigente), y ambas pueden aplicarse a la misma base. Una regla única («borrar lo que tenga más de cinco años») viola alguna de las dos para casi todos los tipos. La regla correcta es **por tipo de dato**, con un plazo y un fundamento, y con una excepción para la **retención legal** (un registro bajo litigio o auditoría no se borra aunque venza su plazo).

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P43-C009 — Retiro, archivado y disposición de sistemas](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c009-retiro-archivado-y-disposicion-de-sistemas/README.md):

Escenario hipotético, construido para la clase y sin datos reales. El equipo hace el inventario de consumidores del módulo: 11 aplicaciones, 3 informes programados y, tras preguntar a las áreas, dos consultas manuales (una anual de finanzas y otra trimestral de la coordinación académica). Fija una ventana de observación de 400 días, desactiva la lectura por etapas con aviso y mantiene el sistema apagado pero restaurable durante noventa días.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **Se guardan datos personales de hace diez años** — causa: no hay retención ni disposición. Corrección: tabla de retención y proceso de borrado verificado. ([SE-P43-C009](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c009-retiro-archivado-y-disposicion-de-sistemas/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- La **disposición** es lo que se hace al final: borrar de los sistemas, destruir copias y sanear los soportes de forma que los datos no se puedan recuperar, según un nivel proporcional a la sensibilidad. ([SE-P43-C009](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c009-retiro-archivado-y-disposicion-de-sistemas/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P43-C008](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c008-compatibilidad-coexistencia-y-doble-escritura/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Conjunto](../c/conjunto.md), [Sobre](../s/sobre.md), [Periodicidad](../p/periodicidad.md), [Retención](../r/retencion.md), [Retención legal](../r/retencion-legal.md), [Suma de verificación](../s/suma-de-verificacion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P43-C009 — Retiro, archivado y disposición de sistemas](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c009-retiro-archivado-y-disposicion-de-sistemas/README.md) — [Parte 43](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/README.md), Mantenimiento y modernización legacy.

**También se usa en** (12 clases más lo mencionan; las que más):

[SE-P34-C007](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c007-precios-empaquetado-y-limites-por-plan/README.md), [SE-P43-C010](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c010-economia-de-reescribir-frente-a-evolucionar/README.md), [SE-P43-C008](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c008-compatibilidad-coexistencia-y-doble-escritura/README.md), [SE-P01-C006](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c006-memoria-caches-almacenamiento-y-jerarquias/README.md), [SE-P02-C001](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c001-windows-linux-macos-y-sus-modelos-operativos/README.md), [SE-P14-C005](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c005-accesibilidad-perceptible-operable-y-comprensible/README.md), [SE-P19-C001](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c001-plataforma-web-html-semantico-y-css/README.md), [SE-P26-C006](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c006-repository-unit-of-work-y-active-record/README.md).

**Aparece en los casos de estudio:** [Knight Capital](../../../casos/fallo/knight-capital.md), [Quibi](../../../casos/fallo/quibi.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [NIST SP 800-88 Rev. 1](https://csrc.nist.gov/pubs/sp/800/88/r1/final) — saneamiento de medios; autoridad: NIST.
- [Reglamento (UE) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj) — limitación del plazo de conservación; autoridad: Unión Europea (no es asesoría legal).
- [CCSDS 650.0-B-2, OAIS](https://public.ccsds.org/Pubs/650x0m2.pdf) — modelo de referencia de archivo a largo plazo; autoridad: CCSDS.
- [Library of Congress: Recommended Formats Statement](https://www.loc.gov/preservation/resources/rfs/) — criterios de formatos para preservación; autoridad: Library of Congress.
- [Python: sqlite3](https://docs.python.org/3/library/sqlite3.html) — base embebida usada como formato de archivo; autoridad: documentación de Python.

---

[↑ Glosario](../../README.md) · [← Disponibilidad en cadena](./disponibilidad-en-cadena.md) · [Disposición a pagar →](./disposicion-a-pagar.md)
