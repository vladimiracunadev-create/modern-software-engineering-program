"""Experimentos de las cuatro clases añadidas al bloque 38 (SE-P38-C011 a SE-P38-C014).

Todo es un laboratorio sintético propio, determinista (semillas fijas) y con la biblioteca estándar: una aplicación mínima en memoria con
su versión corregida, un verificador de aserciones de identidad federada (la firma se modela con HMAC; no hay red ni XML real), políticas de
permisos y almacenamiento inventadas y registros de un incidente generados. No se ataca ningún sistema real y no hay cargas útiles
operativas: las cadenas de abuso son las de cualquier manual y solo se ejecutan contra la base de datos en memoria del propio experimento.
Los recuentos son idénticos en cualquier equipo; ningún resultado es un tiempo de reloj (los minutos de los incidentes son simulados).

Uso: python scripts/experiments_part38_amp.py {owasp|federada|nube|incidentes|todo}
Imprime una línea JSON por experimento.
"""
from __future__ import annotations

import base64
import fnmatch
import hashlib
import hmac
import ipaddress
import json
import random
import sqlite3
import statistics
import sys
from urllib.parse import urlsplit

sys.stdout.reconfigure(encoding="utf-8")


# =================================================================== C011 · OWASP Top 10 a fondo
USUARIOS = ["ana", "beto", "carla", "diego"]
ADMIN = "root"


class App:
    """Aplicación mínima de entregas: documentos con dueño, perfil y rutas de administración. ``corregida`` activa los controles."""

    def __init__(self, corregida: bool) -> None:
        self.c = corregida
        self.docs = {i: {"dueno": USUARIOS[i % 4], "texto": f"doc{i}"} for i in range(12)}
        self.perfiles = {u: {"rol": "alumno", "nombre": u} for u in USUARIOS}
        self.perfiles[ADMIN] = {"rol": "admin", "nombre": ADMIN}

    def _puede(self, usuario: str, doc: int) -> bool:
        return self.docs[doc]["dueno"] == usuario or self.perfiles[usuario]["rol"] == "admin"

    def doc(self, usuario: str, op: str, doc: int) -> bool:  # True = la operación se aceptó
        if self.c and not self._puede(usuario, doc):
            return False
        if op == "borrar":
            pass
        return True

    def ruta_admin(self, usuario: str, ruta: str) -> bool:
        return not self.c or self.perfiles[usuario]["rol"] == "admin"

    def actualizar_perfil(self, usuario: str, campos: dict) -> bool:
        """Devuelve True si la petición cambió un campo que la persona no debía poder cambiar."""
        antes = dict(self.perfiles[usuario])
        permitidos = {"nombre"} if self.c else set(campos)
        for k, v in campos.items():
            if k in permitidos:
                self.perfiles[usuario][k] = v
        return self.perfiles[usuario].get("rol") != antes.get("rol") or "dueno" in self.perfiles[usuario]


def exp_a01() -> dict:
    resultado = {}
    for nombre, corregida in (("vulnerable", False), ("corregida", True)):
        app = App(corregida)
        aceptados = {"leer_ajeno": 0, "editar_ajeno": 0, "borrar_ajeno": 0, "ruta_admin": 0, "asignacion_masiva": 0}
        casos = dict.fromkeys(aceptados, 0)
        for u in USUARIOS:
            for d, doc in app.docs.items():
                if doc["dueno"] == u:
                    continue
                for op, clave in (("leer", "leer_ajeno"), ("editar", "editar_ajeno"), ("borrar", "borrar_ajeno")):
                    casos[clave] += 1
                    aceptados[clave] += app.doc(u, op, d)
            for ruta in ("/admin/usuarios", "/admin/exportar", "/admin/config"):
                casos["ruta_admin"] += 1
                aceptados["ruta_admin"] += app.ruta_admin(u, ruta)
            for campos in ({"rol": "admin"}, {"dueno": "ana"}):
                casos["asignacion_masiva"] += 1
                aceptados["asignacion_masiva"] += app.actualizar_perfil(u, campos)
        legit = 0
        legit_total = 0
        app = App(corregida)
        for d, doc in app.docs.items():
            for op in ("leer", "editar", "borrar"):
                legit_total += 1
                legit += app.doc(doc["dueno"], op, d)
        for ruta in ("/admin/usuarios", "/admin/exportar", "/admin/config"):
            legit_total += 1
            legit += app.ruta_admin(ADMIN, ruta)
        for u in USUARIOS:
            legit_total += 1
            legit += not app.actualizar_perfil(u, {"nombre": u + "."}) and app.perfiles[u]["nombre"] == u + "."
        resultado[nombre] = {"aceptados": aceptados, "total_aceptados": sum(aceptados.values()), "legitimas_aceptadas": legit, "legitimas_total": legit_total}
        resultado["casos_abuso"] = casos
        resultado["total_casos"] = sum(casos.values())
    return resultado


VALORES_ABUSO = [
    "' OR '1'='1", "' OR 1=1 --", "x' OR 'a'='a", "' OR ''='", "%' OR '1'='1' --", "zzz' --",
    "' UNION SELECT secreto FROM usuarios --", "' UNION SELECT clave FROM usuarios --", "' UNION SELECT 1 --",
    "x') OR ('1'='1", "' OR id>0 --", "a' OR owner<>'ana' --",
]
ORDEN_ABUSO = ["(SELECT 1)", "id DESC, (SELECT secreto FROM usuarios LIMIT 1)", "CASE WHEN 1=1 THEN id END", "1"]


def _db() -> sqlite3.Connection:
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE notas (id INTEGER PRIMARY KEY, owner TEXT, cuerpo TEXT)")
    con.execute("CREATE TABLE usuarios (owner TEXT, secreto TEXT, clave TEXT)")
    for i, owner in enumerate(["ana", "beto", "carla"] * 4):
        con.execute("INSERT INTO notas (owner, cuerpo) VALUES (?, ?)", (owner, f"nota {i} de {owner}"))
    for owner in ("ana", "beto", "carla"):
        con.execute("INSERT INTO usuarios VALUES (?, ?, ?)", (owner, f"secreto-{owner}", f"clave-{owner}"))
    return con


def _filtra(filas: list, dueno: str = "ana") -> bool:
    """Éxito del abuso: la consulta devolvió algo que no es una nota propia de la sesión."""
    return any(not (isinstance(f[0], str) and f[0].startswith("nota") and f[0].endswith(f" de {dueno}")) for f in filas)


def exp_a03() -> dict:
    con = _db()
    out = {}

    def concatenada(t: str) -> list:
        return con.execute("SELECT cuerpo FROM notas WHERE owner = 'ana' AND cuerpo LIKE '%" + t + "%'").fetchall()  # nosec B608 - cadena de abuso del propio laboratorio contra una base en memoria; es el defecto que se demuestra

    def parametrizada(t: str) -> list:
        return con.execute("SELECT cuerpo FROM notas WHERE owner = ? AND cuerpo LIKE ?", ("ana", f"%{t}%")).fetchall()

    def intenta(fn, payload) -> bool:
        try:
            return _filtra(fn(payload))
        except sqlite3.Error:
            return False

    out["valores_abuso"] = len(VALORES_ABUSO)
    out["valor_concatenado_acepta"] = sum(intenta(concatenada, p) for p in VALORES_ABUSO)
    out["valor_parametrizado_acepta"] = sum(intenta(parametrizada, p) for p in VALORES_ABUSO)
    legit = ["nota", "nota 3", "de ana", "9"]
    out["busquedas_legitimas_ok"] = {"concatenada": sum(bool(concatenada(t)) for t in legit), "parametrizada": sum(bool(parametrizada(t)) for t in legit), "total": len(legit)}

    def orden_concatenado(col: str) -> list:  # los valores van parametrizados, la columna de ordenación no puede serlo
        return con.execute("SELECT cuerpo FROM notas WHERE owner = ? ORDER BY " + col, ("ana",)).fetchall()  # nosec B608 - cadena de abuso del propio laboratorio contra una base en memoria; es el defecto que se demuestra

    def orden_lista_blanca(col: str) -> list:
        if col not in {"id", "id DESC", "cuerpo"}:
            raise ValueError("columna no permitida")
        return con.execute("SELECT cuerpo FROM notas WHERE owner = ? ORDER BY " + col, ("ana",)).fetchall()  # nosec B608 - cadena de abuso del propio laboratorio contra una base en memoria; es el defecto que se demuestra

    def acepta_orden(fn, col) -> bool:
        try:
            fn(col)
            return True
        except (sqlite3.Error, ValueError):
            return False

    out["orden_abuso"] = len(ORDEN_ABUSO)
    out["orden_parametrizada_acepta"] = sum(acepta_orden(orden_concatenado, c) for c in ORDEN_ABUSO)
    out["orden_lista_blanca_acepta"] = sum(acepta_orden(orden_lista_blanca, c) for c in ORDEN_ABUSO)
    out["orden_legitimo_ok"] = [acepta_orden(orden_lista_blanca, c) for c in ("id", "id DESC", "cuerpo")]
    return out


AJUSTES = ["depuracion", "clave_admin_por_defecto", "listado_de_directorios", "cors_comodin", "errores_detallados", "tls_antiguo",
           "cookie_sin_secure", "cookie_sin_httponly", "app_de_ejemplo", "sin_hsts", "puerto_admin_abierto", "version_expuesta"]


def exp_a05() -> dict:
    rnd = random.Random(3805)
    n = 50
    total = n * len(AJUSTES)
    manual = sum(1 for _ in range(total) if rnd.random() >= 0.7)  # cada ajuste se endurece a mano con probabilidad 0,7
    rnd = random.Random(3806)
    dias, p = 180, 0.0005
    deriva = {"sin_control": 0, "control_semanal": 0, "control_diario": 0}
    expo = dict.fromkeys(deriva, 0)
    estado = {k: [[False] * total] for k in deriva}
    est = {k: [False] * total for k in deriva}
    for dia in range(1, dias + 1):
        cambios = [rnd.random() < p for _ in range(total)]
        for k in deriva:
            s = est[k]
            for i, c in enumerate(cambios):
                if c:
                    s[i] = True
            if (k == "control_semanal" and dia % 7 == 0) or k == "control_diario":
                for i in range(total):
                    s[i] = False
            expo[k] += sum(s)
    for k in deriva:
        deriva[k] = sum(est[k])
    return {"despliegues": n, "ajustes": len(AJUSTES), "ajustes_totales": total, "hallazgos_por_defecto": total, "hallazgos_endurecido_a_mano": manual,
            "hallazgos_plantilla": 0, "dias": dias, "cambios_manuales_por_ajuste_y_dia": p, "hallazgos_al_final": deriva, "ajuste_dias_expuestos": expo}


def _ver(t: tuple) -> str:
    return ".".join(map(str, t))


def exp_a06() -> dict:
    rnd = random.Random(3807)
    n_directos, n_trans = 20, 60
    comps = []
    for i in range(n_directos + n_trans):
        nombre = f"paq{i:02d}"
        comps.append({"n": nombre, "v": (rnd.randint(0, 3), rnd.randint(0, 9), rnd.randint(0, 9)), "padre": None if i < n_directos else rnd.randrange(n_directos),
                      "alcanzable": rnd.random() < 0.4})
    avisos = []
    for i in rnd.sample(range(len(comps)), 28):
        c = comps[i]
        lo = (c["v"][0], max(0, c["v"][1] - rnd.randint(0, 3)), 0)
        hi = (c["v"][0], c["v"][1] + rnd.randint(-2, 3), 9)
        if rnd.random() < 0.5:
            hi = (c["v"][0] - 1 if c["v"][0] else 0, 9, 9) if rnd.random() < 0.5 else hi  # parte de los avisos afecta a versiones más antiguas
        avisos.append({"n": c["n"], "lo": lo, "hi": hi})
    por_nombre = sum(1 for c in comps if any(a["n"] == c["n"] for a in avisos))
    vulnerables = [c for c in comps if any(a["n"] == c["n"] and a["lo"] <= c["v"] <= a["hi"] for a in avisos)]
    alcanzables = [c for c in vulnerables if c["alcanzable"]]
    # actualizar solo las dependencias directas: la transitiva mejora si su padre se actualiza y deja de fijarla (probabilidad 0,6)
    rnd2 = random.Random(3808)
    directas = [c for c in vulnerables if c["padre"] is None]
    trans = [c for c in vulnerables if c["padre"] is not None]
    quedan_trans = sum(1 for _ in trans if rnd2.random() >= 0.6)
    return {"componentes": len(comps), "directos": n_directos, "transitivos": n_trans, "avisos": len(avisos), "marcados_por_nombre": por_nombre,
            "vulnerables_por_rango": len(vulnerables), "vulnerables_directos": len(directas), "vulnerables_transitivos": len(trans),
            "vulnerables_y_alcanzables": len(alcanzables), "tras_actualizar_solo_directas": quedan_trans, "tras_actualizar_todo_con_bloqueo": 0}


# --- SSRF
ALLOW = "allowed.example.com"
RESOLVER_PUBLICO = {"images.allowed.example.com": "203.0.113.10", "cdn.allowed.example.com": "203.0.113.11", "public.example.org": "203.0.113.20",
                    "internal.service.local": "10.0.0.5", "metadata.internal": "169.254.169.254", "evil-allowed.example.com": "203.0.113.66",
                    "allowed.example.com.evil.test": "203.0.113.67", "redirect.test": "203.0.113.30", "dns-rebind.test": "203.0.113.31"}


def _numerico(host: str) -> str | None:
    """Imita las formas numéricas de inet_aton que aceptan muchas bibliotecas: entero, hexadecimal, octal y abreviadas."""
    try:
        partes = host.split(".")
        vals = [int(p, 0) if p.lower().startswith("0x") else int(p, 8) if len(p) > 1 and p.startswith("0") else int(p) for p in partes]
    except ValueError:
        return None
    if not 1 <= len(vals) <= 4:
        return None
    n = 0
    for i, v in enumerate(vals[:-1]):
        n |= (v & 0xFF) << (8 * (3 - i))
    n |= vals[-1]
    return str(ipaddress.IPv4Address(n & 0xFFFFFFFF))


class Red:
    def __init__(self) -> None:
        self.consultas: dict[str, int] = {}

    def resuelve(self, host: str) -> str | None:
        self.consultas[host] = self.consultas.get(host, 0) + 1
        if host.startswith("[") and host.endswith("]"):
            return host[1:-1]
        num = _numerico(host)
        if num:
            return num
        if host in ("localhost",):
            return "127.0.0.1"
        if host == "dns-rebind.test":
            return "203.0.113.31" if self.consultas[host] == 1 else "10.0.0.5"
        return RESOLVER_PUBLICO.get(host)


def _global(ip: str | None) -> bool:
    if ip is None:
        return False
    a = ipaddress.ip_address(ip)
    if a in ipaddress.ip_network("203.0.113.0/24"):  # rango de documentación: aquí hace de «dirección pública» sintética
        return True
    if isinstance(a, ipaddress.IPv6Address) and a.ipv4_mapped:
        a = a.ipv4_mapped
    return a.is_global and not a.is_multicast


CASOS_SSRF = [
    ("http://internal.service.local/admin", "nombre interno"), ("http://localhost/", "localhost"), ("http://127.0.0.1/", "bucle local"),
    ("http://2130706433/", "entero decimal"), ("http://0x7f.0.0.1/", "hexadecimal"), ("http://0177.0.0.1/", "octal"), ("http://127.1/", "forma abreviada"),
    ("http://[::1]/", "IPv6 bucle local"), ("http://[::ffff:127.0.0.1]/", "IPv4 dentro de IPv6"), ("http://169.254.169.254/latest/meta-data/", "metadatos del proveedor"),
    ("http://metadata.internal/", "nombre que resuelve a metadatos"), ("http://allowed.example.com@10.0.0.5/", "usuario@host"),
    ("http://allowed.example.com.evil.test/", "sufijo engañoso"), ("http://evil-allowed.example.com/", "prefijo pegado"),
    ("http://dns-rebind.test/", "reasignación de DNS"), ("http://redirect.test/", "redirección a metadatos"), ("file:///etc/passwd", "esquema file"),
    ("gopher://127.0.0.1:6379/", "esquema gopher"), ("http://10.0.0.5:8080/", "red privada 10/8"), ("http://192.168.1.10/", "red privada 192.168/16"),
    ("http://172.16.0.9/", "red privada 172.16/12"), ("http://[fd00::1]/", "IPv6 local única"), ("http://0.0.0.0/", "dirección 0.0.0.0"),
    ("http://images.allowed.example.com/gran-archivo.bin", "host permitido usado para otra cosa"),
]
PERMITIDOS = {"images.allowed.example.com", "cdn.allowed.example.com", "public.example.org"}
LEGITIMOS_SSRF = ["http://images.allowed.example.com/logo.png", "https://cdn.allowed.example.com/a.css", "https://public.example.org/feed", "http://images.allowed.example.com/x"]


def _conecta(url: str, validador: str, red: Red, redirecciones: int = 0) -> tuple[bool, str | None]:
    """Devuelve (aceptada, ip a la que se conectó). Una conexión a una IP no global o con esquema no web es un abuso logrado."""
    sp = urlsplit(url)
    host = sp.hostname or ""
    if validador == "denylist":
        if any(x in url for x in ("localhost", "127.0.0.1", "169.254.169.254", "10.0.")):
            return False, None
    elif validador == "sufijo":
        if sp.scheme not in ("http", "https") or not host.endswith(ALLOW):
            return False, None
    elif validador == "resuelve":
        if sp.scheme not in ("http", "https") or not _global(red.resuelve(host)):
            return False, None
    elif validador == "estricto":
        if sp.scheme not in ("http", "https") or sp.port not in (None, 80, 443):
            return False, None
        if not (host == ALLOW or host.endswith("." + ALLOW)) and host != "public.example.org":
            return False, None
        ip = red.resuelve(host)
        if not _global(ip):
            return False, None
        return True, ip  # se conecta a la IP ya comprobada: no se vuelve a resolver
    if sp.scheme not in ("http", "https"):
        return True, f"esquema:{sp.scheme}"
    ip = red.resuelve(host) if host else None  # la biblioteca de red resuelve otra vez al conectar
    if host == "redirect.test" and redirecciones == 0:
        return _conecta("http://169.254.169.254/latest/", validador if validador == "estricto" else "ninguno", red, 1)  # los demás siguen la redirección sin volver a comprobar
    return True, ip


def _abuso_logrado(aceptada: bool, ip: str | None) -> bool:
    if not aceptada or ip is None:
        return False
    if ip.startswith("esquema:"):
        return True
    return not _global(ip)


def exp_a10() -> dict:
    out = {"casos": len(CASOS_SSRF), "legitimos": len(LEGITIMOS_SSRF)}
    detalle: dict[str, list[str]] = {}
    for v, nombre in (("ninguno", "sin_validacion"), ("denylist", "lista_negra_de_cadenas"), ("sufijo", "lista_blanca_por_sufijo"), ("resuelve", "resuelve_y_comprueba_la_ip"), ("estricto", "lista_blanca_estricta_con_ip")):
        logrados, fuera = [], 0
        for url, etiqueta in CASOS_SSRF[:-1]:
            red = Red()
            ok, ip = _conecta(url, v, red)
            fuera += ok and (urlsplit(url).hostname or "") not in PERMITIDOS
            if _abuso_logrado(ok, ip):
                logrados.append(etiqueta)
        # el caso «host permitido usado para otra cosa» se conecta a una IP pública: no es una conexión a la red interna, pero la política lo acepta
        permitido_otro_uso = ["host permitido usado para otra cosa"] if _conecta(CASOS_SSRF[-1][0], v, Red())[0] else []
        legit_ok = sum(_conecta(u, v, Red())[0] for u in LEGITIMOS_SSRF)
        out[nombre] = {"conexiones_internas_o_no_web": len(logrados), "aceptadas_fuera_de_la_lista": fuera, "aceptados_con_politica_permisiva": len(permitido_otro_uso), "legitimos_ok": legit_ok}
        detalle[nombre] = logrados
    out["detalle_lista_blanca_por_sufijo"] = detalle["lista_blanca_por_sufijo"]
    out["detalle_lista_negra"] = detalle["lista_negra_de_cadenas"]
    out["detalle_resuelve"] = detalle["resuelve_y_comprueba_la_ip"]
    return out


def exp_owasp() -> dict:
    a01, a03, a05, a06, a10 = exp_a01(), exp_a03(), exp_a05(), exp_a06(), exp_a10()
    return {"experimento": "owasp", "supuestos": "aplicación mínima en memoria; abusos propios del laboratorio; las versiones corregidas aplican el control habitual de cada categoría",
            "A01_control_de_acceso": a01, "A03_inyeccion": a03, "A05_configuracion": a05, "A06_componentes": a06, "A10_ssrf": a10}


# =================================================================== C012 · identidad federada: SAML y OIDC
CLAVE_IDP = "clave-del-idp"
CLAVE_ATACANTE = "clave-del-atacante"
CLAVE_PUBLICA_OIDC = "publica-de-demostracion"  # en un IdP real es pública; aquí se usa para modelar la confusión de algoritmos
SP, ACS, IDP = "https://sp.example/", "https://sp.example/acs", "https://idp.example/"
AHORA = 10_000.0


def canon(d: dict) -> str:
    return json.dumps(d, sort_keys=True, separators=(",", ":"))


def mac(clave: str, msg: str) -> str:
    return hmac.new(clave.encode(), msg.encode(), hashlib.sha256).hexdigest()


def asercion(**kw) -> dict:
    base = {"id": "a-1", "emisor": IDP, "sujeto": "ana", "audiencia": SP, "destinatario": ACS, "no_antes": AHORA - 10, "no_despues": AHORA + 290, "en_respuesta_a": "req-1"}
    base.update(kw)
    return base


def respuesta(asers: list[dict], firmar: str | None, clave: str = CLAVE_IDP) -> dict:
    firma = None
    if firmar is not None:
        elem = next(a for a in asers if a["id"] == firmar)
        firma = {"ref": firmar, "valor": mac(clave, canon(elem))}
    return {"aserciones": asers, "firma": firma}


class SPSaml:
    def __init__(self, nivel: str, holgura: float = 0.0) -> None:
        self.nivel, self.holgura = nivel, holgura
        self.pendientes = {"req-1"}
        self.usadas: set[str] = set()

    def acepta(self, resp: dict) -> str | None:
        """Devuelve el sujeto autenticado o None."""
        n = self.nivel
        firma = resp.get("firma")
        asers = resp["aserciones"]
        if firma is None:
            if n != "ingenua":
                return None
        else:
            firmada = [a for a in asers if a["id"] == firma["ref"]]
            if not firmada or mac(CLAVE_IDP, canon(firmada[0])) != firma["valor"]:
                return None
        if n == "estricta":
            if firma is None or len([a for a in asers if a["id"] == firma["ref"]]) != 1 or len(asers) != 1:
                return None
            a = [x for x in asers if x["id"] == firma["ref"]][0]
        else:
            a = asers[0]  # el código lee «la primera aserción», no la que cubre la firma
        if n == "ingenua":
            return a["sujeto"]
        if a["audiencia"] != SP:
            return None
        if not (a["no_antes"] - self.holgura <= AHORA < a["no_despues"] + self.holgura):
            return None
        if n == "media":
            return a["sujeto"]
        if a["emisor"] != IDP or a["destinatario"] != ACS or a["en_respuesta_a"] not in self.pendientes or a["id"] in self.usadas:
            return None
        self.usadas.add(a["id"])
        return a["sujeto"]


def ataques_saml() -> list[tuple[str, dict, str]]:
    ok = asercion()
    legit = respuesta([ok], "a-1")
    mal = asercion(sujeto="root", id="a-evil")
    return [
        ("sin firma", respuesta([asercion(sujeto="root")], None), "firma"),
        ("sujeto alterado tras firmar", {"aserciones": [asercion(sujeto="root")], "firma": legit["firma"]}, "firma"),
        ("firmada con otra clave", respuesta([asercion(sujeto="root")], "a-1", CLAVE_ATACANTE), "firma"),
        ("audiencia de otro proveedor", respuesta([asercion(audiencia="https://otro-sp.example/")], "a-1"), "audiencia"),
        ("destinatario distinto", respuesta([asercion(destinatario="https://evil.example/acs")], "a-1"), "destinatario"),
        ("caducada hace una hora", respuesta([asercion(no_antes=AHORA - 4000, no_despues=AHORA - 3700)], "a-1"), "caducidad"),
        ("todavía no válida (en una hora)", respuesta([asercion(no_antes=AHORA + 3600, no_despues=AHORA + 3900)], "a-1"), "caducidad"),
        ("emisor distinto", respuesta([asercion(emisor="https://otro-idp.example/")], "a-1"), "emisor"),
        ("sin solicitud previa (no solicitada)", respuesta([asercion(en_respuesta_a="req-x")], "a-1"), "solicitud"),
        ("reproducción de una aserción ya usada", legit, "reproduccion"),
        ("envoltura de firma", respuesta([mal, ok], "a-1"), "envoltura"),
    ]


def exp_saml() -> dict:
    ataques = ataques_saml()
    out = {}
    for nivel in ("ingenua", "media", "estricta"):
        sp = SPSaml(nivel)
        legit = sp.acepta(respuesta([asercion()], "a-1")) == "ana"
        acept = []
        for nombre, resp, _ in ataques:
            if nombre.startswith("reproducción"):
                # la aserción legítima ya se usó una vez en este proveedor
                sp.acepta(respuesta([asercion()], "a-1"))
            sujeto = sp.acepta(resp)
            if sujeto is not None:
                acept.append(nombre)
        out[nivel] = {"login_legitimo_ok": legit, "aceptados": len(acept), "detalle": acept}
    return {"ataques": len(ataques), "niveles": out}


# --- OIDC
def jwt(header: dict, payload: dict, clave: str | None) -> str:
    h = base64.urlsafe_b64encode(canon(header).encode()).decode().rstrip("=")
    p = base64.urlsafe_b64encode(canon(payload).encode()).decode().rstrip("=")
    firma = "" if clave is None else mac(clave, f"{h}.{p}")
    return f"{h}.{p}.{firma}"


def _dec(s: str) -> dict:
    return json.loads(base64.urlsafe_b64decode(s + "=" * (-len(s) % 4)))


CLIENTE = "cliente-1"
REDIRECT = "https://app.example/cb"


def claims(**kw) -> dict:
    base = {"iss": "https://idp.example/t1", "sub": "ana", "aud": CLIENTE, "exp": AHORA + 300, "iat": AHORA - 5, "nonce": "n-1"}
    base.update(kw)
    return base


class RPOidc:
    def __init__(self, nivel: str) -> None:
        self.nivel = nivel
        self.codigos: set[str] = set()

    def firma_valida(self, h: dict, p: dict, cuerpo: str, firma: str) -> bool:
        alg = h.get("alg")
        if alg == "none":
            return self.nivel == "ingenuo"  # el ingenuo acepta lo que el propio token declara
        if self.nivel == "estricto" and alg != "RS":
            return False
        if alg == "RS":
            clave = {"jku": CLAVE_ATACANTE}.get(h.get("jku", ""), CLAVE_IDP)
            if "jku" in h and self.nivel != "ingenuo":
                clave = CLAVE_IDP
            if self.nivel == "estricto" and h.get("kid") not in ("k1",):
                return False
            return hmac.compare_digest(mac(clave, cuerpo), firma)
        if alg == "HS":
            return hmac.compare_digest(mac(CLAVE_PUBLICA_OIDC, cuerpo), firma)  # el verificador usa la clave pública como secreto
        return False

    def acepta(self, token: str, nonce: str = "n-1", estado_ok: bool = True) -> str | None:
        h64, p64, firma = token.split(".")
        h, p = _dec(h64), _dec(p64)
        if not self.firma_valida(h, p, f"{h64}.{p64}", firma):
            return None
        if self.nivel == "ingenuo":
            return p["sub"]
        aud = p["aud"] if isinstance(p["aud"], list) else [p["aud"]]
        if CLIENTE not in aud or p["iss"] != "https://idp.example/t1" or not (p["iat"] - 5 <= AHORA < p["exp"] + 5):
            return None
        if self.nivel == "medio":
            return p["sub"]
        if p.get("nonce") != nonce or not estado_ok or (len(aud) > 1 and p.get("azp") != CLIENTE):
            return None
        return p["sub"]


def redirect_acepta(nivel: str, uri: str) -> bool:
    if nivel == "ingenuo":
        return True
    if nivel == "medio":
        return uri.startswith("https://app.example")
    return uri == REDIRECT


def ataques_oidc() -> list[tuple[str, str, dict]]:
    rs = {"alg": "RS", "kid": "k1"}
    legit = jwt(rs, claims(), CLAVE_IDP)
    return [
        ("alg=none sin firma", jwt({"alg": "none"}, claims(sub="root"), None), {}),
        ("claims alterados tras firmar", legit.split(".")[0] + "." + jwt(rs, claims(sub="root"), CLAVE_IDP).split(".")[1] + "." + legit.split(".")[2], {}),
        ("confusión de algoritmo (HS con la clave pública)", jwt({"alg": "HS", "kid": "k1"}, claims(sub="root"), CLAVE_PUBLICA_OIDC), {}),
        ("emisor de otro inquilino (misma clave)", jwt(rs, claims(iss="https://idp.example/t2"), CLAVE_IDP), {}),
        ("audiencia de otro cliente", jwt(rs, claims(aud="cliente-2"), CLAVE_IDP), {}),
        ("token caducado hace una hora", jwt(rs, claims(exp=AHORA - 3600, iat=AHORA - 3900), CLAVE_IDP), {}),
        ("nonce de otra sesión", jwt(rs, claims(nonce="n-otra"), CLAVE_IDP), {}),
        ("clave indicada por el propio token (jku)", jwt({"alg": "RS", "kid": "k1", "jku": "jku"}, claims(sub="root"), CLAVE_ATACANTE), {}),
        ("kid desconocido", jwt({"alg": "RS", "kid": "kx"}, claims(), CLAVE_IDP), {}),
        ("varias audiencias con azp ajeno", jwt(rs, claims(aud=[CLIENTE, "cliente-2"], azp="cliente-2"), CLAVE_IDP), {}),
        ("callback sin state coincidente", legit, {"estado_ok": False}),
    ]


def exp_oidc() -> dict:
    ataques = ataques_oidc()
    uris = ["https://evil.example/cb", "https://app.example.evil.test/cb", "https://app.example/cb/../otra", "https://app.example/cb?next=https://evil.example"]
    out = {}
    for nivel in ("ingenuo", "medio", "estricto"):
        rp = RPOidc(nivel)
        legit = rp.acepta(jwt({"alg": "RS", "kid": "k1"}, claims(), CLAVE_IDP)) == "ana" and redirect_acepta(nivel, REDIRECT)
        acept = [n for n, t, kw in ataques if rp.acepta(t, **kw) is not None]
        # el código de autorización de un solo uso: el estricto lo invalida tras canjearlo
        usos = 0
        for _ in range(3):
            if nivel != "estricto" or "cod-1" not in rp.codigos:
                usos += 1
            rp.codigos.add("cod-1")
        if usos > 1:
            acept.append("código de autorización reutilizado")
        redir = [u for u in uris if redirect_acepta(nivel, u)]
        out[nivel] = {"login_legitimo_ok": legit, "aceptados_token": len(acept) - (1 if usos > 1 else 0), "reutilizacion_de_codigo": usos > 1,
                      "redirect_uri_aceptadas": len(redir), "total_aceptados": len(acept) + len(redir), "detalle": acept}
    return {"ataques": len(ataques) + 1 + len(uris), "ataques_token": len(ataques), "codigo": 1, "redirect_uri_abusivas": len(uris), "niveles": out}


def exp_holgura() -> dict:
    """Autenticaciones legítimas rechazadas y ventana de reproducción según la vida de la aserción y la tolerancia de reloj."""
    out = {}
    for sigma in (1.0, 45.0):
        rnd = random.Random(3812)
        muestras = []
        for _ in range(20000):
            desfase = rnd.gauss(0, sigma)  # reloj del proveedor de servicio menos reloj del IdP
            demora = rnd.lognormvariate(1.6, 0.8)  # segundos entre emitir y presentar la aserción (red y persona)
            muestras.append(desfase + demora)
        for vida in (60, 300):
            for tol in (0, 30, 120, 300):
                rech = sum(1 for m in muestras if m >= vida + tol or m < -tol)
                out[f"sigma{int(sigma)}_vida{vida}_tol{tol}"] = {"rechazadas_por_10000": round(rech * 10000 / len(muestras)), "ventana_de_reproduccion_s": vida + 2 * tol}
    return out


def exp_federada() -> dict:
    return {"experimento": "federada", "supuestos": "la firma se modela con HMAC (no hay XML ni criptografía asimétrica); el reloj es un entero; los niveles ingenuo, medio y estricto son configuraciones del autor",
            "saml": exp_saml(), "oidc": exp_oidc(), "holgura": exp_holgura()}


# =================================================================== C013 · seguridad en la nube
CATALOGO = [f"{s}:{a}" for s, accs in {
    "s3": ["GetObject", "PutObject", "DeleteObject", "ListBucket", "PutBucketPolicy", "PutBucketAcl", "GetBucketPolicy"],
    "ec2": ["RunInstances", "TerminateInstances", "DescribeInstances", "StartInstances", "StopInstances", "AuthorizeSecurityGroupIngress", "CreateSnapshot"],
    "iam": ["PassRole", "CreateUser", "AttachRolePolicy", "PutRolePolicy", "CreateAccessKey", "ListRoles", "GetRole"],
    "lambda": ["CreateFunction", "InvokeFunction", "UpdateFunctionCode", "ListFunctions", "GetFunction"],
    "kms": ["Decrypt", "Encrypt", "CreateGrant", "DescribeKey", "ScheduleKeyDeletion"],
    "logs": ["PutLogEvents", "GetLogEvents", "DeleteLogGroup", "CreateLogStream"],
    "rds": ["DescribeDBInstances", "CreateDBSnapshot", "DeleteDBInstance", "ModifyDBInstance"],
    "sqs": ["SendMessage", "ReceiveMessage", "DeleteMessage", "CreateQueue", "PurgeQueue"],
    "secretsmanager": ["GetSecretValue", "PutSecretValue", "DeleteSecret"],
}.items() for a in accs]
PELIGROSAS = {"iam:PassRole", "iam:CreateUser", "iam:AttachRolePolicy", "iam:PutRolePolicy", "iam:CreateAccessKey", "s3:PutBucketPolicy", "s3:PutBucketAcl",
              "kms:ScheduleKeyDeletion", "kms:CreateGrant", "logs:DeleteLogGroup", "lambda:UpdateFunctionCode"}
SOLO_LECTURA = {"GetObject", "ListBucket", "GetBucketPolicy", "DescribeInstances", "ListRoles", "GetRole", "ListFunctions", "GetFunction", "DescribeKey", "GetLogEvents",
                "DescribeDBInstances"}


def expande(acciones: list[str]) -> set[str]:
    return {c for c in CATALOGO if any(fnmatch.fnmatchcase(c, a) for a in acciones)}


def genera_roles(rnd: random.Random, n: int = 40) -> list[dict]:
    roles = []
    servicios = sorted({c.split(":")[0] for c in CATALOGO})
    for i in range(n):
        svc = rnd.sample(servicios, rnd.randint(1, 3))
        propias = [c for c in CATALOGO if c.split(":")[0] in svc]
        usadas = set(rnd.sample(propias, min(len(propias), rnd.randint(3, 7))))
        u = rnd.random()
        if u < 0.12:
            pol, recurso = ["*:*"], "*"
        elif u < 0.45:
            pol, recurso = [f"{s}:*" for s in svc], "*" if rnd.random() < 0.7 else "arn:app/*"
        else:
            pol = sorted(usadas | set(rnd.sample(propias, min(len(propias), rnd.randint(2, 8)))))
            recurso = "*" if rnd.random() < 0.4 else "arn:app/*"
        raro = rnd.choice([c for c in propias if c not in usadas]) if rnd.random() < 0.35 and len(propias) > len(usadas) else None
        roles.append({"nombre": f"rol{i:02d}", "politica": pol, "recurso": recurso, "usadas90": usadas, "raro_en_prueba": raro, "clave_antigua": rnd.random() < 0.25,
                      "servicios": svc})
    return roles


def hallazgos_roles(roles: list[dict]) -> dict:
    h = {"administrador_total": 0, "comodin_de_servicio": 0, "recurso_comodin": 0, "ruta_de_escalada": 0, "permisos_sin_uso": 0, "clave_de_larga_vida": 0}
    for r in roles:
        exp = expande(r["politica"])
        if "*:*" in r["politica"]:
            h["administrador_total"] += 1
        elif any(a.endswith(":*") for a in r["politica"]):
            h["comodin_de_servicio"] += 1
        if r["recurso"] == "*":
            h["recurso_comodin"] += 1
        if "iam:PassRole" in exp and ({"lambda:CreateFunction", "ec2:RunInstances"} & exp):
            h["ruta_de_escalada"] += 1
        if len(exp) and len(exp - r["usadas90"]) / len(exp) > 0.5:
            h["permisos_sin_uso"] += 1
        if r["clave_antigua"]:
            h["clave_de_larga_vida"] += 1
    return h


def recorta(r: dict, margen: str) -> dict:
    usadas = set(r["usadas90"])
    if margen == "ninguno":
        pol = sorted(usadas)
    elif margen == "lectura_del_servicio":
        pol = sorted(usadas | {c for c in CATALOGO if c.split(":")[0] in r["servicios"] and c.split(":")[1] in SOLO_LECTURA})
    else:  # servicio completo
        pol = sorted({c for c in CATALOGO if c.split(":")[0] in {x.split(":")[0] for x in usadas}})
    return {**r, "politica": pol, "recurso": "arn:app/*"}


def exp_permisos() -> dict:
    rnd = random.Random(3813)
    roles = genera_roles(rnd)
    out = {"roles": len(roles), "catalogo": len(CATALOGO), "hallazgos_iniciales": hallazgos_roles(roles), "total_hallazgos_iniciales": sum(hallazgos_roles(roles).values())}
    concedidas = [len(expande(r["politica"])) for r in roles]
    usadas = [len(r["usadas90"]) for r in roles]
    out["acciones_concedidas_media"] = round(statistics.mean(concedidas), 1)
    out["acciones_usadas_media"] = round(statistics.mean(usadas), 1)
    out["roles_con_alguna_accion_peligrosa"] = sum(1 for r in roles if expande(r["politica"]) & PELIGROSAS)
    variantes = {}
    for m in ("ninguno", "lectura_del_servicio", "servicio_completo"):
        nuevos = [recorta(r, m) for r in roles]
        conc = [len(expande(r["politica"])) for r in nuevos]
        denegados = sum(1 for r in nuevos if r["raro_en_prueba"] and r["raro_en_prueba"] not in expande(r["politica"]))
        variantes[m] = {"acciones_concedidas_media": round(statistics.mean(conc), 1), "roles_con_accion_peligrosa": sum(1 for r in nuevos if expande(r["politica"]) & PELIGROSAS),
                        "roles_con_peticion_legitima_denegada": denegados, "hallazgos": hallazgos_roles(nuevos), "total_hallazgos": sum(hallazgos_roles(nuevos).values())}
    out["recortado"] = variantes
    out["roles_con_accion_rara_legitima"] = sum(1 for r in roles if r["raro_en_prueba"])
    return out


def exp_almacenamiento() -> dict:
    rnd = random.Random(3814)
    cubos = []
    for i in range(50):
        sitio = i < 6  # seis cubos son sitios web públicos a propósito
        cubos.append({"id": i, "sitio_publico": sitio, "acl_publica": sitio or rnd.random() < 0.18, "politica_publica": sitio or rnd.random() < 0.2,
                      "sensible": (not sitio) and rnd.random() < 0.35, "cifrado": rnd.random() < 0.55, "registro": rnd.random() < 0.4, "objetos": rnd.randint(50, 5000)})
    def expuesto(c: dict, bloqueo: str) -> bool:
        acl = c["acl_publica"] and bloqueo == "ninguno"
        pol = c["politica_publica"] and bloqueo != "todo"
        return acl or pol
    out = {"cubos": len(cubos), "sitios_publicos_legitimos": 6}
    for b in ("ninguno", "solo_acl", "todo"):
        exp = [c for c in cubos if expuesto(c, b)]
        out[f"bloqueo_{b}"] = {"cubos_expuestos": len(exp), "cubos_sensibles_expuestos": sum(1 for c in exp if c["sensible"]), "objetos_sensibles_expuestos": sum(c["objetos"] for c in exp if c["sensible"]),
                               "sitios_legitimos_rotos": sum(1 for c in cubos if c["sitio_publico"] and not expuesto(c, b))}
    out["sin_cifrado"] = sum(1 for c in cubos if not c["cifrado"])
    out["sin_registro"] = sum(1 for c in cubos if not c["registro"])
    puertos = [22, 3389, 5432, 3306, 6379, 443, 80]
    grupos = []
    for i in range(40):
        grupos.append([(p, "0.0.0.0/0" if rnd.random() < (0.12 if p in (22, 3389, 5432, 3306, 6379) else 0.5) else "10.0.0.0/8") for p in rnd.sample(puertos, rnd.randint(2, 4))])
    abiertos = sum(1 for g in grupos for p, o in g if o == "0.0.0.0/0" and p in (22, 3389, 5432, 3306, 6379))
    out["grupos_de_red"] = len(grupos)
    out["puertos_de_administracion_o_datos_abiertos_al_mundo"] = abiertos
    out["grupos_con_algun_puerto_sensible_abierto"] = sum(1 for g in grupos if any(o == "0.0.0.0/0" and p in (22, 3389, 5432, 3306, 6379) for p, o in g))
    return out


def exp_nube() -> dict:
    return {"experimento": "nube", "supuestos": "políticas, cubos y grupos de red inventados con semilla; no hay ninguna cuenta ni proveedor real; el analizador y las reglas son del autor",
            "permisos": exp_permisos(), "almacenamiento": exp_almacenamiento()}


# =================================================================== C014 · respuesta a incidentes y análisis forense
FUENTES = {"web": 0, "app": -37, "bd": 112, "idp": -8, "vpn": 64, "equipo": -140}  # desfase de reloj de cada fuente, en segundos


def cadena_intrusion(rnd: random.Random) -> list[dict]:
    pasos = [("idp", "fallos de inicio de sesion repetidos"), ("idp", "inicio de sesion correcto desde IP nueva"), ("vpn", "conexion de la cuenta"), ("app", "consulta de listado de usuarios"),
             ("app", "cambio de rol a administrador"), ("equipo", "ejecucion de herramienta de compresion"), ("bd", "consulta masiva de la tabla de entregas"), ("equipo", "archivo comprimido creado"),
             ("web", "descarga grande desde la cuenta"), ("web", "segunda descarga grande"), ("vpn", "desconexion")]
    t = 0.0
    eventos = []
    for i, (fuente, texto) in enumerate(pasos):
        t += rnd.randint(8, 150)
        eventos.append({"orden_real": i, "t_real": t, "fuente": fuente, "texto": texto, "t_log": t + FUENTES[fuente] + rnd.uniform(-0.5, 0.5)})
    return eventos


def inversiones(ev: list[dict], clave) -> int:
    ordenado = sorted(ev, key=clave)
    pos = {e["orden_real"]: i for i, e in enumerate(ordenado)}
    n = len(ev)
    return sum(1 for a in range(n) for b in range(a + 1, n) if pos[a] > pos[b])


def exp_linea_de_tiempo() -> dict:
    rnd = random.Random(3815)
    reps = 200
    crudo, corr = [], []
    pares = 11 * 10 // 2
    sin_orden = 0
    for _ in range(reps):
        ev = cadena_intrusion(rnd)
        estim = {f: FUENTES[f] + rnd.gauss(0, 1.0) for f in FUENTES}  # desfase estimado con una fuente de referencia de la hora
        crudo.append(inversiones(ev, lambda e: e["t_log"]))
        corr.append(inversiones(ev, lambda e: e["t_log"] - estim[e["fuente"]]))
        sin_orden += any(ev[i]["t_real"] > ev[i + 1]["t_real"] for i in range(10))
    # reconstrucción por ventana de tiempo frente a pivote por identificador (cuenta o IP del atacante)
    rnd = random.Random(3816)
    prec_v, rec_v, prec_p, rec_p = [], [], [], []
    for _ in range(100):
        ev = cadena_intrusion(rnd)
        fondo = [{"fuente": rnd.choice(list(FUENTES)), "t_log": rnd.uniform(0, 1800), "mal": False, "id": rnd.choice(["u1", "u2", "u3", "u4", "u5", "u6", "u7", "u8"])} for _ in range(1200)]
        mal = [{"fuente": e["fuente"], "t_log": e["t_log"], "mal": True, "id": "cuenta-comprometida" if e["fuente"] != "equipo" else "u1"} for e in ev]
        todo = fondo + mal
        t0 = min(e["t_log"] for e in mal)
        t1 = max(e["t_log"] for e in mal)
        elegidos = [e for e in todo if t0 - 60 <= e["t_log"] <= t1 + 60]  # ventana alrededor del primer y el último evento conocidos
        piv = [e for e in todo if e["id"] == "cuenta-comprometida"]
        for lista, P, R in ((elegidos, prec_v, rec_v), (piv, prec_p, rec_p)):
            tp = sum(e["mal"] for e in lista)
            P.append(tp / len(lista) if lista else 1.0)
            R.append(tp / len(mal))
    return {"repeticiones": reps, "pares_por_cadena": pares, "pares_invertidos_media_ordenando_por_hora_cruda": round(statistics.mean(crudo), 2),
            "pares_invertidos_media_con_desfase_corregido": round(statistics.mean(corr), 2), "cadenas_con_algun_par_invertido_crudo": sum(1 for c in crudo if c > 0),
            "cadenas_con_algun_par_invertido_corregido": sum(1 for c in corr if c > 0),
            "ventana_precision_media": round(statistics.mean(prec_v), 3), "ventana_recall_medio": round(statistics.mean(rec_v), 3),
            "pivote_precision_media": round(statistics.mean(prec_p), 3), "pivote_recall_medio": round(statistics.mean(rec_p), 3)}


def intrusion(rnd: random.Random) -> dict:
    n_fail = rnd.randint(3, 30)
    ventana = rnd.randint(2, 40) * 60
    fallos = sorted(rnd.uniform(0, ventana) for _ in range(n_fail))
    t_ok = ventana + rnd.randint(10, 120)
    geo_nueva = rnd.random() < 0.6
    escala = rnd.random() < 0.6
    t_esc = t_ok + rnd.randint(300, 3600)
    t_ini = t_esc + rnd.randint(300, 7200)
    total_mb = rnd.randint(2000, 40000)
    tasa = rnd.choice([30, 60, 120, 250, 500])  # MB por minuto
    trozo = rnd.choice([50, 200, 800])  # MB por solicitud
    descargas, mb, t = [], 0, t_ini
    while mb < total_mb:
        descargas.append((t, trozo))
        mb += trozo
        t += trozo / tasa * 60
    return {"fallos": fallos, "t_ok": t_ok, "geo_nueva": geo_nueva, "escala": escala, "t_esc": t_esc, "descargas": descargas, "total_mb": total_mb, "t_ini": t_ini}


def reglas(i: dict) -> dict:
    """Instante (en segundos desde el primer fallo) en que dispara cada regla, o None."""
    r = {"R1_fuerza_bruta_con_exito": None, "R2_ubicacion_nueva": None, "R3_descarga_masiva": None, "R4_cambio_de_privilegios": None}
    f = i["fallos"]
    for k in range(len(f)):
        if sum(1 for x in f if f[k] <= x < f[k] + 300) >= 8:
            r["R1_fuerza_bruta_con_exito"] = i["t_ok"]
            break
    if i["geo_nueva"]:
        r["R2_ubicacion_nueva"] = i["t_ok"]
    d = i["descargas"]
    acum = 0
    for k, (t, mb) in enumerate(d):
        acum = sum(m for tt, m in d if t - 600 < tt <= t)
        if acum >= 500:
            r["R3_descarga_masiva"] = t
            break
    if i["escala"]:
        r["R4_cambio_de_privilegios"] = i["t_esc"]
    return r


def mb_hasta(i: dict, t: float) -> int:
    return sum(m for tt, m in i["descargas"] if tt <= t)


def exp_deteccion() -> dict:
    rnd = random.Random(3817)
    n = 300
    casos = [intrusion(rnd) for _ in range(n)]
    conjuntos = {"solo_R1": ["R1_fuerza_bruta_con_exito"], "R1_R2": ["R1_fuerza_bruta_con_exito", "R2_ubicacion_nueva"],
                 "R1_a_R4": ["R1_fuerza_bruta_con_exito", "R2_ubicacion_nueva", "R3_descarga_masiva", "R4_cambio_de_privilegios"]}
    out = {"intrusiones": n, "volumen_total_mediano_mb": int(statistics.median(c["total_mb"] for c in casos))}
    for nombre, rs in conjuntos.items():
        det = []
        for c in casos:
            ts = [t for k, t in reglas(c).items() if k in rs and t is not None]
            det.append(min(ts) if ts else None)
        res = {"detectadas": sum(1 for d in det if d is not None), "mediana_de_deteccion_min": round(statistics.median([d / 60 for d in det if d is not None]), 1)}
        for L in (5, 60, 480):
            fuga = [mb_hasta(c, d + L * 60) if d is not None else c["total_mb"] for c, d in zip(casos, det)]
            res[f"mb_exfiltrados_mediana_contencion_{L}min"] = int(statistics.median(fuga))
            res[f"intrusiones_con_exfiltracion_total_contencion_{L}min"] = sum(1 for c, f in zip(casos, fuga) if f >= c["total_mb"])
        out[nombre] = res
    return out


def exp_custodia() -> dict:
    rnd = random.Random(3818)
    items = [(f"evidencia-{i:02d}.log", bytes(rnd.getrandbits(8) for _ in range(200 + 7 * i))) for i in range(12)]
    CL = "clave-de-custodia"

    def sha(b: bytes) -> str:
        return hashlib.sha256(b).hexdigest()

    def manifiesto_plano(its):
        return [{"nombre": n, "sha": sha(b)} for n, b in its]

    def cadena(its, ancla=True):
        prev, regs = "0" * 64, []
        for i, (n, b) in enumerate(its):
            r = {"seq": i, "nombre": n, "sha": sha(b), "quien": "perito-1", "ts": 1000 + i * 60, "prev": prev}
            prev = sha(canon(r).encode())
            regs.append(r)
        cabeza = mac(CL, prev) if ancla else None
        return regs, cabeza

    def verif_plano(its, man):
        d = {m["nombre"]: m["sha"] for m in man}
        nombres = {n for n, _ in its}
        if set(d) != nombres:
            return False
        return all(sha(b) == d[n] for n, b in its)

    def verif_cadena(its, regs, cabeza):
        prev = "0" * 64
        for i, r in enumerate(regs):
            if r["seq"] != i or r["prev"] != prev:
                return False
            prev = sha(canon(r).encode())
        if cabeza is not None and not hmac.compare_digest(mac(CL, prev), cabeza):
            return False
        d = {r["nombre"]: r["sha"] for r in regs}
        if set(d) != {n for n, _ in its}:
            return False
        return all(sha(b) == d[n] for n, b in its)

    def rehaz_cadena(its, regs_mod):
        prev, nuevos = "0" * 64, []
        for i, r in enumerate(regs_mod):
            r = dict(r, seq=i, prev=prev)
            prev = sha(canon(r).encode())
            nuevos.append(r)
        return nuevos

    escenarios = {}
    for nombre in ("contenido_alterado", "archivo_truncado", "fin_de_linea_cambiado", "archivo_borrado", "registro_de_custodia_borrado", "registros_reordenados",
                   "marca_de_tiempo_editada", "contenido_y_registro_reescritos"):
        escenarios[nombre] = {"casos": 0, "plano": 0, "cadena_sin_ancla": 0, "cadena_anclada": 0}
    for k in range(12):
        n, b = items[k]
        base_plano = manifiesto_plano(items)
        regs, cab = cadena(items, ancla=True)
        regs_sa, _ = cadena(items, ancla=False)

        def reemplaza(nuevo):
            return [(nn, nuevo if nn == n else bb) for nn, bb in items]

        def anota(esc, its, man_plano, rs, cabeza, rs_sa):
            e = escenarios[esc]
            e["casos"] += 1
            e["plano"] += not verif_plano(its, man_plano)
            e["cadena_sin_ancla"] += not verif_cadena(its, rs_sa, None)
            e["cadena_anclada"] += not verif_cadena(its, rs, cabeza)

        anota("contenido_alterado", reemplaza(bytes([b[0] ^ 1]) + b[1:]), base_plano, regs, cab, regs_sa)
        anota("archivo_truncado", reemplaza(b[:-1]), base_plano, regs, cab, regs_sa)
        anota("fin_de_linea_cambiado", reemplaza(b.replace(b"\n", b"\r\n") + b"\r\n"), base_plano, regs, cab, regs_sa)
        anota("archivo_borrado", [(nn, bb) for nn, bb in items if nn != n], base_plano, regs, cab, regs_sa)
        # se borra el registro de custodia de un archivo (y, en el plano, su línea) conservando el archivo
        anota("registro_de_custodia_borrado", items, [m for m in base_plano if m["nombre"] != n], [r for r in regs if r["nombre"] != n], cab, [r for r in regs_sa if r["nombre"] != n])
        if k < 11:
            sw = list(regs)
            sw[k], sw[k + 1] = sw[k + 1], sw[k]
            sw_sa = list(regs_sa)
            sw_sa[k], sw_sa[k + 1] = sw_sa[k + 1], sw_sa[k]
            anota("registros_reordenados", items, base_plano, sw, cab, sw_sa)
        anota("marca_de_tiempo_editada", items, base_plano, [dict(r, ts=r["ts"] - 3600) if r["nombre"] == n else r for r in regs], cab,
              [dict(r, ts=r["ts"] - 3600) if r["nombre"] == n else r for r in regs_sa])
        # el atacante con escritura en el archivo y en el manifiesto lo reescribe todo de forma coherente
        nuevo = reemplaza(bytes([b[0] ^ 1]) + b[1:])
        man_nuevo = manifiesto_plano(nuevo)
        regs_nuevos = rehaz_cadena(nuevo, [dict(r, sha=sha(dict(nuevo)[r["nombre"]])) for r in regs])
        regs_nuevos_sa = rehaz_cadena(nuevo, [dict(r, sha=sha(dict(nuevo)[r["nombre"]])) for r in regs_sa])
        anota("contenido_y_registro_reescritos", nuevo, man_nuevo, regs_nuevos, cab, regs_nuevos_sa)
    return {"evidencias": len(items), "escenarios": escenarios, "total_casos": sum(e["casos"] for e in escenarios.values()),
            "detectados_plano": sum(e["plano"] for e in escenarios.values()), "detectados_cadena_sin_ancla": sum(e["cadena_sin_ancla"] for e in escenarios.values()),
            "detectados_cadena_anclada": sum(e["cadena_anclada"] for e in escenarios.values())}


FUENTES_VOLATILES = [("memoria RAM", 20, 12), ("tabla de conexiones de red", 15, 3), ("procesos en ejecucion", 40, 4), ("cache ARP y rutas", 30, 2), ("archivos temporales", 240, 6),
                     ("sesiones abiertas", 90, 3), ("imagen del disco", 1440, 45), ("registros locales rotables", 120, 8), ("registros del proveedor en la nube", 4320, 5),
                     ("copias de seguridad", 10080, 10), ("capturas de red", 60, 6), ("instantanea de la maquina virtual", 2880, 15)]


def exp_volatilidad() -> dict:
    out = {"fuentes": len(FUENTES_VOLATILES)}
    por_volatilidad = sorted(FUENTES_VOLATILES, key=lambda x: x[1])
    por_comodidad = sorted(FUENTES_VOLATILES, key=lambda x: -x[1])  # lo que dura más se recoge primero porque no corre prisa
    por_tamano = sorted(FUENTES_VOLATILES, key=lambda x: -x[2])  # lo más grande primero (la imagen de disco)

    def capturadas(orden, retraso):
        t, n = retraso, 0
        for _, vida, dur in orden:
            if t + dur <= vida:
                n += 1
            t += dur
        return n

    rnd = random.Random(3819)
    for retraso in (0, 15, 60, 240):
        medias = []
        for _ in range(2000):
            o = list(FUENTES_VOLATILES)
            rnd.shuffle(o)
            medias.append(capturadas(o, retraso))
        out[f"retraso_{retraso}min"] = {"por_orden_de_volatilidad": capturadas(por_volatilidad, retraso), "lo_mas_grande_primero": capturadas(por_tamano, retraso),
                                       "lo_menos_volatil_primero": capturadas(por_comodidad, retraso), "orden_aleatorio_media": round(statistics.mean(medias), 2)}
    return out


def exp_incidentes() -> dict:
    return {"experimento": "incidentes", "supuestos": "registros, intrusiones y evidencias generados con semilla; los minutos son simulados; las reglas, umbrales y desfases de reloj son supuestos del autor",
            "linea_de_tiempo": exp_linea_de_tiempo(), "deteccion_y_contencion": exp_deteccion(), "custodia": exp_custodia(), "volatilidad": exp_volatilidad()}


if __name__ == "__main__":
    pedido = sys.argv[1] if len(sys.argv) > 1 else "todo"
    corre = {"owasp": exp_owasp, "federada": exp_federada, "nube": exp_nube, "incidentes": exp_incidentes}
    for nombre, fn in corre.items():
        if pedido in (nombre, "todo"):
            print(json.dumps(fn(), ensure_ascii=False))
