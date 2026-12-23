"""Experimentos de las cuatro clases añadidas al bloque 29 (SE-P29-C011 a SE-P29-C014).

Todo es sintético y determinista (semillas fijas) y usa solo la biblioteca estándar: un B+tree y un LSM mínimos con contadores, un registro
de escritura anticipada (WAL) con bytes reales y suma de comprobación, consultas con ``EXPLAIN QUERY PLAN`` de SQLite, series temporales
sintéticas con compresión delta, un índice invertido con SQLite FTS5 y una recuperación a un punto en el tiempo con una copia base y un archivo
de transacciones. No se mide tiempo de reloj: se cuentan páginas, entradas, bytes, comparaciones, filas y transacciones.

Uso: python scripts/experiments_part29_amp.py {almacenamiento|consultas|series|recuperacion|todo}
Imprime una línea JSON por experimento. Los recuentos lógicos son idénticos en cualquier equipo; los «pasos de la máquina virtual» de SQLite
(consultas) dependen de la versión del motor y solo se interpretan como proporciones; los planes (``plan``) también pueden cambiar de versión.
"""
from __future__ import annotations

import bisect
import hashlib
import json
import math
import random
import sqlite3
import struct
import sys
import tempfile
import zlib
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

PAGINA = 4096      # bytes por página
REGISTRO = 100     # bytes por registro de la plataforma (clave de 8 B + valor de 92 B)


def r4(x: float) -> float:
    return round(x, 4)


# =================================================================== C011 · almacenamiento interno
class Nodo:
    __slots__ = ("id", "hoja", "claves", "hijos", "sig")

    def __init__(self, id_: int, hoja: bool) -> None:
        self.id, self.hoja, self.claves, self.hijos, self.sig = id_, hoja, [], [], None


class BArbol:
    """B+tree en memoria: una página es un nodo. Cuenta páginas leídas y modificadas por operación."""

    def __init__(self, hoja_max: int, fanout: int) -> None:
        self.L, self.F, self.n_nodos = hoja_max, fanout, 0
        self.raiz = self._nuevo(True)
        self.divisiones = 0
        self.escrituras_por_op: list[list[int]] = []   # ids de página modificados en cada inserción
        self.lecturas_insercion = 0

    def _nuevo(self, hoja: bool) -> Nodo:
        self.n_nodos += 1
        return Nodo(self.n_nodos, hoja)

    def insertar(self, k: int) -> None:
        camino, n = [], self.raiz
        self.lecturas_insercion += 1
        while not n.hoja:
            i = bisect.bisect_right(n.claves, k)
            camino.append((n, i))
            n = n.hijos[i]
            self.lecturas_insercion += 1
        pos = bisect.bisect_left(n.claves, k)
        if pos < len(n.claves) and n.claves[pos] == k:
            self.escrituras_por_op.append([])
            return
        n.claves.insert(pos, k)
        mod = [n.id]
        if len(n.claves) > self.L:
            mas_a_la_derecha = all(i == len(p.hijos) - 1 for p, i in camino) and pos == len(n.claves) - 1
            mid = len(n.claves) - 1 if mas_a_la_derecha else len(n.claves) // 2
            der = self._nuevo(True)
            der.claves, n.claves = n.claves[mid:], n.claves[:mid]
            der.sig, n.sig = n.sig, der
            self.divisiones += 1
            mod.append(der.id)
            sep, hijo = der.claves[0], der
            while camino:
                p, i = camino.pop()
                p.claves.insert(i, sep)
                p.hijos.insert(i + 1, hijo)
                mod.append(p.id)
                if len(p.hijos) <= self.F:
                    break
                m = len(p.claves) // 2
                nuevo = self._nuevo(False)
                sep = p.claves[m]
                nuevo.claves, nuevo.hijos = p.claves[m + 1:], p.hijos[m + 1:]
                p.claves, p.hijos = p.claves[:m], p.hijos[:m + 1]
                self.divisiones += 1
                mod.append(nuevo.id)
                hijo = nuevo
            else:
                nueva_raiz = self._nuevo(False)
                nueva_raiz.claves, nueva_raiz.hijos = [sep], [self.raiz, hijo]
                self.raiz = nueva_raiz
                mod.append(nueva_raiz.id)
        self.escrituras_por_op.append(mod)

    def altura(self) -> int:
        h, n = 1, self.raiz
        while not n.hoja:
            n, h = n.hijos[0], h + 1
        return h

    def buscar(self, k: int) -> tuple[bool, int]:
        n, lect = self.raiz, 1
        while not n.hoja:
            n = n.hijos[bisect.bisect_right(n.claves, k)]
            lect += 1
        i = bisect.bisect_left(n.claves, k)
        return (i < len(n.claves) and n.claves[i] == k), lect

    def rango(self, inicio: int, cuantas: int) -> tuple[int, int]:
        """Devuelve (claves recorridas, páginas leídas) para ``cuantas`` claves consecutivas desde ``inicio``."""
        n, lect = self.raiz, 1
        while not n.hoja:
            n = n.hijos[bisect.bisect_right(n.claves, inicio)]
            lect += 1
        i, vistas = bisect.bisect_left(n.claves, inicio), 0
        while vistas < cuantas and n is not None:
            vistas += len(n.claves) - i
            i = 0
            n = n.sig
            if vistas < cuantas and n is not None:
                lect += 1
        return min(vistas, cuantas), lect

    def hojas(self) -> int:
        n = self.raiz
        while not n.hoja:
            n = n.hijos[0]
        c = 0
        while n is not None:
            c, n = c + 1, n.sig
        return c


def escrituras_con_punto_de_control(ops: list[list[int]], cada: int) -> int:
    """Páginas escritas si las páginas sucias se vuelcan cada ``cada`` operaciones (una vez por página y ventana)."""
    total = 0
    for i in range(0, len(ops), cada):
        sucias: set[int] = set()
        for m in ops[i:i + cada]:
            sucias.update(m)
        total += len(sucias)
    return total


def exp_btree() -> dict:
    n = 50_000
    hoja_max, fanout = PAGINA // REGISTRO, PAGINA // 16        # 40 registros por hoja, 256 hijos por nodo interno
    rng = random.Random(2911)
    aleatorias = rng.sample(range(10 * n), n)
    ordenes = {"aleatorio": aleatorias, "creciente": list(range(n))}
    res = {}
    for nombre, claves in ordenes.items():
        t = BArbol(hoja_max, fanout)
        for k in claves:
            t.insertar(k)
        hojas = t.hojas()
        sin_cache = sum(len(m) for m in t.escrituras_por_op)
        res[nombre] = {
            "altura": t.altura(), "hojas": hojas, "paginas": t.n_nodos, "divisiones": t.divisiones,
            "ocupacion_hojas": r4(n / (hojas * hoja_max)),
            "lecturas_por_insercion": r4(t.lecturas_insercion / n),
            "paginas_escritas_por_insercion": r4(sin_cache / n),
            "bytes_escritos_por_byte_de_usuario": r4(sin_cache * PAGINA / (n * REGISTRO)),
            "con_punto_de_control": {str(c): r4(escrituras_con_punto_de_control(t.escrituras_por_op, c) * PAGINA / (n * REGISTRO))
                                     for c in (1, 100, 1000, 10000)},
        }
        if nombre == "aleatorio":
            ok = sum(1 for k in rng.sample(claves, 1000) if t.buscar(k)[0])
            ausentes = sum(1 for k in range(1, 1001) if t.buscar(10 * n + k)[0])
            res[nombre]["busquedas_1000_encontradas"] = ok
            res[nombre]["busquedas_ausentes_encontradas"] = ausentes
            res[nombre]["paginas_por_busqueda"] = t.buscar(claves[0])[1]
            ordenadas = sorted(claves)
            res[nombre]["rango_1000_claves"] = dict(zip(("claves", "paginas"), t.rango(ordenadas[20_000], 1000)))
            res[nombre]["rango_en_filas_sueltas_paginas"] = 1000 * t.altura()
    alturas = {}
    for f in (4, 16, 64, 256, 1024):
        t = BArbol(hoja_max, f)
        for k in rng.sample(range(10 * n), n):
            t.insertar(k)
        alturas[str(f)] = t.altura()
    return {"experimento": "btree", "paginas_de": PAGINA, "registro": REGISTRO, "hoja_max": hoja_max, "fanout": fanout, "n": n,
            "resultados": res, "altura_segun_fanout_n50000": alturas}


# ---- LSM
class Bloom:
    def __init__(self, n: int) -> None:
        self.m = max(64, 10 * n)
        self.bits = bytearray((self.m + 7) // 8)

    def _pos(self, k: int):
        d = hashlib.blake2b(k.to_bytes(8, "big"), digest_size=16).digest()
        h1, h2 = int.from_bytes(d[:8], "big"), int.from_bytes(d[8:], "big") | 1
        return [(h1 + i * h2) % self.m for i in range(7)]

    def add(self, k: int) -> None:
        for p in self._pos(k):
            self.bits[p >> 3] |= 1 << (p & 7)

    def maybe(self, k: int) -> bool:
        return all(self.bits[p >> 3] >> (p & 7) & 1 for p in self._pos(k))


class Corrida:
    def __init__(self, claves: list[int], vals: list[int]) -> None:
        self.claves, self.vals = claves, vals
        self.bloom = Bloom(len(claves))
        for k in claves:
            self.bloom.add(k)

    def __len__(self) -> int:
        return len(self.claves)

    def get(self, k: int):
        i = bisect.bisect_left(self.claves, k)
        return self.vals[i] if i < len(self.claves) and self.claves[i] == k else None


def mezclar(corridas_de_la_mas_vieja_a_la_nueva: list[Corrida]) -> Corrida:
    d: dict[int, int] = {}
    for c in corridas_de_la_mas_vieja_a_la_nueva:
        d.update(zip(c.claves, c.vals))
    ks = sorted(d)
    return Corrida(ks, [d[k] for k in ks])


class LSM:
    def __init__(self, memtabla: int, politica: str, t: int = 4, r: int = 10) -> None:
        self.M, self.politica, self.T, self.R = memtabla, politica, t, r
        self.mem: dict[int, int] = {}
        self.niveles: list[list[Corrida]] = []      # cada nivel: corridas de la más vieja a la más nueva
        self.escritas = 0
        self.compactaciones = 0
        self.puts = 0

    def put(self, k: int, v: int) -> None:
        self.puts += 1
        self.mem[k] = v
        if len(self.mem) >= self.M:
            self.volcar()

    def volcar(self) -> None:
        if not self.mem:
            return
        ks = sorted(self.mem)
        nueva = Corrida(ks, [self.mem[k] for k in ks])
        self.mem = {}
        self.escritas += len(nueva)
        if not self.niveles:
            self.niveles.append([])
        if self.politica == "escalonada":
            self.niveles[0].append(nueva)
            i = 0
            while len(self.niveles[i]) >= self.T:
                m = mezclar(self.niveles[i])
                self.escritas += len(m)
                self.compactaciones += 1
                self.niveles[i] = []
                if i + 1 == len(self.niveles):
                    self.niveles.append([])
                self.niveles[i + 1].append(m)
                i += 1
        else:  # niveles: una sola corrida por nivel, capacidad M*R^(i+1)
            self.escritas -= len(nueva)           # el volcado se cuenta al mezclar con el nivel 0
            actual, i = nueva, 0
            while True:
                if i == len(self.niveles):
                    self.niveles.append([])
                if self.niveles[i]:
                    actual = mezclar([self.niveles[i][0], actual])
                    self.compactaciones += 1
                self.escritas += len(actual)
                if len(actual) > self.M * self.R ** (i + 1):
                    self.niveles[i] = []
                    actual, i = actual, i + 1
                    continue
                self.niveles[i] = [actual]
                break

    def corridas_nueva_a_vieja(self) -> list[Corrida]:
        return [c for nivel in self.niveles for c in reversed(nivel)]


def pasos_busqueda(runs: list[Corrida], k: int, usar_bloom: bool) -> tuple[int, int, int, bool]:
    """(corridas consultadas, comparaciones, falsos positivos del filtro, encontrada)."""
    consultadas = comps = falsos = 0
    for c in runs:
        if usar_bloom and not c.bloom.maybe(k):
            continue
        consultadas += 1
        comps += max(1, math.ceil(math.log2(len(c) + 1)))
        if c.get(k) is not None:
            return consultadas, comps, falsos, True
        falsos += 1
    return consultadas, comps, falsos, False


def exp_lsm() -> dict:
    puts, espacio, memtabla = 50_000, 25_000, 1000
    rng = random.Random(2912)
    claves = [rng.randrange(espacio) for _ in range(puts)]
    out = {}
    for politica in ("escalonada", "por_niveles"):
        lsm = LSM(memtabla, politica)
        for i, k in enumerate(claves):
            lsm.put(k, i)
        lsm.volcar()
        runs = lsm.corridas_nueva_a_vieja()
        vivas = sorted(set(claves))
        r2 = random.Random(2913)
        presentes = r2.sample(vivas, 2000)
        ausentes = [espacio + 1 + j for j in range(2000)]
        for nombre, lote in (("presentes", presentes), ("ausentes", ausentes)):
            for bloom in (False, True):
                cons = comps = falsos = hallados = 0
                for k in lote:
                    c, m, f, ok = pasos_busqueda(runs, k, bloom)
                    cons, comps, falsos, hallados = cons + c, comps + m, falsos + f, hallados + ok
                out.setdefault(politica, {})[f"{nombre}_{'con' if bloom else 'sin'}_filtro"] = {
                    "corridas_por_busqueda": r4(cons / len(lote)), "comparaciones_por_busqueda": r4(comps / len(lote)),
                    "falsos_positivos_por_busqueda": r4(falsos / len(lote)), "encontradas": hallados}
        # corrección: cada clave presente devuelve su último valor
        ultimo = {}
        for i, k in enumerate(claves):
            ultimo[k] = i
        correctos = sum(1 for k in presentes if next(c.get(k) for c in runs if c.get(k) is not None) == ultimo[k])
        out[politica].update({
            "amplificacion_de_escritura": r4(lsm.escritas / puts), "con_wal": r4((lsm.escritas + puts) / puts),
            "compactaciones": lsm.compactaciones, "corridas": len(runs), "niveles": len(lsm.niveles),
            "entradas_guardadas": sum(len(c) for c in runs), "claves_vivas": len(vivas),
            "amplificacion_de_espacio": r4(sum(len(c) for c in runs) / len(vivas)),
            "lecturas_correctas_de_2000": correctos,
            "bytes_filtro_por_clave": r4(sum(len(c.bloom.bits) for c in runs) / sum(len(c) for c in runs))})
    return {"experimento": "lsm", "puts": puts, "espacio_de_claves": espacio, "memtabla": memtabla, "bits_por_clave_del_filtro": 10,
            "hashes": 7, "escalonada_t": 4, "por_niveles_r": 10, "resultados": out}


# ---- WAL
def registro_wal(lsn: int) -> bytes:
    cuerpo = f"{lsn:08d}".encode() + bytes([65 + lsn % 26]) * 92
    return struct.pack("<II", len(cuerpo), zlib.crc32(cuerpo)) + cuerpo


def leer_wal(datos: bytes) -> tuple[list[int], str]:
    pos, lsns = 0, []
    while True:
        if pos == len(datos):
            return lsns, "fin"
        if pos + 8 > len(datos):
            return lsns, "cabecera_cortada"
        largo, crc = struct.unpack_from("<II", datos, pos)
        cuerpo = datos[pos + 8: pos + 8 + largo]
        if len(cuerpo) < largo:
            return lsns, "registro_cortado"
        if zlib.crc32(cuerpo) != crc:
            return lsns, "suma_incorrecta"
        lsns.append(int(cuerpo[:8]))
        pos += 8 + largo


def exp_wal() -> dict:
    commits, choques = 2000, 200
    rng = random.Random(2914)
    registros = [registro_wal(i) for i in range(commits)]
    desplaz = [0]
    for r in registros:
        desplaz.append(desplaz[-1] + len(r))
    res = {}
    politicas = {"sin_wal": None, "fsync_cada_commit": 1, "fsync_cada_10": 10, "fsync_cada_100": 100}
    for nombre, k in politicas.items():
        perdidas, perdidas_tras_ack_fsync, retraso, prefijos_ok = [], [], [], 0
        for _ in range(choques):
            punto = rng.randrange(1, commits)          # commits apendizados antes de la caída
            if k is None:
                perdidas.append(punto % 1000)            # la memtabla de 1 000 entradas (acks inmediatos) se pierde entera
                perdidas_tras_ack_fsync.append(0)
                prefijos_ok += 1
                continue
            duros = (punto // k) * k                    # commits cuyo fsync ya ocurrió
            escrito, durable = desplaz[punto], desplaz[duros]
            corte = rng.randrange(durable, escrito + 1)  # el SO pudo vaciar parte de lo no sincronizado
            lsns, _ = leer_wal(b"".join(registros)[:corte])
            prefijos_ok += lsns == list(range(len(lsns)))
            perdidas.append(punto - len(lsns))           # acks al apendizar: lo confirmado y no recuperado
            perdidas_tras_ack_fsync.append(max(0, duros - len(lsns)))
            retraso.append(punto - duros)
        res[nombre] = {"fsync_totales": 0 if k is None else commits // k,
                       "perdidas_con_ack_al_apendizar_media": r4(sum(perdidas) / choques), "perdidas_con_ack_al_apendizar_max": max(perdidas),
                       "perdidas_con_ack_tras_fsync_max": max(perdidas_tras_ack_fsync),
                       "espera_maxima_del_ack_en_commits": 0 if k is None else k - 1,
                       "recuperaciones_con_prefijo_valido": prefijos_ok}
    # corrupción en medio: la recuperación se detiene en el primer registro inválido
    datos = bytearray(b"".join(registros))
    pos = desplaz[1200] + 20
    datos[pos] ^= 0xFF
    lsns, motivo = leer_wal(bytes(datos))
    corrupto = {"registros_recuperados": len(lsns), "motivo_de_parada": motivo, "registros_validos_posteriores_ignorados": commits - 1201}
    return {"experimento": "wal", "commits": commits, "registro_bytes": len(registros[0]), "caidas_simuladas": choques,
            "politicas": res, "corrupcion_en_el_registro_1200": corrupto}


def exp_wal_sqlite() -> dict:
    """Marcos reales que escribe el WAL de SQLite: depende de la versión del motor; solo la proporción es transferible."""
    out = {"sqlite": sqlite3.sqlite_version}
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        for nombre, una_transaccion in (("1000_commits", False), ("1_commit", True)):
            ruta = str(Path(d) / f"{nombre}.db")
            con = sqlite3.connect(ruta, isolation_level=None)
            con.execute("PRAGMA journal_mode=WAL")
            con.execute("PRAGMA wal_autocheckpoint=0")
            con.execute("PRAGMA synchronous=OFF")
            con.execute("CREATE TABLE t(id INTEGER PRIMARY KEY, v TEXT)")
            con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
            if una_transaccion:
                con.execute("BEGIN")
            for i in range(1000):
                con.execute("INSERT INTO t(v) VALUES (?)", ("x" * 90,))
            if una_transaccion:
                con.execute("COMMIT")
            busy, log, ck = con.execute("PRAGMA wal_checkpoint(PASSIVE)").fetchone()
            out[nombre] = {"marcos_en_el_wal": log, "bytes_de_pagina": con.execute("PRAGMA page_size").fetchone()[0],
                           "paginas_de_la_base_tras_el_punto_de_control": con.execute("PRAGMA page_count").fetchone()[0],
                           "marcos_vueltos_a_la_base": ck}
            con.close()
    return out


def exp_almacenamiento() -> list[dict]:
    return [exp_btree(), exp_lsm(), exp_wal(), {"experimento": "wal_sqlite", **exp_wal_sqlite()}]


# =================================================================== C012 · consultas y planes
def pasos(con: sqlite3.Connection, sql: str, params=()) -> tuple[int, list]:
    n = [0]

    def h() -> int:
        n[0] += 1
        return 0
    con.set_progress_handler(h, 1)
    filas = con.execute(sql, params).fetchall()
    con.set_progress_handler(None, 1)
    return n[0], filas


def plan(con: sqlite3.Connection, sql: str, params=()) -> str:
    return " | ".join(r[3] for r in con.execute("EXPLAIN QUERY PLAN " + sql, params).fetchall())


def base_consultas() -> sqlite3.Connection:
    rng = random.Random(2921)
    con = sqlite3.connect(":memory:")
    con.executescript("""
        CREATE TABLE estudiantes(id INTEGER PRIMARY KEY, grupo TEXT NOT NULL);
        CREATE TABLE entregas(id INTEGER PRIMARY KEY, estudiante_id INTEGER NOT NULL, curso TEXT NOT NULL, estado TEXT NOT NULL,
                              nota INTEGER NOT NULL, dia INTEGER NOT NULL);
    """)
    con.executemany("INSERT INTO estudiantes VALUES (?,?)", [(i, f"G{i % 50}") for i in range(1, 5001)])
    areas = ["MAT", "LEN", "FIS", "HIS", "ART"]
    estados = ["enviada"] * 900 + ["revisada"] * 95 + ["anulada"] * 5
    filas = [(i, rng.randint(1, 5000), f"{rng.choice(areas)}{rng.randint(100, 149)}", rng.choice(estados), rng.randint(0, 70),
              rng.randint(1, 180)) for i in range(1, 50_001)]
    con.executemany("INSERT INTO entregas VALUES (?,?,?,?,?,?)", filas)
    con.commit()
    return con


def unir_tres_algoritmos(con: sqlite3.Connection) -> dict:
    r_ = [i for (i,) in con.execute("SELECT id FROM estudiantes WHERE grupo='G7'")]
    s_ = [e for (e,) in con.execute("SELECT estudiante_id FROM entregas ORDER BY id")]
    # bucles anidados
    comp, coincide = 0, 0
    for a in r_:
        for b in s_:
            comp += 1
            coincide += a == b
    # con índice (búsqueda binaria en una lista ordenada de pares)
    orden = sorted(s_)
    comp_ix, coincide_ix = 0, 0
    for a in r_:
        comp_ix += max(1, math.ceil(math.log2(len(orden) + 1)))
        lo, hi = bisect.bisect_left(orden, a), bisect.bisect_right(orden, a)
        coincide_ix += hi - lo
        comp_ix += hi - lo
    # tabla hash: construir con la tabla pequeña y sondear con la grande
    tabla = {a: 1 for a in r_}
    sondeos, coincide_h = 0, 0
    for b in s_:
        sondeos += 1
        coincide_h += b in tabla
    return {"filas_pequena": len(r_), "filas_grande": len(s_), "coincidencias": [coincide, coincide_ix, coincide_h],
            "bucles_anidados_comparaciones": comp, "bucle_con_indice_comparaciones": comp_ix, "tabla_hash_operaciones": len(r_) + sondeos}


def exp_consultas() -> list[dict]:
    salida = []

    def fila(con: sqlite3.Connection, nombre: str, sql: str, params=()) -> dict:
        n, filas = pasos(con, sql, params)
        return {"consulta": nombre, "plan": plan(con, sql, params), "pasos": n, "resultado": filas[0][0] if len(filas) == 1 else len(filas)}

    # 1. predicados que anulan el índice
    con = base_consultas()
    con.execute("CREATE INDEX ix_est ON entregas(estudiante_id)")
    con.execute("CREATE INDEX ix_curso ON entregas(curso)")
    q = [("estudiante_id = 1234", "SELECT count(*) FROM entregas WHERE estudiante_id = 1234"),
         ("estudiante_id + 0 = 1234", "SELECT count(*) FROM entregas WHERE estudiante_id + 0 = 1234"),
         ("CAST(estudiante_id AS TEXT) = '1234'", "SELECT count(*) FROM entregas WHERE CAST(estudiante_id AS TEXT) = '1234'"),
         ("substr(curso,1,3) = 'MAT'", "SELECT count(*) FROM entregas WHERE substr(curso,1,3) = 'MAT'"),
         ("curso LIKE 'MAT%'", "SELECT count(*) FROM entregas WHERE curso LIKE 'MAT%'"),
         ("curso >= 'MAT' AND curso < 'MAU'", "SELECT count(*) FROM entregas WHERE curso >= 'MAT' AND curso < 'MAU'")]
    salida.append({"experimento": "sargable", "sqlite": sqlite3.sqlite_version, "filas": 50000, "filas_por_consulta": [fila(con, *x) for x in q]})

    # 2. estadísticas y sesgo
    con = base_consultas()
    con.execute("CREATE INDEX ix_estado ON entregas(estado)")
    consultas = [("estado = 'enviada' (90 %)", "SELECT sum(nota) FROM entregas WHERE estado = 'enviada'"),
                 ("estado = 'anulada' (0,5 %)", "SELECT sum(nota) FROM entregas WHERE estado = 'anulada'")]
    antes = [fila(con, *c) for c in consultas]
    con.execute("ANALYZE")
    despues = [fila(con, *c) for c in consultas]
    forzadas = [fila(con, "enviada sin usar el índice", "SELECT sum(nota) FROM entregas NOT INDEXED WHERE estado = 'enviada'"),
                fila(con, "anulada sin usar el índice", "SELECT sum(nota) FROM entregas NOT INDEXED WHERE estado = 'anulada'")]
    stat = con.execute("SELECT stat FROM sqlite_stat1 WHERE idx='ix_estado'").fetchone()[0]
    salida.append({"experimento": "estadisticas", "sqlite": sqlite3.sqlite_version, "sin_analyze": antes, "con_analyze": despues,
                   "sin_usar_el_indice": forzadas, "sqlite_stat1_de_ix_estado": stat,
                   "filas_por_estado": dict(con.execute("SELECT estado, count(*) FROM entregas GROUP BY estado"))})

    # 3. índice que cubre
    con = base_consultas()
    con.execute("CREATE INDEX ix_curso ON entregas(curso)")
    sql = "SELECT estudiante_id, nota FROM entregas WHERE curso = 'MAT120'"
    cub = [{"indice": "ix_curso(curso)", **fila(con, "consulta", sql)}]
    con.execute("DROP INDEX ix_curso")
    con.execute("CREATE INDEX ix_cubre ON entregas(curso, estudiante_id, nota)")
    cub.append({"indice": "ix_cubre(curso, estudiante_id, nota)", **fila(con, "consulta", sql)})
    salida.append({"experimento": "cobertura", "sqlite": sqlite3.sqlite_version, "variantes": cub})

    # 4. paginación sobre las entregas revisadas
    con = base_consultas()
    con.execute("CREATE INDEX ix_estado_id ON entregas(estado, id)")
    pag, por_pagina = [], 20
    for p in (1, 10, 100, 200):
        sql_o = f"SELECT id, nota FROM entregas WHERE estado='revisada' ORDER BY id LIMIT {por_pagina} OFFSET {(p - 1) * por_pagina}"  # nosec B608 - enteros calculados por el propio experimento, sin entrada externa
        no, fo = pasos(con, sql_o)
        ultimo = con.execute(f"SELECT id FROM entregas WHERE estado='revisada' ORDER BY id LIMIT 1 OFFSET {(p - 1) * por_pagina - 1}").fetchone()[0] if p > 1 else 0  # nosec B608 - enteros calculados por el propio experimento, sin entrada externa
        sql_k = f"SELECT id, nota FROM entregas WHERE estado='revisada' AND id > {ultimo} ORDER BY id LIMIT {por_pagina}"  # nosec B608 - enteros calculados por el propio experimento, sin entrada externa
        nk, fk = pasos(con, sql_k)
        pag.append({"pagina": p, "pasos_offset": no, "pasos_keyset": nk, "mismas_filas": fo == fk})
    salida.append({"experimento": "paginacion", "sqlite": sqlite3.sqlite_version, "por_pagina": por_pagina, "filas_revisadas": 4781, "paginas": pag,
                   "plan_offset": plan(con, "SELECT id FROM entregas WHERE estado='revisada' ORDER BY id LIMIT 20 OFFSET 2000"),
                   "plan_keyset": plan(con, "SELECT id FROM entregas WHERE estado='revisada' AND id > 2000 ORDER BY id LIMIT 20")})

    # 5. uniones: SQLite y tres algoritmos contados en Python
    con = base_consultas()
    uni = "SELECT count(*) FROM estudiantes e JOIN entregas g ON g.estudiante_id = e.id WHERE e.grupo = 'G7'"
    sin = fila(con, "unión sin índice en entregas.estudiante_id", uni)
    con.execute("CREATE INDEX ix_est ON entregas(estudiante_id)")
    con_ix = fila(con, "unión con índice", uni)
    salida.append({"experimento": "uniones", "sqlite": sqlite3.sqlite_version, "sqlite_sin_indice": sin, "sqlite_con_indice": con_ix,
                   "algoritmos": unir_tres_algoritmos(con)})
    return salida


# =================================================================== C013 · series temporales y búsqueda
def zz(n: int) -> int:
    return n << 1 if n >= 0 else ((-n) << 1) - 1


def unzz(z: int) -> int:
    return z >> 1 if z % 2 == 0 else -((z + 1) >> 1)


def varint(n: int) -> bytes:
    out = bytearray()
    while True:
        b, n = n & 0x7F, n >> 7
        out.append(b | 0x80 if n else b)
        if not n:
            return bytes(out)


def leer_varints(datos: bytes) -> list[int]:
    out, cur, sh = [], 0, 0
    for b in datos:
        cur |= (b & 0x7F) << sh
        if b & 0x80:
            sh += 7
        else:
            out.append(cur)
            cur, sh = 0, 0
    return out


def bits_ts(ts: list[int]) -> str:
    s = format(ts[0], "064b") + format(zz(ts[1] - ts[0]), "032b")
    prev_d = ts[1] - ts[0]
    for a, b in zip(ts[1:], ts[2:]):
        d = b - a
        dod = d - prev_d
        prev_d = d
        if dod == 0:
            s += "0"
        elif -63 <= dod <= 64:
            s += "10" + format(dod + 63, "07b")
        elif -255 <= dod <= 256:
            s += "110" + format(dod + 255, "09b")
        elif -2047 <= dod <= 2048:
            s += "1110" + format(dod + 2047, "012b")
        else:
            s += "1111" + format(zz(dod), "032b")
    return s


def leer_ts(s: str, n: int) -> list[int]:
    ts = [int(s[:64], 2)]
    d = unzz(int(s[64:96], 2))
    ts.append(ts[0] + d)
    pos = 96
    while len(ts) < n:
        if s[pos] == "0":
            dod, pos = 0, pos + 1
        elif s[pos:pos + 2] == "10":
            dod, pos = int(s[pos + 2:pos + 9], 2) - 63, pos + 9
        elif s[pos:pos + 3] == "110":
            dod, pos = int(s[pos + 3:pos + 12], 2) - 255, pos + 12
        elif s[pos:pos + 4] == "1110":
            dod, pos = int(s[pos + 4:pos + 16], 2) - 2047, pos + 16
        else:
            dod, pos = unzz(int(s[pos + 4:pos + 36], 2)), pos + 36
        d += dod
        ts.append(ts[-1] + d)
    return ts


def serie(tipo: str, n: int, rng: random.Random) -> tuple[list[int], list[int]]:
    t, ts = 1_800_000_000, []
    for i in range(n):
        if tipo == "irregular":
            ts.append(t + 10 * i + rng.randint(-3, 3))
        else:
            ts.append(t + 10 * i)
    if tipo != "irregular":                      # 1 % de muestras ausentes: huecos en los tiempos
        ts = [x for x in ts if rng.random() > 0.01]
    v, vals = 0, []
    for i in range(len(ts)):
        if tipo == "contador":
            v += rng.choice([0, 1, 1, 2, 3])
        elif tipo in ("medidor", "irregular"):
            base = 200 + abs((i % 1440) - 720) // 6
            v = base + rng.randint(-15, 15)
        else:
            v = rng.randint(0, 10 ** 6)
        vals.append(v)
    return ts, vals


def exp_compresion() -> dict:
    rng = random.Random(2931)
    res = {}
    for tipo in ("contador", "medidor", "irregular", "aleatorio"):
        ts, vals = serie(tipo, 10_000, rng)
        n = len(ts)
        bt = bits_ts(ts)
        bytes_ts_dod = (len(bt) + 7) // 8
        vd = b"".join(varint(zz(b - a)) for a, b in zip([0] + vals, vals))
        vv = leer_varints(vd)
        recuperados, v_ = [], 0
        for z in vv:
            v_ += unzz(z)
            recuperados.append(v_)
        ida_y_vuelta = leer_ts(bt, n) == ts and recuperados == vals
        td = b"".join(varint(zz(b - a)) for a, b in zip([0] + ts, ts))
        res[tipo] = {"puntos": n, "crudo_bytes_por_punto": 16.0,
                     "delta_varint_bytes_por_punto": r4((len(td) + len(vd)) / n),
                     "delta_de_delta_bits_mas_valores_delta": r4((bytes_ts_dod + len(vd)) / n),
                     "bytes_por_punto_solo_tiempo": r4(bytes_ts_dod / n), "bytes_por_punto_solo_valor": r4(len(vd) / n),
                     "ida_y_vuelta_exacta": ida_y_vuelta}
    return {"experimento": "compresion", "semilla": 2931, "series": res}


def exp_cardinalidad() -> dict:
    rng = random.Random(2932)
    eventos = [(rng.randrange(20), rng.randrange(50), rng.choice([200] * 8 + [404, 500]), rng.randrange(4), rng.randrange(5000))
               for _ in range(100_000)]
    # (endpoint, curso, estado, método, estudiante)
    juegos = {"endpoint": (0,), "endpoint+estado": (0, 2), "endpoint+curso+estado": (0, 1, 2),
              "endpoint+curso+estado+método": (0, 1, 2, 3), "…+estudiante": (0, 1, 2, 3, 4)}
    teorico = {"endpoint": 20, "endpoint+estado": 60, "endpoint+curso+estado": 3000, "endpoint+curso+estado+método": 12000,
               "…+estudiante": 60_000_000}
    out = {}
    for nombre, cols in juegos.items():
        obs = len({tuple(e[c] for c in cols) for e in eventos})
        out[nombre] = {"series_observadas": obs, "series_posibles": teorico[nombre], "indice_kib_a_100_bytes_por_serie": r4(obs * 100 / 1024)}
    return {"experimento": "cardinalidad", "eventos": len(eventos), "series": out}


def exp_resumenes() -> dict:
    rng = random.Random(2933)
    n = 7 * 24 * 360                      # siete días a una muestra cada 10 s
    vals = [20 + rng.randint(-3, 3) for _ in range(n)]
    picos = sorted(rng.sample(range(n), 40))
    for p in picos:
        vals[p] = 200
    umbral = 60

    def agrupar(k: int, f) -> list[float]:
        return [f(vals[i:i + k]) for i in range(0, n, k)]
    res = {"puntos_crudos": n, "picos_reales": 40, "umbral": umbral}
    res["picos_vistos"] = {
        "crudo": sum(v > umbral for v in vals),
        "minuto_promedio": sum(v > umbral for v in agrupar(6, lambda x: sum(x) / len(x))),
        "minuto_maximo": sum(v > umbral for v in agrupar(6, max)),
        "hora_promedio": sum(v > umbral for v in agrupar(360, lambda x: sum(x) / len(x))),
        "hora_maximo": sum(v > umbral for v in agrupar(360, max))}
    dias = 730
    crudo = dias * 8640
    res["puntos_en_730_dias"] = {"todo_crudo": crudo, "retencion_escalonada": 7 * 8640 + 90 * 1440 + dias * 24,
                                 "retencion_escalonada_valores_por_punto": "crudo=1, minuto=2 (promedio y máximo), hora=2"}
    res["bytes_a_16_por_punto"] = {"todo_crudo": crudo * 16, "retencion_escalonada": (7 * 8640 + 90 * 1440 * 2 + dias * 24 * 2) * 16}
    return {"experimento": "resumenes", "semilla": 2933, **res}


# ---- búsqueda
TILDES = str.maketrans("áéíóúüñ", "aeiouun")


def normalizar(t: str) -> str:
    return t.lower().translate(TILDES)


def corpus() -> tuple[list[list[str]], set[int]]:
    rng = random.Random(2934)
    vocab = [f"p{i:04d}" for i in range(2500)] + ["entre", "tarde", "nota", "curso", "revisión", "tarea", "para", "con"]
    pesos = [1 / (i + 1) ** 1.05 for i in range(len(vocab))]
    # las palabras reales más frecuentes van al principio del rango Zipf
    vocab = ["entre", "para", "con", "nota", "curso", "tarea", "tarde", "revisión"] + vocab[:2500]
    pesos = [1 / (i + 1) ** 1.05 for i in range(len(vocab))]
    formas = ["entrega", "entregas", "entregó", "Entrega", "ENTREGA", "entregué", "entregable", "entregables"]
    docs, verdad = [], set()
    for d in range(3000):
        toks = rng.choices(vocab, pesos, k=rng.randint(12, 30))
        if rng.random() < 0.10:
            toks.insert(rng.randrange(len(toks) + 1), rng.choice(formas))
            verdad.add(d)
        docs.append(toks)
    return docs, verdad


def raiz(t: str, k: int) -> str:
    return normalizar(t)[:k]


def interseccion(a: list[int], b: list[int]) -> tuple[list[int], int]:
    i = j = comps = 0
    out = []
    while i < len(a) and j < len(b):
        comps += 1
        if a[i] == b[j]:
            out.append(a[i]); i += 1; j += 1
        elif a[i] < b[j]:
            i += 1
        else:
            j += 1
    return out, comps


def exp_busqueda() -> dict:
    docs, verdad = corpus()

    def evalua(match) -> dict:
        hallados = {d for d, toks in enumerate(docs) if any(match(t) for t in toks)}
        tp = len(hallados & verdad)
        return {"devueltos": len(hallados), "acertados": tp, "recuperacion": r4(tp / len(verdad)),
                "precision": r4(tp / len(hallados)) if hallados else 0.0}
    estrategias = {"token_exacto": evalua(lambda t: t == "entrega"),
                   "minusculas_sin_tildes": evalua(lambda t: normalizar(t) == "entrega"),
                   "raiz_de_6_letras": evalua(lambda t: raiz(t, 6) == "entreg"),
                   "raiz_de_5_letras": evalua(lambda t: raiz(t, 5) == "entre")}
    # índice invertido
    post: dict[str, list[int]] = {}
    for d, toks in enumerate(docs):
        for t in sorted({normalizar(x) for x in toks}):
            post.setdefault(t, []).append(d)
    total_tokens = sum(len(t) for t in docs)
    consulta = ["nota", "tarde", "tarea"]
    listas = sorted((post[t] for t in consulta), key=len)
    r1, _ = interseccion(listas[0], listas[1])
    r1, _ = interseccion(r1, listas[2])
    verdad_y = {d for d, toks in enumerate(docs) if {"nota", "tarde", "tarea"} <= {normalizar(x) for x in toks}}
    par_raro = [post["entrega"], post["nota"]]
    # tamaño de las listas con diferencias en varint
    sizes = 0
    for lst in post.values():
        sizes += sum(len(varint(b - a)) for a, b in zip([0] + lst, lst))
    # BM25 frente a conteo
    N, prom = len(docs), total_tokens / len(docs)
    df = {t: len(post[t]) for t in consulta}

    def bm25(d: int) -> float:
        toks = [normalizar(x) for x in docs[d]]
        s = 0.0
        for t in consulta:
            tf = toks.count(t)
            if tf:
                idf = math.log(1 + (N - df[t] + 0.5) / (df[t] + 0.5))
                s += idf * tf * 2.2 / (tf + 1.2 * (0.25 + 0.75 * len(toks) / prom))
        return s
    cand = sorted(set(post["nota"]) | set(post["tarde"]) | set(post["tarea"]))
    por_conteo = sorted(cand, key=lambda d: (-sum(normalizar(x) in consulta for x in docs[d]), d))[:10]
    por_bm25 = sorted(cand, key=lambda d: (-bm25(d), d))[:10]
    # FTS5 real
    fts = None
    try:
        con = sqlite3.connect(":memory:")
        con.execute("CREATE VIRTUAL TABLE c USING fts5(texto, tokenize='unicode61 remove_diacritics 2')")
        con.executemany("INSERT INTO c(rowid, texto) VALUES (?,?)", [(i, " ".join(t)) for i, t in enumerate(docs)])
        n_match = con.execute("SELECT count(*) FROM c WHERE c MATCH 'entrega'").fetchone()[0]
        n_pref = con.execute("SELECT count(*) FROM c WHERE c MATCH 'entreg*'").fetchone()[0]
        n_like = con.execute("SELECT count(DISTINCT rowid) FROM c WHERE texto LIKE '%entre%'").fetchone()[0]
        n_like_ok = con.execute("SELECT count(*) FROM c WHERE texto LIKE '%entrega%'").fetchone()[0]
        mismos = {r[0] for r in con.execute("SELECT rowid FROM c WHERE c MATCH 'entrega'")} == \
                 {d for d, toks in enumerate(docs) if any(normalizar(t) == "entrega" for t in toks)}
        fts = {"match_entrega": n_match, "match_prefijo_entreg": n_pref, "like_subcadena_entrega": n_like_ok, "like_subcadena_entre": n_like,
               "match_igual_a_mi_normalizacion": mismos}
    except sqlite3.OperationalError:
        fts = "FTS5 no disponible en este SQLite"
    return {"experimento": "busqueda", "semilla": 2934, "documentos": len(docs), "tokens": total_tokens, "documentos_con_el_concepto": len(verdad),
            "estrategias": estrategias,
            "indice_invertido": {"terminos": len(post), "entradas_de_lista": sum(len(v) for v in post.values()),
                                 "bytes_listas_delta_varint": sizes, "bytes_texto_a_8_por_token": total_tokens * 8,
                                 "comparaciones_busqueda_lineal": total_tokens, "terminos_consulta": consulta,
                                 "longitudes_de_listas": {t: len(post[t]) for t in consulta},
                                 "entradas_de_lista_leidas_en_la_consulta": sum(len(post[t]) for t in consulta),
                                 "documentos_resultado": len(r1), "coincide_con_el_recorrido_directo": set(r1) == verdad_y,
                                 "consulta_rara_y_comun": {"entrega": len(post["entrega"]), "nota": len(post["nota"]),
                                                           "entradas_leidas": len(par_raro[0]) + len(par_raro[1])}},
            "orden": {"candidatos": len(cand), "solape_top10_conteo_frente_a_bm25": len(set(por_conteo) & set(por_bm25))},
            "fts5": fts}


def exp_series() -> list[dict]:
    return [exp_compresion(), exp_cardinalidad(), exp_resumenes(), exp_busqueda()]


# =================================================================== C014 · recuperación a un punto en el tiempo
T0 = 1_800_000_000


def crear_bd() -> sqlite3.Connection:
    con = sqlite3.connect(":memory:", isolation_level=None)
    con.execute("CREATE TABLE entregas(id INTEGER PRIMARY KEY, estudiante_id INTEGER, nota INTEGER, estado TEXT)")
    return con


def hash_estado(con: sqlite3.Connection) -> str:
    h = hashlib.sha256()
    for r in con.execute("SELECT id, estudiante_id, nota, estado FROM entregas ORDER BY id"):
        h.update(repr(r).encode())
    return h.hexdigest()[:16]


def linea_archivo(lsn: int, ts: int, sql: str, params: list) -> bytes:
    cuerpo = json.dumps([lsn, ts, sql, params], separators=(",", ":")).encode()
    return cuerpo + b"|" + format(zlib.crc32(cuerpo), "08x").encode() + b"\n"


def reproducir(base: bytes, archivo: list[bytes], hasta_lsn: int | None = None, hasta_ts: int | None = None, saltar: tuple = ()):
    con = sqlite3.connect(":memory:", isolation_level=None)
    con.deserialize(base)
    esperado, aplicadas, motivo = None, 0, "fin del archivo"
    for linea in archivo:
        cuerpo, _, crc = linea.rstrip(b"\n").rpartition(b"|")
        if format(zlib.crc32(cuerpo), "08x").encode() != crc:
            motivo = "suma de comprobación incorrecta"
            break
        lsn, ts, sql, params = json.loads(cuerpo)
        if esperado is not None and lsn != esperado:
            motivo = f"hueco: faltan transacciones {esperado} a {lsn - 1}"
            break
        if (hasta_lsn is not None and lsn > hasta_lsn) or (hasta_ts is not None and ts > hasta_ts):
            motivo = "objetivo alcanzado"
            break
        esperado = lsn + 1
        if lsn in saltar:
            continue
        con.execute(sql, params)
        aplicadas += 1
        ultimo = lsn
    return con, (ultimo if aplicadas else 0), aplicadas, motivo


def produccion() -> dict:
    rng = random.Random(2941)
    con = crear_bd()
    for i in range(1, 201):
        con.execute("INSERT INTO entregas VALUES (?,?,?,?)", (i, rng.randint(1, 5000), rng.randint(0, 70), "enviada"))
    bases = {0: con.serialize()}
    archivo, tss, hashes = [], {}, {}
    ts, sig_id = T0, 201
    for lsn in range(1, 1001):
        ts += rng.randint(1, 5)
        tss[lsn] = ts
        if lsn == 700:
            sql, params = "DELETE FROM entregas", []
        else:
            x = rng.random()
            if x < 0.70:
                sql, params = "INSERT INTO entregas VALUES (?,?,?,?)", [sig_id, rng.randint(1, 5000), rng.randint(0, 70), "enviada"]
                sig_id += 1
            elif x < 0.95:
                sql, params = "UPDATE entregas SET nota=? WHERE id=?", [rng.randint(0, 70), rng.randint(1, sig_id - 1)]
            else:
                sql, params = "UPDATE entregas SET estado='revisada' WHERE id=?", [rng.randint(1, sig_id - 1)]
        con.execute(sql, params)
        archivo.append(linea_archivo(lsn, ts, sql, params))
        if lsn in (699, 700, 1000):
            hashes[lsn] = hash_estado(con)
        if lsn % 50 == 0:
            bases[lsn] = con.serialize()
    filas_699 = None
    c, *_ = reproducir(bases[0], archivo, hasta_lsn=699)
    filas_699 = c.execute("SELECT count(*) FROM entregas").fetchone()[0]
    return {"con": con, "bases": bases, "archivo": archivo, "ts": tss, "hashes": hashes, "filas_699": filas_699}


def exp_recuperacion() -> list[dict]:
    p = produccion()
    archivo, bases, tss = p["archivo"], p["bases"], p["ts"]
    salida = []
    prod = p["con"]
    filas_prod = prod.execute("SELECT count(*) FROM entregas").fetchone()[0]
    inserciones_tras = sum(1 for ln in archivo[700:] if b"INSERT" in ln)

    # A y B: volver a 699 o repetir todo salvo la transacción 700
    c1, ult1, ap1, m1 = reproducir(bases[0], archivo, hasta_lsn=699)
    c2, ult2, ap2, m2 = reproducir(bases[0], archivo, saltar=(700,))
    filas1 = c1.execute("SELECT count(*) FROM entregas").fetchone()[0]
    filas2 = c2.execute("SELECT count(*) FROM entregas").fetchone()[0]
    ids_prod = {r[0] for r in prod.execute("SELECT id FROM entregas")}
    ids_2 = {r[0] for r in c2.execute("SELECT id FROM entregas")}
    salida.append({"experimento": "pitr_objetivos", "transacciones": 1000, "accidente_en_lsn": 700, "filas_antes_del_accidente": p["filas_699"],
                   "filas_en_produccion_ahora": filas_prod, "inserciones_posteriores_validas": inserciones_tras,
                   "volver_a_699": {"transacciones_repetidas": ap1, "filas": filas1, "huella_igual_a_la_de_produccion_en_699": hash_estado(c1) == p["hashes"][699],
                                    "transacciones_validas_perdidas": 1000 - 700, "motivo_de_parada": m1},
                   "repetir_todo_salvo_la_700": {"transacciones_repetidas": ap2, "filas": filas2, "motivo_de_parada": m2,
                                                 "filas_recuperadas_respecto_a_produccion": len(ids_2 - ids_prod)}})

    # C: frecuencia de copias base
    costo = []
    for cada in (1000, 250, 50):
        base_lsn = max(l for l in bases if l <= 699 and (l % cada == 0))
        mias = [l for l in bases if l < 1000 and l % cada == 0]
        costo.append({"copia_base_cada": cada, "copias_hasta_el_lsn_999": len(mias), "copia_usada": base_lsn,
                      "transacciones_a_repetir": 699 - base_lsn, "bytes_de_copias": sum(len(bases[l]) for l in mias)})
    salida.append({"experimento": "pitr_frecuencia_de_copias", "bytes_base_inicial": len(bases[0]), "bytes_base_lsn_1000": len(bases[1000]),
                   "bytes_archivo_1000_transacciones": sum(len(x) for x in archivo), "variantes": costo})

    # D: tamaño del segmento archivado
    rng = random.Random(2942)
    seg = {}
    for k in (1, 16, 128):
        perdidas = [lsn % k for lsn in (rng.randint(100, 900) for _ in range(200))]
        seg[str(k)] = {"transacciones_perdidas_media": r4(sum(perdidas) / len(perdidas)), "maximo": max(perdidas)}
    salida.append({"experimento": "pitr_segmentos", "caidas_simuladas": 200, "segmento_de_k_transacciones": seg})

    # E: huecos y corrupción en el archivo
    hueco = archivo[:300] + archivo[400:]
    _, ult_h, ap_h, mot_h = reproducir(bases[0], hueco, hasta_lsn=699)
    corrupto = list(archivo)
    linea = bytearray(corrupto[449])
    linea[10] ^= 0x01
    corrupto[449] = bytes(linea)
    _, ult_c, ap_c, mot_c = reproducir(bases[0], corrupto, hasta_lsn=699)
    salida.append({"experimento": "pitr_archivo_roto", "objetivo": 699,
                   "falta_el_tramo_301_a_400": {"llega_hasta": ult_h, "repetidas": ap_h, "motivo": mot_h, "transacciones_que_no_se_pueden_alcanzar": 699 - ult_h},
                   "bit_alterado_en_la_450": {"llega_hasta": ult_c, "repetidas": ap_c, "motivo": mot_c, "transacciones_que_no_se_pueden_alcanzar": 699 - ult_c}})

    # F: objetivo por marca de tiempo y desfase del reloj
    ts_acc = tss[700]
    filas_ts = []
    for desfase in (-40, -10, 0, 10, 40):
        objetivo = ts_acc - 1 + desfase
        con, ult, ap, _ = reproducir(bases[0], archivo, hasta_ts=objetivo)
        filas_ts.append({"desfase_del_reloj_s": desfase, "llega_hasta_lsn": ult, "incluye_el_borrado": ult >= 700,
                         "filas": con.execute("SELECT count(*) FROM entregas").fetchone()[0], "transacciones_validas_perdidas": 699 - ult if ult < 699 else 0})
    salida.append({"experimento": "pitr_marca_de_tiempo", "segundos_medios_entre_transacciones": r4((tss[1000] - tss[1]) / 999),
                   "objetivo_nominal": "un segundo antes del borrado", "variantes": filas_ts})
    return salida


# =================================================================== CLI
def exp_todo_de(nombre: str) -> list[dict]:
    return {"almacenamiento": exp_almacenamiento, "consultas": exp_consultas, "series": exp_series, "recuperacion": exp_recuperacion}[nombre]()


if __name__ == "__main__":
    pedido = sys.argv[1] if len(sys.argv) > 1 else "todo"
    for nombre in ("almacenamiento", "consultas", "series", "recuperacion"):
        if pedido in (nombre, "todo"):
            for d in exp_todo_de(nombre):
                print(json.dumps(d, ensure_ascii=False))
