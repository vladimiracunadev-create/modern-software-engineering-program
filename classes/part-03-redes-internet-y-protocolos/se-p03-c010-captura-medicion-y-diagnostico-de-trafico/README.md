# SE-P03-C010 — Captura, medición y diagnóstico de tráfico

[← SE-P03-C009 — Sockets, conexiones persistentes y tiempo real](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-03-redes-internet-y-protocolos/se-p03-c009-sockets-conexiones-persistentes-y-tiempo-real/README.md) · [↑ Parte 03](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-03-redes-internet-y-protocolos/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P03-C010.html) · [SE-P03-C011 — Taller: seguir una petición de extremo a extremo →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-03-redes-internet-y-protocolos/se-p03-c011-taller-seguir-una-peticion-de-extremo-a-extremo/README.md)


## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para capturar y medir tráfico con una pregunta previa y distinguir ausencia de evidencia de evidencia de ausencia.

**Por qué aparece aquí.** Se sitúa después de **Sockets, conexiones persistentes y tiempo real** y antes de **Taller: seguir una petición de extremo a extremo**: convierte el conocimiento anterior en una decisión observable que la clase siguiente podrá reutilizar. La continuidad se comprueba en el artefacto, no por compartir vocabulario.

**Error conceptual que debe corregir.** Filtrar hasta encontrar la hipótesis preferida o interpretar cifrado como falta de tráfico.

**Secuencia de aprendizaje.** Antes de leer la solución, el estudiante predice el resultado del caso normal y del error conceptual anterior. Luego explica un caso resuelto paso a paso, construye un contraejemplo que cambie la decisión y, sin consultar el texto, reconstruye el mecanismo y lo aplica a una entrada nueva. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación tras una demora; y [Education for Life and Work](https://nap.nationalacademies.org/resource/13398/dbasse_084153.pdf) exige devolución que explique la causa del error.

**Evidencia de aprendizaje.** Capture-notes.md con interfaz, filtro, reloj, paquetes y conclusión acotada. Debe contener predicción previa, observación, explicación causal, contraejemplo, criterio de aceptación y una nota de qué dato haría cambiar la conclusión.

**Límite de la conclusión.** Una captura puede perder paquetes y no revela payload cifrado.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [RFC 1122 — Requirements for Internet Hosts: Communication Layers](https://www.rfc-editor.org/rfc/rfc1122) | define la semántica normativa del protocolo nombrado en el título y sus límites interoperables | No demuestra por sí sola que el artefacto del estudiante sea correcto. |
| [RFC 9293 — Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293) | define la semántica normativa del protocolo nombrado en el título y sus límites interoperables | No demuestra por sí sola que el artefacto del estudiante sea correcto. |
| [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110) | define la semántica normativa del protocolo nombrado en el título y sus límites interoperables | No demuestra por sí sola que el artefacto del estudiante sea correcto. |

## Antes de empezar

Esta clase continúa la **petición observable de extremo a extremo de la [Parte 3](../README.md)**. No estudia redes como una lista de siglas: añade una decisión concreta al mismo recorrido y obliga a explicar dónde nace cada señal. Conserva una bitácora con cuatro columnas —hecho, interpretación, hipótesis rival y próxima prueba—; si una conclusión no apunta a evidencia, todavía no es diagnóstico.

## Prerrequisitos

- Haber completado `SE-P03-C009` o poder explicar su evidencia principal.
- Trabajar solo contra `localhost`, una red propia o un destino con autorización expresa.
- Disponer de navegador, `curl` y herramientas equivalentes del sistema; registra versiones y plataforma.

## Problema auténtico

La petición observable de extremo a extremo está «lento» de forma intermitente. Una captura enorme contiene datos sensibles y aun así no indica si el tiempo se pierde en DNS, conexión, TLS, servidor o descarga. El equipo necesita una estrategia mínima, temporal y correlacionada.

## Objetivos observables

Al terminar podrás:

1. definir latencia, RTT, pérdida, throughput y tiempo por fase;
2. diseñar capturas con alcance y filtros;
3. correlacionar observaciones entre cliente e intermediario;
4. reconocer sesgos de reloj, punto de captura y cifrado;
5. comunicar límites y una siguiente prueba sin presentar inferencias como hechos.

## Mapa conceptual

![Diagrama de flujo con 6 pasos. Recorrido: «Intento de comunicación»; luego «Observación localizada»; luego «Hipótesis y alternativa»; luego «Prueba discriminante»; luego «Decisión reversible»; luego «Evidencia para la siguiente clase». Retornos: «Prueba discriminante» lleva a «Hipótesis y alternativa» (no separa hipótesis).](../../../site/assets/figures/mermaid-161a010299.svg)

El ciclo evita el diagnóstico por intuición. La observación se ubica antes de interpretarse; la prueba debe producir resultados diferentes bajo hipótesis rivales; la decisión conserva una salida de recuperación. En esta clase la pregunta rectora es: **¿Qué medición diferencia las hipótesis sin convertir la observación en un riesgo?**

## Temas y por qué importan

| Núcleo | Pregunta de trabajo | Evidencia esperada |
|---|---|---|
| alcance | ¿dónde es válido este identificador o estado? | mapa de fronteras |
| mecanismo | ¿qué entrada produce qué transición? | secuencia comentada |
| garantía | ¿qué promete el protocolo y qué no? | ejemplo y contraejemplo |
| diagnóstico | ¿qué prueba separa causas plausibles? | comparación reproducible |
| operación | ¿cómo falla, se limita y se recupera? | caso sano, degradado y restaurado |
## Conceptos y decisiones

### 1. Métrica antes que herramienta

«Lento» debe traducirse a una variable y una población: p95 del tiempo a primer byte para cierta operación, por ejemplo. Promedio oculta colas largas. Throughput no es ancho de banda teórico, y RTT no es tiempo completo de una transacción.

### 2. Descomposición temporal

Una petición puede medirse en DNS, conexión, TLS, envío, espera del primer byte y transferencia. Las fases se solapan bajo reutilización, HTTP/2 o QUIC; por eso `0 ms de connect` puede significar conexión existente, no velocidad infinita.

### 3. Punto de observación

Una captura en cliente ve antes del túnel o después según interfaz; una en servidor observa otra dirección y otro reloj. Offload puede mostrar checksums aparentes incorrectos o segmentos agregados. La ausencia en un punto no demuestra que el paquete nunca existió.

### 4. Filtros y minimización

El filtro de captura limita qué entra; el filtro de visualización solo oculta después de recolectar. Se debe acotar interfaz, host, puerto, duración y tamaño, preferir metadatos y borrar payloads no necesarios. Nunca se captura tráfico de otras personas sin autorización.

### 5. Correlación y causalidad

Un ID de petición une logs de aplicación y proxy; tuplas y tiempos aproximados unen capas inferiores. Correlación temporal orienta, pero pérdida observada cerca del cliente puede originarse antes o después. Una hipótesis mejora al predecir otra señal y sobrevivir una prueba controlada.

### La variación entre mediciones de una misma petición

Una sola medición de red es una anécdota. Cinco ejecuciones consecutivas de `curl -w` contra `https://example.com` dieron, por fase y en milisegundos: DNS entre 8 y 10; TCP entre 131 y 159; TLS entre 142 y 149; espera del primer byte entre 137 y 169; y total entre 426 y 480. La fase TCP, por ejemplo, varió 28 ms entre la mejor y la peor ejecución: con una sola medición, una diferencia de 20 ms entre dos configuraciones se habría tomado por una mejora real.
La práctica correcta es repetir, conservar *todas* las muestras, resumir con la mediana y el rango y declarar el entorno (red, hora, caché de DNS, conexión nueva o reutilizada).

![Cinco ejecuciones seguidas de curl -w contra https://example.com, con una línea por fase: el TCP tarda entre 131 y 159 ms, TLS entre 142 y 149 ms, la espera entre 137 y 169 ms y el total entre 426 y 480 ms.](../../../content/part-03/figures/se-p03-c010-variacion-por-fase.svg)

**Cómo leer la figura.** Cada línea es una fase de la petición y el eje horizontal, la ejecución: las líneas casi planas muestran poca variación y el total sube en la segunda ejecución. Los valores son intervalos (no acumulados) y los rangos por fase están en la nota. **Dónde deja de valer:** cinco ejecuciones en pocos segundos no capturan variaciones por hora del día, congestión ni cambios de ruta; para eso se repite en distintos momentos. Y los percentiles altos (p95, p99) necesitan muchas más muestras que cinco.

### Ida y vuelta, pérdida y pruebas dirigidas

`ping` mide el tiempo de ida y vuelta de paquetes ICMP. Diez pings a `example.com` dieron: sin pérdida (0 %), mínimo 129 ms, media 146 ms y máximo 176 ms; con la bandera DF, paquetes de 1372 y 1472 bytes respondieron en 143 y 164 ms. El RTT mínimo es la mejor estimación de la latencia de propagación; la diferencia con el máximo es *jitter* o cola de espera. Pero ICMP puede recibir un trato distinto del tráfico de aplicación (algunos
sistemas lo priorizan o lo limitan), de modo que el RTT de `ping` orienta y no sustituye la medición con la aplicación. Una ausencia de respuesta no distingue pérdida, filtrado de ICMP o una ruta rota; se complementa con pruebas dirigidas al puerto y protocolo reales.

![Barras horizontales con diez pings reales a example.com, sin pérdida, de RTT mínimo 129 ms, medio 146 ms y máximo 176 ms, y dos pings con la bandera DF cuyos paquetes de 1372 y 1472 bytes pasaron en 143 y 164 ms.](../../../content/part-03/figures/se-p03-c010-rtt-y-perdida.svg)

**Cómo leer la figura.** Cada barra es un tiempo de ida y vuelta en milisegundos: las tres primeras resumen diez pings (mínimo, medio y máximo) y las dos últimas son pings con DF de 1372 y 1472 bytes. **Dónde deja de valer:** diez pings no estiman una pérdida del 0,1 % (haría falta mucho más tráfico); un 0 % en una muestra pequeña es «no observada», no «inexistente». Y el tamaño del paquete influye en la latencia de enlaces lentos, no visible en este rango.

### Dónde se observa: cada punto de vista ve algo distinto

Medir exige elegir el punto de observación. En el cliente (`curl -w`, temporizadores de la aplicación) se ven las fases pero no lo que pasó en el servidor. En el servidor (registros con un identificador de petición) se ve cuándo llegó y cuánto tardó el procesamiento, pero no lo previo. En el sistema operativo (`ss -tan`) se ven estados y colas de conexión, no el contenido ni los tiempos de red. En la red (captura de paquetes) se ven segmentos, retransmisiones y ventanas, con el costo de exigir permisos y de capturar datos
sensibles. En este diagnóstico no hizo falta una captura: los tiempos por fase y los estados de socket respondieron la pregunta. Cuando una captura es necesaria, se limita a la interfaz, el destino y el tiempo mínimos, se filtran los campos y se redactan cookies, tokens y direcciones.

![Cuatro puntos de observación, cada uno con lo que ve y lo que no ve: el cliente (curl -w), el servidor (registros), el sistema operativo (ss) y la red (captura de paquetes, no ejecutada aquí); el color del centro indica si se midió, se simuló en el laboratorio o no se ejecutó.](../../../content/part-03/figures/se-p03-c010-puntos-de-observacion.svg)

**Cómo leer la figura.** Cada fila va de un punto de vista (con su estado) a lo que ve y a lo que no ve; el color del centro indica si se midió (teal), se simuló en el laboratorio local (dorado) o no se ejecutó (gris). **Dónde deja de valer:** no se ejecutó ninguna captura de paquetes (no estaban disponibles herramientas autorizadas en este equipo), así que las afirmaciones sobre retransmisiones o ventanas son conceptuales, no medidas. Y correlacionar eventos de dos puntos exige un identificador común o relojes sincronizados ([SE-P02-C009](../../part-02-sistemas-operativos-terminal-y-automatizacion-base/se-p02-c009-logs-del-sistema-y-diagnostico-de-fallos/README.md)).

## Definiciones de trabajo

- **[latencia](../../../glosario/entradas/l/latencia.md):** tiempo entre un inicio definido y un resultado definido.
- **[RTT](../../../glosario/entradas/r/rtt.md):** tiempo aproximado de ida y vuelta.
- **[throughput](../../../glosario/entradas/t/throughput.md):** cantidad útil transferida por unidad de tiempo.
- **[punto de captura](../../../glosario/entradas/p/punto-de-captura.md):** ubicación e interfaz desde la que se observa tráfico.
- **[correlación](../../../glosario/entradas/c/correlacion.md):** vínculo entre señales que podrían pertenecer al mismo evento.

Estas definiciones son operativas: precisan el uso dentro de la petición observable de extremo a extremo y deben leerse junto a las fuentes. No convierten un término histórico o dependiente de implementación en una garantía universal.

## Ejemplo mínimo

Ejecuta `curl` con tiempos de resolución, conexión, TLS, primer byte y total contra un destino autorizado. Repite cinco veces, conserva mediana y rango, e indica si hubo reutilización.

El ejemplo se acepta cuando incluye predicción previa, salida relevante y explicación de qué hipótesis descarta. Copiar una salida sin interpretación no demuestra comprensión.

## Ejemplo profesional

La petición observable de extremo a extremo define un presupuesto de 800 ms: 100 DNS, 100 conexión/TLS, 400 procesamiento y 200 transferencia. La traza de incidente usa un ID, zona horaria, reloj monotónico local y ventana de dos minutos. Solo si la fase rompe presupuesto se solicita evidencia más invasiva.

La diferencia profesional es la trazabilidad: la decisión conecta requisito, mecanismo, señal, riesgo y recuperación. El equipo puede cambiar de herramienta sin perder el razonamiento.

## Práctica guiada

1. formula dos hipótesis que predigan fases distintas.
2. mide una línea base repetida.
3. aplica un filtro de captura a tráfico propio local.
4. marca SYN, handshake TLS cifrado y mensajes visibles.
5. redacta un informe que separe observado, inferido y desconocido.
6. entrega `trace.md` con comandos redactados, marcas de tiempo y condiciones de repetición.

## Ejercicios

1. **Variación:** con cinco mediciones por fase, calcula mediana y rango y decide si una diferencia de 20 ms entre dos configuraciones es creíble.
2. **Punto de vista:** elige el punto de observación para cada pregunta: «¿tardó el servidor?», «¿hubo retransmisiones?», «¿cuántas conexiones están en `CLOSE-WAIT`?».
3. **Pérdida:** estima cuántos paquetes necesitas enviar para observar una pérdida del 1 % con una confianza razonable y explica tu razonamiento.
4. **Minimización:** diseña un filtro de captura que conserve lo necesario para un diagnóstico de TCP y excluya el contenido de las aplicaciones.

## Reto verificable

Entrega una traza comentada que permita a otra persona responder: qué se intentó, qué frontera se observó, qué garantía aplicaba, qué falló, qué alternativa fue descartada y cómo se restauró el estado. La persona revisora debe poder repetir al menos una prueba sin instrucciones orales.

## Demostración guiada

1. Predice el primer evento observable y el resultado sano.
2. Ejecuta una sola petición de la petición observable de extremo a extremo y asigna cada marca a una frontera.
3. Introduce el fallo controlado descrito abajo.
4. Compara por **primera divergencia**, no por cantidad de errores posteriores.
5. Restaura, repite y conserva evidencia de recuperación.

Una demostración que no incluye restauración solo prueba cómo romper el laboratorio.

## Preguntas frecuentes

### ¿Cuántas mediciones necesito?

Las suficientes para que la mediana y el rango sean estables ante una repetición. Para fases de red de decenas de milisegundos, entre diez y treinta suele bastar para comparar medianas; para percentiles altos, cientos o miles. Se registran todas las muestras y se declara el momento y la red.

### ¿Por qué el RTT de `ping` no coincide con la latencia de mi aplicación?

Porque ICMP puede tratarse distinto, porque la aplicación añade fases (DNS, TLS, procesamiento) y porque un intermediario puede responder ICMP en nombre del destino. El `ping` da una referencia del camino, no de la aplicación.

### ¿Necesito una captura de paquetes para diagnosticar?

Muchas veces no: los tiempos por fase, los estados de socket y los registros con correlación bastan. Una captura se justifica cuando hay que ver retransmisiones, ventanas o un protocolo que no se puede inferir, y se hace con autorización, mínima y redactada.

### ¿La causalidad se deduce de que dos eventos coincidan en el tiempo?

No. La coincidencia temporal es una pista. Para una causa se necesita una hipótesis con una predicción y una intervención controlada (por ejemplo, quitar el factor y observar si el síntoma desaparece).
## Fallo controlado y diagnóstico

Introduce 300 ms de demora en un servidor local, no en toda la máquina. Comprueba aumento en espera del primer byte y no en DNS. Retira la demora y repite; conserva ambas series.

Registra estado previo, acción, síntoma, primera divergencia, causa, corrección y estado posterior. Si la acción afecta red compartida, requiere privilegios amplios o no tiene rollback probado, reemplázala por una simulación local.


Una práctica mide la variación de forma controlada. Ejecuta diez veces la misma petición `curl -w` contra un destino propio o `example.com`, guarda los valores crudos en un CSV y calcula mediana, mínimo y máximo por fase. **Síntoma:** una fase varía más de lo esperado. **Hipótesis:** ruido de red, caché de DNS o conexión nueva. **Prueba:** repite con el nombre ya resuelto, y compara con una conexión reutilizada. **Corrección de método:** reporta mediana y rango, no el mejor valor, y declara
el momento y el entorno. Añade una comparación antes/después de un cambio y decide con una regla escrita de antemano (por ejemplo, «mejora si la mediana baja y los rangos no se solapan»), como en `SE-P01-C012`.

## Errores comunes y cómo corregirlos

| Síntoma | Causa | Corrección |
|---|---|---|
| Concluir una mejora con una sola medición | Se ignora la variación entre ejecuciones | Repetir y comparar medianas y rangos |
| Reportar solo el mejor valor | Sesgo de selección | Conservar todas las muestras y resumir con mediana y rango |
| «Sin pérdida» tras diez pings | La muestra es demasiado pequeña | Declarar «no observada» y aumentar la muestra |
| Capturar todo el tráfico «por si acaso» | Aumenta el riesgo y el ruido | Limitar interfaz, destino, tiempo y campos; redactar datos |
| Atribuir causa por coincidencia temporal | La correlación no es causalidad | Plantear una hipótesis con predicción y una intervención |

## Entorno y archivos clave

```text
work/SE-P03-C010/
├── README.md          # alcance, autorización y reproducción
├── request.txt        # petición sin credenciales
├── trace.md           # línea temporal y evidencias
├── failure-report.md  # hipótesis, prueba y recuperación
└── diagram.mmd        # mapa accesible acompañado de texto
```

Los archivos son contenedores, no evidencia automática. `README.md` declara sistema operativo, versiones, red utilizada y limpieza. Nunca confirmes cambios de red destructivos sin una ruta de recuperación.

### Laboratorio integrado de la Parte 03

Genera la suite JSON de la [petición observable](https://github.com/vladimiracunadev-create/modern-software-engineering-program/tree/main/labs/part-03-observable-request) y conserva únicamente fase, offset, resultado y evidencia mínima. `capture-notes.md` debe comparar qué puede afirmar esa telemetría con lo que requeriría una captura de paquetes autorizada. No llames “p95” a siete escenarios distintos ni deduzcas pérdida de red desde la pérdida sintética.

## Seguridad, ética y accesibilidad

- captura únicamente tráfico propio o autorizado y durante la ventana mínima;
- redacta cookies, tokens, query strings, IP privadas y nombres de personas;
- no desactives TLS, firewall o aislamiento como solución permanente;
- acompaña color y diagramas con orden, etiquetas y una explicación textual;
- ofrece comandos equivalentes o resultados esperados para quien no pueda modificar una red;
- considera que telemetría e IP pueden identificar o perfilar personas.

## Puente hacia el trabajo con agentes

Medir un sistema con agentes añade fases propias (llamada al modelo, uso de herramientas, procesamiento posterior) con latencias de cola largas, y vale lo dicho en esta clase: una sola medición no sirve. Un harness debe registrar por cada tarea las duraciones por fase, el identificador de correlación y el resultado, y reportar medianas y percentiles de muchas ejecuciones. Hay un riesgo de privacidad específico: la «captura» de un agente (su traza completa) puede contener datos
personales, credenciales o contenido de documentos; se aplican los mismos criterios de minimización (qué campos, cuánto tiempo, quién accede). Las partes de observabilidad, evaluación y auditoría de agentes desarrollan estos registros.

## Transferencia

Traslada el mecanismo a una segunda red o protocolo sin repetir comandos mecánicamente. Conserva la pregunta y el criterio de evidencia; cambia los supuestos de dirección, intermediación y política. Escribe qué observación seguiría siendo válida y cuál depende de la topología original.

## Evaluación y evidencia

| Criterio | Evidencia mínima | Señal de dominio |
|---|---|---|
| modelo causal | mapa con fronteras y unidades correctas | explica interacción y fugas del modelo |
| protocolo | garantía y límite apoyados en fuente | distingue semántica de implementación |
| diagnóstico | hipótesis rival y prueba discriminante | encuentra primera divergencia |
| reproducibilidad | contexto, comandos y salida redactada | otra persona repite el resultado |
| responsabilidad | autorización, minimización y rollback | reduce riesgo sin borrar evidencia |

La clase no se aprueba por ejecutar comandos. Se aprueba cuando la evidencia sostiene las conclusiones y declara lo que todavía no puede saberse.

## Fuentes



- [RFC 1122 — Requirements for Internet Hosts: Communication Layers](https://www.rfc-editor.org/rfc/rfc1122) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.
- [RFC 9293 — Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.
- [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.
- [RFC 8446 — TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446) — define la semántica normativa del protocolo nombrado en el título y sus límites interoperables.

Las RFC describen contratos de protocolo, no certifican una red, proveedor o herramienta. Cada afirmación de comportamiento local debe contrastarse con evidencia de ese entorno.

- [curl: `--write-out`](https://curl.se/docs/manpage.html) y [ping (documentación de Windows)](https://learn.microsoft.com/windows-server/administration/windows-commands/ping): herramientas de las mediciones; respaldan las figuras 1 y 2.
- [RFC 2330, Framework for IP Performance Metrics](https://www.rfc-editor.org/rfc/rfc2330): marco para definir métricas de red y sus errores de medición.
- Raj Jain, *The Art of Computer Systems Performance Analysis* (Wiley, ISBN 978-0-471-50336-1): diseño de mediciones, variación y resumen de muestras.

## Límites y siguiente paso

Cifrado impide leer payload y eso es una propiedad deseable. Capturas no sustituyen telemetría de aplicación. La siguiente clase integra las señales siguiendo una petición completa.

## Glosario

- **[latencia](../../../glosario/entradas/l/latencia.md):** tiempo entre un inicio definido y un resultado definido.
- **[RTT](../../../glosario/entradas/r/rtt.md):** tiempo aproximado de ida y vuelta.
- **[throughput](../../../glosario/entradas/t/throughput.md):** cantidad útil transferida por unidad de tiempo.
- **[punto de captura](../../../glosario/entradas/p/punto-de-captura.md):** ubicación e interfaz desde la que se observa tráfico.
- **[correlación](../../../glosario/entradas/c/correlacion.md):** vínculo entre señales que podrían pertenecer al mismo evento.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Alcance](../../../glosario/entradas/a/alcance.md) · [Correlación](../../../glosario/entradas/c/correlacion.md) · [Diagnóstico](../../../glosario/entradas/d/diagnostico.md) · [Garantía](../../../glosario/entradas/g/garantia.md) · [Latencia](../../../glosario/entradas/l/latencia.md) · [Mecanismo](../../../glosario/entradas/m/mecanismo.md) · [Operación](../../../glosario/entradas/o/operacion.md) · [Punto de captura](../../../glosario/entradas/p/punto-de-captura.md) · [RTT](../../../glosario/entradas/r/rtt.md) · [Throughput](../../../glosario/entradas/t/throughput.md).

---

[← SE-P03-C009 — Sockets, conexiones persistentes y tiempo real](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-03-redes-internet-y-protocolos/se-p03-c009-sockets-conexiones-persistentes-y-tiempo-real/README.md) · [↑ Parte 03](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-03-redes-internet-y-protocolos/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P03-C010.html) · [SE-P03-C011 — Taller: seguir una petición de extremo a extremo →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-03-redes-internet-y-protocolos/se-p03-c011-taller-seguir-una-peticion-de-extremo-a-extremo/README.md)
