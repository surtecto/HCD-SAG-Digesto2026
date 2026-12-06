/* Digesto Gilense — etiqueta de las normas dictadas en períodos de facto. Lo genera herramientas/facto/armar.py */
window.__DIGESTO_FACTO={"url": "periodos-de-facto.html", "ord": [[1, 1981, "1976-1983", "Quagliariello, Carlos J."], [8, 1982, "1976-1983", "Quagliariello, Carlos J."], [17, 1982, "1976-1983", "Quagliariello, Carlos J."], [21, 1983, "1976-1983", "Quagliariello, Carlos J."]]};
(function(){
var F=window.__DIGESTO_FACTO; if(!F) return;
var K={}; F.ord.forEach(function(o){ K[o[0]+'/'+o[1]]=o; });
function de(r){ return r&&r.t==='ord'?K[r.n+'/'+r.y]:null; }
var st=document.createElement('style'); st.textContent=
 '.fc-b{display:inline-block;font-weight:600;font-size:12px;line-height:1.2;padding:3px 8px;border-radius:999px;border:1px solid #7a2a22;color:#7a2a22;background:rgba(122,42,34,.08);white-space:nowrap}'
+'.fc-box{margin:12px 0;padding:12px 14px;border-left:5px solid #7a2a22;border-radius:3px;background:rgba(122,42,34,.08);font-size:15px;line-height:1.5;text-align:left}'
+'.fc-box a{display:inline-block;margin-top:6px;font-weight:600}'
+'[data-theme=dark] .fc-b{color:#e07a6c;border-color:#e07a6c}[data-theme=dark] .fc-box{border-color:#e07a6c}';
document.head.appendChild(st);
function deco(){
  var G=window.__DG; if(!G||!G.D) return;
  document.querySelectorAll('button.hit[data-open]:not([data-fc])').forEach(function(b){
    b.setAttribute('data-fc','1'); var o=de(G.D[+b.getAttribute('data-open')]); if(!o) return;
    var m=b.querySelector('.hit-m'); if(m) m.insertAdjacentHTML('beforeend','<span class="fc-b">Norma de facto · '+o[2]+'</span>');
  });
  document.querySelectorAll('[data-exp="docx"][data-ix]:not([data-fc])').forEach(function(b){
    b.setAttribute('data-fc','1'); var o=de(G.D[+b.getAttribute('data-ix')]); if(!o) return;
    b.parentElement.insertAdjacentHTML('beforebegin','<div class="fc-box"><b>Norma dictada en un período de facto ('+o[2]+').</b> No la sancionó el Concejo Deliberante, que estaba disuelto: la dictó el intendente designado por el gobierno provincial, con fuerza de ordenanza. Sigue en el Digesto porque ningún Concejo posterior la derogó; su vigencia está sujeta a verificación.<br><a href="'+F.url+'#p-'+o[2].slice(0,4)+'">Ver el período, sus autoridades y el resto de las normas →</a></div>');
  });
}
var pend=false;
function plan(){ if(pend) return; pend=true; requestAnimationFrame(function(){ pend=false; try{deco();}catch(e){} }); }
function arrancar(){ new MutationObserver(plan).observe(document.body,{childList:true,subtree:true}); plan(); }
if(document.body) arrancar(); else document.addEventListener('DOMContentLoaded',arrancar);
})();
