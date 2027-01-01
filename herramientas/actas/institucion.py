"""Actas históricas — calendario de sesiones, estadística de los años completos,
funcionamiento de la institución e integrantes. Lo usa armar.py.

El calendario y la estadística se calculan de actas/datos.json cada vez que se arma la página.
El texto sobre el funcionamiento y la tabla de integrantes se escriben acá, con sus fuentes.
"""
import collections, datetime, html, re

E = html.escape
MES = 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
MESC = 'ene feb mar abr may jun jul ago sep oct nov dic'.split()
DIA = 'lunes martes miércoles jueves viernes sábado domingo'.split()
L = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'

# años en que el libro de sesiones cubre de enero a diciembre sin fojas faltantes
COMPLETOS = [1882, 1883, 1884, 1885]
ALCANCE = {1870: 'El libro empieza el 16 de agosto', 1871: 'Fotografiado sólo hasta el 15 de marzo', 1881: 'El libro empieza el 8 de noviembre',
           1886: 'El libro termina el 4 de febrero', 1895: 'Ocho fojas sueltas de otro libro'}
NUM = {'una': 1, 'dos': 2, 'tres': 3, 'cuatro': 4, 'cinco': 5, 'seis': 6, 'siete': 7, 'ocho': 8, 'nueve': 9, 'diez': 10, 'once': 11, 'doce': 12}

SRC = {
 'ley35': 'https://normas.gba.gob.ar/documentos/xDNMwHyV.html',
 'canedo': 'https://www.redalyc.org/journal/3801/380169260004/',
 'sanfer': 'https://www.sanfernando.gob.ar/municipio/nacimiento-del-municipio-1',
 'ley1810': 'https://www.concejomdp.gov.ar/historia/lom_historicas/LEY%20ORGANICA%201810%20DE%201886.pdf',
 'leon': 'https://www.sanandresdegiles.gob.ar/sites/default/files/deliaetcheverry-.pdf',
 'felice': 'https://www.sanandresdegiles.gob.ar/sites/default/files/sintesis_historica_1930-1940_en_el_recuerdo_realidad_educativa_hoy_en_san_andres_de_giles_hector_f._felice.pdf',
 'canciani': 'https://agora.edu.es/descarga/articulo/5997230.pdf',
}


def _txt(a):
    return ' '.join(re.sub(r'⟦([^|⟧]*)\|[^⟧]*⟧', r'\1', l) for t in a['tramos'] for l in t['lineas']).replace('- ', '')


def _fecha(a):
    m = re.match(r'(\d{4})-(\d\d)-(\d\d)', a['id'])
    if not m or m.group(2) == '00' or m.group(3) == '00': return None
    try: return datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    except ValueError: return None


def _hora(t):
    m = re.search(r'siendo las? (\w+)(?: y (media|cuarto|treinta)(?: m\w*)?)? (p\. ?m|a\. ?m|de la tarde|de la mañana|de la noche)', t[:1400], re.I)
    if not m or m.group(1).lower() not in NUM: return None
    h = NUM[m.group(1).lower()]
    if re.match(r'p|de la tarde|de la noche', m.group(3), re.I) and h < 12: h += 12
    return h


def _presentes(a):
    """Apellidos anotados como asistentes, sin el presidente ni el secretario."""
    s = re.sub(r'\([^)]*\)', '', a.get('asistentes') or '')
    m = re.search(r'(?:Municipales|Concejales)[^:]*:\s*([^.]*)', s)
    if not m or 'no se anotaron' in m.group(1): return None
    xs = [re.sub(r'^(?:entrantes?|Suplente)s?:?\s*', '', x.strip(), flags=re.I) for x in re.split(r',|;| y ', m.group(1))]
    return [x.split()[-1] if not x.lower().startswith('del ') else x for x in xs if x and len(x) < 30]


def _calc(DATOS):
    ses, cor = [], []
    for a in DATOS:
        f = _fecha(a)
        if not f: continue
        if a['libro'] == 'copiador': cor.append((f, a)); continue
        k = 'x' if 'extra' in a['clase'].lower() else 'o'
        ses.append(dict(f=f, a=a, k=k, h=_hora(_txt(a)), pres=_presentes(a), nf=len(a['tramos'])))
    ses.sort(key=lambda s: s['f'])
    return ses, cor


def _calendario(ses, cor):
    por = collections.defaultdict(list)
    for s in ses: por[s['f']].append(s)
    ncor = collections.Counter(f for f, _ in cor)
    pcor = {}
    for f, a in cor: pcor.setdefault(f, a)
    anios = sorted({s['f'].year for s in ses})
    bloques = []
    for y in anios:
        filas = ''
        for m in range(1, 13):
            celdas = ''
            for d in range(1, 32):
                try: f = datetime.date(y, m, d)
                except ValueError: celdas += '<i class="n"></i>'; continue
                dom = ' dg' if f.weekday() == 6 else ''
                if f in por:
                    s = por[f][0]
                    tit = f'{DIA[f.weekday()].capitalize()} {d} de {MES[m-1]} de {y} · sesión {"extraordinaria" if s["k"]=="x" else "ordinaria"}' + (f' · {len(por[f])} actas' if len(por[f]) > 1 else '')
                    celdas += f'<a class="{s["k"]}{dom}" href="#a-{s["a"]["id"]}" title="{tit}" aria-label="{tit}">{d}</a>'
                elif f in ncor:
                    tit = f'{d} de {MES[m-1]} de {y} · {ncor[f]} nota{"s" if ncor[f]>1 else ""} del copiador'
                    celdas += f'<a class="c{dom}" href="#a-{pcor[f]["id"]}" title="{tit}" aria-label="{tit}"></a>'
                else:
                    celdas += f'<i class="{dom.strip()}"></i>'
            n = sum(1 for s in ses if s['f'].year == y and s['f'].month == m)
            filas += f'<div class="cm"><b>{MESC[m-1]}</b><div class="cd">{celdas}</div><em>{n or ""}</em></div>'
        ny = [s for s in ses if s['f'].year == y]
        no, nx = sum(1 for s in ny if s['k'] == 'o'), sum(1 for s in ny if s['k'] == 'x')
        est = ('<span class="ok">Año completo</span>' if y in COMPLETOS else f'<span class="pa">Año parcial · {ALCANCE.get(y, "")}</span>')
        bloques.append(f'<article class="ca" id="cal-{y}"><header><h3>{y}</h3><p>{len(ny)} sesiones · {no} ordinarias · {nx} extraordinarias</p>{est}</header>{filas}</article>')
    return '<div class="cal">' + ''.join(bloques) + '</div>'


def _barras(vals, etiquetas, clase=''):
    mx = max(vals) or 1
    return '<div class="bh %s">' % clase + ''.join(
        f'<div><span>{E(str(e))}</span><i style="width:{v/mx*100:.1f}%"></i><em>{v}</em></div>' for e, v in zip(etiquetas, vals)) + '</div>'


def _estadistica(ses):
    S = [s for s in ses if s['f'].year in COMPLETOS]
    filas = ''
    for y in COMPLETOS:
        ys = [s for s in S if s['f'].year == y]
        no, nx = sum(1 for s in ys if s['k'] == 'o'), sum(1 for s in ys if s['k'] == 'x')
        gaps = [(b['f'] - a['f']).days for a, b in zip(ys, ys[1:])]
        mg = max(range(len(gaps)), key=lambda i: gaps[i])
        sin = [MESC[m-1] for m in range(1, 13) if not any(s['f'].month == m for s in ys)]
        pr = [len(s['pres']) for s in ys if s['pres'] is not None]
        nfo = sum(s['nf'] for s in ys)
        filas += (f'<tr><th scope="row"><a href="#cal-{y}">{y}</a></th><td>{len(ys)}</td><td>{no}</td><td>{nx}</td>'
                  f'<td>{sum(gaps)/len(gaps):.0f} días</td><td>{gaps[mg]} días<small>{ys[mg]["f"].day} {MESC[ys[mg]["f"].month-1]} – {ys[mg+1]["f"].day} {MESC[ys[mg+1]["f"].month-1]}</small></td>'
                  f'<td>{", ".join(sin) if sin else "ninguno"}</td><td>{sum(pr)/len(pr):.1f}'.replace('.', ',') + '</td></tr>')
    tot, no, nx = len(S), sum(1 for s in S if s['k'] == 'o'), sum(1 for s in S if s['k'] == 'x')
    wd = collections.Counter(s['f'].weekday() for s in S)
    ms = collections.Counter(s['f'].month for s in S)
    hs = collections.Counter(s['h'] for s in S if s['h'])
    nh = sum(hs.values())
    horas = sorted(hs)
    dom = wd[6]
    # asistencia por persona
    pa = collections.Counter(); ps = collections.Counter()
    for s in S:
        if s['pres'] is None: continue
        for p in set(s['pres']): pa[p] += 1
    asis = pa.most_common(8)
    tarde = sum(v for h, v in hs.items() if h >= 12)
    resumen = (f'En los cuatro años completos la Municipalidad se reunió <b>{tot} veces</b>: {no} sesiones ordinarias y {nx} extraordinarias. '
               f'El ritmo no fue parejo: {sum(1 for s in S if s["f"].year==1882)} sesiones en 1882 y entre {min(sum(1 for s in S if s["f"].year==y) for y in COMPLETOS[1:])} y '
               f'{max(sum(1 for s in S if s["f"].year==y) for y in COMPLETOS[1:])} en los tres años siguientes. '
               f'{dom} de las {tot} cayeron en domingo, más que en cualquier otro día. '
               + (f'De las {nh} actas que anotan la hora de apertura, {tarde} empiezan después del mediodía.' if nh else ''))
    return f'''<p>{resumen}</p>
<div class="tw"><table class="av es"><thead><tr><th scope="col">Año</th><th scope="col">Sesiones</th><th scope="col">Ordinarias</th><th scope="col">Extraordinarias</th><th scope="col">Cada cuánto</th><th scope="col">Mayor intervalo</th><th scope="col">Meses sin sesión</th><th scope="col">Municipales presentes</th></tr></thead><tbody>{filas}</tbody></table></div>
<div class="eg">
<figure><figcaption>Sesiones por mes, 1882-1885</figcaption>{_barras([ms[m] for m in range(1,13)], MESC)}</figure>
<figure><figcaption>Día de la semana</figcaption>{_barras([wd[i] for i in range(7)], DIA)}</figure>
<figure><figcaption>Hora de apertura ({nh} actas la anotan)</figcaption>{_barras([hs[h] for h in horas], [f"{h} h" for h in horas])}</figure>
<figure><figcaption>Sesiones con cada municipal presente</figcaption>{_barras([v for _, v in asis], [p for p, _ in asis])}</figure>
</div>
<p class="act">«Cada cuánto» es el promedio de días entre una sesión y la siguiente dentro del año. «Municipales presentes» promedia los anotados al margen, sin contar al presidente ni al secretario. La asistencia se cuenta por apellido, tal como figura en el margen de cada acta. Sólo se miden 1882 a 1885 porque son los únicos años que el libro cubre de enero a diciembre.</p>'''


INSTITUCION = f'''
<div class="dos"><div>
<h3>1870-1871: la Municipalidad de la ley de 1854</h3>
<p>La {L(SRC['ley35'], 'ley 35, de octubre de 1854')}, puso el gobierno de cada partido de campaña en una Municipalidad formada por el Juez de Paz y cuatro vecinos propietarios, con dos suplentes. Los municipales debían ser vecinos, mayores de veinticinco años y tener un capital de diez mil pesos o una profesión que rindiera lo equivalente. Los elegían los vecinos, y cada año se renovaban dos titulares y un suplente.</p>
<p>El Juez de Paz era el presidente. Lo nombraba el gobierno provincial de una terna que le proponía la propia Municipalidad, convocaba las sesiones y era el único conducto con las demás autoridades. Cada uno de los cuatro municipales tenía un ramo fijado por la ley: un procurador, que además defendía a pobres y menores y reemplazaba al Juez; uno de policía, a cargo de corrales, calles, pesas y medidas; uno de escuelas, beneficencia y culto; y un tesorero. La ley le pedía a la corporación ocuparse de los intereses del partido «sin intereses políticos».</p>
<p>Las actas de Giles muestran ese régimen en marcha. El 2 de octubre de 1870 Rómulo Álvarez se presenta como «electo para Municipal», jura y recibe el ramo de Policía. El 30 de octubre la corporación vota la terna para Juez de Paz de 1871. El tesorero es Simón Cuello y Gil María Tapia lleva la Defensoría de Menores. Las rentas son las que la ley enumera: guías, multas, corrales de abasto, patentes.</p>
</div><div>
<h3>1881-1885: una comisión nombrada desde La Plata</h3>
<p>La Constitución provincial de 1873 y la ley orgánica de 1876 prometieron municipalidades elegidas y con más autonomía. En el libro de Giles no se ve nada de eso. Entre 1881 y 1885 ningún municipal llega por el voto: cada enero el Ministerio de Gobierno comunica el decreto que «nombra la Comisión del año», con sus titulares y suplentes. El cuerpo se llama a sí mismo «Comisión Municipal».</p>
<p>La mecánica interna sigue siendo la de 1854. Los nombrados juran en la primera sesión y se reparten los ramos: procurador, tesorero, policía, culto e instrucción pública. Preside el Juez de Paz del año, Pedro Lorea de 1882 a 1885. Hay sesiones ordinarias, que tratan los asuntos entrados, y extraordinarias, que el presidente convoca para un tema. Las cuentas de cada trimestre pasan a examen de dos vecinos. El secretario, Cornelio Gamel, redacta y firma.</p>
<p>La Comisión no era elegida, pero organizaba las elecciones de otros. Sorteaba a los empadronadores de cada cuartel, a la junta que resolvía los reclamos del registro y a las mesas receptoras de votos, y comunicaba el resultado a las dos cámaras de la Legislatura. Ese era su punto de contacto con la política de partidos.</p>
</div></div>
<div class="dos"><div>
<h3>1885: el Juez de Paz deja la presidencia</h3>
<p>La {L(SRC['sanfer'], 'ley del 11 de diciembre de 1884')} separó las dos funciones: los jueces de paz dejaron de presidir e integrar las municipalidades y quedaron como jueces de menor cuantía. En Giles el cambio se lee en el libro. En enero de 1885 aparece por primera vez un vicepresidente, Asencio Esquiaga. En abril Lorea renuncia y Esquiaga preside. El 25 de mayo jura Lucas Scully, nombrado presidente por decreto del Poder Ejecutivo: el gobierno ya no elige a un juez que además preside, sino directamente a un presidente.</p>
</div><div>
<h3>1886-1895: Intendente y Concejo Deliberante</h3>
<p>La {L(SRC['ley1810'], 'ley 1810, promulgada el 16 de marzo de 1886')}, dividió la Municipalidad en dos departamentos: uno ejecutivo, a cargo de un intendente, y uno deliberativo, el Concejo, elegido por los vecinos. El intendente era nombrado por el Concejo de entre sus miembros. El libro de sesiones termina el 4 de febrero de 1886, semanas antes; según la nómina municipal, Julio Saraví asumió como primer intendente el 5 de julio.</p>
<p>Las fojas de 1895 muestran el régimen nuevo: el Concejo sesiona con su propio presidente, Rafael Garralda, el intendente Morgan asiste y el cuerpo sanciona ordenanzas y aprueba el presupuesto.</p>
</div></div>
'''

# nombre · cargos y años según las actas · cómo llegó · filiación documentada · fuente de la filiación
INTEGRANTES = [
 ('Juan Silva', 'Presidente y Juez de Paz, 1870-1871; presidente, 1881. Un Juan Silva es procurador en 1884: no consta que sea el mismo.', 'Juez de Paz nombrado por el gobierno', '', ''),
 ('Gil María Tapia', 'Municipal, 1870-1871. Defensoría de Menores.', 'Elegido, según el régimen de 1854', '', ''),
 ('Simón Cuello', 'Municipal tesorero, 1870-1871.', 'Elegido, según el régimen de 1854', '', ''),
 ('Nicolás Castro', 'Municipal, 1870-1871.', 'Elegido, según el régimen de 1854', '', ''),
 ('Rómulo Álvarez', 'Municipal de Policía, 1870-1871; Culto e Instrucción, 1884; Policía, 1885, hasta su renuncia en agosto.', 'El acta de 1870 lo llama «electo para Municipal»; nombrado por decreto en 1884 y 1885', 'Conservador. La nómina municipal lo marca con la letra C cuando es intendente, en 1899.', 'Nómina de intendentes, archivo del H.C.D.'),
 ('Antonio Tiscornia', 'Municipal, jura en enero de 1871.', 'Elegido, según el régimen de 1854', '', ''),
 ('Casimiro del Mármol y Pablo Rodríguez', 'Suplentes, 1870-1871.', 'Elegidos, según el régimen de 1854', '', ''),
 ('Pedro Lorea', 'Presidente y Juez de Paz, 1882-1885. Las actas escriben «Pedro D.»; sus notas llevan la firma «Pedro S. Lorea».', 'Juez de Paz nombrado cada año por el gobierno de Dardo Rocha y luego de Carlos D\'Amico', '', ''),
 ('Francisco Duberty', 'Municipal, 1881-1883. Procurador.', 'Nombrado por decreto para 1882', '', ''),
 ('Roberto Paterson', 'Municipal, 1881-1882. Culto e Instrucción Pública.', 'Nombrado por decreto para 1882', '', ''),
 ('Simón Cucullu', 'Municipal, 1881.', 'No consta', '', ''),
 ('Del Río y Acuña', 'Municipales, 1881; Del Río, tesorero. Las actas no dan sus nombres de pila.', 'No consta', '', ''),
 ('Sotero Galeano', 'Municipal de Policía, 1882.', 'Nombrado por decreto', '', ''),
 ('Ignacio Casco', 'Municipal, 1882; muere en febrero de 1883.', 'Nombrado por decreto', '', ''),
 ('Cecilio Manchi', 'Municipal y suplente, 1882-1886. Culto e Instrucción en 1885. El que más sesiones registra.', 'Nombrado por decreto', '', ''),
 ('Domingo Sierra', 'Municipal tesorero, 1882-1886.', 'Nombrado por decreto', '', ''),
 ('Inocencio Quebedo', 'Suplente, 1882-1884.', 'Nombrado por decreto', '', ''),
 ('Eusterio Cisneros', 'Municipal, 1883. Culto e Instrucción.', 'Nombrado por decreto', '', ''),
 ('Asencio Esquiaga', 'Municipal de Policía, 1883-1884; vicepresidente y defensor de menores, 1885; preside de abril a mayo de 1885.', 'Nombrado por decreto', '', ''),
 ('Bernardino Rodríguez y Eloy G. Gómez', 'Suplentes, 1885.', 'Nombrados por decreto', 'Sin filiación documentada. Una crónica local los nombra entre quienes pudieron frecuentar, en la década de 1890, la casa del dirigente mitrista Juan Basilio Etcheverry; la autora lo presenta como conjetura.', 'León, «Delia Etcheverry», p. 12'),
 ('Juan A. Alvis', 'Municipal de Policía desde septiembre de 1885.', 'Nombrado por decreto', '', ''),
 ('Lucas Scully', 'Presidente de la Municipalidad desde el 25 de mayo de 1885. Un Scully figura como concejal en 1895.', 'Nombrado por decreto del gobernador Carlos D\'Amico', 'Sin filiación documentada. Inmigrante irlandés, dueño de la estancia La Estrella. Cuando una partida radical tomó la Intendencia, a comienzos de la década de 1890, recibió el mando provisorio del pueblo.', 'Felice, «Síntesis histórica», pp. 25 y 36; León, pp. 6-7'),
 ('Cornelio Gamel', 'Secretario, 1881-1885.', 'Empleado nombrado por la Municipalidad', '', ''),
 ('Felipe Santiago Espil', 'Secretario desde el 23 de noviembre de 1885.', 'Elegido por la Comisión', 'Mitrista en 1893; conservador después. Intendente desde 1900 y diputado provincial.', 'León, pp. 12-13; nómina de intendentes'),
 ('Rafael Garralda', 'Presidente del Concejo Deliberante, 1895; intendente interino de diciembre de 1895 a febrero de 1896.', 'Concejal elegido', '', ''),
 ('Daniel Morgan', 'Intendente, 1893-1895 y 1896, según la nómina. Las actas de 1895 dicen sólo «Intendente Morgan».', 'La ley de 1886 hacía que lo nombrara el Concejo', 'Radical. La nómina municipal lo marca con la letra R.', 'Nómina de intendentes, archivo del H.C.D.'),
 ("O'Donnell, Méndez, Rodríguez y Broqua", 'Concejales, 1895. Las fojas conservadas no dan sus nombres de pila.', 'Concejales elegidos', '', ''),
]

POLITICA = f'''
<div class="dos"><div>
<p>Las actas no nombran partidos. En todo lo transcripto no aparece una sola vez «autonomista», «nacionalista», «mitrista» ni el nombre de un club político. La ley de 1854 pedía a la corporación actuar «sin intereses políticos», y el libro guarda esa forma: registra cercos, caminos, remates y cuentas. La filiación de cada integrante hay que buscarla afuera, y para la mayoría no se encontró.</p>
<p>Lo que sí puede afirmarse es de quién dependía cada uno. Los municipales de 1870 fueron elegidos por los vecinos, bajo el gobierno de Emilio Castro. Los de 1881 a 1885 fueron nombrados por decreto durante las gobernaciones de Dardo Rocha y Carlos D'Amico, del autonomismo que gobernaba la Provincia. Una designación así indica que el nombrado era aceptable para el gobierno; no alcanza para afirmar que militara en su partido.</p>
</div><div>
<p>Los datos firmes son de la década siguiente. La nómina municipal marca como radical a Daniel Morgan, intendente desde diciembre de 1893, y como conservadores a Rómulo Álvarez y a Felipe Santiago Espil. Una {L(SRC['leon'], 'crónica local')} que sigue la «Historia de San Andrés de Giles» de Secundino García llama «caudillos mitristas» de 1893 a Espil, a Juan Basilio Etcheverry y a Juan Guillermo Guevara, y los ubica después entre los conservadores. La {L(SRC['felice'], 'síntesis de Héctor Felice')} registra que en 1894 compitieron en Giles la Unión Provincial, la Unión Cívica Radical y la Unión Cívica Nacional.</p>
<p>Queda un rastro anterior sin resolver. Un {L(SRC['canciani'], 'estudio sobre los comandantes de la Guardia Nacional en la revolución de 1874')} menciona a un comandante Saraví que movilizó 146 hombres de San Andrés de Giles. Para esta página no se pudo establecer de qué lado lo hizo ni si se trata de Julio Saraví, el primer intendente.</p>
</div></div>
'''


def secciones(DATOS):
    ses, cor = _calc(DATOS)
    cal = f'''<section class="sec" id="calendario"><h2>Calendario de sesiones</h2>
<p>Cada cuadro es un día. Los marcados son días en que la Municipalidad sesionó; al tocarlos se abre el acta. Los puntos chicos son notas del copiador de correspondencia.</p>
<p class="cley"><span><i class="o"></i>Sesión ordinaria</span><span><i class="x"></i>Sesión extraordinaria</span><span><i class="c"></i>Nota del copiador</span><span><i class="dg"></i>Domingo</span></p>
{_calendario(ses, cor)}
</section>
<section class="sec" id="estadistica"><h2>Cómo sesionó la Municipalidad, 1882-1885</h2>
{_estadistica(ses)}
</section>'''
    filas = ''.join(f'<tr><th scope="row">{E(n)}</th><td>{E(c)}</td><td>{E(ll)}</td><td>{E(fi) if fi else "<span class=sd>Sin dato</span>"}{f"<small>{E(fu)}</small>" if fu else ""}</td></tr>' for n, c, ll, fi, fu in INTEGRANTES)
    inst = f'''<section class="sec" id="institucion"><h2>Cómo funcionaba la Municipalidad</h2>
<p>Los libros cubren tres formas distintas de gobierno local. La institución cambió de composición, de nombre y de modo de elegirse entre 1870 y 1895, y las actas permiten seguir ese cambio casi año por año.</p>
{INSTITUCION}
</section>
<section class="sec" id="integrantes"><h2>Quiénes la integraron y a qué línea política respondían</h2>
{POLITICA}
<div class="tw"><table class="av it"><thead><tr><th scope="col">Integrante</th><th scope="col">Cargos según las actas</th><th scope="col">Cómo llegó</th><th scope="col">Filiación política documentada</th></tr></thead><tbody>{filas}</tbody></table></div>
<p class="act">«Sin dato» significa que no se halló una fuente que permita afirmar una filiación, no que la persona no la tuviera. Fuentes de esta sección: {L(SRC['ley35'], 'ley 35 de 1854')}; {L(SRC['canedo'], 'Mariana Canedo, «Elecciones municipales, intervenciones del gobierno y conformación de elencos políticos. Baradero, 1856-1862»')}; {L(SRC['sanfer'], 'reseña de la ley de 1884')}; {L(SRC['ley1810'], 'ley 1810 de 1886')}; {L(SRC['leon'], 'Graciela María León, «Delia Etcheverry: gilense, educadora y socialista»')}; {L(SRC['felice'], 'Héctor F. Felice, «Síntesis histórica»')}; nómina «Intendentes desde 1886 a la fecha», archivo del H.C.D.; y las propias actas.</p>
</section>'''
    return cal, inst
