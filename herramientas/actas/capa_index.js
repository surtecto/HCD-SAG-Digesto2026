(function(){
var A=window.__DIGESTO_ACTAS; if(!A||!A.actas) return;
var URL=A.url||'actas-historicas.html';
var AVISO='[TRANSCRIPCIÓN ANTERIOR, SIN COTEJAR CON EL ORIGINAL. Puede tener errores de lectura, cortes y ortografía alterada. No conviene citarla. Estado de la revisión: '+URL+'#avance]';
var ap=window.__edAplicar, tx=window.__edTextos;
window.__edAplicar=function(P){
  if(ap) ap(P);
  try{
    var D=P.d, by={};
    D.forEach(function(r){ if(r.t==='act'&&r.tk) by[r.tk]=r; });
    (A.pendientes||[]).forEach(function(k){ if(by[k]) by[k].ahv=true; });
    Object.keys(A.absorbidas||{}).forEach(function(k){ if(by[k]) by[k].ahx=A.absorbidas[k]; });
    A.actas.forEach(function(a){
      var r=a.reemplaza&&by[a.reemplaza];
      if(!r){
        r={t:'act',n:0,y:a.y,c:'Estructura orgánica y normativa general',rz:'I',v:'Histórica (sin vigencia normativa)',
           s:'Serie histórica (1870-1895)',p:'Municipio fundacional (1870-1895)'};
        D.push(r);
        P.tipos['Acta']=(P.tipos['Acta']||0)+1; P.raices['I']=(P.raices['I']||0)+1;
        var c=P.cats.find(function(q){return q[0]==='I'&&q[1]===r.c;}); if(c) c[2]++; else P.cats.push(['I',r.c,1]);
        var an=P.anios.find(function(q){return q[0]===a.y;});
        if(an) an[1]++; else { P.anios.push([a.y,1]); P.anios.sort(function(x,y){return x[0]-y[0];}); }
      }
      r.a=a.regesto; r.th=a.titulo; r.fe=a.fecha; r.se=a.clase; r.cl=a.clase; r.vi=a.critica; r.lz=true;
      if(a.autoridad) r.au=a.autoridad; else delete r.au;
      delete r.it; delete r.ahv;
      r.tk='AH-'+a.id; r.f=''; r.fn=a.fuente;
      r.q='transcripción paleográfica cotejada con la fotografía del libro';
      r.ah={id:a.id,fuente:a.fuente};
    });
  }catch(e){ console.warn('Actas históricas: no se pudo aplicar la capa',e); }
};
window.__edTextos=function(T){
  if(tx) tx(T);
  try{
    A.actas.forEach(function(a){ T['AH-'+a.id]=a.texto; });
    (A.pendientes||[]).forEach(function(k){ if(T[k]&&T[k].indexOf(AVISO)!==0) T[k]=AVISO+'\n\n'+T[k]; });
  }catch(e){}
};
var css='.ah-b{display:inline-block;font-weight:600;font-size:12px;line-height:1.2;padding:3px 8px;border-radius:999px;border:1px solid;white-space:nowrap}'
 +'.ah-b.ok{color:#1f6b3a;border-color:#1f6b3a;background:rgba(31,107,58,.08)}'
 +'.ah-b.old{color:#8a2f22;border-color:#8a2f22;background:rgba(163,39,28,.10)}'
 +'.ah-box{margin:12px 0;padding:12px 14px;border-left:5px solid;border-radius:3px;font-size:15px;line-height:1.5;text-align:left}'
 +'.ah-box.ok{border-color:#1f6b3a;background:rgba(31,107,58,.09)}'
 +'.ah-box.old{border-color:#a3271c;background:rgba(163,39,28,.10)}'
 +'.ah-box a{display:inline-block;margin-top:6px;font-weight:600}'
 +'[data-theme=dark] .ah-b.ok,[data-theme=dark] .ah-box.ok a{color:#6fcf8f;border-color:#6fcf8f}'
 +'[data-theme=dark] .ah-b.old{color:#f08a7e;border-color:#f08a7e}';
var st=document.createElement('style'); st.textContent=css; document.head.appendChild(st);
function deco(){
  var G=window.__DG; if(!G||!G.D) return;
  document.querySelectorAll('button.hit[data-open]:not([data-ah])').forEach(function(b){
    b.setAttribute('data-ah','1'); var r=G.D[+b.getAttribute('data-open')]; if(!r||r.t!=='act') return;
    var m=b.querySelector('.hit-m'); if(!m) return;
    if(r.ah) m.insertAdjacentHTML('beforeend','<span class="ah-b ok">Transcripción paleográfica</span>');
    else if(r.ahv||r.ahx) m.insertAdjacentHTML('beforeend','<span class="ah-b old">Transcripción anterior · sin cotejar</span>');
  });
  document.querySelectorAll('[data-exp="docx"][data-ix]:not([data-ah])').forEach(function(b){
    b.setAttribute('data-ah','1'); var r=G.D[+b.getAttribute('data-ix')]; if(!r||!(r.ah||r.ahv||r.ahx)) return;
    var box=b.parentElement, h;
    if(r.ah) h='<div class="ah-box ok"><b>Transcripción paleográfica.</b> Texto cotejado con la fotografía del libro ('+G.esc(r.ah.fuente)+').<br><a href="'+URL+'#a-'+r.ah.id+'">Ver la ficha completa del acta, con la foto de cada foja →</a></div>';
    else if(r.ahx) h='<div class="ah-box old"><b>Pieza de la versión anterior, ya reemplazada.</b> Su contenido fue rehecho frente a la fotografía dentro de otra acta.<br><a href="'+URL+'#a-'+r.ahx+'">Ver el acta que la reemplaza →</a></div>';
    else h='<div class="ah-box old"><b>Transcripción anterior, sin cotejar con el original.</b> Puede tener errores de lectura, cortes y ortografía alterada. No conviene citarla.<br><a href="'+URL+'#avance">Ver el avance de la revisión →</a></div>';
    box.insertAdjacentHTML('beforebegin',h);
    if(r.ah){
      var cont=box.closest('.fx-b')||(box.closest('.block')&&box.closest('.block').parentElement);
      var fe=cont&&cont.querySelector('.file');
      if(fe){ var blk=fe.parentElement; var n=blk.querySelector('.filenote'); if(n) n.remove();
        fe.outerHTML='<div class="filenote" style="font-size:14px">'+G.esc(r.ah.fuente)+'. Fotografías del 16 de octubre de 2012, disponibles en la <a href="'+URL+'#a-'+r.ah.id+'">ficha completa</a>.</div>'; }
    }
  });
}
var pend=false;
function plan(){ if(pend) return; pend=true; requestAnimationFrame(function(){ pend=false; try{deco();}catch(e){} }); }
function arrancar(){ new MutationObserver(plan).observe(document.body,{childList:true,subtree:true}); plan(); }
if(document.body) arrancar(); else document.addEventListener('DOMContentLoaded',arrancar);
})();
