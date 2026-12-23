# Historia

[↑ Glosario](../../README.md) · [← Histograma](./histograma.md) · [Historia mínima →](./historia-minima.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** E — Diseño, arquitectura, datos e integración · **Primera aparición:** [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md)

## Definición

Lista de operaciones con el instante de invocación, el de respuesta y el valor devuelto.

Definición de trabajo de [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md).

## Por qué importa

En [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md), el tema «Historias y puntos de linealización» importa porque convierte «parece consistente» en una pregunta con respuesta de sí o no.

## Cómo funciona

Según [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md):

Una historia es la lista de operaciones con el instante de invocación, el de respuesta y el valor observado. El instante en que el sistema aplicó la operación nunca se registra; por eso hay que buscarlo. Una operación cuyo cliente no recibió respuesta (tiempo agotado, caída) queda con respuesta «infinita»: es concurrente con todo lo que empieza después y pudo aplicarse o no. Una escritura así no se exige en el orden final, pero puede usarse para explicar una lectura posterior. Una lectura sin respuesta no devuelve nada que comprobar, y el modelo de esta clase la descarta. El límite es el contrario: si se descartan demasiadas operaciones indeterminadas, el verificador pierde la evidencia que podría delatar el fallo.

Según [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md):

La plataforma prueba su almacén de notas con un ciclo: un generador lanza 5 clientes que escriben y leen un valor durante 30 segundos; una nemesis aísla un nodo, lo restaura y luego reinicia el líder; cada cliente registra invocaciones y respuestas, y las escrituras con tiempo agotado se marcan indeterminadas; al final un verificador revisa la historia y, si falla, extrae la ventana mínima de operaciones que no tiene orden. Antes de cada versión se repite con calendarios distintos y semillas guardadas. Compara con la práctica anterior en tres casos: una lectura vieja tras confirmar, una escritura perdida tras un cambio de líder y una división de la red.

## Ejemplo

Ejemplo de [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md) (sección «Ejemplo mínimo»):

El fragmento es un verificador completo para un registro con valor inicial 0. Antes de ejecutarlo, predice el veredicto de cada historia.

## Errores y confusiones comunes

Errores que las clases asocian con este término (síntoma → causa → corrección):

- **El almacén «pasa» pero la lectura vieja llegó a producción** — causa: se comprueba que el valor existió, no su orden. Corrección: verificar linealizabilidad sobre la historia con tiempo real. ([SE-P32-C014](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md))
- **La verificación no termina** — causa: demasiados clientes u operaciones por historia. Corrección: acortar historias, usar memoria de estados y poner un tope. ([SE-P32-C014](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md))
- **Cero hallazgos y confianza total** — causa: pocas historias o pocas lecturas tras escribir. Corrección: subir las lecturas tras cada escritura y variar calendarios y semillas. ([SE-P32-C014](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md))

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- Si se coloca todo lo que respondió, la historia es linealizable; si ninguna rama funciona, no lo es. ([SE-P32-C014](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md))
- **Prueba:** ejecuta el verificador sobre las mismas historias y obtén 962 no linealizables. ([SE-P32-C014](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P32-C011](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c011-raft-en-la-practica/README.md), [SE-P32-C013](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c013-transacciones-distribuidas-y-2pc/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Instante](../i/instante.md), [Operación](../o/operacion.md), [Valor](../v/valor.md), [Consistencia secuencial](../c/consistencia-secuencial.md), [Historia mínima](./historia-minima.md), [Linealizabilidad](../l/linealizabilidad.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P32-C014 — Comprobar linealizabilidad: el método Jepsen](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c014-comprobar-linealizabilidad-el-metodo-jepsen/README.md) — [Parte 32](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/README.md), Concurrencia y sistemas distribuidos.

**También se usa en** (419 clases más lo mencionan; las que más):

[SE-P12-C004](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c004-casos-de-uso-historias-y-job-stories/README.md), [SE-P15-C005](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c005-estimacion-por-tamano-rango-y-evidencia-historica/README.md), [SE-P15-C011](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c011-taller-planificar-bajo-incertidumbre-explicita/README.md), [SE-P12-C005](../../../classes/part-12-ingenieria-de-requisitos/se-p12-c005-criterios-de-aceptacion-y-ejemplos/README.md), [SE-P16-C002](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c002-commits-atomicos-historial-y-recuperacion/README.md), [SE-P15-C008](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c008-definition-of-ready-done-y-aceptacion/README.md), [SE-P16-C003](../../../classes/part-16-git-colaboracion-y-codigo-abierto/se-p16-c003-ramas-integracion-rebase-y-conflictos/README.md), [SE-P30-C001](../../../classes/part-30-ingenieria-de-datos-y-plataformas-de-datos/se-p30-c001-del-dato-operacional-al-analitico/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Kingsbury, K. y Alvaro, P., «Elle: Inferring Isolation Anomalies from Experimental Observations»](https://arxiv.org/abs/2003.10554) — método para historias de transacciones; autoridad: preimpresión en arXiv.
- [Herlihy, M. P. y Wing, J. M., «Linearizability: A Correctness Condition for Concurrent Objects», ACM TOPLAS 12(3), 1990](https://cs.brown.edu/~mph/HerlihyW90/p463-herlihy.pdf) — definición de linealizabilidad; autoridad: autores del concepto (copia alojada por uno de ellos).
- [Lowe, G., «Testing for linearizability»](https://www.cs.ox.ac.uk/people/gavin.lowe/LinearizabilityTesting/paper.pdf) — verificación con memoria de estados; autoridad: autor y Universidad de Oxford.
- [Jepsen: Analyses](https://jepsen.io/analyses) — análisis publicados de sistemas distribuidos con el método; autoridad: Jepsen.
- [Jepsen: Consistency Models](https://jepsen.io/consistency) — mapa de modelos de consistencia, entre ellos la linealizabilidad y la secuencial; autoridad: Jepsen.

---

[↑ Glosario](../../README.md) · [← Histograma](./histograma.md) · [Historia mínima →](./historia-minima.md)
