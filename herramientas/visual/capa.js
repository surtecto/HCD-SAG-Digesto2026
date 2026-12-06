/* ===================== capa visual 2026-11 ===================== */
(function(){
const I={"buscar": "<circle cx=\"10.5\" cy=\"10.5\" r=\"6.2\"/><path d=\"m15.2 15.2 4.8 4.8\"/>", "novedades": "<path d=\"M12 21v-8\"/><path d=\"M12 13c0-3.6-2.6-6-6.5-6 0 3.6 2.6 6 6.5 6Z\"/><path d=\"M12 15.5c0-3.4 2.4-5.6 6-5.6 0 3.4-2.4 5.6-6 5.6Z\"/><path d=\"M8 21h8\"/>", "indice": "<path d=\"M3 5.5c3-1.2 6-1 9 1 3-2 6-2.2 9-1V19c-3-1-6-.8-9 1-3-1.8-6-2-9-1Z\"/><path d=\"M12 6.5V20\"/>", "digesto": "<path d=\"M3.5 8.5h17V20h-17z\"/><path d=\"M5.5 8.5V5h13v3.5\"/><path d=\"M3.5 12.5h17\"/><path d=\"M10 16.2h4\"/>", "estadistica": "<path d=\"M4 20h16\"/><path d=\"M7 17v-5M12 17V6.5M17 17V9.5\"/>", "edicion": "<rect x=\"5.5\" y=\"10.5\" width=\"13\" height=\"9.5\" rx=\"1.6\"/><path d=\"M8.5 10.5V7.8a3.5 3.5 0 0 1 7 0v2.7\"/><path d=\"M12 14.2v2\"/>", "alcance": "<rect x=\"3.5\" y=\"5\" width=\"17\" height=\"15\" rx=\"1.6\"/><path d=\"M3.5 9.5h17M8 3v4M16 3v4\"/><path d=\"M7.5 13h2M11 13h2M14.5 13h2M7.5 16.5h2M11 16.5h2\"/>", "word": "<path d=\"M6 3h8l4 4v14H6z\"/><path d=\"M14 3v4h4\"/><path d=\"m8.5 11 1.3 6 2.2-4.6 2.2 4.6 1.3-6\"/>", "pdf": "<path d=\"M6 3h8l4 4v14H6z\"/><path d=\"M14 3v4h4\"/><path d=\"M9 12.5h6M9 15.5h6M9 18.5h3.5\"/>", "imprimir": "<path d=\"M7 9V3.5h10V9\"/><rect x=\"3.5\" y=\"9\" width=\"17\" height=\"8\" rx=\"1.6\"/><path d=\"M7 14h10v6.5H7z\"/>", "copiar": "<rect x=\"8.5\" y=\"8.5\" width=\"12\" height=\"12\" rx=\"1.6\"/><path d=\"M15.5 8.5V5a1.5 1.5 0 0 0-1.5-1.5H5A1.5 1.5 0 0 0 3.5 5v9A1.5 1.5 0 0 0 5 15.5h3.5\"/>", "externo": "<path d=\"M14 4h6v6\"/><path d=\"M20 4 11 13\"/><path d=\"M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5\"/>", "flecha": "<path d=\"M4 12h16\"/><path d=\"m14 6 6 6-6 6\"/>", "cerrar": "<path d=\"M6 6l12 12M18 6 6 18\"/>", "tabla": "<rect x=\"3.5\" y=\"4.5\" width=\"17\" height=\"15\" rx=\"1.6\"/><path d=\"M3.5 9.5h17M3.5 14.5h17M9.5 9.5v10\"/>", "filtro": "<path d=\"M4 5h16l-6.2 7.2V19l-3.6-1.8v-5Z\"/>", "info": "<circle cx=\"12\" cy=\"12\" r=\"8.5\"/><path d=\"M12 11v5.5\"/><path d=\"M12 7.6v.1\"/>", "contraste": "<circle cx=\"12\" cy=\"12\" r=\"8.5\"/><path d=\"M12 3.5v17a8.5 8.5 0 0 0 0-17Z\" fill=\"currentColor\"/>", "r1": "<path d=\"M3 9.5 12 4l9 5.5\"/><path d=\"M3 9.5h18\"/><path d=\"M5.5 9.5V18M9.8 9.5V18M14.2 9.5V18M18.5 9.5V18\"/><path d=\"M3 20.5h18M4 18h16\"/>", "r2": "<path d=\"M12 4v15\"/><path d=\"M7.5 20.5h9\"/><path d=\"M4.5 7.5h15\"/><path d=\"m4.5 7.5-2.5 6h5Z\"/><path d=\"m19.5 7.5-2.5 6h5Z\"/><circle cx=\"12\" cy=\"4\" r=\".6\"/>", "r3": "<path d=\"M3.5 3.5h17v17h-17z\"/><path d=\"M3.5 10h9.5V3.5M13 10v10.5M13 14.5h7.5M8 10v10.5\"/>", "r4": "<path d=\"M2 17.5h20\"/><path d=\"M3.5 17.5c0-5 3.8-8.5 8.5-8.5s8.5 3.5 8.5 8.5\"/><path d=\"M7.5 17.5v-5.2M12 17.5V9M16.5 17.5v-5.2\"/><path d=\"M5 20.5h14\"/>", "r5": "<path d=\"M12 21v-6.5M12 17l-3.2-2.4M12 16l3.4-2.6\"/><path d=\"M6.2 14.5C3.4 14.5 2.5 12 4 10.3 3.8 7.4 6.6 6 8.6 7 9.5 4.6 13 4 14.8 5.8c2.4-.8 5 .9 4.6 3.4 1.9 1 1.6 4.2-.8 5.3Z\"/><path d=\"M8 21h8\"/>", "r6": "<path d=\"M12 21V8\"/><path d=\"M12 8c-1.7-.6-2.3-2.4-1.4-4 1.7.6 2.3 2.4 1.4 4ZM12 8c1.7-.6 2.3-2.4 1.4-4-1.7.6-2.3 2.4-1.4 4Z\"/><path d=\"M12 12.5c-1.9-.4-2.8-2.1-2.2-3.8 1.9.4 2.8 2.1 2.2 3.8ZM12 12.5c1.9-.4 2.8-2.1 2.2-3.8-1.9.4-2.8 2.1-2.2 3.8Z\"/><path d=\"M12 17c-1.9-.4-2.8-2.1-2.2-3.8 1.9.4 2.8 2.1 2.2 3.8ZM12 17c1.9-.4 2.8-2.1 2.2-3.8-1.9.4-2.8 2.1-2.2 3.8Z\"/>", "r7": "<circle cx=\"8.5\" cy=\"7.5\" r=\"2.8\"/><circle cx=\"16.5\" cy=\"9\" r=\"2.3\"/><path d=\"M3 20c0-3.6 2.4-6 5.5-6s5.5 2.4 5.5 6\"/><path d=\"M14.2 14.2c.7-.3 1.5-.5 2.3-.5 2.6 0 4.5 2 4.5 5.3\"/>", "r8": "<rect x=\"8.5\" y=\"2.5\" width=\"7\" height=\"13\" rx=\"3.5\"/><circle cx=\"12\" cy=\"6\" r=\"1.2\"/><circle cx=\"12\" cy=\"9\" r=\"1.2\"/><circle cx=\"12\" cy=\"12\" r=\"1.2\"/><path d=\"M12 15.5v6M8.5 21.5h7\"/>", "r9": "<path d=\"M3 15h13M4.5 15v4.5M14.5 15v4.5M3 12h13\"/><path d=\"M19.5 21V7\"/><path d=\"M17.5 7h4l-.8-2.5h-2.4Z\"/><path d=\"M17.5 21h4\"/>", "r10": "<path d=\"M3.5 5.5h11a1.5 1.5 0 0 1 1.5 1.5v6a1.5 1.5 0 0 1-1.5 1.5H8.5L5 17.5v-3H3.5A1.5 1.5 0 0 1 2 13V7a1.5 1.5 0 0 1 1.5-1.5Z\"/><path d=\"M16 9.5h4.5A1.5 1.5 0 0 1 22 11v5.5a1.5 1.5 0 0 1-1.5 1.5H19v2.5L15.5 18H12a1.5 1.5 0 0 1-1.5-1.5V14.5\"/>", "r11": "<path d=\"M7 21V3.5\"/><path d=\"M7 5h11l2.5 3L18 11H7\"/><path d=\"M7 13.5h9l2 2.5-2 2.5H7\"/><path d=\"M4.5 21h5\"/>", "r0": "<circle cx=\"12\" cy=\"12\" r=\"8.5\"/><path d=\"M9.5 9.5a2.5 2.5 0 1 1 3.4 2.3c-.6.3-.9.8-.9 1.4v.6\"/><path d=\"M12 16.6v.1\"/>"};
const ico=(k,c)=>`<svg class="ico${c?' '+c:''}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${I[k]||''}</svg>`;
window.__ico=ico;
const RED=matchMedia('(prefers-reduced-motion: reduce)').matches;
/* pestañas con íconos e indicador */
const TI={'tab-bus':'buscar','tab-nov':'novedades','tab-indice':'indice','tab-dig':'digesto','tab-estad':'estadistica','tab-ed':'edicion'};
Object.entries(TI).forEach(([id,k])=>{ const b=document.getElementById(id); if(!b) return;
  b.querySelectorAll('svg').forEach(s=>s.remove()); b.insertAdjacentHTML('afterbegin',ico(k)); });
document.querySelectorAll('.tab-enlace').forEach(a=>{ const sp=a.querySelector('span'); if(sp) sp.outerHTML=ico('flecha'); });
const tin=document.querySelector('.tabs-in');
if(tin){ tin.classList.add('ind'); const ind=document.createElement('span'); ind.className='tab-ind'; tin.appendChild(ind);
  const mover=()=>{ const t=tin.querySelector('.tab[aria-selected="true"]'); if(!t){ ind.style.width='0'; return; }
    ind.style.width=t.offsetWidth+'px'; ind.style.transform=`translateX(${t.offsetLeft}px)`; };
  new MutationObserver(mover).observe(tin,{subtree:true,attributes:true,attributeFilter:['aria-selected']});
  addEventListener('resize',mover); if(document.fonts) document.fonts.ready.then(mover); setTimeout(mover,60); }
/* aparición al desplazarse */
const IO=('IntersectionObserver' in window&&!RED)?new IntersectionObserver(es=>es.forEach(e=>{ if(e.isIntersecting){ e.target.classList.add('in'); IO.unobserve(e.target); } }),{rootMargin:'0px 0px -8% 0px'}):null;
const SEL='.tm,.card,.banda,.nov-ses,.trama-c,.dg-kpi,.kpis>*,.alc,.nov-ley,.grp,.hit-card';
function revelar(root){ if(!IO) return; root.querySelectorAll(SEL).forEach((n,i)=>{ if(n.classList.contains('rv')) return;
  const r=n.getBoundingClientRect(); if(r.top<innerHeight&&r.bottom>0&&r.height) return; /* lo visible no se anima */
  n.classList.add('rv'); n.style.setProperty('--d',i%6); IO.observe(n); }); }
/* cifras que cuentan */
function contar(n){ if(RED||n.dataset.cu) return; const t=n.textContent.trim(); if(!/^[\d.]+$/.test(t)) return;
  const fin=parseInt(t.replace(/\./g,''),10); if(!isFinite(fin)||fin<20) return; n.dataset.cu=1;
  const nf=new Intl.NumberFormat('es-AR'), t0=performance.now(), dur=900+Math.min(700,fin/10);
  const paso=now=>{ const k=Math.min(1,(now-t0)/dur), e=1-Math.pow(1-k,3); n.textContent=nf.format(Math.round(fin*e)); if(k<1) requestAnimationFrame(paso); };
  requestAnimationFrame(paso); }
const IOc=('IntersectionObserver' in window)?new IntersectionObserver(es=>es.forEach(e=>{ if(e.isIntersecting){ contar(e.target); IOc.unobserve(e.target); } })):null;
function cifras(root){ if(!IOc) return; root.querySelectorAll('.tile .v,.vz-hero .big,.kpis b,.dg-kpi b,.nov-k b').forEach(n=>{ if(!n.dataset.cuo){ n.dataset.cuo=1; IOc.observe(n); } }); }
/* decoración de lo que se arma dinámicamente */
const RZ={I:'r1',II:'r2',III:'r3',IV:'r4',V:'r5',VI:'r6',VII:'r7',VIII:'r8',IX:'r9',X:'r10',XI:'r11','0':'r0'};
const EXP={docx:'word',pdf:'pdf',print:'imprimir'};
function decorar(root){
  root.querySelectorAll('.tm:not([data-ic])').forEach(b=>{ b.dataset.ic=1; const k=RZ[b.dataset.rz]||'r0';
    b.insertAdjacentHTML('afterbegin',`<span class="tm-ic">${ico(k)}</span>`);
    b.querySelectorAll('.tm-ic svg *').forEach(p=>{ try{ const L=p.getTotalLength?Math.ceil(p.getTotalLength()):0; if(L) p.style.setProperty('--lg',L); }catch(e){} });
    const q=b.querySelector('.q'); if(q) q.insertAdjacentHTML('beforeend',ico('flecha')); });
  root.querySelectorAll('.xb[data-exp]:not([data-ic])').forEach(b=>{ b.dataset.ic=1; const k=EXP[b.dataset.exp]; const i=b.querySelector('i'); if(k&&i) i.outerHTML=ico(k); });
  root.querySelectorAll('.tbtn:not([data-ic])').forEach(b=>{ b.dataset.ic=1; b.setAttribute('aria-pressed','false');
    const pinta=()=>{ const ab=/Ocultar/.test(b.textContent); b.innerHTML=ico(ab?'cerrar':'tabla')+(ab?'Ocultar tabla':'Ver tabla'); b.setAttribute('aria-pressed',String(ab)); };
    pinta(); b.addEventListener('click',()=>setTimeout(pinta,0)); });
  root.querySelectorAll('.bq-go:not([data-ic])').forEach(b=>{ b.dataset.ic=1; b.insertAdjacentHTML('beforeend',ico('flecha')); });
  revelar(root); cifras(root);
}
decorar(document);
let pend=false; new MutationObserver(()=>{ if(pend) return; pend=true; requestAnimationFrame(()=>{ pend=false; decorar(document); }); })
  .observe(document.body,{childList:true,subtree:true});
/* ilustración del pie */
const ft=document.querySelector('footer');
if(ft&&!ft.querySelector('.pie-foto')){ const d=document.createElement('div'); d.className='pie-pampa'; d.innerHTML="<div class=\"pie-foto\" role=\"img\" aria-label=\"San Andrés de Giles visto desde el campo, al atardecer\"><svg class=\"pie-aves\" viewBox=\"0 0 1000 264\" preserveAspectRatio=\"xMidYMid slice\" aria-hidden=\"true\"><g class=\"pa-band b1\"><path class=\"pa a\" d=\"M0 0q2.2-2.4 4.4 0q2.2-2.4 4.4 0\"/><path class=\"pa b\" d=\"M16 5q1.9-2 3.8 0q1.9-2 3.8 0\"/><path class=\"pa c\" d=\"M9 11q1.7-1.8 3.4 0q1.7-1.8 3.4 0\"/></g><g class=\"pa-band b2\"><path class=\"pa b\" d=\"M0 0q1.8-1.9 3.6 0q1.8-1.9 3.6 0\"/><path class=\"pa a\" d=\"M13 -4q1.6-1.7 3.2 0q1.6-1.7 3.2 0\"/></g><g class=\"pa-band b3\"><path class=\"pa c\" d=\"M0 0q1.5-1.6 3 0q1.5-1.6 3 0\"/></g></svg></div>"; ft.appendChild(d); }
})();
