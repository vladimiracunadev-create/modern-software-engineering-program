"""Experimentos de las cuatro clases añadidas al bloque 19 (SE-P19-C011 a SE-P19-C014).

Todo es sintético y determinista (semillas fijas) y usa solo la biblioteca estándar: modelos de diseño de página, un grafo de módulos,
un componente con defectos introducidos y una composición de microfrontends. No se ejecuta ningún navegador ni se mide a ninguna persona:
son modelos con supuestos del autor, declarados junto a cada experimento.

Uso: python scripts/experiments_part19_ext.py {layout|empaquetado|pruebas|microfrontends|todo}
Imprime una línea JSON por experimento. Los recuentos son idénticos en cualquier equipo.
"""
from __future__ import annotations

import itertools
import json
import math
import random
import statistics
import sys

sys.stdout.reconfigure(encoding="utf-8")


# =================================================================== C013 · layout y diseño adaptable
PAD, GAP, MIN_CARD, MAX_PAGE = 16, 16, 260, 1280


def grid_columns(ancho: float, minimo: float = MIN_CARD) -> int:
    return max(1, int((ancho + GAP) // (minimo + GAP)))


def tarjeta(ancho_util: float, cols: int) -> float:
    return (ancho_util - GAP * (cols - 1)) / cols


def disenos(vw: int) -> dict:
    """Para cada diseño: ancho de tarjeta, columnas, desbordamiento horizontal (px) y caracteres por línea de un párrafo."""
    util = vw - 2 * PAD
    out = {}
    # A: ancho fijo de 1200 px, tres columnas
    cols = 3
    out["fijo"] = (tarjeta(1200 - 2 * PAD, cols), cols, max(0, 1200 - vw), (1200 - 2 * PAD) / 16)
    # B: puntos de corte en 768 y 1200, tarjetas que se estiran sin tope
    cols = 1 if vw < 768 else 2 if vw < 1200 else 3
    out["cortes"] = (tarjeta(util, cols), cols, 0, util / 8)
    # C: rejilla intrínseca (auto-fit, minmax(260px, 1fr)) con ancho máximo de página
    cols = grid_columns(min(util, MAX_PAGE - 2 * PAD))
    out["intrinseco"] = (tarjeta(min(util, MAX_PAGE - 2 * PAD), cols), cols, 0, min(util, 65 * 8 / 1) / 8)
    return out


def exp_layout() -> dict:
    anchos = list(range(280, 2561, 8))
    fuera_tarjeta = {"fijo": 0, "cortes": 0, "intrinseco": 0}
    desborda = dict(fuera_tarjeta)
    linea_larga = dict(fuera_tarjeta)
    estados: dict[str, set] = {"fijo": set(), "cortes": set(), "intrinseco": set()}
    for vw in anchos:
        for nombre, (w, cols, scroll, chars) in disenos(vw).items():
            if w < MIN_CARD - 0.5 or w > 480:
                fuera_tarjeta[nombre] += 1
            if scroll > 0:
                desborda[nombre] += 1
            if chars > 75:
                linea_larga[nombre] += 1
            estados[nombre].add(cols)
    # reflujo a 320 px CSS (zoom del 400 % sobre 1280)
    reflujo = {n: ("falla" if disenos(320)[n][2] > 0 else "cumple") for n in ("fijo", "cortes", "intrinseco")}
    # componente que elige su variante: consulta de ventana frente a consulta de contenedor
    errores_vp = errores_cq = pares = 0
    for vw in anchos:
        ranuras = {"principal": vw - 2 * PAD, "dos columnas": (vw - 2 * PAD - GAP) / 2, "barra lateral": 300}
        for nombre, ancho_ranura in ranuras.items():
            if nombre == "barra lateral" and vw < 700:
                continue  # en pantallas estrechas la barra se apila y ocupa el ancho entero
            if nombre == "barra lateral":
                ancho_ranura = 300
            pares += 1
            correcta = "compacta" if ancho_ranura < 400 else "amplia"
            por_ventana = "compacta" if vw < 768 else "amplia"
            if por_ventana != correcta:
                errores_vp += 1
            por_contenedor = "compacta" if ancho_ranura < 400 else "amplia"
            if por_contenedor != correcta:
                errores_cq += 1
    return {
        "experimento": "layout", "anchos_probados": len(anchos), "rango": [anchos[0], anchos[-1]],
        "tarjeta_fuera_de_260_480_px": fuera_tarjeta, "anchos_con_desplazamiento_horizontal": desborda,
        "anchos_con_mas_de_75_caracteres_por_linea": linea_larga,
        "columnas_distintas": {n: sorted(v) for n, v in estados.items()}, "reflujo_320": reflujo,
        "consulta_de_ventana_vs_contenedor": {"pares_ancho_ranura": pares, "errores_ventana": errores_vp, "errores_contenedor": errores_cq},
        "ejemplos": {str(vw): {n: [round(w, 1), c] for n, (w, c, _s, _l) in disenos(vw).items()} for vw in (320, 767, 768, 1199, 1200, 1920)},
    }


# =================================================================== C014 · compilación y empaquetado
def grafo(rng: random.Random, n: int = 400) -> dict:
    """Módulos de una aplicación: cada uno exporta 3-8 funciones con tamaño en bytes e importa de módulos anteriores."""
    mods = []
    for i in range(n):
        exports = [int(rng.lognormvariate(6.6, 0.7)) for _ in range(rng.randint(3, 8))]
        previos = list(range(i))
        imports = {}
        for j in rng.sample(previos, min(len(previos), rng.randint(0, 4))) if previos else []:
            usados = sorted(rng.sample(range(len(mods[j]["exports"])), rng.randint(1, min(3, len(mods[j]["exports"])))))
            imports[j] = usados
        mods.append({"id": i, "exports": exports, "imports": imports})
    return {"mods": mods}


def alcanzables(g: dict, raices: list[int]) -> set[int]:
    vistos, pila = set(), list(raices)
    while pila:
        m = pila.pop()
        if m in vistos:
            continue
        vistos.add(m)
        pila.extend(g["mods"][m]["imports"])
    return vistos


def profundidad(g: dict, raiz: int, memo: dict | None = None) -> int:
    memo = {} if memo is None else memo
    if raiz in memo:
        return memo[raiz]
    hijos = g["mods"][raiz]["imports"]
    memo[raiz] = 1 + max((profundidad(g, h, memo) for h in hijos), default=0)
    return memo[raiz]


def exp_empaquetado() -> dict:
    rng = random.Random(1111)
    g = grafo(rng)
    n = len(g["mods"])
    rutas = {f"ruta{k}": sorted(rng.sample(range(n // 2, n), rng.randint(2, 4))) for k in range(1, 7)}
    # 1. sin empaquetar: cada módulo es una petición y las importaciones se descubren por niveles
    rtt, ancho_banda = 0.080, 10e6 / 8  # 80 ms y 10 Mbit/s (supuestos)
    sin_paquete = {}
    for nombre, raices in rutas.items():
        mods = alcanzables(g, raices)
        bytes_ = sum(sum(g["mods"][m]["exports"]) for m in mods)
        prof = max(profundidad(g, r) for r in raices)
        t_niveles = prof * rtt + bytes_ / ancho_banda
        t_paquete = rtt + bytes_ / ancho_banda
        t_pre = 2 * rtt + bytes_ / ancho_banda  # grafo conocido de antemano: una ronda para descubrir y otra para pedir
        sin_paquete[nombre] = {"modulos": len(mods), "profundidad": prof, "bytes": bytes_,
                               "s_por_niveles": round(t_niveles, 2), "s_con_precarga": round(t_pre, 2), "s_paquete_unico": round(t_paquete, 2)}
    # 2. sacudida de árbol: bytes que quedan en la ruta mayor según formato y marca de efectos secundarios
    mayor = max(rutas, key=lambda r: sin_paquete[r]["bytes"])
    mods = alcanzables(g, rutas[mayor])
    usados = {m: set() for m in mods}
    for m in mods:
        for j, ex in g["mods"][m]["imports"].items():
            usados[j].update(ex)
    for r in rutas[mayor]:
        usados[r].update(range(len(g["mods"][r]["exports"])))
    total = sum(sum(g["mods"][m]["exports"]) for m in mods)
    esm_marcado = sum(sum(g["mods"][m]["exports"][i] for i in usados[m]) for m in mods)
    esm_sin_marca = total  # sin sideEffects:false el módulo importado se conserva entero
    cjs = total  # require() no se analiza por exportación: se conserva el módulo entero
    # biblioteca de utilidades con barril: 300 funciones de ~1,1 KB, la aplicación usa 6
    biblioteca = [int(rng.lognormvariate(6.9, 0.5)) for _ in range(300)]
    usadas = rng.sample(range(300), 6)
    barril = {"cjs_o_sin_marca": sum(biblioteca), "esm_marcado_con_barril": sum(biblioteca[i] for i in usadas),
              "importacion_profunda": sum(biblioteca[i] for i in usadas)}
    # 3. división en fragmentos
    comp = {r: alcanzables(g, rutas[r]) for r in rutas}
    tam = lambda mset: sum(sum(g["mods"][m]["exports"]) for m in mset)
    en_dos_o_mas = {m for m in range(n) if sum(m in comp[r] for r in rutas) >= 2}
    union = set().union(*comp.values())
    primera = {"paquete_unico": tam(union), "por_ruta_con_compartido": tam(comp["ruta1"])}
    visitar_todas_por_ruta = tam(en_dos_o_mas & union) + sum(tam(comp[r] - en_dos_o_mas) for r in rutas)
    division = {"un_paquete": {"primera_visita_bytes": primera["paquete_unico"], "todas_las_rutas_bytes": tam(union), "peticiones_todas": 1},
                "por_ruta": {"primera_visita_bytes": primera["por_ruta_con_compartido"], "todas_las_rutas_bytes": sum(tam(comp[r]) for r in rutas), "peticiones_todas": 6},
                "con_fragmento_compartido": {"primera_visita_bytes": tam(en_dos_o_mas & comp["ruta1"]) + tam(comp["ruta1"] - en_dos_o_mas),
                                             "todas_las_rutas_bytes": visitar_todas_por_ruta, "peticiones_todas": 7}}
    # 4. caché: 50 lanzamientos con 1-3 módulos cambiados; quien vuelve descarga solo lo que cambió de nombre
    importadores = {m: [] for m in range(n)}
    for m in range(n):
        for j in g["mods"][m]["imports"]:
            importadores[j].append(m)

    def cascada(cambiados: set[int]) -> set[int]:
        # el nombre con hash de un módulo cambia si cambia él o alguno de los que importa (la referencia lleva el hash)
        res, pila = set(), list(cambiados)
        while pila:
            m = pila.pop()
            if m in res:
                continue
            res.add(m)
            pila.extend(importadores[m])
        return res

    rng2 = random.Random(2222)
    paquete_total = tam(union)
    s_unico = s_cascada = s_mapa = 0
    for _ in range(50):
        cambios = set(rng2.sample(sorted(union), rng2.randint(1, 3)))
        s_unico += paquete_total
        s_mapa += tam(cambios)
        s_cascada += tam(cascada(cambios) & union)
    cache = {"un_paquete_por_lanzamiento": round(s_unico / 50), "modulos_con_hash_en_el_nombre": round(s_cascada / 50), "con_mapa_de_importaciones": round(s_mapa / 50)}
    return {"experimento": "empaquetado", "modulos": n, "rutas": len(rutas), "ruta_mayor": mayor, "sin_empaquetar": sin_paquete,
            "sacudida_ruta_mayor": {"total": total, "esm_con_marca": esm_marcado, "esm_sin_marca": esm_sin_marca, "cjs": cjs,
                                    "ahorro_pct_esm_marcado": round(100 * (1 - esm_marcado / total), 1)},
            "barril_biblioteca": barril, "division": division, "bytes_por_lanzamiento_de_quien_vuelve": cache,
            "modulos_compartidos_por_2_o_mas_rutas": len(en_dos_o_mas & union)}


# =================================================================== C015 · pruebas de frontend
FONDO, TEXTO = (255, 255, 255), (32, 32, 32)


def luminancia(c: tuple) -> float:
    def f(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])


def contraste(a: tuple, b: tuple) -> float:
    la, lb = sorted((luminancia(a), luminancia(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def construir(mut: str | None, ancho: int = 800) -> dict:
    """Formulario de transferencia como árbol de cajas con estilo calculado y comportamiento."""
    c = {"limite": 1000, "margen": 16, "marca": (0, 90, 180), "texto_ayuda": (96, 96, 96), "tam_boton": 44, "tam_fuente": 16,
         "etiqueta": True, "aria_live": True, "orden_foco": ["monto", "destino", "enviar"], "colapsa": True, "bloquea_envio": True, "descarta_obsoletas": True,
         "valida": True, "redondeo": "centavos"}
    cambios = {"m01_limite_mal": {"limite": 10000}, "m02_envia_invalido": {"valida": False}, "m03_redondeo": {"redondeo": "entero"},
               "m04_sin_etiqueta": {"etiqueta": False}, "m05_bajo_contraste": {"texto_ayuda": (170, 170, 170)}, "m06_sin_aria_live": {"aria_live": False},
               "m07_orden_foco": {"orden_foco": ["enviar", "monto", "destino"]}, "m08_margen": {"margen": 14}, "m09_color_marca": {"marca": (0, 100, 190)},
               "m10_tam_fuente": {"tam_fuente": 15}, "m11_no_colapsa": {"colapsa": False}, "m12_doble_envio": {"bloquea_envio": False},
               "m13_respuesta_obsoleta": {"descarta_obsoletas": False}, "m14_boton_pequeno": {"tam_boton": 20}}
    if mut:
        c.update(cambios[mut])
    c["ancho"] = ancho
    return c


def rasterizar(c: dict, ruido: random.Random | None = None, p_ruido: float = 0.0) -> list[int]:
    """Imagen de 100 x 60 celdas: caja por elemento con su color; el ruido modela el suavizado de bordes entre entornos."""
    escala = 8
    cols, filas = 100, 60
    img = [0] * (cols * filas)
    x0 = 100 // 10 if c["ancho"] < 400 and c["colapsa"] else 6
    ancho_celdas = min(cols - x0 - 2, c["ancho"] // escala if c["colapsa"] else 88)
    y = c["margen"] // 2
    paso = c["margen"] // 2
    cajas = [("monto", 2, 6), ("destino", 3, 6), ("enviar", 4, c["tam_boton"] // 8 + 1)]
    for _nombre, color, alto in cajas:
        for yy in range(y, min(filas, y + alto)):
            for xx in range(x0, min(cols, x0 + (ancho_celdas if color != 4 else ancho_celdas // 2))):
                img[yy * cols + xx] = color + (sum(c["marca"]) // 4 if color == 4 else 0) + (c["tam_fuente"] - 16) * 7
        y += alto + paso
    if ruido and p_ruido:
        bordes = [i for i in range(len(img)) if img[i] != 0 and (img[i - 1] == 0 or img[min(i + 1, len(img) - 1)] == 0 or img[i - cols] == 0)]
        for i in bordes:
            if ruido.random() < p_ruido:
                img[i] = 0
    return img


def diferencia(a: list[int], b: list[int]) -> float:
    return sum(1 for x, y in zip(a, b) if x != y) / len(a)


def enviar_simulado(c: dict, clics: int, rng: random.Random) -> int:
    pendientes = 0
    for _ in range(clics):
        if c["bloquea_envio"] and pendientes:
            continue
        pendientes += 1
    return pendientes


def busqueda_carrera(c: dict, rng: random.Random) -> bool:
    """Dos búsquedas seguidas con latencias aleatorias: devuelve True si la pantalla acaba mostrando la respuesta de la primera."""
    l1, l2 = rng.lognormvariate(math.log(180), 0.6), rng.lognormvariate(math.log(180), 0.6)
    t1, t2 = 0.0 + l1, 40.0 + l2
    if c["descarta_obsoletas"]:
        return False
    return t1 > t2  # la primera llega después y sobrescribe


def suite_componente(c: dict) -> bool:
    """Prueba de componente: consulta por rol, estados y manejadores, con temporizadores falsos (orden de respuesta fijo)."""
    if c["limite"] != 1000 or not c["valida"] or c["redondeo"] != "centavos":
        return True
    if not c["etiqueta"]:
        return True  # consulta por etiqueta fallaría
    if enviar_simulado(c, 2, random.Random(1)) > 1:
        return True
    return False


def suite_accesibilidad(c: dict) -> bool:
    if not c["etiqueta"] or not c["aria_live"]:
        return True
    if contraste(c["texto_ayuda"], FONDO) < 4.5:
        return True
    if c["orden_foco"] != ["monto", "destino", "enviar"]:
        return True
    if c["tam_boton"] < 24:
        return True
    if not c["colapsa"]:
        return True  # reflujo a 320 px: la regla comprueba desplazamiento horizontal
    return False


def suite_visual(c: dict, tolerancia: float) -> bool:
    base = rasterizar(construir(None, c["ancho"]))
    return diferencia(base, rasterizar(c)) > tolerancia


def suite_extremo(c: dict, rng: random.Random, repeticiones: int = 1) -> bool:
    for _ in range(repeticiones):
        if enviar_simulado(c, 2, rng) > 1 or busqueda_carrera(c, rng) or c["limite"] != 1000 or not c["valida"] or c["redondeo"] != "centavos":
            return True
    return False


def arbol(rng: random.Random, n: int = 60) -> dict:
    """Página sintética: n elementos con etiqueta, clase, texto, rol, nombre accesible e identificador de prueba."""
    nodos = [{"id": 0, "tag": "main", "cls": "page", "text": "", "role": "main", "nombre": "", "testid": "root", "hijos": []}]
    for i in range(1, n):
        padre = rng.choice(nodos[: max(1, i)])
        etiqueta = rng.choice(["div", "div", "section", "button", "a", "input", "li", "span"])
        interactivo = etiqueta in ("button", "a", "input")
        texto = f"texto {i}" if etiqueta in ("button", "a", "span", "li") else ""
        nodo = {"id": i, "tag": etiqueta, "cls": f"c{rng.randrange(18)}", "text": texto, "role": {"button": "button", "a": "link", "input": "textbox"}.get(etiqueta, ""),
                "nombre": texto if etiqueta in ("button", "a") else (f"campo {i}" if etiqueta == "input" else ""), "testid": f"t{i}" if interactivo else "", "hijos": []}
        padre["hijos"].append(nodo)
        nodos.append(nodo)
    return nodos[0]


def recorrer(nodo: dict, ruta: str = ""):
    yield nodo, ruta
    for k, h in enumerate(nodo["hijos"]):
        yield from recorrer(h, f"{ruta}/{h['tag']}[{k + 1}]")


def copiar(nodo: dict) -> dict:
    return {**nodo, "hijos": [copiar(h) for h in nodo["hijos"]]}


def refactorizar(raiz: dict, rng: random.Random) -> dict:
    """Cambios típicos de una refactorización: envolver, reordenar, renombrar clases y retocar textos (identidad = campo id)."""
    r = copiar(raiz)
    nodos = [n for n, _ in recorrer(r)]
    for n in nodos:
        if n["hijos"] and rng.random() < 0.15:
            rng.shuffle(n["hijos"])
        if rng.random() < 0.30:
            n["cls"] = n["cls"] + "-v2"
        if n["text"] and rng.random() < 0.10:
            n["text"] += " (nuevo)"
            if n["role"] in ("button", "link"):
                n["nombre"] = n["text"]
    for n in nodos:
        for k, h in enumerate(n["hijos"]):
            if rng.random() < 0.20:
                n["hijos"][k] = {"id": -1, "tag": "div", "cls": "wrap", "text": "", "role": "", "nombre": "", "testid": "", "hijos": [h]}
    return r


def buscar(estrategia: str, sel, lista: list) -> list:
    if estrategia == "ruta_posicional":
        return [n for n, r in lista if r == sel]
    if estrategia == "clase_css":
        return [n for n, _ in lista if n["cls"] == sel]
    if estrategia == "texto_exacto":
        return [n for n, _ in lista if n["text"] == sel]
    if estrategia == "rol_y_nombre":
        return [n for n, _ in lista if (n["role"], n["nombre"]) == sel]
    return [n for n, _ in lista if n["testid"] == sel]


def fragilidad_selectores() -> dict:
    """Solo cuentan los selectores que identificaban un único elemento antes del cambio; los demás se informan como ambiguos."""
    rng = random.Random(31337)
    estrategias = ("ruta_posicional", "clase_css", "texto_exacto", "rol_y_nombre", "id_de_prueba")
    validos = {e: 0 for e in estrategias}
    ambiguos = {e: 0 for e in estrategias}
    rotos = {e: 0 for e in estrategias}
    for _ in range(40):
        antes = arbol(rng)
        despues = refactorizar(antes, rng)
        previo, posterior = list(recorrer(antes)), list(recorrer(despues))
        for nodo, ruta in previo:
            if nodo["id"] == 0 or not nodo["role"]:
                continue  # solo los elementos con los que una prueba interactúa
            sel = {"ruta_posicional": ruta, "clase_css": nodo["cls"], "texto_exacto": nodo["text"], "rol_y_nombre": (nodo["role"], nodo["nombre"]), "id_de_prueba": nodo["testid"]}
            for e in estrategias:
                if (e == "texto_exacto" and not nodo["text"]) or (e == "id_de_prueba" and not nodo["testid"]):
                    continue
                if len(buscar(e, sel[e], previo)) != 1:
                    ambiguos[e] += 1
                    continue
                validos[e] += 1
                hallados = buscar(e, sel[e], posterior)
                if len(hallados) != 1 or hallados[0]["id"] != nodo["id"]:
                    rotos[e] += 1
    return {"selectores_unicos_antes": validos, "ambiguos_antes": ambiguos, "rotos_tras_refactorizar": rotos,
            "rotos_pct": {e: round(100 * rotos[e] / validos[e], 1) if validos[e] else None for e in estrategias}}


def exp_pruebas() -> dict:
    muts = [f"m{i:02d}_" for i in range(1, 15)]
    nombres = sorted(set(k for k in ("m01_limite_mal", "m02_envia_invalido", "m03_redondeo", "m04_sin_etiqueta", "m05_bajo_contraste", "m06_sin_aria_live",
                                    "m07_orden_foco", "m08_margen", "m09_color_marca", "m10_tam_fuente", "m11_no_colapsa", "m12_doble_envio",
                                    "m13_respuesta_obsoleta", "m14_boton_pequeno")))
    assert len(muts) == len(nombres) == 14
    matriz = {}
    for m in nombres:
        c = construir(m, ancho=320 if m == "m11_no_colapsa" else 800)
        # en la prueba visual se compara con la base al mismo ancho
        matriz[m] = {
            "componente": suite_componente(c), "accesibilidad": suite_accesibilidad(c), "visual_1pct": suite_visual(c, 0.01),
            "extremo_1_vez": suite_extremo(c, random.Random(77)), "extremo_20_veces": suite_extremo(c, random.Random(78), 20)}
    resumen = {s: sum(1 for m in nombres if matriz[m][s]) for s in ("componente", "accesibilidad", "visual_1pct", "extremo_1_vez", "extremo_20_veces")}
    union_c_a = sum(1 for m in nombres if matriz[m]["componente"] or matriz[m]["accesibilidad"])
    union_c_a_v = sum(1 for m in nombres if matriz[m]["componente"] or matriz[m]["accesibilidad"] or matriz[m]["visual_1pct"])
    # tasa de captura de la carrera en una ejecución de extremo a extremo
    rng = random.Random(4242)
    c13 = construir("m13_respuesta_obsoleta")
    captura = sum(busqueda_carrera(c13, rng) for _ in range(10000)) / 10000
    # tolerancia visual: falsos positivos con ruido de suavizado y defectos visuales detectados
    base = rasterizar(construir(None))
    tolerancias = [0.0, 0.005, 0.01, 0.02, 0.04, 0.08]
    visuales = ["m08_margen", "m09_color_marca", "m10_tam_fuente", "m14_boton_pequeno"]
    difs = {m: diferencia(base, rasterizar(construir(m))) for m in visuales}
    rng_r = random.Random(5150)
    ruidos = [diferencia(base, rasterizar(construir(None), rng_r, 0.08)) for _ in range(400)]
    barrido = []
    for t in tolerancias:
        fp = sum(1 for d in ruidos if d > t) / len(ruidos)
        det = sum(1 for d in difs.values() if d > t)
        barrido.append({"tolerancia": t, "falsos_positivos_pct": round(100 * fp, 1), "defectos_visuales_detectados_de_4": det})
    # llamadas fijas frente a esperas por condición en el extremo a extremo
    rng_e = random.Random(8080)

    def latencia() -> float:
        base_ = rng_e.lognormvariate(math.log(180), 0.6)
        return base_ + (1500 if rng_e.random() < 0.02 else 0)

    ejec = 20000
    espera_fija = {t: 0 for t in (200, 300, 500, 1000)}
    espera_condicion = 0
    for _ in range(ejec):
        lat = latencia()
        for t in espera_fija:
            if lat > t:
                espera_fija[t] += 1
        if lat > 5000:
            espera_condicion += 1
    selectores = fragilidad_selectores()
    return {"experimento": "pruebas", "defectos": 14, "detectados": resumen, "union_componente_accesibilidad": union_c_a,
            "union_componente_accesibilidad_visual": union_c_a_v, "matriz": matriz,
            "carrera_captura_pct_una_ejecucion": round(100 * captura, 1), "diferencias_visuales_pct": {m: round(100 * d, 2) for m, d in difs.items()},
            "ruido_mediano_pct": round(100 * statistics.median(ruidos), 2), "barrido_tolerancia": barrido,
            "esperas_fijas_fallan_pct": {str(t): round(100 * v / ejec, 2) for t, v in espera_fija.items()},
            "espera_por_condicion_5s_fallan_pct": round(100 * espera_condicion / ejec, 2),
            "selectores": selectores}


# =================================================================== C016 · Web Components y microfrontends
VOCAB = ["btn", "card", "title", "header", "footer", "nav", "list", "item", "row", "col", "icon", "label", "input", "modal", "tab", "badge", "link", "text", "wrapper", "container"]


def exp_microfrontends() -> dict:
    rng = random.Random(1919)
    pesos = [1 / (i + 1) for i in range(len(VOCAB))]
    equipos, nombres_por_equipo = 6, 25
    def nombres_equipo(prefijo: str | None, rng_: random.Random) -> list[str]:
        base = rng_.choices(VOCAB, weights=pesos, k=nombres_por_equipo)
        if prefijo is None:
            return [f"{b}" for b in base]
        if prefijo == "bem":
            return [f"{rng_.choice(['cart','search','profile','orders','help','home'])}__{b}" for b in base]
        return [f"{b}_{rng_.getrandbits(32):08x}" for b in base]  # modulos CSS con hash
    # nombre repetido en 2 o más equipos: qué tantos nombres chocan y qué tantas reglas se mezclan
    resultado = {}
    for esquema, prefijo in (("global_sin_prefijo", None), ("convencion_prefijo", "bem"), ("modulos_css_con_hash", "hash")):
        choques = 0
        veces = 200
        for k in range(veces):
            r = random.Random(100 + k)
            tabla: dict[str, set] = {}
            for e in range(equipos):
                if prefijo == "bem":
                    pref = ["cart", "search", "profile", "orders", "help", "home"][e]
                    nombres = [f"{pref}__{b}" for b in r.choices(VOCAB, weights=pesos, k=nombres_por_equipo)]
                else:
                    nombres = nombres_equipo(prefijo, r)
                for nm in nombres:
                    tabla.setdefault(nm, set()).add(e)
            choques += sum(1 for v in tabla.values() if len(v) > 1)
        resultado[esquema] = round(choques / veces, 1)
    resultado["shadow_dom"] = 0.0
    # costos de composición (supuestos: React 45 KB gz, enrutador 12, biblioteca de interfaz 80, fechas 25, utilidades 30, 6 equipos con 60 KB propios)
    compartidos = {"marco": 45, "enrutador": 12, "interfaz": 80, "fechas": 25, "utilidades": 30}
    propio = 60
    suma_comp = sum(compartidos.values())
    bytes_ = {"monolito_un_paquete": suma_comp + 6 * propio, "federacion_con_compartidos_singleton": suma_comp + 6 * propio,
              "federacion_sin_compartir": 6 * (suma_comp + propio), "iframes": 6 * (suma_comp + propio)}
    # versiones vivas a la vez: cada equipo despliega por su cuenta y quedan varias versiones en producción
    versiones_por_equipo = 3
    total_combinaciones = versiones_por_equipo ** 6

    def cubrir_pares(n_equipos: int, n_versiones: int) -> int:
        pares = {(a, b, va, vb) for a, b in itertools.combinations(range(n_equipos), 2) for va in range(n_versiones) for vb in range(n_versiones)}
        casos = 0
        todos = list(itertools.product(range(n_versiones), repeat=n_equipos))
        rng_c = random.Random(555)
        while pares:
            mejor, mejor_cubre = None, -1
            candidatos = rng_c.sample(todos, min(len(todos), 120))
            for caso in candidatos:
                cubre = sum(1 for (a, b) in itertools.combinations(range(n_equipos), 2) if (a, b, caso[a], caso[b]) in pares)
                if cubre > mejor_cubre:
                    mejor, mejor_cubre = caso, cubre
            for (a, b) in itertools.combinations(range(n_equipos), 2):
                pares.discard((a, b, mejor[a], mejor[b]))
            casos += 1
        return casos

    cubren = {"equipos": 6, "versiones": 3, "combinaciones_completas": total_combinaciones, "casos_para_cubrir_todos_los_pares": cubrir_pares(6, 3)}
    # aislamiento de fallos: seis remotos, cada uno falla con 0,5 % y tiene latencia lognormal; plazo de 800 ms
    rng_f = random.Random(2468)
    cargas = 100000
    dura = {"completa": 0, "en_blanco": 0}
    tiempos_dura, tiempos_aislada = [], []
    aislada = {"completa": 0, "degradada": 0, "en_blanco": 0}
    for _ in range(cargas):
        fallos = [rng_f.random() < 0.005 for _ in range(6)]
        lat = [rng_f.lognormvariate(math.log(150), 0.5) + (2500 if rng_f.random() < 0.01 else 0) for _ in range(6)]
        # dependencia dura: cualquier fallo o plazo superado (sin plazo: espera al más lento) rompe la página
        if any(fallos):
            dura["en_blanco"] += 1
        else:
            dura["completa"] += 1
            tiempos_dura.append(max(lat))
        # límite de error con plazo: lo que falla o tarda más de 800 ms se sustituye por un marcador
        malos = sum(1 for f, l in zip(fallos, lat) if f or l > 800)
        if malos == 0:
            aislada["completa"] += 1
        elif malos < 6:
            aislada["degradada"] += 1
        else:
            aislada["en_blanco"] += 1
        tiempos_aislada.append(max(min(l, 800) for l in lat))

    def p(v, q):
        v = sorted(v)
        return round(v[int(q * (len(v) - 1))], 0)

    return {"experimento": "microfrontends", "choques_de_nombres_de_clase_por_pagina": resultado, "kb_gzip_primera_carga": bytes_,
            "versiones_en_produccion": cubren,
            "aislamiento": {"cargas": cargas, "dependencia_dura": dura, "con_limite_de_error_y_plazo_800ms": aislada,
                            "p95_ms_dependencia_dura": p(tiempos_dura, 0.95), "p95_ms_con_plazo": p(tiempos_aislada, 0.95)}}


if __name__ == "__main__":
    pedido = sys.argv[1] if len(sys.argv) > 1 else "todo"
    corre = {"layout": exp_layout, "empaquetado": exp_empaquetado, "pruebas": exp_pruebas, "microfrontends": exp_microfrontends}
    for nombre, fn in corre.items():
        if pedido in (nombre, "todo"):
            print(json.dumps(fn(), ensure_ascii=False))
