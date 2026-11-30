#!/usr/bin/env python3
"""Genera text-formador.html a partir de text-formador.md.

Ús (des de l'arrel del repositori):
    python3 eines/md2html.py

Convencions del Markdown (les mateixes que el curs bàsic):
    # SESSIÓ 1 · BLOC 1 · Títol (0:00 – 0:20)      -> capçalera de part
    ## Diapositiva 1.1 · Títol (0:00 – 0:02 · 2 min) -> targeta de diapositiva
    **Objectiu:** ...                               -> objectiu
    > text                                          -> què dir
    > *(Exemple · si hi ha temps)* text             -> què dir, opcional
    *[acció]* o - *[acció]*                         -> què fer
    ⚠ text                                          -> atenció
    **Transició:** ...                              -> transició
    taules | ... | i blocs ```                      -> dades de la diapositiva
    `captures/xxx.png` dins d'una acció             -> imatge (si el fitxer existeix)
"""
import html
import os
import re

ARREL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EINES = os.path.join(ARREL, "eines")
FONT = os.path.join(ARREL, "text-formador.md")
EIXIDA = os.path.join(ARREL, "text-formador.html")

COLORS = ["p0", "p1", "p2", "p3", "p4", "s2e", "s2a", "s2b", "s2c", "s2d", "p0"]


def majus(t):
    """BLOC 1 · Títol -> Bloc 1 · Títol (manté les sigles com CTO)."""
    return re.sub(r"\b(BLOC|OBERTURA|PAUSA|SESSIÓ)\b", lambda m: m.group(1).capitalize(), t)


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![\w*])\*([^*]+)\*(?![\w*])", r"<i>\1</i>", t)
    return t


def taula(linies):
    files = [l.strip().strip("|").split("|") for l in linies if not re.match(r"^\|[\s\-:|]+\|$", l.strip())]
    out = ['<div class="tw"><table>']
    for i, f in enumerate(files):
        tag = "th" if i == 0 else "td"
        out.append("<tr>" + "".join(f"<{tag}>{inline(c.strip())}</{tag}>" for c in f) + "</tr>")
    out.append("</table></div>")
    return "\n".join(out)


def blocs(text):
    """Separa en blocs per línies buides, respectant els blocs de codi."""
    res, act, codi = [], [], False
    for l in text.split("\n"):
        if l.startswith("```"):
            act.append(l)
            if codi:
                res.append(act)
                act = []
            codi = not codi
            continue
        if not codi and not l.strip():
            if act:
                res.append(act)
            act = []
            continue
        act.append(l)
    if act:
        res.append(act)
    return res


def temps(titol):
    m = re.search(r"\(([^)]*\d:\d\d[^)]*)\)\s*$", titol)
    if not m:
        return titol.strip(), "", ""
    t = m.group(1)
    inici = re.match(r"\s*(\d:\d\d)", t)
    return titol[: m.start()].strip(), t, inici.group(1) if inici else ""


def diapositiva(sid, num, titol, cos):
    nom, t, _ = temps(titol)
    goal, say, do, watch, nxt, data, figs = "", [], [], [], "", [], []
    for b in blocs(cos):
        primer = b[0]
        if primer.startswith("**Objectiu:**"):
            goal = "<b>Objectiu:</b> " + inline(" ".join(b).replace("**Objectiu:**", "").strip())
        elif primer.startswith("**Transició:**"):
            nxt = inline(" ".join(b).replace("**Transició:**", "").strip())
        elif primer.startswith(">"):
            p = " ".join(x.lstrip(">").strip() for x in b)
            extra = "*(Exemple · si hi ha temps)*" in p
            p = p.replace("*(Exemple · si hi ha temps)*", "").strip()
            say.append(f'<p class="extra">{inline(p)}</p>' if extra else f"<p>{inline(p)}</p>")
        elif primer.startswith("⚠"):
            watch.append("<p>" + inline(" ".join(b).lstrip("⚠").strip()) + "</p>")
        elif primer.startswith("|"):
            data.append(taula(b))
        elif primer.startswith("```"):
            data.append('<pre class="code">' + html.escape("\n".join(b[1:-1])) + "</pre>")
        elif re.match(r"^(- )?\*\[", primer):
            for x in b:
                x = re.sub(r"^- ", "", x.strip())
                x = re.sub(r"^\*\[(.*)\]\*$", r"\1", x)
                for img in re.findall(r"`(captures/[^`]+\.png)`", x):
                    if os.path.exists(os.path.join(ARREL, img)):
                        figs.append(img)
                do.append(f"<li>{inline(x)}</li>")
        else:
            say.append(f"<p>{inline(' '.join(b))}</p>")
    h = [f'<article class="slide" id="{sid}">',
         f'  <header><span class="n">Diapositiva {num}</span><h3>{inline(nom)}</h3>'
         + (f'<span class="t">{html.escape(t)}</span>' if t else "") + "</header>"]
    if goal:
        h.append(f'  <p class="goal">{goal}</p>')
    h.append(f'  <div class="cols{"" if figs else " solo"}"><div>')
    if say:
        h.append('    <section class="blk say"><h4>Què dir</h4>\n' + "\n".join(say) + "\n    </section>")
    if data:
        h.append('    <section class="blk data"><h4>A pantalla</h4>\n' + "\n".join(data) + "\n    </section>")
    if do:
        h.append('    <section class="blk do"><h4>Què fer</h4><ol>' + "".join(do) + "</ol></section>")
    if watch:
        h.append('    <section class="blk watch"><h4>Atenció</h4>' + "".join(watch) + "</section>")
    if nxt:
        h.append(f'    <p class="next"><b>Transició:</b> {nxt}</p>')
    h.append("  </div>")
    if figs:
        h.append("  <figure>" + "".join(
            f'<img src="{f}" alt="{html.escape(os.path.basename(f))}" loading="lazy"><figcaption>{html.escape(f)}</figcaption>'
            for f in figs) + "</figure>")
    h.append("  </div>\n</article>")
    return "\n".join(h)


def contingut_generic(cos):
    out = []
    for b in blocs(cos):
        if b[0].startswith("|"):
            out.append(taula(b))
        elif b[0].startswith("```"):
            out.append('<pre class="code">' + html.escape("\n".join(b[1:-1])) + "</pre>")
        elif re.match(r"^\d+\. ", b[0]):
            out.append("<ol>" + "".join(f"<li>{inline(re.sub(r'^\d+\. ', '', x))}</li>" for x in b) + "</ol>")
        elif b[0].startswith("- "):
            out.append("<ul>" + "".join(f"<li>{inline(x[2:])}</li>" for x in b) + "</ul>")
        elif b[0].strip() == "---":
            continue
        else:
            out.append(f"<p>{inline(' '.join(b))}</p>")
    return "\n".join(out)


def main():
    md = open(FONT, encoding="utf-8").read()
    css = open(os.path.join(EINES, "estil.css"), encoding="utf-8").read()
    js = open(os.path.join(EINES, "app.js"), encoding="utf-8").read()

    # Separa per capçaleres de nivell 1 i 2.
    trossos = re.split(r"^(#{1,2} .+)$", md, flags=re.M)
    preambul, seccions = trossos[0], []
    for i in range(1, len(trossos), 2):
        seccions.append((trossos[i], trossos[i + 1]))

    toc, cos, barres, sessio_actual, n_part = [], [], {}, None, 0
    intro_cards = []
    for cap, text in seccions:
        nivell = cap.count("#", 0, 2)
        titol = cap.lstrip("#").strip()
        if nivell == 1 and titol.startswith("SESSIÓ"):
            n_part += 1
            ses = titol.split("·")[0].strip()
            part = "·".join(titol.split("·")[1:]).strip()
            nom, t, _ = temps(part)
            pid = f"part{n_part}"
            if ses != sessio_actual:
                sessio_actual = ses
                cos.append(f'<h2 class="sess" id="{ses.lower().replace(" ", "").replace("ó", "o")}">{html.escape(majus(ses))}</h2>')
            cos.append(f'<h2 class="part" id="{pid}">{inline(majus(nom))}</h2>')
            cos.append(f'<p class="partmeta">{html.escape(t)}</p>')
            toc.append(f"<h2>{html.escape(majus(ses))} · {inline(majus(nom))}</h2>")
            m = re.match(r"(\d+):(\d\d)\s*–\s*(\d+):(\d\d)", t)
            if m:
                durada = (int(m.group(3)) * 60 + int(m.group(4))) - (int(m.group(1)) * 60 + int(m.group(2)))
                barres.setdefault(ses, []).append((pid, nom, durada, t))
        elif nivell == 2 and titol.startswith("Diapositiva"):
            m = re.match(r"Diapositiva ([\d.]+) · (.+)", titol)
            num, resta = m.group(1), m.group(2)
            sid = "s" + num.replace(".", "-")
            nom, _, inici = temps(resta)
            cos.append(diapositiva(sid, num, resta, text))
            toc.append(f'<a href="#{sid}"><span class="m">{inici or "–"}</span>{num} · {inline(nom)}</a>')
        elif nivell == 2 and sessio_actual is None:
            cid = "c" + str(len(intro_cards))
            intro_cards.append(f'<section class="card" id="{cid}"><h3>{inline(titol)}</h3>{contingut_generic(text)}</section>')
            toc.insert(len(intro_cards) - 1, f'<a href="#{cid}"><span class="m">–</span>{inline(titol)}</a>')
        elif nivell == 2:
            cid = "annex" + str(len(cos))
            cos.append(f'<h2 class="part" id="{cid}">{inline(titol)}</h2><div class="card">{contingut_generic(text)}</div>')
            toc.append(f'<a href="#{cid}"><span class="m">–</span>{inline(titol)}</a>')

    # Mapa de temps per sessió.
    mapa = ['<section class="card" id="temps"><h3>Mapa de temps</h3>']
    ci = 0
    for ses, parts in barres.items():
        mapa.append(f'<p class="partmeta" style="margin:10px 0 0"><b>{html.escape(majus(ses))}</b></p><div class="barwrap"><div class="bar" role="img" aria-label="Distribució del temps de la {html.escape(ses.lower())}">')
        escala = []
        for pid, nom, dur, t in parts:
            cls = "brk" if "PAUSA" in nom.upper() else COLORS[ci % len(COLORS)]
            ci += 1
            curt = nom.split("·")[0].strip()
            mapa.append(f'<a class="{cls}" style="flex:{dur}" href="#{pid}">{html.escape(majus(curt))} · {dur}</a>')
            escala.append(t.split("–")[0].strip())
        escala.append(parts[-1][3].split("–")[1].strip())
        mapa.append('</div><div class="scale">' + "".join(f"<span>{e}</span>" for e in escala) + "</div></div>")
    mapa.append("</section>")

    intro = [l for l in preambul.strip().split("\n") if l.strip()]
    lead = inline(intro[2]) if len(intro) > 2 else ""
    toc_html = '<h2>Abans de començar</h2>\n' + "\n".join(toc[: len(intro_cards)]) + '\n<a href="#temps"><span class="m">–</span>Mapa de temps</a>\n' + "\n".join(toc[len(intro_cards):])

    pagina = f"""<!doctype html>
<html lang="ca-valencia">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Guió qualificador avançat</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@500;700&family=Nunito+Sans:ital,wght@0,400;0,600;0,700;1,400&display=swap">
<style>
{css}</style>
</head>
<body>
<div class="layout">
<nav class="toc" id="toc" aria-label="Índex del guió">
{toc_html}
</nav>
<main>
<header class="hero">
  <h1>Guió del formador</h1>
  <p class="lead">Taller en línia de 12 hores: el qualificador avançat d’Aules al CEEDCV, amb exemples de Batxillerat, FP i ESPA. Dues sessions síncrones de 2 hores. Cada diapositiva té el text que has de dir, el que es veu a pantalla, els passos que has de fer i els avisos.</p>
  <div class="tools">
    <button type="button" id="onlysay" aria-pressed="false">Mostra només el text parlat</button>
    <button type="button" id="noextra" aria-pressed="false">Amaga els exemples</button>
    <button type="button" class="navbtn" id="navbtn" aria-expanded="false" aria-controls="toc">Índex</button>
  </div>
  <p class="partmeta">Convenció: el requadre amb barra verda és <b>el que has de dir</b>; el blanc, <b>el que es veu a pantalla</b>; el gris, <b>el que has de fer</b>; el taronja, <b>el que has de vigilar</b>. Els paràgrafs amb la marca <i>Exemple · si hi ha temps</i> són opcionals. {lead}</p>
</header>
{"".join(intro_cards)}
{"".join(mapa)}
{chr(10).join(cos)}
<footer class="end">Generat amb <code>eines/md2html.py</code> a partir de <code>text-formador.md</code>. No l’editeu a mà: editeu el Markdown i torneu a generar-lo. Les marques que fas a les llistes es guarden només en este navegador.</footer>
</main>
</div>
<script>
{js}</script>
</body>
</html>
"""
    open(EIXIDA, "w", encoding="utf-8").write(pagina)
    print(f"{EIXIDA}: {len(pagina)} bytes, {cos.__len__()} elements")


if __name__ == "__main__":
    main()
