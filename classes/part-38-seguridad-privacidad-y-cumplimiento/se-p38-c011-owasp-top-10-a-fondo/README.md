# SE-P38-C011 — OWASP Top 10 a fondo

[← SE-P38-C010 — Cumplimiento, evidencia y límites legales](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c010-cumplimiento-evidencia-y-limites-legales/README.md) · [↑ Parte 38](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P38-C011.html) · [SE-P38-C012 — Identidad federada: SAML y OIDC →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md)

## Punto profesional y fundamento pedagógico

**Punto profesional.** La clase existe para que dejes de usar la lista OWASP Top 10 como un cartel de diez nombres y la uses como un instrumento: para cada categoría debes poder escribir los casos de abuso concretos, ejecutarlos contra la versión vulnerable y contra la corregida, y contar cuántos acepta cada una. Una categoría que no sabes traducir en casos de abuso medibles no está controlada, solo nombrada.

**Por qué aparece aquí.** Las clases `SE-P38-C001` a `SE-P38-C010` trataron los controles por separado: amenazas, identidad, autorización, inyección, criptografía, secretos, privacidad, ciclo de desarrollo seguro, vulnerabilidades y cumplimiento. Esta clase las recorre en el orden en que una auditoría las nombra y pregunta cuáles de esos controles se mantienen cuando el atacante cambia de forma la misma idea. Prepara el taller `SE-P38-C015`, que ataca cuatro controles que parecen funcionar, y es una ampliación del bloque: da el vocabulario común que usan los informes de seguridad.

**Error conceptual que debe corregir.** Creer que cumplir una lista de categorías equivale a estar protegido. La lista describe *clases de defecto*, ordenadas por frecuencia y gravedad en datos de la comunidad; no es un estándar de verificación ni una garantía. Un control que bloquea la forma conocida de un abuso (la cadena `localhost`, la comilla simple) puede aceptar la misma idea escrita de otro modo.

**Secuencia de aprendizaje.** Antes de ejecutar, predices cuántos de 128 casos de abuso de control de acceso acepta una aplicación que solo comprueba que hay sesión; luego mides cinco categorías contra su versión corregida, y por último observas dónde la «corrección» sigue aceptando abusos (la ordenación que no se puede parametrizar, la lista negra de direcciones, la actualización solo de lo directo). La secuencia usa predicción, explicación propia, contraste y recuperación. [ICAP](https://icap.education.asu.edu/research) distingue participación de construcción de conocimiento; aquí construyes el caso de abuso antes de ver la defensa.

**Evidencia de aprendizaje.** `owasp-log.md` con una tabla de casos de abuso por categoría, el recuento aceptado por la versión vulnerable y por la corregida, los casos que la corregida todavía acepta con su explicación, y una nota que diga qué categoría de la lista no pudiste traducir en casos medibles y por qué.

**Límite de la conclusión.** La aplicación es de doce documentos y cuatro usuarios, escrita por el autor; los casos de abuso son los de un manual, no un catálogo de ataques reales; las probabilidades de configuración y de alcanzabilidad de componentes son supuestos. Las cifras muestran un mecanismo (qué control cierra qué caso), no la frecuencia con que ocurre en producción.

### Trazabilidad fuente → afirmación

| Fuente primaria u oficial | Afirmación que respalda | Lo que no prueba |
|---|---|---|
| OWASP Top 10:2021 (owasp.org/Top10) | Define diez categorías de riesgo de aplicaciones web ordenadas con datos aportados por la comunidad y su asignación a clases de defecto (CWE). | No es un estándar de verificación ni mide la prevalencia en tu producto. |
| OWASP Top 10:2021, A01 Broken Access Control | Describe el control de acceso roto: acceso a objetos ajenos, elevación de privilegios, manipulación de metadatos y fuerza de navegación. | No dice qué modelo de autorización conviene a tu sistema. |
| OWASP Top 10:2021, A03 Injection | Describe la inyección como datos no confiables enviados a un intérprete y la consulta parametrizada como defensa preferida. | No cubre cada intérprete ni cada motor. |
| OWASP Top 10:2021, A05 y A06 | Describen la configuración insegura y los componentes vulnerables o desactualizados como categorías de riesgo. | No cuantifican la deriva de configuración ni la alcanzabilidad de un componente. |
| OWASP Top 10:2021, A10 SSRF y la hoja de prevención | Describen la falsificación de solicitudes del lado del servidor y recomiendan listas de permitidos y validar la dirección resuelta. | No garantizan que una validación concreta no tenga una forma de evasión. |
| OWASP API Security Top 10:2023 | Distingue el control de acceso a nivel de objeto, de propiedad y de función, y la falsificación de solicitudes en APIs. | No sustituye la revisión del diseño de cada API. |

## Antes de empezar

Recupera `SE-P38-C003` (autorización y mínimo privilegio) y `SE-P38-C004` (clases de inyección). La pregunta activa es: **si la aplicación de entregas comprueba que hay sesión pero nunca pregunta de quién es el documento, ¿cuántos de los casos de abuso que escribirías acepta?**

## Prerrequisitos

- Haber completado `SE-P38-C003` y `SE-P38-C004`, o poder explicar la diferencia entre autenticar y autorizar y entre dato e instrucción.
- Python 3.11 o posterior; el experimento usa solo la biblioteca estándar (`sqlite3`, `ipaddress`, `urllib.parse`, `random`).
- Saber leer una consulta SQL sencilla y una URL con sus partes (esquema, usuario, host, puerto, ruta).
- Aceptar que todo lo que se ataca es la base en memoria y la aplicación de juguete del propio experimento.

## Problema auténtico

El equipo de la plataforma de entregas recibe un informe de auditoría con diez filas, una por categoría de la lista OWASP, y una casilla que dice «cumple» o «no cumple». En la fila de control de acceso alguien escribió «cumple: todas las rutas exigen sesión». El martes una persona descubre que cambiar el número del documento en la dirección le muestra la entrega de otra; el jueves, que el enlace de exportación de administración funciona sin ser administradora; el viernes, que un servicio que descarga imágenes por URL acepta la dirección de los metadatos del proveedor. Ninguno de los tres hallazgos contradice la casilla: la casilla afirmaba la categoría, no los casos.

## Objetivos observables

Al terminar podrás:

1. traducir cada categoría de la lista en casos de abuso concretos y contarlos;
2. distinguir autenticar de autorizar y mostrar con cifras que la sesión sola no protege un objeto;
3. explicar por qué una consulta parametrizada cierra la inyección de valores pero no la de identificadores, y qué la cierra;
4. comparar cuatro formas de validar una URL saliente y decir qué evasión deja pasar cada una;
5. calcular la deriva de una configuración endurecida y la diferencia entre marcar un componente por nombre, por versión y por alcanzabilidad.

## Mapa conceptual

![Diagrama de flujo con 7 pasos. Recorrido: «Categoría de la lista»; luego «Casos de abuso concretos»; luego «Versión vulnerable» y «Versión corregida»; luego «Casos aceptados»; luego «Residuo que la corrección no cierra»; luego «Decisión: otro control o riesgo aceptado».](../../../site/assets/figures/mermaid-70fda87876.svg)

El mapa se lee de la categoría a la decisión: una categoría solo se controla cuando se convierte en casos, se mide cuántos acepta cada versión y se explica el residuo. No es una jerarquía de importancia: el orden de la lista cambia con los datos de cada edición.

## Temas y por qué importan

| Tema | Por qué cambia una decisión profesional | Evidencia mínima |
|---|---|---|
| Control de acceso roto (A01) | Es la categoría más frecuente de la edición y no la detecta ninguna herramienta que no conozca tu modelo de dueños. | 128 casos de abuso aceptados y rechazados |
| Inyección (A03) | La defensa correcta depende de dónde va el dato: valor o identificador. | 16 entradas contra cuatro construcciones de consulta |
| Configuración insegura (A05) | Lo endurecido a mano se deteriora y lo único que lo detecta es un control repetido. | 600 ajustes y 180 días de deriva |
| Componentes vulnerables (A06) | El número de alertas cambia según se compare nombre, versión o alcanzabilidad. | 28, 19 y 9 componentes de 80 |
| SSRF (A10) | Una validación de cadenas se evade con la misma dirección escrita de otra forma. | 23 casos contra cinco validaciones |
| Categorías no medidas (A02, A04, A07, A08, A09) | Saber qué parte de la lista el experimento no cubre evita declararla controlada. | Tabla de cobertura y de clases del bloque |

## Conceptos y decisiones

### 1. La lista como instrumento: categoría, caso y residuo

La edición 2021 de la lista agrupa diez categorías que, según su propia descripción, se ordenan con datos de prevalencia aportados por organizaciones y con una encuesta a profesionales. Una categoría no es un defecto: agrupa muchos defectos con una causa común. **Control de acceso roto** agrupa leer el objeto de otra persona, ejecutar una función de administración sin serlo y modificar un campo que no debía ser editable; **configuración insegura** agrupa un valor por defecto, un puerto abierto y un mensaje de error con demasiado detalle. Convertir una categoría en casos obliga a decidir qué debe impedir el control y a quién. El **residuo** es lo que la versión corregida sigue aceptando, a propósito o por omisión; documentarlo es parte del trabajo, porque un residuo no declarado se vuelve un informe de vulnerabilidad más tarde. El límite: la lista no sustituye a un estándar de verificación ni a un modelo de amenazas (`SE-P38-C001`); ordena riesgos, no demuestra cobertura.

### 2. Control de acceso roto (A01): autenticar no es autorizar

La aplicación del experimento tiene cuatro personas, doce documentos con dueño y tres rutas de administración. La **versión vulnerable** comprueba que hay una sesión y nada más: cualquier persona autenticada puede leer, editar o borrar el documento de otra, entrar en una ruta de administración cuya dirección «no está enlazada» y enviar en su perfil un campo `rol` que el servidor copia sin mirar (asignación masiva). La causa es que la decisión de acceso se tomó en la identidad (¿quién eres?) y no en el par persona-recurso (¿esto es tuyo?). La **versión corregida** comprueba en el servidor, en cada operación, que la persona sea la dueña o administradora, protege las rutas de administración por rol y copia solo una lista de campos permitidos. En las categorías de API de la lista de 2023 el mismo defecto se separa en tres: objeto (API1), propiedad (API3, la asignación masiva) y función (API5).

Los casos del experimento son todos los pares persona-documento ajenos (36 por cada una de tres operaciones), tres rutas de administración probadas por cuatro personas sin rol (12) y dos campos peligrosos por persona (8): 128 casos de abuso. El límite: la regla «dueño o administrador» es la más simple posible; los permisos compartidos, delegados y por organización crean casos que este modelo no tiene (`SE-P38-C003`).

![Barras agrupadas con los casos de abuso de control de acceso aceptados de 128: la versión vulnerable acepta 36 lecturas ajenas, 36 ediciones, 36 borrados, 12 accesos a rutas de administración y 8 asignaciones masivas; la corregida acepta 0 de cada tipo.](../../../content/part-38/figures/se-p38-c011-abuso-de-control-de-acceso.svg)

**Cómo leer la figura.** Cada grupo es una clase de abuso y las dos barras son las dos versiones: la coral muestra los casos aceptados por la vulnerable, la verde los de la corregida. La versión vulnerable acepta los 128 casos y la corregida ninguno, y las **43 operaciones legítimas** (las de cada dueño sobre sus documentos, las del administrador y la edición del nombre propio) siguen aceptadas en ambas, de modo que la corrección no se logró a costa de romper el uso. **Dónde deja de valer:** son cuatro usuarios, doce documentos y cinco clases de abuso escritas por el autor; una aplicación real tiene reglas de negocio, permisos compartidos y recursos anidados que este modelo no tiene.

### 3. Inyección (A03): separar el dato, pero solo donde se puede

Un intérprete distingue datos de órdenes por la sintaxis; si el programa construye la orden pegando texto, un dato puede cerrar el literal y añadir una condición. El experimento usa SQLite en memoria con una tabla de notas de tres personas y una tabla de usuarios con campos secretos. La búsqueda **concatenada** deja que 7 de 12 cadenas de abuso (tautologías, comentarios que cortan el resto de la consulta, uniones con la tabla de usuarios) devuelvan algo que no es una nota propia; la **parametrizada**, que envía la consulta y el valor por separado, acepta 0 de 12 y mantiene las 4 búsquedas legítimas. Las otras 5 cadenas fallan en la versión concatenada porque dependen de la sintaxis exacta de la consulta (paréntesis, comillas); no significa que esa versión esté protegida, sino que el atacante necesita otra forma.

El residuo es una cláusula que no admite parámetros: el nombre de la columna de ordenación. Con los valores parametrizados y el nombre pegado como texto, las **4 entradas de abuso** (una subconsulta, una expresión condicional) son aceptadas por el motor; con una **lista de columnas permitidas** son 0 y las 3 ordenaciones legítimas siguen funcionando. La regla general de `SE-P38-C004` se confirma: el parámetro defiende valores; los identificadores y las palabras clave se eligen de un conjunto cerrado. El límite: son 16 cadenas contra un solo motor; un marco de trabajo que construye consultas a partir de objetos puede reintroducir el defecto en los casos que no cubre, y la inyección también ocurre en otros intérpretes (órdenes del sistema, plantillas, expresiones de consulta de documentos).

![Barras agrupadas con las entradas de abuso aceptadas: de 12 cadenas en un valor, la consulta concatenada acepta 7 y la parametrizada 0; de 4 entradas en la ordenación, la parametrizada con columna pegada acepta 4 y la lista de columnas permitidas 0.](../../../content/part-38/figures/se-p38-c011-inyeccion-segun-la-construccion-de-la-consulta.svg)

**Cómo leer la figura.** Las barras coral son la construcción vulnerable de cada situación y las verdes la defensa que corresponde. Obsérvese que la consulta «parametrizada» de la derecha acepta las 4 entradas: es parametrizada en los valores y vulnerable en la ordenación, y por eso un informe que diga «usamos consultas parametrizadas» sin más es incompleto. **Dónde deja de valer:** las cadenas son de manual y el motor es SQLite en memoria; el recuento no dice nada sobre otro motor, otro dialecto ni un marco de trabajo concreto.

### 4. Configuración insegura (A05): lo endurecido se deteriora

El experimento imagina 50 despliegues de 12 ajustes (600 ajustes): depuración activa, clave de administración por defecto, listado de directorios, CORS con comodín, errores detallados, TLS antiguo, cookies sin `Secure` ni `HttpOnly`, aplicación de ejemplo, sin HSTS, puerto de administración abierto y versión expuesta. Con los **valores por defecto** hay 600 hallazgos; si cada ajuste se endurece **a mano** con probabilidad 0,7, quedan 185 (69,2 % menos pero nunca cero); con una **plantilla única** verificada, 0. El mecanismo de la mejora es que la plantilla convierte 600 decisiones en una; la causa de los 185 es que cada decisión manual puede olvidarse.

La segunda mitad es el tiempo: durante 180 días cada ajuste cambia a mano con probabilidad de 0,0005 por día (un parche urgente, una prueba que se quedó). Sin control quedan **48 ajustes inseguros** y se acumulan 4 624 ajustes-día de exposición; con un control semanal, 0 al final y **130** ajustes-día; con un control diario, 0 y 0. La **deriva** es la diferencia entre lo que la plantilla declara y lo que corre, y solo la detecta una comprobación repetida. El límite: la tasa de cambios y la probabilidad de 0,7 son supuestos del autor; el experimento no dice cuánto cuesta una comprobación diaria ni qué ajustes son más peligrosos.

![Barras con los ajustes inseguros de 600: 600 con los valores por defecto, 185 con endurecimiento manual, 0 con la plantilla verificada cada día y 48 con la plantilla sin control tras 180 días.](../../../content/part-38/figures/se-p38-c011-ajustes-inseguros-y-deriva.svg)

**Cómo leer la figura.** Cada barra cuenta los ajustes inseguros que quedan en una situación; la última muestra que la plantilla sin control no se mantiene: a los 180 días reaparecen 48 ajustes. **Dónde deja de valer:** la tasa de cambio manual (0,0005 por ajuste y día) y la probabilidad de endurecer a mano (0,7) son supuestos; con otra tasa el número de ajustes que reaparece cambia proporcionalmente.

### 5. Componentes vulnerables (A06): nombre, versión y alcanzabilidad

El inventario sintético tiene 80 componentes: 20 declarados por el proyecto y 60 transitivos (dependencias de dependencias), con 28 avisos. Si se compara solo el **nombre** del componente con los avisos, se marcan 28; si se compara la **versión** con el rango afectado de cada aviso, 19 (una reducción del 32 %: marcar por nombre infla la lista un 47 %). De las 19, solo 3 son directas y **16 son transitivas**. Si además se pregunta si el código vulnerable se **alcanza** desde la aplicación (probabilidad supuesta de 0,4), son 9. Actualizar solo lo declarado deja **5** transitivas (cada una mejora con probabilidad de 0,6 cuando se actualiza su padre) y actualizar todo con un archivo de bloqueo (que fija el árbol completo) deja 0.

La causa de la diferencia es que la dependencia transitiva queda fuera de la vista del equipo mientras no haya un inventario (un **SBOM**) que la liste. El límite: los avisos y las versiones son sintéticos y la alcanzabilidad se asigna al azar; en la práctica determinarla exige análisis del código, y una vulnerabilidad «no alcanzable» hoy puede serlo mañana tras un cambio.

![Barras con componentes de 80: 28 marcados por nombre, 19 por rango de versión, 9 con código alcanzable; 5 tras actualizar solo las directas y 0 tras actualizar todo con bloqueo.](../../../content/part-38/figures/se-p38-c011-componentes-vulnerables-en-un-inventario.svg)

**Cómo leer la figura.** De arriba abajo, cada barra refina la pregunta: primero por nombre, luego por versión, luego por alcanzabilidad; las dos últimas muestran el efecto de dos políticas de actualización. **Dónde deja de valer:** el inventario, los avisos y la probabilidad de alcanzabilidad son sintéticos; no se estima cuántos componentes vulnerables tendría un proyecto real ni cuánto tarda en actualizarse.

### 6. SSRF (A10): validar una dirección es validar a qué se conecta

Una función que descarga una URL que le da una persona puede ser usada para que el servidor, con su acceso a la red interna, pida recursos que la persona no puede alcanzar (un servicio interno, el servicio de metadatos del proveedor). El experimento define 23 casos (más uno aparte): nombres internos, la dirección de bucle local escrita en decimal, hexadecimal, octal y abreviada (la biblioteca de red las interpreta como `127.0.0.1`), IPv6, un nombre público que resuelve a una dirección privada, `usuario@host`, un sufijo y un prefijo que imitan al host permitido, una reasignación de DNS entre la comprobación y la conexión, una redirección y esquemas que no son web. Se prueban cinco validaciones: ninguna; una **lista negra de cadenas** (`localhost`, `127.0.0.1`…); una **lista blanca por sufijo**; **resolver y comprobar** que la IP sea pública; y una **lista blanca estricta** con esquema, puerto y host exactos, resolución, comprobación de la IP y conexión a la IP ya comprobada, sin seguir redirecciones sin repetir la comprobación.

Sin validación se aceptan 17 conexiones internas o con esquema no web; la lista negra deja pasar **11** (todas las formas numéricas y los nombres que no contienen sus cadenas); la lista por sufijo deja pasar 0 conexiones internas pero acepta una dirección fuera de la lista (el prefijo pegado `evil-allowed…`) y rechaza uno de los cuatro usos legítimos (un host público distinto); resolver y comprobar deja pasar **2** (la reasignación y la redirección) porque comprueba una vez y la conexión resuelve otra vez; la estricta, 0 y los 4 usos legítimos. El **caso 24**, usar un host permitido para algo que no se pensaba (descargar un archivo enorme), lo aceptan todas porque la política lo permite: es el residuo que no cierra ninguna validación de direcciones y exige límites de tamaño y de tiempo. El límite: el resolutor es simulado; la red real añade redirecciones, protocolos y formas de dirección que este modelo no cubre.

![Barras agrupadas con conexiones internas o no web y direcciones aceptadas fuera de la lista, de 23 casos, para cinco validaciones: 17 y 23 sin validar, 11 y 16 con lista negra, 0 y 1 con sufijo, 2 y 4 resolviendo y comprobando, 0 y 0 con lista estricta.](../../../content/part-38/figures/se-p38-c011-validaciones-de-una-url-saliente.svg)

**Cómo leer la figura.** Cada grupo es una validación y sus dos barras son las dos medidas: lo que llega a la red interna o a un esquema que no es web y lo que se acepta aunque su host no esté en la lista de permitidos. Una validación mejora cuando comprueba lo que se usa y no lo que se escribe. **Dónde deja de valer:** el DNS y la red son simulados; una evasión nueva (otra forma de dirección, otro protocolo) no está en los 23 casos, y 0 en el experimento no es 0 en producción.

### 7. Las otras cinco categorías: qué cubre el bloque y qué no mide esta clase

Las categorías A02 (fallos criptográficos), A04 (diseño inseguro), A07 (fallos de identificación y autenticación), A08 (integridad de software y datos) y A09 (fallos de registro y monitoreo) no se miden aquí; se tratan en otras clases y el experimento no pretende demostrarlas.

| Categoría | Dónde se trabaja | Por qué no hay un recuento aquí |
|---|---|---|
| A02 Fallos criptográficos | `SE-P38-C005` | Exige medir nonces y comparaciones, no casos de aplicación |
| A04 Diseño inseguro | `SE-P38-C001` | Es un defecto del modelo, no de una línea; se revisa con amenazas |
| A07 Identificación y autenticación | `SE-P38-C002` y `SE-P38-C012` | Sesiones y federación tienen su propia medición |
| A08 Integridad de software y datos | `SE-P38-C008` y `SE-P38-C009` | Afecta a la cadena de suministro y a las actualizaciones |
| A09 Registro y monitoreo | `SE-P38-C010` y `SE-P38-C014` | Se mide con registros de incidente, no con casos de abuso |

La lección práctica es declarar el alcance: una tabla que diga «A01, A03, A05, A06 y A10 medidas con casos; las demás por revisión» es más honesta que una columna de diez «cumple».

## Definiciones de trabajo

- **[caso de abuso](../../../glosario/entradas/c/caso-de-abuso.md):** entrada o secuencia de acciones que debería ser rechazada y que se escribe para comprobar un control.
- **[control de acceso roto](../../../glosario/entradas/c/control-de-acceso-roto.md):** fallo por el que una persona autenticada hace algo para lo que no tiene permiso, normalmente sobre un objeto, una propiedad o una función.
- **[consulta parametrizada](../../../glosario/entradas/c/consulta-parametrizada.md):** consulta cuya estructura se envía separada de los valores, de modo que un valor no puede cambiar la estructura.
- **[lista de permitidos](../../../glosario/entradas/l/lista-de-permitidos.md):** conjunto cerrado de valores aceptados; todo lo que no está en él se rechaza.
- **[deriva de configuración](../../../glosario/entradas/d/deriva-de-configuracion.md):** diferencia entre la configuración declarada y la que corre en un entorno.
- **[SSRF](../../../glosario/entradas/s/ssrf.md):** falsificación de solicitudes del lado del servidor; hacer que el servidor emita una petición a un destino que quien la pide no podría alcanzar.

Las definiciones son operativas para la plataforma de entregas. No convierten términos con una historia técnica más amplia en sinónimos y deben contrastarse con la documentación primaria enlazada al final.

## Ejemplo mínimo

El fragmento ejecuta una misma búsqueda de notas con dos construcciones y una cadena de abuso. Antes de ejecutarlo, predice cuántas notas devuelve cada una.

```python
import sqlite3

con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE notas (owner TEXT, cuerpo TEXT)")
con.executemany("INSERT INTO notas VALUES (?, ?)", [("ana", "nota de ana"), ("beto", "nota de beto")])

def concatenada(t):
    return con.execute("SELECT cuerpo FROM notas WHERE owner = 'ana' AND cuerpo LIKE '%" + t + "%'").fetchall()

def parametrizada(t):
    return con.execute("SELECT cuerpo FROM notas WHERE owner = ? AND cuerpo LIKE ?", ("ana", f"%{t}%")).fetchall()

abuso = "a' OR owner<>'ana' --"
print(concatenada("nota"), concatenada(abuso))
print(parametrizada("nota"), parametrizada(abuso))
```

Resultado: la búsqueda legítima devuelve la nota de Ana en ambas; con la cadena de abuso, la concatenada devuelve las notas de Ana y de Beto y la parametrizada, una lista vacía (la cadena se busca como texto y no coincide con nada). La sesión es de Ana y la segunda nota no es suya: es el defecto de la cabecera de la clase en cuatro líneas.

## Ejemplo profesional

La plataforma convierte su informe de auditoría en una tabla de casos: por cada categoría, la lista de casos de abuso, el recuento aceptado por la versión que corre y la fecha de la última ejecución. Los casos de control de acceso se generan a partir de la tabla de dueños (todos los pares persona-recurso ajenos), los de inyección recorren los puntos de la aplicación que construyen consultas, los de configuración son una comprobación diaria contra la plantilla, los de componentes salen de un SBOM contra los avisos y los de SSRF son una lista fija de direcciones que todo cambio en el módulo de descargas debe rechazar. La fila «cumple» solo se marca cuando el recuento de la versión que corre es cero y el residuo está escrito. Compara esta tabla con la casilla original en tres casos: un documento de otra persona, una columna de ordenación y una dirección en octal.

## Práctica guiada

1. Predice cuántos de los 128 casos acepta la versión vulnerable y ejecuta `python scripts/experiments_part38_amp.py owasp`.
2. Escribe tres casos de abuso de control de acceso que el experimento no incluye (por ejemplo, un documento borrado que sigue accesible por su enlace) y di qué comprobación los cerraría.
3. Añade a la consulta parametrizada una ordenación elegida por la persona y comprueba que acepta una subconsulta; corrígela con una lista de columnas permitidas.
4. Escribe la dirección de bucle local en tres formas distintas y comprueba cuáles detiene una lista negra de cadenas.
5. Cambia la tasa de cambios manuales de 0,0005 a 0,002 y predice cuántos ajustes reaparecen sin control.
6. Cuenta los componentes de un proyecto propio por nombre, por versión y por alcanzabilidad, y explica la diferencia.
7. Entrega `owasp-log.md` y pide a otra persona que añada un caso de abuso por categoría y que diga cuál acepta tu versión corregida.

## Ejercicios

1. **Casos:** para A01, lista los pares persona-recurso y las operaciones de una aplicación de tu elección y calcula cuántos casos de abuso generan.
2. **Parámetros:** distingue tres lugares donde una consulta no admite parámetros y la defensa de cada uno.
3. **Direcciones:** explica por qué comprobar la IP y conectarse al nombre es distinto de comprobar la IP y conectarse a la IP.
4. **Inventario:** decide qué prioridad dar a un componente transitivo vulnerable que el código no alcanza y justifica cuándo cambiarías esa decisión.

## Reto verificable

Entrega `owasp-log.md` con la tabla de categorías, los casos de abuso de cada una, el recuento aceptado por la versión vulnerable y la corregida (los de este experimento o los de tu propia aplicación sintética), el residuo y la categoría que declaras no medida. Se aprueba si otra persona obtiene las mismas cifras desde un checkout limpio y puede señalar un caso de abuso nuevo que tu versión corregida acepte. No se aprueba por entregar una tabla de «cumple»: cada casilla necesita un recuento.

## Caso conductor

La plataforma de entregas (`SE-P38-C001`) tiene identidad, autorización, validación, criptografía, secretos y cumplimiento. Ahora recibe la lista de diez categorías de un auditor externo. Aplica la tabla de casos a cuatro rutas reales de la plataforma: la lectura de una entrega, la exportación de notas, la búsqueda por título y la descarga de un archivo adjunto desde una URL. Cambia después una decisión, mover la exportación a una ruta nueva, y comprueba qué casos deben repetirse. Recupera `SE-P38-C015` (taller): ataca cuatro controles que parecen cumplir su función y es el siguiente paso natural.

## Preguntas frecuentes

### ¿La lista OWASP Top 10 es un estándar?

No: es una lista de concienciación sobre los riesgos más críticos, elaborada con datos de la comunidad y una encuesta, y se actualiza cada pocos años. Para verificar una aplicación existen estándares más detallados; la lista sirve para ordenar la conversación.

### ¿Por qué una consulta parametrizada acepta una entrada de abuso en la ordenación?

Porque el parámetro defiende un valor y la columna de ordenación es una parte de la estructura. El motor no puede enlazar un nombre de columna como valor, de modo que se pega como texto y hay que elegirla de una lista cerrada.

### ¿Es mejor una lista negra de direcciones o una lista blanca?

Una lista de permitidos es más estrecha por construcción: acepta solo lo que se enumeró. La lista negra intenta enumerar lo prohibido, y en el experimento deja pasar 11 de 23 casos porque una misma dirección tiene muchas formas de escribirse.

### ¿Si un componente vulnerable no se alcanza, puedo ignorarlo?

Puedes priorizarlo más bajo, no ignorarlo: la alcanzabilidad cambia con el código, y un aviso sin alcanzabilidad hoy puede alcanzarse mañana. Se registra la decisión y se revisa cuando cambia la dependencia o su uso.

## Fallo controlado y diagnóstico

Reproduce el fallo de la clase: **una validación de URL de lista negra deja pasar una dirección de bucle local**. Activa la validación `lista_negra_de_cadenas` y envía `http://0x7f.0.0.1/`. **Síntoma:** la función descarga el recurso interno y la lista negra, que contiene `127.0.0.1`, no la detuvo. **Hipótesis rivales:** (a) la cadena de la lista no coincide con la dirección escrita; (b) la biblioteca de red interpreta esa forma como el bucle local. **Prueba:** resuelve la dirección con la misma función que usa la biblioteca y compárala con la de la lista. **Causa:** la validación compara texto y la conexión interpreta números. **Corrección:** parsear el host, resolverlo, comprobar que la IP es pública y conectarse a esa IP. **Regresión:** añade al conjunto de casos las formas decimal, hexadecimal y octal, y exige que los 23 casos devuelvan «rechazado» para la validación estricta.

## Errores comunes y cómo corregirlos

| Síntoma | Causa probable | Corrección |
|---|---|---|
| El informe dice «cumple» y el abuso funciona | Se marca la categoría, no los casos | Una casilla por recuento de casos aceptados |
| El documento de otra persona se lee con solo cambiar el número | Se comprueba la sesión, no el dueño | Autorizar en el servidor por par persona-recurso |
| «Usamos consultas parametrizadas» y la ordenación se inyecta | El identificador no es un valor | Lista de columnas permitidas |
| La lista negra pasa la dirección en octal | Se compara texto, no la dirección resuelta | Lista de permitidos y comprobar la IP |
| La configuración endurecida reaparece insegura | No hay control de deriva | Plantilla verificada de forma periódica |
| El panel marca decenas de componentes sin importancia | Comparación solo por nombre | Comparar versión y, si se puede, alcanzabilidad |

## Entorno y archivos clave

```text
work/SE-P38-C011/
├── README.md
├── app/
│   ├── vulnerable.py
│   └── corregida.py
├── casos/
│   ├── acceso.json
│   ├── inyeccion.json
│   └── ssrf.json
└── evidence/owasp-log.md
```

El `README` declara plataforma, versión de Python, semillas (3805 a 3808) y comandos. El experimento es `scripts/experiments_part38_amp.py owasp` y usa `sqlite3`, `ipaddress`, `urllib.parse` y `random`; los recuentos fueron idénticos en CPython 3.12.9 (Windows 11) y 3.12.3 (Ubuntu bajo WSL2); no hay tiempos como resultado ni acceso a la red.

## Seguridad, ética y accesibilidad

- ejecuta los casos de abuso solo contra la aplicación y la base en memoria del experimento o contra sistemas tuyos con autorización escrita; nunca contra servicios de terceros;
- no copies cadenas de abuso a un sistema real para «probar»: usa un laboratorio propio con datos sintéticos;
- no incluyas credenciales reales en las configuraciones de ejemplo ni en el archivo de bloqueo;
- escribe los resultados de las pruebas con texto y números, no solo con colores, para que sean legibles con un lector de pantalla;
- al informar de un hallazgo real, sigue el proceso de divulgación de `SE-P38-C009` y no publiques datos de personas.

## Puente hacia el trabajo con agentes

Un agente al que se le pide «revisa si la aplicación cumple el OWASP Top 10» suele devolver una lista de diez categorías con un «posible riesgo» y recomendaciones genéricas. Pídele otra cosa: que escriba casos de abuso ejecutables por categoría, que los ejecute contra la versión actual y que informe del recuento aceptado y del residuo. Revisa especialmente si la corrección que propone cierra la causa (comprobar el dueño, elegir de una lista) o solo el síntoma (filtrar una cadena), y si sus «pruebas» comprueban el cuerpo y el código de la respuesta y no solo que no hubo excepción.

## Transferencia

Traslada el procedimiento a otro dominio persistente, por ejemplo un servicio de reservas ficticio con salas, reservas y administradores: cambia los recursos, las operaciones y la función que descarga una URL, y conserva el método de generar casos, contar aceptados en dos versiones y escribir el residuo. La transferencia está lograda cuando explicas qué parte del recuento dependía de los doce documentos y de los 23 casos elegidos y qué es un principio general de cada categoría.

## Evaluación y evidencia

| Criterio | Evidencia para aprobar |
|---|---|
| comprensión | explicación de la diferencia entre nombrar una categoría y controlar sus casos |
| corrección | recuentos reproducibles de cinco categorías en dos versiones |
| diseño | corrección que cierra la causa (dueño, lista cerrada, plantilla, IP comprobada) |
| diagnóstico | reproducción de una evasión de la lista negra con hipótesis, prueba y regresión |
| incertidumbre | declaración de lo que no se midió: otras categorías, otros motores y la red real |
| reproducibilidad | versiones, semillas, comandos, salida y límites declarados |

## Fuentes

- [OWASP Top 10:2021](https://owasp.org/Top10/) — lista de diez categorías de riesgo de aplicaciones web y su metodología; autoridad: OWASP.
- [A01:2021 Broken Access Control](https://owasp.org/Top10/A01_2021-Broken_Access_Control/) — control de acceso roto: descripción, ejemplos y prevención; autoridad: OWASP.
- [A03:2021 Injection](https://owasp.org/Top10/A03_2021-Injection/) — inyección y consultas parametrizadas; autoridad: OWASP.
- [A05:2021 Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/) — configuración insegura; autoridad: OWASP.
- [A06:2021 Vulnerable and Outdated Components](https://owasp.org/Top10/A06_2021-Vulnerable_and_Outdated_Components/) — componentes vulnerables o desactualizados; autoridad: OWASP.
- [A10:2021 Server-Side Request Forgery (SSRF)](https://owasp.org/Top10/A10_2021-Server-Side_Request_Forgery_%28SSRF%29/) — falsificación de solicitudes del lado del servidor; autoridad: OWASP.
- [OWASP API Security Top 10 (2023)](https://owasp.org/API-Security/editions/2023/en/0x11-t10/) — riesgos de API: objeto, propiedad, función y SSRF; autoridad: OWASP.
- [SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) — consultas parametrizadas y validación de identificadores; autoridad: OWASP (hoja de referencia, no norma).
- [Server-Side Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) — listas de permitidos y validación de la dirección resuelta; autoridad: OWASP (hoja de referencia, no norma).

Cada fuente respalda el mecanismo indicado; ninguna demuestra que las cifras sintéticas de esta clase describan un sistema real. Los enlaces se comprobaron con una solicitud HTTP el 2026-12-23 y respondieron con éxito (la dirección de la hoja de SSRF se corrigió tras una primera dirección que respondió 404).

## Límites y siguiente paso

Se ejecutaron cuatro experimentos con datos sintéticos en Windows y Ubuntu (WSL2) con salidas idénticas. No se probó ninguna aplicación ni servicio reales, los casos de abuso los escribió el autor y cinco de las diez categorías no se miden. La clase siguiente, `SE-P38-C012`, aplica el mismo método a la identidad federada, donde el abuso es una aserción manipulada; `SE-P20-C011` trata los flujos de OAuth y OpenID Connect que esa clase presupone, y `SE-P38-C015` pone a prueba cuatro controles que parecen funcionar.

## Glosario

- **[asignación masiva](../../../glosario/entradas/a/asignacion-masiva.md):** defecto por el que el servidor copia a un objeto todos los campos que recibe, incluidos los que no debían poder cambiarse.
- **[SBOM](../../../glosario/entradas/s/sbom.md):** inventario de los componentes que forman un programa, incluidas las dependencias transitivas.
- **[dependencia transitiva](../../../glosario/entradas/d/dependencia-transitiva.md):** componente que llega al proyecto porque lo necesita otro componente y no porque se declarara.
- **[alcanzabilidad](../../../glosario/entradas/a/alcanzabilidad.md):** propiedad de una vulnerabilidad cuyo código vulnerable puede ejecutarse desde la aplicación.
- **[reasignación de DNS](../../../glosario/entradas/r/reasignacion-de-dns.md):** técnica por la que un nombre devuelve una dirección pública al comprobarlo y una privada al conectarse.
- **[archivo de bloqueo](../../../glosario/entradas/a/archivo-de-bloqueo.md):** archivo que fija las versiones exactas de todas las dependencias, directas y transitivas.

Conceptos de esta clase en el [glosario del programa](../../../glosario/README.md): [Alcanzabilidad](../../../glosario/entradas/a/alcanzabilidad.md) · [Archivo de bloqueo](../../../glosario/entradas/a/archivo-de-bloqueo.md) · [Asignación masiva](../../../glosario/entradas/a/asignacion-masiva.md) · [Caso de abuso](../../../glosario/entradas/c/caso-de-abuso.md) · [Consulta parametrizada](../../../glosario/entradas/c/consulta-parametrizada.md) · [Control de acceso roto](../../../glosario/entradas/c/control-de-acceso-roto.md) · [Dependencia transitiva](../../../glosario/entradas/d/dependencia-transitiva.md) · [Deriva de configuración](../../../glosario/entradas/d/deriva-de-configuracion.md) · [Inyección](../../../glosario/entradas/i/inyeccion.md) · [Lista de permitidos](../../../glosario/entradas/l/lista-de-permitidos.md) · [Reasignación de DNS](../../../glosario/entradas/r/reasignacion-de-dns.md) · [SBOM](../../../glosario/entradas/s/sbom.md) · [SSRF](../../../glosario/entradas/s/ssrf.md).

---

[← SE-P38-C010 — Cumplimiento, evidencia y límites legales](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c010-cumplimiento-evidencia-y-limites-legales/README.md) · [↑ Parte 38](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/README.md) · [📚 Índice completo](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/README.md) · [🌐 Portal](https://vladimiracunadev-create.github.io/modern-software-engineering-program/classes/SE-P38-C011.html) · [SE-P38-C012 — Identidad federada: SAML y OIDC →](https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/classes/part-38-seguridad-privacidad-y-cumplimiento/se-p38-c012-identidad-federada-saml-y-oidc/README.md)
