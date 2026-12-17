#!/usr/bin/env python3
"""Genera un ZIP per a importar els materials de l'alumnat en un recurs Llibre de Moodle.

Ús (des de l'arrel del repositori):
    pip install markdown
    python3 eines/genera-llibre-moodle.py

Ixida:
    moodle/llibre/*.html + img/        fitxers que formen el ZIP (per a revisar-los)
    moodle/llibre-qualificador-avancat-ceedcv.zip

Com s'importa a Moodle:
    1. Afig un recurs «Llibre» al curs.
    2. Dins del llibre: Administració del llibre -> Importa capítol.
    3. Tipus: «Cada fitxer HTML representa un capítol»; tria el ZIP i premeu Importa.

Regles de l'importador de Moodle (mod/book/tool/importhtml) que este script respecta:
  - Cada fitxer HTML de primer nivell és un capítol; l'ordre és l'ordre natural dels noms.
  - El títol del capítol és el contingut de <title>; el cos és el que hi ha dins de <body>.
  - Un fitxer el nom del qual acaba en «_sub.html» és un subcapítol del capítol anterior.
  - Els enllaços entre capítols només es converteixen si NO porten àncora (#...).
  - Les imatges relatives (img/...) s'incorporen al llibre.
Els fitxers font són els mateixos que usa aula/ (aula/src/*.md), però sense JavaScript, formularis
ni fulls d'estil propis: el llibre usa l'aspecte del tema de Moodle (classes de Bootstrap).
"""
import glob
import html
import os
import re
import shutil
import sys
import zipfile

import markdown

ARREL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ARREL, "aula", "src")
IMG_SRC = os.path.join(ARREL, "aula", "img")
EIXIDA = os.path.join(ARREL, "moodle", "llibre")
ZIP = os.path.join(ARREL, "moodle", "llibre-qualificador-avancat-ceedcv.zip")

# Pàgines que es divideixen en subcapítols (un per apartat «## »).
DIVIDIDES = {"sessio-1.html", "sessio-2.html", "formules.html", "referents.html", "casos.html"}
TITOLS = {
    "index.html": "Presentació",
    "sessio-1.html": "Sessió 1 · Repensar el qualificador",
    "sessio-2.html": "Sessió 2 · Automatització, anàlisi i fórmules",
    "formules.html": "Guia de fórmules per a Aules",
    "referents.html": "Referents d'avaluació",
    "practiques.html": "Quadern de pràctiques",
    "casos.html": "Cinc casos pràctics",
    "treball-en-linia.html": "Treball en línia",
    "fitxa-resum.html": "Fitxa resum",
}
CLASSES = {"💡": "alert-success", "⚠": "alert-warning", "✋": "alert-info", "📊": "alert-secondary",
           "💬": "alert-primary", "ℹ": "alert-secondary"}
EXT = ["tables", "fenced_code", "md_in_html", "attr_list", "sane_lists"]


def slug(titol):
    t = titol.lower().translate(str.maketrans("àèéíòóúïüç·", "aeeioouiuc-"))
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def net(t):
    """Text pla per a títols: sense codi ni etiquetes."""
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", t.replace("`", ""))).strip()


def llig(path):
    t = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", t, re.S)
    meta = dict(re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M))
    return meta, m.group(2)


def seccions(cos):
    parts = re.split(r"^## (.+)$", cos, flags=re.M)
    intro = parts[0].strip()
    return intro, [(parts[i].strip(), parts[i + 1].strip()) for i in range(1, len(parts), 2)]


# ---------- adaptació del Markdown per al llibre ----------
def formularis_a_text(md):
    """Els formularis (JavaScript, localStorage) no funcionen en un llibre: es converteixen en preguntes."""
    def una(m):
        blocs = re.split(r'<div data-q="[^"]*">', m.group(0))[1:]
        out = []
        for b in blocs:
            q = re.search(r'<label class="q"[^>]*>(.*?)</label>', b, re.S) or re.search(r'<p class="q"><b>(.*?)</b></p>', b, re.S)
            if not q:
                continue
            out.append("**" + net(q.group(1)) + "**")
            opts = [net(x[1]) for x in re.findall(r'<label><input[^>]*value="([^"]*)"[^>]*>\s*([^<]*)</label>', b)]
            if opts:
                out.append("*Opcions:* " + " · ".join(opts))
            ph = re.search(r'placeholder="([^"]*)"', b)
            if ph:
                out.append("*Orientació:* " + html.unescape(ph.group(1)))
        return "\n\n".join(out) + "\n"
    return re.sub(r"<form data-save=.*?</form>", una, md, flags=re.S)


def adapta_treball(md):
    md = re.sub(r"## Com funcionen les plantilles.*?(?=\n## )",
                "## Com entregar-ho\n\nCopieu les preguntes a un document propi, responeu-les i pugeu el fitxer a la tasca "
                "corresponent del curs.\n", md, flags=re.S)
    return formularis_a_text(md)


# ---------- conversió a HTML de capítol ----------
def converteix(md, mapa):
    h = markdown.markdown(md, extensions=EXT)

    def cita(m):
        cos = m.group(1)
        txt = re.sub(r"<[^>]+>", "", cos).strip()
        for k, c in CLASSES.items():
            if txt.startswith(k):
                return f'<div class="alert {c}" role="note">{cos}</div>'
        if txt.startswith("«"):
            return f'<blockquote style="border-left:4px solid #17706B;padding-left:1em;font-weight:bold">{cos}</blockquote>'
        return f'<div class="alert alert-secondary" role="note">{cos}</div>'

    h = re.sub(r"<blockquote>(.*?)</blockquote>", cita, h, flags=re.S)
    h = h.replace("<table>", '<div class="table-responsive"><table class="table table-bordered generaltable">')
    h = h.replace("</table>", "</table></div>")
    h = re.sub(r'<img (?![^>]*class=)', '<img class="img-fluid" ', h)
    h = h.replace(' class="banner"', "")
    # enllaços entre capítols: sense àncora (l'importador no la resol)
    def enllac(m):
        pagina, _, anc = m.group(1), m.group(2), m.group(3)
        dest = mapa["sec"].get((pagina, anc)) or mapa["pag"].get(pagina)
        return f'href="{dest}"' if dest else m.group(0)
    h = re.sub(r'href="([a-z0-9-]+\.html)(#([^"]*))?"', enllac, h)
    # els emojis de pla suplementari no s'emmagatzemen bé en bases de dades antigues: fora
    h = re.sub("[\U00010000-\U0010ffff\ufe0f]", "", h)
    h = re.sub(r"<(p|strong)>\s+", r"<\1>", h)
    return h


def baixa_titols(h):
    """Dins d'un capítol, el títol del capítol ja és un h3: els apartats interns van un nivell més avall."""
    h = h.replace("<h4>", "<h5>").replace("</h4>", "</h5>")
    return h.replace("<h3>", "<h4>").replace("</h3>", "</h4>")


def pagina(titol, cos):
    return ('<!DOCTYPE html>\n<html lang="ca">\n<head>\n'
            '<meta http-equiv="Content-Type" content="text/html; charset=utf-8">\n'
            f"<title>{html.escape(titol, quote=False)}</title>\n</head>\n<body>\n{cos}\n</body>\n</html>\n")


def main():
    fonts = sorted(glob.glob(os.path.join(SRC, "*.md")))
    pags = []
    for f in fonts:
        meta, cos = llig(f)
        pags.append((meta, cos))

    # --- 1a passada: noms de fitxer i mapa d'enllaços
    nom, n = {}, 0
    mapa = {"pag": {}, "sec": {}}
    plan = []  # (fitxer, titol, cos_html_pendent)
    for meta, cos in pags:
        fx = meta["fitxer"]
        base = slug(fx.replace(".html", "")) or "pagina"
        n += 1
        pare = f"{n:03d}-{base}.html"
        mapa["pag"][fx] = pare
        if fx in DIVIDIDES:
            intro, sec = seccions(cos)
            for t, _ in sec:
                n += 1
                f = f"{n:03d}-{base}-{slug(net(t))[:40]}_sub.html"
                mapa["sec"][(fx, slug(t))] = f
                nom[(fx, t)] = f

    # --- 2a passada: contingut
    fitxers = {}
    for meta, cos in pags:
        fx = meta["fitxer"]
        titol = TITOLS[fx]
        if fx == "treball-en-linia.html":
            cos = adapta_treball(cos)
            meta = dict(meta, lead="Dues tasques entre sessions: analitzar el vostre qualificador i dissenyar-ne un de competencial. "
                                   "Copieu les preguntes a un document i pugeu-lo a la tasca del curs.")
        if fx == "index.html":
            llista = "<ul>\n" + "\n".join(
                f'<li><a href="{mapa["pag"][m["fitxer"]]}"><strong>{html.escape(m["nav"])}</strong></a> · {html.escape(m.get("descripcio", ""))}</li>'
                for m, _ in pags if m["fitxer"] != "index.html") + "\n</ul>"
            cos = cos.replace("{{GRAELLA}}", "@@GRAELLA@@")
        cap = f'<p class="text-muted">{html.escape(meta.get("kicker", ""))}</p>\n<p class="lead">{html.escape(meta.get("lead", ""))}</p>\n'
        intro, sec = seccions(cos)
        if fx in DIVIDIDES:
            items = "\n".join(f"<li>{html.escape(net(t))}</li>" for t, _ in sec)
            html_pare = cap + (converteix(intro, mapa) if intro else "") + \
                f"<p>Apartats d'este capítol (els trobareu com a subcapítols a l'índex del llibre):</p>\n<ul>\n{items}\n</ul>\n"
            fitxers[mapa["pag"][fx]] = pagina(titol, html_pare)
            for t, c in sec:
                cos_h = baixa_titols(converteix(c, mapa))
                fitxers[nom[(fx, t)]] = pagina(net(t), cos_h)
        else:
            cos_h = converteix(intro, mapa) if intro else ""
            for t, c in sec:
                cos_h += f"\n<h3>{html.escape(net(t))}</h3>\n" + baixa_titols(converteix(c, mapa))
            fitxers[mapa["pag"][fx]] = pagina(titol, cap + cos_h)
        if fx == "index.html":
            k = mapa["pag"][fx]
            fitxers[k] = fitxers[k].replace("@@GRAELLA@@", llista).replace("<p>" + llista + "</p>", llista)

    # --- escriptura
    if os.path.isdir(EIXIDA):
        shutil.rmtree(EIXIDA)
    os.makedirs(os.path.join(EIXIDA, "img"))
    for f, c in fitxers.items():
        open(os.path.join(EIXIDA, f), "w", encoding="utf-8").write(c)
    usades = set()
    for c in fitxers.values():
        usades.update(re.findall(r'src="(img/[^"]+)"', c))
    for u in usades:
        shutil.copy(os.path.join(IMG_SRC, os.path.basename(u)), os.path.join(EIXIDA, u))
    os.makedirs(os.path.dirname(ZIP), exist_ok=True)
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(fitxers):
            z.write(os.path.join(EIXIDA, f), f)
        for u in sorted(usades):
            z.write(os.path.join(EIXIDA, u), u)
    print(f"{len(fitxers)} capítols, {len(usades)} imatge(s) -> {os.path.relpath(ZIP, ARREL)}")


if __name__ == "__main__":
    sys.exit(main())
