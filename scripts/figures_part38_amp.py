"""Figuras de las clases añadidas al bloque 38 (SE-P38-C011 a SE-P38-C014).

Las cifras salen de ``scripts/experiments_part38_amp.py`` (laboratorio sintético con semillas fijas, sin ningún sistema real). Los recuentos son
idénticos en Windows (CPython 3.12.9) y en Ubuntu bajo WSL2 (CPython 3.12.3).
"""
from __future__ import annotations

from figure_kit import grouped_bars, line_chart, Fig
from figures_part07_a import bars

import experiments_part38_amp as ex

MODELO = "Laboratorio sintético con semilla fija (scripts/experiments_part38_amp.py); idéntico en Windows y Ubuntu (WSL2); no es una medición de sistemas reales."


# ---------------------------------------------------------------- SE-P38-C011 · OWASP Top 10 a fondo
def owasp_acceso() -> Fig:
    return grouped_bars(
        "Casos de abuso de control de acceso que acepta cada versión de la aplicación, de 128",
        "Barras agrupadas con los casos de abuso aceptados de 128: la versión vulnerable acepta 36 lecturas de documentos ajenos, 36 ediciones, 36 borrados, 12 accesos a rutas de administración y 8 asignaciones masivas de campos; la versión corregida acepta 0 de cada tipo y las 43 operaciones legítimas siguen funcionando.",
        ["Leer documento ajeno", "Editar documento ajeno", "Borrar documento ajeno", "Ruta de administración", "Asignación masiva de campos"],
        [("Versión vulnerable (solo comprueba que hay sesión)", [36, 36, 36, 12, 8], "coral"), ("Versión corregida (dueño o administrador, campos permitidos)", [0, 0, 0, 0, 0], "teal")],
        unit="Casos aceptados", decimals=0, plot_h=260, width=960,
        note="La versión vulnerable acepta los 128 casos y la corregida ninguno, sin perder una sola de las 43 operaciones legítimas. El fallo no estaba en la autenticación (todas las personas habían iniciado sesión) sino en que nadie preguntaba si ese documento era suyo. Dónde deja de valer: son cuatro usuarios, doce documentos y cinco clases de abuso escritas por el autor; una aplicación real tiene reglas de negocio que este modelo no tiene.",
        note_kind="gold", foot=MODELO)


def owasp_inyeccion() -> Fig:
    return grouped_bars(
        "Entradas de abuso que logran devolver datos ajenos o ejecutar una expresión, según cómo se construye la consulta",
        "Barras agrupadas con las entradas aceptadas: de 12 cadenas de abuso en un valor de búsqueda, la consulta concatenada acepta 7 y la parametrizada 0; de 4 entradas de abuso en la cláusula de ordenación, que no se puede parametrizar, la consulta con valores parametrizados acepta 4 y la lista de columnas permitidas 0.",
        ["Valor de búsqueda (12 cadenas)", "Columna de ordenación (4 entradas)"],
        [("Concatenada / parametrizada solo en valores", [7, 4], "coral"), ("Parametrizada / lista de columnas permitidas", [0, 0], "teal")],
        unit="Entradas de abuso aceptadas", decimals=0, plot_h=260, width=960,
        note="Parametrizar separa los datos del código, pero solo donde la sintaxis admite un parámetro: el nombre de una columna no lo admite, y ahí la consulta ‘parametrizada’ acepta las 4 entradas. La corrección es otra: aceptar solo un conjunto fijo de nombres. Dónde deja de valer: son 16 cadenas de manual contra SQLite en memoria; no miden si otro motor o un marco de trabajo escapa distinto.",
        note_kind="teal", foot=MODELO)


def owasp_ssrf() -> Fig:
    return grouped_bars(
        "Direcciones de abuso aceptadas por cinco validaciones de una función que descarga una URL, de 23 casos",
        "Barras agrupadas por validación, con dos medidas de 23 casos de abuso: conexiones a la red interna o con un esquema que no es web, y direcciones aceptadas fuera de la lista permitida. Sin validar 17 y 23; lista negra de cadenas 11 y 16; lista blanca por sufijo 0 y 1; resolver y comprobar la IP 2 y 4; lista blanca estricta con IP fijada 0 y 0.",
        ["Sin validación", "Lista negra de cadenas", "Lista blanca por sufijo", "Resolver y comprobar la IP", "Lista blanca estricta, IP fijada"],
        [("Conexiones internas o con esquema no web", [17, 11, 0, 2, 0], "coral"), ("Aceptadas fuera de la lista permitida", [23, 16, 1, 4, 0], "gold")],
        unit="Casos de 23", decimals=0, plot_h=260, width=1000,
        note="La lista negra deja pasar 11 conexiones internas porque el atacante escribe la misma dirección de otras formas (decimal, hexadecimal, octal, nombre que resuelve a metadatos). La que resuelve y comprueba deja pasar 2: la reasignación de DNS entre la comprobación y la conexión, y la redirección. Dónde deja de valer: el resolutor y la red son simulados; los 4 de los 4 usos legítimos pasan salvo en la lista por sufijo (3 de 4), y un 24.º caso, el de un host permitido usado para otra cosa, lo aceptan todas porque la política lo permite.",
        note_kind="gold", foot=MODELO)


def owasp_configuracion() -> Fig:
    items = [
        ("Valores por defecto (50 despliegues × 12 ajustes)", 600, "coral", "600"),
        ("Endurecido a mano (cada ajuste con probabilidad 0,7)", 185, "gold", "185 · −69,2 %"),
        ("Plantilla única + control de deriva diario", 0, "teal", "0"),
        ("Plantilla única sin control, tras 180 días", 48, "gold", "48"),
    ]
    return bars("Ajustes inseguros que quedan en 50 despliegues de 12 ajustes (600 ajustes)",
                "Barras con los ajustes inseguros de 600: 600 con los valores por defecto, 185 si cada ajuste se endurece a mano con probabilidad 0,7, 0 con una plantilla única verificada cada día, y 48 con la plantilla pero sin control tras 180 días de cambios manuales con probabilidad 0,0005 por ajuste y día. Con control semanal quedan 0 al final y 130 ajustes-día de exposición, frente a 4 624 sin control.",
                items, 0.7, "El endurecimiento manual deja 185 hallazgos porque depende de que alguien se acuerde 600 veces; la plantilla lo vuelve una decisión única, pero sin control de deriva reaparecen 48 ajustes inseguros en medio año y 4 624 ajustes-día de exposición (130 con control semanal). Dónde deja de valer: la tasa de cambios manuales (0,0005 por ajuste y día) y la probabilidad de 0,7 son supuestos del autor.",
                label_w=470, width=1060, note_kind="gold", foot=MODELO)


def owasp_componentes() -> Fig:
    items = [
        ("Componentes marcados solo por el nombre del aviso", 28, "coral", "28 de 80"),
        ("Componentes cuya versión está afectada (rango)", 19, "gold", "19 de 80"),
        ("… y además el código vulnerable se alcanza", 9, "teal", "9 de 80"),
        ("Tras actualizar solo las dependencias directas", 5, "gold", "5 de 80"),
        ("Tras actualizar todo con archivo de bloqueo", 0, "teal", "0 de 80"),
    ]
    return bars("Componentes vulnerables en un inventario sintético de 20 dependencias directas y 60 transitivas",
                "Barras con componentes de 80: 28 marcados por coincidir el nombre con un aviso, 19 cuya versión cae en el rango afectado (3 directos y 16 transitivos), 9 que además se alcanzan desde el código; tras actualizar solo las directas quedan 5 y tras actualizar todo con archivo de bloqueo 0.",
                items, 11, "Comparar solo el nombre infla la lista en un 47 % (28 frente a 19) y comparar la versión la acota; 16 de las 19 son transitivas, de modo que actualizar solo lo que declaras no basta (quedan 5). Dónde deja de valer: los avisos, las versiones y la probabilidad de alcanzar el código (0,4) son sintéticos; un inventario real tiene miles de componentes y avisos con rangos más complejos.",
                label_w=470, width=1060, note_kind="teal", foot=MODELO)


# ---------------------------------------------------------------- SE-P38-C012 · identidad federada
def fed_aceptados() -> Fig:
    return grouped_bars(
        "Aserciones y tokens manipulados que acepta cada configuración del verificador",
        "Barras agrupadas: de 11 aserciones SAML manipuladas, la configuración ingenua acepta 9, la media 5 y la estricta 0; de 16 abusos de OpenID Connect (11 tokens, un código de autorización reutilizado y 4 URI de retorno), la configuración ingenua acepta 15, la media 9 y la estricta 0.",
        ["SAML (11 casos)", "OpenID Connect (16 casos)"],
        [("Ingenua (firma y poco más)", [9, 15], "coral"), ("Media (+ audiencia, emisor y caducidad)", [5, 9], "gold"), ("Estricta (todas las comprobaciones)", [0, 0], "teal")],
        unit="Casos aceptados", decimals=0, plot_h=260, width=960,
        note="Cada comprobación que falta es una puerta distinta: la configuración media bloquea la audiencia y la caducidad pero acepta el destinatario ajeno, la reproducción, la envoltura de firma, el algoritmo confundido y el nonce de otra sesión. Las tres aceptan el inicio de sesión legítimo. Dónde deja de valer: la firma es un HMAC modelado, no XML ni RSA; los casos son los once y dieciséis que escribió el autor, no un catálogo exhaustivo.",
        note_kind="gold", foot=MODELO)


def fed_detalle() -> Fig:
    cuenta: dict[str, int] = {}
    for nombre in list(ex.exp_saml()["niveles"].values()) + list(ex.exp_oidc()["niveles"].values()):
        for abuso in nombre["detalle"]:
            cuenta[abuso] = cuenta.get(abuso, 0) + 1
    filas = sorted(cuenta.items(), key=lambda kv: (kv[1], kv[0]))
    items = [(n[0].upper() + n[1:], c, "coral" if c == 1 else "gold", f"{c} de 3") for n, c in filas]
    return bars("Configuraciones del verificador (de 3) que aceptan cada uno de los 20 abusos que alguna acepta",
                "Barras con el número de configuraciones, de tres, que aceptan cada abuso: nueve los acepta solo la ingenua (por ejemplo, sin firma, audiencia ajena, caducada, alg=none, emisor de otro inquilino o clave indicada por el propio token) y once los aceptan la ingenua y la media (destinatario distinto, emisor distinto, sin solicitud previa, reproducción, envoltura de firma, confusión de algoritmo, nonce ajeno, kid desconocido, azp ajeno, callback sin state y código reutilizado); ninguno lo acepta la estricta.",
                items, 200, "Los nueve abusos que solo acepta la configuración ingenua son fallos del contenido (falta la firma, la audiencia, la vigencia); los once que también acepta la media exigen mirar el contexto: a quién se dirige, si ya se usó, qué sesión lo pidió, qué algoritmo y qué clave corresponden. Dónde deja de valer: se cuentan las configuraciones que el autor definió y 20 abusos (más 4 URI de retorno que no entran en esta cuenta); un producto real tiene combinaciones intermedias.",
                label_w=470, width=1060, note_kind="gold", foot=MODELO)


def fed_holgura() -> Fig:
    d = ex.exp_holgura()
    tol = [0, 30, 120, 300]

    def serie(sigma, vida):
        return [(t, d[f"sigma{sigma}_vida{vida}_tol{t}"]["rechazadas_por_10000"] / 100) for t in tol]

    return line_chart(
        "Inicios de sesión legítimos rechazados según la tolerancia de reloj, con relojes bien y mal sincronizados",
        "Líneas con el porcentaje de inicios de sesión legítimos rechazados frente a la tolerancia de reloj de 0 a 300 segundos: con relojes sincronizados (desviación de 1 s) se rechaza el 1,4 por ciento sin tolerancia y 0 desde 30 s; con relojes desajustados (45 s) se rechaza el 56,4 por ciento con vida de 60 s y tolerancia 0 y el 0,3 por ciento con 120 s; con vida de 300 s, el 44,4 y el 0,3 por ciento.",
        [("Reloj sincronizado, vida 60 s", serie(1, 60), "teal"), ("Reloj desajustado (45 s), vida 60 s", serie(45, 60), "coral"), ("Reloj desajustado (45 s), vida 300 s", serie(45, 300), "gold")],
        x_label="Tolerancia de reloj (s)", y_label="Inicios legítimos rechazados (%)", x_ticks=[(0, "0"), (30, "30"), (120, "120"), (300, "300")],
        y_ticks=[0, 20, 40, 60], point_labels="all", plot_h=300, decimals=1,
        note="Con relojes desajustados una tolerancia de 120 s deja el rechazo en 0,3 %, pero alarga la ventana en que una aserción robada sirve a 300 s (vida de 60 s) o 540 s (vida de 300 s). Una tolerancia grande tapa un reloj mal sincronizado en lugar de corregirlo. Dónde deja de valer: desviación normal y demora log-normal con parámetros supuestos; la tolerancia por defecto de cada producto es distinta.",
        note_kind="gold", foot=MODELO)


# ---------------------------------------------------------------- SE-P38-C013 · seguridad en la nube
def nube_hallazgos() -> Fig:
    p = ex.exp_permisos()
    ini = p["hallazgos_iniciales"]
    cats = ["Administrador total", "Comodín de servicio", "Recurso comodín", "Ruta de escalada", "Permisos sin uso", "Clave de larga vida"]
    claves = ["administrador_total", "comodin_de_servicio", "recurso_comodin", "ruta_de_escalada", "permisos_sin_uso", "clave_de_larga_vida"]
    rec = p["recortado"]["lectura_del_servicio"]["hallazgos"]
    return grouped_bars(
        "Hallazgos del analizador en 40 roles sintéticos, antes y después de recortar los permisos al uso observado",
        "Barras agrupadas con los hallazgos por categoría en 40 roles: antes de recortar hay 6 administradores totales, 11 comodines de servicio, 18 recursos comodín, 8 rutas de escalada, 15 roles con más de la mitad de permisos sin uso y 7 claves de larga vida, 65 en total; tras recortar al uso de 90 días más lectura del servicio quedan 0, 0, 0, 0, 4 y 7, 11 en total.",
        cats, [("Antes (políticas escritas a mano)", [ini[c] for c in claves], "coral"), ("Después (uso de 90 días + lectura del servicio)", [rec[c] for c in claves], "teal")],
        unit="Hallazgos (de 40 roles)", decimals=0, plot_h=270, width=1000,
        note="Recortar elimina los 6 administradores, los 11 comodines de servicio, los 18 recursos comodín y las 8 rutas de escalada, pero no toca las 7 claves de larga vida: ese hallazgo se corrige rotando credenciales, no editando políticas. De 65 hallazgos quedan 11. Dónde deja de valer: las políticas son inventadas y las reglas del analizador las eligió el autor; un proveedor real tiene cientos de acciones y condiciones que aquí no existen.",
        note_kind="gold", foot=MODELO)


def nube_recorte() -> Fig:
    p = ex.exp_permisos()["recortado"]
    return grouped_bars(
        "Costo de recortar permisos: acciones concedidas y roles con una petición legítima denegada",
        "Barras agrupadas con tres márgenes de recorte en 40 roles: solo lo usado concede de media 4,8 acciones y deniega una petición legítima nueva a 8 roles; el uso más la lectura del servicio concede 6,1 y deniega a 6 roles; el servicio completo concede 9,2 y deniega a 1, pero deja 29 roles con acciones peligrosas frente a 22. Las políticas iniciales concedían 14,3 acciones de media.",
        ["Solo lo usado", "Uso + lectura del servicio", "Servicio completo", "Políticas iniciales (referencia)"],
        [("Acciones concedidas (media por rol)", [p["ninguno"]["acciones_concedidas_media"], p["lectura_del_servicio"]["acciones_concedidas_media"], p["servicio_completo"]["acciones_concedidas_media"], 14.3], "navy"),
         ("Roles con una petición legítima denegada (de 40)", [8, 6, 1, 0], "coral"), ("Roles con alguna acción peligrosa (de 40)", [22, 22, 29, 31], "gold")],
        unit="Acciones o roles", decimals=1, plot_h=270, width=1000,
        note="No hay un margen sin costo: ajustar al uso observado rompe al 20 % de los roles en la ventana siguiente (8 de 40, los que necesitaban una acción rara), y ampliar al servicio completo casi lo evita al precio de conceder 9,2 acciones y mantener 29 roles con acciones peligrosas. Dónde deja de valer: el 35 % de roles con una acción rara y la ventana de 90 días son supuestos; 22 roles usan de verdad una acción peligrosa, y recortar no las quita.",
        note_kind="gold", foot=MODELO)


def nube_almacenamiento() -> Fig:
    a = ex.exp_almacenamiento()
    claves = ["bloqueo_ninguno", "bloqueo_solo_acl", "bloqueo_todo"]
    return grouped_bars(
        "Cubos de almacenamiento expuestos y sitios legítimos rotos según el bloqueo de acceso público de la cuenta",
        "Barras agrupadas en 50 cubos, 6 de ellos sitios públicos a propósito: sin bloqueo hay 24 cubos expuestos y 5 con datos sensibles (6 665 objetos); bloqueando solo las ACL, 16 expuestos y 2 sensibles (3 299 objetos); bloqueando todo el acceso público, 0 expuestos y 0 sensibles, pero 6 sitios legítimos dejan de funcionar.",
        ["Sin bloqueo", "Bloqueo de ACL públicas", "Bloqueo de ACL y políticas públicas"],
        [("Cubos expuestos", [a[k]["cubos_expuestos"] for k in claves], "coral"), ("Cubos expuestos con datos sensibles", [a[k]["cubos_sensibles_expuestos"] for k in claves], "gold"),
         ("Sitios públicos legítimos rotos", [a[k]["sitios_legitimos_rotos"] for k in claves], "navy")],
        unit="Cubos (de 50)", decimals=0, plot_h=260, width=960,
        note="El bloqueo de cuenta es un control preventivo que cierra los 24 cubos expuestos, pero rompe los 6 sitios que debían ser públicos: se resuelve sirviéndolos mediante una red de distribución con acceso de origen restringido, no relajando el bloqueo. Dónde deja de valer: probabilidades de exposición inventadas (0,18 y 0,2); el bloqueo de un proveedor real tiene más modos y excepciones.",
        note_kind="teal", foot=MODELO)


# ---------------------------------------------------------------- SE-P38-C014 · respuesta a incidentes y forense
def inc_orden() -> Fig:
    d = ex.exp_linea_de_tiempo()
    items = [
        ("Ordenar por la hora cruda de cada registro", d["pares_invertidos_media_ordenando_por_hora_cruda"], "coral", "3,43 pares de 55"),
        ("Ordenar tras corregir el desfase de cada reloj", d["pares_invertidos_media_con_desfase_corregido"], "teal", "0 pares de 55"),
    ]
    return bars("Pares de eventos mal ordenados en una cadena de 11 pasos de un incidente, con seis relojes desfasados (media de 200)",
                "Barras con los pares de eventos, de 55 posibles, que quedan en orden equivocado: 3,43 de media al ordenar por la hora cruda, con un desfase de reloj de entre −140 y +112 segundos por fuente, y 0 tras corregir el desfase estimado con una fuente de referencia; las 200 cadenas tenían algún par invertido sin corregir y ninguna tras corregir.",
                items, 55, "Con desfases de hasta dos minutos, pasos separados por 8 a 150 segundos se invierten: las 200 cadenas salieron con al menos un par mal ordenado hasta corregir el desfase. Dónde deja de valer: los desfases y la estimación con error de 1 s son supuestos; un reloj que se desplaza durante el incidente no se corrige con una constante.",
                label_w=420, width=1000, note_kind="gold", foot=MODELO)


def inc_correlacion() -> Fig:
    d = ex.exp_linea_de_tiempo()
    return grouped_bars(
        "Reconstruir el incidente por ventana de tiempo o por identificador, sobre 1 200 eventos de fondo y 11 del atacante",
        "Barras agrupadas con la precisión y la cobertura (recall) medias de 100 repeticiones: la ventana de tiempo recupera todos los eventos del atacante (cobertura 100 por ciento) pero con una precisión de 1,7 por ciento; el pivote por la cuenta comprometida tiene precisión de 100 por ciento y cobertura de 81,8, porque dos de once eventos no llevan ese identificador.",
        ["Ventana de tiempo", "Pivote por identificador"],
        [("Precisión (%)", [d["ventana_precision_media"] * 100, d["pivote_precision_media"] * 100], "teal"), ("Cobertura (%)", [d["ventana_recall_medio"] * 100, d["pivote_recall_medio"] * 100], "coral")],
        unit="Porcentaje", decimals=1, plot_h=260, width=960,
        note="La ventana lo encuentra todo y arrastra 58 eventos ajenos por cada uno del atacante; el identificador solo trae lo que lo menciona y pierde los eventos de la herramienta local que no lo registra. Se usan ambos: uno para encontrar y otro para acotar. Dónde deja de valer: la densidad de eventos de fondo (1 200 en 30 minutos) y el 18 % de eventos sin identificador son supuestos del autor.",
        note_kind="gold", foot=MODELO)


def inc_deteccion() -> Fig:
    d = ex.exp_deteccion()
    return grouped_bars(
        "Megabytes exfiltrados (mediana de 300 intrusiones) según las reglas de detección y la latencia de contención",
        "Barras agrupadas: con solo la regla de fuerza bruta se detectan 137 de 300 intrusiones y la mediana exfiltrada es de 5 717 MB si se contiene en 5 minutos, 7 175 en 60 y 21 026 en 480; con ubicación nueva se detectan 237 y 0, 0 y 20 000; con las cuatro reglas se detectan 297 y 0, 0 y 18 000.",
        ["Solo R1 (137 detectadas)", "R1 + R2 (237)", "R1 a R4 (297)"],
        [("Contención a los 5 min", [d[k]["mb_exfiltrados_mediana_contencion_5min"] for k in ("solo_R1", "R1_R2", "R1_a_R4")], "teal"),
         ("Contención a los 60 min", [d[k]["mb_exfiltrados_mediana_contencion_60min"] for k in ("solo_R1", "R1_R2", "R1_a_R4")], "gold"),
         ("Contención a los 480 min", [d[k]["mb_exfiltrados_mediana_contencion_480min"] for k in ("solo_R1", "R1_R2", "R1_a_R4")], "coral")],
        unit="MB exfiltrados (mediana)", decimals=0, plot_h=270, width=1000,
        note="Más reglas detectan más intrusiones (137, 237, 297 de 300), pero la mediana de la detección sube de 16,4 a 27,4 minutos porque las nuevas son las que las reglas anteriores no veían; y con 480 minutos de contención la mediana vuelve a 18 000 MB aunque se detecte. La contención rápida pesa tanto como la detección. Dónde deja de valer: las intrusiones, los umbrales y las tasas de descarga son sintéticos; los minutos son simulados, no medidos.",
        note_kind="gold", foot=MODELO)


def inc_custodia() -> Fig:
    d = ex.exp_custodia()
    esc = d["escenarios"]
    nombres = [("contenido_alterado", "Contenido alterado"), ("registros_reordenados", "Registros reordenados"), ("marca_de_tiempo_editada", "Marca de tiempo editada"),
               ("contenido_y_registro_reescritos", "Archivo y manifiesto reescritos")]
    return grouped_bars(
        "Manipulaciones de la evidencia detectadas por tres formas de registrar la custodia, de 95 casos",
        "Barras agrupadas con las detecciones en cuatro escenarios de 12, 11, 12 y 12 casos: la lista de hashes detecta 12, 0, 0 y 0; la cadena de hashes sin ancla 12, 11, 11 y 0; la cadena con la cabeza firmada con una clave aparte 12, 11, 12 y 12. En los 95 casos de ocho escenarios detectan 60, 82 y 95.",
        [n for _, n in nombres],
        [("Lista de hashes", [esc[k]["plano"] for k, _ in nombres], "coral"), ("Cadena de hashes sin ancla", [esc[k]["cadena_sin_ancla"] for k, _ in nombres], "gold"),
         ("Cadena anclada con clave aparte", [esc[k]["cadena_anclada"] for k, _ in nombres], "teal")],
        unit="Casos detectados", decimals=0, plot_h=270, width=1000,
        note="El hash de cada archivo detecta que el contenido cambió (12 de 12) pero no el orden ni las marcas de tiempo; encadenar los registros detecta el reordenamiento, y solo la cabeza anclada fuera del alcance de quien puede escribir detecta la reescritura coherente del archivo y su registro (12 de 12 frente a 0). Dónde deja de valer: el anclaje exige una clave o un sello de tiempo que quien manipula no controle; si esa clave se compromete, la cadena deja de valer.",
        note_kind="teal", foot=MODELO)


def inc_volatilidad() -> Fig:
    d = ex.exp_volatilidad()
    retrasos = [0, 15, 60, 240]
    return grouped_bars(
        "Fuentes de evidencia capturadas antes de perderse, de 12, según el orden de recolección y el retraso en empezar",
        "Barras agrupadas con las fuentes capturadas de 12 según el retraso en empezar (0, 15, 60 y 240 minutos): por orden de volatilidad 12, 9, 7 y 4; lo más grande primero 6, 6, 5 y 4; orden aleatorio, en media, 8,2, 7,25, 5,8 y 4.",
        ["Sin retraso", "15 min", "60 min", "240 min"],
        [("Por orden de volatilidad", [d[f"retraso_{r}min"]["por_orden_de_volatilidad"] for r in retrasos], "teal"), ("Lo más grande primero (imagen de disco)", [d[f"retraso_{r}min"]["lo_mas_grande_primero"] for r in retrasos], "coral"),
         ("Orden aleatorio (media de 2 000)", [d[f"retraso_{r}min"]["orden_aleatorio_media"] for r in retrasos], "gold")],
        unit="Fuentes capturadas (de 12)", decimals=1, plot_h=270, width=960,
        note="Empezar por lo que se pierde primero conserva las 12 fuentes sin retraso y 9 con 15 minutos; empezar por la imagen del disco, que tarda 45, pierde seis. Con 240 minutos de retraso ya da casi igual el orden: lo volátil se perdió. Dónde deja de valer: las vidas útiles y los tiempos de recolección de las 12 fuentes son supuestos del autor, no medidas de un sistema.",
        note_kind="gold", foot=MODELO)


FIGURES = {
    "se-p38-c011-abuso-de-control-de-acceso.svg": owasp_acceso,
    "se-p38-c011-inyeccion-segun-la-construccion-de-la-consulta.svg": owasp_inyeccion,
    "se-p38-c011-validaciones-de-una-url-saliente.svg": owasp_ssrf,
    "se-p38-c011-ajustes-inseguros-y-deriva.svg": owasp_configuracion,
    "se-p38-c011-componentes-vulnerables-en-un-inventario.svg": owasp_componentes,
    "se-p38-c012-abusos-aceptados-por-configuracion.svg": fed_aceptados,
    "se-p38-c012-configuraciones-que-aceptan-cada-abuso.svg": fed_detalle,
    "se-p38-c012-tolerancia-de-reloj-y-rechazos.svg": fed_holgura,
    "se-p38-c013-hallazgos-antes-y-despues-de-recortar.svg": nube_hallazgos,
    "se-p38-c013-costo-de-recortar-permisos.svg": nube_recorte,
    "se-p38-c013-almacenamiento-expuesto-y-bloqueo.svg": nube_almacenamiento,
    "se-p38-c014-eventos-mal-ordenados-por-desfase-de-reloj.svg": inc_orden,
    "se-p38-c014-ventana-o-identificador-en-la-linea-de-tiempo.svg": inc_correlacion,
    "se-p38-c014-exfiltracion-segun-deteccion-y-contencion.svg": inc_deteccion,
    "se-p38-c014-manipulaciones-detectadas-en-la-custodia.svg": inc_custodia,
    "se-p38-c014-fuentes-capturadas-segun-el-orden.svg": inc_volatilidad,
}
