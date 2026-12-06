#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Muestra el estado y las próximas fojas a transcribir.  Uso: python herramientas/actas/pendientes.py [cantidad]"""
import json, os, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
M = json.load(open(os.path.join(RAIZ, 'actas', 'manifest.json'), encoding='utf-8'))
D = json.load(open(os.path.join(RAIZ, 'actas', 'datos.json'), encoding='utf-8'))
n = int(sys.argv[1]) if len(sys.argv) > 1 else 16
orden = {l['id']: l['orden'] for l in M['libros']}
fojas = [f for f in M['fotos'] if f['tipo'] == 'foja']
hechas = [f for f in fojas if f['estado'] == 'transcripta']
print(f"Fojas transcriptas: {len(hechas)} de {len(fojas)}. Actas publicadas: {len(D)}.")
abiertas = [a['id'] for a in D if not a.get('completa', True)]
if abiertas: print('Actas marcadas incompletas:', ', '.join(abiertas))
pend = sorted([f for f in fojas if f['estado'] in ('pendiente', 'parcial')], key=lambda f: (orden[f['libro']], f['id'] == '090434', f['id']))
if not pend: print('NO QUEDAN FOJAS PENDIENTES. Trabajo terminado.'); sys.exit(0)
print(f"Quedan {len(pend)}. Próximas {min(n, len(pend))}:")
for f in pend[:n]:
    print(f"  {f['id']}  {f['libro']:16s} {f['estado']:10s} {'apaisada' if f['ancho'] > f['alto'] else ''} {f.get('nota', '')}")
