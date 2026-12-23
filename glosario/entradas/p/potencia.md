# Potencia

[↑ Glosario](../../README.md) · [← Postura del dispositivo](./postura-del-dispositivo.md) · [Potencia estadística →](./potencia-estadistica.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md)

## Definición

La **potencia** (estadística) es la probabilidad de detectar un efecto real ([SE-P48-C009](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c009-observabilidad-y-evals-del-propio-harness/README.md)). El programa la formula con el mismo núcleo en varias clases: la probabilidad de que un experimento refute una hipótesis falsa con el efecto y la ventana dados ([SE-P42-C001](../../../classes/part-42-ingenieria-del-caos/se-p42-c001-principios-de-la-ingenieria-del-caos-estado-estable-e-hipotesis/README.md)), de que un contraste detecte un efecto real de un tamaño dado ([SE-P40-C005](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c005-entrega-y-despliegue-continuos/README.md)), de detectar una mejora real ([SE-P49-C009](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c009-evals-y-llmops-de-sistemas-con-llm/README.md)) o de detectarlo con un procedimiento y un tamaño de muestra dados ([SE-P15-C010](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c010-retrospectivas-y-mejora-del-sistema-de-trabajo/README.md)). Es la otra cara del error de no detectar.

## Por qué importa

Un resultado «sin efecto» solo significa algo si el experimento podía haberlo visto. Sin potencia, «no se encontró nada» es compatible con «no se podía encontrar». [SE-P42-C001](../../../classes/part-42-ingenieria-del-caos/se-p42-c001-principios-de-la-ingenieria-del-caos-estado-estable-e-hipotesis/README.md) lo traduce a decisiones: no confirmar una hipótesis con 2 % de potencia, y escribir el efecto mínimo detectable junto con la conclusión.

## Cómo funciona

La potencia depende del tamaño del efecto, de la variabilidad, del tamaño de muestra o ventana y del umbral de decisión. Aumentarla cuesta datos o tiempo. [SE-P48-C009](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c009-observabilidad-y-evals-del-propio-harness/README.md) muestra el compromiso con una regla sobre discordancias: se cuentan las tareas en que solo una de dos versiones acierta; con *b* tareas en que solo B acierta y *c* en que solo A, se declara mejor a B si (*b* − *c*)/√(*b* + *c*) supera 1,96. Comparar el harness contra sí mismo declara «mejora» 2,1 %, 3,0 % y 3,0 % de las veces, cerca del 2,5 % de una prueba de una cola al 95 %. Esa regla controla el error de falsas mejoras y cobra su precio: la potencia, porque exige diferencias mayores para declararlas.

En despliegue ([SE-P40-C005](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c005-entrega-y-despliegue-continuos/README.md)), el canario que dice «sin errores» puede carecer de tráfico suficiente para ver el cambio: hay que calcular la potencia y exigir un tráfico mínimo.

## Ejemplo

[SE-P42-C001](../../../classes/part-42-ingenieria-del-caos/se-p42-c001-principios-de-la-ingenieria-del-caos-estado-estable-e-hipotesis/README.md): un umbral de SLO parece detectar más (53 % con 5 s), pero lo consigue porque el indicador sano (96,5 %) ya está pegado al umbral (96 %) y refuta ventanas sanas con frecuencia: su «potencia» incluye las falsas alarmas. Moraleja: potencia sin tasa de falsas alarmas engaña. Ilustración de simulación:

```python
detecta = sum(prueba(simular(efecto=0.05, n=200)) for _ in range(5000)) / 5000
```

## Errores y confusiones comunes

- **La hipótesis nunca se refuta.** Causa: potencia baja (ventana corta o efecto pequeño); corrección: ampliar la ventana o repetir y declarar el efecto mínimo detectable ([SE-P42-C001](../../../classes/part-42-ingenieria-del-caos/se-p42-c001-principios-de-la-ingenieria-del-caos-estado-estable-e-hipotesis/README.md)).
- **Confirmar con 2 % de potencia.** Causa: no se calculó lo que el experimento podía ver ([SE-P42-C001](../../../classes/part-42-ingenieria-del-caos/se-p42-c001-principios-de-la-ingenieria-del-caos-estado-estable-e-hipotesis/README.md)).
- **El canario sin errores y producción que falla.** Causa: tráfico insuficiente; corrección: calcular la potencia ([SE-P40-C005](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c005-entrega-y-despliegue-continuos/README.md)).

## Límites y cuándo no aplica

Las cifras son de simulaciones de las clases con datos sintéticos. La potencia se calcula para un efecto supuesto: si el efecto real es menor, la potencia real también. Y una potencia alta no valida el procedimiento por sí sola: hay que controlar también el error de falsa alarma.

## Relación con otros conceptos

- **Prerrequisito:** [Hipótesis](../h/hipotesis.md).
- **Ver también:** [Efecto](../e/efecto.md), [Ventana](../v/ventana.md), [Benchmark](../b/benchmark.md), [Capacidad de mejora](../c/capacidad-de-mejora.md), [Cuello de botella](../c/cuello-de-botella.md), [Intervención sobre el sistema](../i/intervencion-sobre-el-sistema.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P01-C010 — Rendimiento, consumo energético y límites físicos](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c010-rendimiento-consumo-energetico-y-limites-fisicos/README.md) — [Parte 01](../../../classes/part-01-computadores-y-representacion-de-informacion/README.md), Computadores y representación de información.
- [SE-P15-C010 — Retrospectivas y mejora del sistema de trabajo](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c010-retrospectivas-y-mejora-del-sistema-de-trabajo/README.md) — [Parte 15](../../../classes/part-15-procesos-planificacion-y-estimacion/README.md), Procesos, planificación y estimación.
- [SE-P40-C005 — Entrega y despliegue continuos](../../../classes/part-40-ci-cd-iac-y-platform-engineering/se-p40-c005-entrega-y-despliegue-continuos/README.md) — [Parte 40](../../../classes/part-40-ci-cd-iac-y-platform-engineering/README.md), CI/CD, IaC y platform engineering.
- [SE-P42-C001 — Principios de la ingeniería del caos: estado estable e hipótesis](../../../classes/part-42-ingenieria-del-caos/se-p42-c001-principios-de-la-ingenieria-del-caos-estado-estable-e-hipotesis/README.md) — [Parte 42](../../../classes/part-42-ingenieria-del-caos/README.md), Ingeniería del caos.
- [SE-P48-C009 — Observabilidad y evals del propio harness](../../../classes/part-48-harness-y-agentic-engineering/se-p48-c009-observabilidad-y-evals-del-propio-harness/README.md) — [Parte 48](../../../classes/part-48-harness-y-agentic-engineering/README.md), Harness y agentic engineering.
- [SE-P49-C009 — Evals y LLMOps de sistemas con LLM](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c009-evals-y-llmops-de-sistemas-con-llm/README.md) — [Parte 49](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/README.md), Patrones agénticos y sistemas con LLM.
- [SE-P50-C007 — Despliegue seguro de modelos: shadow, canary y rollback](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c007-despliegue-seguro-de-modelos-shadow-canary-y-rollback/README.md) — [Parte 50](../../../classes/part-50-machine-learning-en-produccion-y-mlops/README.md), Machine learning en producción y MLOps.

**También se usa en** (24 clases más lo mencionan; las que más):

[SE-P14-C010](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c010-investigacion-de-usabilidad-y-medicion/README.md), [SE-P10-C007](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c007-prototipos-experimentos-y-reduccion-de-incertidumbre/README.md), [SE-P42-C002](../../../classes/part-42-ingenieria-del-caos/se-p42-c002-disenar-experimentos-de-fallo-alcance-y-radio-de-impacto/README.md), [SE-P11-C007](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c007-north-star-guardrails-y-metricas-contrarias/README.md), [SE-P46-C011](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c011-taller-comparar-flujos-manual-asistido-y-automatizado/README.md), [SE-P01-C002](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c002-bits-bytes-bases-numericas-y-representacion/README.md), [SE-P15-C008](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c008-definition-of-ready-done-y-aceptacion/README.md), [SE-P33-C008](../../../classes/part-33-cloud-plataforma-e-infraestructura/se-p33-c008-escalado-capacidad-y-costos/README.md).

**Aparece en los casos de estudio:** [Netflix](../../../casos/exito/netflix.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Principles of Chaos Engineering](https://principlesofchaos.org/) — estado estable, hipótesis y salida medible; autoridad: documento vivo de la comunidad de ingeniería del caos.
- [Netflix: «Chaos Engineering Upgraded»](https://netflixtechblog.com/chaos-engineering-upgraded-878d341f15fa) — ejemplo de experimento con estado estable, hipótesis y grupo de control; autoridad: blog de ingeniería de Netflix.
- [Google SRE: Service Level Objectives](https://sre.google/sre-book/service-level-objectives/) — indicadores, ventanas y percentiles; autoridad: libro de ingeniería de confiabilidad de Google.
- [Google SRE: Embracing Risk](https://sre.google/sre-book/embracing-risk/) — presupuesto de error; autoridad: libro de ingeniería de confiabilidad de Google.
- [Python: statistics](https://docs.python.org/3/library/statistics.html) — desviación típica usada en los experimentos; autoridad: documentación de Python.

---

[↑ Glosario](../../README.md) · [← Postura del dispositivo](./postura-del-dispositivo.md) · [Potencia estadística →](./potencia-estadistica.md)
