# Equivalencia funcional

[↑ Glosario](../../README.md) · [← Época](./epoca.md) · [Equivalencia semántica →](./equivalencia-semantica.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Mismo resultado contractual para casos compartidos.

Definición de trabajo de [SE-P05-C016 — Taller: transferir una solución entre lenguajes](../../../classes/part-05-fundamentos-de-programacion/se-p05-c016-taller-transferir-una-solucion-entre-lenguajes/README.md).

## Por qué importa

La clase donde se define, [SE-P05-C016 — Taller: transferir una solución entre lenguajes](../../../classes/part-05-fundamentos-de-programacion/se-p05-c016-taller-transferir-una-solucion-entre-lenguajes/README.md), existe con este propósito: la clase existe para transferir una solución entre lenguajes preservando contrato y haciendo visibles diferencias semánticas.

## Cómo funciona

Según [SE-P05-C016 — Taller: transferir una solución entre lenguajes](../../../classes/part-05-fundamentos-de-programacion/se-p05-c016-taller-transferir-una-solucion-entre-lenguajes/README.md):

El taller ejecuta el mismo archivo de casos en ambas implementaciones y compara JSON canónico. Un documento separa equivalencia funcional, diferencias de tipos, costo y experiencia de mantenimiento. No declara un lenguaje ganador universal.

## Ejemplo

Ejemplo de [SE-P05-C016 — Taller: transferir una solución entre lenguajes](../../../classes/part-05-fundamentos-de-programacion/se-p05-c016-taller-transferir-una-solucion-entre-lenguajes/README.md) (sección «Ejemplo profesional»):

El taller ejecuta el mismo archivo de casos en ambas implementaciones y compara JSON canónico. Un documento separa equivalencia funcional, diferencias de tipos, costo y experiencia de mantenimiento. No declara un lenguaje ganador universal.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P05-C016 — Taller: transferir una solución entre lenguajes](../../../classes/part-05-fundamentos-de-programacion/se-p05-c016-taller-transferir-una-solucion-entre-lenguajes/README.md)) son:

- **el puerto da un resultado distinto con números negativos** — causa: división y resto con semántica distinta. Corrección: casos compartidos con negativos y su valor esperado.
- **la longitud de un texto no coincide** — causa: caracteres frente a bytes. Corrección: decidir qué se cuenta y fijar un caso con acentos.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P05-C016 — Taller: transferir una solución entre lenguajes](../../../classes/part-05-fundamentos-de-programacion/se-p05-c016-taller-transferir-una-solucion-entre-lenguajes/README.md)) son: Estas definiciones describen el uso concreto en la CLI diagnóstica. Cuando Python permita varias conductas, el contrato del programa elige una y la hace visible con validación y pruebas. El taller no enseña Rust completo ni compara rendimiento con un microbenchmark. El proyecto final integra el recorrido en una CLI Python probada.

## Relación con otros conceptos

- **Prerrequisito:** ninguno declarado en las clases.
- **Ver también:** [Resultado](../r/resultado.md), [Contrato](../c/contrato.md), [Control](../c/control.md), [Efecto](./efecto.md), [Idiomático](../i/idiomatico.md), [Mantenimiento](../m/mantenimiento.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C016 — Taller: transferir una solución entre lenguajes](../../../classes/part-05-fundamentos-de-programacion/se-p05-c016-taller-transferir-una-solucion-entre-lenguajes/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.

**También se usa en** (2 clases más lo mencionan; las que más):

[SE-P01-C010](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c010-rendimiento-consumo-energetico-y-limites-fisicos/README.md), [SE-P02-C006](../../../classes/part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c006-powershell-bash-y-portabilidad-de-scripts/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [The Rust Programming Language](https://doc.rust-lang.org/stable/book/) — documenta ownership, tipos de error, traits y concurrencia usados como contraste semántico.
- [Python Tutorial](https://docs.python.org/3/tutorial/) — define la semántica y los límites de la API de Python utilizada en el experimento.
- [Python `unittest` documentation](https://docs.python.org/3/library/unittest.html) — define la semántica y los límites de la API de Python utilizada en el experimento.

---

[↑ Glosario](../../README.md) · [← Época](./epoca.md) · [Equivalencia semántica →](./equivalencia-semantica.md)
