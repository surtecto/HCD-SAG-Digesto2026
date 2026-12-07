#!/usr/bin/env python3
"""Pone el mismo retorno al Digesto en las cuatro páginas que cuelgan de él.

Antes cada una volvía a su manera: una con un enlace al tope, otra con un
párrafo de navegación, otra con el enlace escondido en el índice de secciones
y otra sólo al pie. Ahora las cuatro abren con la misma barra: volver al
Digesto y, al lado, las páginas hermanas, con el ícono de cada una.
Idempotente: si la barra ya está, la reemplaza."""
import os, re

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ICO = {
 'digesto': '<path d="M3.5 8.5h17V20h-17z"/><path d="M5.5 8.5V5h13v3.5"/><path d="M3.5 12.5h17"/><path d="M10 16.2h4"/>',
 'actas': '<path d="M6 3.5h8.2L18 7.3V20.5H6Z"/><path d="M14.2 3.5v3.8H18"/><path d="M8.6 11.2c.9-.7 1.8-.7 2.7 0s1.8.7 2.7 0"/><path d="M8.6 14.2c.9-.7 1.8-.7 2.7 0s1.8.7 2.7 0"/><path d="M8.6 17.2h4"/>',
 'facto': '<path d="M6.5 3.5h11"/><path d="M8.2 3.5v6.1M15.8 3.5v6.1"/><path d="m8.2 9.6 7.6 1.7"/><path d="m8.2 13.6 7.6-1.7"/><path d="M8.2 13.6v6.9M15.8 11.9v8.6"/><path d="M5.5 20.5h13"/>',
 'autoridades': '<circle cx="12" cy="15.8" r="4.4"/><path d="M8.6 12.6 6.2 3.6M15.4 12.6 17.8 3.6"/><path d="M10.1 15.8h3.8"/>',
 'decretos': '<path d="M5.5 3.5h8.2L17.5 7.3v4.6"/><path d="M13.7 3.5v3.8h3.8"/><path d="M5.5 3.5v17h5.2"/><path d="M8.6 9.4h5.6M8.6 12.4h3.4"/><circle cx="16.2" cy="16.8" r="3.7"/><path d="m16.2 14.6.8 1.6 1.7.2-1.3 1.2.3 1.7-1.5-.8-1.5.8.3-1.7-1.3-1.2 1.7-.2Z"/>',
 'volver': '<path d="M20 12H4"/><path d="m10 6-6 6 6 6"/>',
}
svg = lambda k: ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
                 'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + ICO[k] + '</svg>')

PAGINAS = {
 'actas-historicas.html':  ('actas',       'Actas históricas 1870-1895'),
 'periodos-de-facto.html': ('facto',       'Períodos de facto 1930-1983'),
 'autoridades.html':       ('autoridades', 'Historia de nuestras autoridades'),
 'decretos.html':          ('decretos',    'Decretos del Ejecutivo'),
}

CSS = open(os.path.join(R, 'herramientas', 'visual', 'portada.css'), encoding='utf-8').read()
CSS = CSS[CSS.index('/* ---------- retorno al Digesto'):]


def barra(actual):
    """La barra de retorno de una página: el Digesto primero, después las hermanas."""
    h = ['<nav class="volver-barra" aria-label="Volver y páginas relacionadas">',
         '<a class="volver-dg" href="index.html">' + svg('volver') +
         '<span>Volver al <b>Digesto Gilense</b></span></a>']
    for arch, (ic, nom) in PAGINAS.items():
        if arch == actual:
            continue
        h.append('<a class="volver-dg sec" href="' + arch + '">' + svg(ic) +
                 '<span>' + nom + '</span></a>')
    h.append('</nav>')
    return '\n'.join(h)


CSS_SEC = """
.volver-dg.sec{font-weight:500;color:var(--ink-2,#585F6B);background:transparent}
.volver-dg.sec b{font-weight:600}
.volver-dg.sec:hover{color:var(--ink,#191C22)}
.volver-dg.sec svg{opacity:.75}
.volver-dg.sec:hover svg{transform:none}
@media(max-width:700px){.volver-barra{gap:7px}.volver-dg{font-size:12.5px;padding:7px 11px 7px 9px}
  .volver-dg.sec span{display:none}.volver-dg.sec{padding:7px 9px}}
"""


ANCLA = {
 'actas-historicas.html':  '<header class="top">',
 'periodos-de-facto.html': '<header class="top">',
 'autoridades.html':       '<header class="tapa">',
 'decretos.html':          '<body><header class="top"><div class="wrap">',
}
INI, FIN = '<!--volver-ini-->', '<!--volver-fin-->'


def aplicar(arch):
    f = os.path.join(R, arch)
    s = open(f, encoding='utf-8').read()
    n0 = len(s)

    # estilos propios, al final del head
    bloque = '<style id="volver-dg">\n' + CSS + CSS_SEC + '\n</style>'
    s = re.sub(r'<style id="volver-dg">.*?</style>\n?', '', s, flags=re.S)
    s = s.replace('</head>', bloque + '\n</head>', 1)

    # fuera la barra anterior, si la hubiera
    s = re.sub(re.escape(INI) + '.*?' + re.escape(FIN) + r'\n?', '', s, flags=re.S)

    # fuera los retornos sueltos que la barra reemplaza
    s = s.replace('<a class="volver" href="index.html">\u2190 Digesto Gilense</a>', '')
    if arch == 'periodos-de-facto.html':
        s = re.sub(r'<p class="nav">.*?</p>\s*', '', s, flags=re.S, count=1)

    # la barra, al tope de la página
    b = INI + '\n' + barra(arch) + '\n' + FIN + '\n'
    if arch == 'autoridades.html':
        b = (INI + '\n<div class="wrap" style="max-width:1180px;margin:0 auto;padding:0 22px">'
             + barra(arch) + '</div>\n' + FIN + '\n')
    a = ANCLA[arch]
    assert a in s, arch + ': no se encontró el ancla'
    if arch == 'autoridades.html':
        s = s.replace(a, b + a, 1)          # antes de la tapa
    else:
        s = s.replace(a, a + b, 1)          # dentro del encabezado

    open(f, 'w', encoding='utf-8').write(s)
    print('%-26s retorno unificado (%+d bytes)' % (arch, len(s) - n0))


for arch in PAGINAS:
    aplicar(arch)
