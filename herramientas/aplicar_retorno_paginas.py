#!/usr/bin/env python3
"""Cabecera común de las cuatro páginas que cuelgan del Digesto.

Actas históricas, períodos de facto, autoridades y decretos abrían cada una a
su manera: otro título, otra letra, otro lugar para volver, y sólo una con
imagen. Este script les pone a las cuatro la misma cabecera —el papel
manuscrito del Digesto de fondo, la misma barra de accesos, el título en la
misma letra con su acento en itálica, la bajada, las cifras y una lámina— y,
en las dos páginas de lectura, numera y titula las secciones.

La bajada y las cifras no se escriben acá: se toman de lo que cada página ya
trae (las arman sus propios scripts), así que no quedan viejas.

Idempotente: se puede correr sobre la página original o sobre una ya tratada.
(Conserva el nombre de cuando sólo unificaba el retorno, porque la acción
portada.yml lo llama así.)"""
import os, re

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = open(os.path.join(R, 'herramientas', 'visual', 'paginas.css'), encoding='utf-8').read()

ICO = {
 'volver': '<path d="M20 12H4"/><path d="m10 6-6 6 6 6"/>',
 'actas': '<path d="M6 3.5h8.2L18 7.3V20.5H6Z"/><path d="M14.2 3.5v3.8H18"/><path d="M8.6 11.2c.9-.7 1.8-.7 2.7 0s1.8.7 2.7 0"/><path d="M8.6 14.2c.9-.7 1.8-.7 2.7 0s1.8.7 2.7 0"/><path d="M8.6 17.2h4"/>',
 'facto': '<path d="M6.5 3.5h11"/><path d="M8.2 3.5v6.1M15.8 3.5v6.1"/><path d="m8.2 9.6 7.6 1.7"/><path d="m8.2 13.6 7.6-1.7"/><path d="M8.2 13.6v6.9M15.8 11.9v8.6"/><path d="M5.5 20.5h13"/>',
 'autoridades': '<circle cx="12" cy="15.8" r="4.4"/><path d="M8.6 12.6 6.2 3.6M15.4 12.6 17.8 3.6"/><path d="M10.1 15.8h3.8"/>',
 'decretos': '<path d="M5.5 3.5h8.2L17.5 7.3v4.6"/><path d="M13.7 3.5v3.8h3.8"/><path d="M5.5 3.5v17h5.2"/><path d="M8.6 9.4h5.6M8.6 12.4h3.4"/><circle cx="16.2" cy="16.8" r="3.7"/><path d="m16.2 14.6.8 1.6 1.7.2-1.3 1.2.3 1.7-1.5-.8-1.5.8.3-1.7-1.3-1.2 1.7-.2Z"/>',
}
svg = lambda k: ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
                 'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + ICO[k] + '</svg>')

# archivo: (ícono, nombre largo, nombre corto)
NAV = [
 ('actas-historicas.html',  'actas',       'Actas históricas',       'Actas'),
 ('periodos-de-facto.html', 'facto',       'Períodos de facto',      'De facto'),
 ('autoridades.html',       'autoridades', 'Autoridades',            'Autoridades'),
 ('decretos.html',          'decretos',    'Decretos del Ejecutivo', 'Decretos'),
]

PAG = {
 'actas-historicas.html': dict(
    ancho='1500px', lectura=True,
    kick=['Archivo histórico', 'Municipalidad de San Andrés de Giles', '1870-1895'],
    h1='Actas <em>históricas</em>',
    img='<img src="actas/portadas/libro1870.jpg" alt="Tapa del Libro de Sesiones con su rótulo manuscrito" width="1200" height="1016">',
    pie='Rótulo de la tapa del Libro de Sesiones, 1870-1881.'),
 'periodos-de-facto.html': dict(
    ancho='1320px', lectura=True,
    kick=['Archivo histórico', 'San Andrés de Giles', '1930-1983'],
    h1='Gobernar <em>sin Concejo</em>',
    img='<img src="actas/portadas/libro-posterior.jpg" alt="Foja de un libro de actas encabezada «Sesión Ordinaria»" width="1200" height="734">',
    pie='Sesión ordinaria del Concejo Deliberante, 21 de febrero de 1895. Entre 1930 y 1983, seis veces no hubo sesiones que asentar.'),
 'autoridades.html': dict(
    ancho='1180px', pad='clamp(16px,4vw,44px)', lectura=False,
    kick=['Archivo histórico', 'Municipalidad de San Andrés de Giles', '1870-2026'],
    h1='Nuestras <em>autoridades</em>',
    img=None, pie='La plaza, el Monumento a la Libertad y el templo. Sin fecha.'),
 'decretos.html': dict(
    ancho='1180px', pad='16px', lectura=False,
    kick=['Digesto de decretos', 'Departamento Ejecutivo', '2017-2026'],
    h1='Decretos <em>del Ejecutivo</em>',
    img='<img src="cabecera-sello.jpg" alt="Firma y sello ovalado de la Municipalidad de San Andrés de Giles en un libro de actas" width="800" height="635">',
    pie='Firma y sello de la Municipalidad al pie de un acta del siglo XIX.'),
}

INI, FIN = '<!--cab-ini-->', '<!--cab-fin-->'
FUENTES = ('<link id="cab-fuentes" rel="stylesheet" href="https://fonts.googleapis.com/css2?'
           'family=Piazzolla:ital,opsz,wght@0,8..30,400..800;1,8..30,400..700&'
           'family=Chivo:wght@400..800&family=Chivo+Mono:wght@400;500&display=swap">')

# En autoridades la cuenta la escribe el script de la página como una sola línea
# («96 asientos · 69 personas · 156 años»); esto la reparte en cifras como las demás.
CUENTA_JS = ('<script>(function(){var p=document.getElementById("cuenta-tapa");if(!p)return;'
             'var u=document.createElement("ul");u.className="cb-cifras";p.hidden=true;p.after(u);'
             'function f(){u.innerHTML=p.textContent.split("·").map(function(x){x=x.trim();'
             'var m=x.match(/^([\\d.]+)\\s*(.*)$/);return m?"<li><b>"+m[1]+"</b>"+m[2]+"</li>":"";}).join("");}'
             'f();new MutationObserver(f).observe(p,{childList:true,characterData:true,subtree:true});})();</script>')


def parte(s, k):
    """Lo guardado en una cabecera ya aplicada: <!--cb:k-->…<!--/cb:k-->."""
    m = re.search(r'<!--cb:%s-->(.*?)<!--/cb:%s-->' % (k, k), s, flags=re.S)
    return m.group(1) if m else None


def cabecera(arch, dek, cif, img):
    c = PAG[arch]
    nav = ['<nav class="cb-nav" aria-label="Volver al Digesto y otras páginas del archivo">',
           '<a class="cb-a volver" href="index.html">' + svg('volver') + '<span>Volver al <b>Digesto Gilense</b></span></a>']
    for a, ic, largo, corto in NAV:
        cur = ' aria-current="page"' if a == arch else ''
        href = '' if a == arch else ' href="%s"' % a
        nav.append('<a class="cb-a"%s%s>%s<span class="cb-lg">%s</span><span class="cb-ct">%s</span></a>'
                   % (href, cur, svg(ic), largo, corto))
    nav.append('</nav>')
    kick = '<i></i>'.join('<span>%s</span>' % k for k in c['kick'])
    if arch == 'autoridades.html':
        cifras = '<p id="cuenta-tapa" class="cb-cuenta"><!--cb:cif-->%s<!--/cb:cif--></p>%s' % (cif or '', CUENTA_JS)
    elif cif:
        cifras = '<ul class="cb-cifras"><!--cb:cif-->%s<!--/cb:cif--></ul>' % cif
    else:
        cifras = ''
    return '\n'.join([
        INI,
        '<header class="cb" style="--cb-w:%s;--cb-pad:%s">' % (c['ancho'], c.get('pad', '22px')),
        '<div class="cb-in">',
        '\n'.join(nav),
        '<div class="cb-cuerpo">',
        '<div class="cb-tx">',
        '<p class="cb-kick">%s</p>' % kick,
        '<h1 class="cb-t">%s</h1>' % c['h1'],
        '<p class="cb-dek"><!--cb:dek-->%s<!--/cb:dek--></p>' % dek,
        cifras,
        '</div>',
        '<figure class="cb-lam"><div class="cb-marco"><!--cb:img-->%s<!--/cb:img--></div>'
        '<figcaption>%s</figcaption></figure>' % (img, c['pie']),
        '</div>',
        '</div>',
        '</header>',
        FIN, ''])


def aplicar(arch):
    f = os.path.join(R, arch)
    s = open(f, encoding='utf-8').read()
    n0 = len(s)
    c = PAG[arch]

    # lo que dejó la versión anterior (sólo unificaba el retorno)
    s = re.sub(r'<style id="volver-dg">.*?</style>\n?', '', s, flags=re.S)
    s = re.sub(r'<!--volver-ini-->.*?<!--volver-fin-->\n?', '', s, flags=re.S)

    # estilos y letras, al final del head
    s = re.sub(r'<style id="cab-pag">.*?</style>\n?', '', s, flags=re.S)
    s = re.sub(r'<link id="cab-fuentes"[^>]*>\n?', '', s)
    s = s.replace('</head>', FUENTES + '\n<style id="cab-pag">\n' + CSS + '\n</style>\n</head>', 1)

    # bajada, cifras e imagen: de la cabecera ya aplicada o del encabezado original
    dek, cif, img = parte(s, 'dek'), parte(s, 'cif'), parte(s, 'img')
    s = re.sub(re.escape(INI) + '.*?' + re.escape(FIN) + r'\n?', '', s, flags=re.S)

    if arch in ('actas-historicas.html', 'periodos-de-facto.html'):
        m = re.search(r'<header class="top">.*?</header>\s*', s, flags=re.S)
        if m:
            h = m.group(0)
            dek = re.search(r'<p class="sub">(.*?)</p>', h, flags=re.S).group(1).strip()
            cif = re.search(r'<ul class="cifras">(.*?)</ul>', h, flags=re.S).group(1).strip()
            s = s[:m.start()] + s[m.end():]
        img = c['img']
        s = re.sub(r'<body(?: class="lec")?>', '<body class="lec">', s, count=1)
        ancla = '<body class="lec">'
        assert dek and cif and ancla in s, arch
        s = s.replace(ancla, ancla + cabecera(arch, dek, cif, img), 1)

    elif arch == 'autoridades.html':
        m = re.search(r'<header class="tapa">.*?</header>\s*', s, flags=re.S)
        if m:
            h = m.group(0)
            dek = re.search(r'<p class="bajada">(.*?)</p>', h, flags=re.S).group(1).strip()
            cif = re.search(r'id="cuenta-tapa">(.*?)</p>', h, flags=re.S).group(1).strip()
            img = re.search(r'<img [^>]*>', h).group(0)
            s = s[:m.start()] + s[m.end():]
        ancla = '<nav class="indice"'
        assert dek and img and ancla in s, arch
        s = s.replace(ancla, cabecera(arch, dek, cif, img) + ancla, 1)

    elif arch == 'decretos.html':
        m = re.search(r'<div class="eyebrow">.*?</div>\s*<h1>.*?</h1>\s*<p class="lede">(.*?)</p>\s*', s, flags=re.S)
        if m:
            dek = m.group(1).strip()
            s = s[:m.start()] + s[m.end():]
        s = re.sub(r'<div class="enl"><a href="index\.html">.*?</div>\s*', '', s, count=1, flags=re.S)
        img = c['img']
        ancla = '<body>'
        assert dek and ancla in s, arch
        s = s.replace(ancla, ancla + cabecera(arch, dek, None, img), 1)

    open(f, 'w', encoding='utf-8').write(s)
    print('%-26s cabecera común (%+d bytes)' % (arch, len(s) - n0))


for arch in PAG:
    aplicar(arch)
