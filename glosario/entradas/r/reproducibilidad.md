# Reproducibilidad

[↑ Glosario](../../README.md) · [← Reproducción y revisión](./reproduccion-y-revision.md) · [Reproducibilidad entre sistemas →](./reproducibilidad-entre-sistemas.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 00](../../../classes/part-00-ingenieria-de-software-como-profesion/README.md)

## Definición

La **reproducibilidad** es la capacidad de obtener el mismo resultado con el mismo código y los mismos datos ([SE-P36-C012](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c012-proyecto-informe-reproducible-de-calidad/README.md)). [SE-P00-C006](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c006-evidencia-incertidumbre-y-pensamiento-critico-en-ingenieria/README.md) la presenta como la posibilidad de repetir un método con información suficiente. Es una propiedad que se demuestra, no que se declara: se comprueba haciendo que otra persona, u otro entorno, repita el procedimiento y comparando el resultado.

## Por qué importa

Un resultado que no se puede reproducir no se puede auditar, depurar ni confiar en él. Las comparaciones entre versiones, los benchmarks y los informes dependen de ello. Cambia qué se registra al producir un artefacto: versiones, entradas, orden, codificación y entorno, no solo el código.

## Cómo funciona

La reproducibilidad exige controlar las fuentes de variación. [SE-P36-C012](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c012-proyecto-informe-reproducible-de-calidad/README.md) clasifica ocho artefactos comparados: idénticos, diferentes por un defecto de escritura (corregible), diferentes por su naturaleza (por ejemplo, una fecha de generación) y diferentes por diseño. Al pasar de dos ejecuciones en el mismo sistema a Windows frente a Ubuntu, la parte idéntica se reduce: el entorno es una fuente de variación. La parte roja (defectos de escritura) se puede corregir, por ejemplo con escritura determinista.

[SE-P41-C016](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c016-proyecto-operacion-observable-y-recuperable/README.md) indica prácticas concretas: serializar con claves ordenadas y UTF-8 y declarar las versiones, para que la huella no cambie entre sistemas por codificación, orden o versión no declarados. La causa de las diferencias suele ser un valor por defecto del entorno que nadie fijó.

## Ejemplo

```python
import json, hashlib
datos = {"b": 1, "a": 2}
s = json.dumps(datos, sort_keys=True, ensure_ascii=False).encode("utf-8")
print(hashlib.sha256(s).hexdigest())      # igual en Windows y en Linux
```

Sin `sort_keys` ni codificación explícita, la huella puede variar con el orden de inserción o la configuración regional.

## Errores y confusiones comunes

- **La huella cambia entre sistemas.** Causa: codificación, orden o versión no declarados; corrección: serializar con claves ordenadas y UTF-8 y declarar las versiones ([SE-P41-C016](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c016-proyecto-operacion-observable-y-recuperable/README.md)).
- **El validador da 0 problemas y el ejercicio falla.** Causa: solo comprueba existencia y forma; corrección: añadir coincidencias de significado verificables ([SE-P41-C016](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c016-proyecto-operacion-observable-y-recuperable/README.md)).
- **Confundirla con repetición o replicación.** [SE-P24-C001](../../../classes/part-24-software-especializado-y-dominios/se-p24-c001-software-cientifico-y-reproducibilidad/README.md) los separa: repetir, reproducir y replicar fallan por razones distintas.

## Límites y cuándo no aplica

Los resultados de [SE-P36-C012](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c012-proyecto-informe-reproducible-de-calidad/README.md) son de dos sistemas en un equipo, con una versión de Python en cada uno: otras versiones, sistemas de archivos o configuraciones regionales podrían cambiarlos. La reproducibilidad byte a byte de un informe con gráficos binarios exige controlar además fechas incrustadas y versiones de bibliotecas. Y no todo debe ser reproducible bit a bit: a veces basta una tolerancia declarada.

## Relación con otros conceptos

- **Prerrequisito:** [Capacidad](../c/capacidad.md).
- **Ver también:** [Método](../m/metodo.md), [Resultado](./resultado.md), [Confusor](../c/confusor.md), [Defecto sembrado](../d/defecto-sembrado.md), [Expediente](../e/expediente.md), [Falso negativo](../f/falso-negativo.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P00-C006 — Evidencia, incertidumbre y pensamiento crítico en ingeniería](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c006-evidencia-incertidumbre-y-pensamiento-critico-en-ingenieria/README.md) — [Parte 00](../../../classes/part-00-ingenieria-de-software-como-profesion/README.md), Ingeniería de software como profesión.
- [SE-P34-C012 — Taller y proyecto integrador: producto SaaS mínimo con evidencia](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c012-taller-y-proyecto-integrador-producto-saas-minimo-con-evidencia/README.md) — [Parte 34](../../../classes/part-34-saas-y-plataformas-de-producto/README.md), SaaS y plataformas de producto.
- [SE-P36-C012 — Proyecto: informe reproducible de calidad](../../../classes/part-36-calidad-rendimiento-y-resiliencia/se-p36-c012-proyecto-informe-reproducible-de-calidad/README.md) — [Parte 36](../../../classes/part-36-calidad-rendimiento-y-resiliencia/README.md), Calidad, rendimiento y resiliencia.
- [SE-P41-C016 — Proyecto: operación observable y recuperable](../../../classes/part-41-observabilidad-sre-e-incidentes/se-p41-c016-proyecto-operacion-observable-y-recuperable/README.md) — [Parte 41](../../../classes/part-41-observabilidad-sre-e-incidentes/README.md), Observabilidad, SRE e incidentes.

**También se usa en** (31 clases más lo mencionan; las que más):

[SE-P50-C003](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c003-experimentos-y-entrenamiento-reproducible/README.md), [SE-P24-C001](../../../classes/part-24-software-especializado-y-dominios/se-p24-c001-software-cientifico-y-reproducibilidad/README.md), [SE-P39-C001](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c001-build-reproducible-y-hermetico/README.md), [SE-P22-C012](../../../classes/part-22-embedded-iot-y-tiempo-real/se-p22-c012-proyecto-dispositivo-simulado-operable-y-actualizable/README.md), [SE-P01-C011](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c011-taller-observar-un-programa-desde-el-codigo-hasta-la-maquina/README.md), [SE-P01-C012](../../../classes/part-01-computadores-y-representacion-de-informacion/se-p01-c012-proyecto-informe-reproducible-de-comportamiento-y-recursos/README.md), [SE-P09-C012](../../../classes/part-09-bibliotecas-paquetes-sdk-y-automatizacion/se-p09-c012-proyecto-sdk-y-cli-con-compatibilidad-verificada/README.md), [SE-P24-C002](../../../classes/part-24-software-especializado-y-dominios/se-p24-c002-ingenieria-de-datos-y-procesamiento-analitico/README.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Peng, «Reproducible research in computational science»](https://doi.org/10.1126/science.1213847) — espectro de reproducibilidad; autoridad: Science, 2011.
- [Google SRE Workbook: Implementing SLOs](https://sre.google/workbook/implementing-slos/) — documentación de SLI, SLO y política; autoridad: Google, SRE Workbook.
- [Google SRE: Managing Incidents](https://sre.google/sre-book/managing-incidents/) — roles y gestión de incidentes; autoridad: libro de ingeniería de confiabilidad de Google.
- [Google SRE: Postmortem Culture](https://sre.google/sre-book/postmortem-culture/) — postmortems sin culpa y seguimiento; autoridad: libro de ingeniería de confiabilidad de Google.
- [NIST SP 800-34 Rev. 1](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final) — planes de contingencia, pruebas y ejercicios; autoridad: NIST.

---

[↑ Glosario](../../README.md) · [← Reproducción y revisión](./reproduccion-y-revision.md) · [Reproducibilidad entre sistemas →](./reproducibilidad-entre-sistemas.md)
