"""Experimentos de las cinco clases añadidas al bloque 20 (SE-P20-C013 a SE-P20-C017).

Todo es sintético y determinista (semillas fijas) y usa solo la biblioteca estándar.
Uso: python scripts/experiments_part20_ext.py {oauth|paginacion|versionado|webhooks|pruebas|todo}
Imprime una línea JSON por experimento. Los recuentos lógicos son idénticos en cualquier equipo;
los tiempos y los pasos de la máquina virtual de SQLite dependen del equipo y de su versión.

Supuestos del autor (no medidos en una organización real) se declaran junto a cada experimento.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import random
import sqlite3
import statistics
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")


def b64u(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


# =========================================================================== SE-P20-C013 · OAuth 2 y OIDC
KEY = b"clave-sintetica-del-laboratorio"
REGISTRADO = "https://app.example/cb"
CONFIGS = [
    # nombre, redirect, state, pkce, código de un solo uso, scope, id_token (aud/iss/nonce), API (audiencia)
    ("solo el flujo de código", "prefijo", False, False, False, False, False, False),
    ("+ redirect exacto y código de un solo uso", "exacto", False, False, True, False, False, False),
    ("+ state", "exacto", True, False, True, False, False, False),
    ("+ PKCE S256", "exacto", True, True, True, False, False, False),
    ("+ scope, id_token y audiencia en la API", "exacto", True, True, True, True, True, True),
]
ATAQUES = [
    "redirect_uri por prefijo", "código interceptado", "inyección de código (sin state)", "reutilizar un código",
    "ampliar el alcance", "id_token de otra aplicación", "repetir un id_token (sin nonce)", "id_token como credencial de la API",
]


def mint(claims: dict) -> str:
    cuerpo = b64u(json.dumps(claims, sort_keys=True).encode())
    return cuerpo + "." + b64u(hmac.new(KEY, cuerpo.encode(), hashlib.sha256).digest())


def abrir(token: str) -> dict | None:
    cuerpo, _, firma = token.partition(".")
    esperado = b64u(hmac.new(KEY, cuerpo.encode(), hashlib.sha256).digest())
    if not hmac.compare_digest(firma, esperado):
        return None
    relleno = "=" * (-len(cuerpo) % 4)
    return json.loads(base64.urlsafe_b64decode(cuerpo + relleno))


class Servidor:
    """Servidor de autorización mínimo; cada control se activa o no según la configuración."""

    def __init__(self, cfg: tuple) -> None:
        _, self.redir, self.state, self.pkce, self.un_uso, self.scope, self.idt, self.api = cfg
        self.codigos: dict[str, dict] = {}
        self.n = 0

    def redirect_ok(self, uri: str) -> bool:
        return uri == REGISTRADO if self.redir == "exacto" else uri.startswith("https://app.example")

    def authorize(self, redirect_uri: str, challenge: str | None, scope: str, nonce: str) -> str | None:
        if not self.redirect_ok(redirect_uri):
            return None
        if self.scope and scope not in ("entregas:leer",):
            return None
        self.n += 1
        codigo = f"cod-{self.n}"
        self.codigos[codigo] = {"uri": redirect_uri, "challenge": challenge, "scope": scope, "nonce": nonce, "usado": False}
        return codigo

    def token(self, codigo: str, verifier: str | None) -> dict | None:
        c = self.codigos.get(codigo)
        if c is None or (self.un_uso and c["usado"]):
            return None
        if self.pkce:
            esperado = b64u(hashlib.sha256((verifier or "").encode()).digest())
            if c["challenge"] is None or esperado != c["challenge"]:
                return None
        c["usado"] = True
        return {
            "access_token": mint({"aud": "api-entregas", "scope": c["scope"], "typ": "at", "sub": "u1"}),
            "id_token": mint({"aud": "app-web", "iss": "https://as.example", "nonce": c["nonce"], "sub": "u1", "typ": "idt"}),
        }


def cliente_acepta_idt(s: Servidor, idt: str, aud: str, nonce: str) -> bool:
    c = abrir(idt)
    if c is None:
        return False
    if not s.idt:
        return True
    return c["aud"] == aud and c["iss"] == "https://as.example" and c["nonce"] == nonce


def api_acepta(s: Servidor, token: str) -> bool:
    c = abrir(token)
    if c is None:
        return False
    if not s.api:
        return True
    return c["aud"] == "api-entregas" and c["typ"] == "at"


def ataque(cfg: tuple, i: int) -> bool:
    s = Servidor(cfg)
    verifier = "verificador-de-la-victima-" + "x" * 30
    desafio = b64u(hashlib.sha256(verifier.encode()).digest())
    if i == 0:  # el atacante inicia el flujo con una redirección propia
        cod = s.authorize("https://app.example.evil.test/cb", b64u(hashlib.sha256(b"propio").digest()), "entregas:leer", "n")
        return cod is not None and s.token(cod, "propio") is not None
    if i == 1:  # la víctima inicia el flujo; el atacante ve el código en la redirección, no el verificador
        cod = s.authorize(REGISTRADO, desafio, "entregas:leer", "n")
        return s.token(cod, None) is not None
    if i == 2:  # el atacante entrega su código al callback de la víctima; sin state el cliente no lo distingue
        return not s.state
    if i == 3:  # el código ya se canjeó y se filtró después
        cod = s.authorize(REGISTRADO, desafio, "entregas:leer", "n")
        s.token(cod, verifier)
        return s.token(cod, None) is not None
    if i == 4:  # petición alterada que pide más alcance
        return s.authorize(REGISTRADO, desafio, "entregas:leer entregas:borrar", "n") is not None
    if i == 5:  # id_token emitido para otra aplicación presentado a esta
        ajeno = mint({"aud": "otra-app", "iss": "https://as.example", "nonce": "n", "sub": "u1", "typ": "idt"})
        return cliente_acepta_idt(s, ajeno, "app-web", "n")
    if i == 6:  # id_token de otra sesión (otro nonce)
        viejo = mint({"aud": "app-web", "iss": "https://as.example", "nonce": "de-ayer", "sub": "u1", "typ": "idt"})
        return cliente_acepta_idt(s, viejo, "app-web", "n")
    cod = s.authorize(REGISTRADO, desafio, "entregas:leer", "n")  # i == 7
    return api_acepta(s, s.token(cod, verifier)["id_token"])


def refresco(politica: str, rng: random.Random) -> tuple[int, float, bool]:
    """Robo de un refresh token común a víctima y atacante, observado durante 1 440 min.

    Supuestos del autor: la víctima refresca cada ``iv`` min (entre 20 y 60, con fase aleatoria), el atacante
    cada 10 min desde un instante aleatorio, y el access token vive 15 min.
    Devuelve (access tokens emitidos al atacante, minutos de acceso del atacante, ¿sigue dentro al terminar?).
    """
    ventana, paso, vida = 1440, 10, 15
    iv = rng.randrange(20, 61)
    tv = rng.uniform(0, iv)  # próxima renovación de la víctima, medida desde el robo
    ta = rng.uniform(0, paso)  # primer intento del atacante
    if politica == "sin rotación":
        emitidos = int((ventana - ta) // paso) + 1
        return emitidos, float(ventana - ta), True
    if tv < ta:  # la víctima presenta primero el token común: el del atacante ya está usado
        return 0, 0.0, False
    if politica == "rotación sin detección":
        # el atacante rota primero; el token de la víctima queda invalidado y nadie revoca la cadena del atacante
        emitidos = int((ventana - ta) // paso) + 1
        return emitidos, float(ventana - ta), True
    # con detección: el atacante rota primero, pero cuando la víctima presenta el token ya usado se revoca toda la familia
    emitidos = int((tv - ta) // paso) + 1
    return emitidos, float(tv - ta + vida), False


def exp_oauth() -> dict:
    matriz = {}
    for cfg in CONFIGS:
        matriz[cfg[0]] = [ataque(cfg, i) for i in range(len(ATAQUES))]
    # interceptación en un dispositivo con una aplicación maliciosa que ve la redirección en el 30 % de las sesiones
    rng = random.Random(1306)
    sin = con = interceptadas = 0
    for n in range(1000):
        intercepta = rng.random() < 0.30
        interceptadas += intercepta
        for pkce in (False, True):
            cfg = ("x", "exacto", True, pkce, True, False, False, False)
            s = Servidor(cfg)
            ver = f"v-{n}-" + "z" * 40
            ch = b64u(hashlib.sha256(ver.encode()).digest())
            cod = s.authorize(REGISTRADO, ch, "entregas:leer", "n")
            if intercepta and s.token(cod, None) is not None:
                if pkce:
                    con += 1
                else:
                    sin += 1
    rob = {}
    for pol in ("sin rotación", "rotación sin detección", "rotación con detección de reutilización"):
        r = random.Random(2406)
        res = [refresco(pol, r) for _ in range(1000)]
        rob[pol] = {
            "tokens_emitidos_al_atacante_media": round(statistics.mean(a for a, _, _ in res), 1),
            "minutos_de_acceso_media": round(statistics.mean(m for _, m, _ in res), 1),
            "atacantes_dentro_al_final": sum(1 for _, _, d in res if d),
        }
    return {"experimento": "oauth", "ataques": ATAQUES, "matriz": matriz,
            "aceptados": {k: sum(v) for k, v in matriz.items()},
            "interceptacion": {"sesiones": 1000, "interceptadas": interceptadas, "sin_pkce": sin, "con_pkce": con},
            "refresco": rob}


# =========================================================================== SE-P20-C014 · Paginación y consultas
def preparar_db(n: int = 200_000) -> sqlite3.Connection:
    db = sqlite3.connect(":memory:")
    db.execute("create table entregas(id integer primary key, curso integer, estado text, creada integer, titulo text)")
    rng = random.Random(1414)
    filas = []
    for i in range(1, n + 1):
        filas.append((i, rng.randrange(1, 41), rng.choice(("pendiente", "revisada", "devuelta")), 1_700_000_000 + i // 4, f"t{i}"))
    db.executemany("insert into entregas values (?,?,?,?,?)", filas)
    db.execute("create index ix_creada_id on entregas(creada, id)")
    return db


def pasos(db: sqlite3.Connection, sql: str, args: tuple = ()) -> tuple[int, int, float]:
    cuenta = [0]
    db.set_progress_handler(lambda: cuenta.__setitem__(0, cuenta[0] + 1) or 0, 100)
    t = time.perf_counter()
    filas = db.execute(sql, args).fetchall()
    dt = (time.perf_counter() - t) * 1000
    db.set_progress_handler(None, 0)
    return cuenta[0], len(filas), dt


def exp_paginacion() -> dict:
    db = preparar_db()
    tam = 50
    costo = []
    for pagina in (1, 10, 100, 1000, 4000):
        off = (pagina - 1) * tam
        a = pasos(db, "select * from entregas order by creada, id limit ? offset ?", (tam, off))
        # clave de la última fila de la página anterior
        previa = db.execute("select creada, id from entregas order by creada, id limit 1 offset ?", (max(off - 1, 0),)).fetchone()
        if pagina == 1:
            b = pasos(db, "select * from entregas order by creada, id limit ?", (tam,))
        else:
            b = pasos(db, "select * from entregas where (creada, id) > (?, ?) order by creada, id limit ?", (*previa, tam))
        costo.append({"pagina": pagina, "offset_pasos": a[0], "keyset_pasos": b[0], "offset_ms": round(a[2], 2), "keyset_ms": round(b[2], 2)})
    # consistencia: se recorre un conjunto de 10 000 filas mientras entran 20 filas nuevas cada 40 páginas
    def recorrer(modo: str, cambio: str = "altas") -> dict:
        d = sqlite3.connect(":memory:")
        d.execute("create table e(id integer primary key, creada integer)")
        d.executemany("insert into e values (?,?)", [(i, 1_000_000 + i // 5) for i in range(1, 10_001)])
        d.execute("create index ix on e(creada, id)")
        vistas: list[int] = []
        sig = 10_001
        cursor = None
        pag = 0
        while True:
            if modo == "offset":
                filas = d.execute("select id, creada from e order by creada desc, id desc limit 50 offset ?", (pag * 50,)).fetchall()
            else:
                filas = d.execute("select id, creada from e where (? is null or (creada, id) < (?, ?)) order by creada desc, id desc limit 50",
                                  (cursor and cursor[0], *(cursor or (0, 0)))).fetchall() if cursor else d.execute(
                    "select id, creada from e order by creada desc, id desc limit 50").fetchall()
            if not filas:
                break
            vistas.extend(f[0] for f in filas)
            cursor = (filas[-1][1], filas[-1][0])
            pag += 1
            if pag % 40 == 0 and cambio == "altas":
                d.executemany("insert into e values (?,?)", [(sig + k, 2_000_000 + sig + k) for k in range(20)])
                sig += 20
            elif pag % 40 == 0:  # bajas: se borran 20 filas de las páginas que ya se entregaron
                d.executemany("delete from e where id = ?", [(vistas[k],) for k in range(pag * 50 - 100, pag * 50 - 80)])
        original = set(range(1, 10_001))
        borradas = original - {r[0] for r in d.execute("select id from e")}
        omitidas = (original - set(vistas)) - borradas  # filas que seguían existiendo y nunca se entregaron
        return {"filas_devueltas": len(vistas), "duplicadas": len(vistas) - len(set(vistas)), "omitidas_vivas": len(omitidas)}
    cons = {f"{m}_{c}": recorrer(m, c) for m in ("offset", "keyset") for c in ("altas", "bajas")}
    # clave no única: 12 000 filas con solo 4 valores distintos de fecha
    d = sqlite3.connect(":memory:")
    d.execute("create table t(id integer primary key, creada integer)")
    d.executemany("insert into t values (?,?)", [(i, 1000 + (i % 4)) for i in range(1, 12_001)])
    d.execute("create index ix1 on t(creada)")
    d.execute("create index ix2 on t(creada, id)")
    def keyset_simple() -> int:
        vistos, ultimo = [], None
        while True:
            q = d.execute("select id, creada from t where creada > ? order by creada limit 100", (ultimo if ultimo is not None else -1,)).fetchall()
            if not q:
                break
            vistos.extend(x[0] for x in q)
            ultimo = q[-1][1]
        return len(set(vistos))
    def keyset_compuesto() -> int:
        vistos, ultimo = [], (-1, 0)
        while True:
            q = d.execute("select id, creada from t where (creada, id) > (?, ?) order by creada, id limit 100", ultimo).fetchall()
            if not q:
                break
            vistos.extend(x[0] for x in q)
            ultimo = (q[-1][1], q[-1][0])
        return len(set(vistos))
    unica = {"filas": 12000, "con_clave_simple": keyset_simple(), "con_clave_compuesta": keyset_compuesto()}
    # filtros y orden permitidos: ¿qué combinaciones recorren la tabla entera?
    db.execute("create index ix_curso_creada on entregas(curso, creada, id)")
    db2 = sqlite3.connect(":memory:")
    db2.executescript("create table entregas(id integer primary key, curso integer, estado text, creada integer, titulo text);")
    combos = [
        ("curso", "creada"), ("curso+estado", "creada"), ("estado", "creada"), ("(sin filtro)", "creada"),
        ("curso", "titulo"), ("estado", "titulo"), ("titulo contiene", "creada"), ("(sin filtro)", "titulo"),
    ]
    sqls = {
        ("curso", "creada"): "where curso = 5 order by creada, id",
        ("curso+estado", "creada"): "where curso = 5 and estado = 'pendiente' order by creada, id",
        ("estado", "creada"): "where estado = 'pendiente' order by creada, id",
        ("(sin filtro)", "creada"): "order by creada, id",
        ("curso", "titulo"): "where curso = 5 order by titulo, id",
        ("estado", "titulo"): "where estado = 'pendiente' order by titulo, id",
        ("titulo contiene", "creada"): "where titulo like '%99%' order by creada, id",
        ("(sin filtro)", "titulo"): "order by titulo, id",
    }
    def planes(d: sqlite3.Connection, medir: bool) -> dict:
        out = {}
        for c in combos:
            consulta = "select * from entregas " + sqls[c] + " limit 50"  # nosec B608 - fragmentos fijos del propio experimento, sin entrada externa
            plan = " | ".join(r[3] for r in d.execute("explain query plan " + consulta))
            if "SEARCH" in plan:
                tipo = "busca por índice"
            elif "SCAN" in plan and "USING" in plan:
                tipo = "recorre un índice"
            else:
                tipo = "recorre la tabla"
            out["/".join(c)] = {"tipo": tipo, "ordena_aparte": "USE TEMP B-TREE" in plan, "plan": plan}
            if medir:
                out["/".join(c)]["pasos"] = pasos(d, consulta)[0]
        return out
    antes = planes(db2, False)
    p_ind = planes(db, True)
    def resumen_de(planes_: dict) -> dict:
        r = {"busca por índice": 0, "recorre un índice": 0, "recorre la tabla": 0, "ordenan aparte": 0}
        for v in planes_.values():
            r[v["tipo"]] += 1
            r["ordenan aparte"] += v["ordena_aparte"]
        return r
    resumen = {"sin_indices": resumen_de(antes), "con_dos_indices": resumen_de(p_ind)}
    return {"experimento": "paginacion", "sqlite": sqlite3.sqlite_version, "costo": costo, "consistencia": cons,
            "clave_no_unica": unica, "planes": p_ind, "resumen_planes": resumen}


# =========================================================================== SE-P20-C015 · Versionado y retiro
CAMPOS = {"id": "int", "titulo": "str", "peso": "int", "estado": "enum:pendiente,revisada"}


def lector_estricto(carga: dict, esquema: dict) -> bool:
    """Valida contra el esquema que el cliente conocía: rechaza campos desconocidos, tipos e enumeraciones nuevas."""
    if set(carga) - set(esquema):
        return False
    for campo, tipo in esquema.items():
        if campo not in carga:
            return False
        v = carga[campo]
        if tipo == "int" and not isinstance(v, int):
            return False
        if tipo == "str" and not isinstance(v, str):
            return False
        if tipo.startswith("enum:") and v not in tipo[5:].split(","):
            return False
    return True


def lector_tolerante(carga: dict, esquema: dict) -> bool:
    """Ignora lo desconocido; exige solo lo que usa y que su tipo no haya cambiado."""
    for campo, tipo in esquema.items():
        if campo not in carga:
            return False
        v = carga[campo]
        if tipo == "int" and not isinstance(v, int):
            return False
        if tipo == "str" and not isinstance(v, str):
            return False
        if tipo.startswith("enum:") and v not in tipo[5:].split(","):
            return False
    return True


MUESTRA = {"id": 7, "titulo": "Informe", "peso": 30, "estado": "pendiente"}
CAMBIOS = [
    # nombre, dónde, transformación de una carga, regla ingenua (¿rompe?), verdad direccional depende de la simulación
    ("añadir un campo opcional en la respuesta", "respuesta", lambda c: {**c, "etiqueta": "x"}),
    ("añadir un valor a una enumeración de la respuesta", "respuesta", lambda c: {**c, "estado": "devuelta"}),
    ("quitar un campo de la respuesta", "respuesta", lambda c: {k: v for k, v in c.items() if k != "peso"}),
    ("cambiar el tipo de un campo de la respuesta", "respuesta", lambda c: {**c, "peso": "30"}),
    ("renombrar un campo de la respuesta", "respuesta", lambda c: {("calificacion" if k == "peso" else k): v for k, v in c.items()}),
    ("añadir un campo opcional en la petición", "peticion", lambda c: {**c, "etiqueta": "x"}),
    ("añadir un campo obligatorio en la petición", "peticion", lambda c: {**c, "curso": 3}),
    ("restringir un valor en la petición", "peticion", lambda c: c),
    ("ampliar un valor aceptado en la petición", "peticion", lambda c: c),
]


def rompe_respuesta(transf, lector) -> bool:
    return not lector(transf(dict(MUESTRA)), CAMPOS)


def rompe_peticion(nombre: str) -> bool:
    """El servidor nuevo recibe lo que enviaba el cliente viejo (que no conoce el cambio)."""
    obligatorios_nuevos = {"añadir un campo obligatorio en la petición": True, "restringir un valor en la petición": True, "añadir un campo opcional en la petición": False,
                           "ampliar un valor aceptado en la petición": False}
    return obligatorios_nuevos[nombre]


def exp_versionado() -> dict:
    filas = []
    for nombre, donde, tr in CAMBIOS:
        if donde == "respuesta":
            es = rompe_respuesta(tr, lector_estricto)
            to = rompe_respuesta(tr, lector_tolerante)
        else:
            es = to = rompe_peticion(nombre)
        ingenua = "añadir" not in nombre and "ampliar" not in nombre
        filas.append({"cambio": nombre, "donde": donde, "rompe_lector_estricto": es, "rompe_lector_tolerante": to, "regla_ingenua_dice_que_rompe": ingenua})
    verdad_cualquiera = [f["rompe_lector_estricto"] or f["rompe_lector_tolerante"] for f in filas]
    errores_ingenua = sum(1 for f, v in zip(filas, verdad_cualquiera) if f["regla_ingenua_dice_que_rompe"] != v)
    # retirada: 400 clientes, el 20 % mueve el 80 % del tráfico; semana a semana la probabilidad de migrar depende de la estrategia
    estrategias = {
        "sin aviso hasta el día del retiro": {"aviso": 26, "hazard": 0.012},
        "aviso único por correo": {"aviso": 0, "hazard": 0.045},
        "cabeceras Deprecation y Sunset, correo y contacto con los grandes": {"aviso": 0, "hazard": 0.045, "grandes": 0.16},
    }
    curvas = {}
    for nombre, e in estrategias.items():
        rng = random.Random(1515)
        peso = [8.0 if i < 80 else 0.25 for i in range(400)]
        total = sum(peso)
        migrado = [False] * 400
        serie = []
        for semana in range(0, 27):
            restante = sum(p for p, m in zip(peso, migrado) if not m) / total
            serie.append(round(100 * restante, 1))
            for i in range(400):
                if migrado[i] or semana < e["aviso"]:
                    continue
                h = e.get("grandes", e["hazard"]) if (i < 80 and "grandes" in e) else e["hazard"]
                if rng.random() < h:
                    migrado[i] = True
        curvas[nombre] = serie
    # versiones simultáneas: una mayor cada 9 meses durante 54 meses; sin retirada o con 12 meses de soporte tras la sucesora
    lanzamientos = [0, 9, 18, 27, 36, 45, 54]
    vivas = {"sin política de retiro": [], "12 meses de soporte tras la sucesora": []}
    for mes in range(0, 61, 6):
        nunca = sum(1 for r in lanzamientos if r <= mes)
        con = sum(1 for i, r in enumerate(lanzamientos) if r <= mes and (i == len(lanzamientos) - 1 or mes < lanzamientos[i + 1] + 12))
        vivas["sin política de retiro"].append((mes, nunca))
        vivas["12 meses de soporte tras la sucesora"].append((mes, con))
    return {"experimento": "versionado", "cambios": filas, "errores_regla_ingenua": errores_ingenua, "total_cambios": len(filas),
            "curvas": curvas, "versiones_vivas": vivas}


# =========================================================================== SE-P20-C016 · Webhooks
def entrega_con_reintentos(politica: str, rng: random.Random, n_eventos: int = 5000) -> dict:
    """Los eventos llegan uniformes en 120 min; el receptor cae entre los minutos 40 y 70 y además falla el 5 % del resto."""
    caida = (40.0, 70.0)
    entregados, intentos, duplicados_sin_dedupe = 0, 0, 0
    llegadas_por_minuto: dict[int, int] = {}
    for _ in range(n_eventos):
        t = rng.uniform(0, 120)
        procesado = 0
        for k in range(8 if politica != "sin reintentos" else 1):
            intentos += 1
            minuto = int(t)
            llegadas_por_minuto[minuto] = llegadas_por_minuto.get(minuto, 0) + 1
            en_caida = caida[0] <= t < caida[1]
            falla_servidor = rng.random() < 0.05
            if not en_caida and not falla_servidor:
                procesado += 1
                if rng.random() < 0.03:  # el receptor procesó, pero la respuesta se perdió: el emisor lo da por fallido
                    pass
                else:
                    break
            if politica == "sin reintentos":
                break
            if politica == "reintento fijo de 60 s":
                t += 1.0
            else:  # retroceso exponencial con jitter completo, base 1 min, tope 30 min
                t += rng.uniform(0, min(30.0, 1.0 * 2 ** k))
        if procesado >= 1:
            entregados += 1
        if procesado > 1:
            duplicados_sin_dedupe += 1
    pico = max(llegadas_por_minuto.values())
    despues = [v for m, v in llegadas_por_minuto.items() if 70 <= m < 80]
    return {"entregados": entregados, "perdidos": n_eventos - entregados, "intentos": intentos,
            "eventos_procesados_mas_de_una_vez": duplicados_sin_dedupe, "pico_por_minuto": pico,
            "pico_tras_la_recuperacion": max(despues) if despues else 0}


def firma(secreto: bytes, cuerpo: bytes, ts: int | None) -> str:
    base = cuerpo if ts is None else f"{ts}.".encode() + cuerpo
    return hmac.new(secreto, base, hashlib.sha256).hexdigest()


def orden_final(estrategia: str, rng: random.Random) -> int:
    """1 000 entidades con tres eventos (creada, actualizada, eliminada). Los reintentos reordenan la llegada."""
    mal = 0
    for _ in range(1000):
        eventos = [(1, "creada"), (2, "actualizada"), (3, "eliminada")]
        llegada = [(v + (rng.random() * 2.2 if rng.random() < 0.3 else 0), v, n) for v, n in eventos]  # el 30 % se retrasa
        llegada.sort()
        estado, version = None, 0
        for _, v, nombre in llegada:
            if estrategia == "aplicar en el orden de llegada":
                estado = nombre
            else:  # ignorar lo más viejo que lo ya visto (versión monótona)
                if v > version:
                    estado, version = nombre, v
        if estado != "eliminada":
            mal += 1
    return mal


def exp_webhooks() -> dict:
    pol = {}
    for p in ("sin reintentos", "reintento fijo de 60 s", "retroceso exponencial con jitter"):
        pol[p] = entrega_con_reintentos(p, random.Random(1616))
    orden = {e: orden_final(e, random.Random(1717)) for e in ("aplicar en el orden de llegada", "aplicar solo si la versión es mayor")}
    secreto = b"secreto-sintetico-del-webhook"
    cuerpo = b'{"evento":"entrega.creada","id":"evt_1","entrega":7}'
    ahora = 1_700_000_000
    verificadores = {
        "sin firma": lambda c, f, ts, now: True,
        "firma del cuerpo": lambda c, f, ts, now: hmac.compare_digest(f, firma(secreto, c, None)),
        "firma de marca de tiempo y cuerpo, sin ventana": lambda c, f, ts, now: hmac.compare_digest(f, firma(secreto, c, ts)),
        "firma, ventana de 5 minutos e identificador visto": None,
    }
    vistos: set[str] = set()
    def completo(c, f, ts, now, ev="evt_1"):
        if abs(now - ts) > 300 or not hmac.compare_digest(f, firma(secreto, c, ts)):
            return False
        if ev in vistos:
            return False
        vistos.add(ev)
        return True
    verificadores["firma, ventana de 5 minutos e identificador visto"] = completo
    ataques = [
        ("cuerpo fabricado sin secreto", lambda: (b'{"evento":"entrega.creada","id":"evt_9"}', "00" * 32, ahora, ahora)),
        ("cuerpo alterado con firma antigua", lambda: (cuerpo.replace(b"7", b"8"), firma(secreto, cuerpo, ahora), ahora, ahora)),
        ("repetición inmediata de una entrega válida", lambda: (cuerpo, firma(secreto, cuerpo, ahora), ahora, ahora + 10)),
        ("repetición un día después", lambda: (cuerpo, firma(secreto, cuerpo, ahora), ahora, ahora + 86_400)),
        ("marca de tiempo cambiada, firma del cuerpo", lambda: (cuerpo, firma(secreto, cuerpo, None), ahora - 90_000, ahora)),
    ]
    tabla = {}
    for nv, fn in verificadores.items():
        vistos.clear()
        # primera entrega legítima (consume el identificador en el verificador completo)
        if nv.startswith("firma, ventana"):
            fn(cuerpo, firma(secreto, cuerpo, ahora), ahora, ahora)
        tabla[nv] = [bool(fn(*a())) for _, a in ataques]
    return {"experimento": "webhooks", "politicas": pol, "orden": orden, "ataques": [a for a, _ in ataques],
            "verificadores": {k: v for k, v in tabla.items()}}


# =========================================================================== SE-P20-C017 · Pruebas de API
def crear(payload, usuario, base, mut=None):
    """Manejador de POST /entregas. `mut` activa uno de los defectos (mutantes)."""
    if not isinstance(payload, dict):
        return 400, {"error": "forma"}
    t, p, curso = payload.get("titulo"), payload.get("peso"), payload.get("curso")
    if mut != "m01_sin_tipo_titulo" and not isinstance(t, str):
        return 400, {"error": "titulo"}
    if mut == "m02_titulo_vacio_ok":
        pass
    elif not t or len(t) > (121 if mut == "m03_limite_titulo" else 120):
        return 400, {"error": "titulo"}
    if mut != "m04_bool_es_int" and (isinstance(p, bool) or not isinstance(p, int)):
        return 400, {"error": "peso"}
    if p < 0 or p > (101 if mut == "m05_limite_peso" else 100):
        return 400, {"error": "peso"}
    if mut == "m06_peso_cero_invalido" and p == 0:
        return 400, {"error": "peso"}
    if curso not in base["cursos"] and mut != "m07_curso_inexistente_ok":
        return 404, {"error": "curso"}
    if mut != "m08_sin_dueno" and usuario not in base["matriculas"].get(curso, ()):
        return 404, {"error": "curso"}
    if mut == "m09_duplicado_ok":
        pass
    elif any(e["titulo"] == t and e["autor"] == usuario for e in base["entregas"]):
        return 409, {"error": "duplicada"}
    base["siguiente"] += 1
    e = {"id": base["siguiente"], "titulo": t, "peso": p, "curso": curso, "autor": usuario}
    if mut == "m10_sin_autor":
        e.pop("autor")
    base["entregas"].append(e)
    if mut == "m11_estado_200":
        return 200, e
    if mut == "m12_respuesta_sin_id":
        return 201, {k: v for k, v in e.items() if k != "id"}
    if mut == "m13_peso_como_texto":
        return 201, {**e, "peso": str(p)}
    if mut == "m14_expone_autor_interno":
        return 201, {**e, "autor": usuario, "hash_interno": "x"}
    return 201, e


MUTANTES = ["m01_sin_tipo_titulo", "m02_titulo_vacio_ok", "m03_limite_titulo", "m04_bool_es_int", "m05_limite_peso",
            "m06_peso_cero_invalido", "m07_curso_inexistente_ok", "m08_sin_dueno", "m09_duplicado_ok", "m10_sin_autor",
            "m11_estado_200", "m12_respuesta_sin_id", "m13_peso_como_texto", "m14_expone_autor_interno"]


def base_nueva() -> dict:
    return {"cursos": {1, 2}, "matriculas": {1: {"ana"}, 2: {"luis"}}, "entregas": [], "siguiente": 0}


def esquema_ok(r: dict) -> bool:
    return (set(r) == {"id", "titulo", "peso", "curso", "autor"} and isinstance(r["id"], int) and isinstance(r["titulo"], str)
            and isinstance(r["peso"], int) and isinstance(r["curso"], int) and isinstance(r["autor"], str))


def suite_ejemplos(mut, base_compartida=None) -> bool:
    """Devuelve True si la suite detecta el mutante (alguna prueba falla)."""
    b = base_nueva()
    try:
        s, r = crear({"titulo": "Informe", "peso": 30, "curso": 1}, "ana", b, mut)
        assert s == 201 and r["titulo"] == "Informe"
        s, r = crear({"titulo": "Otro", "peso": 10, "curso": 1}, "ana", b, mut)
        assert s == 201
        s, r = crear({"titulo": "Plan", "peso": 5, "curso": 2}, "luis", b, mut)
        assert s == 201 and r["peso"] == 5
        return False
    except AssertionError:
        return True


def suite_bordes(mut) -> bool:
    casos = [
        ({"titulo": "a" * 120, "peso": 100, "curso": 1}, "ana", 201),
        ({"titulo": "a" * 121, "peso": 10, "curso": 1}, "ana", 400),
        ({"titulo": "", "peso": 10, "curso": 1}, "ana", 400),
        ({"titulo": "x", "peso": 101, "curso": 1}, "ana", 400),
        ({"titulo": "x", "peso": -1, "curso": 1}, "ana", 400),
        ({"titulo": "x", "peso": 0, "curso": 1}, "ana", 201),
        ({"titulo": 5, "peso": 10, "curso": 1}, "ana", 400),
        ({"titulo": "x", "peso": True, "curso": 1}, "ana", 400),
        ({"titulo": "x", "peso": 10, "curso": 99}, "ana", 404),
        ({"titulo": "x", "peso": 10, "curso": 2}, "ana", 404),
    ]
    for payload, usuario, esperado in casos:
        s, _ = crear(payload, usuario, base_nueva(), mut)
        if s != esperado:
            return True
    b = base_nueva()
    crear({"titulo": "dup", "peso": 10, "curso": 1}, "ana", b, mut)
    s, _ = crear({"titulo": "dup", "peso": 10, "curso": 1}, "ana", b, mut)
    return s != 409


def suite_contrato(mut) -> bool:
    """Solo comprueba la forma de las respuestas exitosas con el esquema y el código documentado."""
    b = base_nueva()
    s, r = crear({"titulo": "Informe", "peso": 30, "curso": 1}, "ana", b, mut)
    return s != 201 or not esquema_ok(r)


def suite_propiedades(mut, n: int = 2000) -> bool:
    rng = random.Random(1818)
    for _ in range(n):
        b = base_nueva()
        titulo = rng.choice([None, 5, "", "a" * rng.choice([1, 50, 120, 121, 200]), "t" + str(rng.randrange(5))])
        peso = rng.choice([None, True, "9", -1, 0, rng.randrange(0, 101), 100, 101, 1000])
        curso = rng.choice([1, 2, 3, None])
        usuario = rng.choice(["ana", "luis", "nadie"])
        valido = (isinstance(titulo, str) and 0 < len(titulo) <= 120 and isinstance(peso, int) and not isinstance(peso, bool)
                  and 0 <= peso <= 100 and curso in (1, 2) and usuario == {1: "ana", 2: "luis"}.get(curso))
        s, r = crear({"titulo": titulo, "peso": peso, "curso": curso}, usuario, b, mut)
        if valido and not (s == 201 and esquema_ok(r)):
            return True
        if not valido and s < 400:
            return True
        if not valido and (not isinstance(r, dict) or set(r) != {"error"}):
            return True
        if valido:
            s2, _ = crear({"titulo": titulo, "peso": peso, "curso": curso}, usuario, b, mut)
            if s2 != 409:
                return True
    return False


def lineas_cubiertas(prueba) -> tuple[int, int]:
    """Cobertura de líneas de `crear` al ejecutar la suite sin mutación."""
    codigo = crear.__code__
    todas = {ln for _, _, ln in codigo.co_lines() if ln}
    vistas: set[int] = set()
    def traza(frame, evento, arg):
        if frame.f_code is codigo:
            if evento == "line":
                vistas.add(frame.f_lineno)
            return traza
        return None
    sys.settrace(traza)
    try:
        prueba(None)
    finally:
        sys.settrace(None)
    return len(vistas & todas), len(todas)


def orden_de_pruebas(aislada: bool, rng: random.Random) -> int:
    """200 órdenes aleatorias de cuatro pruebas que comparten (o no) una misma base."""
    fallos = 0
    for _ in range(200):
        orden = [0, 1, 2, 3]
        rng.shuffle(orden)
        compartida = base_nueva()
        roto = False
        for i in orden:
            b = base_nueva() if aislada else compartida
            if i == 0:
                s, _ = crear({"titulo": "A", "peso": 1, "curso": 1}, "ana", b)
                roto |= s != 201
            elif i == 1:
                crear({"titulo": "A", "peso": 1, "curso": 1}, "ana", b)
                s, _ = crear({"titulo": "A", "peso": 1, "curso": 1}, "ana", b)
                roto |= s != 409
            elif i == 2:
                s, r = crear({"titulo": "B", "peso": 2, "curso": 2}, "luis", b)
                roto |= not (s == 201 and r["id"] == 1)
            else:
                roto |= len(b["entregas"]) != 0
        fallos += roto
    return fallos


def detecta(fn, mutante) -> bool:
    """Una suite detecta un mutante si alguna comprobación falla o si el código mutado lanza una excepción."""
    try:
        return fn(mutante)
    except Exception:
        return True


def exp_pruebas() -> dict:
    suites = {
        "ejemplos del camino feliz": suite_ejemplos,
        "contrato de las respuestas": suite_contrato,
        "ejemplos y bordes": suite_bordes,
        "propiedades con 2 000 entradas": suite_propiedades,
    }
    res = {}
    for nombre, fn in suites.items():
        t0 = time.perf_counter()
        muertos = [m for m in MUTANTES if detecta(fn, m)]
        dt = (time.perf_counter() - t0) * 1000
        cub = lineas_cubiertas(fn)
        res[nombre] = {"detectados": len(muertos), "de": len(MUTANTES), "supervivientes": [m for m in MUTANTES if m not in muertos],
                       "lineas_cubiertas": cub[0], "lineas_totales": cub[1], "ms": round(dt, 1),
                       "falsos_positivos": 1 if fn(None) else 0}
    union = {m for fn in (suite_bordes, suite_contrato) for m in MUTANTES if detecta(fn, m)}
    res["bordes y contrato juntos"] = {"detectados": len(union), "de": len(MUTANTES), "supervivientes": [m for m in MUTANTES if m not in union]}
    orden = {"base compartida": orden_de_pruebas(False, random.Random(1919)), "base aislada por prueba": orden_de_pruebas(True, random.Random(1919))}
    return {"experimento": "pruebas", "mutantes": len(MUTANTES), "suites": res, "ordenes_con_fallo_de_200": orden}


EXPERIMENTOS = {"oauth": exp_oauth, "paginacion": exp_paginacion, "versionado": exp_versionado, "webhooks": exp_webhooks, "pruebas": exp_pruebas}

if __name__ == "__main__":
    pedido = sys.argv[1] if len(sys.argv) > 1 else "todo"
    for nombre, fn in EXPERIMENTOS.items():
        if pedido in ("todo", nombre):
            print(json.dumps(fn(), ensure_ascii=False))
