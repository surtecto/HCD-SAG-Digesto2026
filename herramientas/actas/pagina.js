
document.querySelectorAll('.acta').forEach(function(a){
  var view=a.querySelector('.view'),z=1;
  function sel(i){a.querySelectorAll('.tab').forEach(function(b){b.classList.toggle('on',b.dataset.i==i)});
    a.querySelectorAll('.pane').forEach(function(p){p.classList.toggle('on',p.dataset.i==i)});view.scrollTop=0;
    var t=a.querySelectorAll('.pane')[i].querySelector('.mk.ini');if(t){view.scrollTop=Math.max(0,t.offsetTop-40)}}
  var p0=a.querySelector('.pane.on'),m0=p0&&p0.querySelector('.mk.ini'),i0=p0&&p0.querySelector('img');
  if(m0&&i0){var go=function(){view.scrollTop=Math.max(0,m0.offsetTop-40)};if(i0.complete)go();else i0.addEventListener('load',go)}
  a.querySelectorAll('.tab').forEach(function(b){b.onclick=function(){sel(b.dataset.i)}});
  a.querySelectorAll('.irfoja').forEach(function(b){b.onclick=function(){sel(b.dataset.i);if(window.innerWidth<981)a.querySelector('.facs').scrollIntoView()}});
  function zoom(d){z=Math.min(3,Math.max(1,z+d));view.style.setProperty('--z',z)}
  a.querySelector('.zi').onclick=function(){zoom(.5)};a.querySelector('.zo').onclick=function(){zoom(-.5)};
  a.querySelectorAll('.tg').forEach(function(b){b.onclick=function(){b.classList.toggle('on');
    if(b.dataset.k=='marcas')view.classList.toggle('sinmarcas',!b.classList.contains('on'));
    else view.classList.toggle('realce',b.classList.contains('on'))}});
});

/* ---------- buscador de la sección ---------- */
(function(){
  var $=function(i){return document.getElementById(i)}, q=$('bq-q'); if(!q) return;
  var LIB=JSON.parse($('bq-lib').textContent), VJ=JSON.parse($('bq-vjd').textContent);
  var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
  /* plegado que conserva el largo: sin acentos, b=v, z=s, c/g ante e,i = s/j, y=i */
  function pl(s){ var o='',i,c,n; s=String(s).toLowerCase();
    for(i=0;i<s.length;i++){ c=s[i].normalize('NFD')[0]; n=(s[i+1]||'').normalize('NFD')[0];
      if(c==='b')c='v'; else if(c==='z')c='s'; else if(c==='y')c='i'; else if(c==='c'&&(n==='e'||n==='i'))c='s'; else if(c==='g'&&(n==='e'||n==='i'))c='j';
      o+=c; } return o; }
  function limpio(el){ var c=el.cloneNode(true); c.querySelectorAll('.alt,.lab').forEach(function(x){x.remove()}); return c.textContent.replace(/\s+/g,' ').trim(); }
  var A=[].map.call(document.querySelectorAll('article.acta'),function(a){
    var L=[]; a.querySelectorAll('.tramo').forEach(function(t,ti){ var foja=t.querySelector('.irfoja').textContent;
      t.querySelectorAll('.margen').forEach(function(m){ L.push({k:'margen',el:m,ti:ti,rot:foja+', al margen',t:limpio(m)}) });
      t.querySelectorAll('ol.lin>li').forEach(function(li,n){ var x=limpio(li); if(x) L.push({k:'texto',el:li,ti:ti,rot:foja+', renglón '+(n+1),t:x}) }); });
    var as=a.querySelector('.asist'); if(as) L.push({k:'margen',el:as,rot:'Asistentes',t:limpio(as)});
    var rg=a.querySelector('.reg p'); if(rg) L.push({k:'edicion',el:rg,rot:'Resumen',t:limpio(rg),reg:1});
    a.querySelectorAll('.crit p').forEach(function(p){ L.push({k:'edicion',el:p,rot:'Lectura crítica',t:limpio(p)}) });
    L.forEach(function(l){ l.p=pl(l.t) });
    return {el:a,id:a.id,t:a.querySelector('.at').textContent,libro:a.dataset.libro,anio:a.dataset.anio,clase:a.dataset.clase,dud:+a.dataset.dud,inc:a.dataset.inc==='1',fojas:a.dataset.fojas,L:L,
      reg:(rg?limpio(rg):''),pt:pl(a.querySelector('.at').textContent)}; });
  function opciones(sel,vals){ vals.forEach(function(v){ var o=document.createElement('option'); o.value=v; o.textContent=v; sel.appendChild(o) }) }
  function anios(){ var s={}; A.forEach(function(a){s[a.anio]=1}); if($('bq-vj').checked) VJ.forEach(function(v){ if(v.y) s[v.y]=1 });
    var sel=$('bq-anio'), v=sel.value; sel.length=1; opciones(sel,Object.keys(s).sort()); sel.value=s[v]?v:''; }
  anios(); var cs={}; A.forEach(function(a){cs[a.clase]=1}); opciones($('bq-clase'),Object.keys(cs).sort());
  var SUG=['ferrocarril','escuela','Juez de Paz','patentes','cementerio','iglesia','calles','hospital','maestro','juramento','presupuesto','alumbrado','corrales','plaza','policía']
    .filter(function(w){ var p=pl(w); return A.some(function(a){ return a.L.some(function(l){ return l.k!=='edicion'&&l.p.indexOf(p)>=0 }) }) }).slice(0,9);
  $('bq-s').innerHTML=SUG.length?'<span>Probá con:</span>'+SUG.map(function(w){return '<button type="button" data-s="'+esc(w)+'">'+esc(w)+'</button>'}).join(''):'';
  var VAC={}; 'del los las una uno por con que para sus don sin'.split(' ').forEach(function(w){VAC[w]=1});
  function terminos(s){ var o=[],m,re=/"([^"]+)"|(\S+)/g; while((m=re.exec(s))){ var w=pl(m[1]||m[2]).trim(); if(m[1]?w:(w.length>2&&!VAC[w])) o.push(w) } return o; }
  function marcar(l,T){ var r=[],i,t; T.forEach(function(w){ i=-1; while((i=l.p.indexOf(w,i+1))>=0) r.push([i,i+w.length]) }); if(!r.length) return null;
    r.sort(function(a,b){return a[0]-b[0]}); var a0=Math.max(0,r[0][0]-70), b0=Math.min(l.t.length,r[0][0]+150), o='', c=a0;
    r.forEach(function(x){ if(x[0]<c||x[0]>=b0) return; o+=esc(l.t.slice(c,x[0]))+'<mark>'+esc(l.t.slice(x[0],Math.min(x[1],b0)))+'</mark>'; c=Math.min(x[1],b0) });
    return {n:r.length,h:(a0?'…':'')+o+esc(l.t.slice(c,b0))+(b0<l.t.length?'…':'')}; }
  var HITS=[];
  function buscar(){
    var T=terminos(q.value), f={libro:$('bq-libro').value,anio:$('bq-anio').value,clase:$('bq-clase').value,donde:$('bq-donde').value,dud:$('bq-dud').checked,comp:$('bq-comp').checked,vj:$('bq-vj').checked};
    var activo=T.length||f.libro||f.anio||f.clase||f.dud||f.comp||f.vj||f.donde!=='todo', R=[];
    HITS.forEach(function(e){e.classList.remove('bq-hit')}); HITS=[];
    if(!activo){ $('bq-r').innerHTML=''; $('bq-n').innerHTML='Escribí una palabra o elegí un filtro. <button type="button" id="bq-todas">Ver las '+A.length+' actas publicadas</button>'; estado(f); return; }
    A.forEach(function(a){ if(f.libro&&a.libro!==f.libro||f.anio&&a.anio!==f.anio||f.clase&&a.clase!==f.clase||f.dud&&!a.dud||f.comp&&a.inc) return;
      var Ls=a.L.filter(function(l){return f.donde==='todo'||l.k===f.donde}), n=0, S=[];
      if(T.length){ if(!T.every(function(w){ return Ls.some(function(l){return l.p.indexOf(w)>=0})||(f.donde==='todo'&&a.pt.indexOf(w)>=0) })) return;
        Ls.forEach(function(l,i){ var m=marcar(l,T); if(m){ n+=m.n; S.push({l:l,h:m.h}); HITS.push(l.el) } }); }
      R.push({a:a,n:n,S:S}); });
    var V=[]; if(f.vj&&!f.clase&&!f.dud&&!f.comp&&!f.libro) V=VJ.filter(function(v){ if(f.anio&&String(v.y)!==f.anio) return false; var p=pl(v.t); return T.every(function(w){return p.indexOf(w)>=0}) });
    var ord=$('bq-orden').value; R.sort(function(x,y){ return ord==='rel'?(y.n-x.n||x.a.id.localeCompare(y.a.id)):ord==='desc'?y.a.id.localeCompare(x.a.id):x.a.id.localeCompare(y.a.id) });
    var tot=R.reduce(function(s,r){return s+r.n},0);
    $('bq-n').innerHTML=(R.length||V.length)?('<b>'+R.length+'</b> '+(R.length===1?'acta':'actas')+(T.length?' · <b>'+tot+'</b> '+(tot===1?'coincidencia':'coincidencias'):'')+(V.length?' · <b>'+V.length+'</b> '+(V.length===1?'pieza anterior':'piezas anteriores')+' sin cotejar':''))
      :'Sin resultados.'+(f.libro&&!A.some(function(a){return a.libro===f.libro})?' Ese libro todavía no tiene actas transcriptas: <a href="#l-'+f.libro+'">ver su estado</a>.':' La búsqueda cubre sólo las actas ya transcriptas; el resto puede buscarse en el <a href="index.html">Digesto</a>, con la etiqueta «sin cotejar».');
    HITS.forEach(function(e){e.classList.add('bq-hit')});
    $('bq-r').innerHTML=R.map(function(r,ri){ var a=r.a, mas=r.S.length-4;
      return '<li><a class="bq-t" href="#'+a.id+'">'+esc(a.t)+'</a><p class="bq-m">'+esc(a.clase)+' · '+esc(LIB[a.libro]||'')+', '+esc(a.fojas)+
        (r.n?' · <b>'+r.n+(r.n===1?' coincidencia':' coincidencias')+'</b>':'')+(a.dud?' · '+a.dud+(a.dud===1?' lectura dudosa':' lecturas dudosas'):'')+(a.inc?' · <span class="bq-i">incompleta</span>':'')+'</p>'+
        (r.S.length?'<ul class="bq-sn">'+r.S.slice(0,4).map(function(s,si){ return '<li><button type="button" data-ir="'+ri+'|'+si+'"><span class="rt">'+esc(s.l.rot)+'</span><span>'+s.h+'</span></button></li>' }).join('')+'</ul>'+(mas>0?'<p class="bq-mas">y '+mas+' más en esta acta, resaltadas en su texto.</p>':'')
          :'<p class="bq-rg">'+esc(a.reg.slice(0,230))+(a.reg.length>230?'…':'')+'</p>')+'</li>'; }).join('')+
      V.map(function(v){ return '<li class="bq-v"><span class="bq-t">'+esc(v.t)+'</span><p class="bq-m"><span class="bq-i">Transcripción anterior · sin cotejar</span> · '+esc(v.tk)+(v.y?' · '+v.y:'')+' · su texto se consulta en el <a href="index.html">buscador del Digesto</a></p></li>' }).join('');
    buscar.R=R; estado(f);
  }
  function estado(f){ try{ var p=new URLSearchParams(); if(q.value.trim()) p.set('q',q.value.trim()); ['libro','anio','clase'].forEach(function(k){ if(f[k]) p.set(k,f[k]) });
    var s=p.toString(); history.replaceState(null,'',location.pathname+(s?'?'+s:'')+location.hash); }catch(e){} }
  function ir(l,a){ if(l.reg){ var d=a.el.querySelector('details.reg'); if(d) d.open=true; }
    if(l.ti!=null){ var b=a.el.querySelectorAll('.tab')[l.ti]; if(b) b.click(); }
    l.el.scrollIntoView({block:'center'}); l.el.classList.add('bq-foco'); setTimeout(function(){l.el.classList.remove('bq-foco')},2600); }
  var tm; q.addEventListener('input',function(){ clearTimeout(tm); tm=setTimeout(buscar,160) });
  ['bq-libro','bq-anio','bq-clase','bq-donde','bq-orden','bq-dud','bq-comp'].forEach(function(i){ $(i).addEventListener('change',buscar) });
  $('bq-vj').addEventListener('change',function(){ anios(); buscar() });
  $('bq-x').addEventListener('click',function(){ q.value=''; ['bq-libro','bq-anio','bq-clase'].forEach(function(i){$(i).value=''}); $('bq-donde').value='todo'; $('bq-orden').value='asc';
    ['bq-dud','bq-comp','bq-vj'].forEach(function(i){$(i).checked=false}); anios(); buscar(); q.focus() });
  $('bq-s').addEventListener('click',function(e){ var b=e.target.closest('[data-s]'); if(b){ q.value=b.dataset.s; buscar() } });
  $('bq-n').addEventListener('click',function(e){ if(e.target.id==='bq-todas'){ $('bq-orden').value='asc'; $('bq-donde').value='texto'; buscar() } });
  $('bq-r').addEventListener('click',function(e){ var b=e.target.closest('[data-ir]'); if(!b) return; var x=b.dataset.ir.split('|'), r=buscar.R[+x[0]]; ir(r.S[+x[1]].l,r.a) });
  try{ var P=new URLSearchParams(location.search); if(P.get('q')) q.value=P.get('q'); ['libro','anio','clase'].forEach(function(k){ if(P.get(k)) $('bq-'+k).value=P.get(k) }); }catch(e){}
  buscar();
})();
