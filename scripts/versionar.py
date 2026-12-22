#!/usr/bin/env python3
"""Põe nos HTML a versão (hash do conteúdo) de cada CSS e JS de assets/.

Assim o navegador nunca combina uma página nova com CSS ou JS antigo do cache.

  python3 scripts/versionar.py          atualiza os HTML
  python3 scripts/versionar.py --check  só confere; sai com erro se faltar atualizar
"""
import hashlib
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
REF = re.compile(r'((?:href|src)=")((?:\.\./)*assets/[^"?]+\.(?:css|js))(?:\?[^"]*)?(")')
check = "--check" in sys.argv[1:]
pendentes = []

for html in sorted(RAIZ.rglob("*.html")):
    def troca(m):
        dados = (html.parent / m[2]).resolve().read_bytes()
        return f"{m[1]}{m[2]}?v={hashlib.sha256(dados).hexdigest()[:10]}{m[3]}"

    antes = html.read_bytes().decode("utf-8")
    depois = REF.sub(troca, antes)
    if depois != antes:
        pendentes.append(str(html.relative_to(RAIZ)))
        if not check:
            html.write_bytes(depois.encode("utf-8"))

if check and pendentes:
    sys.exit("Versão desatualizada em: " + ", ".join(pendentes)
             + "\nRode: python3 scripts/versionar.py")
print("Atualizados: " + ", ".join(pendentes) if pendentes else "Versões em dia.")
