"""Genera la superficie de anexos, sus páginas del portal y el bloque del README.

El contenido pedagógico vive en ``anexos/*.md``. Este script solo deriva navegación,
portada, HTML y copias de SVG. ``--check`` impide publicar derivados desactualizados.
"""
from __future__ import annotations

import argparse
import html
import posixpath
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import cross_references  # noqa: E402
from annexes_data import ANNEXES  # noqa: E402

GITHUB_BLOB = "https://github.com/vladimiracunadev-create/modern-software-engineering-program/blob/main/"
PROGRAM_NAME = "Programa de Ingeniería de Software Moderna"


def annex_path(annex: dict[str, str]) -> str:
    return f"anexos/{annex['slug']}.md"


def readme_section() -> str:
    rows = "\n".join(
        f"- [{annex['title']}]({annex_path(annex)}) — {annex['hook']}"
        for annex in ANNEXES
    )
    return f"""## 🧰 Anexos profesionales: decisiones que atraviesan todo el ciclo

Antes de contrastar la teoría con los casos reales, estos anexos reúnen decisiones que reaparecen en
casi cualquier producto: **qué derechos y obligaciones acompañan a cada activo**, **qué significa una versión**,
**cuánto cuesta realmente crear, operar y vender software** **qué arquitectura sostiene sus atributos de calidad**,
**qué nivel de servicio se puede prometer** y **cómo se tratan los datos de las personas**. Son una superficie propia: no son clases ni
partes y no alteran sus conteos. Cada anexo incluye mecanismos, diagramas SVG interpretados, práctica,
ejercicios, criterios de aceptación, límites y fuentes primarias u oficiales verificadas.

{rows}
"""


def index_markdown() -> str:
    cards = "\n".join(
        f"{i}. **[{annex['title']}]({annex['slug']}.md).** {annex['hook']}"
        for i, annex in enumerate(ANNEXES, 1)
    )
    return f"""# Anexos profesionales

[↑ Programa](../README.md) · [Casos de estudio →](../casos/exito/README.md)

> Los anexos son material transversal de consulta. No sustituyen las clases que desarrollan cada competencia ni
> constituyen asesoría legal, fiscal o contable.

## Por qué existen

Una decisión de arquitectura puede ser técnicamente correcta y aun así fracasar porque la licencia impide la
distribución prevista, porque dos componentes entienden versiones de manera incompatible o porque el precio no
cubre soporte, riesgo y operación. Los anexos conectan esas capas antes de estudiar empresas y fallos reales.

## Recorrido recomendado

{cards}

## Cómo estudiarlos

1. Empieza por el escenario conductor y escribe tu decisión antes de leer la propuesta.
2. Interpreta cada figura y anota dónde deja de valer para tu contexto.
3. Completa la práctica con datos propios y conserva supuestos, fuentes y fecha.
4. Lleva el artefacto resultante a los casos de estudio: úsalo para interrogar la evidencia, no para imitarla.

## Contrato editorial

Cada anexo declara resultados observables, explica mecanismo y límites, usa ejemplos y contraejemplos, propone
una práctica reproducible, gradúa ejercicios, ofrece criterios de aceptación y vincula fuentes a las afirmaciones
que respaldan. Los SVG no repiten tablas: muestran relaciones, secuencias, distribuciones o sensibilidad.

[↑ Programa](../README.md) · [Casos de estudio →](../casos/exito/README.md)
"""


LINK = re.compile(r'(!?)\[([^\]]*)\]\(([^)\s]+)((?:\s+"[^"]*")?)\)')


def site_target(source_dir: str, target: str) -> str:
    path, _, anchor = target.partition("#")
    suffix = f"#{anchor}" if anchor else ""
    resolved = posixpath.normpath(posixpath.join(source_dir, path))
    class_match = re.fullmatch(r"classes/part-\d\d-[^/]+/se-(p\d{2,3}-c\d{3,})-[^/]+/README\.md", resolved)
    if class_match:
        return f"../classes/SE-{class_match.group(1).upper()}.html{suffix}"
    part_match = re.fullmatch(r"classes/part-(\d\d)-[^/]+/README\.md", resolved)
    if part_match:
        return f"../parts/{part_match.group(1)}.html{suffix}"
    if resolved == "README.md":
        return f"../index.html{suffix}"
    if resolved == "anexos/README.md":
        return f"index.html{suffix}"
    annex_match = re.fullmatch(r"anexos/([a-z0-9-]+)\.md", resolved)
    if annex_match:
        return f"{annex_match.group(1)}.html{suffix}"
    if resolved.startswith("anexos/figures/"):
        return f"figures/{resolved.rsplit('/', 1)[1]}"
    if resolved.startswith("casos/"):
        parts = resolved.split("/")
        if len(parts) >= 3:
            page = "index.html" if parts[2] == "README.md" else parts[2].removesuffix(".md") + ".html"
            return f"../casos/{parts[1]}/{page}{suffix}"
    return GITHUB_BLOB + resolved + suffix


def portal_markdown(markdown: str, source: str) -> str:
    source_dir = posixpath.dirname(source)

    def replace(match: re.Match[str]) -> str:
        bang, label, target, caption = match.groups()
        if bang:
            return f"![{label}]({site_target(source_dir, target)}{caption})"
        if re.match(r"^(?:[a-z][a-z0-9+.-]*:|#)", target):
            return match.group(0)
        return f"[{label}]({site_target(source_dir, target)}{caption})"

    return LINK.sub(replace, cross_references.resolve(markdown, source_dir))


LOCAL_LINK = re.compile(r"\[([^\]\[<]+)\]\(((?:[\w-]+\.html|#)[^)\s<\"]*)\)")


def link_local(body: str) -> str:
    """El conversor común no enlaza páginas hermanas ni anclas; se completan aquí."""
    return LOCAL_LINK.sub(r'<a href=""></a>', body)


def page(title: str, description: str, eyebrow: str, hero: str, nav: str, body: str, toc: str, source: str) -> str:
    return (
        '<!doctype html><html lang="es"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<meta name="description" content="{html.escape(description)}">'
        f'<title>{html.escape(title)}</title><link rel="stylesheet" href="../assets/styles.css"></head><body>'
        '<a class="skip" href="#content">Saltar al contenido</a>'
        f'<main class="lesson" id="content">{nav}<header class="lesson-hero"><p class="eyebrow">{html.escape(eyebrow)}</p>'
        f'<h1>{html.escape(title)}</h1><p>{html.escape(hero)}</p></header>'
        f'<div class="lesson-shell"><nav class="lesson-toc" aria-label="Contenido de la página"><strong>En esta página</strong><ol>{toc}</ol></nav>'
        f'<article class="lesson-content">{body}</article></div>'
        f'<p class="source-link"><a href="{GITHUB_BLOB + source}">Ver el archivo fuente en GitHub</a></p>{nav}</main>'
        f'<footer>{PROGRAM_NAME} · Anexos profesionales</footer></body></html>\n'
    )


def nav_for(index: int | None) -> str:
    if index is None:
        return '<nav class="class-nav" aria-label="Navegación de anexos"><a href="../index.html">Programa</a><span>Anexos</span><a href="../casos/exito/index.html">Casos →</a><span></span></nav>'
    previous = ANNEXES[index - 1] if index else None
    following = ANNEXES[index + 1] if index + 1 < len(ANNEXES) else None
    left = f'<a href="{previous["slug"]}.html">← {html.escape(previous["short"])}</a>' if previous else '<span>Inicio</span>'
    right = f'<a href="{following["slug"]}.html">{html.escape(following["short"])} →</a>' if following else '<a href="../casos/exito/index.html">Casos →</a>'
    return f'<nav class="class-nav" aria-label="Navegación entre anexos">{left}<a href="index.html">Anexos</a><a href="../index.html">Programa</a>{right}</nav>'


def site_pages(read) -> dict[Path, str]:
    from build_phase3 import markdown_to_html

    result: dict[Path, str] = {}
    source = "anexos/README.md"
    body, headings = markdown_to_html(portal_markdown(read(source), source))
    toc = "".join(f'<li><a href="#{a}">{html.escape(t)}</a></li>' for a, t in headings)
    result[ROOT / "site/anexos/index.html"] = page(
        "Anexos profesionales", "Licencias, versiones, costos, arquitecturas, servicio y privacidad.",
        "Superficie transversal · antes de los casos de estudio",
        "Mapas de decisión para llevar teoría técnica a contratos, releases, economía y diseño reales.",
        nav_for(None), link_local(body), toc, source,
    )
    for index, annex in enumerate(ANNEXES):
        source = annex_path(annex)
        body, headings = markdown_to_html(portal_markdown(read(source), source))
        toc = "".join(f'<li><a href="#{a}">{html.escape(t)}</a></li>' for a, t in headings)
        result[ROOT / f"site/anexos/{annex['slug']}.html"] = page(
            annex["title"], annex["hook"], "Anexo profesional · consulta y práctica",
            annex["hook"], nav_for(index), link_local(body), toc, source,
        )
    return result


def expected_files() -> dict[Path, str]:
    files: dict[Path, str] = {ROOT / "anexos/README.md": index_markdown()}
    fresh = {"anexos/README.md": files[ROOT / "anexos/README.md"]}

    def read(rel: str) -> str:
        if rel in fresh:
            return fresh[rel]
        return (ROOT / rel).read_text(encoding="utf-8")

    files.update(
        {
            path: cross_references.resolve_html(content, posixpath.dirname(path.relative_to(ROOT).as_posix()))
            for path, content in site_pages(read).items()
        }
    )
    for svg in sorted((ROOT / "anexos/figures").glob("*.svg")):
        files[ROOT / "site/anexos/figures" / svg.name] = svg.read_text(encoding="utf-8")
    return files


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    stale: list[str] = []
    for path, content in expected_files().items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(path.relative_to(ROOT).as_posix())
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
    if stale:
        print("ANNEXES_STALE: " + ", ".join(stale), file=sys.stderr)
        return 1
    print(("ANNEXES_CHECK_OK" if args.check else "ANNEXES_BUILD_OK") + f": {len(ANNEXES)} anexos")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
