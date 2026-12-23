# Solape

[↑ Glosario](../../README.md) · [← Software Engineer](./software-engineer.md) · [Solicitud de cambio →](./solicitud-de-cambio.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** C — Producto, requisitos y especificación · **Primera aparición:** [Parte 16](../../../classes/part-16-git-colaboracion-y-codigo-abierto/README.md)

## Definición

Situación en que un defecto dispara varias comprobaciones porque tiene varios síntomas.

Definición de trabajo de [SE-P16-C012 — Proyecto: contribución revisable de extremo a extremo](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c012-proyecto-contribucion-revisable-de-extremo-a-extremo/README.md).

## Por qué importa

En [SE-P16-C012 — Proyecto: contribución revisable de extremo a extremo](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c012-proyecto-contribucion-revisable-de-extremo-a-extremo/README.md), el tema «Solapes entre comprobaciones» importa porque dos alarmas por una causa no son redundancia sino dos síntomas.

## Cómo funciona

Según [SE-P16-C012 — Proyecto: contribución revisable de extremo a extremo](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c012-proyecto-contribucion-revisable-de-extremo-a-extremo/README.md):

Un defecto puede disparar varias comprobaciones porque tiene varios síntomas: una prueba que falla en la punta rompe también el commit que la introdujo, y un PR de más de 400 líneas suele traer un commit demasiado grande. Los solapes no son una falla del validador; informan de que dos comprobaciones miran causas relacionadas. Lo preocupante son los defectos con cero alarmas.

## Ejemplo

Caso medido en la sección «Solapes entre comprobaciones» de [SE-P16-C012 — Proyecto: contribución revisable de extremo a extremo](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c012-proyecto-contribucion-revisable-de-extremo-a-extremo/README.md):

Un defecto puede disparar varias comprobaciones porque tiene varios síntomas: una prueba que falla en la punta rompe también el commit que la introdujo, y un PR de más de 400 líneas suele traer un commit demasiado grande. Los solapes no son una falla del validador; informan de que dos comprobaciones miran causas relacionadas. Lo preocupante son los defectos con cero alarmas.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P16-C012 — Proyecto: contribución revisable de extremo a extremo](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c012-proyecto-contribucion-revisable-de-extremo-a-extremo/README.md)) son:

- **El validador pasa y el comportamiento es erróneo** — causa: una prueba vacía o débil. Corrección: añadir una mutación o una lectura humana de las pruebas.
- **Una rama tiene un commit que no compila** — causa: se empujó un intermedio roto. Corrección: reordenar la rama para que cada commit pase las pruebas.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Los solapes no son una falla del validador; informan de que dos comprobaciones miran causas relacionadas. ([SE-P16-C012](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c012-proyecto-contribucion-revisable-de-extremo-a-extremo/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P16-C001](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c001-modelo-de-objetos-y-areas-de-git/README.md), [SE-P16-C011](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c011-taller-rescatar-una-integracion-conflictiva/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Defecto](../d/defecto.md), [Comprobación de forma](../c/comprobacion-de-forma.md), [Contribución revisable](../c/contribucion-revisable.md), [Mutación](../m/mutacion.md), [Signed-off-by](./signed-off-by.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P16-C012 — Proyecto: contribución revisable de extremo a extremo](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c012-proyecto-contribucion-revisable-de-extremo-a-extremo/README.md) — [Parte 16](../../../classes/part-16-git-colaboracion-y-codigo-abierto/README.md), Git, colaboración y código abierto.

**También se usa en** (11 clases más lo mencionan; las que más):

[SE-P18-C007](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c007-schedulers-workers-y-trabajos-por-lotes/README.md), [SE-P13-C001](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c001-especificacion-informal-semiformal-y-formal/README.md), [SE-P15-C005](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c005-estimacion-por-tamano-rango-y-evidencia-historica/README.md), [SE-P47-C006](../../../classes/part-47-spec-agentes-y-ciclo-de-vida-agentic/se-p47-c006-skills-plugins-hooks-y-entornos-aislados/README.md), [SE-P34-C012](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c012-taller-y-proyecto-integrador-producto-saas-minimo-con-evidencia/README.md), [SE-P41-C014](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c014-guardias-y-salud-del-equipo/README.md), [SE-P17-C010](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c010-documentacion-para-humanos-maquinas-y-llm/README.md), [SE-P07-C007](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c007-algoritmos-voraces-y-programacion-dinamica/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Pro Git: Contributing to a Project](https://git-scm.com/book/en/v2/Distributed-Git-Contributing-to-a-Project) — preparación de contribuciones; autoridad: Pro Git.
- [Developer Certificate of Origin](https://developercertificate.org/) — declaración de origen de un cambio; autoridad: Linux Foundation.
- [REUSE specification](https://reuse.software/spec/) — licencia y titularidad por archivo; autoridad: REUSE.
- [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/) — formato de mensajes; autoridad: especificación de la convención.
- [git-commit](https://git-scm.com/docs/git-commit) — firma y `--signoff`; autoridad: documentación de Git.

---

[↑ Glosario](../../README.md) · [← Software Engineer](./software-engineer.md) · [Solicitud de cambio →](./solicitud-de-cambio.md)
