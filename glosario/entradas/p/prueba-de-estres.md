# Prueba de estrés

[↑ Glosario](../../README.md) · [← Prueba de destrucción](./prueba-de-destruccion.md) · [Prueba de frontera →](./prueba-de-frontera.md)

> **Tipo:** práctica o técnica · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** F — Calidad, seguridad y entrega · **Primera aparición:** [Parte 36](../../../classes/part-36-calidad-rendimiento-y-resiliencia/README.md)

## Definición

Ejecución con carga creciente hasta el límite para observar cómo se rompe el sistema.

Definición de trabajo de [SE-P36-C003 — Carga, estrés, picos y endurance](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c003-carga-estres-picos-y-endurance/README.md).

## Por qué importa

La clase donde se define, [SE-P36-C003 — Carga, estrés, picos y endurance](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c003-carga-estres-picos-y-endurance/README.md), existe con este propósito: la clase existe para que elijas la forma de carga que responde a tu pregunta (cuánto aguanta en régimen, dónde se rompe, cómo se recupera de un pico, qué se degrada con las horas) y para que sepas qué hace trampa en una prueba: un generador que deja de enviar cuando el servidor se detiene, un arranque frío mezclado con el régimen estable o una duración demasiado corta para ver una fuga.

## Cómo funciona

Según [SE-P36-C003 — Carga, estrés, picos y endurance](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c003-carga-estres-picos-y-endurance/README.md):

Una **prueba de estrés** aumenta la carga hasta romper el sistema y observa cómo se rompe. La forma importa: un sistema bien diseñado degrada de forma gradual (la latencia sube y se rechaza lo que sobra), uno mal diseñado cae de golpe. En el simulador, la rampa de 20 a 160 solicitudes por segundo en ocho minutos muestra el codo cerca de la capacidad: el p95 es de 288 ms a 68 por segundo, 357 ms a 77 y 1 718 ms a 86, con el 32,7 % de las solicitudes fallando por superar los 2 s de paciencia del cliente. Después de esa ventana, el 100 % falla y no se recupera aunque la carga solo siga subiendo.

## Ejemplo

Contexto concreto en el que aparece el término, de la sección «Ejemplo profesional» de [SE-P36-C003 — Carga, estrés, picos y endurance](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c003-carga-estres-picos-y-endurance/README.md):

El equipo prepara el cierre de plazo con un plan de tres pruebas. La de carga reproduce el perfil del cierre anterior con generador abierto, 60 solicitudes por segundo y cinco minutos tras descartar los dos primeros.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P36-C003 — Carga, estrés, picos y endurance](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c003-carga-estres-picos-y-endurance/README.md)) son:

- **El p99 es excelente y hay quejas de pausas** — causa: omisión coordinada del generador cerrado. Corrección: generador abierto o corrección documentada.
- **La prueba «aguanta» y el sistema cae en el cierre** — causa: solo se hizo prueba de carga. Corrección: añadir prueba de pico y de resistencia.

## Límites y cuándo no aplica

Ninguna clase fija un límite propio para este término; estos son los límites del tema donde se enseña ([SE-P36-C003 — Carga, estrés, picos y endurance](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c003-carga-estres-picos-y-endurance/README.md)) son: Las definiciones son operativas para la API de entregas. No convierten términos con una historia más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final. Se ejecutaron tres experimentos con tiempo virtual y semillas fijas en Windows y Ubuntu (WSL2) con resultados idénticos.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P36-C002](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c002-revision-analisis-estatico-y-quality-gates/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Límite](../l/limite.md), [Omisión coordinada](../o/omision-coordinada.md), [Prueba de carga](./prueba-de-carga.md), [Prueba de pico](./prueba-de-pico.md), [Prueba de resistencia](./prueba-de-resistencia.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P36-C003 — Carga, estrés, picos y endurance](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c003-carga-estres-picos-y-endurance/README.md) — [Parte 36](../../../classes/part-36-calidad-rendimiento-y-resiliencia/README.md), Calidad, rendimiento y resiliencia.

**También se usa en** (4 clases más lo mencionan; las que más):

[SE-P13-C005](../../../classes/part-13-especificaciones-contratos-y-modelos/se-p13-c005-maquinas-de-estado-y-model-checking-introductorio/README.md), [SE-P36-C004](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c004-latencia-throughput-saturacion-y-capacidad/README.md), [SE-P36-C011](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c011-taller-someter-un-sistema-a-presion-controlada/README.md), [SE-P37-C007](../../../classes/part-37-sistemas-criticos-tiempo-real-y-normas-de-seguridad/se-p37-c007-rtos-y-planificacion-de-tiempo-real/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Grafana k6: tipos de pruebas](https://grafana.com/docs/k6/latest/testing-guides/test-types/) — carga, estrés, pico y resistencia; autoridad: documentación de la herramienta.
- [Schroeder, Wierman y Harchol-Balter, «Open versus closed: a cautionary tale»](https://www.usenix.org/legacy/event/nsdi06/tech/full_papers/schroeder/schroeder.pdf) — modelos abierto y cerrado; autoridad: artículo de NSDI 2006.
- [wrk2](https://github.com/giltene/wrk2) — omisión coordinada y su corrección; autoridad: repositorio del autor de la herramienta.
- [Google SRE: Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/) — sobrecarga que se amplifica y descarte de trabajo; autoridad: Google, libro de ingeniería de confiabilidad.
- [Python: heapq](https://docs.python.org/3/library/heapq.html) — cola de prioridad usada en el simulador; autoridad: documentación de Python.

---

[↑ Glosario](../../README.md) · [← Prueba de destrucción](./prueba-de-destruccion.md) · [Prueba de frontera →](./prueba-de-frontera.md)
