# Retiro

[↑ Glosario](../../README.md) · [← Retirar del reparto](./retirar-del-reparto.md) · [Retorno →](./retorno.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 00](../../../classes/part-00-ingenieria-de-software-como-profesion/README.md)

## Definición

El **retiro** es la eliminación controlada de una capacidad, de sus dependencias y de sus datos ([SE-P00-C003](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md)). Es la última etapa del ciclo de vida del software, no un apagado. [SE-P01-C005](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c005-cpu-instrucciones-registros-y-ciclos-de-ejecucion/README.md) usa el término en arquitectura de procesadores con otro sentido, el compromiso de los resultados de una instrucción al estado arquitectónico; esa acepción es distinta y no se trata aquí.

## Por qué importa

Un sistema que se apaga sin plan deja consumidores rotos, datos huérfanos, credenciales vivas y obligaciones sin cumplir. Pensar el retiro desde el diseño tiene un efecto inverso: [SE-P00-C003](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md) señala que una dificultad de retiro revela una decisión de diseño pendiente y devuelve a la concepción el criterio de no construir y la exportabilidad.

## Cómo funciona

[SE-P00-C003](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md) trata el ciclo de vida con bucles, no como cascada: la operación informa nuevos requisitos y el retiro reabre decisiones. El error típico es entender «retiro» como apagar infraestructura; omite consumidores y obligaciones. Un retiro completo:

- **inventaría** dependencias, datos, accesos y comunicación;
- **avisa** a quienes dependen, con alternativa y plazo (véase *obsolescencia*);
- **decide la conservación** de los datos (qué se exporta, qué se borra, qué se retiene por obligación);
- **revoca** credenciales y accesos;
- **deja evidencia de cierre**.

Cada función involucrada tiene su rol: en el cambio de proveedor de correo de [SE-P00-C003](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md), producto define la experiencia, ingeniería adapta el contrato, seguridad revisa secretos, soporte comunica, operaciones observa y legal decide la conservación; el retiro revoca las credenciales antiguas.

## Ejemplo

Lista de cierre para retirar un servicio de avisos:

```text
[ ] consumidores identificados y avisados (fecha de corte: 2026-06-30)
[ ] datos exportados / eliminados según política de retención
[ ] credenciales y secretos revocados
[ ] registros DNS, colas y alertas eliminados
[ ] documentación marcada como retirada, con enlace a la alternativa
```

## Errores y confusiones comunes

- **El ciclo termina en despliegue.** Causa: se definió entrega como final del producto; corrección: añadir operación, evolución, conservación y retiro con responsables ([SE-P00-C003](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md)).
- **Retiro equivale a apagar infraestructura.** Causa: se omitieron consumidores y obligaciones; corrección: inventariar dependencias, datos, accesos, comunicación y evidencia de cierre ([SE-P00-C003](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md)).
- **Borrar datos sin decidir la conservación.** Puede incumplir una obligación o perder información necesaria.

## Límites y cuándo no aplica

En prototipos y software desechable, el retiro se reduce a borrar. Las obligaciones de conservación dependen de la jurisdicción y del dominio; la decisión corresponde a quien tiene autoridad, no al equipo técnico solo. Y retirar no es lo mismo que migrar: la migración mantiene la capacidad en otro lugar.

## Relación con otros conceptos

- **Prerrequisito:** [Capacidad](../c/capacidad.md).
- **Ver también:** [Compromiso](../c/compromiso.md), [Dependencia](../d/dependencia.md), [Estado](../e/estado.md), [Resultado](./resultado.md), [Excepción](../e/excepcion.md), [Instrucción](../i/instruccion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P00-C003 — Ciclo de vida completo y responsabilidades profesionales](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c003-ciclo-de-vida-completo-y-responsabilidades-profesionales/README.md) — [Parte 00](../../../classes/part-00-ingenieria-de-software-como-profesion/README.md), Ingeniería de software como profesión.
- [SE-P01-C005 — CPU, instrucciones, registros y ciclos de ejecución](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c005-cpu-instrucciones-registros-y-ciclos-de-ejecucion/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.

**También se usa en** (31 clases más lo mencionan; las que más):

[SE-P51-C008](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c008-as-is-to-be-brechas-y-arquitecturas-de-transicion/README.md), [SE-P43-C009](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c009-retiro-archivado-y-disposicion-de-sistemas/README.md), [SE-P40-C005](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c005-entrega-y-despliegue-continuos/README.md), [SE-P28-C010](../../../classes/part-28-estilos-arquitectonicos/se-p28-c010-evolucion-y-migracion-entre-estilos/README.md), [SE-P34-C006](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c006-planes-derechos-de-uso-y-banderas-de-funcionalidad/README.md), [SE-P43-C010](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c010-economia-de-reescribir-frente-a-evolucionar/README.md), [SE-P30-C006](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c006-contratos-de-datos-y-evolucion-de-esquemas/README.md), [SE-P30-C007](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c007-linaje-catalogo-y-metadatos/README.md).

**Aparece en los casos de estudio:** [Spotify](../../../casos/exito/spotify.md), [Knight Capital](../../../casos/fallo/knight-capital.md), [Caída global de Meta](../../../casos/fallo/meta-2021.md), [Post Office Horizon](../../../casos/fallo/post-office-horizon.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Las fuentes de este concepto están en las clases enlazadas (sección «Fuentes» de cada clase).

---

[↑ Glosario](../../README.md) · [← Retirar del reparto](./retirar-del-reparto.md) · [Retorno →](./retorno.md)
