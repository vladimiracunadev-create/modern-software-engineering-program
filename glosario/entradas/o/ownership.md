# Ownership

[↑ Glosario](../../README.md) · [← Owner](./owner.md) · [P95 →](../p/p95.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Reglas sobre posesión y vida de valores en Rust.

Definición de trabajo de [SE-P05-C011 — Taller: transferir una solución entre lenguajes](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-taller-transferir-una-solucion-entre-lenguajes/README.md).

## Por qué importa

La clase donde se define, [SE-P05-C011 — Taller: transferir una solución entre lenguajes](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-taller-transferir-una-solucion-entre-lenguajes/README.md), existe con este propósito: la clase existe para transferir una solución entre lenguajes preservando contrato y haciendo visibles diferencias semánticas.

## Cómo funciona

Según [SE-P05-C011 — Taller: transferir una solución entre lenguajes](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-taller-transferir-una-solucion-entre-lenguajes/README.md):

Python permite estructuras incompletas hasta validarlas en ejecución. Rust puede usar enum para resultados y struct para registros, haciendo imposibles combinaciones. Ese beneficio exige decidir ownership y conversiones en fronteras.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P05-C011 — Taller: transferir una solución entre lenguajes](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-taller-transferir-una-solucion-entre-lenguajes/README.md):

El taller ejecuta el mismo archivo de casos en ambas implementaciones y compara JSON canónico. Un documento separa equivalencia funcional, diferencias de tipos, costo y experiencia de mantenimiento. No declara un lenguaje ganador universal.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P05-C011 — Taller: transferir una solución entre lenguajes](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-taller-transferir-una-solucion-entre-lenguajes/README.md)) son:

- **el puerto da un resultado distinto con números negativos** — causa: división y resto con semántica distinta. Corrección: casos compartidos con negativos y su valor esperado.
- **la longitud de un texto no coincide** — causa: caracteres frente a bytes. Corrección: decidir qué se cuenta y fijar un caso con acentos.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Copiar listas para silenciar el compilador puede ser costoso; se elige préstamo cuando la función solo lee y ownership cuando debe conservar o transformar. ([SE-P05-C011](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-taller-transferir-una-solucion-entre-lenguajes/README.md))

## Relación con otros conceptos

- **Prerrequisito:** ninguno declarado en las clases.
- **Ver también:** [Regla](../r/regla.md), [Sobre](../s/sobre.md), [Valor](../v/valor.md), [Contrato](../c/contrato.md), [Control](../c/control.md), [Efecto](../e/efecto.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C011 — Taller: transferir una solución entre lenguajes](../../../classes/part-05-fundamentos-de-programacion/se-p05-c011-taller-transferir-una-solucion-entre-lenguajes/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.

**También se usa en** (24 clases más lo mencionan; las que más):

[SE-P44-C002](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c002-diseno-de-equipos-y-ownership/README.md), [SE-P08-C005](../../../classes/part-08-entornos-herramientas-y-depuracion/se-p08-c005-repl-notebooks-y-desarrollo-exploratorio/README.md), [SE-P09-C008](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c008-generacion-de-codigo-y-metaprogramacion/README.md), [SE-P16-C006](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c006-issues-discusiones-y-trazabilidad-del-cambio/README.md), [SE-P16-C008](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c008-contribucion-gobernanza-y-comunidades-abiertas/README.md), [SE-P44-C003](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c003-comunicacion-facilitacion-y-conflicto/README.md), [SE-P06-C001](../../../classes/part-06-paradigmas-de-programacion/se-p06-c001-programacion-imperativa-y-estado-mutable/README.md), [SE-P44-C001](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c001-liderazgo-tecnico-sin-autoridad-formal/README.md).

**Aparece en los casos de estudio:** [Incidente de base de datos de GitLab](../../../casos/fallo/gitlab-2017.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [The Rust Programming Language](https://doc.rust-lang.org/stable/book/) — documenta ownership, tipos de error, traits y concurrencia usados como contraste semántico.
- [Python Tutorial](https://docs.python.org/3/tutorial/) — define la semántica y los límites de la API de Python utilizada en el experimento.
- [Python `unittest` documentation](https://docs.python.org/3/library/unittest.html) — define la semántica y los límites de la API de Python utilizada en el experimento.

---

[↑ Glosario](../../README.md) · [← Owner](./owner.md) · [P95 →](../p/p95.md)
