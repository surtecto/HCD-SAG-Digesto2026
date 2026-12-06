#!/usr/bin/env python3
"""Digesto Gilense — titulares de los diarios locales para el panorama de Novedades.

Lee los canales RSS de InfoCiudad y Noticias Gilenses, suma los titulares nuevos a
prensa/notas.json (sin repetir) y escribe digesto-prensa.js, que es lo que carga la web.
La Libertad sale cada quince días en PDF, con notas y avisos mezclados: no se lee de
manera automática (leer_libertad queda como ensayo, sin uso).

Sólo se guardan fecha, titular y enlace: nunca el cuerpo de las notas.
Uso:  python herramientas/actualizar_prensa.py [--sin-red]
"""
import datetime, html, io, json, pathlib, re, sys, urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

RAIZ = pathlib.Path(__file__).resolve().parent.parent
BASE = RAIZ / 'prensa' / 'notas.json'
SALIDA = RAIZ / 'digesto-prensa.js'
MEDIOS = {
    'ic': {'nombre': 'InfoCiudad', 'sitio': 'https://infociudad.com.ar/',
           'feeds': ['https://infociudad.com.ar/feed/', 'https://infociudad.com.ar/feed/?paged=2']},
    'ng': {'nombre': 'Noticias Gilenses', 'sitio': 'https://noticiasgilenses.com.ar/',
           'feeds': ['https://noticiasgilenses.com.ar/feed/', 'https://noticiasgilenses.com.ar/feed/?paged=2']},
    'll': {'nombre': 'La Libertad', 'sitio': 'http://www.la-libertad.com.ar/titular.html',
           'pdf': 'http://www.la-libertad.com.ar/lalibertad%20de%201%20a%2010.pdf',
           'portada': 'http://www.la-libertad.com.ar/titular.html'},
}
DIAS_GUARDADOS = 400
UA = {'User-Agent': 'Mozilla/5.0 (compatible; DigestoGilense/1.0; +https://surtecto.github.io/HCD-SAG-Digesto2026/)'}
MESES = {m: i + 1 for i, m in enumerate(
    'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split())}


def bajar(url, t=40):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=t) as r:
        return r.read()


def limpio(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s or ''))).strip()


def leer_feed(medio, url):
    notas = []
    raiz = ET.fromstring(bajar(url))
    for it in raiz.iter('item'):
        t = limpio(it.findtext('title'))
        u = (it.findtext('link') or '').strip()
        try:
            f = parsedate_to_datetime(it.findtext('pubDate')).astimezone(
                datetime.timezone(datetime.timedelta(hours=-3))).date().isoformat()
        except Exception:
            continue
        if t and u:
            notas.append({'m': medio, 'f': f, 't': t, 'u': u})
    return notas


def leer_libertad():
    """Edición vigente de La Libertad: fecha desde la portada y títulos en mayúsculas del PDF."""
    from pypdf import PdfReader
    cfg = MEDIOS['ll']
    port = bajar(cfg['portada']).decode('latin-1', 'replace')
    m = re.search(r'Corresponde al \w+\s+(\d{1,2})\s+de\s+(\w+)\s+de\s+(\d{4})', limpio(port))
    if not m or m.group(2).lower() not in MESES:
        return []
    f = datetime.date(int(m.group(3)), MESES[m.group(2).lower()], int(m.group(1))).isoformat()
    lector = PdfReader(io.BytesIO(bajar(cfg['pdf'], 120)))
    vistos, notas = set(), []
    for pag in lector.pages:
        for linea in (pag.extract_text() or '').splitlines():
            s = re.sub(r'\s+', ' ', linea).strip(' .-–—*')
            letras = [c for c in s if c.isalpha()]
            if not (24 <= len(s) <= 120 and len(s.split()) >= 4 and letras):
                continue
            if sum(c.isupper() for c in letras) / len(letras) < 0.85:
                continue
            if re.search(r'LA LIBERTAD|PERI[OÓ]DICO|P[AÁ]GINA|TEL[EÉ]FONO|WWW\.|@', s):
                continue
            k = s.lower()
            if k in vistos:
                continue
            vistos.add(k)
            notas.append({'m': 'll', 'f': f, 't': s.capitalize(), 'u': cfg['sitio'], 'aprox': 1})
    return notas[:60]


def resumen_decretos():
    """Último Boletín Oficial incorporado al Digesto de Decretos: cuántos decretos trae y de qué temas."""
    try:
        s = (RAIZ / 'decretos.html').read_text(encoding='utf-8')
        m = '<script id="data" type="application/json">'
        i = s.index(m) + len(m)
        D = json.loads(s[i:s.index('</script>', i)])
        num = max(r[7] for r in D['R'])            # último boletín que aportó decretos
        fecha = next((b[1] for b in D['bul'] if b[0] == num), '')
        filas = [r for r in D['R'] if r[7] == num]
        temas = {}
        for r in filas:
            temas[D['temas'][r[3]]] = temas.get(D['temas'][r[3]], 0) + 1
        fs = sorted(r[2] for r in filas if r[2])
        gen = [{'n': x['n'], 'y': x['y'], 'f': x.get('f', ''), 'cls': (x.get('cls') or [''])[0], 'res': (x.get('res') or '')[:230]}
               for x in D['N'] if x.get('b') == num][:12]
        return {'boletin': num, 'publicado': fecha, 'n': len(filas), 'desde': fs[0] if fs else None, 'hasta': fs[-1] if fs else None,
                'temas': sorted(temas.items(), key=lambda kv: -kv[1]), 'generales': gen, 'n_generales': sum(1 for x in D['N'] if x.get('b') == num),
                'consulta': (D.get('act') or {}).get('consulta')}
    except Exception as e:
        print(f'[prensa] decretos: sin resumen ({type(e).__name__}: {e})')
        return None


def main():
    datos = json.loads(BASE.read_text(encoding='utf-8')) if BASE.exists() else {'notas': []}
    notas = datos.get('notas', [])
    estado = datos.get('estado', {})
    ahora = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3)))
    if '--sin-red' not in sys.argv:
        clave = lambda n: n['u'] if n.get('u') and not n.get('aprox') else (n['m'], n['f'], n['t'].lower())
        vistos = {clave(n) for n in notas}
        titulos = {(n['m'], re.sub(r'\W+', '', n['t'].lower())) for n in notas}
        for medio, cfg in MEDIOS.items():
            nuevas, ok, err = [], False, ''
            try:
                if 'feeds' in cfg:
                    for i, url in enumerate(cfg['feeds']):
                        try:
                            nuevas += leer_feed(medio, url)
                            ok = True
                        except Exception as e:      # la segunda página puede no existir
                            if i == 0:
                                raise
                else:
                    # La Libertad sale en PDF con avisos y notas mezclados: la lectura automática
                    # no separa titulares de publicidad, así que por ahora no se incorpora.
                    continue
            except Exception as e:
                err = f'{type(e).__name__}: {e}'[:160]
                print(f'[prensa] {cfg["nombre"]}: sin lectura ({err})')
            sumadas = 0
            for n in nuevas:
                kt = (n['m'], re.sub(r'\W+', '', n['t'].lower()))
                if clave(n) in vistos or kt in titulos:
                    continue
                vistos.add(clave(n)); titulos.add(kt); notas.append(n); sumadas += 1
            estado[medio] = {'fecha': ahora.strftime('%Y-%m-%dT%H:%M'), 'ok': ok, 'sumadas': sumadas}
            if err:
                estado[medio]['error'] = err
            print(f'[prensa] {cfg["nombre"]}: {sumadas} titulares nuevos')
    corte = (ahora.date() - datetime.timedelta(days=DIAS_GUARDADOS)).isoformat()
    notas = [n for n in notas if not n.get('aprox')]
    estado.pop('ll', None)
    notas = sorted((n for n in notas if n['f'] >= corte), key=lambda n: (n['f'], n['m'], n['t']), reverse=True)
    BASE.parent.mkdir(exist_ok=True)
    BASE.write_text(json.dumps({'estado': estado, 'notas': notas}, ensure_ascii=False, indent=0), encoding='utf-8')
    medios = {}
    for k, cfg in MEDIOS.items():
        fs = [n['f'] for n in notas if n['m'] == k]
        medios[k] = {'nombre': cfg['nombre'], 'sitio': cfg['sitio'], 'n': len(fs),
                     'desde': min(fs) if fs else None, 'hasta': max(fs) if fs else None,
                     'consulta': estado.get(k)}
    carga = {'v': 1, 'generado': ahora.strftime('%Y-%m-%dT%H:%M'), 'medios': medios, 'decretos': resumen_decretos(), 'notas': notas}
    SALIDA.write_text(
        '/* Digesto Gilense — titulares de los diarios locales (fecha, titular y enlace).\n'
        '   Lo genera herramientas/actualizar_prensa.py (GitHub Actions). No editar a mano. */\n'
        'window.__DIGESTO_PRENSA=' + json.dumps(carga, ensure_ascii=False, separators=(',', ':')) + ';\n',
        encoding='utf-8')
    print(f'[prensa] {len(notas)} titulares en total -> {SALIDA.name}')


if __name__ == '__main__':
    main()
