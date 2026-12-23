# Infraestructura como código

[↑ Glosario](../../README.md) · [← Informe y decisión](./informe-y-decision.md) · [Infrastructure Architect →](./infrastructure-architect.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 33](../../../classes/part-33-cloud-plataforma-e-infraestructura/README.md)

## Definición

Práctica de describir la infraestructura en archivos versionados que una herramienta aplica de forma repetible.

Definición de trabajo de [SE-P33-C006 — Infraestructura como código y estado](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c006-infraestructura-como-codigo-y-estado/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P38-C013 — Seguridad en la nube](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c013-seguridad-en-la-nube/README.md): Declaración de la infraestructura en archivos revisables y desplegables.

## Por qué importa

La clase donde se define, [SE-P33-C006 — Infraestructura como código y estado](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c006-infraestructura-como-codigo-y-estado/README.md), existe con este propósito: la clase existe para que puedas declarar infraestructura como código y, sobre todo, entender el archivo que ese código necesita para funcionar: el estado.

## Cómo funciona

Según [SE-P38-C013 — Seguridad en la nube](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c013-seguridad-en-la-nube/README.md):

La configuración de una cuenta cambia varias veces al día. Declarar la infraestructura como código permite analizarla antes de desplegar (los mismos hallazgos de este análisis) y detectar la deriva comparando lo declarado con lo existente; las herramientas de gestión de postura hacen esta comparación de forma continua. La causa de la deriva son los cambios manuales de emergencia que nadie traslada al código. Un último mecanismo ata esta clase a `SE-P38-C011`: el servicio de metadatos de una máquina entrega credenciales temporales a quien pueda hacer una solicitud desde ella; una función que descarga una URL sin validar (SSRF) puede pedirlas, así que el rol de esa máquina debe tener el mínimo posible. El límite: el análisis de código declarado no ve lo que se creó fuera de él.

## Ejemplo

Caso medido en la sección «Postura continua, infraestructura como código y metadatos» de [SE-P38-C013 — Seguridad en la nube](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c013-seguridad-en-la-nube/README.md):

La configuración de una cuenta cambia varias veces al día. Declarar la infraestructura como código permite analizarla antes de desplegar (los mismos hallazgos de este análisis) y detectar la deriva comparando lo declarado con lo existente; las herramientas de gestión de postura hacen esta comparación de forma continua. La causa de la deriva son los cambios manuales de emergencia que nadie traslada al código.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P33-C006 — Infraestructura como código y estado](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c006-infraestructura-como-codigo-y-estado/README.md)) son:

- **Un apply revierte un arreglo de emergencia** — causa: deriva no incorporada al código. Corrección: revisar las acciones que el código no editó y decidir cada una.
- **Un recurso se crea dos veces o falla por duplicado** — causa: escritura del estado perdida. Corrección: almacén remoto con bloqueo y versión.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P33-C006 — Infraestructura como código y estado](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c006-infraestructura-como-codigo-y-estado/README.md)) son: Las definiciones son operativas para la plataforma de entregas. Cada herramienta usa estos términos con matices y debe contrastarse con la documentación primaria enlazada al final. Se ejecutaron tres experimentos sintéticos en Windows y Ubuntu (WSL2) con resultados idénticos. No se ejecutó ninguna herramienta de infraestructura ni se tocó un proveedor: el diferenciador, la enumeración y el planificador son modelos del autor, las duraciones y el grafo son sintéticos y no se modelaron límites de tasa ni reemplazos forzados. La siguiente clase mira dónde se aplica todo esto: cuentas, entornos y separación de responsabilidades.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P33-C005](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c005-redes-identidad-y-secretos-en-cloud/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Herramientas](../h/herramientas.md), [Práctica](../p/practica.md), [Versionado](../v/versionado.md), [Bloqueo de acceso público](../b/bloqueo-de-acceso-publico.md), [Bloqueo del estado](../b/bloqueo-del-estado.md), [Camino crítico](../c/camino-critico.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P33-C006 — Infraestructura como código y estado](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c006-infraestructura-como-codigo-y-estado/README.md) — [Parte 33](../../../classes/part-33-cloud-plataforma-e-infraestructura/README.md), Cloud, plataforma e infraestructura.
- [SE-P38-C013 — Seguridad en la nube](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c013-seguridad-en-la-nube/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.

**También se usa en** (10 clases más lo mencionan; las que más):

[SE-P40-C006](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c006-infraestructura-como-codigo-en-pipeline/README.md), [SE-P33-C005](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c005-redes-identidad-y-secretos-en-cloud/README.md), [SE-P33-C007](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c007-entornos-cuentas-y-separacion-de-responsabilidades/README.md), [SE-P40-C007](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c007-gitops-y-reconciliacion/README.md), [SE-P39-C012](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c012-proyecto-release-firmado-y-recuperable/README.md), [SE-P40-C005](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c005-entrega-y-despliegue-continuos/README.md), [SE-P16-C004](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c004-pull-requests-y-revision-basada-en-riesgo/README.md), [SE-P16-C012](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c012-proyecto-contribucion-revisable-de-extremo-a-extremo/README.md).

**Aparece en los casos de estudio:** [TSB Bank](../../../casos/fallo/tsb.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Terraform: estado](https://developer.hashicorp.com/terraform/language/state) — propósito del estado, datos sensibles y bloqueo; autoridad: documentación oficial de HashiCorp.
- [OpenTofu: documentación](https://opentofu.org/docs/) — bifurcación abierta con el mismo modelo declarativo; autoridad: proyecto OpenTofu.
- [Terraform: destroy](https://developer.hashicorp.com/terraform/cli/commands/destroy) — destrucción de los objetos gestionados; autoridad: documentación oficial de HashiCorp.
- [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) — operaciones como código; autoridad: documentación del proveedor.
- [Python: itertools](https://docs.python.org/3/library/itertools.html) — permutaciones usadas para enumerar intercalaciones; autoridad: documentación de Python.

---

[↑ Glosario](../../README.md) · [← Informe y decisión](./informe-y-decision.md) · [Infrastructure Architect →](./infrastructure-architect.md)
