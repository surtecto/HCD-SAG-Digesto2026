#!/usr/bin/env python3
"""Agrega a index.html el enlace a la sección «Períodos de facto 1930-1983». Idempotente."""
import pathlib, sys
IDX = pathlib.Path(__file__).resolve().parent.parent / 'index.html'
s = IDX.read_text(encoding='utf-8')
TAG = '<script src="digesto-facto.js"></script>'
if TAG not in s:
    k = s.rfind('</body>'); s = s[:k] + TAG + '\n' + s[k:]; IDX.write_text(s, encoding='utf-8'); print('etiquetas de normas de facto conectadas')
if 'periodos-de-facto.html"' in s:
    print('index.html ya enlaza la sección'); sys.exit(0)
ancla = '<a class="tab-enlace" href="actas-historicas.html"'
i = s.find(ancla)
if i < 0: sys.exit('No se encontró el enlace de Actas históricas en index.html')
j = s.find('</a>', i) + 4
nuevo = '<a class="tab-enlace" href="periodos-de-facto.html" title="Los seis períodos sin Concejo Deliberante: autoridades, régimen legal y normas">Períodos de facto 1930-1983 →</a>'
IDX.write_text(s[:j] + nuevo + s[j:], encoding='utf-8'); print('enlace agregado')
