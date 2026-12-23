# Cola larga

[↑ Glosario](../../README.md) · [← Cola justa](./cola-justa.md) · [Cola y disciplina fifo →](./cola-y-disciplina-fifo.md)

> **Tipo:** concepto · **Nivel:** apoyo · **Profundidad:** compuesta desde las clases · **Familia:** D — Superficies y formas de software · **Primera aparición:** [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md)

## Definición

Porción de las solicitudes más lentas de una distribución, que domina el tiempo que perciben los clientes en servicios compuestos.

Definición de trabajo de [SE-P20-C001 — Responsabilidades y fronteras del backend](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c001-responsabilidades-y-fronteras-del-backend/README.md).

El programa usa el término con matices según la clase; el sentido principal es el anterior y los demás lo precisan:

- En [SE-P49-C010 — Costo, latencia y seguridad en sistemas con LLM](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c010-costo-latencia-y-seguridad-en-sistemas-con-llm/README.md): Distribución donde una fracción pequeña de observaciones es mucho mayor que la mediana.

## Por qué importa

En [SE-P20-C001 — Responsabilidades y fronteras del backend](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c001-responsabilidades-y-fronteras-del-backend/README.md), el tema «Frontera síncrona y diferida» importa porque todo paso que está antes de la respuesta suma su latencia y su cola larga al tiempo que ve el cliente.

## Cómo funciona

Según [SE-P20-C001 — Responsabilidades y fronteras del backend](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c001-responsabilidades-y-fronteras-del-backend/README.md):

Traslada el experimento a otro de los dominios persistentes (por ejemplo, un servicio de pedidos que cobra, reserva existencias y envía un aviso): cambia los pasos y conserva el procedimiento de enumerar los puntos de caída y medir la cola larga. La transferencia está lograda cuando explicas qué parte dependía del alta de entregas y cuál es el patrón general, no cuando el código se parece.

Según [SE-P49-C010 — Costo, latencia y seguridad en sistemas con LLM](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c010-costo-latencia-y-seguridad-en-sistemas-con-llm/README.md):

La latencia de una llamada a un modelo no es un número sino una distribución con **cola larga**: la mayoría responde en torno a la mediana y una fracción tarda mucho más. En la simulación (log-normal con mediana de 1,2 s más 0,2 s de herramienta), una llamada tiene mediana 1,40 s, p95 3,50 s y p99 5,11 s. Encadenar llamadas suma: cinco llamadas dan mediana 7,90 s, p95 12,05 s y p99 14,48 s; ocho, mediana 12,74 s y p95 17,97 s. El p95 crece más despacio que la mediana relativa porque las colas se promedian entre llamadas, pero el tiempo absoluto que espera el 5 % más desafortunado supera los 12 segundos con cinco pasos.

## Ejemplo

Caso medido en la sección «Cadena síncrona frente a trabajo diferido: la cola larga» de [SE-P20-C001 — Responsabilidades y fronteras del backend](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c001-responsabilidades-y-fronteras-del-backend/README.md):

El alta síncrona hace cuatro pasos: base de datos (mediana 8 ms, dispersión log-normal 0,4), análisis de archivo (mediana 400 ms, 0,6), envío de correo (mediana 150 ms, 0,5, y una proporción de envíos que tardan 5 s) y respuesta. La versión diferida solo hace base de datos y encolado (mediana 2 ms). Se simulan 100 000 solicitudes por escenario con semilla 241 y un tiempo máximo del cliente de 1 s.

## Errores y confusiones comunes

Ningún error de las clases nombra este término; estos son los errores frecuentes del tema donde se enseña ([SE-P20-C001 — Responsabilidades y fronteras del backend](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c001-responsabilidades-y-fronteras-del-backend/README.md)) son:

- **Estudiantes ven «tiempo agotado» pero la entrega existe** — causa: la cadena síncrona termina después de que el cliente se rindió. Corrección: responder tras guardar y encolar; devolver el identificador para consultar el estado.
- **Hay archivos sin fila en el almacenamiento** — causa: el archivo se escribe y el proceso cae antes de insertar la fila. Corrección: escribir el archivo con nombre por huella y limpiar huérfanos con una tarea periódica.

## Límites y cuándo no aplica

Lo que las clases dicen sobre dónde deja de valer este término:

- La latencia de una llamada a un modelo no es un número sino una distribución con **cola larga**: la mayoría responde en torno a la mediana y una fracción tarda mucho más. ([SE-P49-C010](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c010-costo-latencia-y-seguridad-en-sistemas-con-llm/README.md))

## Relación con otros conceptos

- **Prerrequisito:** las clases previas [SE-P19-C012](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c012-proyecto-aplicacion-web-accesible-y-offline/README.md) (sin término del glosario que lo sustituya).
- **Ver también:** [Observación](../o/observacion.md), [Servicio](../s/servicio.md), [Backend](../b/backend.md), [Caché de prefijo](./cache-de-prefijo.md), [Contrato público](./contrato-publico.md), [Entrega al menos una vez](../e/entrega-al-menos-una-vez.md).
- **Se confunde con:** las clases no registran una confusión específica; contrasta su definición con la de los conceptos de «Ver también».

## Dónde se enseña

**Se define o se desarrolla en:**

- [SE-P20-C001 — Responsabilidades y fronteras del backend](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c001-responsabilidades-y-fronteras-del-backend/README.md) — [Parte 20](../../../classes/part-20-backend-apis-y-procesamiento-asincrono/README.md), Backend, APIs y procesamiento asíncrono.
- [SE-P49-C010 — Costo, latencia y seguridad en sistemas con LLM](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/se-p49-c010-costo-latencia-y-seguridad-en-sistemas-con-llm/README.md) — [Parte 49](../../../classes/part-49-patrones-agenticos-y-sistemas-con-llm/README.md), Patrones agénticos y sistemas con LLM.

**También se usa en** (36 clases más lo mencionan; las que más):

[SE-P31-C004](../../../classes/part-31-integracion-eventos-y-mensajeria/se-p31-c004-entrega-orden-duplicacion-y-semanticas/README.md), [SE-P15-C009](../../../classes/part-15-procesos-planificacion-y-estimacion/se-p15-c009-metricas-de-flujo-calidad-y-resultados/README.md), [SE-P34-C007](../../../classes/part-34-saas-y-plataformas-de-producto/se-p34-c007-precios-empaquetado-y-limites-por-plan/README.md), [SE-P42-C001](../../../classes/part-42-ingenieria-del-caos/se-p42-c001-principios-de-la-ingenieria-del-caos-estado-estable-e-hipotesis/README.md), [SE-P19-C007](../../../classes/part-19-web-frontend-y-aplicaciones-progresivas/se-p19-c007-rendimiento-web-y-presupuestos/README.md), [SE-P32-C009](../../../classes/part-32-concurrencia-y-sistemas-distribuidos/se-p32-c009-replicacion-sharding-y-balanceo/README.md), [SE-P39-C009](../../../classes/part-39-build-release-y-cadena-de-suministro/se-p39-c009-instaladores-paquetes-y-actualizaciones/README.md), [SE-P44-C005](../../../classes/part-44-gestion-liderazgo-y-practica-profesional/se-p44-c005-estimacion-organizacional-y-compromisos/README.md).

**Aparece en los casos de estudio:** [Spotify](../../../casos/exito/spotify.md).

## Sinónimos y traducción

El programa no registra sinónimos ni traducciones distintas de la forma del título.

## Fuentes

Fuentes de las clases donde se enseña (cada una respalda el mecanismo que su clase indica):

- [Dean y Barroso, «The tail at scale» (CACM, 2013)](https://doi.org/10.1145/2408776.2408794) — latencia de servicios compuestos y cola larga; autoridad: Communications of the ACM.
- [HTTP Semantics (RFC 9110)](https://www.rfc-editor.org/rfc/rfc9110) — significado de 201, 202 y 503 y de los métodos HTTP; autoridad: IETF.
- [Python: sqlite3](https://docs.python.org/3/library/sqlite3.html) — transacciones, `with` y revertir; autoridad: Python Software Foundation.
- [Python: http.server](https://docs.python.org/3/library/http.server.html) — servidores HTTP de laboratorio; autoridad: Python Software Foundation.
- [Python: threading](https://docs.python.org/3/library/threading.html) — hilos y semáforos del experimento de capacidad; autoridad: Python Software Foundation.

---

[↑ Glosario](../../README.md) · [← Cola justa](./cola-justa.md) · [Cola y disciplina fifo →](./cola-y-disciplina-fifo.md)
