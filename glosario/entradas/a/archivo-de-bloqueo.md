# Archivo de bloqueo

[↑ Glosario](../../README.md) · [← Archivo barril](./archivo-barril.md) · [Archivo de gestión de riesgos →](./archivo-de-gestion-de-riesgos.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md)

## Definición

Un **archivo de bloqueo** (*lockfile*) es el documento que fija la versión exacta y la huella de cada pieza de la clausura de dependencias ([SE-P39-C003](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c003-dependencias-directas-transitivas-y-vendorizacion/README.md)); en [SE-P43-C004](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c004-dependencias-obsoletas-y-riesgo-acumulado/README.md) es el archivo que fija las versiones exactas de todas las dependencias para repetir una instalación.

## Por qué importa

El manifiesto suele declarar **rangos** («cualquier versión compatible con 2.3»). Un resolvedor elige en el momento de instalar las versiones concretas que satisfacen todos los rangos; mientras los paquetes publican versiones nuevas, el resultado cambia. Ese no es un defecto del resolvedor, es el significado de un rango. Para un servicio que se despliega, es una entrada no declarada del build.

## Cómo funciona

El bloqueo registra la **clausura** completa (directas y transitivas) con versión exacta y huella. Instalar desde él exige las huellas y rechaza cualquier archivo distinto. Las actualizaciones llegan como cambios revisables del bloqueo, que muestran la diferencia de versiones y de huellas. Además es la base para el inventario (SBOM) y para saber si un aviso de vulnerabilidad afecta.

En el frontend el mismo mecanismo decide qué código llega al navegador: un empaquetador resuelve los módulos desde el bloqueo, y dos versiones distintas de una misma biblioteca pueden terminar duplicadas en el resultado si los rangos no coinciden ([SE-P19-C012](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md)). Por eso la revisión de un cambio del bloqueo incluye mirar cuántas copias de cada pieza quedan y cuánto pesan, no solo si las pruebas pasan. El archivo se versiona junto al código y se trata como código: se revisa, se fusiona y se puede revertir.

## Ejemplo

[SE-P39-C003](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c003-dependencias-directas-transitivas-y-vendorizacion/README.md): el equipo de la API de entregas mantiene un manifiesto con seis dependencias directas y rangos amplios, y un bloqueo con 31 piezas, versiones exactas y huellas. El CI instala exigiendo las huellas; las actualizaciones llegan como solicitudes semanales automáticas que modifican el bloqueo y pasan las pruebas antes de fusionarse. La clase observa que sin archivo de bloqueo el conjunto cambia casi todos los días con novedad, y con él casi nunca.

## Errores y confusiones comunes

**El CI falla sin cambios en el repositorio.** Resolución sin bloqueo: el árbol cambió al publicarse una versión; archivo de bloqueo con versiones y huellas.

## Límites y cuándo no aplica

En una biblioteca que otros consumen, el bloqueo no se distribuye con ella: manda el rango del manifiesto. El bloqueo fija lo publicado, pero no lo audita.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C002](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c002-javascript-dom-y-eventos-del-navegador/README.md), [SE-P19-C007](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c007-rendimiento-web-y-presupuestos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Dependencia directa y transitiva](../d/dependencia-directa-y-transitiva.md), [Dependencia directa](../d/dependencia-directa.md), [Dependencia](../d/dependencia.md), [Documento](../d/documento.md), [Alcanzabilidad](./alcanzabilidad.md), [Archivo barril](./archivo-barril.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P19-C012 — Compilación y empaquetado: módulos, bundlers y tree-shaking](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-compilacion-y-empaquetado-modulos-bundlers-y-tree-shaking/README.md) — [Parte 19](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/README.md), Web, frontend y aplicaciones progresivas.
- [SE-P38-C011 — OWASP Top 10 a fondo](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c011-owasp-top-10-a-fondo/README.md) — [Parte 38](../../../classes/part-38-seguridad-privacidad-y-cumplimiento/README.md), Seguridad, privacidad y cumplimiento.
- [SE-P39-C003 — Dependencias directas, transitivas y vendorización](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c003-dependencias-directas-transitivas-y-vendorizacion/README.md) — [Parte 39](../../../classes/part-39-build-release-y-cadena-de-suministro/README.md), Build, release y cadena de suministro.
- [SE-P43-C004 — Dependencias obsoletas y riesgo acumulado](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c004-dependencias-obsoletas-y-riesgo-acumulado/README.md) — [Parte 43](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/README.md), Mantenimiento y modernización legacy.

**También se usa en** (8 clases más lo mencionan; las que más):

[SE-P39-C004](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c004-sbom-procedencia-y-atestaciones/README.md), [SE-P08-C007](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c007-entornos-virtuales-y-aislamiento-de-dependencias/README.md), [SE-P09-C006](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c006-scripting-repetible-y-tareas-idempotentes/README.md), [SE-P02-C008](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c008-instalacion-de-software-y-gestores-de-paquetes-del-sistema/README.md), [SE-P18-C011](../../../classes/part-18-cli-tui-servicios-y-automatizacion/se-p18-c011-taller-endurecer-una-automatizacion-fragil/README.md), [SE-P08-C012](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c012-proyecto-entorno-de-desarrollo-autocontenido/README.md), [SE-P21-C001](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c001-modelos-de-aplicacion-movil-y-de-escritorio/README.md), [SE-P39-C011](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c011-taller-verificar-la-procedencia-de-un-release/README.md).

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

[↑ Glosario](../../README.md) · [← Archivo barril](./archivo-barril.md) · [Archivo de gestión de riesgos →](./archivo-de-gestion-de-riesgos.md)
