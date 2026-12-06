#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recortes legibles de una foto de foja, para transcribir.

  python herramientas/actas/recortes.py 090608            -> 3 franjas horizontales con realce (tercios con solape)
  python herramientas/actas/recortes.py 090608 --n 4      -> 4 franjas
  python herramientas/actas/recortes.py 090608 --zona 0.40 0.55 0.2 0.9   -> ampliación de una zona (y0 y1 x0 x1, fracciones)
  python herramientas/actas/recortes.py 090608 --marcas   -> la foja entera con las líneas INICIO (verde) / FIN (roja)
                                                             de los tramos que actas/datos.json le asigna
Escribe en /tmp/actas-recortes/ y muestra las rutas. No toca el repositorio.
"""
import sys, os, json, argparse
from PIL import Image, ImageOps, ImageEnhance, ImageDraw
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ap = argparse.ArgumentParser(); ap.add_argument('foto'); ap.add_argument('--n', type=int, default=3)
ap.add_argument('--zona', nargs=4, type=float); ap.add_argument('--marcas', action='store_true'); ap.add_argument('--ancho', type=int, default=1900)
a = ap.parse_args()
os.makedirs('/tmp/actas-recortes', exist_ok=True)
im = Image.open(os.path.join(RAIZ, 'actas', 'fotos', a.foto + '.jpg')).convert('RGB'); W, H = im.size
def realce(c, ancho):
    c = ImageEnhance.Contrast(ImageOps.autocontrast(c.convert('L'), cutoff=1)).enhance(1.3)
    if c.width != ancho: c = c.resize((ancho, round(c.height * ancho / c.width)), Image.LANCZOS)
    return c
if a.marcas:
    d = ImageDraw.Draw(im)
    for act in json.load(open(os.path.join(RAIZ, 'actas', 'datos.json'), encoding='utf-8')):
        for t in act['tramos']:
            if t['foto'] != a.foto: continue
            if t['y0'] > 0: d.line([0, t['y0'] * H, W, t['y0'] * H], fill=(0, 200, 0), width=8); d.text((10, t['y0'] * H + 6), 'INICIO ' + act['id'], fill=(0, 160, 0))
            if t['y1'] < 1: d.line([0, t['y1'] * H, W, t['y1'] * H], fill=(255, 0, 0), width=8); d.text((10, t['y1'] * H - 16), 'FIN ' + act['id'], fill=(220, 0, 0))
    im.thumbnail((1100, 1500)); o = f'/tmp/actas-recortes/{a.foto}_marcas.jpg'; im.save(o, quality=85); print(o)
elif a.zona:
    y0, y1, x0, x1 = a.zona
    o = f'/tmp/actas-recortes/{a.foto}_zona.jpg'; realce(im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H))), a.ancho).save(o, quality=90); print(o)
else:
    for i in range(a.n):
        y0, y1 = max(0, i / a.n - 0.03), min(1, (i + 1) / a.n + 0.03)
        o = f'/tmp/actas-recortes/{a.foto}_{i + 1}.jpg'; realce(im.crop((0, int(y0 * H), W, int(y1 * H))), a.ancho).save(o, quality=88)
        print(o, f'(de y={y0:.3f} a y={y1:.3f} de la foja)')
