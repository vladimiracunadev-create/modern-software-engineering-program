# Atestación

[↑ Glosario](../../README.md) · [← ATDD](./atdd.md) · [Atomicidad →](./atomicidad.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** F — Calidad, seguridad y entrega · **Primera aparición:** [Parte 39](../../../classes/part-39-build-release-y-cadena-de-suministro/README.md)

## Definición

Afirmación sobre un artefacto, ligada a su huella y normalmente firmada.

Definición de trabajo de [SE-P39-C004 — SBOM, procedencia y atestaciones](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c004-sbom-procedencia-y-atestaciones/README.md).

## Por qué importa

En [SE-P39-C004 — SBOM, procedencia y atestaciones](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c004-sbom-procedencia-y-atestaciones/README.md), el tema «Atestaciones y vínculo con la huella» importa porque un documento sin vínculo puede acompañar a cualquier artefacto.

## Cómo funciona

Según [SE-P39-C004 — SBOM, procedencia y atestaciones](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c004-sbom-procedencia-y-atestaciones/README.md):

Una **atestación** es una afirmación firmada sobre un artefacto: «este artefacto fue construido así», «este artefacto no contiene vulnerabilidades críticas conocidas». El esquema de in-toto la estructura como una declaración (*Statement*) con un **sujeto** (el artefacto, identificado por su huella) y un **predicado** (la afirmación, cuyo tipo define su contenido). El vínculo por huella es lo que impide que un SBOM correcto se adjunte a otro archivo. Para el verificador, el procedimiento es: calcular la huella del artefacto que va a desplegar, buscar las atestaciones cuyo sujeto tenga esa huella y evaluar sus predicados contra una política. La firma de la atestación (clase siguiente) añade quién responde por ella.

Según [SE-P39-C004 — SBOM, procedencia y atestaciones](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c004-sbom-procedencia-y-atestaciones/README.md):

El CI de la API de entregas genera el SBOM a partir del bloqueo y del contenido del artefacto final (escaneo de los archivos copiados en `third_party/`), y escribe una procedencia con el commit, el identificador del trabajo de construcción, el hash del bloqueo y la huella del artefacto. Ambos documentos tienen como sujeto la huella del artefacto y se almacenan junto a él como metadatos (`SE-P39-C002`). El verificador del despliegue calcula la huella, busca las atestaciones, comprueba que el constructor y el repositorio coinciden con los valores esperados que la política fija de antemano, que el SBOM no contiene componentes de una lista de prohibidos y que la procedencia corresponde a la rama protegida.

## Ejemplo

Ejemplo de [SE-P39-C004 — SBOM, procedencia y atestaciones](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c004-sbom-procedencia-y-atestaciones/README.md) (sección «Ejemplo profesional»):

El CI de la API de entregas genera el SBOM a partir del bloqueo y del contenido del artefacto final (escaneo de los archivos copiados en `third_party/`), y escribe una procedencia con el commit, el identificador del trabajo de construcción, el hash del bloqueo y la huella del artefacto. Ambos documentos tienen como sujeto la huella del artefacto y se almacenan junto a él como metadatos (`SE-P39-C002`).

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P39-C004 — SBOM, procedencia y atestaciones](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c004-sbom-procedencia-y-atestaciones/README.md)) son:

- **El SBOM no contiene una pieza que está en el artefacto** — causa: generado desde el manifiesto. Corrección: generar desde el bloqueo y escanear el artefacto final.
- **Un SBOM válido describe otro artefacto** — causa: sin vínculo por huella. Corrección: sujeto identificado por la huella del artefacto.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P39-C004 — SBOM, procedencia y atestaciones](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c004-sbom-procedencia-y-atestaciones/README.md)) son: Las definiciones son operativas para la API de entregas. No convierten términos con una historia más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron tres experimentos con datos sintéticos de semilla fija (más un análisis lógico) en Windows 11 (CPython 3.12.9) y Ubuntu bajo WSL2 (3.12.3) con resultados idénticos.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P39-C003](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c003-dependencias-directas-transitivas-y-vendorizacion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Afirmación](./afirmacion.md), [Artefacto](./artefacto.md), [Huella](../h/huella.md), [Sobre](../s/sobre.md), [Package URL](../p/package-url.md), [Procedencia](../p/procedencia.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P39-C004 — SBOM, procedencia y atestaciones](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c004-sbom-procedencia-y-atestaciones/README.md) — [Parte 39](../../../classes/part-39-build-release-y-cadena-de-suministro/README.md), Build, release y cadena de suministro.

**También se usa en** (10 clases más lo mencionan; las que más):

[SE-P23-C007](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c007-hardware-seguro-tee-y-atestacion/README.md), [SE-P39-C002](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c002-artefactos-repositorios-y-promocion/README.md), [SE-P39-C003](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c003-dependencias-directas-transitivas-y-vendorizacion/README.md), [SE-P39-C005](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c005-firmas-checksums-y-verificacion/README.md), [SE-P23-C010](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c010-confianza-cero-en-la-practica/README.md), [SE-P23-C012](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c012-proyecto-plataforma-de-ejecucion-aislada-con-evidencia/README.md), [SE-P16-C010](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c010-firmas-procedencia-y-proteccion-del-repositorio/README.md), [SE-P23-C009](../../../classes/part-23-runtimes-y-plataformas-modernas/se-p23-c009-criptografia-poscuantica-y-migracion/README.md).

**Aparece en los casos de estudio:** [TSB Bank](../../../casos/fallo/tsb.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [in-toto: declaración (Statement)](https://github.com/in-toto/attestation/blob/main/spec/v1/statement.md) — atestaciones ligadas a un sujeto; autoridad: proyecto in-toto.
- [CycloneDX: visión general de la especificación](https://cyclonedx.org/specification/overview/) — formato de lista de materiales; autoridad: proyecto CycloneDX, OWASP.
- [SPDX 2.3](https://spdx.github.io/spdx-spec/v2.3/) — formato alternativo normalizado; autoridad: proyecto SPDX, Linux Foundation.
- [NTIA: elementos mínimos de un SBOM](https://www.ntia.gov/report/2021/minimum-elements-software-bill-materials-sbom) — datos mínimos; autoridad: Administración Nacional de Telecomunicaciones e Información de EE. UU.
- [SLSA v1.0: procedencia](https://slsa.dev/spec/v1.0/provenance) — contenido de una procedencia; autoridad: proyecto SLSA, OpenSSF.

---

[↑ Glosario](../../README.md) · [← ATDD](./atdd.md) · [Atomicidad →](./atomicidad.md)
