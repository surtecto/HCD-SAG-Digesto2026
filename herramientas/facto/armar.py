#!/usr/bin/env python3
"""Digesto Gilense — sección «Períodos de facto, 1930-1983».
Genera periodos-de-facto.html a partir de los datos de este archivo.
Las autoridades salen de la nómina «Intendentes desde 1886 a la fecha» (la misma de autoridades.html);
las normas, de los textos del Digesto y de las citas que hacen las ordenanzas posteriores a 1983.
Uso:  python herramientas/facto/armar.py
"""
import datetime, html, json, pathlib
RAIZ = pathlib.Path(__file__).resolve().parent.parent.parent
E = html.escape
MES = 'ene feb mar abr may jun jul ago sep oct nov dic'.split()
def f(s):
    y, m, d = s.split('-'); return f'{int(d)} {MES[int(m)-1]} {y}'
def dias(a, b): return (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days
def dur(a, b):
    n = dias(a, b)
    if n < 60: return f'{n} días'
    if n < 730: return f'{round(n/30.44)} meses'
    return f'{n/365.25:.1f}'.replace('.', ',') + ' años'
L = lambda url, t: f'<a href="{url}" target="_blank" rel="noopener">{t}</a>'
D = lambda n, y, t=None: f'<a href="index.html#ord-{n}-{y}">{t or f"Ord. {n}/{y}"}</a>'

SRC = {
 'acordada': 'https://backend.educ.ar/refactor_resource/get-attachment/24270',
 'd4247': 'https://normas.gba.gob.ar/documentos/0nvOnACM.html',
 'junta56': 'https://intranet.hcdiputados-ba.gov.ar/legisladoras/H.%20JUNTA%20CONSULTIVA_19560221_04.pdf',
 'lom': 'https://normas.gba.gob.ar/documentos/OVG48SW0.html',
 'dl6869': 'https://normas.gba.gob.ar/documentos/zBozytzx.html',
 'l7443': 'https://normas.gba.gob.ar/documentos/Dxa36h4V.html',
 'dl8613': 'https://intranet.hcdiputados-ba.gov.ar/refleg/lw197608613.pdf',
 'dl8851': 'https://normas.gba.gob.ar/documentos/30Y1rCd0.html',
 'dl9448': 'https://normas.gba.gob.ar/documentos/AB7qoUR0.html',
 'og267': 'https://normas.gba.gob.ar/documentos/0nvkXdCM.html',
 'l23062': 'https://www.argentina.gob.ar/normativa/nacional/norma-28080/texto',
 'aramayo': 'https://www.palabrasdelderecho.com.ar/articulo.php?id=145',
 'salomon': 'https://dialnet.unirioja.es/descarga/articulo/5179704.pdf',
 'rodriguez': 'https://cuestionessociologia.fahce.unlp.edu.ar/article/download/CSn5-6a18/5213/7476',
 'cortabarria': 'https://dialnet.unirioja.es/descarga/articulo/4357517.pdf',
}

# cargo: com = comisionado · fac = intendente designado · int = interino a cargo · sal = autoridad elegida que cesa
PER = [
 dict(id='1930', a='1930-09-06', b='1932-02-20', t='1930-1932', nom='El golpe de Uriburu',
  pais='El 6 de septiembre de 1930 un golpe militar depone a Hipólito Yrigoyen. Cuatro días después la Corte Suprema reconoce al gobierno provisional en una acordada que inaugura la llamada doctrina de facto. La Provincia queda intervenida y los concejos deliberantes dejan de reunirse.',
  regimen=f'No se halló la norma provincial que fijó las facultades de los comisionados de 1930. El marco general es la {L(SRC["acordada"],"acordada de la Corte del 10 de septiembre de 1930")}, que dio por válidos los actos del gobierno provisional.',
  aut=[('Morgan, Gerónimo','sal','1929-01-02','1930-09-21','Intendente elegido. La nómina cierra su mandato quince días después del golpe.'),
       ('Peláez, José F.','com','1930-09-21','1932-02-28','Comisionado durante todo el período. La nómina le anota tres secretarios en diecisiete meses, sin que se hayan podido leer sus nombres.')],
  func='Los tres secretarios de Peláez figuran en la nómina original; sus nombres no están cargados en el Digesto.',
  cierre='El 28 de febrero de 1932 asume Juan Pío Cufré, surgido de elecciones con el radicalismo en abstención.'),
 dict(id='1943', a='1943-06-04', b='1946-06-04', t='1943-1946', nom='La revolución de junio',
  pais='El 4 de junio de 1943 un movimiento militar pone fin al ciclo de gobiernos surgidos del fraude. La Provincia es intervenida y se suceden los interventores. En febrero de 1946 hay elecciones nacionales y provinciales, pero los municipios bonaerenses siguen en manos de comisionados hasta 1948.',
  regimen=f'El {L(SRC["d4247"],"decreto provincial 4247 del 10 de septiembre de 1943")} fijó las facultades de los comisionados: debían limitarse a «las medidas imprescindibles para asegurar la efectiva normalidad administrativa de la Comuna», dentro de la ley orgánica entonces vigente (leyes 4687 y 4787). Es decir, un comisionado administraba; no estaba pensado para legislar.',
  aut=[('Pérez, Juan','sal','1942-05-20','1943-07-01','Intendente titular hasta cuatro semanas después del golpe.'),
       ('Lacanette, Julián','int','1943-07-01','1943-07-26','Interino. Era el secretario municipal desde 1936.'),
       ('Chanvillard, José','com','1943-07-26','1944-01-05',''),
       ('Buzetti, Pablo','int','1944-01-05','1944-01-17','Interino. Era el secretario del comisionado saliente.'),
       ('Fragueiro Olivera','com','1944-01-17','1944-03-13','La nómina no trae el nombre de pila.'),
       ('Romano, Ambrosio','com','1944-03-13','1944-08-19',''),
       ('Cámpora, Héctor J.','com','1944-08-19','1945-03-01','Odontólogo radicado en Giles; presidente de la Nación en 1973.'),
       ('Lillia, Fernando C.','com','1945-08-01','1945-11-15','Había sido intendente radical en 1918. Entre marzo y agosto de 1945 la nómina no asienta a nadie.'),
       ('Carnevale, A.','com','1945-11-15','1945-11-21','Seis días. Era el secretario.'),
       ('Longo, Pedro','com','1945-11-21','1945-12-11',''),
       ('Fariseo, Alejandro','com','1945-12-11','1947-03-08','Sigue en el cargo después de las elecciones de 1946.')],
  func='Secretarios que la nómina permite identificar: Julián Lacanette (desde 1936), Pablo Buzetti, A. Carnevale y José Stopiello (secretario de Fariseo). Tres de ellos pasaron de la secretaría al despacho principal.',
  cierre=f'El gobierno nacional elegido asume el 4 de junio de 1946, pero en Giles siguen los comisionados: José Stopiello (1947-1948) y Jacinto Lago (1948). Héctor Collazo queda a cargo como interino hasta que en julio de 1950 asume Rogelio Rodríguez. Sobre esos comisionados de 1945-1948 hay un estudio de {L(SRC["salomon"],"Alejandra Salomón")}.'),
 dict(id='1955', a='1955-09-23', b='1958-05-01', t='1955-1958', nom='El derrocamiento de Perón',
  pais='En septiembre de 1955 un golpe militar derroca a Juan D. Perón. La Provincia queda bajo intervención federal, los concejos deliberantes caducan y se deroga la Constitución de 1949. El peronismo queda proscripto.',
  regimen=f'En febrero de 1956 la {L(SRC["junta56"],"Junta Consultiva provincial")} trató un decreto-ley de instrucciones a los comisionados. Sus fundamentos dicen que, por «la caducidad de los concejos deliberantes», los comisionados se habían hecho cargo de las atribuciones de esos cuerpos, y que eran delegados de la Intervención. Antes de irse, el interventor federal dictó el {L(SRC["lom"],"decreto-ley 6769/58")}, la Ley Orgánica de las Municipalidades que rige todavía.',
  aut=[('Rodríguez, Rogelio','sal','1950-07-01','1955-10-13','Intendente elegido. Su mandato termina tres semanas después del golpe.'),
       ('Ruggiero, Horacio','com','1955-10-13','1958-05-01','Único comisionado del período: dos años y medio.')],
  func='No se conocen los secretarios ni otros funcionarios de Ruggiero.',
  cierre='El 1 de mayo de 1958 asume José Belgrado, elegido con el peronismo proscripto.'),
 dict(id='1962', a='1962-03-29', b='1963-10-12', t='1962-1963', nom='La caída de Frondizi',
  pais='El 29 de marzo de 1962 las Fuerzas Armadas deponen a Arturo Frondizi después del triunfo peronista en las elecciones bonaerenses, que son anuladas. Asume José María Guido bajo tutela militar y la Provincia es intervenida.',
  regimen=f'El comisionado dictaba «decretos-ordenanza» que necesitaban la aprobación de la Intervención Federal: así ocurrió con el de tránsito del 20 de marzo de 1963, aprobado por decreto provincial 4770/1963. Para la salida, la Intervención dictó en 1963 los decretos-leyes 6368 y {L(SRC["dl6869"],"6869")} sobre la constitución de las municipalidades.',
  aut=[('Belgrado, José','com','1962-04-04','1963-04-28','El intendente elegido en 1958 sigue en el despacho, ahora como comisionado. La nómina lo asienta en dos tramos.'),
       ('Milanesi, Ricardo','com','1963-04-28','1963-06-19','Había sido secretario de Belgrado durante cinco años.'),
       ('Ramos Oromí, E.','com','1963-06-19','1963-08-12',''),
       ('Milanesi, Ricardo','com','1963-08-12','1963-11-29','Segunda vez.')],
  func='Ricardo Milanesi, secretario municipal de 1958 a 1963, es el único funcionario identificado.',
  cierre='Arturo Illia asume el 12 de octubre de 1963, pero en Giles hay comisionados hasta agosto de 1964: Hipólito González y Félix Barrionuevo. El 1 de agosto de 1964 asume Ernesto De Simone.'),
 dict(id='1966', a='1966-06-28', b='1973-05-25', t='1966-1973', nom='La Revolución Argentina',
  pais='El 28 de junio de 1966 un golpe militar derroca a Arturo Illia. A diferencia de los anteriores, no se presenta como provisional: disuelve el Congreso, las legislaturas y los concejos, y prohíbe los partidos. Dura casi siete años, bajo Onganía, Levingston y Lanusse.',
  regimen=f'La {L(SRC["l7443"],"ley provincial 7443, de 1968")}, reservó al gobernador las funciones de los concejos deliberantes y le permitió dictar ordenanzas generales para todos los partidos. A los intendentes les dio facultades tasadas de reglamentación y servicios, con conformidad del Ministerio de Gobierno para construcciones y planes reguladores. Fue derogada en lo sustancial por la ley 8077.',
  aut=[('De Simone, Ernesto','sal','1964-08-01','1966-06-30','Intendente elegido. Su mandato termina dos días después del golpe.'),
       ('Castro, P.','com','1966-06-30','1966-07-31','Comisionado durante un mes.'),
       ('Ruiz, Rodolfo','fac','1966-07-31','1973-05-15','Intendente designado. Casi siete años: el mandato más largo de un no elegido. La nómina lo anota como titular.')],
  func='La nómina vuelve a anotar a un Julián Lacanette como secretario en 1966. No se conocen otros funcionarios.',
  cierre='El 25 de mayo de 1973 asume Pedro R. Gallo, elegido en la primera votación sin proscripciones en dieciocho años.'),
 dict(id='1976', a='1976-03-24', b='1983-12-10', t='1976-1983', nom='El Proceso',
  pais='El 24 de marzo de 1976 una junta militar derroca a María Estela Martínez de Perón. Se disuelven el Congreso, las legislaturas y los concejos deliberantes. Es la dictadura más larga y la más cruenta. Termina el 10 de diciembre de 1983.',
  regimen=f'El {L(SRC["dl8613"],"decreto-ley 8613, del 1 de julio de 1976")}, dispuso que el gobernador delegara el gobierno de cada municipalidad en un intendente que él mismo designaba y removía. Ese intendente ejercía sin autorización previa la potestad del Concejo en veinticinco materias (comercio, calles, tránsito, cementerios, espectáculos, entre otras) y con autorización provincial en zonificación y planes reguladores. Podía modificar o derogar ordenanzas, salvo las ordenanzas generales del gobernador. Lo completaron los decretos-leyes {L(SRC["dl8851"],"8851/77")} y {L(SRC["dl9448"],"9448/79")}. El artículo 18 mandó renumerar los decretos-ordenanza dictados desde el 24 de marzo: por eso las ordenanzas de estos años recomienzan en el número 1.',
  aut=[('Gallo, Pedro R.','sal','1973-05-25','1976-05-03','Intendente elegido. La nómina cierra su mandato seis semanas después del golpe.'),
       ('Pesce, Miguel','fac','1976-05-07','1981-07-02','Intendente designado. La nómina escribe «07/05/1975», fecha imposible: se lee 1976.'),
       ('Quagliariello, Carlos J.','fac','1981-06-02','1983-12-11','Intendente designado, escribano. Sus fechas se pisan un mes con las de Pesce. Firma las ordenanzas de 1982 y 1983.')],
  func='Secretarios según la nómina: Elvira Ramponi (1976) y Ermelinda Piatti (1981), las dos primeras mujeres que aparecen en ella. Oscar B. Cosentino firma como Secretario General las ordenanzas de 1982 y 1983. Las ordenanzas mencionan además, sin nombres, una Dirección de Obras y Servicios Públicos y una Secretaría de Obras Públicas.',
  cierre='El 11 de diciembre de 1983 asume Julio César Rossi y vuelve a reunirse el Concejo Deliberante.'),
]

# est: vig = sigue citada o aplicada · mod = modificada por el Concejo · der = derogada · conv = convalidada · sd = sin dato
N = [
 ('1962','Decreto-ordenanza','s/n','20 mar 1963','Tránsito y estacionamiento en la planta urbana. Aprobado por decreto 4770/1963 de la Intervención Federal y ratificado por decreto municipal 6/1964. Asentado en el libro 9, folios 472-473.','der',f'Art. 2 derogado por {D(163,1994)}; abrogado por {D(753,2002)}.','cita'),
 ('1976','Ordenanza','2','nov 1976','Fija horarios de cierre («hasta la hora 1 del día siguiente»). La materia exacta no surge de la cita.','mod',f'Modificada por {D(117,1984)}, que lleva el límite a la hora 2.','cita'),
 ('1976','Decreto','107 y 108','1977','Registro municipal de motocicletas, motonetas, motofurgones y tractores.','der',f'Reemplazados por disposiciones nacionales, según {D(219,1995)}.','cita'),
 ('1976','Ordenanza','8','1978','Paradas de taxis: nueva redacción del artículo 18 del régimen de 1973.','mod',f'Modificada por {D(52,1990)}, que agrega la Plaza Mitre.','cita'),
 ('1976','Ordenanza','12','1979','Delimitación preliminar de áreas del partido: zonas urbanas y subáreas semiurbanizadas con sus indicadores (FOS, FOT, parcela mínima). Es la primera zonificación dictada bajo el decreto-ley 8912/77.','der',f'Citada 24 veces entre 1985 y 2001. Derogada por {D(652,2001,"Ord. 652/2001, Código de Planeamiento Urbano")}.','cita'),
 ('1976','Ordenanza','17','1979','Permite construir o empadronar viviendas económicas de hasta 70 m² a personas de escasos recursos.','sd',f'Citada en los vistos de la {D(8,1982)}.','cita'),
 ('1976','Decreto','141','8 jun 1979','Tránsito y estacionamiento.','der',f'Art. 2 derogado por {D(163,1994)} y {D(753,2002)}; abrogado por {D(849,2003)}.','cita'),
 ('1976','Ordenanza','21','1980','Legajo de obra: documentación que debe presentarse para construir o empadronar. Aparece también como 22/80 y 212/80, probablemente por error de copia.','vig',f'Citada 42 veces entre 1986 y 1996 en autorizaciones de obra. No se halló su derogación.','cita'),
 ('1976','Ordenanza','23','1980','Complementa la 17/79 sobre viviendas económicas.','sd',f'Citada en los vistos de la {D(8,1982)}.','cita'),
 ('1976','Ordenanza','1','2 jul 1981','Prohíbe la poda, mutilación o extracción de árboles en el área urbana sin autorización de la Dirección de Obras y Servicios Públicos; multa de hasta veinte módulos. Libro 1 de ordenanzas, folios 135-137.','sd',f'{D(1,1981,"Texto en el Digesto")}. Es del día en que la nómina cierra el mandato de Pesce.','texto'),
 ('1976','Ordenanza','31','1981','Prohíbe la instalación y funcionamiento de juegos electrónicos o electromecánicos en el partido.','mod',f'Modificada por {D(103,1984)}; el Concejo la declaró vigente en {D(134,1986)}; revisada por {D(852,2003)}.','cita'),
 ('1976','Ordenanza','34','1981','Poda de árboles en la planta urbana.','vig',f'En 1997 el Concejo pidió hacerla cumplir «en forma estricta» (Res. 111/1997).','cita'),
 ('1976','Decreto','151','1981','Concesión del transporte de pasajeros entre Solís, Azcuénaga y San Andrés de Giles.','der',f'Vencida en 1990, según {D(79,1991)}.','cita'),
 ('1976','Ordenanza','8','22 abr 1982','Viviendas de hasta 70 m², categorías D o E: croquis en lugar de legajo de obra y exención de derechos de construcción para quien acredite carencia de recursos. Dictada por el intendente «en ejercicio de las facultades otorgadas por la Ley Orgánica de las Municipalidades».','vig',f'{D(8,1982,"Texto en el Digesto")}. Citada 17 veces y reglamentada por decreto 992/06: sigue aplicándose.','texto'),
 ('1976','Ordenanza','15','1982','Transporte escolar: antigüedad máxima de los vehículos.','mod',f'Modificada por {D(1750,2014)}.','cita'),
 ('1976','Ordenanza','16','1982','Arbolado público.','der',f'Derogada por {D(38,1990)}.','cita'),
 ('1976','Ordenanza','17','26 sep 1982','Azcuénaga: ancho obligatorio de calle de 15 metros y restricción al dominio de los frentistas. Libro 1, folios 197-199. Firman Quagliariello y Cosentino.','sd',f'{D(17,1982,"Texto en el Digesto")}. No se halló su derogación.','texto'),
 ('1976','Ordenanza','26','1982','Cementerio Norte (panteón).','der',f'Derogada por {D(114,1984)}.','cita'),
 ('1976','Decreto','278, 376 y 598','1982','Materia sin identificar.','conv',f'Convalidados por {D(160,1985)}, con noticia al Tribunal de Cuentas.','cita'),
 ('1976','Ordenanza','15','1983','Cementerio Norte (panteón).','der',f'Derogada por {D(114,1984)}.','cita'),
 ('1976','Ordenanza','16','1983','Declara de utilidad pública y pago obligatorio la obra de cloacas.','vig',f'Invocada todavía en {D(52,1992)}.','cita'),
 ('1976','Ordenanza','21','8 jun 1983','Villa Espil, San Alberto, Tuyutí, Franklin, Cucullú, Villa Ruiz y Solís: ancho obligatorio de calle de 15 metros y reserva de 9 metros de calzada. Libro 1, folios 271-272. Firman Quagliariello y Cosentino.','sd',f'{D(21,1983,"Texto en el Digesto")}. No se halló su derogación.','texto'),
 ('1976','Ordenanza','22','1983','Materia urbanística (afectación de uso de parcelas).','der',f'Derogada por {D(652,2001)}.','cita'),
 ('1976','Ordenanza','28','1983','Régimen para el personal municipal: asistencia médica y disciplina.','mod',f'Modificada por {D(84,1988)} y {D(85,1988)}.','cita'),
 ('1976','Ordenanza','83','1983','Crea la Pinacoteca Municipal. El número no coincide con la serie del año: puede ser posterior al 11 de diciembre.','vig',f'Invocada en {D(2697,2024)}.','cita'),
 ('1976','Ordenanza','355','1983','Bonificación por antigüedad del personal municipal. El número es atípico: puede tratarse de una norma provincial.','vig',f'Aplicada por {D(25,1984)}.','cita'),
]
EST = {'vig': 'Siguió aplicándose', 'mod': 'Modificada por el Concejo', 'der': 'Derogada', 'conv': 'Convalidada', 'sd': 'Sin dato posterior'}

PROV = [
 ('Decreto-ley 6769/58','Ley Orgánica de las Municipalidades','1955','Dictada por el interventor federal. Es la ley que hoy organiza el municipio. El Digesto la cita más de 45 veces.',SRC['lom']),
 ('Decreto-ley 8912/77','Ordenamiento territorial y uso del suelo','1976','Base de toda la zonificación del partido, desde la Ord. 12/79 hasta el código vigente. Citado 29 veces.',''),
 ('Decreto-ley 9533/80','Inmuebles del dominio municipal y provincial','1976','Citado 36 veces: es la norma con la que el municipio incorpora y vende tierras.',''),
 ('Decreto-ley 8751/77','Código de Faltas Municipales','1976','Rige el juzgamiento de las faltas.',''),
 ('Decreto-ley 8031/73','Código de Faltas de la Provincia','1966','Citado en materia de contravenciones.',''),
 ('Ordenanza General 165','Obras públicas de utilidad pública y pago obligatorio','1966','Citada 30 veces entre 1984 y 1992 para pavimento, cloacas y gas.',''),
 ('Ordenanza General 207','Estatuto del personal municipal','1976','Citada 22 veces; el Concejo la modificó para Giles en 1986 y 1992.',''),
 ('Ordenanza General 267/80','Procedimiento administrativo municipal','1976','Sigue rigiendo el trámite de expedientes. Citada en 2000 y 2016.',SRC['og267']),
 ('Ordenanza General 221/78','Cementerios privados','1976','Aplicada en 2001, 2004 y 2006.',''),
 ('Ordenanza General 190/76','Pirotecnia','1976','Aplicada por la Ord. 97/1993.',''),
 ('Ordenanza General 320/82','Construcciones rurales','1976','El Concejo la derogó para Giles por Ord. 745/2002.',''),
 ('Decreto 6094/63','Espectáculos públicos y derechos de autor','1962','Exigido todavía en las autorizaciones de eventos (2004-2019).',''),
]
# la OG 165 es de la serie de ordenanzas generales; su fecha exacta no se verificó: se rotula por lo que consta
PROV[5] = ('Ordenanza General 165','Obras públicas de utilidad pública y pago obligatorio','og','Citada 30 veces entre 1984 y 2013 para pavimento, cloacas y gas. No se verificó su fecha.','')

GRIS = [
 ('1936','Eduardo Espil y Juan A. Bergez','Comisionados durante seis semanas, entre el interinato de Juan Chotro y la asunción de Espil como intendente.'),
 ('1940-1942','Juan Pérez y Luis M. Lacasa','Comisionados cuando el gobierno nacional interviene la Provincia. No hubo golpe: el presidente era constitucional.'),
 ('1946-1950','Alejandro Fariseo, José Stopiello, Jacinto Lago y Héctor Collazo','Comisionados e interino bajo gobiernos nacional y provincial elegidos. La normalización municipal llega recién en 1948-1950.'),
 ('1963-1964','Hipólito González y Félix Barrionuevo','Comisionados durante los primeros diez meses de la presidencia de Illia.'),
]

HOY = datetime.date.today()
HOY_TXT = f'{HOY.day} de {"enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()[HOY.month-1]} de {HOY.year}'
KC = {'com': 'Comisionado', 'fac': 'Intendente designado', 'int': 'Interino', 'sal': 'Autoridad elegida que cesa'}

# ---------- cuentas ----------
T0, T1 = datetime.date(1930, 1, 1), datetime.date(1984, 1, 1)
tot = (T1 - T0).days
pos = lambda s: 100 * (datetime.date.fromisoformat(s) - T0).days / tot
ndes = sum(dias(a, b) for p in PER for (_, k, a, b, _) in p['aut'] if k in ('com', 'fac', 'int'))
nfac_pais = sum(dias(p['a'], p['b']) for p in PER)
npers = len({n for p in PER for (n, k, *_r) in p['aut'] if k != 'sal'})
ntexto = sum(1 for n in N if n[7] == 'texto')

# ---------- tira ----------
tira_p = ''.join(f'<a class="tp" href="#p-{p["id"]}" style="left:{pos(p["a"]):.2f}%;width:{pos(p["b"])-pos(p["a"]):.2f}%" title="{p["t"]} · {E(p["nom"])}"><span>{p["t"] if pos(p["b"])-pos(p["a"])>8 else p["t"][:4]}</span></a>' for p in PER)
tira_l = ''.join(f'<i class="tl {k}" style="left:{pos(a):.2f}%;width:{max(0.25,pos(b)-pos(a)):.2f}%" title="{E(n)} · {KC[k]} · {f(a)} a {f(b)}"></i>'
                 for p in PER for (n, k, a, b, _) in p['aut'] if k != 'sal')
tira_e = ''.join(f'<span style="left:{pos(f"{y}-01-01"):.2f}%">{y}</span>' for y in range(1930, 1984, 10))

# ---------- períodos ----------
def periodo(p):
    filas = ''.join(f'<tr class="{k}"><th scope="row">{E(n)}</th><td><span class="cg {k}">{KC[k]}</span></td><td class="fe">{f(a)} – {f(b)}</td><td class="du">{dur(a,b) if k!="sal" else ""}</td><td>{E(nota)}</td></tr>'
                    for (n, k, a, b, nota) in p['aut'])
    ns = [n for n in N if n[0] == p['id']]
    normas = (f'<p><b>{len(ns)} normas municipales identificadas</b>, {sum(1 for n in ns if n[7]=="texto")} con texto. <a href="#normas" data-per="{p["id"]}" class="irn">Verlas en el inventario ↓</a></p>'
              if ns else '<p class="nada">No se halló ninguna norma municipal de este período. Ninguna ordenanza posterior a 1983 cita decretos u ordenanzas de estos años.</p>')
    return f'''<section class="per" id="p-{p['id']}">
<header><p class="pk">{f(p['a'])} – {f(p['b'])} · {dur(p['a'],p['b'])}</p><h3>{p['t']} <em>{E(p['nom'])}</em></h3></header>
<div class="pg"><div><h4>En el país y la Provincia</h4><p>{E(p['pais'])}</p><h4>Con qué reglas se gobernó el municipio</h4><p>{p['regimen']}</p></div>
<div><h4>Normas locales halladas</h4>{normas}<h4>Funcionarios</h4><p>{E(p['func'])}</p><h4>Cómo termina en Giles</h4><p>{p['cierre']}</p></div></div>
<h4>Quién gobernó Giles</h4>
<div class="tw"><table class="au"><thead><tr><th scope="col">Nombre</th><th scope="col">Cargo</th><th scope="col">Desde – hasta</th><th scope="col">Duración</th><th scope="col">Nota</th></tr></thead><tbody>{filas}</tbody></table></div>
</section>'''

filas_n = ''.join(f'<tr data-per="{p}" data-est="{e}" data-fu="{fu}"><td class="pp">{[x["t"] for x in PER if x["id"]==p][0]}</td><th scope="row">{E(tipo)} {E(num)}<small>{E(fe)}</small></th><td>{E(desc)}</td><td><span class="es {e}">{EST[e]}</span><small>{rastro}</small></td><td class="fu">{"Texto conservado" if fu=="texto" else "Sólo citada"}</td></tr>'
                  for (p, tipo, num, fe, desc, e, rastro, fu) in N)
filas_p = ''.join(f'<tr><th scope="row">{(L(u,E(n)) if u else E(n))}<small>{E(t)}</small></th><td class="pp">{ {"1955":"1955-1958","1962":"1962-1963","1966":"1966-1973","1976":"1976-1983","og":"s/f"}[p] }</td><td>{E(d)}</td></tr>' for (n, t, p, d, u) in PROV)
filas_g = ''.join(f'<tr><td class="pp">{a}</td><th scope="row">{E(q)}</th><td>{E(d)}</td></tr>' for (a, q, d) in GRIS)

CSS = (RAIZ / 'herramientas/facto/pagina.css').read_text(encoding='utf-8')
JS = (RAIZ / 'herramientas/facto/pagina.js').read_text(encoding='utf-8')
doc = f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Períodos de facto 1930-1983 · Digesto Gilense</title>
<meta name="description" content="San Andrés de Giles sin Concejo Deliberante: los seis períodos de facto entre 1930 y 1983, quién gobernó el municipio, con qué reglas y qué normas quedaron.">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Besley:wght@400;600&family=Chivo:wght@400;500;600&family=Chivo+Mono&family=Piazzolla:ital,opsz,wght@0,8..30,400;0,8..30,500;0,8..30,600;1,8..30,400&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="wrap">
<header class="top">
  <p class="nav"><a href="index.html">← Digesto Gilense</a><a href="autoridades.html">Historia de nuestras autoridades</a><a href="actas-historicas.html">Actas históricas 1870-1895</a></p>
  <h1>Gobernar sin Concejo: los períodos de facto en San Andrés de Giles, 1930-1983</h1>
  <p class="sub">Seis veces en medio siglo el Concejo Deliberante dejó de reunirse y el municipio quedó en manos de alguien designado desde La Plata. Quiénes fueron, con qué reglas gobernaron y qué normas suyas siguen en pie.</p>
  <ul class="cifras"><li><b>6</b>períodos de facto en el país</li><li><b>{nfac_pais/365.25:.0f} años</b>de gobiernos de facto entre 1930 y 1983</li><li><b>{npers}</b>personas a cargo del municipio sin elección</li><li><b>{len(N)}</b>normas municipales identificadas</li><li><b>{ntexto}</b>con texto conservado</li></ul>
</header>

<section class="sec" id="tira"><h2>Medio siglo en una línea</h2>
<div class="tira" role="img" aria-label="Línea de tiempo 1930-1983 con los seis períodos de facto y las autoridades locales designadas">
  <div class="tf"><b>País</b><div class="tb">{tira_p}</div></div>
  <div class="tf"><b>Giles</b><div class="tb">{tira_l}</div></div>
  <div class="te">{tira_e}</div>
</div>
<p class="ley"><span><i class="k pais"></i>Gobierno nacional de facto</span><span><i class="k com"></i>Comisionado</span><span><i class="k fac"></i>Intendente designado</span><span><i class="k int"></i>Interino a cargo</span></p>
<p class="act">Las dos franjas no coinciden. En Giles los comisionados suelen llegar unas semanas después del golpe y quedarse meses o años después de que el país vuelve a tener gobierno elegido.</p>
</section>

<section class="sec" id="intro"><h2>Qué es esta sección</h2>
<div class="dos"><div>
<p>El Digesto reúne lo que sancionó el Concejo Deliberante. Pero entre 1930 y 1983 hubo seis interrupciones del orden constitucional, y en cada una el Concejo quedó disuelto o en suspenso. En esos años las normas del municipio no salieron de un cuerpo elegido sino de la firma de un comisionado o de un intendente designado por el gobierno provincial, que a su vez respondía a una intervención o a un gobernador militar.</p>
<p>Esta sección ordena lo que se sabe de esos años: los períodos, el régimen legal de cada uno, las autoridades locales y las normas que se pudieron identificar. Desde el 11 de diciembre de 1983 el municipio tiene autoridades elegidas sin interrupción.</p>
</div><div>
<p><b>Qué alcanza y qué no.</b> Las autoridades salen de la nómina «Intendentes desde 1886 a la fecha», del archivo del Concejo, con sus fechas tal como figuran. Las normas son las {ntexto} cuyo texto está en el Digesto más las que citan, modifican o derogan las ordenanzas posteriores a 1983. Es un inventario por rastros: muestra lo que dejó huella, no todo lo que se dictó.</p>
<p><b>Lo que falta.</b> No se consultaron los libros de decretos y ordenanzas de la Municipalidad ni los archivos provinciales. De cuatro de los seis períodos no se halló ninguna norma local. <a href="#faltan">Dónde buscarlas ↓</a></p>
<p class="act">Actualizado el {HOY_TXT}.</p>
</div></div></section>

<section class="sec" id="derecho"><h2>Qué cambia cuando no hay Concejo</h2>
<div class="tres">
<div><h3>Quién dicta la norma</h3><p>En un municipio bonaerense la ordenanza es obra del Concejo y el decreto, del intendente. Sin Concejo, las dos cosas quedan en una sola mano, o la primera sube a La Plata. Según la época el comisionado sólo administraba (1943), dictaba decretos-ordenanza sujetos a aprobación provincial (1963), compartía la función con un gobernador que legislaba para todos los partidos (1966) o ejercía casi entera la potestad del Concejo (1976).</p></div>
<div><h3>Cómo se llaman los actos</h3><p><b>Decreto</b>: acto administrativo del comisionado o intendente. <b>Decreto-ordenanza</b>: norma general dictada en lugar del Concejo, a veces con aprobación provincial. <b>Ordenanza</b> (1976-1983): la que el intendente «sanciona con fuerza de ordenanza», numerada desde 1 cada año. <b>Ordenanza general</b>: la que dicta el gobernador para todos o varios municipios; el intendente no podía vetarla ni derogarla.</p></div>
<div><h3>Quién controla</h3><p>Sin Concejo no hay quien apruebe el presupuesto, examine las cuentas o pida informes. El control pasa a ser jerárquico: el comisionado es delegado de la Intervención, y el intendente de 1976 actúa según «las directivas» del gobernador y necesita autorización provincial para zonificar. El Tribunal de Cuentas sigue revisando gastos, pero no hay control político local.</p></div>
</div>
<h3>Qué valor tienen hoy esas normas</h3>
<div class="dos"><div>
<p>Desde la {L(SRC["acordada"],"acordada de 1930")} los tribunales aceptaron que los actos de un gobierno de facto valían por razones de continuidad y seguridad jurídica. A partir de 1984 la Corte Suprema revisó esa doctrina en una {L(SRC["aramayo"],"línea de fallos que empieza con «Aramayo» y «Dufourq»")}: la validez de esas normas quedó sujeta a que las autoridades constitucionales las reconocieran, de manera expresa o tácita. El Congreso sancionó ese año la {L(SRC["l23062"],"ley 23.062")}, que negó validez a actos de autoridades surgidas de una rebelión, y la reforma de 1994 incorporó el artículo 36: la Constitución mantiene su imperio aunque se interrumpa su observancia.</p>
<p>En la práctica, una ordenanza de facto que nadie derogó sigue aplicándose mientras el Concejo no diga otra cosa. Eso es lo que muestra el inventario.</p>
</div><div>
<p><b>Lo que hizo el Concejo de Giles desde 1983.</b> No hubo una ordenanza general de ratificación o de derogación en bloque: al menos, el Digesto no la tiene. El Concejo trató las normas heredadas una por una y de cuatro maneras:</p>
<ul><li><b>Las modificó</b> como a cualquier ordenanza propia: {D(103,1984)}, {D(117,1984)}, {D(52,1990)}.</li>
<li><b>Las derogó</b>: {D(114,1984)}, {D(38,1990)}, {D(652,2001)}.</li>
<li><b>Las convalidó</b> de manera expresa: {D(160,1985)}, sobre tres decretos de 1982.</li>
<li><b>Las siguió aplicando</b> sin pronunciarse: la 21/80 sobre legajos de obra, la 12/79 de zonificación durante veintidós años, la 8/82 hasta hoy.</li></ul>
</div></div>
<p class="act">Esta síntesis es informativa y no reemplaza un dictamen jurídico sobre la vigencia de una norma en particular.</p>
</section>

<section class="sec" id="periodos"><h2>Los seis períodos</h2>
{''.join(periodo(p) for p in PER)}
</section>

<section class="sec" id="grises"><h2>Designados fuera de los golpes</h2>
<p>No todo comisionado llegó con un golpe militar. La nómina registra cuatro momentos en que el municipio estuvo a cargo de alguien designado mientras el país tenía gobierno constitucional, casi siempre porque la Provincia estaba intervenida o porque la normalización municipal se demoró.</p>
<div class="tw"><table class="au"><thead><tr><th scope="col">Años</th><th scope="col">Quiénes</th><th scope="col">Circunstancia</th></tr></thead><tbody>{filas_g}</tbody></table></div>
</section>

<section class="sec" id="normas"><h2>Inventario de normas municipales</h2>
<p>Decretos, decretos-ordenanza y ordenanzas dictados por comisionados e intendentes designados. «Texto conservado» indica que el Digesto tiene el texto; «Sólo citada», que se la conoce porque una ordenanza posterior la nombra.</p>
<div class="fl" id="fl"><label>Buscar<input type="search" id="fq" placeholder="tránsito, cementerio, 21/80…"></label>
<label>Período<select id="fp"><option value="">Todos</option>{''.join(f'<option value="{p["id"]}">{p["t"]}</option>' for p in PER)}</select></label>
<label>Qué pasó después<select id="fe"><option value="">Todo</option>{''.join(f'<option value="{k}">{v}</option>' for k, v in EST.items())}</select></label>
<label>Fuente<select id="ff"><option value="">Todas</option><option value="texto">Texto conservado</option><option value="cita">Sólo citada</option></select></label></div>
<p class="cu" id="cu" aria-live="polite"></p>
<div class="tw"><table class="au nm" id="tn"><thead><tr><th scope="col">Período</th><th scope="col">Norma</th><th scope="col">De qué trata</th><th scope="col">Qué pasó después</th><th scope="col">Fuente</th></tr></thead><tbody>{filas_n}</tbody></table></div>
<p class="act">Las ordenanzas 26/73 (numeración de calles) y 37/73 (taxis) no se incluyen: la primera lleva la firma del presidente del Concejo, de modo que es posterior al 25 de mayo de 1973; la segunda tiene número más alto.</p>
</section>

<section class="sec" id="provincia"><h2>Normas provinciales de esos años que siguen rigiendo en Giles</h2>
<p>Buena parte del derecho municipal que hoy se aplica fue dictado por interventores y gobernadores de facto, y el Concejo lo cita de manera corriente. Estas son las que más aparecen en el Digesto.</p>
<div class="tw"><table class="au"><thead><tr><th scope="col">Norma</th><th scope="col">Período</th><th scope="col">Uso en Giles</th></tr></thead><tbody>{filas_p}</tbody></table></div>
</section>

<section class="sec" id="faltan"><h2>Dónde buscar lo que falta</h2>
<div class="dos"><div><ul>
<li><b>Archivo de la Municipalidad.</b> Libros de registro de decretos y de ordenanzas de la Secretaría de Gobierno. Las ordenanzas de 1981-1983 citan un «Libro 1 de ordenanzas municipales» con folios; el decreto-ordenanza de 1963, un «Libro 9».</li>
<li><b>Archivo Histórico de la Provincia.</b> Expedientes del Ministerio de Gobierno y de la Secretaría de Asuntos Municipales: los actos que requerían autorización provincial dejaron copia allí.</li>
<li><b>Boletín Oficial de la Provincia.</b> Designación y cese de comisionados e intendentes, y texto de las ordenanzas generales.</li></ul></div><div><ul>
<li><b>Tribunal de Cuentas.</b> Rendiciones anuales, con la nómina de funcionarios responsables.</li>
<li><b>Prensa local.</b> «La Libertad» se publica desde 1945 y cubre cinco de los seis períodos; los edictos y decretos solían publicarse en sus páginas.</li>
<li><b>La nómina original.</b> Tiene una columna de secretarios que todavía no está cargada completa.</li></ul></div></div>
</section>

<section class="sec" id="preguntas"><h2>Preguntas que deja abiertas</h2>
<div class="dos"><div>
<p>La palabra «de facto» junta cosas distintas. Un comisionado de 1943 que no podía más que administrar no es lo mismo que un intendente de 1976 que zonificaba el partido. Tampoco es igual un golpe que abre un ciclo de participación popular que otro que la proscribe. ¿Sirve una sola categoría para ordenarlos, o tapa más de lo que muestra?</p>
<p>La lista de nombres dice algo que la ley no dice: Belgrado amanece comisionado en el mismo escritorio donde era intendente; cuatro secretarios terminan sentados en el sillón. La ruptura institucional convive con una continuidad de personas. ¿Quién gobernaba, entonces, el municipio?</p>
</div><div>
<p>Una ordenanza de 1982 sobre viviendas económicas se sigue aplicando y nadie la discute, porque resuelve un problema real. ¿La vuelve legítima su utilidad, o hace falta que un Concejo elegido la haga suya? El Concejo de Giles nunca se lo preguntó en general: fue resolviendo caso por caso.</p>
<p>Y lo que no dejó rastro: de cuatro períodos no hay una sola norma identificada. ¿No se dictaron, se perdieron, o simplemente nadie volvió a necesitarlas?</p>
</div></div></section>

<section class="sec nota" id="fuentes"><h2>Fuentes</h2>
<p><b>Autoridades.</b> Nómina «Autoridades municipales. Intendentes desde 1886 a la fecha», archivo del H.C.D. Las fechas se transcriben como figuran; las inconsistencias se anotan en cada caso.</p>
<p><b>Normas municipales.</b> Textos del Digesto Municipal (serie previa a 1984) y citas en ordenanzas, resoluciones y decretos del H.C.D. de 1983 a 2026.</p>
<p><b>Régimen legal.</b> {L(SRC["acordada"],"Acordada de la Corte Suprema del 10 de septiembre de 1930")}; {L(SRC["d4247"],"decreto provincial 4247/43")}; {L(SRC["junta56"],"Diario de sesiones de la Junta Consultiva, 21 de febrero de 1956")}; {L(SRC["lom"],"decreto-ley 6769/58")}; {L(SRC["dl6869"],"decreto-ley 6869/63")}; {L(SRC["l7443"],"ley 7443")}; decretos-leyes {L(SRC["dl8613"],"8613/76")}, {L(SRC["dl8851"],"8851/77")} y {L(SRC["dl9448"],"9448/79")}; {L(SRC["l23062"],"ley nacional 23.062")}.</p>
<p><b>Estudios.</b> {L(SRC["cortabarria"],"Jorge J. Cortabarría, «El régimen municipal bonaerense de 1891 a 1955»")}; {L(SRC["salomon"],"Alejandra Salomón, «Los comisionados municipales: figuras cooptativas del gobierno peronista bonaerense (1945-1948)»")}; {L(SRC["rodriguez"],"Laura G. Rodríguez, «Descentralización municipal, intendentes y fuerzas vivas durante el Proceso (1976-1983)»")}.</p>
</section>
<footer>Períodos de facto 1930-1983 · Digesto Gilense · San Andrés de Giles · Actualizado el {HOY_TXT}</footer>
</div><script>{JS}</script></body></html>'''
(RAIZ / 'periodos-de-facto.html').write_text(doc, encoding='utf-8')
print(f'periodos-de-facto.html {len(doc)//1024} KB · {len(PER)} períodos · {npers} personas · {len(N)} normas ({ntexto} con texto) · {ndes/365.25:.1f} años con designados')

# ---------- capa para index.html: etiqueta las ordenanzas de facto que el Digesto tiene con texto ----------
import re
AN = {'1 jul':0}
claves = []
for (p, tipo, num, fe, desc, e, rastro, fu) in N:
    if fu == 'texto' and tipo == 'Ordenanza':
        claves.append([int(num), int(re.search(r'(19\d\d)', fe).group(1)), [x['t'] for x in PER if x['id'] == p][0], [x['aut'][-1][0] for x in PER if x['id'] == p][0]])
capa = (RAIZ / 'herramientas/facto/capa_index.js').read_text(encoding='utf-8')
(RAIZ / 'digesto-facto.js').write_text('/* Digesto Gilense — etiqueta de las normas dictadas en períodos de facto. Lo genera herramientas/facto/armar.py */\n'
    'window.__DIGESTO_FACTO=' + json.dumps({'url': 'periodos-de-facto.html', 'ord': claves}, ensure_ascii=False) + ';\n' + capa, encoding='utf-8')
print('digesto-facto.js ·', len(claves), 'ordenanzas etiquetadas')
