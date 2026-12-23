"""Figuras de las clases añadidas al bloque 20 (SE-P20-C013 a SE-P20-C017).

Las cifras salen de ``scripts/experiments_part20_ext.py`` (datos sintéticos, semillas fijas). Los recuentos lógicos son idénticos
en cualquier equipo; los tiempos y los pasos de SQLite dependen del equipo y de su versión (3.45.3 al medirlos).
"""
from __future__ import annotations

from figure_kit import Fig, grouped_bars, line_chart
from figures_part07_a import bars

SINT = "Datos sintéticos con semilla fija (scripts/experiments_part20_ext.py); recuentos lógicos reproducibles."
MEDIDO = "Datos sintéticos con semilla fija (scripts/experiments_part20_ext.py); pasos idénticos con SQLite 3.45.3 (Windows) y 3.45.1 (Ubuntu); tiempos de un equipo."


# ---------------------------------------------------------------- SE-P20-C013 · OAuth 2 y OpenID Connect
def oauth_ataques() -> Fig:
    items = [
        ("Solo el flujo de código", 8, "coral", "8 de 8"),
        ("+ redirect exacto y código de un solo uso", 6, "coral", "6 de 8"),
        ("+ parámetro state", 5, "gold", "5 de 8"),
        ("+ PKCE con S256", 4, "gold", "4 de 8"),
        ("+ scope, id_token y audiencia en la API", 0, "teal", "0 de 8"),
    ]
    return bars("Ataques aceptados por un servidor de laboratorio según los controles activados",
                "Barras con los ataques que logra un atacante de ocho posibles al activar controles de forma acumulativa: ocho sin ningún control, seis con redirect exacto y código de un solo uso, cinco con state, cuatro con PKCE y cero con scope, validación del id_token y audiencia en la API.",
                items, 52, "Cada control cierra ataques distintos y ninguno cierra todos: PKCE no detiene una petición que el propio atacante inicia, y el state no protege a un cliente público cuyo código ya salió del dispositivo. Dónde deja de valer: es un modelo de servidor y cliente escrito para la clase, no una implementación real; mide qué ataque depende de qué control, no la calidad de un proveedor de identidad.",
                label_w=360, width=1000, note_kind="gold", foot=SINT)


def oauth_pkce() -> Fig:
    items = [
        ("Sesiones de inicio de sesión", 1000, "grey", "1 000"),
        ("Sesiones en las que una aplicación maliciosa ve el código", 289, "gold", "289"),
        ("Cuentas tomadas sin PKCE", 289, "coral", "289"),
        ("Cuentas tomadas con PKCE", 0, "teal", "0"),
    ]
    return bars("Código interceptado en 1 000 inicios de sesión de un cliente público, con y sin PKCE",
                "Barras: de mil inicios de sesión, una aplicación maliciosa ve el código de autorización en 289 (30 % de probabilidad supuesta); sin PKCE canjea los 289 y toma la cuenta, con PKCE canjea ninguno porque no conoce el verificador.",
                items, 0.42, "El atacante ve el código, pero no el verificador que el cliente genera y guarda: el servidor compara su hash con el desafío enviado al principio. Dónde deja de valer: el 30 % es un supuesto del autor y el atacante modelado solo observa la redirección; si también puede leer la memoria de la aplicación, el verificador se pierde con el código.",
                label_w=430, width=1060, note_kind="teal", foot=SINT)


def oauth_refresco() -> Fig:
    items = [
        ("Sin rotación: acceso del atacante", 1435.0, "coral", "1 435 min · 1 000 de 1 000 siguen dentro"),
        ("Rotación sin detección de reutilización", 1224.3, "coral", "1 224 min · 853 de 1 000 siguen dentro"),
        ("Rotación con detección de reutilización", 28.1, "teal", "28 min · 0 de 1 000 siguen dentro"),
    ]
    return bars("Minutos de acceso de quien roba un refresh token en una ventana de 24 horas",
                "Barras con la media de minutos que un atacante conserva acceso tras robar un refresh token: 1 435 sin rotación, 1 224 con rotación sin detectar la reutilización y 28 con detección de reutilización, que revoca toda la familia cuando la víctima presenta el token ya usado.",
                items, 0.3, "Rotar sin detectar la reutilización solo expulsa a quien pierde la carrera: si el atacante renueva primero, el token de la víctima queda invalidado y la cadena del ladrón sigue viva. La detección convierte ese conflicto en una revocación. Dónde deja de valer: renovación de la víctima cada 20 a 60 minutos, del atacante cada 10 y vida del access token de 15 son supuestos del autor.",
                label_w=300, width=1060, note_kind="gold", foot=SINT)


# ---------------------------------------------------------------- SE-P20-C014 · Paginación, filtros y consultas
def pag_costo() -> Fig:
    paginas = [1, 10, 100, 1000, 4000]
    off = [5, 18, 154, 1504, 6003]
    key = [4, 6, 7, 7, 7]
    return line_chart(
        "Trabajo de SQLite para entregar una página de 50 filas según la profundidad: offset frente a keyset",
        "Líneas en escala logarítmica con los pasos de la máquina virtual de SQLite (en unidades de 100 instrucciones) para entregar una página de 50 filas de una tabla de 200 000: con offset crece de 5 a 6 003 al pasar de la página 1 a la 4 000; con keyset se queda entre 4 y 7.",
        [("offset", list(zip(paginas, off)), "coral"), ("keyset (creada, id)", list(zip(paginas, key)), "teal")],
        x_label="Número de página (50 filas por página)", y_label="Pasos de la máquina virtual de SQLite", log_x=True, log_y=True,
        x_ticks=[(p, f"{p:,}".replace(",", " ")) for p in paginas], y_ticks=[1, 10, 100, 1000, 10000], y_zero=False,
        point_labels="all", plot_h=320,
        note="El offset descarta las filas que salta: en la página 4 000 recorre unas 200 000 y el tiempo medido pasó de 0,14 ms a 8,54 ms, mientras el keyset se mantuvo en torno a 0,1 ms. Dónde deja de valer: la tabla tiene 200 000 filas sintéticas en memoria y un índice (creada, id); los pasos dependen de la versión de SQLite y los milisegundos del equipo.",
        note_kind="gold", foot=MEDIDO)


def pag_consistencia() -> Fig:
    return grouped_bars(
        "Filas duplicadas u omitidas al recorrer 10 000 filas mientras otros escriben",
        "Barras agrupadas: con offset y 100 altas durante el recorrido se entregan 100 filas duplicadas; con offset y 80 bajas se omiten 80 filas que seguían existiendo; con keyset no hay duplicadas ni omitidas en ninguno de los dos casos.",
        ["Offset, con altas", "Offset, con bajas", "Keyset, con altas", "Keyset, con bajas"],
        [("Filas duplicadas", [100, 0, 0, 0], "coral"), ("Filas vivas omitidas", [0, 80, 0, 0], "gold")],
        unit="Filas", decimals=0, plot_h=260, width=940,
        note="El offset cuenta posiciones, y las posiciones se mueven cuando alguien inserta o borra delante del cursor; el keyset recuerda un valor, no una posición. Dónde deja de valer: 20 filas cada 40 páginas es un ritmo de escritura elegido por el autor, y el keyset da una vista que no incluye lo nuevo, no una instantánea transaccional.",
        note_kind="gold", foot=SINT)


def pag_empates() -> Fig:
    items = [
        ("Cursor por una fecha con 4 valores distintos", 400, "coral", "400 de 12 000 filas entregadas"),
        ("Cursor compuesto (fecha, id)", 12000, "teal", "12 000 de 12 000 filas entregadas"),
    ]
    return bars("Filas que alcanza a entregar un recorrido por cursor cuando la clave de orden tiene empates",
                "Barras: con 12 000 filas y solo cuatro fechas distintas, un cursor que compara solo la fecha entrega 400 filas y se salta el resto; el cursor compuesto por fecha e identificador entrega las 12 000.",
                items, 0.028, "Con «fecha > última fecha» todas las filas empatadas con la última de una página desaparecen. El identificador desempata y vuelve único el orden. Dónde deja de valer: el caso extremo de cuatro fechas exagera lo que ocurre con marcas de tiempo de resolución gruesa, pero el defecto aparece con cualquier empate que cruce el borde de una página.",
                label_w=430, width=1060, note_kind="coral", foot=SINT)


def pag_planes() -> Fig:
    items = [
        ("curso, orden por creada", 5, "teal", "5 · busca por índice"),
        ("curso y estado, orden por creada", 12, "teal", "12 · busca por índice"),
        ("sin filtro, orden por creada", 4, "teal", "4 · recorre un índice en orden"),
        ("estado, orden por creada", 9, "teal", "9 · recorre un índice en orden"),
        ("título contiene «99», orden por creada", 153, "gold", "153 · recorre un índice filtrando"),
        ("curso, orden por título", 461, "gold", "461 · busca y ordena aparte"),
        ("estado, orden por título", 10031, "coral", "10 031 · recorre la tabla y ordena"),
        ("sin filtro, orden por título", 14015, "coral", "14 015 · recorre la tabla y ordena"),
    ]
    return bars("Trabajo de una primera página de 50 filas según el filtro y el orden que se permiten",
                "Barras con los pasos de SQLite para la primera página de ocho combinaciones de filtro y orden sobre 200 000 filas con dos índices: entre 4 y 12 si hay un índice que sirve al filtro y al orden, 153 para un filtro por texto, 461 al ordenar aparte y más de 10 000 al recorrer la tabla y ordenar.",
                items, 0.03, "Con dos índices (creada, id) y (curso, creada, id), tres combinaciones buscan por índice, tres recorren un índice y dos recorren la tabla; tres ordenan aparte. Sin índices, las ocho recorren la tabla y ordenan aparte. Dónde deja de valer: los planes son los de SQLite 3.45.3 y otro motor puede elegir distinto; el punto es que cada combinación permitida es una consulta que alguien debe poder ejecutar.",
                label_w=420, width=1080, note_kind="gold", foot=MEDIDO)


# ---------------------------------------------------------------- SE-P20-C015 · Versionado y retiro de APIs
def ver_rompe() -> Fig:
    items = [
        ("Rompen a un lector estricto (rechaza lo desconocido)", 7, "coral", "7 de 9 cambios"),
        ("Rompen a un lector tolerante (ignora lo desconocido)", 6, "gold", "6 de 9 cambios"),
        ("Mal clasificados por «lo que se añade es seguro»", 3, "coral", "3 de 9 cambios"),
    ]
    return bars("Qué cambios de un contrato rompen a los clientes que ya existen",
                "Barras sobre nueve cambios de contrato: siete rompen a un lector estricto, seis a uno tolerante y la regla «añadir es seguro y quitar rompe» clasifica mal tres: añadir un valor a una enumeración, añadir un campo obligatorio a la petición y añadir un campo opcional a la respuesta.",
                items, 52, "Añadir puede romper (un valor nuevo en una enumeración, un campo obligatorio en la petición) y la dirección importa: lo que se añade a una respuesta rompe al lector estricto, lo que se añade a una petición rompe al servidor. Dónde deja de valer: nueve cambios y dos modelos de lector no agotan los casos reales; el valor está en hacer explícita la pregunta «¿quién lee esto y cómo?».",
                label_w=400, width=1040, note_kind="gold", foot=SINT)


def ver_trafico() -> Fig:
    sem = list(range(0, 27))
    sin = [100.0] * 27
    correo = [100.0, 96.1, 93.5, 86.5, 83.8, 81.1, 78.3, 76.8, 73.1, 70.5, 68.1, 64.7, 62.2, 59.7, 56.1, 56.0, 54.8, 52.3, 49.8, 48.4, 47.0, 46.7, 45.5, 45.3, 42.9, 39.4, 36.9]
    activo = [100.0, 86.1, 74.6, 57.6, 49.4, 44.6, 38.4, 32.6, 31.0, 24.1, 19.3, 15.8, 14.5, 13.2, 12.9, 12.6, 12.4, 12.4, 11.1, 9.9, 9.5, 8.2, 8.0, 7.8, 5.3, 5.2, 4.9]
    return line_chart(
        "Tráfico que sigue en la versión antigua durante los seis meses previos al retiro",
        "Líneas con el porcentaje del tráfico que sigue en la versión antigua semana a semana: sin aviso se mantiene en 100 por ciento hasta el retiro; con un aviso único por correo baja a 36,9 por ciento en la semana 26; con cabeceras de obsolescencia, correo y contacto directo con los clientes grandes baja a 4,9 por ciento.",
        [("Sin aviso hasta el día del retiro", list(zip(sem, sin)), "coral"),
         ("Aviso único por correo", list(zip(sem, correo)), "gold"),
         ("Cabeceras, correo y contacto con los grandes", list(zip(sem, activo)), "teal")],
        x_label="Semanas desde el anuncio", y_label="Tráfico en la versión antigua (%)", x_ticks=[(0, "0"), (6, "6"), (12, "12"), (18, "18"), (26, "26")],
        y_ticks=[0, 25, 50, 75, 100], point_labels="last", plot_h=300,
        note="Apagar la versión en la semana 26 rompe el 100 %, el 36,9 % o el 4,9 % del tráfico, según cómo se avisó. Dónde deja de valer: la probabilidad semanal de migrar (1,2 %, 4,5 % y 16 % para los grandes) y que el 20 % de los clientes concentre el 89 % del tráfico son supuestos del autor, no mediciones de una plataforma real.",
        note_kind="gold", foot=SINT)


def ver_versiones() -> Fig:
    meses = list(range(0, 61, 6))
    nunca = [1, 1, 2, 3, 3, 4, 5, 5, 6, 7, 7]
    soporte = [1, 1, 2, 3, 2, 2, 3, 2, 2, 3, 2]
    return line_chart(
        "Versiones mayores que el equipo mantiene a la vez, con y sin política de retiro",
        "Líneas con las versiones vivas cada seis meses durante cinco años con una versión mayor nueva cada nueve meses: sin política de retiro crecen de una a siete; con doce meses de soporte tras la sucesora oscilan entre dos y tres.",
        [("Sin política de retiro", list(zip(meses, nunca)), "coral"), ("12 meses de soporte tras la sucesora", list(zip(meses, soporte)), "teal")],
        x_label="Meses desde la primera versión", y_label="Versiones mantenidas a la vez", x_ticks=[(m, str(m)) for m in meses[::2]],
        y_ticks=[0, 2, 4, 6, 8], point_labels="last", plot_h=280,
        note="Cada versión viva es un parche de seguridad, una matriz de pruebas y una documentación que mantener. Dónde deja de valer: es aritmética sobre un calendario elegido (una mayor cada nueve meses); no mide el coste real por versión ni el de perder clientes por retirar antes.",
        note_kind="gold", foot=SINT)


# ---------------------------------------------------------------- SE-P20-C016 · Webhooks y eventos salientes
def web_perdidos() -> Fig:
    return grouped_bars(
        "Eventos perdidos y eventos procesados más de una vez según la política de reintento (5 000 eventos)",
        "Barras agrupadas con 5 000 eventos y un receptor caído 30 minutos: sin reintentos se pierden 1 444 y ninguno se repite; con reintento fijo cada minuto se pierden 949 y 116 se procesan más de una vez; con retroceso exponencial y jitter se pierden 56 y 149 se procesan más de una vez.",
        ["Sin reintentos", "Reintento fijo cada minuto, 8 intentos", "Retroceso exponencial con jitter, 8 intentos"],
        [("Eventos perdidos", [1444, 949, 56], "coral"), ("Procesados más de una vez", [0, 116, 149], "gold")],
        unit="Eventos", decimals=0, plot_h=260, width=1000,
        note="Reintentar recupera eventos, pero convierte la entrega en «al menos una vez»: cuando el receptor procesa y su respuesta se pierde, el emisor reenvía. Los duplicados no desaparecen con mejores reintentos; se absorben en el receptor con el identificador del evento. Dónde deja de valer: caída de 30 minutos, 5 % de errores y 3 % de respuestas perdidas son supuestos del autor.",
        note_kind="gold", foot=SINT)


def web_orden() -> Fig:
    items = [
        ("Aplicar los eventos en el orden de llegada", 150, "coral", "150 de 1 000 entidades en estado erróneo"),
        ("Aplicar solo si la versión del evento es mayor", 0, "teal", "0 de 1 000"),
    ]
    return bars("Entidades que acaban en un estado incorrecto cuando los reintentos reordenan los eventos",
                "Barras con mil entidades que reciben tres eventos (creada, actualizada, eliminada) y a las que el 30 % de los eventos llega con retraso: aplicando en el orden de llegada 150 terminan en un estado incorrecto; aplicando solo eventos con versión mayor que la ya vista, ninguna.",
                items, 2.0, "Un webhook no garantiza orden: el reintento de un evento viejo puede llegar después de uno nuevo. El número de versión o de secuencia, que el receptor compara con lo último que aplicó, hace el procesamiento seguro ante el desorden. Dónde deja de valer: un retraso aleatorio en el 30 % de los eventos es un supuesto; no cubre el caso de eventos que se pierden del todo, que exige reconciliar con la API.",
                label_w=430, width=1060, note_kind="gold", foot=SINT)


def web_firmas() -> Fig:
    items = [
        ("Sin firma", 5, "coral", "5 de 5 aceptados"),
        ("Firma solo del cuerpo", 3, "coral", "3 de 5 aceptados"),
        ("Firma de marca de tiempo y cuerpo, sin ventana", 2, "gold", "2 de 5 aceptados"),
        ("Firma, ventana de 5 minutos e identificador ya visto", 0, "teal", "0 de 5 aceptados"),
    ]
    return bars("Entregas falsas o repetidas que acepta cada verificador del receptor",
                "Barras con cinco ataques (cuerpo fabricado, cuerpo alterado, repetición inmediata, repetición un día después y marca de tiempo cambiada): sin firma el receptor acepta los cinco, con firma solo del cuerpo tres, con firma de marca de tiempo y cuerpo pero sin ventana dos, y con ventana de cinco minutos e identificador visto ninguno.",
                items, 80, "La firma impide fabricar y alterar; la marca de tiempo firmada y la ventana impiden la repetición tardía; el identificador visto impide la repetición dentro de la ventana. Dónde deja de valer: el secreto y los cuerpos son sintéticos y el experimento no mide canales laterales de tiempo ni la gestión real del secreto compartido.",
                label_w=420, width=1060, note_kind="gold", foot=SINT)


# ---------------------------------------------------------------- SE-P20-C017 · Pruebas de API
def prue_mutantes() -> Fig:
    items = [
        ("Ejemplos del camino feliz", 2, "coral", "2 de 14"),
        ("Contrato de las respuestas", 5, "coral", "5 de 14"),
        ("Casos de borde", 10, "gold", "10 de 14"),
        ("Propiedades con 2 000 entradas", 13, "teal", "13 de 14"),
    ]
    return bars("Defectos introducidos a propósito en el manejador de POST /entregas que detecta cada suite",
                "Barras con los catorce defectos (mutantes) que detecta cada suite: dos los ejemplos del camino feliz, cinco la comprobación de contrato de las respuestas, diez los casos de borde y trece las propiedades con dos mil entradas aleatorias; el que sobrevive es equivalente.",
                items, 30, "El superviviente de la última suite (aceptar un curso inexistente) es un mutante equivalente: la comprobación de matrícula, que va después, ya devuelve 404, de modo que el comportamiento observable no cambia. Dónde deja de valer: catorce defectos escritos por el autor sobre un manejador de 38 líneas no representan los defectos de un servicio real.",
                label_w=330, width=980, note_kind="gold", foot=SINT)


def prue_cobertura() -> Fig:
    return grouped_bars(
        "Cobertura de líneas frente a defectos detectados",
        "Barras agrupadas: los ejemplos del camino feliz cubren el 75 por ciento de las líneas alcanzables y detectan el 14 por ciento de los defectos; el contrato cubre el 75 y detecta el 36; los casos de borde y las propiedades cubren el 100 por ciento, pero detectan el 71 y el 93.",
        ["Ejemplos del camino feliz", "Contrato de las respuestas", "Casos de borde", "Propiedades"],
        [("Líneas alcanzables ejecutadas (%)", [75, 75, 100, 100], "navy"), ("Defectos detectados (%)", [14.3, 35.7, 71.4, 92.9], "teal")],
        unit="Porcentaje", decimals=0, plot_h=270, width=960,
        note="Dos suites con el mismo 100 % de líneas ejecutadas detectan 10 y 13 de 14 defectos: ejecutar una línea no es comprobar su resultado. Dónde deja de valer: las 28 líneas alcanzables son las que algún caso ejecuta sin mutación; la cobertura de ramas o de condiciones daría otra cifra, y el manejador es de laboratorio.",
        note_kind="gold", foot=SINT)


def prue_orden() -> Fig:
    items = [
        ("Cuatro pruebas que comparten una base", 193, "coral", "193 de 200 órdenes fallan"),
        ("La misma base nueva en cada prueba", 0, "teal", "0 de 200"),
    ]
    return bars("Órdenes de ejecución en las que falla alguna prueba, con y sin aislamiento de datos",
                "Barras con doscientos órdenes aleatorios de cuatro pruebas: si comparten una base, falla alguna prueba en 193 órdenes; si cada prueba parte de una base nueva, en ninguno.",
                items, 1.9, "Cada prueba pasa sola; lo que falla es la dependencia oculta entre ellas, y se manifiesta según el orden en que un ejecutor, un paralelismo o un filtro las ponga. Dónde deja de valer: las cuatro pruebas se escribieron para depender de un estado compartido y por eso el porcentaje es alto; el experimento muestra el mecanismo, no su frecuencia en una suite real.",
                label_w=400, width=1040, note_kind="gold", foot=SINT)


FIGURES = {
    "se-p20-c013-ataques-aceptados-por-control.svg": oauth_ataques,
    "se-p20-c013-codigo-interceptado-con-y-sin-pkce.svg": oauth_pkce,
    "se-p20-c013-robo-de-un-refresh-token.svg": oauth_refresco,
    "se-p20-c014-coste-de-offset-y-keyset-segun-la-profundidad.svg": pag_costo,
    "se-p20-c014-duplicadas-y-omitidas-bajo-escritura.svg": pag_consistencia,
    "se-p20-c014-cursor-con-empates.svg": pag_empates,
    "se-p20-c014-trabajo-por-filtro-y-orden.svg": pag_planes,
    "se-p20-c015-cambios-que-rompen-clientes.svg": ver_rompe,
    "se-p20-c015-trafico-en-la-version-antigua.svg": ver_trafico,
    "se-p20-c015-versiones-mantenidas-a-la-vez.svg": ver_versiones,
    "se-p20-c016-eventos-perdidos-y-repetidos.svg": web_perdidos,
    "se-p20-c016-estado-final-segun-el-orden.svg": web_orden,
    "se-p20-c016-ataques-aceptados-por-verificador.svg": web_firmas,
    "se-p20-c017-defectos-detectados-por-suite.svg": prue_mutantes,
    "se-p20-c017-cobertura-frente-a-deteccion.svg": prue_cobertura,
    "se-p20-c017-ordenes-que-fallan.svg": prue_orden,
}
