"""Experimentos de las clases SE-P05-C011 a SE-P05-C015 (bloque 05, Fundamentos de programación).

Uso: python scripts/experiments_part05_amp.py {memoria|depuracion|texto|tipos|concurrencia|todo}

Cada experimento escribe una línea JSON con sus supuestos y sus recuentos. Solo usa la biblioteca estándar,
semillas fijas y recuentos (nunca tiempos como resultado), de modo que la salida es idéntica en Windows y en
Ubuntu para la misma versión mayor de CPython. Los datos son sintéticos y los modelos, supuestos del autor.
"""
from __future__ import annotations

import argparse
import asyncio
import copy
import gc
import itertools
import json
import random
import re
import subprocess
import sys
import threading
import unicodedata
import weakref
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Generic, TypeVar, assert_never
from zoneinfo import ZoneInfo


# ======================================================================= C011 · memoria
class Nodo:
    """Objeto con referencia débil posible (las clases normales la admiten)."""

    def __init__(self) -> None:
        self.otro = None


def memoria() -> dict:
    # 1. Aliasing: una matriz n x n creada con multiplicación de lista comparte la fila.
    alias = []
    for n in (2, 4, 8, 16):
        mala = [[0] * n] * n
        buena = [[0] * n for _ in range(n)]
        mala[0][0] = 1
        buena[0][0] = 1
        alias.append({
            "n": n,
            "filas_distintas_mala": len({id(f) for f in mala}),
            "filas_distintas_buena": len({id(f) for f in buena}),
            "celdas_en_1_mala": sum(c for f in mala for c in f),
            "celdas_en_1_buena": sum(c for f in buena for c in f),
        })
    # 2. Ciclo de vida: objetos vivos tras soltar las referencias (recolector cíclico desactivado a propósito).
    gc.disable()
    try:
        N = 1000
        sin_ciclo = [weakref.ref(Nodo()) for _ in range(N)]  # el único dueño desaparece en la propia línea
        vivos_sin_ciclo = sum(1 for r in sin_ciclo if r() is not None)
        con_ciclo = []
        for _ in range(N):
            a, b = Nodo(), Nodo()
            a.otro, b.otro = b, a
            con_ciclo.append(weakref.ref(a))
            del a, b
        vivos_ciclo_antes = sum(1 for r in con_ciclo if r() is not None)
        gc.collect()
        vivos_ciclo_despues = sum(1 for r in con_ciclo if r() is not None)
        # referencia débil: la caché que no retiene
        fuerte, debil = [], []
        for _ in range(N):
            o = Nodo()
            fuerte.append(o)
            debil.append(weakref.ref(o))
            del o
        vivos_con_lista = sum(1 for r in debil if r() is not None)
        fuerte.clear()
        vivos_sin_lista = sum(1 for r in debil if r() is not None)
    finally:
        gc.enable()
    # 3. Copias de registros anidados.
    rng = random.Random(505)
    base = [{"id": i, "pruebas": [rng.randint(1, 9) for _ in range(3)]} for i in range(1000)]
    asignado = base
    superficial = [dict(r) for r in base]
    profunda = copy.deepcopy(base)
    for r in base:
        r["pruebas"].append(99)
    afectados = {
        "asignacion": sum(1 for r in asignado if 99 in r["pruebas"]),
        "copia_superficial": sum(1 for r in superficial if 99 in r["pruebas"]),
        "copia_profunda": sum(1 for r in profunda if 99 in r["pruebas"]),
    }
    # 4. Identidad frente a igualdad: enteros pequeños de CPython (detalle de implementación).
    iguales_e_identicos = [n for n in range(-10, 301) if int(str(n)) is n]
    cadenas = 0
    for n in range(1000):
        a, b = "x" * 40 + str(n), "x" * 40 + str(n)
        cadenas += (a == b) and (a is b)
    return {
        "experimento": "memoria",
        "supuestos": "objetos sintéticos; recolector cíclico desactivado solo durante la medición; identidad de enteros y cadenas es un detalle de CPython",
        "aliasing": alias,
        "ciclo_de_vida": {
            "objetos": N, "vivos_sin_ciclo": vivos_sin_ciclo, "vivos_con_ciclo_antes_de_gc": vivos_ciclo_antes,
            "vivos_con_ciclo_despues_de_gc": vivos_ciclo_despues, "vivos_con_lista_fuerte": vivos_con_lista,
            "vivos_tras_vaciar_la_lista": vivos_sin_lista,
        },
        "copias_afectadas_de_1000": afectados,
        "identidad": {"rango_probado": [-10, 300], "enteros_identicos": len(iguales_e_identicos),
                      "minimo": iguales_e_identicos[0], "maximo": iguales_e_identicos[-1],
                      "cadenas_construidas_identicas_de_1000": cadenas},
    }


# ======================================================================= C012 · depuración
def depuracion() -> dict:
    # 1. Bisección sobre un historial lineal con un único cambio defectuoso.
    filas = []
    for n in (16, 64, 256, 1024, 4096):
        lin_total = bis_total = bis_max = 0
        for p in range(n):  # p = primer commit defectuoso
            lin_total += p + 1
            lo, hi, pasos = 0, n - 1, 0
            while lo < hi:
                mid = (lo + hi) // 2
                pasos += 1
                if mid >= p:
                    hi = mid
                else:
                    lo = mid + 1
            assert lo == p
            bis_total += pasos
            bis_max = max(bis_max, pasos)
        filas.append({"commits": n, "lineal_medio": round(lin_total / n, 2), "lineal_maximo": n,
                      "biseccion_medio": round(bis_total / n, 2), "biseccion_maximo": bis_max})
    # 2. Silenciar frente a fallar rápido en una tubería de cuatro etapas.
    rng = random.Random(505)
    registros, verdad = [], []
    for i in range(2000):
        p = round(rng.random(), 2)
        verdad.append(p)
        tipo = rng.choice(["ok"] * 9 + ["fuera"] * 3 + ["nulo"] * 2 + ["texto"] * 2)
        if tipo == "fuera":
            valor = rng.choice([1.7, -0.2])
        elif tipo == "nulo":
            valor = None
        elif tipo == "texto":
            valor = str(p)
        else:
            valor = p
        registros.append({"id": i, "prob": valor, "tipo": tipo})

    def silencioso(r):  # etapas: leer -> normalizar -> puntuar -> informar, sin comprobar nada
        v = float(r["prob"] or 0)
        v = min(max(v, 0.0), 1.0)
        return round(v, 2)

    def estricto(r):
        v = r["prob"]
        if isinstance(v, str):
            v = float(v)
        if not isinstance(v, float) or not 0.0 <= v <= 1.0:
            raise ValueError(f"prob inválida en registro {r['id']}")
        return round(v, 2)

    silencio_mal = sum(1 for r, t in zip(registros, verdad) if silencioso(r) != t)
    rechazados, estricto_mal = 0, 0
    for r, t in zip(registros, verdad):
        try:
            if estricto(r) != t:
                estricto_mal += 1
        except ValueError:
            rechazados += 1
    invalidos = sum(1 for r in registros if r["tipo"] in ("fuera", "nulo"))
    # 3. assert frente a raise bajo python -O.
    codigo = (
        "def con_assert(x):\n    assert 0 <= x <= 1, 'fuera de rango'\n    return x\n"
        "def con_raise(x):\n    if not 0 <= x <= 1:\n        raise ValueError('fuera de rango')\n    return x\n"
        "m = [-1, 2, 1.5, -0.1, 7, 3]\n"
        "a = r = 0\n"
        "for x in m:\n"
        "    try:\n        con_assert(x)\n    except AssertionError:\n        a += 1\n"
        "    try:\n        con_raise(x)\n    except ValueError:\n        r += 1\n"
        "print(a, r)\n"
    )
    salida = {}
    for nombre, flags in (("normal", []), ("con_O", ["-O"])):
        out = subprocess.run([sys.executable, *flags, "-c", codigo], capture_output=True, text=True, check=True).stdout.split()
        salida[nombre] = {"rechazados_por_assert": int(out[0]), "rechazados_por_raise": int(out[1])}
    return {
        "experimento": "depuracion",
        "supuestos": "historial y registros sintéticos (semilla 505); un único commit defectuoso y fiable; la tubería es un modelo de cuatro etapas",
        "biseccion": filas,
        "tuberia": {"registros": len(registros), "invalidos_reales": invalidos,
                    "silencioso_salidas_erroneas_sin_aviso": silencio_mal,
                    "estricto_rechazados": rechazados, "estricto_salidas_erroneas": estricto_mal},
        "assert_frente_a_raise_6_entradas_invalidas": salida,
    }


# ======================================================================= C013 · texto, regex, fechas
def _llamadas_anidado(n: int) -> int:
    """Pasos de un retroceso ingenuo para (a+)+b sobre 'a'*n (sin 'b'): cada llamada a grupo() es un reparto distinto."""
    cuenta = 0

    def grupo(i: int) -> None:
        nonlocal cuenta
        cuenta += 1
        for j in range(i + 1, n + 1):  # a+ toma i..j
            cuenta += 1  # intenta 'b' en j y falla
            if j < n:
                grupo(j)  # otro grupo (a+) desde j

    grupo(0)
    return cuenta


def _llamadas_plano(n: int) -> int:
    return 2 * n + 1  # a+ consume n, intenta 'b', y retrocede n veces probando 'b' (modelo)


def texto() -> dict:
    # 1. Regex con retroceso exponencial (modelo de recuento de pasos, no tiempo).
    reg = [{"n": n, "pasos_anidado": _llamadas_anidado(n), "pasos_plano": _llamadas_plano(n)} for n in (4, 8, 12, 16, 20)]
    coherente = all(re.fullmatch(r"(a+)+b", "a" * n) is None and re.fullmatch(r"a+b", "a" * n) is None for n in (4, 8, 12))
    # 2. Normalización Unicode.
    palabras = ["canción", "niño", "árbol", "pingüino", "corazón", "médico", "tamaño", "camión", "lección", "avión", "sueño", "añadir"]
    nfc = [unicodedata.normalize("NFC", w) for w in palabras]
    nfd = [unicodedata.normalize("NFD", w) for w in palabras]
    iguales_crudo = sum(1 for a, b in zip(nfc, nfd) if a == b)
    iguales_norm = sum(1 for a, b in zip(nfc, nfd) if unicodedata.normalize("NFC", a) == unicodedata.normalize("NFC", b))
    encontradas_nfd = sum(1 for w, d in zip(nfc, nfd) if w in d)
    encontradas_norm = sum(1 for w, d in zip(nfc, nfd) if w in unicodedata.normalize("NFC", d))
    tokens_norm = len(re.findall(r"\w+", unicodedata.normalize("NFC", " ".join(nfd))))
    tokens_nfc = len(re.findall(r"\w+", " ".join(nfc)))
    tokens_nfd = len(re.findall(r"\w+", " ".join(nfd)))
    puntos_nfc, puntos_nfd = sum(map(len, nfc)), sum(map(len, nfd))
    bytes_nfc, bytes_nfd = sum(len(w.encode("utf-8")) for w in nfc), sum(len(w.encode("utf-8")) for w in nfd)
    mayus = {"straße_upper": "straße".upper(), "straße_casefold_igual_a_strasse": "straße".casefold() == "strasse",
             "straße_lower_igual_a_strasse": "straße".lower() == "strasse"}
    # 3. Fechas y zonas: Europe/Madrid, año 2026 (transiciones del último domingo de marzo y de octubre).
    tz = ZoneInfo("Europe/Madrid")
    utc = timezone.utc

    def clasifica(dia: tuple[int, int, int]) -> dict:
        y, m, d = dia
        cuentas = {"unica": 0, "inexistente": 0, "ambigua": 0}
        for minutos in range(0, 5 * 60, 15):
            h, mi = divmod(minutos, 60)
            a = datetime(y, m, d, h, mi, tzinfo=tz, fold=0)
            b = a.replace(fold=1)
            ida = a.astimezone(utc).astimezone(tz)
            if ida.replace(tzinfo=None) != a.replace(tzinfo=None):
                cuentas["inexistente"] += 1
            elif a.utcoffset() != b.utcoffset():
                cuentas["ambigua"] += 1
            else:
                cuentas["unica"] += 1
        return cuentas

    primavera, otono = clasifica((2026, 3, 29)), clasifica((2026, 10, 25))
    largos = {}
    dia = datetime(2026, 1, 1).date()
    while dia.year == 2026:
        ini = datetime(dia.year, dia.month, dia.day, tzinfo=tz)
        sig = dia + timedelta(days=1)
        fin = datetime(sig.year, sig.month, sig.day, tzinfo=tz)
        horas = (fin.astimezone(utc) - ini.astimezone(utc)) / timedelta(hours=1)
        largos[horas] = largos.get(horas, 0) + 1
        dia = sig
    nuevo = datetime(2026, 3, 28, 12, 0, tzinfo=tz)
    mas_24h = nuevo + timedelta(hours=24)  # aritmética de reloj de pared
    real = (nuevo.astimezone(utc) + timedelta(hours=24)).astimezone(tz)
    try:
        datetime(2026, 1, 1) < datetime(2026, 1, 1, tzinfo=utc)
        comparar = "sin error"
    except TypeError:
        comparar = "TypeError"
    return {
        "experimento": "texto",
        "supuestos": "pasos de retroceso de un modelo del autor (no del motor re); palabras sintéticas; zona Europe/Madrid con la base de zonas del sistema",
        "regex": {"filas": reg, "coincide_con_re_en_las_pruebas": coherente},
        "unicode": {"palabras": len(palabras), "iguales_sin_normalizar": iguales_crudo, "iguales_normalizando": iguales_norm,
                    "encontradas_nfc_dentro_de_nfd": encontradas_nfd, "encontradas_tras_normalizar": encontradas_norm, "tokens_w_nfd_normalizado": tokens_norm, "tokens_w_nfc": tokens_nfc, "tokens_w_nfd": tokens_nfd,
                    "puntos_de_codigo_nfc": puntos_nfc, "puntos_de_codigo_nfd": puntos_nfd, "bytes_utf8_nfc": bytes_nfc,
                    "bytes_utf8_nfd": bytes_nfd, **mayus},
        "fechas": {"noche_2026_03_29_20_horas_locales": primavera, "noche_2026_10_25_20_horas_locales": otono,
                   "duracion_de_los_dias_de_2026": {str(int(k)): v for k, v in sorted(largos.items())},
                   "mas_24h_pared": mas_24h.isoformat(), "mas_24h_reales": real.isoformat(), "naive_menor_que_aware": comparar},
    }


# ======================================================================= C014 · tipos algebraicos y genéricos
@dataclass(frozen=True)
class Creado:
    id: int


@dataclass(frozen=True)
class Pagado:
    id: int
    monto: int


@dataclass(frozen=True)
class Enviado:
    id: int


@dataclass(frozen=True)
class Cancelado:
    id: int


@dataclass(frozen=True)
class Reembolsado:  # variante añadida después
    id: int
    monto: int


Evento = Creado | Pagado | Enviado | Cancelado | Reembolsado
T = TypeVar("T")


class Caja(Generic[T]):
    def __init__(self, valor: T) -> None:
        self.valor = valor


def tipos() -> dict:
    # 1. Estados representables frente a válidos.
    def valido(p, e, d, c):
        return (not c or not (p or e or d)) and (not e or p) and (not d or e)
    combos = list(itertools.product([False, True], repeat=4))
    validos = [c for c in combos if valido(*c)]
    resultado = list(itertools.product([False, True], repeat=3))  # ok, tiene_valor, tiene_error
    res_validos = [c for c in resultado if (c[0] and c[1] and not c[2]) or (not c[0] and not c[1] and c[2])]
    # 2. Exhaustividad al añadir una variante.
    rng = random.Random(505)
    clases = [Creado, Pagado, Enviado, Cancelado, Reembolsado]
    eventos = []
    for i in range(2000):
        k = rng.choice(clases)
        eventos.append(k(i, 10) if k in (Pagado, Reembolsado) else k(i))
    saldo_real = sum(e.monto for e in eventos if isinstance(e, Pagado)) - sum(e.monto for e in eventos if isinstance(e, Reembolsado))

    def con_if(e):  # cadena de if sin variante nueva: devuelve 0 en silencio
        if isinstance(e, Pagado):
            return e.monto
        return 0

    def con_match(e):
        match e:
            case Creado() | Enviado() | Cancelado():
                return 0
            case Pagado(monto=m):
                return m
            case _:
                assert_never(e)

    nuevas = sum(1 for e in eventos if isinstance(e, Reembolsado))
    saldo_if = sum(con_if(e) for e in eventos)
    errores_match, saldo_match = 0, 0
    for e in eventos:
        try:
            saldo_match += con_match(e)
        except AssertionError:
            errores_match += 1
    # 3. Genéricos: se borran en ejecución.
    xs: list[int] = []
    for i in range(1000):
        xs.append(rng.choice([i, str(i)]))  # anotación list[int], valores mezclados
    cadenas = sum(1 for x in xs if isinstance(x, str))
    try:
        isinstance(xs, list[int])  # type: ignore[misc]
        isinstance_ok = "sin error"
    except TypeError:
        isinstance_ok = "TypeError"
    caja = Caja[int]("no es entero")
    return {
        "experimento": "tipos",
        "supuestos": "eventos sintéticos (semilla 505); reglas de pedido del autor; sin verificador estático de tipos en la ejecución",
        "estados": {"banderas": 4, "representables": len(combos), "validos": len(validos),
                    "resultado_ok_valor_error_representables": len(resultado), "resultado_validos": len(res_validos)},
        "exhaustividad": {"eventos": len(eventos), "de_la_variante_nueva": nuevas, "saldo_correcto": saldo_real,
                          "saldo_con_cadena_if": saldo_if, "con_match_errores_ruidosos": errores_match, "con_match_resultados_erroneos_en_silencio": 0},
        "genericos": {"anotados_como_list_int": len(xs), "cadenas_aceptadas_sin_error": cadenas,
                      "isinstance_con_list_int": isinstance_ok, "Caja_int_con_texto_valor": type(caja.valor).__name__},
    }


# ======================================================================= C015 · concurrencia
def _entrelazados(k: int) -> dict:
    """Todos los entrelazados de dos hilos que hacen k incrementos de un contador (leer; escribir)."""
    pasos = 2 * k
    cuenta: dict[int, int] = {}
    total = 0
    for pos in itertools.combinations(range(2 * pasos), pasos):
        quien = [1 if i in pos else 0 for i in range(2 * pasos)]
        mem, pc, reg = 0, [0, 0], [0, 0]
        for h in quien:
            if pc[h] % 2 == 0:
                reg[h] = mem
            else:
                mem = reg[h] + 1
            pc[h] += 1
        cuenta[mem] = cuenta.get(mem, 0) + 1
        total += 1
    return {"incrementos_por_hilo": k, "entrelazados": total, "valor_final_esperado": 2 * k,
            "finales": {str(v): c for v, c in sorted(cuenta.items())}, "correctos": cuenta.get(2 * k, 0)}


def _atomicos(k: int) -> dict:
    total = sum(1 for _ in itertools.combinations(range(2 * k), k))
    return {"incrementos_por_hilo": k, "entrelazados": total, "correctos": total}


def _bloqueos(orden_b: tuple[int, int]) -> dict:
    """Cuenta las ejecuciones maximales de dos hilos que toman dos cerrojos en un orden dado."""
    guion = {0: (0, 1), 1: orden_b}
    resultado = {"completas": 0, "bloqueadas": 0}

    def explora(pc, dueno):
        movibles = []
        for h in (0, 1):
            if pc[h] >= 4:
                continue
            paso = pc[h]
            if paso < 2:
                cerrojo = guion[h][paso]
                if dueno[cerrojo] is None:
                    movibles.append(h)
            else:
                movibles.append(h)
        if not movibles:
            resultado["completas" if pc == [4, 4] else "bloqueadas"] += 1
            return
        for h in movibles:
            nuevo_pc, nuevo_d = list(pc), list(dueno)
            paso = pc[h]
            if paso < 2:
                nuevo_d[guion[h][paso]] = h
            else:
                nuevo_d[guion[h][3 - paso]] = None  # libera en orden inverso al de toma
            nuevo_pc[h] += 1
            explora(nuevo_pc, nuevo_d)

    explora([0, 0], [None, None])
    return resultado


def _con_cerrojo(repeticiones: int = 20) -> int:
    buenos = 0
    for _ in range(repeticiones):
        contador, cerrojo = [0], threading.Lock()

        def trabajo():
            for _ in range(1000):
                with cerrojo:
                    contador[0] += 1
        hilos = [threading.Thread(target=trabajo) for _ in range(8)]
        for h in hilos:
            h.start()
        for h in hilos:
            h.join()
        buenos += contador[0] == 8000
    return buenos


async def _trazas() -> dict:
    def racha(traza):
        mejor = actual = 0
        previo = None
        for t in traza:
            actual = actual + 1 if t == previo else 1
            previo = t
            mejor = max(mejor, actual)
        return mejor

    def cambios(traza):
        return sum(1 for a, b in zip(traza, traza[1:]) if a != b)

    out = {}
    for nombre, cede in (("cede_en_cada_paso", True), ("sin_ceder", False)):
        traza = []

        async def tarea(n):
            for _ in range(4):
                traza.append(n)
                if cede:
                    await asyncio.sleep(0)
        await asyncio.gather(*(tarea(n) for n in "ABC"))
        out[nombre] = {"traza": "".join(traza), "racha_maxima": racha(traza), "cambios_de_tarea": cambios(traza)}

    async def productor_consumidor(maximo: int) -> int:
        q: asyncio.Queue = asyncio.Queue(maxsize=maximo)
        profundidad = 0

        async def prod():
            nonlocal profundidad
            for i in range(10):
                await q.put(i)
                profundidad = max(profundidad, q.qsize())
            await q.put(None)

        async def cons():
            while True:
                x = await q.get()
                await asyncio.sleep(0)
                if x is None:
                    return
        await asyncio.gather(prod(), cons())
        return profundidad
    out["cola_sin_limite_profundidad_maxima"] = await productor_consumidor(0)
    out["cola_con_limite_2_profundidad_maxima"] = await productor_consumidor(2)
    return out


def concurrencia() -> dict:
    return {
        "experimento": "concurrencia",
        "supuestos": "modelo de dos hilos con pasos atómicos leer/escribir enumerados exhaustivamente; cerrojos modelados; hilos y asyncio reales solo para recuentos que no dependen del reloj",
        "sin_cerrojo": [_entrelazados(k) for k in (1, 2, 3)],
        "con_cerrojo_modelo": [_atomicos(k) for k in (1, 2, 3)],
        "cerrojos_orden_opuesto": _bloqueos((1, 0)),
        "cerrojos_mismo_orden": _bloqueos((0, 1)),
        "hilos_reales_con_cerrojo_8x1000_en_20_repeticiones_correctas": _con_cerrojo(),
        "asyncio": asyncio.run(_trazas()),
    }


EXPERIMENTOS = {"memoria": memoria, "depuracion": depuracion, "texto": texto, "tipos": tipos, "concurrencia": concurrencia}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("experimento", choices=[*EXPERIMENTOS, "todo"])
    args = ap.parse_args(argv)
    nombres = list(EXPERIMENTOS) if args.experimento == "todo" else [args.experimento]
    for n in nombres:
        sys.stdout.buffer.write((json.dumps(EXPERIMENTOS[n](), ensure_ascii=True, sort_keys=True) + "\n").encode("ascii"))
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
