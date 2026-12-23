# Incertidumbre

[↑ Glosario](../../README.md) · [← Inbox](./inbox.md) · [Incertidumbre residual →](./incertidumbre-residual.md)

> **Tipo:** concepto · **Nivel:** troncal · **Profundidad:** desarrollada · **Familia:** A — Fundamentos de la profesión · **Primera aparición:** [Parte 00](../../../classes/part-00-ingenieria-de-software-como-profesion/README.md)

## Definición

La **incertidumbre** es la falta de conocimiento relevante para una decisión ([SE-P04-C011](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c011-taller-descomponer-un-problema-ambiguo/README.md)). [SE-P03-C011](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c011-taller-seguir-una-peticion-de-extremo-a-extremo/README.md) la precisa en diagnóstico: la parte relevante que la evidencia disponible no permite determinar. No es lo mismo que ignorancia total ni que error: es lo que queda sin saber después de usar lo que se sabe, y es parte de la decisión, no un defecto del informe.

## Por qué importa

Decidir sin reconocerla produce afirmaciones falsamente precisas; paralizarse por ella impide avanzar. [SE-P00-C006](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c006-evidencia-incertidumbre-y-pensamiento-critico-en-ingenieria/README.md) lo plantea como criterio de ingeniería: reconocer la incertidumbre no es paralizarse, sino gobernar lo que todavía no se sabe, y la decisión incluye siempre señales de parada y revisión. Cambia qué se comunica (rangos en vez de cifras únicas) y cuánto se invierte en saber más.

## Cómo funciona

[SE-P00-C006](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c006-evidencia-incertidumbre-y-pensamiento-critico-en-ingenieria/README.md) ofrece formas de expresarla: rangos, escenarios, sensibilidad o confianza argumentada. Una cifra con decimales no es más honesta si el método no permite esa precisión. La pregunta operativa es si cambiar un supuesto cambia la opción preferida (análisis de sensibilidad): si no la cambia, quizá investigar más no aporte valor; si invierte una decisión irreversible, la evidencia adicional puede ser esencial. Esa pregunta prioriza dónde reducir incertidumbre. [SE-P00-C006](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c006-evidencia-incertidumbre-y-pensamiento-critico-en-ingenieria/README.md) distingue además la **observación** (qué ocurrió), la **inferencia** (qué se concluye) y la **hipótesis**, para no mezclar lo medido con lo supuesto. En diagnóstico ([SE-P03-C011](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c011-taller-seguir-una-peticion-de-extremo-a-extremo/README.md)) se declara qué parte la evidencia no determina, y en producción de ML ([SE-P50-C004](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c004-evaluacion-sesgos-y-validacion-de-modelos/README.md)) se trata como parte de lo que se monitorea.

## Ejemplo

Una estimación de «6 semanas» presentada sola oculta la incertidumbre. Mejor: «entre 5 y 9 semanas; la cola larga depende de si el proveedor cambia su contrato (disparador conocido)». Ilustración de sensibilidad:

```python
for supuesto in (0.6, 0.8, 1.0):
    print(supuesto, decidir(supuesto))   # si la opción no cambia, saber más vale poco
```

## Errores y confusiones comunes

- **Una métrica se presenta como conclusión.** Causa: se omitieron inferencia y supuestos; corrección: separar registro, interpretación y alternativa rival ([SE-P00-C006](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c006-evidencia-incertidumbre-y-pensamiento-critico-en-ingenieria/README.md)).
- **Benchmark sin configuración.** Causa: se perdió trazabilidad; corrección: fijar datos, entorno, versiones, orden y múltiples corridas ([SE-P00-C006](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c006-evidencia-incertidumbre-y-pensamiento-critico-en-ingenieria/README.md)).
- **Confundir significancia con importancia.** Un resultado poco probable sin efecto no dice que el efecto sea grande, importante ni causal ([SE-P00-C006](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c006-evidencia-incertidumbre-y-pensamiento-critico-en-ingenieria/README.md)).

## Límites y cuándo no aplica

[SE-P00-C006](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c006-evidencia-incertidumbre-y-pensamiento-critico-en-ingenieria/README.md) no es un curso de estadística: lo útil es preguntar qué incertidumbre queda y si cambia la decisión. Expresarla con rangos requiere un método que la sustente; un rango inventado es tan engañoso como una cifra falsa. Y algunas decisiones deben tomarse con la incertidumbre intacta: esperar más tiene su propio costo.

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P00-C001](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c001-software-sistemas-y-productos-fronteras-de-la-disciplina/README.md), [SE-P00-C005](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c005-roles-especialidades-y-colaboracion-interdisciplinaria/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Evidencia](../e/evidencia.md), [Alcance](../a/alcance.md), [Confusor](../c/confusor.md), [Diagnóstico](../d/diagnostico.md), [Garantía](../g/garantia.md), [Hecho observado](../h/hecho-observado.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P00-C006 — Evidencia, incertidumbre y pensamiento crítico en ingeniería](../../../classes/part-00-ingenieria-de-software-como-profesion/se-p00-c006-evidencia-incertidumbre-y-pensamiento-critico-en-ingenieria/README.md) — [Parte 00](../../../classes/part-00-ingenieria-de-software-como-profesion/README.md), Ingeniería de software como profesión.
- [SE-P03-C011 — Taller: seguir una petición de extremo a extremo](../../../classes/part-03-redes-internet-y-protocolos/se-p03-c011-taller-seguir-una-peticion-de-extremo-a-extremo/README.md) — [Parte 03](../../../classes/part-03-redes-internet-y-protocolos/README.md), Redes, Internet y protocolos.
- [SE-P04-C011 — Taller: descomponer un problema ambiguo](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/se-p04-c011-taller-descomponer-un-problema-ambiguo/README.md) — [Parte 04](../../../classes/part-04-pensamiento-computacional-y-resolucion-de-problemas/README.md), Pensamiento computacional y resolución de problemas.
- [SE-P50-C004 — Evaluación, sesgos y validación de modelos](../../../classes/part-50-machine-learning-en-produccion-y-mlops/se-p50-c004-evaluacion-sesgos-y-validacion-de-modelos/README.md) — [Parte 50](../../../classes/part-50-machine-learning-en-produccion-y-mlops/README.md), Machine learning en producción y MLOps.

**También se usa en** (85 clases más lo mencionan; las que más):

[SE-P11-C012](../../../classes/part-11-economia-metricas-y-decisiones-de-producto/se-p11-c012-proyecto-caso-de-viabilidad-tecnico-economica/README.md), [SE-P43-C011](../../../classes/part-43-mantenimiento-y-modernizacion-legacy/se-p43-c011-taller-estabilizar-antes-de-modernizar/README.md), [SE-P10-C006](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c006-segmentacion-mercado-y-alternativas-existentes/README.md), [SE-P10-C008](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c008-priorizacion-por-valor-riesgo-y-aprendizaje/README.md), [SE-P10-C007](../../../classes/part-10-descubrimiento-y-estrategia-de-producto/se-p10-c007-prototipos-experimentos-y-reduccion-de-incertidumbre/README.md), [SE-P46-C009](../../../classes/part-46-desarrollo-de-software-asistido-por-ia/se-p46-c009-evals-de-exactitud-utilidad-costo-y-latencia/README.md), [SE-P51-C009](../../../classes/part-51-arquitectura-empresarial-y-de-soluciones/se-p51-c009-decision-arquitectonica-matriz-ponderada-sensibilidad-y-adr/README.md), [SE-P14-C010](../../../classes/part-14-experiencia-accesibilidad-e-internacionalizacion/se-p14-c010-investigacion-de-usabilidad-y-medicion/README.md).

**Aparece en los casos de estudio:** [Airbnb](../../../casos/exito/airbnb.md), [Therac-25](../../../casos/fallo/therac-25.md), [Quibi](../../../casos/fallo/quibi.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [SWEBOK Guide v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering) — sitúa la decisión dentro de construcción, diseño, pruebas y práctica profesional de ingeniería de software.
- [MIT 6.042J — Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/) — aporta lógica, inducción, relaciones, grafos y técnicas de demostración aplicadas.
- [RFC 1122 — Requirements for Internet Hosts: Communication Layers](https://www.rfc-editor.org/rfc/rfc1122) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.
- [RFC 1034 — Domain Names: Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.
- [RFC 9293 — Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.

---

[↑ Glosario](../../README.md) · [← Inbox](./inbox.md) · [Incertidumbre residual →](./incertidumbre-residual.md)
