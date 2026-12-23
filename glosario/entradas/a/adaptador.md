# Adaptador

[↑ Glosario](../../README.md) · [← Adaptación de rango bajo](./adaptacion-de-rango-bajo.md) · [Adaptador de compatibilidad →](./adaptador-de-compatibilidad.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md)

## Definición

Un **adaptador** es la pieza que traduce entre una capacidad local y un modelo común: de un lado habla el idioma de una plataforma, tecnología o colaborador concreto, y del otro cumple el contrato que el resto del sistema espera. [SE-P02-C006](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c006-powershell-bash-y-portabilidad-de-scripts/README.md) lo define así para scripts portables. El programa lo usa con matices:

- **Portabilidad** ([SE-P02-C006](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c006-powershell-bash-y-portabilidad-de-scripts/README.md), [SE-P02-C012](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c012-proyecto-kit-de-diagnostico-multiplataforma/README.md), [SE-P21-C011](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c011-taller-adaptar-un-producto-a-dos-plataformas/README.md)): implementa las capacidades de una plataforma concreta tras un contrato común.
- **Arquitectura** ([SE-P27-C004](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c004-capas-hexagonal-clean-y-ports-and-adapters/README.md)): implementación de un puerto con una tecnología concreta (puertos y adaptadores).
- **Patrón estructural** ([SE-P25-C004](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c004-patrones-creacionales-estructurales-y-conductuales/README.md)): traduce la interfaz de un colaborador a la que espera el cliente.

## Por qué importa

Sin adaptadores, las diferencias entre entornos se filtran por todo el código: cada lugar que necesita «el tipo de archivo» o «la versión instalada» conoce las rarezas de cada plataforma. Con ellos, esa diferencia vive en un solo sitio y el resto razona contra un contrato estable. Decide también dónde se prueba: el contrato se verifica una vez y cada adaptador se contrasta contra él.

## Cómo funciona

El mecanismo tiene tres partes. Primero, un **contrato externo** que fija nombres y valores (en [SE-P02-C006](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c006-powershell-bash-y-portabilidad-de-scripts/README.md), por ejemplo un esquema JSON). Segundo, un adaptador por entorno que consulta una fuente estable, valida y **normaliza** hacia ese contrato. Tercero, un consumidor que solo ve el modelo común. La causa de que funcione es que la traducción no comparte sintaxis como si fuera un lenguaje neutral: Bash entrega líneas de texto y PowerShell entrega objetos, así que cada uno convierte lo suyo a la forma común y conserva la salida original solo como detalle diagnóstico. Cuando una capacidad no existe, el adaptador lo declara (`unavailable`) en lugar de inventar un valor.

## Ejemplo

En [SE-P02-C006](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c006-powershell-bash-y-portabilidad-de-scripts/README.md), ambos adaptadores producen `{exists, type}` para una ruta, y las pruebas comparan campos, no presentación. En una herramienta que inventaría versiones en tres sistemas, el tablero no confunde «desconocido» con «versión cero» porque el adaptador informa `unavailable` cuando una política bloquea el acceso. Ilustración mínima:

```python
class AdaptadorLinux:
    def info(self, ruta): return {"exists": os.path.exists(ruta), "type": "file"}
```

## Errores y confusiones comunes

- **Kit multiplataforma convertido en un script de cien comandos.** Causa: no hay modelo ni contrato; corrección: separar capacidades, adaptadores y decisiones ([SE-P02-C012](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c012-proyecto-kit-de-diagnostico-multiplataforma/README.md)).
- **Un adjunto se guarda en una plataforma y no en otra.** Causa: reglas de nombres distintas; corrección: sanear el nombre en el adaptador y probar en ambas ([SE-P21-C011](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c011-taller-adaptar-un-producto-a-dos-plataformas/README.md)).
- **Las pruebas pasan y el sistema real falla.** Causa: el doble se desvió del adaptador real; corrección: una suite de contrato ejecutada contra ambos ([SE-P27-C004](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c004-capas-hexagonal-clean-y-ports-and-adapters/README.md)).

## Límites y cuándo no aplica

Un adaptador sin contrato explícito solo mueve el desorden de sitio. Si solo existe un entorno y no se espera otro, la capa añade indirección sin beneficio. Tampoco elimina las diferencias reales: lo que una plataforma no puede hacer se declara, no se simula. Y el patrón estructural de [SE-P25-C004](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c004-patrones-creacionales-estructurales-y-conductuales/README.md) traduce una interfaz; no resuelve diferencias de semántica más profundas entre sistemas.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P02-C005](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c005-terminales-shells-y-composicion-de-comandos/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Capacidad](../c/capacidad.md), [Contrato](../c/contrato.md), [Entorno](../e/entorno.md), [Espera](../e/espera.md), [Contrato versionado](../c/contrato-versionado.md), [Degradación](../d/degradacion.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P02-C006 — PowerShell, Bash y portabilidad de scripts](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c006-powershell-bash-y-portabilidad-de-scripts/README.md) — [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md), Sistemas operativos, terminal y automatización base.
- [SE-P02-C012 — Proyecto: kit de diagnóstico multiplataforma](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c012-proyecto-kit-de-diagnostico-multiplataforma/README.md) — [Parte 02](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/README.md), Sistemas operativos, terminal y automatización base.
- [SE-P05-C008 — Módulos, interfaces y separación de responsabilidades](../../../classes/part-05-fundamentos-de-programacion/se-p05-c008-modulos-interfaces-y-separacion-de-responsabilidades/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.
- [SE-P21-C011 — Taller: adaptar un producto a dos plataformas](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/se-p21-c011-taller-adaptar-un-producto-a-dos-plataformas/README.md) — [Parte 21](../../../classes/part-21-software-movil-escritorio-y-multiplataforma/README.md), Software móvil, escritorio y multiplataforma.
- [SE-P25-C004 — Patrones creacionales, estructurales y conductuales](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c004-patrones-creacionales-estructurales-y-conductuales/README.md) — [Parte 25](../../../classes/part-25-diseno-patrones-y-refactorizacion/README.md), Diseño, patrones y refactorización.
- [SE-P27-C004 — Capas, hexagonal, clean y ports and adapters](../../../classes/part-27-arquitectura-de-software-y-dominio/se-p27-c004-capas-hexagonal-clean-y-ports-and-adapters/README.md) — [Parte 27](../../../classes/part-27-arquitectura-de-software-y-dominio/README.md), Arquitectura de software y dominio.

**También se usa en** (26 clases más lo mencionan; las que más):

[SE-P26-C003](../../../classes/part-26-patrones-de-diseno-empresariales-y-de-resiliencia/se-p26-c003-gof-estructurales-adapter-decorator-facade-proxy-y-composite/README.md), [SE-P28-C002](../../../classes/part-28-estilos-arquitectonicos/se-p28-c002-microkernel-y-arquitecturas-de-plugins/README.md), [SE-P02-C011](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c011-taller-preparar-y-reparar-un-entorno-reproducible/README.md), [SE-P06-C010](../../../classes/part-06-paradigmas-de-programacion/se-p06-c010-seleccion-y-combinacion-responsable-de-paradigmas/README.md), [SE-P08-C002](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c002-depuradores-breakpoints-y-observacion-de-estado/README.md), [SE-P06-C002](../../../classes/part-06-paradigmas-de-programacion/se-p06-c002-programacion-procedural-y-descomposicion-funcional/README.md), [SE-P25-C008](../../../classes/part-25-diseno-patrones-y-refactorizacion/se-p25-c008-diseno-para-cambio-prueba-y-operacion/README.md), [SE-P31-C009](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c009-anti-corruption-layers-y-traduccion-de-modelos/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Cockburn, «Hexagonal architecture»](https://alistair.cockburn.us/hexagonal-architecture/) — puertos y adaptadores; autoridad: Alistair Cockburn.
- [GNU Bash Reference Manual 5.3](https://www.gnu.org/software/bash/manual/) — documenta parsing, expansión, quoting, pipelines y estado de salida en Bash.
- [Microsoft Learn — About PowerShell](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/) — documenta el comportamiento de Windows o PowerShell que se compara con el contrato POSIX.
- [Microsoft Learn — about_Automatic_Variables](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_automatic_variables) — documenta el comportamiento de Windows o PowerShell que se compara con el contrato POSIX.
- [The Open Group — Shell Command Language](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html) — define el contrato portable de procesos, rutas, entorno o shell que se contrasta entre sistemas.

---

[↑ Glosario](../../README.md) · [← Adaptación de rango bajo](./adaptacion-de-rango-bajo.md) · [Adaptador de compatibilidad →](./adaptador-de-compatibilidad.md)
