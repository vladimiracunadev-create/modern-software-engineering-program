# Clausura transitiva

[↑ Glosario](../../README.md) · [← Cláusula completa](./clausula-completa.md) · [Clave caliente →](./clave-caliente.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** F — Calidad, seguridad y entrega · **Primera aparición:** [Parte 39](../../../classes/part-39-build-release-y-cadena-de-suministro/README.md)

## Definición

Conjunto de todas las piezas que se instalan y pueden ejecutarse.

Definición de trabajo de [SE-P39-C003 — Dependencias directas, transitivas y vendorización](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c003-dependencias-directas-transitivas-y-vendorizacion/README.md).

## Por qué importa

La clase donde se define, [SE-P39-C003 — Dependencias directas, transitivas y vendorización](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c003-dependencias-directas-transitivas-y-vendorizacion/README.md), existe con este propósito: la clase existe para que sepas qué código ajeno ejecuta tu producto, cómo llegó allí y qué haces cuando alguien anuncia que una pieza concreta es vulnerable.

## Cómo funciona

Según [SE-P39-C003 — Dependencias directas, transitivas y vendorización](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c003-dependencias-directas-transitivas-y-vendorizacion/README.md):

Una dependencia **directa** es la que tu proyecto declara; una **transitiva** es la que necesita una dependencia tuya, o una dependencia de esa. La **clausura transitiva** es el conjunto de todas las piezas que se instalan y, por tanto, que pueden ejecutarse. El grafo suele tener forma de cola larga: unas pocas bibliotecas muy usadas aparecen en muchas clausuras y muchas bibliotecas aparecen en una sola. Esto tiene una consecuencia de seguridad directa: una pieza muy compartida, cuando falla, afecta a muchos proyectos a la vez, y a un proyecto concreto le llegan por varios caminos. Calcular la clausura exige leer los requisitos de cada pieza instalada y recorrer el grafo, algo que la biblioteca estándar permite con los metadatos de las distribuciones.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P39-C003 — Dependencias directas, transitivas y vendorización](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c003-dependencias-directas-transitivas-y-vendorizacion/README.md):

El equipo de la API de entregas mantiene un manifiesto con seis dependencias directas y rangos amplios, y un archivo de bloqueo con 31 piezas, versiones exactas y huellas. Instalar en el CI exige las huellas y rechaza cualquier archivo distinto. Las actualizaciones llegan como solicitudes semanales automáticas que modifican el bloqueo; cada una muestra la diferencia de versiones y de huellas y pasa las pruebas antes de fusionarse.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P39-C003 — Dependencias directas, transitivas y vendorización](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c003-dependencias-directas-transitivas-y-vendorizacion/README.md)) son:

- **El CI falla sin cambios en el repositorio** — causa: resolución sin bloqueo. Corrección: archivo de bloqueo con versiones y huellas.
- **No se sabe si un aviso afecta** — causa: inventario solo del manifiesto. Corrección: inventario de la clausura desde el bloqueo.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Mira que la distancia entre las dos barras llega a un orden de magnitud: la clausura transitiva depende del entorno, no del proyecto. ([SE-P39-C003](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c003-dependencias-directas-transitivas-y-vendorizacion/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P39-C002](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c002-artefactos-repositorios-y-promocion/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Conjunto](./conjunto.md), [Archivo de bloqueo](../a/archivo-de-bloqueo.md), [Dependencia directa](../d/dependencia-directa.md), [Dependencia transitiva](../d/dependencia-transitiva.md), [Vendorización](../v/vendorizacion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P39-C003 — Dependencias directas, transitivas y vendorización](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c003-dependencias-directas-transitivas-y-vendorizacion/README.md) — [Parte 39](../../../classes/part-39-build-release-y-cadena-de-suministro/README.md), Build, release y cadena de suministro.

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Python: importlib.metadata](https://docs.python.org/3/library/importlib.metadata.html) — lectura de metadatos de distribuciones; autoridad: documentación de Python.
- [PEP 440](https://peps.python.org/pep-0440/) — versiones y especificadores; autoridad: Python Enhancement Proposals.
- [pip: instalaciones seguras](https://pip.pypa.io/en/stable/topics/secure-installs/) — fijar y comprobar huellas; autoridad: documentación de pip.
- [Ohm et al., «Backstabber's Knife Collection»](https://doi.org/10.1007/978-3-030-52683-2_2) — ataques a paquetes de código abierto; autoridad: DIMVA 2020, Springer.
- [NVD: CVE-2021-44228](https://nvd.nist.gov/vuln/detail/CVE-2021-44228) — ejemplo de vulnerabilidad en una pieza transitiva; autoridad: NIST National Vulnerability Database.

---

[↑ Glosario](../../README.md) · [← Cláusula completa](./clausula-completa.md) · [Clave caliente →](./clave-caliente.md)
