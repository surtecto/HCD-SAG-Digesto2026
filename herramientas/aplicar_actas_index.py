#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Conecta la sección «Actas históricas» con index.html. Idempotente.

Hace dos inserciones mínimas en index.html:
  1. <script src="digesto-actas.js"> después del módulo de Edición y antes del módulo principal,
     para que la capa de actas se aplique antes de armar índice y buscador.
  2. Un enlace «Actas históricas 1870-1895 →» en la barra de pestañas.
El contenido de las actas vive en digesto-actas.js y actas-historicas.html, que arma
herramientas/actas/armar.py: para publicar actas nuevas NO hace falta tocar index.html.

Uso:  python herramientas/aplicar_actas_index.py   (desde la raíz del repositorio)
"""
import sys, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
s = open('index.html', encoding='utf-8').read()
n = 0
TAG = '<script src="digesto-actas.js"></script>\n'
if 'digesto-actas.js' not in s:
    ancla = "<script>\n(function(){\nconst P = JSON.parse(document.getElementById('payload').textContent);"
    if s.count(ancla) != 1: sys.exit('No se encontró el módulo principal de index.html (o está repetido).')
    s = s.replace(ancla, TAG + ancla); n += 1
LINK = '<a class="tab-enlace" href="actas-historicas.html" title="Actas de la Municipalidad, 1870-1895: transcripción paleográfica con la foto de cada foja">Actas históricas 1870-1895 <span aria-hidden="true">→</span></a>\n  '
if 'href="actas-historicas.html"' not in s:
    ancla = '<a class="tab-enlace" href="autoridades.html"'
    if s.count(ancla) != 1: sys.exit('No se encontró el enlace a autoridades.html en la barra de pestañas.')
    s = s.replace(ancla, LINK + ancla); n += 1
if n:
    open('index.html', 'w', encoding='utf-8').write(s)
print(f'index.html: {n} inserción(es).' if n else 'index.html ya estaba conectado.')
