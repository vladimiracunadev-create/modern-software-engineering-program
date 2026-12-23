# Comprobación de forma

[↑ Glosario](../../README.md) · [← Comprobación de calidad](./comprobacion-de-calidad.md) · [Comprobación inestable →](./comprobacion-inestable.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** C — Producto, requisitos y especificación · **Primera aparición:** [Parte 16](../../../classes/part-16-git-colaboracion-y-codigo-abierto/README.md)

## Definición

Una **comprobación de forma** es una verificación mecánica de una propiedad del paquete de un cambio que no depende del sentido del cambio: el formato del mensaje, el tamaño, la licencia, las firmas. Es el término de [SE-P16-C012](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c012-proyecto-contribucion-revisable-de-extremo-a-extremo/README.md), el proyecto de contribución revisable de extremo a extremo. Se opone a la revisión de fondo: la forma se puede automatizar; el sentido necesita a una persona.

## Por qué importa

Libera a la revisora de lo mecánico. Si el tamaño del PR, el formato de los commits o la cabecera de licencia los comprueba una máquina, la atención humana se dedica a lo que solo ella puede ver: si el cambio resuelve el problema y si es correcto. [SE-P16-C012](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c012-proyecto-contribucion-revisable-de-extremo-a-extremo/README.md) añade que estas comprobaciones deben ser independientes entre sí, para que un fallo señale una causa concreta.

## Cómo funciona

[SE-P16-C012](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c012-proyecto-contribucion-revisable-de-extremo-a-extremo/README.md) enumera doce comprobaciones de forma: mensajes convencionales; commits atómicos (≤ 6 archivos y ≤ 120 líneas); cada commit pasa las pruebas; las pruebas pasan en la punta; cabecera de licencia en archivos nuevos; issue enlazado; sin secretos; commits firmados; `Signed-off-by`; tamaño del PR (≤ 400 líneas); revisores de los propietarios pedidos; y «si cambia el código cambia una prueba».

Los umbrales son una decisión del equipo y deben revisarse con los casos que se escapan: si un cambio pequeño rompe algo que la regla no vio, se ajusta. La regla «si cambia el código cambia una prueba» es el ejemplo de cómo se acerca la forma al sentido sin entrar en él: no valora la prueba, solo exige que exista.

## Ejemplo

Una contribución a la plataforma de entregas pasa las doce comprobaciones: cada commit compila, el PR tiene 210 líneas, hay `Signed-off-by` e issue enlazado. Aun así, puede contener una prueba que afirma `True` y un cambio de una regla de negocio sin prueba real. Las comprobaciones de forma no lo ven; lo ve una lectura humana o una mutación que modifique el código y compruebe que alguna prueba falla.

## Errores y confusiones comunes

- **El validador pasa y el comportamiento es erróneo.** Una prueba vacía o débil; corrección de [SE-P16-C012](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c012-proyecto-contribucion-revisable-de-extremo-a-extremo/README.md): añadir una mutación o una lectura humana de las pruebas.
- **Una rama tiene un commit que no compila.** Se empujó un intermedio roto; reordenar la rama para que cada commit pase.
- **Tratar el verde como aprobación.** Las comprobaciones dicen que el paquete está bien formado, no que sea correcto.
- **Umbrales intocables.** Se fijan y no se revisan con lo que se escapa.

## Límites y cuándo no aplica

La forma no ve el sentido ([SE-P16-C012](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c012-proyecto-contribucion-revisable-de-extremo-a-extremo/README.md)): un test que afirma `True` las pasa todas, y un cambio de regla de negocio solo se detecta si una regla exige tocar una prueba. Al trasladar el paquete a otro tipo de contribución, como infraestructura como código o un conjunto de datos, algunas comprobaciones dejan de valer y otras hay que inventarlas; la clase propone justamente decidir cuáles siguen valiendo y qué queda para una persona.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P16-C001](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c001-modelo-de-objetos-y-areas-de-git/README.md), [SE-P16-C011](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c011-taller-rescatar-una-integracion-conflictiva/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Paquete](../p/paquete.md), [Propiedad](../p/propiedad.md), [Verificación](../v/verificacion.md), [Contribución revisable](./contribucion-revisable.md), [Mutación](../m/mutacion.md), [Signed-off-by](../s/signed-off-by.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P16-C012 — Proyecto: contribución revisable de extremo a extremo](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c012-proyecto-contribucion-revisable-de-extremo-a-extremo/README.md) — [Parte 16](../../../classes/part-16-git-colaboracion-y-codigo-abierto/README.md), Git, colaboración y código abierto.

**También se usa en** (6 clases más lo mencionan; las que más):

[SE-P19-C015](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c015-taller-construir-un-flujo-web-resiliente/README.md), [SE-P13-C012](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c012-proyecto-paquete-de-especificaciones-trazables/README.md), [SE-P17-C004](../../../classes/part-17-documentacion-y-conocimiento-tecnico/se-p17-c004-adrs-rfcs-y-registro-de-decisiones/README.md), [SE-P27-C009](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c009-trade-offs-adr-y-evaluacion-de-alternativas/README.md), [SE-P41-C007](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c007-runbooks-on-call-y-escalamiento/README.md), [SE-P41-C012](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c012-proyecto-operacion-observable-y-recuperable/README.md).

## Sinónimos y traducción

**Forma en inglés o término técnico original:** «Comprobaciones de forma».

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Pro Git: Contributing to a Project](https://git-scm.com/book/en/v2/Distributed-Git-Contributing-to-a-Project) — preparación de contribuciones; autoridad: Pro Git.
- [Developer Certificate of Origin](https://developercertificate.org/) — declaración de origen de un cambio; autoridad: Linux Foundation.
- [REUSE specification](https://reuse.software/spec/) — licencia y titularidad por archivo; autoridad: REUSE.
- [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/) — formato de mensajes; autoridad: especificación de la convención.
- [git-commit](https://git-scm.com/docs/git-commit) — firma y `--signoff`; autoridad: documentación de Git.

---

[↑ Glosario](../../README.md) · [← Comprobación de calidad](./comprobacion-de-calidad.md) · [Comprobación inestable →](./comprobacion-inestable.md)
