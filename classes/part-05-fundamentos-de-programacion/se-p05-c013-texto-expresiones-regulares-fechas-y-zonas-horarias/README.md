# SE-P05-C013 — Texto, expresiones regulares, fechas y zonas horarias

[← SE-P05-C012 — Depuración y programación defensiva](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md) · [↑ Parte 05](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P05-C013.html) · [SE-P05-C014 — Tipos algebraicos y genéricos →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que trates el texto y el tiempo como datos con reglas propias y no como cadenas y números sin más. Debes poder explicar por qué dos textos que se ven idénticos no son iguales, escribir una expresión regular cuyo costo no explote con una entrada hostil, y representar un instante de modo que nadie tenga que adivinar su zona horaria.

**Por qué aparece aquí.** `SE-P05-C007` distinguió texto y bytes y la codificación UTF-8; `SE-P05-C012` fijó que los datos de fuera se validan en la frontera. El texto libre y las fechas son los datos de fuera que más a menudo llegan rotos o ambiguos. Esta clase da las reglas para validarlos y prepara a `SE-P05-C014`, donde el tipo de un valor deja de admitir estados inválidos.

**Error conceptual que debe corregir.** Creer que una cadena es una secuencia de «letras», que una expresión regular es barata porque es corta y que una fecha es un número con un formato. Una letra visible puede ser uno o dos puntos de código; una regex corta puede necesitar un número exponencial de pasos; y la hora «2:30» puede no existir o existir dos veces.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántas de doce palabras con acento son iguales con `==` cuando están escritas de dos maneras y cuántos pasos necesita un patrón anidado para rechazar veinte letras. Luego comparas el patrón anidado con el plano en cinco tamaños, mides qué cambia al normalizar el texto y clasificas veinte horas locales de dos madrugadas de 2026 como únicas, inexistentes o ambiguas. Cada predicción se escribe antes de la ejecución.

**Evidencia de aprendizaje.** `texto-fechas-log.md` con las predicciones, la salida de `python scripts/experiments_part05_amp.py texto`, una regla de normalización de nombres para la CLI diagnóstica, una lista de patrones revisados con su costo en el peor caso y una política de fechas (UTC al guardar, zona al mostrar).

**Límite de la conclusión.** Las doce palabras, los patrones y las fechas son sintéticos. Los pasos de la regex son los de un modelo de retroceso que escribió el autor, no del motor `re` ni tiempo medido. Las zonas usan una sola región (Europe/Madrid) y un solo año con la base de zonas horarias del sistema; las reglas de otras zonas, y las del futuro, cambian por decreto.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| [Unicode Standard Annex 15: formas de normalización](https://www.unicode.org/reports/tr15/) | Define las formas NFC y NFD y la equivalencia canónica entre un carácter precompuesto y una base con marca combinante. | No dice qué forma debe usar tu programa. |
| [Python: unicodedata](https://docs.python.org/3/library/unicodedata.html) | `unicodedata.normalize` convierte una cadena a una de las cuatro formas. | No normaliza por sí sola lo que otras bibliotecas comparen. |
| [Python: tipos integrados, cadenas (casefold)](https://docs.python.org/3/library/stdtypes.html) | `str.casefold()` es una conversión más agresiva que `lower()` para comparar sin distinguir mayúsculas. | No resuelve la comparación según el idioma. |
| [Python: módulo re](https://docs.python.org/3/library/re.html) | Define la sintaxis, la semántica de `\w` para cadenas Unicode y la diferencia entre `match`, `search` y `fullmatch`. | No acota el costo de un patrón en el peor caso. |
| [Python: HOWTO de expresiones regulares](https://docs.python.org/3/howto/regex.html) | Describe cómo el motor retrocede cuando un cuantificador voraz no permite completar la coincidencia. | No cuantifica el retroceso. |
| [Cox, «Regular Expression Matching Can Be Simple And Fast»](https://swtch.com/~rsc/regexp/regexp1.html) | Explica por qué los motores con retroceso pueden tardar tiempo exponencial en ciertos patrones y cómo otros algoritmos evitan ese caso. | No mide el motor de Python ni dice cuáles de sus patrones fallan. |
| [Python: datetime](https://docs.python.org/3/library/datetime.html) | Distingue fechas ingenuas y conscientes de zona, y define la comparación y la aritmética entre ellas. | No decide qué zona corresponde a una persona. |
| [Python: zoneinfo](https://docs.python.org/3/library/zoneinfo.html) | Da acceso a la base de zonas horarias de IANA desde la biblioteca estándar. | No garantiza que la base del sistema esté actualizada. |
| [PEP 495: horas locales ambiguas](https://peps.python.org/pep-0495/) | Introduce el atributo `fold` para distinguir las dos veces que ocurre una hora local ambigua. | No describe qué zona tiene cambios de hora. |
| [RFC 3339: fecha y hora en Internet](https://www.rfc-editor.org/rfc/rfc3339) | Define un perfil de ISO 8601 con desfase explícito para intercambiar instantes. | No dice qué zona mostrar al usuario. |

## Antes de empezar

Recupera `SE-P05-C007` (texto, bytes y codificación) y `SE-P05-C012` (validar en la frontera). La pregunta activa es: **si una persona escribe «canción» en el formulario y otra la busca, ¿por qué podría no encontrarla aunque ambas vean la misma palabra?**

## Prerrequisitos

- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar (`re`, `unicodedata`, `zoneinfo`, `datetime`). En Windows `zoneinfo` puede necesitar el paquete `tzdata`.
- Haber visto la diferencia entre `str` y `bytes` (`SE-P05-C007`).
- Saber leer una expresión regular sencilla (clases, cuantificadores, grupos).

## Problema auténtico

La CLI diagnóstica acepta un nombre de objetivo escrito por la persona y una hora de inicio. Un técnico copia «canción» desde un documento y el sistema no lo encuentra en el catálogo, donde está escrito igual a la vista. Otro valida el identificador con un patrón anidado «para ser flexible» y un archivo con una línea hostil de veinte caracteres paraliza el proceso durante minutos. Una ventana de mantenimiento programada «a las 02:30 del último domingo de marzo» no existe en la zona del servidor, y la de octubre se ejecuta dos veces.

## Objetivos observables

Al terminar podrás:

1. explicar qué es un punto de código, una marca combinante y una forma de normalización, y normalizar antes de comparar o buscar;
2. escribir expresiones regulares cuyo peor caso crezca de forma polinómica y detectar un patrón con retroceso explosivo;
3. decidir cuándo una regex es la herramienta y cuándo conviene un analizador o una función concreta;
4. distinguir fecha ingenua y consciente, instante y hora local, y guardar instantes en UTC con desfase explícito;
5. reconocer horas locales inexistentes y ambiguas y los días de 23 y 25 horas.

## Mapa conceptual

![Diagrama de flujo con 9 pasos. Recorrido: «Texto de fuera» y «Fecha de fuera»; luego «Normalizar a una forma» y «Zona y desfase explícitos»; luego «Validar con un patrón acotado» y «Instante en UTC»; luego «Valor del dominio» y «Hora local al mostrar»; luego «Comparar y buscar».](../../../site/assets/figures/mermaid-85702e0313.svg)

El mapa se lee de lo que llega de fuera a lo que el programa compara: el texto se normaliza antes de validarse, la fecha se ata a una zona antes de convertirse a un instante, y solo después se compara o se busca. No es una receta para todos los formatos: cada paso tiene reglas propias, que las secciones siguientes desarrollan.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Texto y normalización | Dos textos idénticos a la vista pueden no ser iguales. | Pares iguales antes y después de normalizar |
| Expresiones regulares y su costo | Un patrón corto puede paralizar un servicio. | Pasos para el patrón anidado y el plano |
| Mayúsculas y comparación | `lower()` no basta para comparar sin distinguir mayúsculas. | Resultado de `casefold` frente a `lower` |
| Fechas ingenuas y conscientes | Mezclarlas produce errores o resultados silenciosamente falsos. | Comparación entre ingenua y consciente |
| Zonas horarias y cambios de hora | Hay horas que no existen o se repiten y días de 23 y 25 horas. | Horas únicas, inexistentes y ambiguas |
| Instantes e intercambio | Un instante se guarda con desfase explícito para no adivinar. | Formato RFC 3339 con desfase |

## Conceptos y decisiones

### 1. Texto: puntos de código, marcas y normalización

Una cadena de Python es una secuencia de **puntos de código** Unicode. Lo que se ve como una letra puede ser uno (`ó`, U+00F3, forma precompuesta) o dos (`o` más la marca combinante U+0301): Unicode declara ambas equivalentes y define las formas de **normalización** para pasar de una a otra: NFC compone, NFD descompone. Python compara cadenas punto de código a punto de código, de modo que las dos escrituras no son iguales con `==` aunque se vean igual.

El experimento tomó doce palabras con acento y las escribió en NFC y en NFD. Con `==`, **0 de 12** pares eran iguales; con `in`, **0 de 12** palabras NFC se hallaban dentro de la versión NFD; la expresión `\w+` sobre el texto NFD produjo **24** tokens para 12 palabras, porque la marca combinante no es un carácter de palabra y corta la palabra en dos. Normalizando a NFC se obtuvieron **12** pares iguales, **12** palabras halladas y **12** tokens. El texto NFC ocupó 72 puntos de código y 84 bytes en UTF-8; el NFD, 84 puntos y 96 bytes.

![Barras agrupadas: con formas mezcladas NFC y NFD, 0 de 12 pares son iguales con ==, 0 de 12 palabras se hallan con in y la expresión \w+ produce 24 tokens para 12 palabras; tras normalizar a NFC son 12 iguales, 12 halladas y 12 tokens.](../../../content/part-05/figures/se-p05-c013-palabras-iguales-antes-y-despues-de-normalizar.svg)

**Cómo leer la figura.** Cada grupo es una operación; la barra coral es el resultado con formas mezcladas y la verde, tras normalizar. La figura muestra tres operaciones distintas (igualdad, búsqueda y tokenización) que fallan por la misma causa. **Dónde deja de valer:** normalizar a NFC no resuelve todo, porque no trata las mayúsculas (`casefold`), los espacios invisibles, los caracteres de aspecto parecido de otros alfabetos ni la comparación según el idioma; son 12 palabras españolas sintéticas, no un corpus.

La decisión práctica es **normalizar en la frontera** y guardar una sola forma (NFC es la habitual en la web y en la mayoría de sistemas). Para comparar sin distinguir mayúsculas se usa `casefold()`: `"straße".lower()` sigue siendo `"straße"` y no es igual a `"strasse"`, mientras que `"straße".casefold()` sí lo es (en el experimento: `lower` igual a `strasse`, falso; `casefold`, verdadero; `upper` da `STRASSE`). Ni `casefold` ni la normalización ordenan alfabéticamente: eso depende de la configuración regional.

```python
import unicodedata

a = "canción"                                   # NFC
b = unicodedata.normalize("NFD", a)             # 'o' + marca combinante
print(a == b, len(a), len(b))                   # False 7 8
print(unicodedata.normalize("NFC", b) == a)     # True
```

### 2. Expresiones regulares: qué hacen y cuánto cuestan

Una **expresión regular** describe un conjunto de cadenas. El motor de Python procesa la mayoría de los patrones con **retroceso**: avanza eligiendo, y si más adelante falla, vuelve atrás y prueba otra elección. Con cuantificadores anidados sobre los mismos caracteres, el número de elecciones posibles crece de forma exponencial: en `(a+)+b` sobre `aaaa…a` (sin `b`), hay una forma distinta de repartir las `a` entre los grupos por cada subconjunto de cortes, y el motor las prueba todas antes de rechazar.

El experimento no mide tiempo. Cuenta los pasos de un modelo de retroceso ingenuo escrito por el autor para `(a+)+b` y para `a+b` sobre cadenas de n letras `a`, y comprobó que el motor `re` coincide con el modelo en el resultado (no hay coincidencia) para n de 4, 8 y 12.

| n | Pasos de `(a+)+b` | Pasos de `a+b` |
|---|---|---|
| 4 | 23 | 9 |
| 8 | 383 | 17 |
| 12 | 6 143 | 25 |
| 16 | 98 303 | 33 |
| 20 | 1 572 863 | 41 |

![Barras agrupadas en escala logarítmica con los pasos de retroceso de un modelo para rechazar n letras a: el patrón anidado necesita 23, 383, 6 143, 98 303 y 1 572 863 pasos para n de 4, 8, 12, 16 y 20; el plano, 9, 17, 25, 33 y 41.](../../../content/part-05/figures/se-p05-c013-pasos-de-retroceso-de-un-patron-anidado.svg)

**Cómo leer la figura.** El eje vertical es logarítmico, así que una barra el doble de alta no es el doble de pasos. Cada cuatro letras más, el patrón anidado multiplica por 16 sus pasos y el plano suma 8: la diferencia entre una curva exponencial y una recta. **Dónde deja de valer:** son pasos de un modelo, no tiempo ni pasos del motor `re`, que aplica optimizaciones en algunos casos; sirve para entender la forma del crecimiento y para saber qué patrón revisar, no para predecir segundos.

Qué hacer: **anclar** el patrón (`fullmatch` en lugar de `search` cuando se valida todo el valor), **evitar cuantificadores anidados sobre el mismo conjunto** (`(a+)+`, `(a|aa)+`, `(.*)*`), **limitar la longitud de la entrada antes de aplicar la regex** (una línea de 20 caracteres con el patrón anidado es el problema; una de un millón lo agrava) y, para entradas hostiles, preferir un analizador sencillo o una biblioteca de automatas sin retroceso. La regex se reserva para lo que es verdaderamente regular; un formato con estructura (JSON, HTML, direcciones completas) merece un analizador, y un identificador de una forma fija se valida con una función de tres líneas más fácil de probar.

### 3. Fechas: ingenuas, conscientes e instantes

Un `datetime` **ingenuo** (sin `tzinfo`) es una fecha y hora de reloj sin zona: puede significar cualquier instante. Uno **consciente** lleva una zona o desfase y designa un instante concreto. Python se niega a ordenar uno frente al otro (`datetime(2026, 1, 1) < datetime(2026, 1, 1, tzinfo=timezone.utc)` lanza `TypeError`; el experimento lo confirmó), lo cual protege de un error silencioso, pero no protege de usar ingenuas en todas partes. La regla de ingeniería es **guardar y comparar instantes** (UTC o desfase explícito, como en el perfil RFC 3339: `2026-03-28T12:00:00+01:00`) y **convertir a hora local solo para mostrar**.

### 4. Zonas horarias: horas que no existen y horas que se repiten

Una **zona horaria** de la base IANA (`Europe/Madrid`) no es un desfase fijo: es un conjunto de reglas que cambian el desfase en ciertas fechas. En el cambio de primavera, el reloj salta y una franja de horas locales **no existe**; en el de otoño, retrocede y una franja ocurre **dos veces** (**ambigua**; PEP 495 añadió `fold` para elegir cuál). El experimento recorrió 20 horas locales (de 00:00 a 04:45 cada 15 minutos) de dos noches de 2026 en Europe/Madrid: el 29 de marzo, **16** eran únicas y **4** inexistentes (02:00–02:45); el 25 de octubre, **16** únicas y **4** ambiguas. Sobre los 365 días de 2026, **363** duraron 24 horas, **1** duró 23 y **1** duró 25.

![Barras agrupadas con 20 horas locales de la madrugada en Europe/Madrid: el 29 de marzo de 2026, 16 únicas y 4 inexistentes; el 25 de octubre de 2026, 16 únicas y 4 ambiguas.](../../../content/part-05/figures/se-p05-c013-horas-locales-inexistentes-y-ambiguas.svg)

**Cómo leer la figura.** Cada grupo es una noche; las barras cuentan cuántas de las 20 horas locales son únicas (verde), inexistentes (coral) o ambiguas (dorado). Cuatro de veinte horas es una de cada cinco en esa madrugada: suficiente para que una programación «a las 02:30» falle una vez por año. **Dónde deja de valer:** es una zona y un año; otras zonas cambian en otras fechas, algunas no cambian y las reglas se modifican por decreto, de modo que los datos de la base deben mantenerse actualizados y el futuro lejano no es fiable.

La aritmética tiene su trampa: en Python, sumar `timedelta(hours=24)` a un `datetime` consciente con `tzinfo` de zona suma sobre el reloj de pared. El experimento sumó 24 horas a `2026-03-28 12:00` en Madrid y obtuvo `2026-03-29T12:00:00+02:00`, que son **23 horas reales**; convirtiendo a UTC, sumando y volviendo se obtuvo `2026-03-29T13:00:00+02:00`. Para «dentro de 24 horas reales» se opera en UTC; para «mañana a la misma hora» se opera sobre la hora local, y hay que decidir qué hacer si esa hora no existe.

```python
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

tz = ZoneInfo("Europe/Madrid")
ahora = datetime(2026, 3, 28, 12, 0, tzinfo=tz)
print((ahora + timedelta(hours=24)).isoformat())
print((ahora.astimezone(timezone.utc) + timedelta(hours=24)).astimezone(tz).isoformat())
```

### 5. Decidir con el dominio

Para la CLI diagnóstica, la política es: el nombre del objetivo se normaliza a NFC, se compara con `casefold` y se valida con `fullmatch` y un patrón sin cuantificadores anidados tras limitar la longitud; el instante de inicio se acepta solo con desfase explícito (rechazando ingenuas en la frontera, como enseñó `SE-P05-C012`), se guarda en UTC y se muestra en la zona de quien lo consulta; una programación recurrente se guarda como regla («a las 02:30 hora de Madrid») junto con la política para horas inexistentes y ambiguas, no como una lista de instantes.

## Definiciones de trabajo

- **[punto de código](../../../glosario/entradas/p/punto-de-codigo.md):** número que identifica un carácter en Unicode; una letra visible puede ser varios.
- **[normalización](../../../glosario/entradas/n/normalizacion.md):** conversión de un texto a una forma canónica, como NFC o NFD.
- **[retroceso](../../../glosario/entradas/r/retroceso.md):** estrategia de un motor de regex que vuelve atrás y prueba otra elección cuando una falla.
- **[instante](../../../glosario/entradas/i/instante.md):** punto único de la línea del tiempo, independiente de la zona.
- **[hora local ambigua o inexistente](../../../glosario/entradas/h/hora-local-ambigua-o-inexistente.md):** hora de reloj que ocurre dos veces o ninguna por un cambio de hora.

Las definiciones describen el uso en la CLI diagnóstica. Los estándares enlazados al final fijan los detalles de Unicode, de las zonas horarias y del intercambio de fechas.

## Ejemplo mínimo

Predice si la búsqueda encuentra la palabra antes de ejecutar.

```python
import unicodedata

catalogo = {unicodedata.normalize("NFC", "canción")}
escrito = unicodedata.normalize("NFD", "canción")          # copiado de otro documento
print(escrito in catalogo)                                  # False
print(unicodedata.normalize("NFC", escrito) in catalogo)    # True
```

Resultado: `False` y `True`. La palabra se ve igual, pero tiene un punto de código más; normalizar en la frontera lo resuelve. Es el defecto del técnico que no encuentra «canción», reducido a cuatro líneas.

## Ejemplo profesional

La CLI diagnóstica incorpora una función `normalizar_objetivo(texto)` en la frontera: `unicodedata.normalize("NFC", texto).strip().casefold()`, con un límite de 128 caracteres comprobado antes de aplicar el patrón de validación (`fullmatch` con una clase de caracteres y un solo cuantificador). El catálogo guarda la forma normalizada y la forma original para mostrarla. Para el inicio de una ventana de mantenimiento, el archivo de plan exige un instante con desfase (`2026-03-29T01:30:00+00:00`), se rechaza cualquier fecha ingenua con un mensaje que indica la regla, y las recurrentes se guardan como una regla con zona y política para inexistentes (adelantar a la primera hora válida) y ambiguas (ejecutar solo la primera). Una prueba recorre las dos madrugadas del experimento para comprobar que la ventana se ejecuta una vez por noche.

## Práctica guiada

1. Predice, para cada operación de la figura de texto, el resultado con y sin normalizar; luego ejecuta `python scripts/experiments_part05_amp.py texto` y corrige.
2. Escribe tu propio modelo de retroceso para `(a+)+b` y comprueba que da 23 pasos para n = 4.
3. Sustituye el patrón anidado por uno plano y comprueba que reconoce las mismas cadenas válidas con pruebas.
4. Escribe una función de validación con `fullmatch` y un límite de longitud y pruébala con una línea hostil de 1 000 caracteres.
5. Clasifica, con `zoneinfo`, las horas locales de la noche del cambio de hora de tu zona en un año reciente.
6. Calcula «dentro de 24 horas» de dos maneras (reloj de pared y UTC) un día antes del cambio y explica la diferencia.
7. Entrega `texto-fechas-log.md` y pide a otra persona que prediga un fragmento con una marca combinante y una fecha ingenua.

## Ejercicios

1. **Normalización:** escribe una función que compare dos nombres sin distinguir acentos escritos de distinto modo ni mayúsculas, y prueba «niño» en NFC y NFD.
2. **Regex:** identifica cuál de `^(\d+)*$`, `^\d+$` y `^(\d+\.?)+$` tiene riesgo de retroceso explosivo y por qué.
3. **Elección:** decide si validar una dirección de correo completa con una regex es razonable y qué harías en su lugar.
4. **Ingenua o consciente:** reescribe tres líneas que usan `datetime.now()` para que guarden un instante con desfase.
5. **Cambio de hora:** decide qué debe ocurrir con una tarea programada a las 02:30 en la noche de primavera y en la de otoño, y escribe la prueba.

## Reto verificable

Entrega `texto-fechas-log.md` con las predicciones, la tabla de pasos con el modelo propio, la regla de normalización, los patrones revisados con su peor caso, la política de fechas y las pruebas de las dos madrugadas. Se aprueba si otra persona reproduce las cifras desde un checkout limpio y puede señalar qué entrada rompería tu validación. No se aprueba por una regex más corta ni por una fecha que «funciona en mi equipo».

## Caso conductor

La CLI diagnóstica ya rechaza datos rotos en la frontera (`SE-P05-C012`). Ahora decide cómo se normaliza un nombre, qué patrones son seguros y cómo se guarda un inicio de ventana. Recupera `SE-P05-C014`: el siguiente paso es que el programa no pueda representar un texto sin validar ni una fecha ingenua, y esta clase deja las reglas que esos tipos encapsularán. Cambia después una sola decisión (NFC por NFD, o UTC por hora local) y observa qué prueba falla.

## Preguntas frecuentes

### ¿Siempre hay que normalizar?

En la frontera, antes de comparar, buscar o guardar nombres escritos por personas. No se normaliza el contenido que debe conservarse byte a byte (firmas, hashes de archivos) ni los identificadores que ya tienen una forma definida.

### ¿La regex de Python es siempre lenta?

No: la mayoría de los patrones son rápidos. El riesgo es de ciertos patrones con cuantificadores anidados o alternancias solapadas frente a entradas hostiles; se revisan los patrones que reciben texto de fuera.

### ¿Guardo la hora local o UTC?

El instante en UTC (o con desfase explícito) y, si la intención humana es «a las 9:00 donde esté la persona», la regla con su zona. Guardar solo la hora local pierde información.

### ¿Qué hago con una hora ambigua?

Una política explícita: elegir la primera o la segunda ocurrencia (`fold`), o pedir el desfase. Lo inaceptable es no haber decidido.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **dos textos iguales a la vista no se encuentran**. **Síntoma:** `escrito in catalogo` da `False` para «canción». **Hipótesis rivales:** (a) hay un espacio o carácter invisible; (b) los textos usan formas Unicode distintas; (c) cambian las mayúsculas. **Prueba:** imprime `len(a)`, `len(b)` y `[hex(ord(c)) for c in b]`; si el segundo texto tiene un `0x301`, la hipótesis (b) se confirma. **Corrección:** `unicodedata.normalize("NFC", ...)` en la frontera. **Regresión:** una prueba con la misma palabra en NFD. **Qué no prueba:** que otras diferencias de aspecto (letras de otros alfabetos parecidas) no existan; solo cierra esta causa.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| Un texto no se encuentra aunque se ve igual | Formas Unicode distintas | Normalizar a NFC en la frontera |
| Un servicio se paraliza con una línea | Patrón con cuantificadores anidados | Quitar el anidamiento, limitar longitud, `fullmatch` |
| Una comparación sin mayúsculas falla con «ß» | Se usó `lower()` | `casefold()` |
| Un `TypeError` al comparar fechas | Se mezclaron ingenuas y conscientes | Fechas conscientes en toda la frontera |
| Una tarea no se ejecuta o se ejecuta dos veces en el cambio de hora | Se guardó la hora local sin regla | Guardar instante o regla con política de inexistentes y ambiguas |
| «Dentro de 24 horas» llega a las 13:00 en lugar de las 12:00 | Se sumó sobre el reloj de pared | Operar en UTC para duraciones reales |

## Entorno y archivos clave

```text
work/SE-P05-C013/
├── README.md
├── texto/
│   ├── normalizar.py
│   └── patrones.py
├── fechas/
│   └── ventanas.py
├── tests/
│   ├── test_normalizacion.py
│   └── test_cambio_de_hora.py
└── evidence/texto-fechas-log.md
```

El `README` declara plataforma, versión de Python, semilla (505) y comandos. El experimento es `scripts/experiments_part05_amp.py texto` y usa `re`, `unicodedata`, `zoneinfo` y `datetime`; los recuentos fueron idénticos en CPython 3.12.9 (Windows 11, con el paquete `tzdata`) y 3.12.3 (Ubuntu bajo WSL2, con la base del sistema). Si `zoneinfo` falla en Windows, instala `tzdata` con `python -m pip install tzdata`.

## Seguridad, ética y accesibilidad

- una regex vulnerable a retroceso con entrada de fuera es una vía de denegación de servicio: limita la longitud antes de aplicarla y revisa los patrones que reciben texto no confiable;
- normalizar y comparar sin distinguir mayúsculas también afecta a la identidad de las personas: un nombre bien escrito no debe quedar fuera por una diferencia invisible, y los caracteres de aspecto parecido de otros alfabetos pueden usarse para suplantar identificadores;
- no registres nombres reales en los logs de depuración; usa datos sintéticos;
- muestra las fechas de forma que se entiendan sin depender de un formato local ambiguo (`03/04` puede ser marzo o abril) e incluye la zona cuando importe;
- escribe los mensajes de rechazo con la regla incumplida y un ejemplo válido, en texto claro, para que se lean con un lector de pantalla.

## Puente hacia el trabajo con agentes

Un agente que «valida un nombre» tiende a proponer una regex larga copiada de internet y a usar `datetime.now()` sin zona. Pídele que indique el peor caso del patrón (cuantificadores anidados, límite de longitud), que normalice antes de comparar, que use fechas conscientes y que escriba una prueba para cada una de las dos madrugadas de cambio de hora. Revisa especialmente cualquier patrón con `(x+)+` o `(.*)*` y cualquier comparación con `lower()`.

## Transferencia

Traslada las reglas a otro dominio sintético (por ejemplo, la agenda de una clínica ficticia con nombres de pacientes y citas en varias zonas): cambia los datos y conserva el procedimiento de normalizar, acotar patrones y guardar instantes. La transferencia está lograda cuando explicas qué dependía de la zona Europe/Madrid y del año 2026 del experimento y qué es un principio general.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de por qué dos textos iguales a la vista no se comparan iguales |
| corrección | cifras de pasos, normalización y horas reproducibles |
| diseño | patrones acotados y política de fechas justificados |
| diagnóstico | reproducción de un texto no hallado con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se midió: tiempo del motor `re`, otras zonas y años |
| reproducibilidad | versiones, semilla, comandos, salida y límites declarados |

## Fuentes

- [Unicode Standard Annex 15: Unicode Normalization Forms](https://www.unicode.org/reports/tr15/) — formas NFC y NFD y equivalencia canónica; autoridad: Consorcio Unicode.
- [Python: unicodedata](https://docs.python.org/3/library/unicodedata.html) — `normalize` y propiedades de caracteres; autoridad: Python Software Foundation.
- [Python: tipos integrados (str.casefold)](https://docs.python.org/3/library/stdtypes.html) — conversión para comparar sin distinguir mayúsculas; autoridad: Python Software Foundation.
- [Python: módulo re](https://docs.python.org/3/library/re.html) — sintaxis, `\w` y `fullmatch`; autoridad: Python Software Foundation.
- [Python: HOWTO de expresiones regulares](https://docs.python.org/3/howto/regex.html) — cómo retrocede el motor ante un cuantificador voraz; autoridad: Python Software Foundation.
- [Russ Cox, Regular Expression Matching Can Be Simple And Fast](https://swtch.com/~rsc/regexp/regexp1.html) — costo exponencial del retroceso y alternativas; autoridad: artículo técnico del autor, no norma.
- [Python: datetime](https://docs.python.org/3/library/datetime.html) — fechas ingenuas y conscientes, comparación y aritmética; autoridad: Python Software Foundation.
- [Python: zoneinfo](https://docs.python.org/3/library/zoneinfo.html) — zonas horarias IANA en la biblioteca estándar; autoridad: Python Software Foundation.
- [PEP 495: Local Time Disambiguation](https://peps.python.org/pep-0495/) — atributo `fold` para horas ambiguas; autoridad: Python Software Foundation.
- [RFC 3339: Date and Time on the Internet: Timestamps](https://www.rfc-editor.org/rfc/rfc3339) — formato de instantes con desfase explícito; autoridad: IETF.

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real. Los enlaces se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron.

## Límites y siguiente paso

Se ejecutó un experimento con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se midió tiempo de ninguna expresión regular en el motor `re`, no se probaron otras zonas, años ni calendarios y la normalización se limitó a NFC y NFD. El bloque continúa con `SE-P05-C014`, que hace que los tipos del programa no puedan representar un texto sin validar ni una fecha ingenua.

## Glosario

- **[marca combinante](../../../glosario/entradas/m/marca-combinante.md):** carácter que se dibuja sobre el anterior, como el acento en una letra descompuesta.
- **[NFC y NFD](../../../glosario/entradas/n/nfc-y-nfd.md):** formas de normalización que componen o descomponen los caracteres con marcas.
- **[casefold](../../../glosario/entradas/p/plegado-de-mayusculas.md):** conversión para comparar texto sin distinguir mayúsculas, más completa que `lower()`.
- **[desfase (offset)](../../../glosario/entradas/d/desfase.md):** diferencia respecto de UTC que acompaña a un instante.
- **[fold](../../../glosario/entradas/f/fold.md):** atributo que elige la primera o la segunda ocurrencia de una hora local ambigua.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Desfase](../../../glosario/entradas/d/desfase.md) · [Fold](../../../glosario/entradas/f/fold.md) · [Hora local ambigua o inexistente](../../../glosario/entradas/h/hora-local-ambigua-o-inexistente.md) · [Instante](../../../glosario/entradas/i/instante.md) · [Marca combinante](../../../glosario/entradas/m/marca-combinante.md) · [NFC y NFD](../../../glosario/entradas/n/nfc-y-nfd.md) · [Normalización](../../../glosario/entradas/n/normalizacion.md) · [Plegado de mayúsculas](../../../glosario/entradas/p/plegado-de-mayusculas.md) · [Punto de código](../../../glosario/entradas/p/punto-de-codigo.md) · [Retroceso](../../../glosario/entradas/r/retroceso.md).

---

[← SE-P05-C012 — Depuración y programación defensiva](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c012-depuracion-y-programacion-defensiva/README.md) · [↑ Parte 05](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P05-C013.html) · [SE-P05-C014 — Tipos algebraicos y genéricos →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-05-fundamentos-de-programacion/se-p05-c014-tipos-algebraicos-y-genericos/README.md)
