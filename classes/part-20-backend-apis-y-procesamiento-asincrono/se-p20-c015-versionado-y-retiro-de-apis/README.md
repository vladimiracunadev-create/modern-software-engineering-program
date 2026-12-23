# SE-P20-C015 — Versionado y retiro de APIs

[← SE-P20-C014 — Paginación, filtros y diseño de consultas](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md) · [↑ Parte 20](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P20-C015.html) · [SE-P20-C016 — Webhooks y eventos salientes →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que cambies una API sin romper a quienes ya la usan, y para que retires una versión sin sorprender a nadie. Debes poder clasificar un cambio de contrato como compatible o no según *quién lo lee* y en qué dirección viaja, elegir cómo se identifica una versión, anunciar una obsolescencia con señales que una máquina pueda leer y decidir cuándo apagar una versión con datos de uso y no con un calendario.

**Por qué aparece aquí.** `SE-P20-C004` dejó un contrato consistente de validación y errores, y la clase anterior fijó el contrato de una lista paginada. Un contrato que no puede cambiar es una API congelada; uno que cambia sin cuidado rompe a sus clientes. Esta clase trata ese equilibrio. Es una ampliación del bloque y alimenta a `SE-P20-C012`, el proyecto, que pide un servicio contractual con detección de deriva.

**Error conceptual que debe corregir.** Creer que «añadir es seguro y quitar es lo que rompe». Añadir un valor a una enumeración rompe a los clientes que la tratan como cerrada; añadir un campo obligatorio a una petición rompe a todos los que no lo envían; y quitar lo que nadie usa puede dejar sin servicio a un único cliente que sí lo usaba. Lo que rompe depende de cómo lee el cliente.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántos de nueve cambios de un contrato rompen a un cliente que rechaza lo desconocido y a uno que lo ignora; después ves en qué casos falla la regla «añadir es seguro»; luego observas cuánto tráfico queda en la versión antigua semana a semana con tres maneras de anunciar un retiro; y por último cuentas cuántas versiones mantiene el equipo con y sin política de retiro. La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; [How People Learn II](https://nap.nationalacademies.org/catalog/24783/how-people-learn-ii-learners-contexts-and-cultures) exige conectar conocimiento previo, contexto y transferencia; la [práctica de recuperación](https://pubmed.ncbi.nlm.nih.gov/16507066/) respalda producir de nuevo la explicación tras una demora; y [Education for Life and Work](https://nap.nationalacademies.org/resource/13398/dbasse_084153.pdf) exige devolución que explique la causa del error.

**Evidencia de aprendizaje.** `versionado-log.md` con la tabla de nueve cambios por tipo de lector, los errores de la regla ingenua, las tres curvas de migración y las versiones vivas con y sin política, más un plan de retiro con fechas, señales y criterio de apagado.

**Límite de la conclusión.** Los nueve cambios, los dos modelos de lector y la población de clientes son sintéticos. Las probabilidades de migrar por semana (1,2 %, 4,5 % y 16 % para los clientes grandes) y la concentración del tráfico (el 20 % de los clientes con el 89 %) son supuestos del autor, no mediciones de una plataforma. Las versiones vivas son aritmética sobre un calendario elegido.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| Semantic Versioning 2.0.0 | Distingue cambios incompatibles, compatibles con funcionalidad nueva y correcciones, pensados para bibliotecas. | No dice cómo versionar una API remota con muchos clientes ni qué es «incompatible» para cada lector. |
| Google AIP-185 (versionado de API) y AIP-180 (compatibilidad hacia atrás) | Proponen versiones mayores en la ruta y listan cambios compatibles e incompatibles. | No son un estándar: son la guía de una empresa. |
| The Sunset HTTP Header Field (RFC 8594) | Define la cabecera `Sunset` con la fecha en que un recurso dejará de responder. | No obliga a que los clientes la lean. |
| The Deprecation HTTP Response Header Field (RFC 9745) | Define la cabecera `Deprecation` para anunciar que un recurso está obsoleto y la relación de enlace hacia su documentación. | No fija una fecha de apagado: eso lo cubre `Sunset`. |
| Tolerant Reader (Martin Fowler) | Describe el criterio de leer solo lo que se usa e ignorar el resto para tolerar la evolución del emisor. | No es una norma ni mide su efecto. |

## Antes de empezar

Recupera `SE-P20-C004` y la clase anterior: sabes que la API devuelve errores con una forma única y que la lista de entregas tiene un contrato de paginación. La pregunta activa es: **si mañana cambio un campo de la respuesta, ¿quién se entera de que dejó de funcionar y cuándo?**

## Prerrequisitos

- Haber completado `SE-P20-C004` o poder explicar qué es un contrato de respuesta y de error.
- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar.
- Saber qué es un cliente de una API (un programa que la llama) y que no controlas cuándo actualiza.
- Saber leer un esquema de datos sencillo (campos, tipos, obligatoriedad).

## Problema auténtico

El equipo de la plataforma de entregas quiere renombrar el campo `peso` a `ponderacion`, añadir el estado `devuelta` y exigir un campo `curso` al crear una entrega. En una semana, la aplicación móvil deja de mostrar notas (leía `peso`), un integrador de la secretaría falla en cada alta (no envía `curso`) y el panel de docentes se cae con una pantalla en blanco (su `switch` sobre `estado` no conoce `devuelta`). Nadie rompió una regla del contrato publicado, porque el contrato no decía cómo leer ni qué podía cambiar. Seis meses después, el equipo apaga la versión antigua «porque casi nadie la usa»: quien la usaba mueve el 40 % del tráfico.

## Objetivos observables

Al terminar podrás:

1. clasificar un cambio de contrato según quién lo lee (servidor o cliente) y con qué criterio (estricto o tolerante);
2. medir qué cambios de una lista rompen a cada tipo de lector y dónde falla una regla simple;
3. elegir y justificar cómo se identifica una versión (ruta, cabecera o fecha) con sus costos;
4. anunciar una obsolescencia con cabeceras `Deprecation` y `Sunset` y con comunicación directa;
5. decidir el apagado de una versión con la proporción de tráfico que queda y quién la genera.

## Mapa conceptual

![Diagrama de flujo con 9 pasos. Recorrido: «Cambio propuesto»; luego «Quién lo lee y en qué dirección»; luego «Misma versión mayor» y «Nueva versión mayor»; luego «Anuncio con Deprecation y Sunset»; luego «Medir tráfico por versión y por cliente»; luego «Cuánto queda y de quién»; luego «Contactar y prorrogar» y «Apagar la versión antigua».](../../../site/assets/figures/mermaid-c490184ce8.svg)

El mapa se lee de arriba abajo: un cambio se clasifica según quién lo lee; si rompe, exige una versión mayor nueva, que se anuncia con cabeceras y con comunicación directa; el retiro se decide con la medición del tráfico por versión y por cliente. No es un calendario: la decisión de apagar depende de lo que queda y de quién lo genera, y puede aplazarse.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Qué es un cambio incompatible | Depende del lector y de la dirección; una regla fija clasifica mal. | Tabla de nueve cambios por tipo de lector |
| Estrategias de versión | Ruta, cabecera y fecha tienen costos distintos de caché, descubrimiento y soporte. | Comparación razonada de las tres |
| Señales de obsolescencia | Una máquina puede leer cabeceras; una persona, un aviso: se necesitan ambos. | Respuesta con `Deprecation`, `Sunset` y enlace |
| Medición del tráfico | Apagar por calendario rompe al cliente que más pesa. | Tráfico restante por semana |
| Costo de las versiones vivas | Cada versión es un parche, una matriz de pruebas y documentación. | Versiones mantenidas con y sin política |

## Conceptos y decisiones

### 1. Qué hace incompatible a un cambio

Un cambio es incompatible si un cliente que funcionaba deja de funcionar sin tocarlo. Eso depende de **quién lee** el dato y de **cómo**. Un campo nuevo en una respuesta no afecta a un cliente que lee solo lo que usa (un **lector tolerante**) y rompe a uno que valida contra un esquema cerrado y rechaza lo desconocido (un **lector estricto**). Un valor nuevo en una enumeración rompe a cualquiera que la trate como cerrada, aunque tolere campos extra. En una petición la dirección se invierte: el servidor es quien lee lo que envía el cliente viejo, de modo que lo que rompe es *exigir* algo que el cliente no envía (un campo obligatorio nuevo) o *dejar de aceptar* algo que sí envía (restringir un valor). Ampliar lo que el servidor acepta es compatible. La regla útil no es «añadir/quitar» sino «¿lo que ya funcionaba sigue funcionando para los dos lectores?».

### 2. Cómo se identifica una versión

Hay tres estrategias habituales. **En la ruta** (`/v2/entregas`): visible, fácil de enrutar y de cachear, pero obliga a cada cliente a cambiar la dirección. **En una cabecera o en el tipo de medio** (`Accept: application/vnd.plataforma.v2+json`): mantiene la dirección del recurso estable, pero es menos visible, complica la caché (la respuesta varía según la cabecera) y se prueba peor con un navegador. **Por fecha fijada a la cuenta** (cada cliente queda atado a la versión vigente cuando se registró y la cambia cuando decide): permite cambios frecuentes sin que nadie se rompa, a costa de mantener muchas variantes internas. Google AIP-185 recomienda solo versiones mayores en la ruta y tratar el resto como cambios compatibles. La estrategia no importa más que la disciplina: cambiar dentro de una versión solo lo compatible.

### 3. Anunciar sin sorprender

Un retiro necesita señales para máquinas y para personas. Para las máquinas, dos cabeceras de respuesta: **`Deprecation`** (RFC 9745) dice que el recurso está obsoleto, con una fecha, y puede acompañarse de un enlace `Link` con la relación `deprecation` hacia la documentación; **`Sunset`** (RFC 8594) da la fecha a partir de la cual dejará de responder. Para las personas: un aviso por el canal de contacto, una página con la guía de migración y un panel por cliente con su volumen en la versión antigua. Una práctica complementaria es el apagado temporal programado (*brownout*): la versión falla durante una hora en fechas anunciadas, de modo que los clientes que no leyeron nada lo noten mientras todavía se puede reaccionar. Las cabeceras solo ayudan a quien las registra; por eso no sustituyen el contacto directo.

### 4. Decidir el apagado con datos

La pregunta no es «¿qué fecha prometí?» sino «¿cuánto tráfico queda y quién lo genera?». Con los registros de acceso se calcula, por versión y por cliente, cuántas solicitudes llegan; el 1 % del tráfico puede ser un cliente grande. Se decide por umbral de tráfico y por contacto con los clientes que quedan, y se acepta aplazar. Mantener una versión tiene un costo real, y apagar una con tráfico importante cuesta confianza.

### 5. Los costos de no retirar

Cada versión viva exige parches de seguridad, una matriz de pruebas, documentación y conocimiento en el equipo. Sin política de retiro, las versiones se acumulan; con una política explícita (por ejemplo, un plazo de soporte tras la sucesora), el número de versiones simultáneas se acota. La política también es una promesa a los clientes: tienen un plazo conocido para migrar.

### Nueve cambios y dos tipos de lector

El experimento define un contrato de respuesta con cuatro campos (`id`, `titulo`, `peso` y `estado` con valores `pendiente` y `revisada`) y dos lectores: el **estricto** rechaza cualquier campo desconocido, un tipo distinto o un valor fuera de la enumeración; el **tolerante** ignora los campos que no usa, pero exige los que sí usa con su tipo y su enumeración. Se aplican nueve cambios, cinco a la respuesta y cuatro a la petición, y se registra cuáles rompen. Resultado: **7 de 9** rompen al lector estricto y **6 de 9** al tolerante. La regla «lo que se añade es seguro y lo que se quita o cambia rompe» clasifica mal **3**: añadir un campo opcional a la respuesta (rompe al estricto), añadir un valor a la enumeración de la respuesta (rompe a los dos) y añadir un campo obligatorio a la petición (rompe a los dos).

```python
def lector_tolerante(carga, esquema):
    for campo, tipo in esquema.items():      # solo lo que usa
        if campo not in carga: return False   # un campo usado que desaparece rompe
```

![Barras sobre nueve cambios de contrato: siete rompen a un lector estricto, seis a uno tolerante y la regla de que lo que se añade es seguro clasifica mal tres.](../../../content/part-20/figures/se-p20-c015-cambios-que-rompen-clientes.svg)

**Cómo leer la figura.** Cada barra cuenta, de nueve cambios, cuántos rompen a cada tipo de lector y cuántos clasifica mal la regla simple. La diferencia entre siete y seis es el valor de leer de forma tolerante: un campo opcional más no rompe. **Dónde deja de valer:** nueve cambios y dos modelos de lector no agotan los casos reales (formatos de fecha, orden de los elementos, semántica de un valor); el resultado muestra que la clasificación depende del lector, no que haya un conjunto completo de reglas.

### Tres maneras de anunciar un retiro

Se simulan 400 clientes, 80 grandes (el 20 %, con el 89 % del tráfico) y 320 pequeños, durante 26 semanas (semilla 1515), con tres estrategias: **sin aviso hasta el día del retiro** (la probabilidad de migrar por semana es 1,2 % y solo desde la semana 26); **aviso único por correo** (4,5 % semanal desde el anuncio); y **cabeceras `Deprecation` y `Sunset`, correo y contacto directo con los grandes** (4,5 % semanal en general y 16 % en los grandes). En la semana 26 queda en la versión antigua el **100 %** del tráfico sin aviso, el **36,9 %** con aviso único y el **4,9 %** con comunicación activa.

![Líneas con el porcentaje del tráfico en la versión antigua semana a semana: 100 por ciento sin aviso, 36,9 por ciento con un correo y 4,9 por ciento con cabeceras, correo y contacto con los clientes grandes.](../../../content/part-20/figures/se-p20-c015-trafico-en-la-version-antigua.svg)

**Cómo leer la figura.** Cada línea es una estrategia y mide el tráfico que seguiría roto si se apagara en esa semana. La línea coral queda plana porque nadie migra sin una señal; la teal baja pronto porque los clientes que concentran el tráfico son los que se contactan. **Dónde deja de valer:** las probabilidades semanales son supuestos del autor y no se midieron en una plataforma; el objetivo es mostrar que *quién* migra pesa más que *cuántos* migran, no predecir un porcentaje.

### Versiones vivas con y sin política de retiro

Con una versión mayor nueva cada nueve meses durante 54 meses (siete versiones), sin política de retiro el equipo mantiene al final **7** versiones a la vez; con **12 meses de soporte tras la sucesora**, entre **2 y 3** en todo el período.

![Líneas con las versiones vivas cada seis meses: crecen de una a siete sin política de retiro; con doce meses de soporte tras la sucesora oscilan entre dos y tres.](../../../content/part-20/figures/se-p20-c015-versiones-mantenidas-a-la-vez.svg)

**Cómo leer la figura.** El eje horizontal son meses desde la primera versión y el vertical, cuántas versiones siguen vivas; la línea teal sube y baja porque cada versión se retira doce meses después de su sucesora. **Dónde deja de valer:** es aritmética sobre un calendario elegido; no mide el costo real por versión, ni la pérdida de clientes que supone retirar antes.

## Definiciones de trabajo

- **[cambio compatible](../../../glosario/entradas/c/cambio-compatible.md):** cambio tras el cual los clientes existentes siguen funcionando sin modificarse.
- **[lector tolerante](../../../glosario/entradas/l/lector-tolerante.md):** cliente que usa solo los campos que necesita e ignora el resto.
- **[versión mayor](../../../glosario/entradas/v/version-mayor.md):** conjunto de cambios compatibles bajo un mismo identificador; un cambio incompatible exige una nueva.
- **obsolescencia (*deprecation*):** anuncio de que un recurso dejará de ofrecerse, sin que todavía haya dejado de funcionar.
- **retiro (*sunset*):** momento a partir del cual el recurso deja de responder.

Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El fragmento muestra una respuesta con las cabeceras de obsolescencia. Antes de ejecutarlo, predice cuántas cabeceras de aviso imprimirá.

```python
cabeceras = {
    "Deprecation": "@1798761600",
    "Sunset": "Thu, 01 Jul 2027 00:00:00 GMT",
    "Link": '<https://docs.example/migracion-v2>; rel="deprecation"',
}
for nombre, valor in cabeceras.items():
    print(f"{nombre}: {valor}")
```

Resultado: tres líneas. El valor de `Deprecation` es una fecha estructurada (segundos desde 1970 precedidos de `@`) y `Sunset` una fecha HTTP; el `Link` apunta a la guía de migración. Los valores son de ejemplo: comprueba la sintaxis exacta en las RFC 9745 y 8594 antes de publicarlas.

## Ejemplo profesional

La plataforma publica la versión 2 en `/v2/entregas` con `ponderacion`, el estado `devuelta` y `curso` obligatorio, y mantiene la 1 con soporte de doce meses. Todo lo que se añade en la 1 se limita a campos opcionales y está documentado como «los clientes deben ignorar lo desconocido». Las respuestas de la 1 llevan `Deprecation`, `Sunset` y el enlace a la guía; un panel muestra el volumen por cliente; los tres clientes que más tráfico generan reciben contacto directo; hay dos apagados temporales anunciados. Compara este plan con el cambio original en tres casos: un cliente que no lee cabeceras, un cliente grande que pide prórroga y un lector estricto que se cae con el campo extra.

## Práctica guiada

1. Escribe los nueve cambios del experimento y predice, para cada uno, si rompe a cada lector.
2. Ejecuta `python scripts/experiments_part20_ext.py versionado` y compara con tu predicción; explica cada diferencia.
3. Añade un décimo cambio de tu API (por ejemplo, cambiar el formato de una fecha) y clasifícalo con los dos lectores.
4. Elige una estrategia de versión para la plataforma y justifica los tres costos que aceptas.
5. Redacta la respuesta con `Deprecation`, `Sunset` y `Link` de una ruta obsoleta y una prueba que las compruebe.
6. Cambia las probabilidades de migrar del experimento y encuentra el valor a partir del cual el correo solo basta.
7. Entrega `versionado-log.md` y pide a otra persona que escriba el criterio de apagado y qué haría con un cliente que no migra.

## Ejercicios

1. **Lector:** escribe un lector estricto de la lista de entregas y otro tolerante, y los cambios que los distinguen.
2. **Dirección:** explica por qué ampliar un valor aceptado en una petición es compatible y ampliar un valor devuelto en una respuesta no siempre lo es.
3. **Estrategia:** compara versión en ruta y en cabecera para una API con una caché compartida y decide.
4. **Retiro:** dado un tráfico de 12 % en la versión antigua repartido entre tres clientes, redacta el plan de las seis semanas previas al apagado.

## Reto verificable

Entrega `versionado-log.md` con la tabla de nueve cambios por tipo de lector, el recuento de errores de la regla simple, las tres curvas de migración y las versiones vivas con y sin política. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede señalar qué cambio de la tabla exigiría una versión mayor nueva. No se aprueba por conocer las cabeceras: debe mostrarse quién migra y quién no.

## Caso conductor

La plataforma de entregas ya autentica, emite tokens con cuidado y lista con cursores (`SE-P20-C005`, `SE-P20-C013`, `SE-P20-C014`). Ahora cambia sin romper a nadie. Recupera `SE-P20-C004`: los errores de la versión 1 y de la 2 conservan la misma forma y los códigos de error documentados no se reutilizan con otro significado. Cambia después una sola decisión, el plazo de soporte de 12 a 6 meses, y revisa qué artefactos hay que tocar: la política, el aviso, el panel de uso y el calendario de apagados temporales.

## Preguntas frecuentes

### ¿Basta con documentar que los clientes deben ignorar lo desconocido?

Ayuda, pero no obliga: un cliente que valida contra un esquema cerrado seguirá rompiéndose. Por eso conviene ofrecer esquemas con campos abiertos, probar la API con lectores estrictos en un entorno de prueba y avisar de los cambios aditivos antes de aplicarlos.

### ¿Cuándo es seguro apagar una versión con poco tráfico?

Cuando se sabe quién genera ese tráfico y se le avisó. El 1 % de las solicitudes puede ser un único cliente con un contrato firmado. Un umbral de tráfico es una señal para actuar, no una autorización para apagar.

### ¿Una versión por fecha no evita todo este problema?

La traslada: cada cliente queda atado a una versión, pero el equipo mantiene todas las variantes que haya tenido alguna cuenta y debe decidir cuándo obligar a moverse. Es una estrategia válida con un equipo grande y mucha capacidad de pruebas.

### ¿Las cabeceras de obsolescencia reemplazan el aviso por correo?

No. Las lee solo quien registra las cabeceras de respuesta; los clientes que no las leen se enteran el día del apagado. Son una señal adicional que una máquina puede procesar.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **un cambio aditivo rompe a un cliente que no tocó nada**. Añade el estado `devuelta` a la respuesta y ejecuta el lector con la enumeración cerrada. **Síntoma:** el panel de docentes muestra una pantalla en blanco al recibir una entrega devuelta. **Hipótesis rivales:** (a) el servidor devuelve un dato corrupto; (b) el cliente no conoce el valor nuevo. **Prueba:** captura la respuesta, compárala con el esquema que el cliente conocía y ejecuta ambos lectores. **Causa:** el valor nuevo cae fuera de una enumeración que el cliente trataba como cerrada. **Corrección:** documentar la enumeración como abierta, tratar los valores desconocidos con un comportamiento por defecto en el cliente y probar con un valor desconocido. **Regresión:** una prueba de contrato que envía un valor no declarado y comprueba que el cliente lo tolera.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| Un cliente se cae con un campo nuevo | Lector estricto sin tolerancia | Contrato con campos abiertos y prueba con campos extra |
| La app falla con un valor nuevo de enumeración | Enumeración tratada como cerrada | Valor por defecto para lo desconocido |
| Altas fallan tras añadir un campo | Campo obligatorio nuevo en la petición | Hacerlo opcional con valor por defecto en la versión actual |
| Se apaga y llama alguien enfadado | Retiro por calendario sin mirar el tráfico | Decidir con tráfico por cliente y contacto directo |
| Hay siete versiones vivas | Sin política de retiro | Plazo de soporte tras la sucesora, publicado |

## Entorno y archivos clave

```text
work/SE-P20-C015/
├── README.md
├── contrato/
│   ├── lectores.py
│   ├── cambios.py
│   └── retiro.py
├── tests/test_cambios.py
└── evidence/versionado-log.md
```

El `README` declara plataforma, versión de Python, semilla (1515) y comandos. El experimento es `scripts/experiments_part20_ext.py versionado` y usa solo la biblioteca estándar; las salidas fueron idénticas en CPython 3.12.9 (Windows 11) y 3.12.3 (Ubuntu bajo WSL2). Los valores de las cabeceras del ejemplo mínimo son de ejemplo y no deben copiarse sin revisar las RFC.

## Seguridad, ética y accesibilidad

- una versión sin soporte deja de recibir parches de seguridad: el plazo de retiro es también una decisión de riesgo y debe decirlo;
- no apagues una versión de la que dependan servicios esenciales sin un acuerdo con quien los opera;
- comunica el retiro por canales que lleguen a las personas responsables, no solo a una lista antigua;
- escribe la guía de migración en lenguaje claro, con ejemplos de antes y después, y accesible con lector de pantalla;
- conserva la forma de los errores entre versiones para que las herramientas de soporte sigan funcionando.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «renombra este campo» suele hacerlo en el código, los tests y la documentación, y no se pregunta quién más lo lee. Pídele la clasificación del cambio para un lector estricto y uno tolerante, la lista de clientes conocidos que lo usan y el plan de anuncio con fechas. Revisa especialmente si propone quitar o renombrar dentro de la misma versión mayor: es el mismo defecto que dejó la aplicación móvil sin notas.

## Transferencia

Traslada el experimento a otro de los dominios persistentes (por ejemplo, una API de reservas ficticia): cambia los campos y conserva el procedimiento de clasificar cambios con dos lectores, comparar estrategias de anuncio y contar versiones vivas. La transferencia está lograda cuando explicas qué dependía de los supuestos del experimento y qué es un principio general del versionado.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de por qué la compatibilidad depende del lector y de la dirección |
| corrección | tabla de cambios, errores de la regla simple y curvas reproducibles |
| diseño | estrategia de versión elegida con sus costos y plan de retiro con señales |
| diagnóstico | reproducción de la ruptura por un cambio aditivo con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se probó: clientes reales, caché compartida y contratos firmados |
| reproducibilidad | versiones, semilla, comandos, salida y límites declarados |

## Fuentes

- [Semantic Versioning 2.0.0](https://semver.org/) — significado de los números de versión y de los cambios incompatibles; autoridad: proyecto Semantic Versioning (convención, no norma).
- [Google AIP-185: API Versioning](https://google.aip.dev/185) — versiones mayores en la ruta; autoridad: Google (guía de diseño).
- [Google AIP-180: Backwards compatibility](https://google.aip.dev/180) — cambios compatibles e incompatibles; autoridad: Google (guía de diseño).
- [The Sunset HTTP Header Field (RFC 8594)](https://www.rfc-editor.org/rfc/rfc8594) — fecha de retiro de un recurso; autoridad: IETF.
- [The Deprecation HTTP Response Header Field (RFC 9745)](https://www.rfc-editor.org/rfc/rfc9745) — anuncio de obsolescencia; autoridad: IETF.
- [HTTP Semantics (RFC 9110)](https://www.rfc-editor.org/rfc/rfc9110) — semántica de cabeceras y métodos; autoridad: IETF.
- [Tolerant Reader, Martin Fowler](https://martinfowler.com/bliki/TolerantReader.html) — criterio de lectura tolerante; autoridad: Martin Fowler (artículo técnico, no norma).
- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html) — descripción formal de un contrato de API; autoridad: OpenAPI Initiative.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real. Los enlaces se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron; eso no verifica que cada afirmación esté en el pasaje citado, y los valores de las cabeceras deben confirmarse en la RFC antes de usarlos.

## Límites y siguiente paso

Se ejecutaron tres experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió ninguna API real, ni clientes reales ni su respuesta a un aviso: las probabilidades de migrar son supuestos del autor. La siguiente clase mira el otro sentido de la comunicación: cuando es la plataforma la que llama al cliente mediante un evento saliente, y qué ocurre si no llega, llega dos veces o llega desordenado.

## Glosario

- **[contrato de API](../../../glosario/entradas/c/contrato-de-api.md):** descripción de qué se puede pedir y qué se devuelve, con sus formas y errores.
- **[cambio aditivo](../../../glosario/entradas/c/cambio-aditivo.md):** cambio que solo añade; compatible o no según el lector.
- **apagado temporal (*brownout*):** fallo programado y anunciado de un recurso obsoleto para que los clientes distraídos lo noten.
- **[soporte tras la sucesora](../../../glosario/entradas/s/soporte-tras-la-sucesora.md):** plazo durante el cual una versión recibe parches después de publicarse la siguiente.
- **[telemetría de versión](../../../glosario/entradas/t/telemetria-de-version.md):** recuento de solicitudes por versión y por cliente.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Cambio aditivo](../../../glosario/entradas/c/cambio-aditivo.md) · [Cambio compatible](../../../glosario/entradas/c/cambio-compatible.md) · [Contrato de API](../../../glosario/entradas/c/contrato-de-api.md) · [Lector tolerante](../../../glosario/entradas/l/lector-tolerante.md) · [Soporte tras la sucesora](../../../glosario/entradas/s/soporte-tras-la-sucesora.md) · [Telemetría de versión](../../../glosario/entradas/t/telemetria-de-version.md) · [Versión mayor](../../../glosario/entradas/v/version-mayor.md).

---

[← SE-P20-C014 — Paginación, filtros y diseño de consultas](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c014-paginacion-filtros-y-diseno-de-consultas/README.md) · [↑ Parte 20](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P20-C015.html) · [SE-P20-C016 — Webhooks y eventos salientes →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-20-backend-apis-y-procesamiento-asincrono/se-p20-c016-webhooks-y-eventos-salientes/README.md)
