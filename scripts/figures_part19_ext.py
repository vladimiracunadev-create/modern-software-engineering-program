"""Figuras de las clases añadidas al bloque 19 (SE-P19-C011 a SE-P19-C014).

Las cifras salen de ``scripts/experiments_part19_ext.py`` (modelos sintéticos con semillas fijas, sin navegador ni personas). Los recuentos son
idénticos en Windows (CPython 3.12.9) y en Ubuntu bajo WSL2 (CPython 3.12.3).
"""
from __future__ import annotations

from figure_kit import Fig, grouped_bars, line_chart
from figures_part07_a import bars

import experiments_part19_ext as ex

MODELO = "Modelo con supuestos del autor y semilla fija (scripts/experiments_part19_ext.py); idéntico en Windows y Ubuntu (WSL2); no es una medición de un navegador ni de personas."


# ---------------------------------------------------------------- SE-P19-C011 · Layout moderno y diseño adaptable
def lay_problemas() -> Fig:
    return grouped_bars(
        "Anchos de pantalla con un problema de diseño, de 286 anchos probados entre 280 y 2 560 px",
        "Barras agrupadas con el número de anchos de pantalla, de 286 probados, en que cada diseño tiene un problema: el ancho fijo de 1 200 px obliga a desplazarse en horizontal en 115 anchos; los puntos de corte con tarjetas que se estiran dejan la tarjeta fuera de 260 a 480 px en 188 anchos y las líneas de más de 75 caracteres en 241; la rejilla intrínseca falla en 8: dos por debajo de 260 px y seis entre 520 y 560 px, donde una sola columna estira la tarjeta hasta 528 px.",
        ["Ancho fijo de 1 200 px", "Puntos de corte en 768 y 1 200 px", "Rejilla intrínseca (auto-fit)"],
        [("Desplazamiento horizontal", [115, 0, 0], "coral"), ("Tarjeta fuera de 260–480 px", [0, 188, 8], "gold"), ("Línea de más de 75 caracteres", [0, 241, 0], "navy")],
        unit="Anchos de pantalla (de 286)", decimals=0, plot_h=260, width=960,
        note="Ningún diseño es perfecto: la rejilla intrínseca falla en 8 anchos, dos (280 y 288 px) porque la tarjeta no cabe y seis (520 a 560 px) porque una sola columna la estira hasta 528 px. Los puntos de corte no desbordan, pero deciden por ancho de ventana y no por el espacio de cada pieza. Dónde deja de valer: son anchos modelados con medidas supuestas (tarjeta mínima de 260 px, ocho píxeles por carácter), no la medición de una página real.",
        note_kind="gold", foot=ex_foot())


def ex_foot() -> str:
    return MODELO


def lay_ancho() -> Fig:
    anchos = list(range(280, 2561, 40))
    series = {"fijo": [], "cortes": [], "intrinseco": []}
    for vw in anchos:
        for nombre, (w, _c, _s, _l) in ex.disenos(vw).items():
            series[nombre].append((vw, round(w, 1)))
    return line_chart(
        "Ancho de cada tarjeta según el ancho de la pantalla en tres diseños",
        "Líneas con el ancho de una tarjeta de 280 a 2 560 píxeles de pantalla: con ancho fijo es constante en 379 px y se desborda por debajo de 1 200 px; con puntos de corte sube hasta 735 px justo antes de pasar a dos columnas y llega a 832 px en pantallas grandes; con la rejilla intrínseca se mantiene entre 248 y 528 px.",
        [("Ancho fijo", series["fijo"], "grey"), ("Puntos de corte", series["cortes"], "coral"), ("Rejilla intrínseca", series["intrinseco"], "teal")],
        x_label="Ancho de la pantalla (px CSS)", y_label="Ancho de la tarjeta (px)", x_ticks=[(320, "320"), (768, "768"), (1200, "1 200"), (1920, "1 920"), (2560, "2 560")],
        y_ticks=[0, 200, 400, 600, 800], point_labels="none", plot_h=300,
        note="Con puntos de corte la tarjeta pasa de 735 px (a 767 px de pantalla, una columna) a 360 px (a 768 px, dos columnas): una línea de texto tiene más de 90 caracteres antes del corte. La rejilla intrínseca añade columnas cuando caben y solo estira una tarjeta más allá de 480 px cuando queda una sola columna (hasta 528 px entre 520 y 560 px de pantalla). Dónde deja de valer: el contenido real puede exigir tarjetas más anchas o más estrechas que 260 px.",
        note_kind="teal", foot=MODELO)


def lay_contenedor() -> Fig:
    items = [
        ("Consulta de ventana (media query)", 277, "coral", "277 de 805"),
        ("Consulta de contenedor (container query)", 0, "teal", "0 de 805"),
    ]
    return bars("Elecciones equivocadas de variante de un componente colocado en tres ranuras distintas",
                "Barras: un componente tiene una variante compacta y otra amplia según el espacio que ocupa; se colocó en la columna principal, en una de dos columnas y en una barra lateral de 300 px a 286 anchos de pantalla (805 combinaciones); la consulta de ventana elige mal en 277 y la consulta de contenedor en ninguna.",
                items, 0.9, "La consulta de ventana mira la pantalla, no el hueco donde está el componente: en una barra lateral de 300 px sigue creyendo que tiene sitio de sobra si la pantalla mide 1 400 px. La consulta de contenedor mira el espacio disponible para él. Dónde deja de valer: se necesita que el contenedor declare su tipo y que el navegador lo soporte; el umbral de 400 px es un supuesto.",
                label_w=360, width=1040, note_kind="teal", foot=MODELO)


# ---------------------------------------------------------------- SE-P19-C012 · Compilación y empaquetado
def emp_cascada() -> Fig:
    rutas = ["ruta1", "ruta2", "ruta3", "ruta4", "ruta5", "ruta6"]
    datos = ex.exp_empaquetado()["sin_empaquetar"]
    return grouped_bars(
        "Segundos hasta tener cargados los módulos de una ruta, a 80 ms de latencia y 10 Mbit/s",
        "Barras agrupadas con los segundos para cargar los módulos de seis rutas de una aplicación de 400 módulos: sin empaquetar y descubriendo las importaciones por niveles tardan entre 0,63 y 1,55 s; con el grafo conocido de antemano (precarga) entre 0,22 y 0,44 s; en un paquete único entre 0,14 y 0,36 s.",
        [f"{r} ({datos[r]['modulos']} módulos, profundidad {datos[r]['profundidad']})" for r in rutas],
        [("Módulos sueltos, descubiertos por niveles", [datos[r]["s_por_niveles"] for r in rutas], "coral"),
         ("Módulos sueltos con precarga", [datos[r]["s_con_precarga"] for r in rutas], "gold"),
         ("Un paquete", [datos[r]["s_paquete_unico"] for r in rutas], "teal")],
        unit="Segundos", horizontal=True, decimals=2, label_w=260, width=1000,
        note="Cada nivel de importación cuesta una ronda de red porque el navegador no sabe qué pedir hasta leer el módulo anterior: la ruta4, de profundidad 17, tarda 1,55 s sin empaquetar y 0,27 s en un paquete. Dónde deja de valer: HTTP/2, la caché y un navegador moderno cambian el costo por petición; los 80 ms y los 10 Mbit/s son supuestos del autor.",
        note_kind="gold", foot=MODELO)


def emp_sacudida() -> Fig:
    items = [
        ("Ruta mayor sin análisis (CommonJS o sin marca de efectos)", 345747, "coral", "345 747 B"),
        ("Ruta mayor con ESM y sideEffects:false", 176822, "teal", "176 822 B · −48,9 %"),
        ("Biblioteca de 300 funciones, importación por barril sin marca", 349247, "coral", "349 247 B"),
        ("Biblioteca de 300 funciones, ESM marcado o importación profunda", 5336, "teal", "5 336 B · −98,5 %"),
    ]
    return bars("Bytes que quedan tras eliminar código no usado, según el formato de módulo y la marca de efectos",
                "Barras: la ruta mayor de la aplicación sintética pesa 345 747 bytes sin análisis y 176 822 con módulos ESM marcados sin efectos secundarios, un 48,9 por ciento menos; una biblioteca de 300 funciones importada por un archivo barril sin marca aporta 349 247 bytes aunque la aplicación use seis, y 5 336 si se marca o se importa en profundidad.",
                items, 0.0012, "El análisis estático solo puede quitar lo que sabe que no tiene efectos: sin la marca, importar un módulo obliga a conservarlo entero, y CommonJS, por ser dinámico, no se analiza por exportación. Dónde deja de valer: el 48,9 % depende del grafo sintético; los módulos con efectos reales (registrar un estilo, un polyfill) no se pueden quitar.",
                label_w=500, width=1100, note_kind="gold", foot=MODELO)


def emp_division() -> Fig:
    return grouped_bars(
        "Bytes descargados al visitar una ruta y al visitar las seis, según cómo se divide el código",
        "Barras agrupadas: con un paquete único la primera visita descarga 573 939 bytes y las seis rutas también; con un paquete por ruta, 198 287 en la primera visita pero 1 217 259 al visitar las seis porque los módulos compartidos se repiten; con un fragmento compartido, 198 287 en la primera visita y 573 939 en las seis, con siete peticiones.",
        ["Un paquete (1 petición)", "Un paquete por ruta (6)", "Por ruta + fragmento compartido (7)"],
        [("Primera visita", [573939, 198287, 198287], "teal"), ("Las seis rutas", [573939, 1217259, 573939], "coral")],
        unit="Bytes", decimals=0, plot_h=260, width=960,
        note="Dividir por ruta baja el costo de la primera visita pero repite los 50 módulos que usan dos o más rutas: 1,2 MB frente a 0,57 MB. Un fragmento compartido recupera el total y añade una petición. Dónde deja de valer: sin compresión ni caché; con caché, el fragmento compartido se descarga una sola vez entre rutas.",
        note_kind="gold", foot=MODELO)


def emp_cache() -> Fig:
    items = [
        ("Un paquete único", 573939, "coral", "573 939 B"),
        ("Fragmentos con hash en el nombre (cascada)", 87853, "gold", "87 853 B · −84,7 %"),
        ("Fragmentos con mapa de importaciones", 8643, "teal", "8 643 B · −98,5 %"),
    ]
    return bars("Bytes que descarga por lanzamiento quien ya visitó el sitio (media de 50 lanzamientos con 1 a 3 módulos cambiados)",
                "Barras: con un paquete único quien vuelve descarga los 573 939 bytes en cada lanzamiento; con fragmentos con hash en el nombre descarga 87 853 porque el cambio de un módulo cambia el nombre de todos los que lo importan; con un mapa de importaciones, que desacopla el nombre del contenido, 8 643.",
                items, 0.0008, "El hash en el nombre invalida en cascada: cambiar un módulo cambia el nombre de quienes lo importan, y de los que importan a esos. El mapa de importaciones evita la cascada al resolver el nombre aparte. Dónde deja de valer: los cambios (1 a 3 módulos al azar) y el grafo son sintéticos; una biblioteca que cambia en cada lanzamiento invalida a todos igualmente.",
                label_w=360, width=1060, note_kind="teal", foot=MODELO)


# ---------------------------------------------------------------- SE-P19-C013 · Pruebas de frontend
def pru_deteccion() -> Fig:
    items = [
        ("Prueba de componente", 5, "gold", "5 de 14"),
        ("Reglas de accesibilidad", 6, "gold", "6 de 14"),
        ("Instantánea visual (tolerancia 1 %)", 5, "gold", "5 de 14"),
        ("Extremo a extremo (una ejecución)", 5, "gold", "5 de 14"),
        ("Componente + accesibilidad", 10, "teal", "10 de 14"),
        ("Componente + accesibilidad + visual", 13, "teal", "13 de 14"),
    ]
    return bars("Defectos introducidos en un formulario que detecta cada suite de pruebas, de 14",
                "Barras con los defectos detectados de 14: la prueba de componente 5, las reglas de accesibilidad 6, la instantánea visual con tolerancia del 1 por ciento 5 y el extremo a extremo 5; componente y accesibilidad juntas 10 y con la visual 13. El defecto que sobrevive es una respuesta que llega fuera de orden, que el extremo a extremo detecta solo en parte de las ejecuciones.",
                items, 38, "Cada suite ve una clase distinta de defecto: la de componente, la lógica; las reglas de accesibilidad, la etiqueta, el contraste y el foco; la visual, el margen, el color y el tamaño; y el extremo a extremo, el doble envío y la carrera. Dónde deja de valer: catorce defectos escritos por el autor sobre un formulario modelado; la distribución real de defectos es otra.",
                label_w=330, width=1000, note_kind="gold", foot=MODELO)


def pru_visual() -> Fig:
    return grouped_bars(
        "Prueba de instantánea visual: falsos positivos y defectos detectados según la tolerancia",
        "Barras agrupadas por tolerancia de diferencia de píxeles: con tolerancia cero el 100 por ciento de las 400 repeticiones sin defecto falla por ruido de suavizado; con 0,5 por ciento fallan 2,5 por ciento; con 1 por ciento ninguna; los cuatro defectos visuales se detectan hasta el 2 por ciento, tres con 4 por ciento y dos con 8 por ciento.",
        ["0 %", "0,5 %", "1 %", "2 %", "4 %", "8 %"],
        [("Repeticiones sin defecto que fallan (%)", [100.0, 2.5, 0.0, 0.0, 0.0, 0.0], "coral"), ("Defectos visuales detectados (% de 4)", [100.0, 100.0, 100.0, 100.0, 75.0, 50.0], "teal")],
        unit="Porcentaje", decimals=1, plot_h=260, width=960,
        note="Una tolerancia de cero hace inútil la prueba, y una alta deja pasar el defecto más pequeño (un botón de 44 a 20 px cambia el 2,3 % de la imagen). El rango útil de este modelo es del 1 al 2 %. Dónde deja de valer: el ruido modelado (8 % de los bordes) y las diferencias de cada defecto dependen de la imagen sintética de 100 × 60 celdas.",
        note_kind="gold", foot=MODELO)


def pru_esperas() -> Fig:
    items = [
        ("Espera fija de 200 ms", 44.6, "coral", "44,6 % falla"),
        ("Espera fija de 300 ms", 21.45, "coral", "21,5 % falla"),
        ("Espera fija de 500 ms", 6.53, "gold", "6,5 % falla"),
        ("Espera fija de 1 000 ms", 2.25, "gold", "2,3 % falla"),
        ("Esperar hasta que se cumpla la condición (límite de 5 s)", 0.0, "teal", "0 % falla"),
    ]
    return bars("Ejecuciones del extremo a extremo que fallan por la espera, de 20 000, con latencia aleatoria",
                "Barras con el porcentaje de 20 000 ejecuciones en que la prueba falla porque la respuesta llega después de la espera: con 200 ms falla el 44,6 por ciento, con 300 ms el 21,5, con 500 ms el 6,5 y con 1 000 ms el 2,3; esperar hasta que se cumpla la condición con un límite de 5 segundos no falla en ninguna.",
                items, 9, "La latencia tiene cola larga: mediana de 180 ms pero un 2 % de respuestas lentas, de modo que cualquier espera fija deja un porcentaje de fallos que parecen aleatorios. Esperar por la condición cuesta lo que tarda la respuesta y falla solo si se agota el plazo. Dónde deja de valer: los parámetros de latencia son supuestos del autor.",
                label_w=420, width=1040, note_kind="gold", foot=MODELO)


def pru_selectores() -> Fig:
    items = [
        ("Ruta posicional (/div[2]/button[1])", 66.4, "coral", "66,4 % se rompe"),
        ("Clase CSS (solo las que eran únicas)", 27.6, "coral", "27,6 % se rompe"),
        ("Texto exacto", 8.6, "gold", "8,6 % se rompe"),
        ("Rol y nombre accesible", 5.6, "gold", "5,6 % se rompe"),
        ("Identificador de prueba (data-testid)", 0.0, "teal", "0 % se rompe"),
    ]
    return bars("Selectores que dejan de encontrar su elemento tras una refactorización de marcado, en 40 páginas sintéticas",
                "Barras con el porcentaje de selectores que se rompen tras envolver elementos, reordenar hermanos, renombrar clases y retocar textos en 40 páginas de 60 elementos: la ruta posicional 66,4 por ciento, la clase CSS 27,6, el texto exacto 8,6, el rol con nombre accesible 5,6 y el identificador de prueba 0.",
                items, 6.5, "El selector que usa la estructura se rompe cuando cambia la estructura; el que usa lo que la persona percibe (rol y nombre) solo cuando cambia eso, y es el que además comprueba que el elemento es accesible. El 93 % de las clases no era único y no se contó. Dónde deja de valer: las tasas de cambio de la refactorización son supuestos del autor.",
                label_w=420, width=1040, note_kind="teal", foot=MODELO)


# ---------------------------------------------------------------- SE-P19-C014 · Web Components y microfrontends
def mf_choques() -> Fig:
    items = [
        ("CSS global sin prefijo", 16.7, "coral", "16,7 nombres repetidos"),
        ("Convención con prefijo por equipo", 0.0, "teal", "0"),
        ("Módulos CSS con hash", 0.0, "teal", "0"),
        ("Shadow DOM", 0.0, "teal", "0 (por construcción)"),
    ]
    return bars("Nombres de clase repetidos entre seis equipos en una página (media de 200 páginas sintéticas)",
                "Barras: seis equipos eligen 25 nombres de clase cada uno de un vocabulario de 20 palabras comunes con popularidad decreciente; en CSS global se repiten 16,7 nombres entre equipos, con prefijo por equipo, con módulos CSS con hash y con Shadow DOM ninguno.",
                items, 18, "Los nombres comunes (btn, card, title) chocan porque todos los equipos los eligen, y un nombre repetido mezcla las reglas de dos equipos en el mismo elemento. Un prefijo o un hash separan los nombres; Shadow DOM separa los estilos aunque los nombres coincidan. Dónde deja de valer: el vocabulario de 20 palabras y su popularidad son supuestos; Shadow DOM sigue heredando propiedades como la fuente y las variables CSS.",
                label_w=330, width=1020, note_kind="teal", foot=MODELO)


def mf_bytes() -> Fig:
    items = [
        ("Monolito en un paquete", 552, "teal", "552 KB"),
        ("Federación con dependencias compartidas (singleton)", 552, "teal", "552 KB"),
        ("Federación sin compartir dependencias", 1512, "coral", "1 512 KB"),
        ("Un iframe por equipo", 1512, "coral", "1 512 KB"),
    ]
    return bars("KB comprimidos de la primera carga de una página con seis microfrontends",
                "Barras con los kilobytes comprimidos de la primera carga: 552 con un monolito o con una federación que comparte las cinco dependencias (marco, enrutador, interfaz, fechas, utilidades); 1 512 si cada microfrontend lleva sus propias copias o va en un iframe.",
                items, 0.18, "Compartir una dependencia exige que todos los equipos acuerden una versión compatible; no compartirla multiplica los bytes por seis. Dónde deja de valer: los tamaños (45, 12, 80, 25 y 30 KB de dependencias y 60 KB propios por equipo) son supuestos del autor; con la caché del navegador, las copias idénticas se descargan una vez.",
                label_w=430, width=1040, note_kind="gold", foot=MODELO)


def mf_versiones() -> Fig:
    items = [
        ("Combinaciones de 3 versiones vivas por equipo, 6 equipos", 729, "coral", "729"),
        ("Casos que cubren todos los pares de versiones", 15, "teal", "15"),
    ]
    return bars("Combinaciones de versiones que pueden coincidir en producción y casos para cubrir todos los pares",
                "Barras: con seis equipos que despliegan cada uno por su cuenta y tres versiones vivas de cada uno, pueden coincidir 729 combinaciones; probar todos los pares de versiones entre dos equipos cualesquiera exige 15 casos con un algoritmo voraz.",
                items, 0.45, "Probar todas las combinaciones no escala: crece como las versiones elevadas al número de equipos. Cubrir pares reduce el esfuerzo a 15 casos y detecta los fallos que dependen de dos equipos, no los que dependen de tres o más. Dónde deja de valer: los defectos que requieren tres versiones a la vez quedan sin cubrir; el voraz usa una muestra de 120 candidatos por paso.",
                label_w=470, width=1060, note_kind="gold", foot=MODELO)


def mf_aislamiento() -> Fig:
    return grouped_bars(
        "Cargas de página según cómo se compone: dependencia dura frente a límite de error con plazo de 800 ms",
        "Barras agrupadas con el porcentaje de 100 000 cargas: con dependencia dura, el 97,07 por ciento sale completa, el 2,93 en blanco y ninguna degradada; con límite de error y plazo de 800 ms, el 91,29 sale completa, el 8,71 degradada y ninguna en blanco; el percentil 95 del tiempo baja de 2 587 a 800 milisegundos.",
        ["Completa", "Degradada (algún bloque sustituido)", "En blanco"],
        [("Dependencia dura", [97.07, 0.0, 2.93], "coral"), ("Límite de error y plazo de 800 ms", [91.29, 8.71, 0.0], "teal")],
        unit="Porcentaje de cargas", decimals=2, plot_h=260, width=960,
        note="El límite de error cambia páginas en blanco por páginas degradadas: nunca queda en blanco, pero pierde más cargas completas porque sustituye también lo que tarda más de 800 ms. El percentil 95 del tiempo baja de 2 587 a 800 ms. Dónde deja de valer: seis remotos con disponibilidad de 99,5 %, 1 % de respuestas lentas y latencia lognormal son supuestos del autor.",
        note_kind="gold", foot=MODELO)


FIGURES = {
    "se-p19-c011-anchos-con-un-problema-de-diseno.svg": lay_problemas,
    "se-p19-c011-ancho-de-tarjeta-segun-la-pantalla.svg": lay_ancho,
    "se-p19-c011-variante-de-componente-segun-la-consulta.svg": lay_contenedor,
    "se-p19-c012-tiempo-de-carga-de-modulos-por-ruta.svg": emp_cascada,
    "se-p19-c012-bytes-tras-eliminar-codigo-no-usado.svg": emp_sacudida,
    "se-p19-c012-bytes-segun-la-division-del-codigo.svg": emp_division,
    "se-p19-c012-bytes-por-lanzamiento-segun-la-cache.svg": emp_cache,
    "se-p19-c013-defectos-detectados-por-suite.svg": pru_deteccion,
    "se-p19-c013-tolerancia-de-la-instantanea-visual.svg": pru_visual,
    "se-p19-c013-fallos-por-esperas-fijas.svg": pru_esperas,
    "se-p19-c013-selectores-rotos-tras-refactorizar.svg": pru_selectores,
    "se-p19-c014-nombres-de-clase-repetidos.svg": mf_choques,
    "se-p19-c014-kb-de-la-primera-carga.svg": mf_bytes,
    "se-p19-c014-combinaciones-de-versiones.svg": mf_versiones,
    "se-p19-c014-cargas-completas-degradadas-y-en-blanco.svg": mf_aislamiento,
}
