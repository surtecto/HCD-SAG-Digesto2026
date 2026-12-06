/* Digesto Gilense — panorama del período en la pestaña Novedades:
   a qué se dedicó el Concejo, nubes de palabras y comparación con los diarios locales.
   Lee window.__DIGESTO_NOVEDADES y window.__DIGESTO_PRENSA. Se conecta con herramientas/aplicar_panorama_index.py */
(function(){
'use strict';
var N=window.__DIGESTO_NOVEDADES, PR=window.__DIGESTO_PRENSA||{notas:[],medios:{}};
var root=document.getElementById('nov-root'); if(!root||!N||!N.list) return;

var esc=function(s){ return String(s==null?'':s).replace(/[&<>"]/g,function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); };
var norm=function(s){ return String(s||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,''); };
var MES=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
var fd=function(iso){ var p=iso.split('-'); return (+p[2])+' de '+MES[+p[1]-1]; };
var fc=function(iso){ var p=iso.split('-'); return (+p[2])+'/'+(+p[1]); };
var iso=function(d){ return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'); };
var HOY=new Date(); HOY.setHours(0,0,0,0);
var TN={ord:'Ordenanza',res:'Resolución',com:'Comunicación'}, TA={ord:'Ord.',res:'Res.',com:'Com.'};
var PESO={ord:3,res:2,com:1};

/* ---------- temas: una misma lista de palabras clave para normas y titulares ---------- */
var TEMAS=[
 ['transito','Tránsito y seguridad vial',/transit|\bvial|\bmoto|velocidad|reductor|picadas?\b|escapes?\b|semaforo|estacionam|peatonal|siniestr|atropell|alcoholiz|movilidad personal|limonta|camioner|senaletica|controles/g],
 ['seguridad','Seguridad y justicia',/\brobo|robar|robad|deten[ie]|detuv|polic|delito|armad|captura|juicio|insegur|vandal|secuestr|justicia|excarcel|explosivo|\bseguridad\b(?! vial)/g],
 ['salud','Salud y cuidados',/hospital|\bsalud|sanitar|medic|ioma|quirofano|castracion|lazo rosa|octubre rosa|discapacidad|inclusi|lactea|apuestas|adiccion|violencia contra/g],
 ['servicios','Obras y servicios públicos',/agua corriente|\bagua\b|cloaca|luminaria|alumbrado|residuo|basura|paviment|bache|\bobras?\b|cablead|tendido|antena|\bluz\b|tarifa|boleto|colectivo|terminal|peaje|telecomunic|limpieza/g],
 ['campo','Caminos rurales, campo y clima',/caminos? rural|red vial|\brural|productor|chacinad|agropec|hidric|el nino|inundac|lluvia|clima|temperatura|tormenta|verano|calor/g],
 ['territorio','Ciudad, tierra y espacios públicos',/loteo|subdivision|urbanistic|fraccionam|\bpredio|parque industrial|zonific|frigorifico|\bplaza|imposicion del nombre|imponer el nombre|\bnombre\b.*\b(calle|barrio|plaza|centro)|reserva natural|espacio publico/g],
 ['politica','Política e instituciones',/intendente|gesualdi|ejecutivo|concej|\bhcd\b|ediles|bloque|repudio|conferencia de prensa|presupuesto|reeleccion|kicillof|\bucr\b|libertad avanza|medios de comunicacion|junta electoral|municipio alquila|contrato/g],
 ['educacion','Educación y juventud',/escuela|educa|docente|alumn|estudiant|universi|\bclases\b|joven|juventud|adolescen|biblioteca|\bcec\b/g],
 ['cultura','Cultura, fiestas e identidad',/fiesta|aniversario|220 anos|cultura|teatr|pintur|pintor|mural|music|cine\b|cortometraje|tradicion|parroquia|\bpapa\b|\bmisa|navidad|historia|\blibro|museo|patronal|escultor|desfile|artista|rock|cantar|disco\b|soberania|capilla/g],
 ['deporte','Deporte',/deport|futbol|\bliga\b|basquet|diclo|fronton|atlet|hockey|padel|golf|carrera|natacion|karting|ciclis|taekwondo|campeon|sotomayor|torneo|patin|pelota|primera c|corre\b|cross|across|utmb|master/g],
 ['economia','Economía y comercio',/comerci|banco|negocio|vender|empleo|sueldo|aumento|precio|industria|polirrubro|\bia\b/g],
 ['reconoc','Reconocimientos y declaraciones',/reconocimiento|interes legislativo|beneplacito|homenaje|adhesion|adherir/g]
];
var TNOM={otros:'Otros asuntos'}; TEMAS.forEach(function(t){ TNOM[t[0]]=t[1]; });
function tema(txt){ var s=norm(txt), best='otros', bn=0;
  TEMAS.forEach(function(t){ var m=s.match(t[2]); var n=m?m.length:0; if(n>bn){ bn=n; best=t[0]; } });
  return best; }

/* ---------- palabras ---------- */
var STOP={}; ('a al algo algun alguna algunas alguno algunos ante antes aqui asi aun aunque bajo bien cada casi como con contra cual cuales cuando cuanto de del desde donde dos durante el ella ellas ellos en entre era eran es esa esas ese eso esos esta estan estas este esto estos fue fueron ha habia han hasta hay la las le les lo los mas me mi mientras muy ni no nos nuestra nuestras nuestro nuestros o otra otras otro otros para pero poco por porque que quien quienes se sea sean segun ser si sido sin sino sobre son su sus tal tambien tanto te tiene tienen toda todas todo todos tras tres un una unas uno unos ya y e u '+
 'ano anos dia dias mes meses hoy ayer lunes martes miercoles jueves viernes sabado domingo enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre proximo proxima proximos nuevo nueva nuevos nuevas gran primer primera segunda tercer ultima ultimo ultimos vez veces parte lugar caso forma manera modo fin cabo traves respecto mediante mismo misma mismos mismas dicho dicha dichas cuyo cuya tales ademas asimismo siendo sera seran podra podran debera deberan debe deben puede pueden hace hacer hizo tener tuvo haber sido estar esta dar dio ver '+
 'visto considerando articulo articulos art inciso ordenanza ordenanzas resolucion resoluciones comunicacion comunicaciones decreto proyecto concejo deliberante honorable sanciona sancionada sanciono sancionar presente presentes departamento ejecutivo municipal municipales municipalidad municipio partido san andres giles gilense gilenses sesion ordinaria dada comuniquese registrese archivese publiquese cumplido fuerza siguiente siguientes bloque presidente presidenta secretario secretaria firmado expediente nota fecha numero nro solicitar solicita solicitud expresar expresa declarar declarase declarese establecese establecer dispone disponer dispongase autorizase autorizar creacion crease crear crea facultase encomendar remitir remitase informe informes informar informacion pedido reiteracion mencionado mencionada referido referida correspondiente correspondientes objeto efectos conforme acuerdo marco caracter carácter necesidad necesario necesaria importancia importante tiene cuenta virtud atento vigente vigentes provincia buenos aires nacional provincial ciudad localidad vecinos vecino vecina comunidad sr sra dr dra don tambien llega llegan sera tras asi estara sigue vuelve vuelven hcdsadegiles hotmail gmail correo mail piso martin telefono cuatro cinco corresponde crecaion').split(/\s+/).forEach(function(w){ STOP[norm(w)]=1; });
function palabras(txt){ return String(txt||'').toLowerCase().replace(/[^a-záéíóúüñ\s]/g,' ').split(/\s+/).filter(function(w){ return w.length>3&&!STOP[norm(w)]; }); }
function sumar(mapa,txt,peso,tope){ var loc={}; palabras(txt).forEach(function(w){ var k=norm(w); loc[k]=loc[k]||{n:0,f:{}}; loc[k].n++; loc[k].f[w]=(loc[k].f[w]||0)+1; });
  Object.keys(loc).forEach(function(k){ var o=mapa[k]=mapa[k]||{v:0,f:{}}; o.v+=peso*Math.min(loc[k].n,tope||1); Object.keys(loc[k].f).forEach(function(f){ o.f[f]=(o.f[f]||0)+loc[k].f[f]; }); }); }
function lista(mapa,max){
  Object.keys(mapa).forEach(function(k){ var s=k.replace(/(es|s)$/,''); [k.slice(0,-1),k.slice(0,-2)].forEach(function(c){ if(/s$/.test(k)&&c.length>3&&mapa[c]&&mapa[k]&&c!==k){ mapa[c].v+=mapa[k].v; Object.keys(mapa[k].f).forEach(function(f){ if(!mapa[c].f[f]) mapa[c].f[f]=0.5; }); delete mapa[k]; } }); });
  return Object.keys(mapa).map(function(k){ var f=mapa[k].f, w=Object.keys(f).sort(function(a,b){ return f[b]-f[a]||a.length-b.length; })[0]; return {k:k,w:w,v:mapa[k].v}; })
    .sort(function(a,b){ return b.v-a.v||a.k.localeCompare(b.k); }).slice(0,max); }

/* ---------- período ---------- */
var PER=[['mes','Último mes',31],['tri','Tres meses',92],['anio','Año '+HOY.getFullYear(),0]];
var SEL='mes', ABIERTO=null;
function rango(k){ var p=PER.filter(function(x){ return x[0]===k; })[0]; var d=new Date(HOY);
  if(p[2]) d.setDate(d.getDate()-p[2]); else d=new Date(HOY.getFullYear(),0,1);
  return [iso(d),iso(HOY)]; }

function calcular(k){
  var r=rango(k), a=r[0], b=r[1];
  var normas=N.list.filter(function(e){ return e.fs&&e.fs>=a&&e.fs<=b; });
  var notas=(PR.notas||[]).filter(function(n){ return n.f>=a&&n.f<=b; });
  var T={}; var alta=function(id){ return T[id]=T[id]||{id:id,nom:TNOM[id],ph:0,nh:0,np:0,normas:[],notas:[]}; };
  var totH=0;
  normas.forEach(function(e){ var t=alta(tema(e.a+' '+(/Requiere lectura/.test(e.c)?'':e.c))); var p=PESO[e.t]||1; t.ph+=p; t.nh++; t.normas.push(e); totH+=p; });
  notas.forEach(function(n){ var t=alta(tema(n.t)); t.np++; t.notas.push(n); });
  var filas=Object.keys(T).map(function(id){ var t=T[id]; t.sh=totH?t.ph/totH*100:0; t.sp=notas.length?t.np/notas.length*100:0; return t; })
    .sort(function(x,y){ return (x.id==='otros')-(y.id==='otros')||Math.max(y.sh,y.sp)-Math.max(x.sh,x.sp); });
  var mh={}, mp={};
  normas.forEach(function(e){ var p=PESO[e.t]||1; sumar(mh,e.a,4*p,1); sumar(mh,String(e.texto||'').slice(0,6000),0.5*p,3); });
  notas.forEach(function(n){ sumar(mp,n.t,1,1); });
  var wh=lista(mh,40), wp=lista(mp,40), enP={}, enH={};
  wp.forEach(function(w){ enP[w.k]=1; }); wh.forEach(function(w){ enH[w.k]=1; });
  wh.forEach(function(w){ w.c=!!enP[w.k]; }); wp.forEach(function(w){ w.c=!!enH[w.k]; });
  var ses={}; normas.forEach(function(e){ if(!e.fs_aprox) ses[e.fs]=1; });
  var sobre=notas.filter(function(n){ return /concej|\bhcd\b|ordenanza|ediles/.test(norm(n.t)); });
  return {a:a,b:b,normas:normas,notas:notas,filas:filas,wh:wh,wp:wp,ses:Object.keys(ses).sort(),sobre:sobre,
    cu:{ord:normas.filter(function(e){ return e.t==='ord'; }).length,res:normas.filter(function(e){ return e.t==='res'; }).length,com:normas.filter(function(e){ return e.t==='com'; }).length}};
}

/* ---------- nube ---------- */
function nube(el,ws){
  var W=el.clientWidth; if(!W){ return; }
  if(el.dataset.w===String(W)&&el.dataset.n===String(ws.length)&&el.firstChild) return;
  el.dataset.w=W; el.dataset.n=ws.length; el.innerHTML='';
  if(!ws.length){ el.innerHTML='<p class="pano-nada">Sin texto en este período.</p>'; el.style.height='auto'; return; }
  var H=Math.round(Math.max(210,Math.min(330,W*0.62))); el.style.height=H+'px';
  var fam=getComputedStyle(el).fontFamily, cv=nube.cv||(nube.cv=document.createElement('canvas')), cx=cv.getContext('2d');
  var mx=ws[0].v, mn=ws[ws.length-1].v, fmax=W<380?30:W<560?36:44, fmin=11.5;
  var puestos=[];
  ws.forEach(function(w,i){
    var t=mx===mn?0.5:(Math.sqrt(w.v)-Math.sqrt(mn))/(Math.sqrt(mx)-Math.sqrt(mn));
    var fs=Math.round((fmin+(fmax-fmin)*Math.pow(t,1.15))*10)/10, peso=t>0.45?700:t>0.18?600:500;
    cx.font=peso+' '+fs+'px '+fam; var tw=cx.measureText(w.w).width+6, th=fs*1.12+2;
    if(tw>W-4) return;
    var ang=i*2.4, paso=0, ok=false, x=0, y=0;
    while(paso<1400&&!ok){ var rad=0.4*paso; var a=ang+paso*0.33;
      x=W/2+rad*Math.cos(a)*(W/H)-tw/2; y=H/2+rad*Math.sin(a)-th/2; paso++;
      if(x<1||y<1||x+tw>W-1||y+th>H-1) continue;
      ok=true; for(var j=0;j<puestos.length;j++){ var p=puestos[j]; if(x<p.x+p.w&&x+tw>p.x&&y<p.y+p.h&&y+th>p.y){ ok=false; break; } } }
    if(!ok) return;
    puestos.push({x:x,y:y,w:tw,h:th});
    var s=document.createElement('span'); s.textContent=w.w; s.className=w.c?'c':'';
    s.style.cssText='left:'+(x+3).toFixed(1)+'px;top:'+y.toFixed(1)+'px;font-size:'+fs+'px;font-weight:'+peso+';opacity:'+(w.c?1:(0.58+0.42*t)).toFixed(2);
    s.title=w.w+(w.c?' · aparece en las dos nubes':''); el.appendChild(s);
  });
}

/* ---------- pintado ---------- */
var caja=document.createElement('section'); caja.className='pano viz'; caja.setAttribute('aria-label','Panorama del período');
function pct(v){ return v>=9.5?Math.round(v)+'%':v>0?(Math.round(v*10)/10).toString().replace('.',',')+'%':'—'; }
function medioTag(m){ var x=(PR.medios||{})[m]; return x?x.nombre:m; }
function liNorma(e){ return '<li><button type="button" data-ab="'+e.t+'|'+e.n+'|'+e.y+'"><b>'+TA[e.t]+' '+e.n+'/'+String(e.y).slice(2)+'</b> '+esc(e.a)+'</button></li>'; }
function liNota(n){ return '<li>'+(n.u?'<a href="'+esc(n.u)+'" target="_blank" rel="noopener">'+esc(n.t)+'</a>':esc(n.t))+' <small>'+esc(medioTag(n.m))+' · '+fc(n.f)+'</small></li>'; }

function decretos(){ var d=PR.decretos; if(!d||!d.n) return '';
  var mx=d.temas[0][1], fi=function(x){ var p=x.split('-'); return (+p[2])+'/'+(+p[1])+'/'+p[0]; };
  return '<div class="pano-d"><h4>Mientras tanto, el Departamento Ejecutivo</h4>'+
    '<p>El último Boletín Oficial Municipal incorporado es el '+d.boletin+'º, publicado el '+esc(d.publicado)+'. Trae '+d.n+' decretos'+(d.desde?' firmados entre el '+fi(d.desde)+' y el '+fi(d.hasta):'')+
    (d.n_generales?'; '+d.n_generales+' son de alcance general (promulgaciones, reglamentos, régimen fiscal)':'')+'. '+
    'Los decretos se publican con varios meses de demora, por eso no entran en la comparación con los diarios del período. <a href="decretos.html">Ver el Digesto de Decretos →</a></p>'+
    '<div class="pano-dt">'+d.temas.slice(0,8).map(function(t){ return '<div><span>'+esc(t[0])+'</span><i style="width:'+(t[1]/mx*100).toFixed(1)+'%"></i><em>'+t[1]+'</em></div>'; }).join('')+'</div></div>'; }
function sello(){ var h=N.hcd&&N.hcd.consulta, f=function(x){ var p=x.slice(0,10).split('-'); return (+p[2])+'/'+(+p[1])+'/'+p[0]; };
  return '<p class="pano-act">Se actualiza solo, todos los días, junto con las novedades. Normas: última incorporación desde el sitio del H.C.D., el '+(h&&h.fecha?f(h.fecha):'—')+
    ' · Diarios: leídos el '+(PR.generado?f(PR.generado):'—')+(PR.decretos&&PR.decretos.consulta&&PR.decretos.consulta.fecha?' · Boletín Oficial: consultado el '+f(PR.decretos.consulta.fecha):'')+'</p>'; }
function pintar(){
  var c=calcular(SEL), nn=c.normas.length, np=c.notas.length;
  var mx=Math.max.apply(null,c.filas.map(function(f){ return Math.max(f.sh,f.sp); }).concat([1]));
  var topH=c.filas.filter(function(f){ return f.id!=='otros'&&f.ph; }).sort(function(x,y){ return y.sh-x.sh; })[0];
  var topP=c.filas.filter(function(f){ return f.id!=='otros'&&f.np; }).sort(function(x,y){ return y.sp-x.sp; })[0];
  var ambos=c.filas.filter(function(f){ return f.id!=='otros'&&f.sh>=8&&f.sp>=8; }),
      soloH=c.filas.filter(function(f){ return f.id!=='otros'&&f.sh>=8&&f.sp<4; }),
      soloP=c.filas.filter(function(f){ return f.id!=='otros'&&f.sp>=8&&f.sh<4; });
  var pl=function(n,s,p){ return n+' '+(n===1?s:p); };
  var resumen=nn?('Entre el '+fd(c.a)+' y el '+fd(c.b)+' el Concejo aprobó '+pl(nn,'norma','normas')+' en '+pl(c.ses.length,'sesión','sesiones')+
      ': '+[c.cu.ord&&pl(c.cu.ord,'ordenanza','ordenanzas'),c.cu.res&&pl(c.cu.res,'resolución','resoluciones'),c.cu.com&&pl(c.cu.com,'comunicación','comunicaciones')].filter(Boolean).join(', ')+'.'+
      (topH?' El mayor peso estuvo en <b>'+esc(topH.nom.toLowerCase())+'</b> ('+pct(topH.sh)+').':''))
    :'El sitio del Concejo no publicó normas aprobadas entre el '+fd(c.a)+' y el '+fd(c.b)+'.';
  if(np) resumen+=' En el mismo lapso los diarios locales publicaron '+pl(np,'titular','titulares')+(topP?'; el tema más cubierto fue <b>'+esc(topP.nom.toLowerCase())+'</b> ('+pct(topP.sp)+')':'')+
      (c.sobre.length?', y '+pl(c.sobre.length,'titular nombra','titulares nombran')+' al Concejo o a sus ordenanzas':'')+'.';

  var filas=c.filas.map(function(f){ var ab=ABIERTO===f.id;
    return '<div class="pano-f'+(ab?' ab':'')+'"><button type="button" class="pano-fr" data-tema="'+f.id+'" aria-expanded="'+ab+'">'+
      '<span class="bh"><em>'+(f.nh?pct(f.sh):'')+'</em><i style="width:'+(f.sh/mx*100).toFixed(1)+'%"></i></span>'+
      '<span class="tn">'+esc(f.nom)+'</span>'+
      '<span class="bp"><i style="width:'+(f.sp/mx*100).toFixed(1)+'%"></i><em>'+(f.np?pct(f.sp):'')+'</em></span></button>'+
      (ab?'<div class="pano-fd"><div><h5>En el recinto · '+pl(f.nh,'norma','normas')+'</h5>'+(f.nh?'<ul>'+f.normas.sort(function(x,y){ return PESO[y.t]-PESO[x.t]; }).slice(0,8).map(liNorma).join('')+'</ul>':'<p>Ninguna norma del período trata este tema.</p>')+'</div>'+
        '<div><h5>En los diarios · '+pl(f.np,'titular','titulares')+'</h5>'+(f.np?'<ul>'+f.notas.slice(0,8).map(liNota).join('')+'</ul>'+(f.np>8?'<p>y '+(f.np-8)+' más.</p>':''):'<p>Ningún titular del período trata este tema.</p>')+'</div></div>':'')+'</div>'; }).join('');

  var chips=function(l,cl){ return l.length?l.map(function(f){ return '<button type="button" class="pano-ch '+cl+'" data-tema="'+f.id+'" data-ir="1">'+esc(f.nom)+'</button>'; }).join(''):'<span class="pano-nada">Ninguno en este período.</span>'; };
  var md=PR.medios||{}, cob=Object.keys(md).map(function(k){ var m=md[k]; return m.n?('<a href="'+esc(m.sitio)+'" target="_blank" rel="noopener">'+esc(m.nombre)+'</a> ('+m.n+' titulares, del '+fc(m.desde)+' al '+fc(m.hasta)+')')
      :('<a href="'+esc(m.sitio)+'" target="_blank" rel="noopener">'+esc(m.nombre)+'</a> (edición quincenal en PDF: todavía sin lectura automática)'); }).join(' · ');

  caja.innerHTML=
   '<header class="pano-h"><div><div class="k">Panorama del período</div><h3>A qué se dedicó el Concejo, y de qué hablaron los diarios</h3></div>'+
     '<div class="pano-per" role="group" aria-label="Período">'+PER.map(function(p){ return '<button type="button" data-per="'+p[0]+'" aria-pressed="'+(SEL===p[0])+'">'+p[1]+'</button>'; }).join('')+'</div></header>'+
   '<p class="pano-res">'+resumen+'</p>'+
   sello()+
   '<div class="pano-st">'+[[c.ses.length,c.ses.length===1?'Sesión con normas publicadas':'Sesiones con normas publicadas'],[c.cu.ord,'Ordenanzas'],[c.cu.res,'Resoluciones'],[c.cu.com,'Comunicaciones'],[np,'Titulares de los diarios'],[c.sobre.length,'Titulares que nombran al Concejo']]
      .map(function(x,i){ return '<div class="'+(i>3?'p':'h')+'"><b>'+x[0]+'</b><span>'+x[1]+'</span></div>'; }).join('')+'</div>'+
   '<div class="pano-g"><div class="pano-gh"><span class="lh"><i></i>Concejo: peso de lo aprobado</span><span class="lt">Tema</span><span class="lp">Diarios: titulares<i></i></span></div>'+
     (c.filas.length?filas:'<p class="pano-nada">Sin datos para comparar en este período.</p>')+
     '<p class="pano-ay">Tocá un tema para ver las normas y los titulares que lo componen.</p></div>'+
   '<div class="pano-n"><figure><figcaption><i class="h"></i>Las palabras del Concejo</figcaption><div class="pano-nube h" data-nube="h"></div></figure>'+
     '<figure><figcaption><i class="p"></i>Las palabras de los diarios</figcaption><div class="pano-nube p" data-nube="p"></div></figure></div>'+
   '<p class="pano-ay">El tamaño indica cuánto pesa cada palabra en el período. Las subrayadas aparecen en las dos nubes.</p>'+
   '<div class="pano-c"><div><h4>En la agenda de los dos</h4><div>'+chips(ambos,'a')+'</div></div>'+
     '<div><h4>Pesa en el recinto, casi no en los diarios</h4><div>'+chips(soloH,'h')+'</div></div>'+
     '<div><h4>Pesa en los diarios, casi no en el recinto</h4><div>'+chips(soloP,'p')+'</div></div></div>'+
   (c.sobre.length?'<div class="pano-s"><h4>El Concejo en los titulares</h4><ul>'+c.sobre.slice(0,7).map(liNota).join('')+'</ul></div>':'')+
   decretos()+
   '<div class="pano-m"><p><b>Qué no dice este gráfico.</b> Un titular no mide la importancia de un asunto, y el Concejo aparece acá sólo por lo que aprobó y publicó, '+
     'no por lo que debatió, giró a comisión o dejó sin tratar. La distancia entre las dos columnas admite más de una lectura: temas que la conversación pública instala '+
     'y que todavía no se volvieron norma, y normas que ordenan la vida del partido sin llegar a ser noticia.</p>'+
     '<p><b>Cómo se arma.</b> Cada norma y cada titular se asigna a un tema por las palabras de su título. Del lado del Concejo una ordenanza cuenta tres, '+
     'una resolución dos y una comunicación uno; del lado de los diarios cada titular cuenta uno. Las nubes del Concejo usan títulos y textos de las normas; las de los diarios, sólo titulares. '+
     'El sitio del Concejo publica lo aprobado con algunos días de demora, de modo que la última sesión puede faltar. Diarios relevados: '+cob+'.</p></div>';

  var m={h:c.wh,p:c.wp};
  Array.prototype.forEach.call(caja.querySelectorAll('[data-nube]'),function(el){ el.__ws=m[el.dataset.nube]; nube(el,el.__ws); if(RO) RO.observe(el); });
}
var RO=window.ResizeObserver?new ResizeObserver(function(es){ es.forEach(function(e){ if(e.target.__ws) nube(e.target,e.target.__ws); }); }):null;

caja.addEventListener('click',function(ev){
  var p=ev.target.closest('[data-per]'); if(p){ SEL=p.dataset.per; ABIERTO=null; pintar(); return; }
  var t=ev.target.closest('[data-tema]'); if(t){ var id=t.dataset.tema; ABIERTO=(ABIERTO===id&&!t.dataset.ir)?null:id; pintar();
    if(t.dataset.ir){ var f=caja.querySelector('.pano-f.ab'); if(f) f.scrollIntoView({block:'center',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'}); } }
});

/* ---------- estilos ---------- */
var css=document.createElement('style'); css.id='pano-css'; css.textContent=
'.pano{margin:0 0 34px;padding:20px 22px 18px;border:1px solid var(--rule);background:var(--surface);--h:var(--s1);--p:var(--s2)}'+
'.pano-h{display:flex;gap:16px;align-items:flex-end;justify-content:space-between;flex-wrap:wrap;margin-bottom:10px}'+
'.pano-h .k{font:700 11px var(--sans);letter-spacing:.16em;text-transform:uppercase;color:var(--seal)}'+
'.pano-h h3{font-family:var(--serif);font-size:clamp(20px,2.5vw,27px);font-weight:500;line-height:1.15;margin:5px 0 0;text-wrap:balance}'+
'.pano-per{display:inline-flex;border:1px solid var(--rule)}'+
'.pano-per button{all:unset;cursor:pointer;font:600 12px var(--sans);padding:7px 12px;color:var(--ink-2);border-right:1px solid var(--rule)}'+
'.pano-per button:last-child{border-right:0}.pano-per button[aria-pressed="true"]{background:var(--ink);color:var(--surface)}'+
'.pano button:focus-visible,.pano a:focus-visible{outline:2px solid var(--seal);outline-offset:2px}'+
'.pano-res{font-family:var(--serif);font-size:15.5px;line-height:1.6;color:var(--ink-2);margin:0 0 16px;max-width:86ch}.pano-res b{color:var(--ink);font-weight:600}'+
'.pano-st{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));border-top:1px solid var(--rule);border-bottom:1px solid var(--rule);margin-bottom:20px}'+
'.pano-st div{padding:11px 12px 10px;border-right:1px solid var(--rule-2)}.pano-st div:last-child{border-right:0}'+
'.pano-st b{display:block;font-family:var(--serif);font-size:27px;font-weight:600;line-height:1;font-variant-numeric:tabular-nums;color:var(--h)}.pano-st .p b{color:var(--p)}'+
'.pano-st span{display:block;font:600 10px/1.3 var(--sans);letter-spacing:.06em;text-transform:uppercase;color:var(--ink-3);margin-top:5px}'+
'.pano-fr{all:unset}.pano-gh,.pano-fr{display:grid;grid-template-columns:minmax(0,1fr) minmax(120px,210px) minmax(0,1fr);gap:10px;align-items:center}'+
'.pano-gh{font:700 10.5px var(--sans);letter-spacing:.07em;text-transform:uppercase;color:var(--ink-3);padding-bottom:7px;border-bottom:1px solid var(--rule)}'+
'.pano-gh .lh{text-align:right}.pano-gh .lt{text-align:center}.pano-gh i{display:inline-block;width:9px;height:9px;margin:0 6px;vertical-align:-1px}'+
'.pano-gh .lh i{background:var(--h)}.pano-gh .lp i{background:var(--p)}'+
'.pano-f{border-bottom:1px solid var(--rule-2)}'+
'.pano-fr{box-sizing:border-box;width:100%;cursor:pointer;padding:6px 0;min-height:34px}.pano-fr:hover,.pano-f.ab .pano-fr{background:var(--surface-2)}'+
'.pano-fr .tn{font:600 13px/1.25 var(--sans);text-align:center;color:var(--ink);text-wrap:balance}'+
'.pano-fr .bh,.pano-fr .bp{display:flex;align-items:center;gap:7px;min-width:0}.pano-fr .bh{justify-content:flex-end}'+
'.pano-fr i{display:block;height:15px;min-width:0;background:var(--h);border-radius:2px 0 0 2px}.pano-fr .bp i{background:var(--p);border-radius:0 2px 2px 0}'+
'.pano-fr em{font:600 11.5px var(--mono);font-style:normal;color:var(--ink-2);font-variant-numeric:tabular-nums;white-space:nowrap}'+
'.pano-fd{display:grid;grid-template-columns:1fr 1fr;gap:22px;padding:10px 4px 16px}'+
'.pano-fd h5,.pano-c h4,.pano-s h4{font:700 10.5px var(--sans);letter-spacing:.08em;text-transform:uppercase;color:var(--ink-3);margin:0 0 7px}'+
'.pano-fd ul,.pano-s ul{list-style:none;margin:0;padding:0}.pano-fd li,.pano-s li{font:400 13.5px/1.4 var(--serif);padding:4px 0;border-top:1px dotted var(--rule)}'+
'.pano-fd li:first-child,.pano-s li:first-child{border-top:0}.pano-fd p{font:400 13px var(--serif);color:var(--ink-3);margin:4px 0 0}'+
'.pano li button{all:unset;cursor:pointer;color:var(--ink)}.pano li button:hover{text-decoration:underline}.pano li button b{font:600 11.5px var(--mono);color:var(--h);margin-right:5px}'+
'.pano li a{color:var(--ink);text-decoration:none;border-bottom:1px solid var(--rule)}.pano li a:hover{border-color:var(--p)}.pano li small{font:500 10.5px var(--mono);color:var(--ink-3);white-space:nowrap}'+
'.pano-ay{font:400 12px var(--sans);color:var(--ink-3);margin:8px 0 0}'+
'.pano-n{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:24px}.pano-n figure{margin:0;min-width:0}'+
'.pano-n figcaption{font:700 10.5px var(--sans);letter-spacing:.08em;text-transform:uppercase;color:var(--ink-2);padding-bottom:6px;border-bottom:2px solid var(--h)}'+
'.pano-n figure+figure figcaption{border-color:var(--p)}.pano-n figcaption i{display:none}'+
'.pano-nube{position:relative;font-family:var(--sans);overflow:hidden;margin-top:6px}.pano-nube span{position:absolute;white-space:nowrap;line-height:1.12;color:var(--h);cursor:default}'+
'.pano-nube.p span{color:var(--p)}.pano-nube span.c{text-decoration:underline;text-decoration-thickness:1.5px;text-underline-offset:3px;text-decoration-color:var(--ink-3)}'+
'.pano-nada{font:400 13px var(--serif);color:var(--ink-3);margin:8px 0}'+
'.pano-c{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:24px;padding-top:16px;border-top:1px solid var(--rule)}'+
'.pano-ch{all:unset;cursor:pointer;display:inline-block;font:600 12px var(--sans);padding:5px 9px;margin:0 6px 6px 0;border:1px solid var(--rule);border-left:3px solid var(--ink-3);color:var(--ink)}'+
'.pano-ch.h{border-left-color:var(--h)}.pano-ch.p{border-left-color:var(--p)}.pano-ch:hover{background:var(--surface-2)}'+
'.pano-s{margin-top:20px;padding-top:16px;border-top:1px solid var(--rule)}'+
'.pano-act{font:500 11px/1.5 var(--mono);color:var(--ink-3);margin:-8px 0 16px}'+
'.pano-d{margin-top:20px;padding-top:16px;border-top:1px solid var(--rule)}.pano-d h4{font:700 10.5px var(--sans);letter-spacing:.08em;text-transform:uppercase;color:var(--ink-3);margin:0 0 7px}'+
'.pano-d p{font:400 13.5px/1.6 var(--serif);color:var(--ink-2);margin:0 0 10px;max-width:96ch}.pano-d a{color:var(--ink);white-space:nowrap}'+
'.pano-dt{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4px 26px}.pano-dt div{display:grid;grid-template-columns:minmax(0,11em) minmax(0,1fr) 3em;gap:8px;align-items:center}'+
'.pano-dt span{font:500 12px/1.3 var(--sans);color:var(--ink)}.pano-dt i{display:block;height:9px;background:var(--ink-3);border-radius:0 2px 2px 0;min-width:2px}.pano-dt em{font:600 11px var(--mono);font-style:normal;color:var(--ink-2)}'+
'.pano-m{margin-top:20px;padding-top:14px;border-top:1px solid var(--rule)}.pano-m p{font:400 13px/1.6 var(--serif);color:var(--ink-2);margin:0 0 8px;max-width:96ch}'+
'.pano-m b{color:var(--ink);font-weight:600}.pano-m a{color:inherit}'+
'@media(max-width:760px){.pano{padding:16px 14px;margin-left:-4px;margin-right:-4px}.pano-st{grid-template-columns:repeat(3,minmax(0,1fr))}.pano-st div:nth-child(3){border-right:0}.pano-st div:nth-child(-n+3){border-bottom:1px solid var(--rule-2)}'+
'.pano-gh,.pano-fr{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:4px 8px}.pano-gh .lt{display:none}.pano-fr .tn{grid-column:1/-1;grid-row:1;text-align:left;font-size:12.5px}'+
'.pano-fd,.pano-n,.pano-c{grid-template-columns:1fr;gap:16px}.pano-dt{grid-template-columns:1fr}}';
document.head.appendChild(css);

/* ---------- inserción: después del encabezado de Novedades, y de nuevo cada vez que la pestaña se repinta ---------- */
function colocar(){ if(caja.parentNode===root) return; var h=root.querySelector('.nov-h'); if(!h) return;
  h.insertAdjacentElement('afterend',caja); Array.prototype.forEach.call(caja.querySelectorAll('[data-nube]'),function(el){ if(el.__ws){ el.dataset.w=''; nube(el,el.__ws); } }); }
pintar(); colocar();
new MutationObserver(colocar).observe(root,{childList:true});
})();
