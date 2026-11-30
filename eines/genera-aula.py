#!/usr/bin/env python3
"""Genera els materials HTML de l'alumnat (carpeta aula/) a partir de aula/src/*.md.

Ús (des de l'arrel del repositori):
    pip install markdown
    python3 eines/genera-aula.py

Cada font comença amb una capçalera:
    ---
    fitxer: sessio-1.html
    nav: Sessió 1
    kicker: Setmana 1 · Sessió síncrona
    titol: Repensar el qualificador
    lead: Frase d'entrada.
    descripcio: Text curt per a la graella de la portada.
    ---
Cada «## Títol» es converteix en una targeta. Requadres segons el primer caràcter
de la cita: «> 💡» idea clau, «> ⚠» atenció, «> ✋» activitat, «> 📊» dades, «> 💬» debat,
«> «…»» frase per recordar. Les solucions van dins de <details markdown="1">.
Les pàgines són autònomes (CSS i JS inclosos) per a poder pujar-les a Aules.
"""
import glob
import html
import os
import re
import shutil

import markdown

ARREL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ARREL, "aula", "src")
OUT = os.path.join(ARREL, "aula")
CSS = open(os.path.join(ARREL, "eines", "aula.css"), encoding="utf-8").read()
IMATGES = ["s1-01-qualificador-mal-dissenyat.png"]

JS = r"""
(function(){
  // Botó «Copia» a les fórmules
  document.querySelectorAll('pre').forEach(function(pre){
    var b=document.createElement('button');b.type='button';b.className='copy';b.textContent='Copia';
    b.addEventListener('click',function(){
      var t=pre.querySelector('code').innerText;
      var ok=function(){b.textContent='Copiat';setTimeout(function(){b.textContent='Copia'},1500)};
      if(navigator.clipboard){navigator.clipboard.writeText(t).then(ok,function(){})}
    });
    pre.appendChild(b);
  });
  // En imprimir, obri els plegables
  var oberts=[];
  window.addEventListener('beforeprint',function(){document.querySelectorAll('details:not([open])').forEach(function(d){d.open=true;oberts.push(d)})});
  window.addEventListener('afterprint',function(){oberts.forEach(function(d){d.open=false});oberts=[]});
  var pb=document.getElementById('print');if(pb)pb.addEventListener('click',function(){window.print()});
  // Formularis: esborrany en este navegador + descàrrega de les respostes
  document.querySelectorAll('form[data-save]').forEach(function(f){
    var key='qa-aula-'+f.getAttribute('data-save');
    var st={};try{st=JSON.parse(localStorage.getItem(key)||'{}')}catch(e){}
    var els=f.querySelectorAll('textarea,input');
    els.forEach(function(el){
      var k=el.name||el.id;
      if(el.type==='radio'||el.type==='checkbox'){if(st[k+'='+el.value])el.checked=true}
      else if(st[k]!=null){el.value=st[k]}
      el.addEventListener('input',save);el.addEventListener('change',save);
    });
    var msg=f.querySelector('.saved');
    function save(){
      var o={};
      els.forEach(function(el){var k=el.name||el.id;
        if(el.type==='radio'||el.type==='checkbox'){if(el.checked)o[k+'='+el.value]=true}else{o[k]=el.value}});
      try{localStorage.setItem(key,JSON.stringify(o));if(msg)msg.textContent='Esborrany guardat en este navegador.'}catch(e){if(msg)msg.textContent='No es pot guardar l’esborrany en este navegador: descarregueu les respostes abans d’eixir.'}
    }
    var dl=f.querySelector('[data-download]');
    if(dl)dl.addEventListener('click',function(){
      var out=[document.title,''];
      f.querySelectorAll('[data-q]').forEach(function(q){
        out.push('## '+q.getAttribute('data-q'));
        q.querySelectorAll('textarea').forEach(function(t){out.push(t.value||'(sense resposta)')});
        var ch=[];q.querySelectorAll('input:checked').forEach(function(i){ch.push(i.value)});
        if(ch.length)out.push(ch.join(', '));
        out.push('');
      });
      var a=document.createElement('a');
      a.href=URL.createObjectURL(new Blob([out.join('\n')],{type:'text/plain;charset=utf-8'}));
      a.download=f.getAttribute('data-save')+'.txt';document.body.appendChild(a);a.click();a.remove();
    });
    var clr=f.querySelector('[data-clear]');
    if(clr)clr.addEventListener('click',function(){
      if(!confirm('Voleu esborrar totes les respostes d’este formulari?'))return;
      try{localStorage.removeItem(key)}catch(e){}
      els.forEach(function(el){if(el.type==='radio'||el.type==='checkbox')el.checked=false;else el.value=''});
    });
  });
})();
"""

CLASSES = {"💡": "idea", "⚠": "atencio", "✋": "activitat", "📊": "dada", "💬": "debat", "«": "frase"}


def llig(path):
    t = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", t, re.S)
    meta = dict(re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M))
    return meta, m.group(2)


def converteix(md):
    h = markdown.markdown(md, extensions=["tables", "fenced_code", "md_in_html", "attr_list", "sane_lists"])
    h = re.sub(r"<table>", '<div class="tw"><table>', h)
    h = re.sub(r"</table>", "</table></div>", h)

    def cita(m):
        cos = m.group(1)
        text = re.sub(r"<[^>]+>", "", cos).strip()
        for k, c in CLASSES.items():
            if text.startswith(k):
                return f'<blockquote class="{c}">{cos}</blockquote>'
        return m.group(0)

    return re.sub(r"<blockquote>(.*?)</blockquote>", cita, h, flags=re.S)


def targetes(cos):
    parts = re.split(r"^## (.+)$", cos, flags=re.M)
    out = []
    if parts[0].strip():
        out.append(converteix(parts[0]))
    for i in range(1, len(parts), 2):
        titol = parts[i].strip()
        sid = re.sub(r"[^a-z0-9]+", "-", titol.lower().translate(str.maketrans("àèéíòóúïüç·", "aeeioouiuc-"))).strip("-")
        m = re.match(r"^(\d+(?:\.\d+)?)\s*·\s*(.+)$", titol)
        h2 = f'<span class="num">{m.group(1)}</span>{html.escape(m.group(2))}' if m else html.escape(titol)
        h2 = re.sub(r"`([^`]+)`", r"<code>\1</code>", h2)
        out.append(f'<section class="card" id="{sid}"><h2>{h2}</h2>\n{converteix(parts[i + 1])}\n</section>')
    return "\n".join(out)


def main():
    os.makedirs(os.path.join(OUT, "img"), exist_ok=True)
    for im in IMATGES:
        shutil.copy(os.path.join(ARREL, "captures", im), os.path.join(OUT, "img", im))
    fonts = sorted(glob.glob(os.path.join(SRC, "*.md")))
    pags = [llig(f) for f in fonts]
    graella = "\n".join(
        f'<a href="{m["fitxer"]}"><b>{html.escape(m["nav"])}</b><span>{html.escape(m.get("descripcio", ""))}</span></a>'
        for m, _ in pags if m["fitxer"] != "index.html")
    for i, (meta, cos) in enumerate(pags):
        cos = cos.replace("{{GRAELLA}}", f'<div class="grid">{graella}</div>')
        nav = "".join(
            f'<a href="{m["fitxer"]}"' + (' aria-current="page"' if m is meta else "") + f'>{html.escape(m["nav"])}</a>'
            for m, _ in pags)
        ant = pags[i - 1][0] if i > 0 else None
        seg = pags[i + 1][0] if i + 1 < len(pags) else None
        pager = '<nav class="pager" aria-label="Material anterior i següent">'
        if ant:
            pager += f'<a href="{ant["fitxer"]}"><small>← Anterior</small><b>{html.escape(ant["nav"])}</b></a>'
        if seg:
            pager += f'<a class="next" href="{seg["fitxer"]}"><small>Següent →</small><b>{html.escape(seg["nav"])}</b></a>'
        pager += "</nav>"
        titol_tab = meta.get("pestanya", meta["titol"])
        pagina = f"""<!doctype html>
<html lang="ca-valencia">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(titol_tab)}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@500;700&family=Nunito+Sans:ital,wght@0,400;0,600;0,700;1,400&display=swap">
<style>
{CSS}</style>
</head>
<body class="{html.escape(meta.get("classe", ""))}">
<header class="topbar">
  <a class="brand" href="index.html">Qualificador <b>avançat</b> · CEEDCV</a>
  <div class="tools"><button type="button" id="print">Imprimeix o desa en PDF</button></div>
</header>
<nav class="mats" aria-label="Materials del taller">{nav}</nav>
<main>
<header class="hero">
  <p class="kicker">{html.escape(meta.get("kicker", ""))}</p>
  <h1>{html.escape(meta["titol"])}</h1>
  <p class="lead">{html.escape(meta.get("lead", ""))}</p>
</header>
{targetes(cos)}
</main>
{pager}
<footer class="end">Taller «Qualificador avançat al CEEDCV» · Formació del professorat · Exemples de Batxillerat (Informàtica I), FP (AFI) i ESPA (àmbit cientificotecnològic).</footer>
<script>{JS}</script>
</body>
</html>
"""
        open(os.path.join(OUT, meta["fitxer"]), "w", encoding="utf-8").write(pagina)
        print(f"aula/{meta['fitxer']}")


if __name__ == "__main__":
    main()
