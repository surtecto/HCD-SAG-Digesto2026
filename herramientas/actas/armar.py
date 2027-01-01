#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Arma la sección «Actas históricas» del Digesto Gilense.

Lee   actas/datos.json     (actas transcriptas)
      actas/manifest.json  (inventario de fotos y su estado)
      actas/viejas.json    (las 72 piezas ACTA-nnn de la versión anterior)
Escribe actas-historicas.html  (página de la sección, con fotos, marcas y avance)
        digesto-actas.js       (capa que el index.html carga: reemplaza las piezas viejas,
                                 suma las nuevas al buscador y etiqueta las pendientes)

Uso:  python herramientas/actas/armar.py        (desde la raíz del repositorio)
No modifica index.html. Es idempotente.
"""
import json, re, html, sys, os, datetime

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(RAIZ)
DATOS = json.load(open('actas/datos.json', encoding='utf-8'))
MAN = json.load(open('actas/manifest.json', encoding='utf-8'))
VIEJAS = json.load(open('actas/viejas.json', encoding='utf-8'))
FOTO = {f['id']: f for f in MAN['fotos']}
LIBROS = sorted(MAN['libros'], key=lambda l: l['orden'])
HOY = datetime.date.today()
MESES = ['', 'enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
HOY_TXT = f"{HOY.day} de {MESES[HOY.month]} de {HOY.year}"

# ---------- controles ----------
errores = []
ids = set()
for a in DATOS:
    if a['id'] in ids: errores.append(f"id repetido: {a['id']}")
    ids.add(a['id'])
    for t in a['tramos']:
        if t['foto'] not in FOTO: errores.append(f"{a['id']}: foto inexistente {t['foto']}")
        elif FOTO[t['foto']]['estado'] not in ('transcripta', 'parcial'): errores.append(f"{a['id']}: la foto {t['foto']} no figura como transcripta en el manifest")
        if not (0 <= t['y0'] < t['y1'] <= 1): errores.append(f"{a['id']}: marcas y0/y1 inválidas en {t['foto']}")
    if re.search(r'Rosa\b|revisionis|este marco|Interpretación editorial', a.get('critica', '')):
        errores.append(f"{a['id']}: la lectura crítica nombra autores o el marco (no debe)")
tks = {v['tk'] for v in VIEJAS}
for a in DATOS:
    if a.get('reemplaza') and a['reemplaza'] not in tks: errores.append(f"{a['id']}: reemplaza una pieza inexistente {a['reemplaza']}")
if errores:
    print('ERRORES:\n  ' + '\n  '.join(errores)); sys.exit(1)

DATOS.sort(key=lambda a: (next(l['orden'] for l in LIBROS if l['id'] == a['libro']), a['id']))

# ---------- formato ----------
def fmt(line):
    s = html.escape(line)
    s = re.sub(r'⟦(.*?)\|(.*?)⟧', r'<span class="dud">\1</span><span class="alt"> (\2)</span>', s)
    s = re.sub(r'\[\[(.*?)\]\]', r'<span class="ned">[\1]</span>', s)
    s = re.sub(r'\[(rúbrica|sello[^\]]*|tachado[^\]]*|interlineado[^\]]*)\]', r'<span class="mat">[\1]</span>', s)
    return s

def plano(line):
    s = re.sub(r'⟦(.*?)\|(.*?)⟧', r'\1 (\2)', line)
    return re.sub(r'\[\[(.*?)\]\]', r'[\1]', s)

def ndud(a):
    return sum(sum(l.count('⟦') for l in t['lineas']) + sum(m.count('⟦') for m in t['margen']) for t in a['tramos'])

def fojas_txt(a):
    fs = [t['foja'] for t in a['tramos'] if t.get('foja') is not None]
    if not fs: return 'sin foliar'
    return f"foja {fs[0]}" if len(set(fs)) == 1 else f"fojas {fs[0]} a {fs[-1]}"

LIB = {l['id']: l for l in LIBROS}

def acta_html(a, n, total):
    tabs, panes, trs = [], [], []
    for i, t in enumerate(a['tramos']):
        f = FOTO[t['foto']]; y0, y1 = t['y0'], t['y1']
        rot = f"Foja {t['foja']}" if t.get('foja') is not None else f"Foto {i + 1}"
        tabs.append(f'<button class="tab{" on" if i == 0 else ""}" data-i="{i}">{rot}</button>')
        marks = ''
        if y0 > 0:
            marks += f'<div class="shade" style="top:0;height:{y0*100:.2f}%"></div><div class="mk ini" style="top:{y0*100:.2f}%"><span>INICIO DEL ACTA</span></div>'
        else:
            marks += '<div class="cont top">viene de la foja anterior</div>'
        if y1 < 1:
            marks += f'<div class="shade" style="top:{y1*100:.2f}%;bottom:0"></div><div class="mk fin" style="top:{y1*100:.2f}%"><span>FIN DEL ACTA</span></div>'
        else:
            ult = (i == len(a['tramos']) - 1)
            marks += '<div class="cont bot">' + ('sigue en una foja sin fotografía' if (ult and not a.get('completa', True)) else 'sigue en la foja siguiente') + '</div>'
        panes.append(f'<div class="pane{" on" if i == 0 else ""}" data-i="{i}"><div class="ph"><img loading="lazy" width="{f["ancho"]}" height="{f["alto"]}" src="actas/fotos/{f["id"]}.jpg" alt="Fotografía de la {rot.lower()}, {html.escape(LIB[a["libro"]]["titulo"])}">{marks}</div>'
                     f'<p class="cred">{rot} · foto original <code>{html.escape(f["original"])}</code> · <a href="actas/fotos/{f["id"]}.jpg" target="_blank" rel="noopener">abrir la foto sola</a></p></div>')
        mg = ''
        if t['margen']:
            mg = '<div class="margen"><span class="lab">Al margen</span>' + '<br>'.join(fmt(m) for m in t['margen']) + '</div>'
        lis = ''.join(f'<li>{fmt(l) if l.strip() else "&nbsp;"}</li>' for l in t['lineas'])
        trs.append(f'<section class="tramo"><h4><button class="irfoja" data-i="{i}">{rot}</button>'
                   f'<span>{"desde el inicio del acta" if y0 > 0 else "continuación"}{" hasta el fin del acta" if y1 < 1 else ""}</span></h4>{mg}<ol class="lin">{lis}</ol></section>')
    d = ndud(a)
    return f'''
<article class="acta" id="a-{a['id']}" data-libro="{a['libro']}" data-anio="{a['anio']}" data-clase="{html.escape(a['clase'].split(' (')[0])}" data-dud="{d}" data-inc="{0 if a.get('completa', True) else 1}" data-fojas="{fojas_txt(a)}">
  <header class="ah">
    <p class="num">Acta {n} de {total} publicadas</p>
    <h3 class="at">{html.escape(a['titulo'])}</h3>
    <p class="meta">{html.escape(a['clase'])} · {html.escape(LIB[a['libro']]['titulo'])}, {fojas_txt(a)} · {d} lectura{"s" if d != 1 else ""} dudosa{"s" if d != 1 else ""} señalada{"s" if d != 1 else ""}</p>
    <p class="asist">{html.escape(a['asistentes'])}</p>
  </header>
  <div class="cols">
    <div class="facs">
      <div class="bar"><div class="tabs">{''.join(tabs)}</div>
        <div class="tools"><button class="zo" title="Reducir">−</button><button class="zi" title="Ampliar">+</button>
        <button class="tg on" data-k="marcas">Marcas</button><button class="tg" data-k="realce">Realce</button></div></div>
      <div class="view">{''.join(panes)}</div>
    </div>
    <div class="texto">
      <h4 class="st">Transcripción paleográfica</h4>
      {''.join(trs)}
      <details class="reg"><summary>Regesto (resumen de edición, no es texto del acta)</summary><p>{html.escape(a['regesto'])}</p></details>
      <section class="crit"><h4 class="st">Lectura crítica</h4>{a['critica']}</section>
    </div>
  </div>
</article>'''

# ---------- avance ----------
fojas = [f for f in MAN['fotos'] if f['tipo'] == 'foja']
hechas = [f for f in fojas if f['estado'] == 'transcripta']
reemp = {a['reemplaza']: a for a in DATOS if a.get('reemplaza')}
extra = {}                                   # piezas viejas absorbidas por un acta nueva (campo "absorbe")
for a in DATOS:
    for k in a.get('absorbe', []): extra[k] = a
pend_viejas = [v for v in VIEJAS if v['tk'] not in reemp and v['tk'] not in extra]
nuevas = [a for a in DATOS if not a.get('reemplaza')]
pct = round(100 * len(hechas) / max(1, len(fojas)))

def barra(h, t):
    p = 100 * h / max(1, t)
    return f'<div class="bar-av" role="img" aria-label="{h} de {t}"><i style="width:{p:.1f}%"></i></div>'

filas_lib = ''
CLS = {'Transcripto': 'completo', 'En curso': 'en-curso', 'Pendiente': 'pendiente'}
for l in LIBROS:
    fl = [f for f in fojas if f['libro'] == l['id']]
    hl = [f for f in fl if f['estado'] == 'transcripta']
    na = sum(1 for a in DATOS if a['libro'] == l['id'])
    est = 'Transcripto' if fl and len(hl) == len(fl) else ('En curso' if hl else 'Pendiente')
    filas_lib += (f'<tr><th scope="row"><a href="#l-{l["id"]}">{html.escape(l["titulo"])}</a><small>{html.escape(l["detalle"])}</small></th>'
                  f'<td class="n">{len(hl)} / {len(fl)}</td><td>{barra(len(hl), len(fl))}</td><td class="n">{na}</td><td><span class="est {CLS[est]}">{est}</span></td></tr>')

filas_v = ''
for v in VIEJAS:
    a = reemp.get(v['tk']) or extra.get(v['tk'])
    if a:
        filas_v += f'<tr><td class="mono">{v["tk"]}</td><td>{html.escape(v["titulo"])}</td><td><span class="est completo">Reemplazada</span></td><td><a href="#a-{a["id"]}">{html.escape(a["titulo"])}</a></td></tr>'
    else:
        filas_v += f'<tr><td class="mono">{v["tk"]}</td><td>{html.escape(v["titulo"])}</td><td><span class="est pendiente">Sin cotejar</span></td><td>—</td></tr>'

secciones = ''
total = len(DATOS); n = 0
for l in LIBROS:
    al = [a for a in DATOS if a['libro'] == l['id']]
    fl = [f for f in fojas if f['libro'] == l['id']]
    hl = [f for f in fl if f['estado'] == 'transcripta']
    cuerpo = ''
    idx = ''
    for a in al:
        n += 1
        cuerpo += acta_html(a, n, total)
        idx += f'<li><a href="#a-{a["id"]}"><b>{html.escape(a["titulo"])}</b><span>{fojas_txt(a)}</span></a></li>'
    if not al:
        idx = ''
        cuerpo = f'<p class="vac">Todavía sin transcribir: {len(fl)} fojas fotografiadas en espera.</p>'
    fig = ''
    if l.get('portada'):
        fig = f'<figure class="lf"><img loading="lazy" src="{l["portada"]}" alt="{html.escape(l["titulo"])}: {html.escape(l.get("pie", ""))}"><figcaption>{html.escape(l.get("pie", ""))}</figcaption></figure>'
    tem = ''
    if l.get('temas'):
        if l.get('temas_fuente') == 'cotejada':
            av = 'Según las actas ya transcriptas frente a la fotografía.'
        elif l.get('temas_fuente') == 'mixta':
            av = 'En parte según las actas ya transcriptas y en parte según la transcripción anterior, todavía sin cotejar: puede cambiar.'
        else:
            av = 'Según la transcripción anterior, todavía sin cotejar con las fotos: nombres, fechas y cifras pueden cambiar.'
        tem = f'<div class="lt"><h3>Lo más importante que trata</h3><ul>{"".join("<li>" + html.escape(t) + "</li>" for t in l["temas"])}</ul><p class="lfu {l.get("temas_fuente", "anterior")}">{av}</p></div>'
    secciones += f'''<section class="libro" id="l-{l['id']}"><header class="lh"><h2>{html.escape(l['titulo'])}</h2>
<p>{html.escape(l['detalle'])} <b>{len(hl)} de {len(fl)} fojas transcriptas · {len(al)} actas publicadas.</b></p>
<div class="lg">{fig}{tem}</div></header>
{('<ol class="idx">' + idx + '</ol>') if idx else ''}{cuerpo}</section>'''

CSS = open('herramientas/actas/pagina.css', encoding='utf-8').read()
JS = open('herramientas/actas/pagina.js', encoding='utf-8').read()

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import institucion
CAL_HTML, INST_HTML = institucion.secciones(DATOS)

doc = f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Actas históricas 1870-1895 · Digesto Gilense</title>
<meta name="description" content="Actas de la Municipalidad de San Andrés de Giles, 1870-1895: transcripción paleográfica con la fotografía de cada foja.">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Besley:wght@400;600&family=Chivo:wght@400;500;600&family=Chivo+Mono&family=Piazzolla:ital,opsz,wght@0,8..30,400;0,8..30,500;0,8..30,600;1,8..30,400&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div class="wrap">
<header class="top">
  <a class="volver" href="index.html">← Digesto Gilense</a>
  <h1>Actas históricas de la Municipalidad de San Andrés de Giles, 1870-1895</h1>
  <p class="sub">Los libros de sesiones más antiguos que se conservan, transcriptos letra por letra y puestos al lado de la fotografía de cada foja.</p>
  <ul class="cifras"><li><b>{len(DATOS)}</b>actas publicadas</li><li><b>{len(hechas)} de {len(fojas)}</b>fojas transcriptas ({pct} %)</li><li><b>{len(reemp) + len(extra)} de {len(VIEJAS)}</b>piezas anteriores reemplazadas</li><li><b>{sum(ndud(a) for a in DATOS)}</b>lecturas dudosas señaladas</li></ul>
</header>

<section class="sec bq" id="buscar"><h2>Buscar en las actas</h2>
<p class="act">Busca en el texto transcripto, las anotaciones al margen, los asistentes, los resúmenes y las lecturas críticas de las {len(DATOS)} actas publicadas. No distingue mayúsculas ni acentos y tolera la ortografía de época: «aprobada» también encuentra «aprovada», y «juez», «jues». Varias palabras deben estar todas en el acta (los artículos y preposiciones se ignoran); entre comillas se busca la frase exacta.</p>
<form class="bq-f" id="bq-f" role="search" onsubmit="return false">
  <div class="bq-in"><label for="bq-q">Palabras, nombres o frase</label>
    <input type="search" id="bq-q" autocomplete="off" placeholder="Ej.: ferrocarril · Juez de Paz · patentes · Tapia"><button type="button" id="bq-x">Limpiar</button></div>
  <div class="bq-s" id="bq-s" aria-label="Búsquedas sugeridas"></div>
  <div class="bq-fl">
    <label>Libro<select id="bq-libro"><option value="">Todos</option>{"".join(f'<option value="{l["id"]}">{html.escape(l["titulo"])}</option>' for l in LIBROS)}</select></label>
    <label>Año<select id="bq-anio"><option value="">Todos</option></select></label>
    <label>Tipo de acta<select id="bq-clase"><option value="">Todos</option></select></label>
    <label>Buscar en<select id="bq-donde"><option value="todo">Todo</option><option value="texto">Sólo la transcripción</option><option value="margen">Márgenes y asistentes</option><option value="edicion">Resumen y lectura crítica</option></select></label>
    <label>Orden<select id="bq-orden"><option value="asc">Más antiguas primero</option><option value="desc">Más recientes primero</option><option value="rel">Más coincidencias primero</option></select></label>
  </div>
  <div class="bq-ck">
    <label><input type="checkbox" id="bq-dud"> Sólo con lecturas dudosas</label>
    <label><input type="checkbox" id="bq-comp"> Sólo actas completas</label>
    <label><input type="checkbox" id="bq-vj"> Incluir las piezas anteriores sin cotejar (por título)</label>
  </div>
</form>
<p class="bq-n" id="bq-n" aria-live="polite"></p>
<ol class="bq-r" id="bq-r"></ol>
<script id="bq-vjd" type="application/json">{json.dumps([dict(tk=v["tk"], t=v["titulo"], y=v["anio"]) for v in pend_viejas], ensure_ascii=False)}</script>
<script id="bq-lib" type="application/json">{json.dumps({l["id"]: l["titulo"] for l in LIBROS}, ensure_ascii=False)}</script>
</section>

{CAL_HTML}

<section class="sec" id="intro"><h2>Qué es esta sección</h2>
<div class="dos"><div>
<p>Desde 1856 los pueblos de la campaña de Buenos Aires tuvieron una Municipalidad: cuatro vecinos electos y dos suplentes, presididos por el Juez de Paz. Se reunían, discutían y un secretario dejaba asentado lo resuelto en un libro. Esos libros son la memoria más antigua del gobierno del pueblo: quién pedía un cerco, cuánto se recaudaba por guías y patentes, cuándo se nombró un maestro, cómo se decidió traer el ferrocarril.</p>
<p>De San Andrés de Giles se conservan los libros que empiezan en agosto de 1870. Fueron fotografiados foja por foja el 16 de octubre de 2012. Esta sección publica lo que dicen.</p>
</div><div>
<p><b>Cómo leer cada acta.</b> A la izquierda está la fotografía de la foja, que se puede ampliar; una línea verde marca dónde empieza el acta y una roja dónde termina. A la derecha, el texto transcripto renglón por renglón, con la misma ortografía del original. Debajo hay un resumen y una lectura crítica, que son comentario de edición y no parte del documento.</p>
<p><b>Para quien investiga.</b> El texto puede citarse por libro, foja y renglón. Las palabras de lectura insegura están resaltadas y llevan entre paréntesis la alternativa o la causa de la duda. Las mismas actas aparecen en el buscador del Digesto, sin la foto y con un enlace a esta ficha.</p>
</div></div>
</section>

<section class="sec" id="avance"><h2>Avance de la transcripción</h2>
<p class="act">Actualizado el {HOY_TXT}. El trabajo avanza por tandas; esta tabla se rehace sola cada vez que se publica una.</p>
<div class="avg">{barra(len(hechas), len(fojas))}<p><b>{len(hechas)}</b> de <b>{len(fojas)}</b> fojas transcriptas y publicadas · faltan <b>{len(fojas) - len(hechas)}</b></p></div>
<div class="tw"><table class="av"><thead><tr><th scope="col">Libro</th><th scope="col">Fojas</th><th scope="col">Avance</th><th scope="col">Actas</th><th scope="col">Estado</th></tr></thead><tbody>{filas_lib}</tbody></table></div>
<h3>Piezas de la versión anterior</h3>
<p>El Digesto traía 72 piezas de estos años tomadas de una transcripción que no respetaba el original: tenía errores de lectura, cortes y ortografía alterada. A medida que cada una se rehace frente a la fotografía, la nueva reemplaza a la vieja en el buscador. Las que todavía no fueron cotejadas siguen visibles con la etiqueta «Transcripción anterior · sin cotejar» y no conviene citarlas.</p>
<p><b>{len(reemp) + len(extra)}</b> reemplazadas · <b>{len(pend_viejas)}</b> sin cotejar · <b>{len(nuevas)}</b> actas que la versión anterior no tenía.</p>
<details class="vj"><summary>Ver el estado de las 72 piezas</summary>
<div class="tw"><table class="av vjt"><thead><tr><th scope="col">Pieza</th><th scope="col">Título anterior</th><th scope="col">Estado</th><th scope="col">Acta que la reemplaza</th></tr></thead><tbody>{filas_v}</tbody></table></div></details>
</section>

<section class="sec" id="criterios"><h2>Criterios de transcripción</h2>
<div class="dos"><div>
<p>La transcripción es paleográfica: reproduce lo escrito, no lo que hoy se escribiría. Se respetan la ortografía («aprovada», «hera», «procsimo», «lebantó»), las mayúsculas, la puntuación, las repeticiones y la división en renglones del manuscrito. Las abreviaturas no se desarrollan («Sr.», «Dn.», «Mª.», «m/c»); las letras voladas se bajan al renglón.</p>
<p>La tilde se consigna sólo donde se distingue en la foto. Es el elemento de lectura menos seguro: puede faltar o sobrar respecto del original y conviene verificarla sobre la imagen ampliada antes de citarla.</p>
<p>Cada renglón del manuscrito ocupa un renglón numerado. La numeración recomienza en cada foja.</p>
<p>La transcripción se hace por lectura directa de las fotografías con asistencia de un modelo de lenguaje (Claude) y todavía no fue cotejada por una segunda persona frente al libro. Como control, en cada rendición de fondos se verifica que las partidas sumen el total escrito.</p>
</div><dl class="conv">
<dt><span class="dud">palabra</span><span class="alt"> (¿otra?)</span></dt><dd>Lectura dudosa. Entre paréntesis, la lectura alternativa o la causa de la duda.</dd>
<dt><span class="dud">[…]</span></dt><dd>Letras o palabra que no se leen.</dd>
<dt><span class="mat">[rúbrica]</span></dt><dd>Rúbrica, firma dibujada o sello.</dd>
<dt><span class="mat">[tachado: …]</span></dt><dd>Texto tachado en el original.</dd>
<dt><span class="ned">[nota]</span></dt><dd>Nota de edición; no es texto del acta.</dd>
<dt>Al margen</dt><dd>Lista de asistentes o apostilla escrita en el margen.</dd>
<dt>Marcas y Realce</dt><dd>Las líneas de inicio y fin se dibujan encima de la foto y pueden ocultarse. «Realce» sube el contraste. Ninguna de las dos altera la imagen, que es una copia reducida de la foto original.</dd>
</dl></div>
</section>

<section class="sec"><h2>El pueblo en esos años</h2>
<div class="dos"><div>
<p>En 1870 preside el país Sarmiento y gobierna Buenos Aires Emilio Castro. En marzo termina la guerra del Paraguay; en abril es asesinado Urquiza y se levanta López Jordán en Entre Ríos. En el verano de 1871 la fiebre amarilla golpea a Buenos Aires. En 1880 la ciudad de Buenos Aires se federaliza y la Provincia funda La Plata; en 1886 una nueva ley orgánica crea el cargo de Intendente.</p>
</div><div>
<p>Hasta entonces rige la ley de 1854: la corporación propone una terna y el gobierno elige de ella al Juez de Paz, que la preside. El acta del 30 de octubre de 1870 muestra ese mecanismo en funcionamiento. En esos años la palabra «intendente» nombra a un empleado que recauda, no a la autoridad del pueblo.</p>
</div></div>
</section>

{INST_HTML}

{secciones}

<section class="sec nota" id="nota"><h2>Nota</h2>
<p>Las lecturas críticas son comentario de edición y no forman parte de las actas. La transcripción es independiente de ellas y puede citarse por separado.</p>
<p><b>Bibliografía de referencia:</b> Saldías, Adolfo, <i>Historia de la Confederación Argentina. Rozas y su época</i>, Buenos Aires, Félix Lajouane, 1892. — Irazusta, Rodolfo y Julio, <i>La Argentina y el imperialismo británico</i>, Buenos Aires, Tor, 1934. — Scalabrini Ortiz, Raúl, <i>Historia de los ferrocarriles argentinos</i> y <i>Política británica en el Río de la Plata</i>, Buenos Aires, Reconquista, 1940. — Palacio, Ernesto, <i>Historia de la Argentina (1515-1938)</i>, Buenos Aires, ALPE, 1954. — Chávez, Fermín, <i>Civilización y barbarie en la historia de la cultura argentina</i>, Buenos Aires, Trafac, 1956. — Ramos, Jorge Abelardo, <i>Revolución y contrarrevolución en la Argentina</i>, Buenos Aires, Amerindia, 1957. — Rosa, José María, <i>Del municipio indiano a la provincia argentina (1580-1852)</i>, Madrid, Instituto de Estudios Políticos, 1958; <i>Rivadavia y el imperialismo financiero</i>, Buenos Aires, Peña Lillo, 1964; <i>Historia Argentina</i>, t. VII, «La oligarquía (1862-1878)», y t. VIII, «El régimen (1878-1895)», Buenos Aires, Oriente, 1973-1980. — Jauretche, Arturo, <i>Política nacional y revisionismo histórico</i>, Buenos Aires, Peña Lillo, 1959; <i>Manual de zonceras argentinas</i>, Buenos Aires, Peña Lillo, 1968. — Ortega Peña, Rodolfo, y Duhalde, Eduardo Luis, <i>Felipe Varela contra el Imperio Británico</i>, Buenos Aires, Sudestada, 1966. — Ley de Municipalidades del Estado de Buenos Aires, 1854, sección «para la Campaña».</p>
<p><b>Fuente.</b> Municipalidad de San Andrés de Giles, libros de sesiones y copiador de notas, 1870-1895. Fotografías del 16 de octubre de 2012.</p>
</section>
<footer>Actas históricas · Digesto Gilense · San Andrés de Giles · Actualizado el {HOY_TXT}</footer>
</div>
<script>{JS}</script></body></html>'''
open('actas-historicas.html', 'w', encoding='utf-8').write(doc)

# ---------- capa para index.html ----------
def texto_plano(a):
    o = [a['titulo'], f"{LIB[a['libro']]['titulo']}, {fojas_txt(a)}", '', 'ASISTENTES', a['asistentes'], '', 'TRANSCRIPCIÓN PALEOGRÁFICA']
    for t in a['tramos']:
        o.append('')
        o.append(f"[Foja {t['foja']}]" if t.get('foja') is not None else '[Foja sin número]')
        if t['margen']: o.append('Al margen: ' + ' / '.join(plano(m) for m in t['margen']))
        o += [plano(l) for l in t['lineas']]
    o += ['', 'REGESTO', a['regesto'], '', 'LECTURA CRÍTICA', re.sub(r'\s+', ' ', re.sub(r'</p>\s*<p[^>]*>', '\n\n', a['critica'])).replace('\n\n ', '\n\n')]
    o += ['', f"Ficha completa con la fotografía de cada foja: actas-historicas.html#a-{a['id']}"]
    return html.unescape(re.sub(r'<[^>]+>', '', '\n'.join(o)))

def critica_plana(a):
    ps = re.findall(r'<p[^>]*>(.*?)</p>', a['critica'], re.S)
    return html.unescape(re.sub(r'<[^>]+>', '', ' '.join(ps)))

capa = dict(v=1, act=HOY.isoformat(), url='actas-historicas.html',
            actas=[dict(id=a['id'], y=a['anio'], reemplaza=a.get('reemplaza'), titulo=a['titulo'], fecha=a['fecha'], clase=a['clase'],
                        autoridad=a.get('autoridad', ''), regesto=a['regesto'], critica=critica_plana(a), texto=texto_plano(a),
                        fuente=f"{LIB[a['libro']]['titulo']}, {fojas_txt(a)}") for a in DATOS],
            absorbidas={k: a['id'] for k, a in extra.items()},
            pendientes=[v['tk'] for v in pend_viejas],
            avance=dict(fojas=len(fojas), hechas=len(hechas), viejas=len(VIEJAS), reemplazadas=len(reemp) + len(extra)))
js = ('/* Digesto Gilense · capa de actas históricas. Archivo generado por herramientas/actas/armar.py: no editar a mano. */\n'
      'window.__DIGESTO_ACTAS=' + json.dumps(capa, ensure_ascii=False, separators=(',', ':')) + ';\n'
      + open('herramientas/actas/capa_index.js', encoding='utf-8').read())
open('digesto-actas.js', 'w', encoding='utf-8').write(js)
print(f"actas-historicas.html {len(doc)//1024} KB · digesto-actas.js {len(js)//1024} KB · {len(DATOS)} actas · "
      f"{len(hechas)}/{len(fojas)} fojas · viejas: {len(reemp)+len(extra)} reemplazadas, {len(pend_viejas)} pendientes")
