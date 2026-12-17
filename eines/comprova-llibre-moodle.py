#!/usr/bin/env python3
"""Comprova el ZIP del llibre amb les regles de l'importador de Moodle (mod/book/tool/importhtml).

Reprodueix: títol amb <title>, cos amb <body>, subcapítols amb «_sub.htm», ordre natural i relligat
d'enllaços i imatges. Ús: python3 eines/comprova-llibre-moodle.py [ruta.zip]
"""
import os, re, sys, zipfile
ZIP = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "moodle", "llibre-qualificador-avancat-ceedcv.zip")
z = zipfile.ZipFile(ZIP)
noms = z.namelist()
top = sorted(n for n in noms if "/" not in n and n.lower().endswith((".html", ".htm")))
errs, ok = [], 0

def fix_path(p):  # toolbook_importhtml_fix_path
    p = p.replace("\\", "/"); p = "/" + p.lstrip("./")
    for _ in range(p.count("..")): p = re.sub(r"[^/]+/\.\./", "", p, count=1)
    return p

chapters = {"/" + n: n for n in top}
subs = 0
print(f"{len(top)} fitxers HTML de primer nivell; ordre natural = ordre alfabètic (prefix numèric de 3 xifres)\n")
for n in top:
    c = z.read(n).decode("utf-8")  # ha de ser UTF-8 vàlid
    t = re.search(r"<title>([^<]+)</title>", c, re.I)
    b = re.search(r"<body[^>]*>(.+)</body>", c, re.I | re.S)
    if not t: errs.append(f"{n}: sense <title>")
    if not b or not b.group(1).strip(): errs.append(f"{n}: cos buit")
    body = b.group(1) if b else ""
    sub = bool(re.search(r"_sub(\/|\.htm)", "/" + n, re.I)); subs += sub
    for tag in ("<script", "<form", "<textarea", "<input", "<button", "<style", "<link", "@@GRAELLA@@", "{{"):
        if tag in c: errs.append(f"{n}: conté {tag}")
    if re.search("[\U00010000-\U0010ffff]", c): errs.append(f"{n}: emoji de pla suplementari")
    for attr, val in re.findall(r'(src|href)\s*=\s*"([^"]+)"', body, re.I):
        if ":" in val or "@" in val or val.startswith("#"): continue
        path = fix_path("/" + os.path.dirname(n) + "/" + val) if os.path.dirname(n) else fix_path("/" + val)
        if attr.lower() == "href":
            if path not in chapters: errs.append(f"{n}: href «{val}» no apunta a cap capítol")
        else:
            if path.lstrip("/") not in noms: errs.append(f"{n}: src «{val}» no és al ZIP")
    ok += 1
    print(f"{'   └─' if sub else '■'} {t.group(1) if t else '?'}  [{len(body)//1024} KB]")
print(f"\n{ok} capítols ({ok - subs} capítols + {subs} subcapítols)")
if errs:
    print("\nPROBLEMES:"); print("\n".join(" - " + e for e in errs)); sys.exit(1)
print("Cap problema detectat.")
