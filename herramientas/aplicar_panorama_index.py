#!/usr/bin/env python3
"""Conecta el panorama de Novedades (digesto-prensa.js + digesto-panorama.js) con index.html.
Idempotente: se puede correr todas las veces que haga falta."""
import pathlib, sys
RAIZ = pathlib.Path(__file__).resolve().parent.parent
IDX = RAIZ / 'index.html'
MARCA = '<script src="digesto-panorama.js"></script>'
BLOQUE = '<script src="digesto-prensa.js"></script>\n' + MARCA + '\n'
s = IDX.read_text(encoding='utf-8')
if MARCA in s:
    print('index.html ya tiene el panorama'); sys.exit(0)
i = s.rfind('</body>')
if i < 0:
    sys.exit('No se encontró </body> en index.html')
IDX.write_text(s[:i] + BLOQUE + s[i:], encoding='utf-8')
print('panorama conectado a index.html')
