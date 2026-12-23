# SE-P38-C014 — Respuesta a incidentes de seguridad y análisis forense

[← SE-P38-C013 — Seguridad en la nube](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c013-seguridad-en-la-nube/README.md) · [↑ Parte 38](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P38-C014.html) · [SE-P38-C015 — Taller: explotar y reparar un control aparente →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c015-taller-explotar-y-reparar-un-control-aparente/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de tratar un incidente como una emergencia que se resuelve con valentía y lo trates como un proceso con decisiones medibles: qué se detecta y cuándo, cuánto daño se acumula hasta que se contiene, qué evidencia se pierde si se actúa en un orden u otro y qué se puede afirmar después sin que nadie pueda cuestionar la cadena de la prueba. Debes poder reconstruir una línea de tiempo con relojes que no coinciden, elegir entre contener y preservar, y registrar la custodia de la evidencia de forma que una manipulación se note.

**Por qué aparece aquí.** `SE-P38-C009` trató cómo se reciben y se corrigen las vulnerabilidades; `SE-P38-C010` trató la evidencia y los límites legales del cumplimiento. Esta clase de ampliación ocupa el espacio entre ambas: qué ocurre cuando un control falla de verdad y alguien ya lo ha aprovechado. Prepara el taller `SE-P38-C015`, en el que rompes un control aparente, y usa la minimización de `SE-P38-C007` para decidir qué datos personales se copian durante la investigación.

**Error conceptual que debe corregir.** Creer que responder a un incidente consiste en detectarlo rápido. La detección es solo el primer reloj: la cantidad de datos que sale depende también de cuánto tarda la contención, y la capacidad de probar lo ocurrido depende de lo que se preservó antes de contener.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántos pares de eventos de una cadena de once pasos quedan mal ordenados si se ordena por la hora de cada registro; luego mides tres conjuntos de reglas de detección y tres latencias de contención sobre trescientas intrusiones sintéticas; después comparas tres formas de registrar la custodia de la evidencia frente a ocho clases de manipulación; y por último ordenas la recolección de doce fuentes con distintos retrasos en empezar. La secuencia usa predicción, contraste y explicación propia; la [teoría de la carga cognitiva](https://doi.org/10.1207/s15516709cog1202_4) de Sweller justifica ir de lo concreto (un reloj desfasado) a lo abstracto (el proceso).

**Evidencia de aprendizaje.** `incidente-log.md` con la predicción de pares invertidos y su medida, la tabla de reglas por latencia de contención, la tabla de manipulaciones detectadas por cada forma de custodia, el orden de recolección elegido para tu propio servicio y una nota sobre qué dato personal no copiarías y por qué.

**Límite de la conclusión.** Los registros, las intrusiones, los desfases de reloj, los umbrales de las reglas y las vidas útiles de las fuentes de evidencia los inventó el autor para la clase y no representan ningún incidente real. Los minutos son **simulados**: no hay ninguna medición de tiempo de reloj. Las cifras muestran el mecanismo de cada decisión, no su frecuencia en una organización.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| NIST SP 800-61 Rev. 3 y Rev. 2 | Organizan la respuesta como un ciclo (preparación, detección y análisis, contención, erradicación y recuperación, actividad posterior) y la integran en la gestión de riesgos. | No fijan tiempos objetivo válidos para cualquier organización. |
| NIST SP 800-86 | Describe cómo integrar técnicas forenses en la respuesta: recolectar, examinar, analizar e informar, y preservar la integridad de los datos. | No sustituye el asesoramiento legal sobre admisibilidad de una prueba. |
| RFC 3227 | Propone recolectar la evidencia en orden de volatilidad y documentar quién la manejó y cuándo. | Sus tiempos de vida típicos no son los de un sistema concreto. |
| NIST SP 800-92 | Explica la gestión de registros: qué registrar, cómo conservarlo y por qué sincronizar los relojes. | No indica qué reglas de detección conviene tener. |
| MITRE ATT&CK | Cataloga las técnicas que usan los atacantes, útil para pensar qué reglas faltan. | No prioriza qué técnicas afectan a un servicio concreto. |

## Antes de empezar

Recupera `SE-P38-C002` y `SE-P38-C003`: una cuenta con autenticación débil y permisos sobrantes es la puerta más frecuente. La pregunta activa es: **si esta noche alguien usa una cuenta comprometida para descargar las entregas de todo un curso, ¿en cuánto tiempo lo sabremos, en cuánto lo detendremos y con qué pruebas lo contaremos?**

## Prerrequisitos

- Haber completado `SE-P38-C002`, `SE-P38-C003` y `SE-P38-C009`, o poder explicar autenticación, mínimo privilegio y divulgación coordinada.
- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar (`hashlib`, `hmac`, `random`, `statistics`).
- Saber qué es una función de resumen (hash) de forma conceptual: una huella de longitud fija que cambia si cambia un solo byte.
- Saber leer un registro de eventos con hora, origen y mensaje.

## Problema auténtico

Un lunes, el equipo de soporte avisa de que un profesor ve entregas de un curso que no es suyo. La plataforma tiene registros en seis lugares (acceso web, aplicación, base de datos, proveedor de identidad, red privada virtual y portátiles del personal) y cada uno guarda la hora de su propio reloj. Al ordenarlos por hora, la descarga aparece antes del inicio de sesión que la permitió. Alguien reinicia el servidor «para cortar el acceso» y se pierde la memoria, donde estaba la herramienta del atacante. Cuando por fin hay una explicación, el archivo de registros se ha copiado a un correo personal y nadie puede demostrar que no se editó. El equipo no falló por falta de esfuerzo: falló por no haber decidido antes qué se hace con los relojes, con el orden de recolección y con la custodia.

## Objetivos observables

Al terminar podrás:

1. describir el ciclo de vida de un incidente y justificar en qué fase se decide cada acción;
2. reconstruir una línea de tiempo con fuentes desfasadas y medir cuántos pares de eventos se invierten sin corrección;
3. elegir entre correlacionar por ventana de tiempo o por identificador y declarar qué precisión y qué cobertura da cada una;
4. calcular, con reglas de detección y una latencia de contención, cuántos datos salen antes de parar el incidente;
5. ordenar la recolección de evidencia por volatilidad y registrar la custodia con hashes encadenados y anclados.

## Mapa conceptual

![Diagrama de flujo con 7 pasos. Recorrido: «Preparación: relojes, registros, roles»; luego «Detección y análisis»; luego «Preservación de evidencia»; luego «Contención» y «Custodia y análisis forense»; luego «Erradicación y recuperación»; luego «Actividad posterior». Retornos: «Actividad posterior» lleva a «Preparación: relojes, registros, roles».](../../../site/assets/figures/mermaid-7347f2123a.svg)

El mapa se lee de izquierda a derecha y vuelve al principio: lo aprendido en la actividad posterior cambia la preparación. La preservación va antes o a la vez que la contención porque contener puede destruir lo que se quería conservar. No es una secuencia rígida: en un incidente real las fases se solapan.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Ciclo de vida y roles | Sin roles previos, la primera hora se pierde decidiendo quién decide. | Matriz de decisiones por fase |
| Línea de tiempo y relojes | Un orden equivocado produce una causa equivocada. | Pares invertidos con y sin corrección |
| Correlación | Encontrar todo y acotar lo importante son tareas distintas. | Precisión y cobertura de dos métodos |
| Detección y contención | Se detiene lo que se ve, y solo cuando alguien actúa. | Datos exfiltrados por regla y latencia |
| Orden de volatilidad | Lo que se pierde primero se recoge primero. | Fuentes capturadas por orden y retraso |
| Cadena de custodia | Una prueba que se pudo editar no prueba. | Manipulaciones detectadas por método |
| Límites legales y de privacidad | Investigar también trata datos personales. | Lista de datos que no se copian |
| Análisis posterior | Sin aprendizaje el mismo incidente se repite. | Acciones con responsable y fecha |

## Conceptos y decisiones

### 1. El ciclo de vida y quién decide

NIST SP 800-61 describe el trabajo en fases. En la **preparación** se deciden lo que no puede decidirse durante el incidente: qué se registra, cómo se sincronizan los relojes, quién puede ordenar un aislamiento, a quién se avisa y qué se escribe en un contacto. En la **detección y análisis** se pasa de una señal (una alerta, un aviso de una persona) a una hipótesis: qué ocurrió, desde cuándo y qué alcance tiene. La **contención** limita el daño (aislar un equipo, revocar una sesión, bloquear una cuenta); la **erradicación** elimina la causa (credencial, componente vulnerable, persistencia) y la **recuperación** devuelve el servicio con vigilancia reforzada; la **actividad posterior** extrae las lecciones. La causa de que esto funcione es que cada fase tiene un propietario con autoridad escrita; sin ella, la decisión de aislar un servidor de producción espera a una reunión. El ejemplo del problema auténtico, el reinicio improvisado, es una contención sin decisión de preservación. El límite: el modelo es una guía y no un reglamento, y en un incidente pequeño varias fases las hace una sola persona en minutos.

### 2. Contener o preservar

La contención reduce el daño, pero muchas acciones de contención destruyen evidencia: apagar una máquina borra la memoria, reinstalarla borra el disco, rotar una credencial borra la pista de quién la usó. La decisión depende del daño que sigue produciéndose: si se exfiltran datos cada minuto, se aísla de inmediato (cortar la red conserva la memoria) y se captura lo volátil después; si el acceso ya está cortado, se preserva primero. El mecanismo es una compensación entre dos pérdidas, y la regla práctica es elegir la contención que menos destruye: aislar la red antes que apagar, revocar la sesión antes que borrar la cuenta. El límite es el riesgo: si dejar la máquina encendida permite que el atacante destruya pruebas o se mueva a otro equipo, se contiene primero y se acepta la pérdida de la evidencia.

### 3. La línea de tiempo y los relojes

Cada fuente escribe la hora de su propio reloj. En el experimento, seis fuentes tienen desfases fijos de −140 a +112 segundos respecto de la hora real, con una variación aleatoria de ±0,5 s, y los once pasos de una intrusión (inicio de sesión desde una IP nueva, conexión a la red privada, cambio de rol, descarga) se separan entre 8 y 150 segundos. Al ordenar por la hora cruda, quedan en orden equivocado **3,43 de los 55 pares** de eventos de media, y **las 200 cadenas tienen al menos un par invertido**. Si se estima el desfase de cada fuente con una referencia (con un error de 1 s) y se resta, quedan **0 pares invertidos** en las 200.

![Barras con los pares de eventos mal ordenados: 3,43 de media de 55 al ordenar por la hora cruda y 0 tras corregir el desfase de cada reloj.](../../../content/part-38/figures/se-p38-c014-eventos-mal-ordenados-por-desfase-de-reloj.svg)

**Cómo leer la figura.** Cada barra es un método de ordenar los mismos eventos; su longitud es la media de pares, de 55 posibles, que quedan en orden contrario al real. El desfase es de cada fuente, no aleatorio, y por eso el error es sistemático y se corrige. **Dónde deja de valer:** los desfases (−140 a +112 s) y el error de estimación de 1 s son supuestos del autor; un reloj que se desplaza durante el incidente, o una fuente sin referencia, no se corrige con una constante.

La causa de fondo es que la sincronización de los relojes (NTP u otro servicio) es una tarea de preparación, no de investigación: SP 800-92 la señala como condición para poder correlacionar registros. Cuando falta, la corrección posterior es una estimación y debe constar en el informe como tal.

### 4. Correlacionar: ventana de tiempo o identificador

Para encontrar todo lo que hizo el atacante hay dos métodos. La **ventana de tiempo** toma todos los eventos de todas las fuentes entre el primer y el último evento conocidos, con un margen de 60 segundos. El **pivote por identificador** sigue la cuenta comprometida, la IP o la sesión a través de las fuentes. En el experimento (100 repeticiones, 1 200 eventos de fondo en 30 minutos y 11 eventos del atacante) la ventana recupera el **100 %** de los eventos del atacante con una precisión del **1,7 %**, y el pivote tiene una precisión del **100 %** y una cobertura del **81,8 %**, porque dos de los once eventos, los de la herramienta local, no llevan el identificador.

![Barras con precisión y cobertura de dos métodos: la ventana de tiempo tiene precisión 1,7 por ciento y cobertura 100; el pivote por identificador, precisión 100 y cobertura 81,8.](../../../content/part-38/figures/se-p38-c014-ventana-o-identificador-en-la-linea-de-tiempo.svg)

**Cómo leer la figura.** Cada grupo es un método; las dos barras son la precisión (de lo que trae, cuánto es del atacante) y la cobertura (de lo del atacante, cuánto trae). Un método encuentra y el otro acota. **Dónde deja de valer:** la densidad de eventos de fondo y la proporción de eventos sin identificador (2 de 11) son supuestos; en un entorno con poco tráfico la ventana sería más precisa.

El uso profesional combina ambos: se usa la ventana para descubrir eventos que no llevan el identificador conocido, se acotan con el pivote y se anotan los que se añaden por hora con un nivel de confianza menor.

### 5. Detección con reglas y su cobertura

Una regla de detección es una condición sobre eventos. El experimento define cuatro: **R1** (al menos 8 fallos de inicio de sesión en 5 minutos seguidos de un éxito), **R2** (inicio de sesión desde una ubicación nueva), **R3** (al menos 500 MB descargados en 10 minutos) y **R4** (cambio de privilegios). Se generan 300 intrusiones sintéticas con variantes (pocos fallos repartidos, ubicación habitual, descarga en trozos pequeños, uso de una cuenta que ya era administradora) y se mide qué reglas disparan. Con solo R1 se detectan **137 de 300**; con R1 y R2, **237**; con las cuatro, **297**. La **mediana del tiempo de detección** de las detectadas pasa de **16,4** a **20,4** y a **27,4 minutos simulados**: sube al añadir reglas, no porque las reglas sean más lentas, sino por un efecto de supervivencia, ya que las intrusiones nuevas que se detectan son las que las reglas anteriores no veían y son más tardías. Comparar medianas con conjuntos de intrusiones detectadas distintos engaña.

El límite es la cobertura: cada regla ve un comportamiento. ATT&CK sirve para preguntar qué técnicas no tiene ninguna regla, pero 300 intrusiones sintéticas no dicen qué porcentaje de ataques reales se detecta.

### 6. Detectar no es contener: el costo de la latencia

Tras la detección corre el tiempo de contención (triaje, decisión, ejecución). El experimento suma los megabytes descargados hasta el instante de detección más la latencia: 5, 60 o 480 minutos simulados. El volumen total mediano de una intrusión es de 22 418 MB. Con solo R1 la mediana exfiltrada es de **5 717 MB** (5 min), **7 175** (60) y **21 026** (480); con R1 y R2, **0**, **0** y **20 000**; con las cuatro reglas, **0**, **0** y **18 000**. El cero es una mediana: en una mayoría de intrusiones la detección ocurre antes de que empiece la descarga. Si se cuentan las intrusiones en que sale todo el volumen (incluidas las no detectadas), con las cuatro reglas son **3** de 300 a los 5 minutos, **13** a los 60 y **237** a los 480.

![Barras con los megabytes exfiltrados (mediana) según tres conjuntos de reglas y tres latencias de contención: con solo R1, 5 717, 7 175 y 21 026 MB; con R1 y R2, 0, 0 y 20 000; con R1 a R4, 0, 0 y 18 000.](../../../content/part-38/figures/se-p38-c014-exfiltracion-segun-deteccion-y-contencion.svg)

**Cómo leer la figura.** Cada grupo es un conjunto de reglas y cada barra una latencia de contención; la altura es la mediana de megabytes que salieron en 300 intrusiones. Con 480 minutos de contención, tener más reglas apenas mejora la cifra. **Dónde deja de valer:** las intrusiones, los umbrales y las tasas de descarga (30 a 500 MB por minuto) son sintéticos; las intrusiones no detectadas se tratan como exfiltración completa, lo que es un supuesto pesimista.

La conclusión de diseño es que el tiempo de contención se reduce con automatización parcial (bloquear una cuenta tras una alerta de alta confianza, con revisión humana posterior) y con roles definidos, no solo con más reglas.

### 7. Orden de volatilidad

RFC 3227 recomienda recolectar primero lo que desaparece antes: registros de CPU y caché, tabla de procesos y de conexiones, memoria, archivos temporales, disco y, al final, registros remotos y copias. El mecanismo es que cada fuente tiene una vida útil: la tabla ARP se renueva en minutos, la memoria cambia con cada operación, los registros locales rotan, el disco dura. El experimento define 12 fuentes con vidas de 15 minutos a 7 días y tiempos de captura de 2 a 45 minutos. Sin retraso en empezar, el orden por volatilidad captura **12 de 12**, empezar por lo más grande (la imagen del disco, 45 minutos) captura **6** y un orden aleatorio captura **8,2** de media; con 15 minutos de retraso, **9**, **6** y **7,25**; con 60, **7**, **5** y **5,8**; con 240, **4** en los tres.

![Barras con las fuentes capturadas de 12 según el retraso en empezar: por volatilidad 12, 9, 7 y 4; lo más grande primero 6, 6, 5 y 4; orden aleatorio 8,2, 7,25, 5,8 y 4.](../../../content/part-38/figures/se-p38-c014-fuentes-capturadas-segun-el-orden.svg)

**Cómo leer la figura.** Cada grupo es un retraso en empezar y cada barra un orden de recolección; la altura es cuántas de las doce fuentes se capturaron antes de perderse. El orden importa más cuanto antes se empieza. **Dónde deja de valer:** las vidas y los tiempos son supuestos; en la nube la memoria o el disco se capturan con una instantánea, y los tiempos son otros.

### 8. Cadena de custodia y anclaje

La custodia responde a quién tuvo la evidencia, cuándo y si pudo cambiar. El mecanismo mínimo es un resumen (hash) de cada archivo en el momento de recolectarlo. Es insuficiente si el resumen vive junto al archivo, porque quien puede cambiar uno puede cambiar el otro. Un registro **encadenado** incluye en cada entrada el resumen de la anterior; alterar, quitar o reordenar una entrada rompe las siguientes. Un **ancla** guarda la cabeza de la cadena fuera del alcance de quien escribe (una firma con una clave aparte o un sello de tiempo de un tercero). El experimento prueba 12 evidencias frente a ocho manipulaciones (95 casos): la lista de hashes detecta **60**, la cadena sin ancla **82** y la cadena anclada **95**. En concreto, en la reescritura coherente de un archivo y de su registro la lista detecta 0 de 12, la cadena sin ancla 0 de 12 y la anclada 12 de 12.

![Barras con las manipulaciones de la evidencia detectadas: en el contenido alterado las tres formas detectan 12; en el reordenamiento 0, 11 y 11; en la marca de tiempo editada 0, 11 y 12; en la reescritura del archivo y el registro 0, 0 y 12.](../../../content/part-38/figures/se-p38-c014-manipulaciones-detectadas-en-la-custodia.svg)

**Cómo leer la figura.** Cada grupo es una manipulación y cada barra una forma de registrar la custodia; la altura son los casos detectados. La cadena sin ancla pierde el último registro en la marca de tiempo (11 de 12) porque ningún registro posterior depende de él. **Dónde deja de valer:** el ancla exige una clave que quien manipula no controle; si se compromete la clave o el sello, la cadena deja de probar, y el hash prueba integridad, no autoría ni que el contenido original fuera verdadero.

### 9. Límites legales y de privacidad

Investigar también trata datos personales: los registros contienen cuentas, direcciones IP y contenido. Antes del incidente se decide qué se recoge, quién accede y cuánto se conserva (`SE-P38-C007`); durante el incidente se copia lo necesario para el objetivo y se evita llevar datos a equipos personales o a servicios sin contrato; después se documenta para qué se usó. Las obligaciones de notificar a la autoridad o a las personas dependen de la jurisdicción y se tratan en `SE-P38-C010`: esta clase no las resuelve. El límite es claro: monitorizar a una persona empleada o recoger sus dispositivos puede exigir una base legal propia, y una prueba obtenida sin ella puede ser inadmisible; la decisión es de asesoría jurídica, no del equipo técnico.

### 10. Análisis posterior sin culpables

La actividad posterior produce un informe con la línea de tiempo, la causa raíz, lo que funcionó, lo que no y acciones con responsable y fecha. Se centra en las condiciones (un reloj sin sincronizar, un permiso sobrante, una regla ausente) y no en la persona que cometió el error, porque la persona que teme un castigo oculta información la próxima vez. El mecanismo de mejora es cerrar el ciclo: cada acción se convierte en un cambio de la preparación, como una regla nueva, un registro que faltaba o un simulacro. El límite es que un informe sin seguimiento de las acciones es un documento y no una mejora.

## Definiciones de trabajo

- **[incidente de seguridad](../../../glosario/entradas/i/incidente-de-seguridad.md):** evento o conjunto de eventos que compromete o amenaza la confidencialidad, integridad o disponibilidad de un sistema o de sus datos.
- **[contención](../../../glosario/entradas/c/contencion.md):** acción que limita el alcance de un incidente sin eliminar todavía su causa.
- **[desfase de reloj](../../../glosario/entradas/d/desfase-de-reloj.md):** diferencia entre la hora que escribe una fuente y la hora real.
- **[orden de volatilidad](../../../glosario/entradas/o/orden-de-volatilidad.md):** orden de recolección de evidencia, de lo que se pierde antes a lo que dura más.
- **[cadena de custodia](../../../glosario/entradas/c/cadena-de-custodia.md):** registro de quién tuvo la evidencia, cuándo y con qué comprobación de integridad.

Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica o jurídica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El fragmento encadena tres registros con SHA-256 y cambia uno. Antes de ejecutarlo, predice qué entradas de la cadena cambian.

```python
import hashlib

def h(b): return hashlib.sha256(b).hexdigest()

registros = [b"inicio de sesion 10:01", b"cambio de rol 10:09", b"descarga 10:20"]
prev, cadena = "0" * 64, []
for r in registros:
    prev = h(prev.encode() + r)
    cadena.append(prev)
print([c[:8] for c in cadena])

registros[1] = b"cambio de rol 10:19"          # alguien adelanta diez minutos el cambio de rol
prev, nueva = "0" * 64, []
for r in registros:
    prev = h(prev.encode() + r)
    nueva.append(prev)
print([c[:8] for c in nueva], [a == b for a, b in zip(cadena, nueva)])
```

Resultado de la ejecución: la primera cadena es `['65eb382f', 'aa920461', 'd304cb47']`; la segunda, `['65eb382f', '6bbc3b43', 'cf4a9b6f']`, con la comparación `[True, False, False]`. La primera entrada no cambia y las dos siguientes sí: modificar un registro invalida todo lo posterior. Lo que la cadena sola no impide es que quien tenga escritura vuelva a calcular las tres entradas; para eso sirve el ancla.

## Ejemplo profesional

La plataforma sincroniza los relojes de sus seis fuentes con un servicio de hora común y alerta si el desfase supera un segundo. Define cuatro reglas de detección (fuerza bruta con éxito, ubicación nueva, descarga masiva, cambio de privilegios), permite bloquear una cuenta automáticamente con una alerta de alta confianza y exige revisión humana dentro de la hora. Ante un incidente, la persona de guardia decide aislar la red del equipo antes que apagarlo, captura memoria y conexiones, y copia los registros a un almacenamiento de solo anexar donde cada archivo se registra en una cadena cuya cabeza firma una clave guardada fuera del equipo de respuesta. Compara esta organización con la del problema auténtico en tres casos: un reloj desfasado de dos minutos, un servidor que sigue exfiltrando y un archivo de registros editado después de copiarse.

## Práctica guiada

1. Predice los pares invertidos de una cadena de once pasos con relojes desfasados y ejecuta `python scripts/experiments_part38_amp.py incidentes`.
2. Escribe tus propios seis desfases y calcula a mano cuántos pares se invierten en una cadena de cuatro eventos.
3. Elige una regla de detección nueva (por ejemplo, un acceso desde dos países en una hora) y estima qué intrusiones del experimento detectaría.
4. Ordena las doce fuentes de evidencia de tu servicio por volatilidad y estima el tiempo de captura de cada una.
5. Implementa la cadena de hashes del ejemplo mínimo con un ancla basada en un código de autenticación (HMAC) y comprueba que la reescritura coherente se detecta.
6. Redacta una página de roles: quién puede aislar un servicio, quién avisa y a quién.
7. Entrega `incidente-log.md` y pide a otra persona que busque la acción de contención que más evidencia destruye.

## Ejercicios

1. **Relojes:** explica por qué un desfase constante se corrige y un desfase que crece no, y qué dato adicional haría falta.
2. **Correlación:** decide cuándo usarías la ventana de tiempo y cuándo el pivote, y qué registrarías sobre los eventos añadidos por hora.
3. **Contención:** a partir de las cifras de la clase, argumenta si conviene invertir en una regla más o en reducir la latencia de contención de 60 a 5 minutos.
4. **Custodia:** modifica el ejemplo mínimo para anclar la cabeza con HMAC y escribe la prueba que detecta la reescritura coherente.

## Reto verificable

Entrega `incidente-log.md` con la predicción y la medida de pares invertidos, la tabla de reglas por latencia, la tabla de manipulaciones por forma de custodia y el orden de recolección elegido. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede señalar qué supuesto del experimento cambiaría más la conclusión. No se aprueba por afirmar que «se detecta rápido»: debe mostrarse cuántos datos salen antes de contener.

## Caso conductor

La plataforma de entregas ya tiene identidad, autorización, secretos y evidencia de cumplimiento (`SE-P38-C002`, `SE-P38-C003`, `SE-P38-C006` y `SE-P38-C010`). Ahora se pregunta qué haría si una cuenta de profesor se comprometiera: qué reglas dispararían, quién bloquea la cuenta, qué se captura primero y cómo se guarda la evidencia. Recupera `SE-P38-C015`: el taller rompe controles que parecían suficientes; esta clase muestra qué se habría visto después. Cambia una sola decisión, sincronizar los relojes, y recalcula qué parte de la línea de tiempo deja de ser una estimación.

## Preguntas frecuentes

### ¿Es mejor detectar más rápido o contener más rápido?

Son tareas distintas y las cifras de la clase muestran que ambas pesan: con las cuatro reglas, la mediana exfiltrada es de 0 MB con contención a 5 y 60 minutos, pero de 18 000 MB a 480. Una detección rápida con una contención lenta pierde casi todo lo que ganó.

### ¿Por qué sube la mediana de detección al añadir reglas?

Porque las intrusiones que se suman al conjunto detectado son las que las reglas anteriores no veían y se detectan más tarde. Es un efecto de selección: para comparar reglas hay que usar el mismo conjunto de intrusiones.

### ¿Basta con calcular el hash de cada archivo?

Basta para detectar un cambio de contenido (12 de 12 en el experimento), pero no el reordenamiento ni la edición de las marcas de tiempo, y no resiste a quien reescribe el archivo y su hash. Se necesita encadenar y anclar.

### ¿Puedo apagar la máquina comprometida?

Si la exfiltración continúa y no hay otra forma de aislarla, sí, y se acepta perder la memoria. Si puedes cortar la red, esa acción conserva más evidencia.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **una línea de tiempo coloca la consecuencia antes de la causa**. Ordena los once eventos de una cadena del experimento por la hora cruda de su registro. **Síntoma:** la descarga de la web aparece antes de la conexión de la red privada. **Hipótesis rivales:** (a) el atacante usó otra vía; (b) hay un desfase de reloj entre las fuentes. **Prueba:** compara la hora de un evento que ocurre en dos fuentes a la vez (por ejemplo, el inicio de sesión en el proveedor de identidad y en la aplicación) y calcula la diferencia. **Causa:** la fuente de la aplicación va 37 segundos por detrás de la del proveedor de identidad. **Corrección:** estimar el desfase de cada fuente, restarlo y anotar en el informe que la hora es corregida y con qué error. **Regresión:** una alerta si el desfase de una fuente supera un segundo.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| Eventos en un orden imposible | Relojes sin sincronizar | Sincronizar y estimar desfases; anotar el error |
| Se reinicia el servidor y no queda evidencia | Contención sin decisión de preservar | Aislar la red y capturar lo volátil primero |
| La mediana de detección empeora al añadir reglas | Comparación entre conjuntos distintos | Comparar sobre las mismas intrusiones |
| La prueba no convence en un litigio | Hash junto al archivo, sin ancla | Cadena de registros con cabeza anclada |
| Se copian datos personales sin necesidad | Falta de minimización en la investigación | Copiar solo lo necesario y registrar el motivo |
| El informe culpa a una persona | Análisis centrado en el error individual | Describir condiciones y acciones con responsable |

## Entorno y archivos clave

```text
work/SE-P38-C014/
├── README.md
├── relojes/
│   └── desfases.csv
├── reglas/
│   └── detecciones.py
├── custodia/
│   ├── cadena.py
│   └── manifiesto.json
└── evidence/incidente-log.md
```

El `README` declara plataforma, versión de Python, semillas (3815 a 3819) y comandos. El experimento es `python scripts/experiments_part38_amp.py incidentes` y usa `hashlib`, `hmac`, `random` y `statistics`; los recuentos fueron idénticos en CPython 3.12.9 (Windows 11) y 3.12.3 (Ubuntu bajo WSL2). Los minutos son simulados y no hay ningún tiempo de ejecución como resultado.

## Seguridad, ética y accesibilidad

- usa registros y evidencias sintéticos en la práctica: nunca copies registros reales de personas ni de una organización;
- no ejecutes ninguna técnica del experimento contra un sistema ajeno: el laboratorio es propio y no contiene cargas útiles operativas;
- limita el acceso a la evidencia real a las personas autorizadas y registra cada acceso;
- no guardes la clave de anclaje en el mismo sistema que la evidencia;
- escribe los informes con texto claro y con tablas legibles por un lector de pantalla, sin depender solo del color.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «investiga este incidente» puede ordenar los registros por su hora cruda y concluir un orden causal equivocado, o ejecutar comandos que modifican la evidencia. Pídele que declare el desfase de cada fuente, que trabaje sobre copias de solo lectura con su hash, que separe lo observado de lo inferido y que no reinicie ni borre nada sin una orden explícita. Revisa especialmente si propone una contención que destruye evidencia y si copia datos personales fuera del entorno de investigación.

## Transferencia

Traslada el experimento a otro dominio persistente (por ejemplo, un servicio de reservas ficticio): cambia las seis fuentes, las reglas y los umbrales y conserva el procedimiento de medir pares invertidos, megabytes antes de contener y manipulaciones detectadas. La transferencia está lograda cuando explicas qué dependía de los supuestos elegidos y qué es un principio general de la respuesta a incidentes.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de por qué detectar rápido no basta si la contención es lenta |
| corrección | cifras reproducibles de pares invertidos, exfiltración y custodia |
| diseño | orden de recolección y política de custodia justificados |
| diagnóstico | reproducción de una línea de tiempo imposible con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se probó: incidentes reales, relojes que se desplazan y claves comprometidas |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- [NIST SP 800-61 Rev. 3: Incident Response Recommendations and Considerations for Cybersecurity Risk Management](https://csrc.nist.gov/pubs/sp/800/61/r3/final) — ciclo de respuesta integrado en la gestión de riesgos; autoridad: NIST.
- [NIST SP 800-61 Rev. 2: Computer Security Incident Handling Guide](https://csrc.nist.gov/pubs/sp/800/61/r2/final) — fases clásicas de la respuesta; autoridad: NIST (edición anterior, útil como referencia histórica).
- [NIST SP 800-86: Guide to Integrating Forensic Techniques into Incident Response](https://csrc.nist.gov/pubs/sp/800/86/final) — recolección, examen, análisis e informe; autoridad: NIST.
- [RFC 3227: Guidelines for Evidence Collection and Archiving](https://www.rfc-editor.org/rfc/rfc3227) — orden de volatilidad y custodia; autoridad: IETF (directrices informativas).
- [NIST SP 800-92: Guide to Computer Security Log Management](https://csrc.nist.gov/pubs/sp/800/92/final) — gestión de registros y sincronización de relojes; autoridad: NIST.
- [MITRE ATT&CK](https://attack.mitre.org/) — catálogo de técnicas de atacantes para pensar la cobertura de las reglas; autoridad: MITRE.
- ISO/IEC 27037, «Guidelines for identification, collection, acquisition and preservation of digital evidence» (no verificado en esta ejecución; búscalo por título) — manejo de evidencia digital; autoridad: ISO/IEC.
- Sweller, J., «Cognitive load during problem solving: Effects on learning», Cognitive Science 12(2), 1988 ([DOI](https://doi.org/10.1207/s15516709cog1202_4); enlace no verificado en esta ejecución) — fundamento de la secuencia de la clase; autoridad: Cognitive Science Society.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un incidente real. Los enlaces de NIST, IETF y MITRE se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron; la norma ISO y el artículo de Sweller se citan sin verificar.

## Límites y siguiente paso

Se ejecutaron cuatro experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con recuentos idénticos. No se analizó ningún incidente ni ningún registro reales, los minutos son simulados y las reglas, los desfases y las vidas de la evidencia los fijó el autor. La clase no sustituye el asesoramiento jurídico sobre notificación ni sobre admisibilidad de una prueba. El bloque continúa con el taller: `SE-P38-C015` rompe y repara controles que parecían suficientes, y `SE-P38-C016` lo reúne en un producto con seguridad verificable.

## Glosario

- **[MTTD](../../../glosario/entradas/m/mttd.md):** tiempo medio hasta detectar un incidente desde que empieza.
- **[MTTC](../../../glosario/entradas/m/mttc.md):** tiempo medio hasta contener un incidente desde que se detecta.
- **[exfiltración](../../../glosario/entradas/e/exfiltracion.md):** salida no autorizada de datos de un sistema.
- **[evidencia volátil](../../../glosario/entradas/e/evidencia-volatil.md):** información que se pierde al apagar, reiniciar o con el paso del tiempo.
- **[ancla de la cadena](../../../glosario/entradas/a/ancla-de-la-cadena.md):** resumen de la cabeza de una cadena de registros guardado fuera del alcance de quien puede escribir.
- **[análisis posterior](../../../glosario/entradas/a/analisis-posterior.md):** revisión después del incidente que busca condiciones y acciones, no culpables.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Análisis posterior](../../../glosario/entradas/a/analisis-posterior.md) · [Ancla de la cadena](../../../glosario/entradas/a/ancla-de-la-cadena.md) · [Cadena de custodia](../../../glosario/entradas/c/cadena-de-custodia.md) · [Contención](../../../glosario/entradas/c/contencion.md) · [Correlación](../../../glosario/entradas/c/correlacion.md) · [Desfase de reloj](../../../glosario/entradas/d/desfase-de-reloj.md) · [Evidencia volátil](../../../glosario/entradas/e/evidencia-volatil.md) · [Exfiltración](../../../glosario/entradas/e/exfiltracion.md) · [Incidente de seguridad](../../../glosario/entradas/i/incidente-de-seguridad.md) · [MTTC](../../../glosario/entradas/m/mttc.md) · [MTTD](../../../glosario/entradas/m/mttd.md) · [Orden de volatilidad](../../../glosario/entradas/o/orden-de-volatilidad.md).

---

[← SE-P38-C013 — Seguridad en la nube](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c013-seguridad-en-la-nube/README.md) · [↑ Parte 38](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P38-C014.html) · [SE-P38-C015 — Taller: explotar y reparar un control aparente →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c015-taller-explotar-y-reparar-un-control-aparente/README.md)
