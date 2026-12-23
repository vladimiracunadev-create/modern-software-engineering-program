# Mapping

[↑ Glosario](../../README.md) · [← Mapa y conjunto](./mapa-y-conjunto.md) · [Máquina de estados →](./maquina-de-estados.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** B — Programación y construcción · **Primera aparición:** [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md)

## Definición

Asociación entre claves y valores.

Definición de trabajo de [SE-P05-C006 — Colecciones y transformación de datos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md).

## Por qué importa

La clase donde se define, [SE-P05-C006 — Colecciones y transformación de datos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md), existe con este propósito: la clase existe para seleccionar colecciones y transformaciones según orden, unicidad, acceso, memoria y mutabilidad.

## Cómo funciona

[SE-P05-C006 — Colecciones y transformación de datos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md) usa este término dentro de otro tema, sin una sección propia. El contexto en que aparece: Estas definiciones describen el uso concreto en la CLI diagnóstica. Cuando Python permita varias conductas, el contrato del programa elige una y la hace visible con validación y pruebas.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P05-C006 — Colecciones y transformación de datos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md):

La CLI diagnóstica conserva eventos como lista inmutable por convención, usa dict para hipótesis por ID y set para autorizaciones. La salida se ordena explícitamente por `(cost, id)` para reproducibilidad; no depende del orden de un set.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P05-C006 — Colecciones y transformación de datos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md)) son:

- **cambiar una fila cambia todas** — causa: multiplicar una lista de listas comparte el objeto interno. Corrección: construir con una comprensión.
- **la copia «cambia sola»** — causa: copia superficial de una estructura anidada. Corrección: `copy.deepcopy` o evitar la mutación.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P05-C006 — Colecciones y transformación de datos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md)) son: Estas definiciones describen el uso concreto en la CLI diagnóstica. Cuando Python permita varias conductas, el contrato del programa elige una y la hace visible con validación y pruebas. Las colecciones en memoria no resuelven persistencia, volumen ilimitado ni concurrencia. La próxima clase define entradas, salidas y serialización reproducible.

## Relación con otros conceptos

- **Prerrequisito:** ninguno declarado en las clases.
- **Ver también:** [Valor](../v/valor.md), [Comprensión](../c/comprension.md), [Conjunto](../c/conjunto.md), [Contrato](../c/contrato.md), [Control](../c/control.md), [Efecto](../e/efecto.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P05-C006 — Colecciones y transformación de datos](../../../classes/part-05-fundamentos-de-programacion/se-p05-c006-colecciones-y-transformacion-de-datos/README.md) — [Parte 05](../../../classes/part-05-fundamentos-de-programacion/README.md), Fundamentos de programación.

**También se usa en** (13 clases más lo mencionan; las que más):

[SE-P12-C005](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c005-criterios-de-aceptacion-y-ejemplos/README.md), [SE-P07-C001](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c001-arreglos-listas-y-secuencias/README.md), [SE-P07-C002](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c002-pilas-colas-deques-y-prioridades/README.md), [SE-P07-C003](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c003-tablas-hash-mapas-y-conjuntos/README.md), [SE-P07-C004](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c004-arboles-tries-y-estructuras-jerarquicas/README.md), [SE-P07-C005](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c005-grafos-y-recorridos/README.md), [SE-P07-C006](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c006-busqueda-ordenamiento-y-seleccion/README.md), [SE-P07-C007](../../../classes/part-07-estructuras-de-datos-y-algoritmos/se-p07-c007-algoritmos-voraces-y-programacion-dinamica/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Python Tutorial — Data Structures](https://docs.python.org/3/tutorial/datastructures.html) — define la semántica y los límites de la API de Python utilizada en el experimento.
- [Python Language Reference](https://docs.python.org/3/reference/) — define la semántica y los límites de la API de Python utilizada en el experimento.

---

[↑ Glosario](../../README.md) · [← Mapa y conjunto](./mapa-y-conjunto.md) · [Máquina de estados →](./maquina-de-estados.md)
