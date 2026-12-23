"""Experimentos de las cuatro clases añadidas al bloque 32 (SE-P32-C011 a SE-P32-C014).

Todo es sintético y determinista (semillas fijas) y usa solo la biblioteca estándar: un simulador por pasos de un clúster Raft con fallos
inyectados, réplicas de CRDT frente a último-escritor-gana, un protocolo de compromiso en dos fases con un coordinador que cae en cada fase
frente a sagas, y un verificador de linealizabilidad (búsqueda de Wing y Gong con memoria de Lowe) sobre historias generadas con y sin fallos.
No se usa red, reloj ni hilos: el tiempo es un contador de pasos y los resultados son recuentos, nunca segundos. Los supuestos se declaran
en cada experimento.

Uso: python scripts/experiments_part32_amp.py {raft|crdt|dos_fases|linealizabilidad|todo}
Imprime una línea JSON por experimento. Los recuentos son idénticos en cualquier equipo.
"""
from __future__ import annotations

import heapq
import json
import random
import statistics
import sys

sys.stdout.reconfigure(encoding="utf-8")


# =================================================================== C011 · Raft en la práctica
HB = 3  # pasos entre latidos del líder
DELAY = (1, 4)  # retardo de un mensaje, en pasos
NODOS = 5


class Nodo:
    __slots__ = ("id", "term", "voted", "log", "role", "commit", "votes", "nxt", "match", "elapsed", "timeout", "alive", "hb")

    def __init__(self, i: int):
        self.id, self.term, self.voted, self.log, self.role, self.commit = i, 0, None, [], "F", 0
        self.votes, self.nxt, self.match, self.elapsed, self.timeout, self.alive, self.hb = set(), {}, {}, 0, 0, True, 0


class Cluster:
    """Clúster Raft con red simulada. ``mut`` es un defecto introducido a propósito (None = Raft correcto)."""

    def __init__(self, seed: int, mut: str | None = None, ventana=(15, 30), loss=0.10, dup=0.05):
        self.rng = random.Random(seed)
        self.mut, self.ventana, self.loss, self.dup = mut, ventana, loss, dup
        self.nodes = [Nodo(i) for i in range(NODOS)]
        self.q, self.seq, self.now = [], 0, 0
        self.group = {i: 0 for i in range(NODOS)}
        self.quorum = 2 if mut == "quorum_menos_uno" else NODOS // 2 + 1
        self.leaders_by_term: dict[int, set] = {}
        self.committed: dict[int, tuple] = {}
        self.viol: dict[str, int] = {}
        self.acked: set = set()
        self.accepted: dict[int, tuple] = {}
        self.elecciones = 0
        for n in self.nodes:
            self.reset_timer(n)

    # ---- utilidades
    def reset_timer(self, n: Nodo):
        n.elapsed = 0
        n.timeout = self.rng.randrange(*self.ventana) if self.ventana[1] > self.ventana[0] + 1 else self.ventana[0]

    def v(self, name: str):
        self.viol[name] = self.viol.get(name, 0) + 1

    def send(self, src: int, dst: int, msg: dict):
        if self.rng.random() < self.loss:
            return
        copias = 2 if self.rng.random() < self.dup else 1
        for _ in range(copias):
            self.seq += 1
            heapq.heappush(self.q, (self.now + self.rng.randint(*DELAY), self.seq, src, dst, msg))

    def note_commit(self, n: Nodo, hasta: int):
        for i in range(1, hasta + 1):
            e = n.log[i - 1]
            if i in self.committed and self.committed[i] != e:
                self.v("commit_divergente")
            self.committed.setdefault(i, e)

    # ---- eventos de nodo
    def start_election(self, n: Nodo):
        n.term += 1
        n.role, n.voted, n.votes = "C", n.id, {n.id}
        self.reset_timer(n)
        lt = n.log[-1][0] if n.log else 0
        for j in range(NODOS):
            if j != n.id:
                self.send(n.id, j, {"t": "RV", "term": n.term, "li": len(n.log), "lt": lt})

    def become_leader(self, n: Nodo):
        n.role = "L"
        self.elecciones += 1
        s = self.leaders_by_term.setdefault(n.term, set())
        s.add(n.id)
        if len(s) > 1:
            self.v("dos_lideres_en_un_termino")
        for i, e in self.committed.items():  # completitud del líder
            if i > len(n.log) or n.log[i - 1] != e:
                self.v("lider_sin_entrada_comprometida")
                break
        n.log.append((n.term, 0))  # entrada vacía del nuevo término
        n.nxt = {j: len(n.log) for j in range(NODOS)}
        n.match = {j: 0 for j in range(NODOS)}
        n.hb = 0
        self.broadcast(n)

    def broadcast(self, n: Nodo):
        for j in range(NODOS):
            if j == n.id:
                continue
            pi = min(n.nxt.get(j, len(n.log)), len(n.log)) - 1
            pt = n.log[pi - 1][0] if pi > 0 else 0
            self.send(n.id, j, {"t": "AE", "term": n.term, "pi": pi, "pt": pt, "ents": list(n.log[pi:pi + 8]), "lc": n.commit})

    def advance_commit(self, n: Nodo):
        for N in range(len(n.log), n.commit, -1):
            cnt = 1 + sum(1 for j in range(NODOS) if j != n.id and n.match.get(j, 0) >= N)
            if cnt >= self.quorum and (n.log[N - 1][0] == n.term or self.mut == "commit_de_termino_viejo"):
                self.note_commit(n, N)
                for i in range(n.commit + 1, N + 1):
                    if n.log[i - 1][1] != 0:
                        self.acked.add(n.log[i - 1][1])
                n.commit = N
                break

    def handle(self, n: Nodo, src: int, m: dict):
        if m["term"] > n.term:
            n.term, n.voted, n.role = m["term"], None, "F"
        t = m["t"]
        if t == "RV":
            ok = m["term"] >= n.term and n.voted in (None, src)
            lt = n.log[-1][0] if n.log else 0
            if self.mut != "voto_sin_comprobar_log" and not (m["lt"] > lt or (m["lt"] == lt and m["li"] >= len(n.log))):
                ok = False
            if ok:
                n.voted = src
                n.elapsed = 0
            self.send(n.id, src, {"t": "VR", "term": n.term, "ok": ok})
        elif t == "VR":
            if n.role == "C" and m["term"] == n.term and m["ok"]:
                n.votes.add(src)
                if len(n.votes) >= self.quorum:
                    self.become_leader(n)
        elif t == "AE":
            if m["term"] < n.term and self.mut != "acepta_termino_viejo":
                self.send(n.id, src, {"t": "AR", "term": n.term, "ok": False, "mi": 0, "fl": len(n.log)})
                return
            if m["term"] >= n.term:
                n.role = "F" if n.role != "F" else n.role
            n.elapsed = 0
            pi = m["pi"]
            if self.mut != "sin_comprobar_previo" and pi > 0 and (len(n.log) < pi or n.log[pi - 1][0] != m["pt"]):
                self.send(n.id, src, {"t": "AR", "term": n.term, "ok": False, "mi": 0, "fl": len(n.log)})
                return
            for k, e in enumerate(m["ents"]):
                idx = pi + 1 + k
                if idx <= len(n.log):
                    if n.log[idx - 1][0] != e[0]:
                        del n.log[idx - 1:]
                        n.log.append(e)
                else:
                    n.log.append(e)
            last = pi + len(m["ents"])
            if m["lc"] > n.commit:
                nc = min(m["lc"], last, len(n.log))
                if nc > n.commit:
                    self.note_commit(n, nc)
                    n.commit = nc
            self.send(n.id, src, {"t": "AR", "term": n.term, "ok": True, "mi": last, "fl": len(n.log)})
        elif t == "AR":
            if n.role != "L" or m["term"] != n.term:
                return
            if m["ok"]:
                n.match[src] = max(n.match.get(src, 0), m["mi"])
                n.nxt[src] = max(n.nxt.get(src, 1), n.match[src] + 1)
                self.advance_commit(n)
            else:
                n.nxt[src] = max(1, min(n.nxt.get(src, 1) - 1, m["fl"] + 1))

    def crash(self, i: int):
        self.nodes[i].alive = False

    def restart(self, i: int):
        n = self.nodes[i]
        n.alive, n.role, n.votes, n.commit = True, "F", set(), 0
        n.nxt, n.match = {}, {}
        if self.mut == "voto_sin_persistir":
            n.voted = None
        self.reset_timer(n)

    def propose(self, i: int, cmd: int) -> str:
        n = self.nodes[i]
        if not n.alive:
            return "caido"
        if n.role != "L":
            return "redirigida"
        n.log.append((n.term, cmd))
        self.accepted[cmd] = (i, len(n.log), n.term)
        self.broadcast(n)
        return "aceptada"

    def step(self):
        self.now += 1
        while self.q and self.q[0][0] <= self.now:
            _, _, src, dst, m = heapq.heappop(self.q)
            n = self.nodes[dst]
            if n.alive and self.group[src] == self.group[dst]:
                self.handle(n, src, m)
        for n in self.nodes:
            if not n.alive:
                continue
            if n.role == "L":
                n.hb += 1
                if n.hb >= HB:
                    n.hb = 0
                    self.broadcast(n)
            else:
                n.elapsed += 1
                if n.elapsed >= n.timeout:
                    self.start_election(n)
        if self.now % 4 == 0:
            self.check_log_matching()

    def check_log_matching(self):
        ns = self.nodes
        for a in range(NODOS):
            for b in range(a + 1, NODOS):
                la, lb = ns[a].log, ns[b].log
                i = min(len(la), len(lb))
                while i > 0 and la[i - 1][0] != lb[i - 1][0]:
                    i -= 1
                if i > 0 and la[:i] != lb[:i]:
                    self.v("logs_incoherentes")
                    return


def run_raft(seed: int, mut: str | None = None, ticks: int = 360, faults: bool = True, ventana=(15, 30), estres: bool = False) -> dict:
    c = Cluster(seed, mut, ventana, loss=(0.20 if estres else 0.10) if faults else 0.0, dup=0.05 if faults else 0.0)
    p_part, p_caida = (0.03, 0.035) if estres else (0.012, 0.010)
    rf = random.Random(seed * 7919 + 1)
    heal_at, down = None, {}
    cmd = 0
    redir = caido = acept = 0
    sin_lider = obsoleto = primer = 0
    for _ in range(ticks):
        if faults:
            if heal_at is None and rf.random() < p_part:
                size = rf.randint(1, 2)
                minoria = rf.sample(range(NODOS), size)
                for i in range(NODOS):
                    c.group[i] = 1 if i in minoria else 0
                heal_at = c.now + rf.randint(15, 50)
            elif heal_at is not None and c.now >= heal_at:
                c.group = {i: 0 for i in range(NODOS)}
                heal_at = None
            for i in [i for i, t in down.items() if c.now >= t]:
                c.restart(i)
                del down[i]
            if len(down) < 2 and rf.random() < p_caida:
                lideres = [n.id for n in c.nodes if n.alive and n.role == "L"]
                objetivo = lideres[0] if lideres and rf.random() < 0.5 else rf.choice([n.id for n in c.nodes if n.alive])
                c.crash(objetivo)
                down[objetivo] = c.now + rf.randint(10, 40)
        if c.now % 4 == 0:
            cmd += 1
            r = c.propose(rf.randrange(NODOS), cmd)
            redir += r == "redirigida"
            caido += r == "caido"
            acept += r == "aceptada"
        c.step()
        vivos = [n for n in c.nodes if n.alive]
        lid = [n for n in vivos if n.role == "L"]
        if not lid:
            sin_lider += 1
        elif not primer:
            primer = c.now
        mx = max(n.term for n in vivos) if vivos else 0
        if any(n.term < mx for n in lid):
            obsoleto += 1
    sin_ack = sum(1 for k in c.accepted if k not in c.acked)
    return {"viol": c.viol, "elecciones": c.elecciones, "terminos": max(n.term for n in c.nodes), "comprometidas": len(c.committed),
            "aceptadas": acept, "reconocidas": len(c.acked), "aceptadas_sin_reconocer": sin_ack, "redirigidas": redir, "a_nodo_caido": caido,
            "ticks_sin_lider": sin_lider, "ticks_con_lider_obsoleto": obsoleto, "primer_lider": primer}


SEMILLAS_RAFT = 100
MUTANTES = ["voto_sin_persistir", "voto_sin_comprobar_log", "sin_comprobar_previo", "acepta_termino_viejo", "quorum_menos_uno", "commit_de_termino_viejo"]


def exp_raft() -> dict:
    base = [run_raft(s) for s in range(1, SEMILLAS_RAFT + 1)]
    viol_base: dict[str, int] = {}
    for r in base:
        for k in r["viol"]:
            viol_base[k] = viol_base.get(k, 0) + 1
    suma = lambda k: sum(r[k] for r in base)  # noqa: E731
    out = {"experimento": "raft", "semillas": SEMILLAS_RAFT, "nodos": NODOS, "ticks_por_ejecucion": 360,
           "supuestos": "5 nodos, 360 pasos, retardo de 1 a 4 pasos, 10 % de mensajes perdidos y 5 % duplicados, particiones de 15 a 50 pasos "
                        "que aíslan a 1 o 2 nodos, hasta 2 nodos caídos de 10 a 40 pasos (conservan término, voto y registro), una orden cada 4 pasos "
                        "a un nodo al azar; tiempos de espera de elección de 15 a 29 pasos y latido cada 3. Modelo del autor, no una implementación real.",
           "base": {"ejecuciones_con_violacion": sum(1 for r in base if r["viol"]), "violaciones_por_tipo": viol_base,
                    "elecciones_ganadas": suma("elecciones"), "terminos_medianos": statistics.median(r["terminos"] for r in base),
                    "entradas_comprometidas": suma("comprometidas"), "ordenes_aceptadas_por_un_lider": suma("aceptadas"),
                    "ordenes_reconocidas": suma("reconocidas"), "aceptadas_sin_reconocer": suma("aceptadas_sin_reconocer"),
                    "ordenes_redirigidas": suma("redirigidas"), "ordenes_a_nodo_caido": suma("a_nodo_caido"),
                    "ejecuciones_con_lider_obsoleto": sum(1 for r in base if r["ticks_con_lider_obsoleto"] > 0),
                    "pasos_con_lider_obsoleto": suma("ticks_con_lider_obsoleto"), "pasos_sin_lider": suma("ticks_sin_lider"),
                    "pasos_totales": SEMILLAS_RAFT * 360}}
    # ventana de tiempos de espera: sin fallos, solo retardo
    vent = {}
    for nombre, w in (("fija_20", (20, 21)), ("15_a_19", (15, 20)), ("15_a_29", (15, 30)), ("15_a_59", (15, 60))):
        rs = [run_raft(s, ticks=200, faults=False, ventana=w) for s in range(1, 201)]
        sin = sum(1 for r in rs if r["primer_lider"] == 0)
        con = sorted(r["primer_lider"] for r in rs if r["primer_lider"])
        vent[nombre] = {"sin_lider_a_los_200_pasos": sin, "mediana_primer_lider": statistics.median(con) if con else None,
                        "p95_primer_lider": con[int(0.95 * len(con)) - 1] if con else None,
                        "terminos_medios": round(statistics.mean(r["terminos"] for r in rs), 2)}
    out["ventanas_de_eleccion"] = {"semillas": 200, "pasos": 200, "resultado": vent}
    # defectos introducidos
    mut = {}
    for m in MUTANTES:
        rs = [run_raft(s, m) for s in range(1, SEMILLAS_RAFT + 1)]
        tipos: dict[str, int] = {}
        for r in rs:
            for k in r["viol"]:
                tipos[k] = tipos.get(k, 0) + 1
        mut[m] = {"ejecuciones_con_violacion": sum(1 for r in rs if r["viol"]), "por_tipo": tipos}
    out["defectos_introducidos"] = mut
    est = {}
    for m in MUTANTES:
        rs = [run_raft(s, m, estres=True) for s in range(1, SEMILLAS_RAFT + 1)]
        tipos: dict[str, int] = {}
        for r in rs:
            for k in r["viol"]:
                tipos[k] = tipos.get(k, 0) + 1
        est[m] = {"ejecuciones_con_violacion": sum(1 for r in rs if r["viol"]), "por_tipo": tipos}
    rs = [run_raft(s, None, estres=True) for s in range(1, SEMILLAS_RAFT + 1)]
    out["defectos_con_estres"] = {"descripcion": "particiones con probabilidad 0,03 por paso, caídas 0,035 y 20 % de mensajes perdidos", "correcto_con_violacion": sum(1 for r in rs if r["viol"]),
                                  "resultado": est}
    return out


# =================================================================== C012 · CRDT y replicación sin coordinación
def lww_counter_run(rng: random.Random, replicas=5, incs=20, rondas=30, loss=0.3, dup=0.2) -> dict:
    """Tres contadores replicados con las mismas operaciones y el mismo intercambio de mensajes."""
    total = incs * replicas
    # LWW: estado (valor, (reloj, id))
    lww = [(0, (0, r)) for r in range(replicas)]
    clk = [0] * replicas
    gc = [[0] * replicas for _ in range(replicas)]  # contador G: vector por réplica
    naive = [0] * replicas
    naive_dedup = [0] * replicas
    vistos = [set() for _ in range(replicas)]
    ops = [(rng.randrange(replicas), k) for k in range(total)]
    rng.shuffle(ops)
    cola: list[tuple] = []  # (réplica destino, tipo, carga)

    def difundir(src, tipo, carga):
        for d in range(replicas):
            if d != src and rng.random() >= loss:
                for _ in range(2 if rng.random() < dup else 1):
                    cola.append((d, tipo, carga))

    por_ronda = -(-total // rondas)
    repetidas = 0
    i = 0
    for ronda in range(rondas):
        for _ in range(por_ronda):
            if i >= len(ops):
                break
            r, k = ops[i]
            i += 1
            clk[r] += 1
            lww[r] = (lww[r][0] + 1, (clk[r], r))
            gc[r][r] += 1
            naive[r] += 1
            naive_dedup[r] += 1
            vistos[r].add(k)
            difundir(r, "op", (k,))
            difundir(r, "lww", lww[r])
            difundir(r, "gc", (r, gc[r][r]))
        rng.shuffle(cola)
        pend, cola[:] = cola[:], []
        for d, tipo, carga in pend:
            if tipo == "lww":
                if carga[1] > lww[d][1]:
                    lww[d] = carga
                clk[d] = max(clk[d], carga[1][0])
            elif tipo == "gc":
                gc[d][carga[0]] = max(gc[d][carga[0]], carga[1])
            else:
                naive[d] += 1  # sin identificador: cada copia recibida suma
                if carga[0] in vistos[d]:
                    repetidas += 1
                if carga[0] not in vistos[d]:
                    vistos[d].add(carga[0])
                    naive_dedup[d] += 1
    # sincronización final completa (anti-entropía fiable)
    best = max(lww, key=lambda x: x[1])
    lww = [best] * replicas
    g = [max(gc[r][c] for r in range(replicas)) for c in range(replicas)]
    return {"total": total, "lww": best[0], "g": sum(g), "naive_replicas_difieren": len(set(naive)) > 1,
            "naive_max": max(naive), "repetidas": repetidas,
            "dedup_exacto": all(v + 0 >= 0 for v in naive_dedup) and max(naive_dedup) <= total}


def or_vs_lww_run(rng: random.Random, replicas=3, ops=40, elementos=8, loss=0.35) -> dict:
    """Conjunto replicado: último-escritor-gana por elemento frente a conjunto de observado-y-eliminado (OR-Set)."""
    clk = [0] * replicas
    lw = [dict() for _ in range(replicas)]  # elemento -> (marca de alta, marca de baja)
    orv = [dict() for _ in range(replicas)]  # elemento -> conjunto de etiquetas vivas
    tomb = [set() for _ in range(replicas)]
    ctr = [0] * replicas
    sync_pairs = 0
    for k in range(ops):
        r = rng.randrange(replicas)
        e = rng.randrange(elementos)
        clk[r] += 1
        if rng.random() < 0.6:
            a, b = lw[r].get(e, ((0, -1), (0, -1)))
            lw[r][e] = ((clk[r], r), b)
            ctr[r] += 1
            orv[r].setdefault(e, set()).add((r, ctr[r]))
        else:
            a, b = lw[r].get(e, ((0, -1), (0, -1)))
            lw[r][e] = (a, (clk[r], r))
            vistas = orv[r].pop(e, set())
            tomb[r] |= vistas
        if rng.random() < 0.5:  # intercambio parcial entre dos réplicas
            s, d = rng.sample(range(replicas), 2)
            if rng.random() >= loss:
                sync_pairs += 1
                for e2, (a2, b2) in lw[s].items():
                    a1, b1 = lw[d].get(e2, ((0, -1), (0, -1)))
                    lw[d][e2] = (max(a1, a2), max(b1, b2))
                    clk[d] = max(clk[d], a2[0], b2[0])
                tomb[d] |= tomb[s]
                for e2, tags in orv[s].items():
                    orv[d].setdefault(e2, set()).update(tags)
                for e2 in list(orv[d]):
                    orv[d][e2] -= tomb[d]
                    if not orv[d][e2]:
                        del orv[d][e2]
    # sincronización final
    for _ in range(2):
        for s in range(replicas):
            for d in range(replicas):
                if s == d:
                    continue
                for e2, (a2, b2) in lw[s].items():
                    a1, b1 = lw[d].get(e2, ((0, -1), (0, -1)))
                    lw[d][e2] = (max(a1, a2), max(b1, b2))
                tomb[d] |= tomb[s]
                for e2, tags in orv[s].items():
                    orv[d].setdefault(e2, set()).update(tags)
                for e2 in list(orv[d]):
                    orv[d][e2] -= tomb[d]
                    if not orv[d][e2]:
                        del orv[d][e2]
    lw_conv = all(lw[0] == lw[i] for i in range(replicas))
    or_conv = all(orv[0] == orv[i] for i in range(replicas))
    lw_set = {e for e, (a, b) in lw[0].items() if a >= b and a != (0, -1) and a > b}
    or_set = set(orv[0])
    return {"lww_converge": lw_conv, "or_converge": or_conv, "alta_perdida": len(or_set - lw_set), "baja_ignorada": len(lw_set - or_set),
            "tomb": len(tomb[0]), "vivas": sum(len(v) for v in orv[0].values()), "elementos_or": len(or_set)}


def _leyes() -> dict:
    """Comprueba conmutatividad, asociatividad e idempotencia de merge en estados aleatorios."""
    rng = random.Random(3232)

    def g_rand():
        return tuple(rng.randint(0, 5) for _ in range(3))

    g_merge = lambda a, b: tuple(max(x, y) for x, y in zip(a, b))  # noqa: E731
    sum_merge = lambda a, b: tuple(x + y for x, y in zip(a, b))  # noqa: E731

    def lww_rand():
        return (rng.randint(0, 3), rng.randint(0, 3))  # (marca, valor): marcas repetidas con frecuencia

    lww_naive = lambda a, b: b if b[0] >= a[0] else a  # noqa: E731  (en un empate gana el segundo argumento)
    lww_ok = lambda a, b: max(a, b)  # noqa: E731  (en un empate gana el valor mayor)

    def or_rand():
        return frozenset((rng.randint(0, 2), rng.randint(1, 3)) for _ in range(rng.randint(0, 4)))

    or_merge = lambda a, b: a | b  # noqa: E731
    res = {}
    for nombre, rnd, mg in (("contador_G_max", g_rand, g_merge), ("contador_suma", g_rand, sum_merge), ("LWW_empate_por_orden", lww_rand, lww_naive),
                            ("LWW_empate_por_valor", lww_rand, lww_ok), ("OR_Set_union", or_rand, or_merge)):
        n = 2000
        conm = asoc = idem = 0
        for _ in range(n):
            a, b, c = rnd(), rnd(), rnd()
            conm += mg(a, b) != mg(b, a)
            asoc += mg(mg(a, b), c) != mg(a, mg(b, c))
            idem += mg(a, a) != a
        res[nombre] = {"pruebas": n, "no_conmutativa": conm, "no_asociativa": asoc, "no_idempotente": idem}
    return res


def exp_crdt() -> dict:
    rng = random.Random(4141)
    N = 300
    lost_runs = 0
    lost_total = 0
    total_ops = 0
    naive_div = 0
    naive_over = 0
    g_exact = 0
    lww_total = 0
    for _ in range(N):
        r = lww_counter_run(rng)
        total_ops += r["total"]
        lww_total += r["lww"]
        lost_total += r["total"] - r["lww"]
        lost_runs += r["lww"] < r["total"]
        g_exact += r["g"] == r["total"]
        naive_div += r["naive_replicas_difieren"]
        naive_over += r["repetidas"]
    contador = {"ejecuciones": N, "incrementos_totales": total_ops, "lww_valor_final_total": lww_total, "lww_incrementos_perdidos": lost_total,
                "lww_pct_perdido": round(100 * lost_total / total_ops, 2), "lww_ejecuciones_con_perdida": lost_runs,
                "contador_G_exactos": g_exact, "suma_sin_id_replicas_que_difieren": naive_div, "suma_sin_id_copias_aplicadas_dos_veces": naive_over}
    rng = random.Random(4142)
    tot0 = lost0 = 0
    for _ in range(N):
        r = lww_counter_run(rng, loss=0.0, dup=0.0)
        tot0 += r["total"]
        lost0 += r["total"] - r["lww"]
    contador["lww_pct_perdido_sin_perdida_ni_duplicados_de_mensajes"] = round(100 * lost0 / tot0, 2)
    rng = random.Random(5252)
    M = 500
    agg = {"lww_diverge": 0, "or_diverge": 0, "alta_perdida": 0, "baja_ignorada": 0, "ejec_alta_perdida": 0, "ejec_baja_ignorada": 0}
    tomb = vivas = 0
    for _ in range(M):
        r = or_vs_lww_run(rng)
        agg["lww_diverge"] += not r["lww_converge"]
        agg["or_diverge"] += not r["or_converge"]
        agg["alta_perdida"] += r["alta_perdida"]
        agg["baja_ignorada"] += r["baja_ignorada"]
        agg["ejec_alta_perdida"] += r["alta_perdida"] > 0
        agg["ejec_baja_ignorada"] += r["baja_ignorada"] > 0
        tomb += r["tomb"]
        vivas += r["vivas"]
    conjunto = {"ejecuciones": M, **agg, "etiquetas_eliminadas_acumuladas": tomb, "etiquetas_vivas_acumuladas": vivas}
    # invariante no local: saldo >= 0
    rng = random.Random(6363)
    R = 1000
    neg = rechazos_escrow = exitos_escrow = exitos_pn = rechazo_evitable = 0
    for _ in range(R):
        saldo0 = 100
        cuota = [saldo0 // 3, saldo0 // 3, saldo0 - 2 * (saldo0 // 3)]
        pn = [0, 0, 0]  # retiros por réplica
        visto = [0, 0, 0]  # retiros que cada réplica conoce de las demás
        cuota_usada = [0, 0, 0]
        for _k in range(rng.randint(3, 6)):
            r = rng.randrange(3)
            monto = rng.randint(20, 60)
            if saldo0 - (pn[r] + visto[r]) >= monto:  # la réplica cree que alcanza
                pn[r] += monto
                exitos_pn += 1
            if cuota[r] - cuota_usada[r] >= monto:
                cuota_usada[r] += monto
                exitos_escrow += 1
            else:
                rechazos_escrow += 1
                if saldo0 - sum(cuota_usada) >= monto:
                    rechazo_evitable += 1
            if rng.random() < 0.3:  # sincronización parcial
                for a in range(3):
                    visto[a] = sum(pn) - pn[a]
        neg += saldo0 - sum(pn) < 0
    saldo = {"ejecuciones": R, "saldo_final_negativo_con_contador_PN": neg, "retiros_aceptados_PN": exitos_pn,
             "retiros_aceptados_con_cupos": exitos_escrow, "retiros_rechazados_con_cupos": rechazos_escrow, "rechazados_aunque_el_saldo_global_alcanzaba": rechazo_evitable}
    return {"experimento": "crdt", "supuestos": "5 réplicas (3 en conjuntos y saldos), 20 operaciones por réplica en el contador, mensajes con 30 % de pérdida, 20 % de "
            "duplicados y orden aleatorio, sincronización final completa; relojes lógicos de Lamport; datos sintéticos del autor.",
            "contador": contador, "conjunto": conjunto, "leyes_de_la_union": _leyes(), "saldo": saldo}


# =================================================================== C013 · Transacciones distribuidas y 2PC
PUNTOS = ["antes_de_preparar", "tras_preparar_a_uno", "tras_preparar_a_dos", "tras_preparar_a_todos", "tras_votos_sin_decision", "decision_registrada_sin_enviar",
          "decision_enviada_a_uno", "decision_enviada_a_dos", "sin_caida"]


def escenario_2pc(votos: tuple, punto: str, informado_caido: bool) -> dict:
    """Estado de cada participante cuando el coordinador cae en `punto`. votos: True = vota sí. Devuelve estados finales y bloqueados."""
    n = len(votos)
    recibio_prepare = {"antes_de_preparar": 0, "tras_preparar_a_uno": 1, "tras_preparar_a_dos": 2}.get(punto, n)
    est = []  # "N" sin prepare, "P" preparado (en duda), "A" abortado, "C" comprometido
    for i in range(n):
        if i >= recibio_prepare:
            est.append("N")
        else:
            est.append("P" if votos[i] else "A")
    todos_si = all(votos)
    decision = None
    if punto in ("decision_registrada_sin_enviar", "decision_enviada_a_uno", "decision_enviada_a_dos", "sin_caida"):
        decision = "C" if todos_si else "A"
    enviada = {"decision_enviada_a_uno": 1, "decision_enviada_a_dos": 2, "sin_caida": n}.get(punto, 0)
    informados = []
    for i in range(n):
        if decision and i < enviada:
            est[i] = decision if est[i] == "P" or decision == "A" else est[i]
            informados.append(i)
    caidos = set(informados) if informado_caido and informados and punto not in ("sin_caida",) else set()
    final = list(est)
    # protocolo de terminación cooperativa entre participantes vivos
    cambio = True
    while cambio:
        cambio = False
        vivos = [i for i in range(n) if i not in caidos]
        for i in vivos:
            if final[i] == "P":
                otros = [final[j] for j in vivos if j != i]
                if any(s in ("C", "A") for s in otros) or "N" in otros or any(s == "A" for s in otros):
                    final[i] = "C" if "C" in otros else "A"
                    cambio = True
        for i in vivos:
            if final[i] == "N":
                final[i] = "A"  # quien no recibió «preparar» puede abortar solo
                cambio = True
    bloqueados = [i for i in range(n) if final[i] == "P" and i not in caidos]
    en_duda_sin_coop = [i for i in range(n) if est[i] == "P"]
    estados_vivos = {final[i] for i in range(n) if i not in caidos} - {"P", "N"}
    atomico = len({s for s in final if s in ("C", "A")}) <= 1 and not (("C" in final) and ("A" in final))
    return {"en_duda_sin_cooperar": len(en_duda_sin_coop), "bloqueados_tras_cooperar": len(bloqueados), "atomico": atomico, "estados_vivos": sorted(estados_vivos)}


def exp_dos_fases() -> dict:
    import itertools
    n = 3
    escenarios = []
    for votos in itertools.product([True, False], repeat=n):
        for punto in PUNTOS:
            variantes = [False, True] if punto in ("decision_enviada_a_uno", "decision_enviada_a_dos") else [False]
            for v in variantes:
                r = escenario_2pc(votos, punto, v)
                escenarios.append((votos, punto, v, r))
    por_punto = {}
    for votos, punto, v, r in escenarios:
        clave = punto + ("+informado_caido" if v else "")
        d = por_punto.setdefault(clave, {"escenarios": 0, "con_participantes_en_duda": 0, "bloqueados_tras_cooperar": 0, "no_atomicos": 0})
        d["escenarios"] += 1
        d["con_participantes_en_duda"] += r["en_duda_sin_cooperar"] > 0
        d["bloqueados_tras_cooperar"] += r["bloqueados_tras_cooperar"] > 0
        d["no_atomicos"] += not r["atomico"]
    sin_prep = sum(1 for votos in itertools.product([True, False], repeat=n) if any(votos) and not all(votos))
    # Monte Carlo de tiempo de bloqueo (pasos de simulación, no segundos)
    rng = random.Random(7474)
    T = 20000
    q = 0.01
    LOCK_NORMAL = 4
    locks_2pc = 0
    max_lock = 0
    en_duda = bloq_coop = 0
    bloqueados_lista = []
    for _ in range(T):
        lock = LOCK_NORMAL
        if rng.random() < q:
            punto = rng.choice(PUNTOS[1:-1])
            votos = tuple(rng.random() > 0.02 for _ in range(n))
            rec = rng.randint(100, 1000)
            informado_caido = rng.random() < 0.3
            r = escenario_2pc(votos, punto, informado_caido and punto.startswith("decision_enviada"))
            if r["en_duda_sin_cooperar"]:
                en_duda += 1
                if r["bloqueados_tras_cooperar"]:
                    bloq_coop += 1
                    lock = LOCK_NORMAL + rec
                    extra = rec * (r["bloqueados_tras_cooperar"] - 1)
                    bloqueados_lista.append(rec)
                else:
                    lock = LOCK_NORMAL + 4
        locks_2pc += lock * n if lock == LOCK_NORMAL or lock == LOCK_NORMAL + 4 else LOCK_NORMAL * n + (lock - LOCK_NORMAL) * r["bloqueados_tras_cooperar"]
        max_lock = max(max_lock, lock)
    llegadas_bloqueadas = 0
    for rec in bloqueados_lista:
        for _t in range(rec):
            if rng.random() < 0.2 * 0.1:  # 0,2 transacciones por paso, 10 % tocan las mismas filas
                llegadas_bloqueadas += 1
    # sagas con el mismo número de transacciones
    rng = random.Random(8585)
    comp_ejec = comp_fallidas = sagas_fallo_negocio = ventana_total = reintento_ventana = 0
    lock_saga = 0
    for _ in range(T):
        pasos = 3
        ventana = 2 * pasos
        fallo = rng.random() < 0.03
        if fallo:
            sagas_fallo_negocio += 1
            for _c in range(pasos - 1):
                comp_ejec += 1
                ok = False
                for _try in range(3):
                    ventana += 2
                    if rng.random() >= 0.2:
                        ok = True
                        break
                if not ok:
                    comp_fallidas += 1
        if rng.random() < q:  # el orquestador cae y reanuda desde su registro
            ventana += rng.randint(100, 1000)
            reintento_ventana += 1
        ventana_total += ventana
        lock_saga += pasos * 1
    lecturas_parciales = sum(1 for _t in range(ventana_total) if rng.random() < 0.2 * 0.1)
    return {"experimento": "dos_fases", "participantes": n,
            "supuestos": "3 participantes; el coordinador cae con probabilidad 1 % por transacción en un punto al azar entre los ocho intermedios; recuperación "
                         "de 100 a 1 000 pasos; 0,2 transacciones nuevas por paso y 10 % de ellas tocan las mismas filas; fallo de negocio del 3 % en sagas, compensación que "
                         "falla el 20 % por intento con 3 intentos. Tiempo en pasos de simulación, no en segundos.",
            "escenarios_totales": len(escenarios), "por_punto": por_punto,
            "ocho_votos_sin_preparar": {"vectores_con_votos_mixtos": sin_prep, "vectores_totales": 2 ** n},
            "montecarlo_2pc": {"transacciones": T, "con_participantes_en_duda": en_duda, "bloqueadas_tras_cooperar": bloq_coop,
                               "pasos_de_cerrojo_totales": locks_2pc, "cerrojo_maximo_de_una_fila": max_lock,
                               "llegadas_conflictivas_bloqueadas": llegadas_bloqueadas},
            "montecarlo_saga": {"transacciones": T, "fallos_de_negocio": sagas_fallo_negocio, "compensaciones_ejecutadas": comp_ejec,
                                "compensaciones_agotadas": comp_fallidas, "orquestador_caido": reintento_ventana,
                                "pasos_de_cerrojo_totales": lock_saga, "pasos_con_estado_intermedio_visible": ventana_total,
                                "lecturas_conflictivas_que_ven_estado_parcial": lecturas_parciales}}


# =================================================================== C014 · Linealizabilidad (método Jepsen)
INF = 10 ** 9


class Tope(Exception):
    pass


def verificar(ops: list, memo: bool = True, tope: int = 200000) -> tuple[bool | None, int]:
    """Búsqueda de Wing y Gong con memoria de Lowe sobre un registro. ops: (invocación, respuesta|INF, tipo 'w'|'r', valor).
    Devuelve (linealizable, nodos explorados); None si se supera el tope."""
    ops = sorted(ops, key=lambda o: (o[0], o[1]))
    n = len(ops)
    completa = 0
    for i, o in enumerate(ops):
        if o[1] != INF:
            completa |= 1 << i
    visto: set = set()
    nodos = [0]

    def buscar(mask: int, val: int) -> bool:
        nodos[0] += 1
        if nodos[0] > tope:
            raise Tope
        if mask & completa == completa:
            return True
        if memo:
            if (mask, val) in visto:
                return False
        minresp = min(ops[j][1] for j in range(n) if not mask >> j & 1)
        for i in range(n):
            if mask >> i & 1:
                continue
            inv, _resp, tipo, v = ops[i]
            if inv > minresp:
                continue
            if tipo == "w":
                if buscar(mask | 1 << i, v):
                    return True
            elif v == val:
                if buscar(mask | 1 << i, val):
                    return True
        if memo:
            visto.add((mask, val))
        return False

    try:
        return buscar(0, 0), nodos[0]
    except Tope:
        return None, nodos[0]


def generar(rng: random.Random, almacen: str, clientes: int = 5, ops_cliente: int = 6, dominio: int = 4, p_info: float = 0.05) -> tuple[list, bool]:
    """Genera una historia: cada operación se aplica en un instante entre su invocación y su respuesta. Devuelve (ops, hubo_fallo_efectivo)."""
    crudas = []
    for c in range(clientes):
        t = rng.randint(0, 2)
        for _ in range(ops_cliente):
            dur = rng.randint(1, 6)
            tipo = "w" if rng.random() < 0.4 else "r"
            valor = rng.randint(1, dominio) if tipo == "w" else 0
            crudas.append({"c": c, "inv": t, "resp": t + dur, "tipo": tipo, "v": valor, "ap": t + rng.random() * dur})
            t = t + dur + rng.randint(0, 2)
    crudas.sort(key=lambda o: (o["ap"], o["c"], o["inv"]))
    reg, hist = 0, [(-1.0, 0)]  # hist: (instante, valor)
    div_b = {"reg": 0}
    w0, w1 = 12.0, 40.0
    efectivo = False
    out = []
    for o in crudas:
        enb = almacen == "cerebro_dividido" and w0 <= o["ap"] < w1 and o["c"] % 2 == 1
        if almacen == "cerebro_dividido" and o["ap"] >= w0 and not div_b.get("iniciado"):
            div_b["reg"], div_b["iniciado"] = reg, True
        info = rng.random() < p_info
        if o["tipo"] == "w":
            aplicar = True
            if almacen == "escritura_perdida" and rng.random() < 0.04:
                aplicar = False
                efectivo = True
            if info and rng.random() < 0.5:
                aplicar = False
            if aplicar:
                if enb:
                    div_b["reg"] = o["v"]
                    efectivo = True
                else:
                    reg = o["v"]
                    hist.append((o["ap"], reg))
            out.append((o["inv"], INF if info else o["resp"], "w", o["v"]))
        else:
            if enb:
                val = div_b["reg"]
                if val != reg:
                    efectivo = True
            elif almacen == "lectura_vieja" and rng.random() < 0.2:
                t_old = o["ap"] - rng.randint(4, 12)
                val = ([v for (t, v) in hist if t <= t_old] or [0])[-1]
                if val != reg:
                    efectivo = True
            else:
                val = reg
            if not info:
                out.append((o["inv"], o["resp"], "r", val))
    return out, efectivo


def chequeo_debil(ops: list) -> bool:
    """Comprobación ingenua: cada lectura devuelve el valor inicial o algún valor escrito. Acepta casi todo."""
    escritos = {0} | {o[3] for o in ops if o[2] == "w"}
    return all(o[3] in escritos for o in ops if o[2] == "r")


def autopruebas() -> dict:
    casos = [
        ("escritura y lectura secuenciales", [(0, 1, "w", 1), (2, 3, "r", 1)], True),
        ("lectura vieja tras una escritura terminada", [(0, 1, "w", 1), (2, 3, "r", 0)], False),
        ("lectura concurrente puede ver el valor viejo", [(0, 5, "w", 1), (1, 2, "r", 0)], True),
        ("dos lecturas concurrentes con orden imposible", [(0, 9, "w", 1), (1, 3, "r", 1), (4, 6, "r", 0)], False),
        ("escritura sin respuesta que pudo aplicarse", [(0, INF, "w", 2), (3, 4, "r", 2)], True),
        ("escritura sin respuesta que pudo no aplicarse", [(0, INF, "w", 2), (3, 4, "r", 0)], True),
        ("lectura de un valor que nadie escribió", [(0, 1, "w", 1), (2, 3, "r", 3)], False),
    ]
    ok = 0
    for _nombre, ops, esperado in casos:
        r, _n = verificar(ops)
        ok += r is esperado
    return {"casos": len(casos), "correctos": ok}


def exp_linealizabilidad() -> dict:
    out = {"experimento": "linealizabilidad",
           "supuestos": "Registro de un solo valor con escrituras (valores 1 a 4) y lecturas; 5 clientes por 6 operaciones; cada operación se aplica en un instante entre su "
                        "invocación y su respuesta; 5 % de operaciones sin respuesta (las lecturas sin respuesta se descartan, las escrituras se aplican con probabilidad "
                        "0,5). Almacenes defectuosos de modelo propio; tope de 200 000 nodos por historia. Nodos = estados explorados, no segundos.",
           "autopruebas": autopruebas()}
    N = 1500
    almacenes = {}
    for k, nombre in enumerate(["correcto", "lectura_vieja", "escritura_perdida", "cerebro_dividido"]):
        rng = random.Random(9000 + k)
        no_lin = incon = efect = deb_ok = nodos_tot = 0
        efect_no_lin = efect_detectadas_debil = 0
        mx = 0
        for _ in range(N):
            ops, ef = generar(rng, nombre)
            r, nodos = verificar(ops)
            nodos_tot += nodos
            mx = max(mx, nodos)
            efect += ef
            if r is None:
                incon += 1
            elif r is False:
                no_lin += 1
                efect_no_lin += 1
                if not chequeo_debil(ops):
                    efect_detectadas_debil += 1
        almacenes[nombre] = {"historias": N, "con_fallo_inyectado_efectivo": efect, "no_linealizables": no_lin, "inconclusas": incon,
                             "detectadas_por_el_chequeo_debil": efect_detectadas_debil, "nodos_medios": round(nodos_tot / N, 1), "nodos_maximos": mx}
    out["almacenes"] = almacenes
    # costo frente a la concurrencia
    coste = {}
    for cl in (2, 4, 6, 8, 10):
        rng = random.Random(9500 + cl)
        con, sin = [], []
        topados_sin = 0
        for _ in range(100):
            ops, _ef = generar(rng, "correcto", clientes=cl, ops_cliente=4)
            _r, n1 = verificar(ops, memo=True)
            r2, n2 = verificar(ops, memo=False, tope=20000)
            con.append(n1)
            sin.append(n2)
            topados_sin += r2 is None
        coste[str(cl)] = {"operaciones_por_historia": cl * 4, "nodos_medios_con_memoria": round(statistics.mean(con), 1), "nodos_maximos_con_memoria": max(con),
                          "nodos_medios_sin_memoria": round(statistics.mean(sin), 1), "topadas_sin_memoria_de_100": topados_sin}
    out["coste_segun_clientes"] = {"historias": 100, "tope_sin_memoria": 20000, "resultado": coste}
    # costo de las operaciones sin respuesta
    info = {}
    for p in (0.0, 0.05, 0.15, 0.30):
        rng = random.Random(9700 + int(p * 100))
        nodos = []
        for _ in range(300):
            ops, _ef = generar(rng, "correcto", clientes=6, ops_cliente=5, p_info=p)
            _r, nd = verificar(ops)
            nodos.append(nd)
        info[str(p)] = {"nodos_medios": round(statistics.mean(nodos), 1), "nodos_maximos": max(nodos)}
    out["coste_segun_operaciones_sin_respuesta"] = {"historias": 300, "clientes": 6, "ops_por_cliente": 5, "resultado": info}
    return out


EXPERIMENTOS = {"raft": exp_raft, "crdt": exp_crdt, "dos_fases": exp_dos_fases, "linealizabilidad": exp_linealizabilidad}


def main(argv: list[str]) -> int:
    which = argv[1] if len(argv) > 1 else "todo"
    if which not in (*EXPERIMENTOS, "todo"):
        print("uso: python scripts/experiments_part32_amp.py {raft|crdt|dos_fases|linealizabilidad|todo}", file=sys.stderr)
        return 2
    for nombre, fn in EXPERIMENTOS.items():
        if which in (nombre, "todo"):
            print(json.dumps(fn(), ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
