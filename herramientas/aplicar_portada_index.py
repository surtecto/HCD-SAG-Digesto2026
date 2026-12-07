#!/usr/bin/env python3
"""Aplica a index.html la capa de portada y accesos (dic. 2026):
cabecera compacta con línea viva, barra de secciones homogénea con ícono
propio en cada acceso, y el portal de nueve tarjetas al abrir el Digesto.
Reemplaza la versión anterior de la capa si ya estaba. Idempotente."""
import os, re

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(R, 'herramientas', 'visual')
F = os.path.join(R, 'index.html')
rd = lambda n: open(os.path.join(V, n), encoding='utf-8').read()

s = open(F, encoding='utf-8').read()
n0 = len(s)

# --- 1. rótulos cortos en la barra; el nombre completo queda en title= ---
#     (el ícono y la marca de «otra página» los pone portada.js)
LARGOS = [
    ('Actas históricas 1870-1895 <span aria-hidden="true">→</span>', 'Actas históricas 1870-1895'),
    ('Períodos de facto 1930-1983 →', 'Períodos de facto 1930-1983'),
    ('Historia de nuestras autoridades <span aria-hidden="true">→</span>', 'Historia de nuestras autoridades'),
    ('Decretos del Ejecutivo <span aria-hidden="true">→</span>', 'Decretos del Ejecutivo'),
]
for viejo, _ in LARGOS:
    pass  # los rótulos se reescriben en el navegador: el HTML queda como está

# --- 2. estilos, después de la capa visual para que manden ---
css = '<style id="capa-portada">\n' + rd('portada.css') + '\n</style>'
s = re.sub(r'<style id="capa-portada">.*?</style>\n?', '', s, flags=re.S)
s = s.replace('</head>', css + '\n</head>', 1)

# --- 3. comportamiento, al final del body (después de capa-visual-js) ---
js = '<script id="capa-portada-js">\n' + rd('portada.js') + '\n</script>'
s = re.sub(r'<script id="capa-portada-js">.*?</script>\n?', '', s, flags=re.S)
i = s.rindex('</body>')
s = s[:i] + js + '\n' + s[i:]

open(F, 'w', encoding='utf-8').write(s)
print('index.html: capa de portada aplicada (%+d bytes)' % (len(s) - n0))
