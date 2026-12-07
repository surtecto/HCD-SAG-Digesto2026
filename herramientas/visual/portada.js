/* ============================================================
   Digesto Gilense — portada y accesos (dic. 2026)
   1. Cabecera: dek plegada + línea viva con cifras que cuentan.
   2. Barra de secciones: un solo estilo para las cinco pestañas,
      las cuatro páginas y Edición; ícono propio en cada una.
   3. Portal: una tarjeta por destino al abrir el Digesto.
   Se aplica sobre lo que dejó la capa visual: corre después.
   ============================================================ */
(function(){
'use strict';
const $ = s => document.querySelector(s);
const nf = new Intl.NumberFormat('es-AR');
const RED = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- íconos: los nuevos van acá para no depender del orden de carga ---------- */
const IX = {
  actas:'<path d="M6 3.5h8.2L18 7.3V20.5H6Z"/><path d="M14.2 3.5v3.8H18"/><path d="M8.6 11.2c.9-.7 1.8-.7 2.7 0s1.8.7 2.7 0"/><path d="M8.6 14.2c.9-.7 1.8-.7 2.7 0s1.8.7 2.7 0"/><path d="M8.6 17.2h4"/>',
  facto:'<path d="M6.5 3.5h11"/><path d="M8.2 3.5v6.1M15.8 3.5v6.1"/><path d="m8.2 9.6 7.6 1.7"/><path d="m8.2 13.6 7.6-1.7"/><path d="M8.2 13.6v6.9M15.8 11.9v8.6"/><path d="M5.5 20.5h13"/>',
  autoridades:'<circle cx="12" cy="15.8" r="4.4"/><path d="M8.6 12.6 6.2 3.6M15.4 12.6 17.8 3.6"/><path d="M10.1 15.8h3.8"/>',
  decretos:'<path d="M5.5 3.5h8.2L17.5 7.3v4.6"/><path d="M13.7 3.5v3.8h3.8"/><path d="M5.5 3.5v17h5.2"/><path d="M8.6 9.4h5.6M8.6 12.4h3.4"/><circle cx="16.2" cy="16.8" r="3.7"/><path d="m16.2 14.6.8 1.6 1.7.2-1.3 1.2.3 1.7-1.5-.8-1.5.8.3-1.7-1.3-1.2 1.7-.2Z"/>',
  buscar:'<circle cx="10.5" cy="10.5" r="6.2"/><path d="m15.2 15.2 4.8 4.8"/>',
  novedades:'<path d="M12 21v-8"/><path d="M12 13c0-3.6-2.6-6-6.5-6 0 3.6 2.6 6 6.5 6Z"/><path d="M12 15.5c0-3.4 2.4-5.6 6-5.6 0 3.4-2.4 5.6-6 5.6Z"/><path d="M8 21h8"/>',
  indice:'<path d="M3 5.5c3-1.2 6-1 9 1 3-2 6-2.2 9-1V19c-3-1-6-.8-9 1-3-1.8-6-2-9-1Z"/><path d="M12 6.5V20"/>',
  digesto:'<path d="M3.5 8.5h17V20h-17z"/><path d="M5.5 8.5V5h13v3.5"/><path d="M3.5 12.5h17"/><path d="M10 16.2h4"/>',
  estadistica:'<path d="M4 20h16"/><path d="M7 17v-5M12 17V6.5M17 17V9.5"/>',
  edicion:'<rect x="5.5" y="10.5" width="13" height="9.5" rx="1.6"/><path d="M8.5 10.5V7.8a3.5 3.5 0 0 1 7 0v2.7"/><path d="M12 14.2v2"/>',
  externo:'<path d="M14 4h6v6"/><path d="M20 4 11 13"/><path d="M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>'
};
const ico = (k, cls) => '<svg class="ico' + (cls ? ' ' + cls : '') + '" viewBox="0 0 24 24" fill="none" ' +
  'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' +
  (IX[k] || '') + '</svg>';

/* ---------- cifras de cada destino, leídas de lo que ya cargó la página ---------- */
function dato(fn){ try { const v = fn(); return v == null ? '' : String(v); } catch(e){ return ''; } }
const strip = () => document.getElementById('strip');
const tile0 = () => { const s = strip(); return s ? s.querySelector('.tile .v') : null; };

/* El total del encabezado se anima contando, así que el texto que hay en el
   nodo en un instante cualquiera puede ser un valor intermedio —y, en el
   primer cuadro, hasta uno negativo—. Como la cuenta sólo sube hasta su
   destino, nos quedamos con el mayor valor visto y seguimos mirando el nodo
   hasta que deja de moverse. */
let TOTAL = 0;
const leerTotal = () => {
  const n = tile0(); if (!n) return;
  const v = parseInt(String(n.textContent).replace(/[^\d]/g, ''), 10);
  if (isFinite(v) && v > TOTAL) { TOTAL = v; avisar(); }
};
const oyentes = [];
const avisar = () => oyentes.forEach(f => { try { f(TOTAL); } catch(e){} });
function vigilarTotal(f){ oyentes.push(f); if (TOTAL) f(TOTAL); }
(function(){
  leerTotal();
  const n = tile0();
  if (n) new MutationObserver(leerTotal).observe(n, { childList:true, characterData:true, subtree:true });
  [120, 400, 900, 1800, 3200, 5000].forEach(t => setTimeout(leerTotal, t));
})();

const tileS = i => { const t = strip() && strip().querySelectorAll('.tile')[i];
  return t ? t.querySelector('.s').textContent.trim() : ''; };

const DATOS = {
  nov: () => { const N = window.__DIGESTO_NOVEDADES; if(!N) return '';
    const g = (N.generado||'').slice(0,10).split('-');
    return g.length===3 ? 'revisado el ' + g[2]+'/'+g[1]+'/'+g[0] : ''; },
  idx: () => TOTAL ? nf.format(TOTAL) + ' instrumentos · 11 raíces' : '',
  dig: () => { const el = document.getElementById('digstats'); if(!el) return '';
    const S = JSON.parse(el.textContent);
    return nf.format(S.asientos) + ' asientos · ' + S.materias + ' materias'; },
  est: () => { const n = document.querySelectorAll('#vizroot .card').length;
    return n ? n + ' análisis con su lectura' : 'producción, materias y vacíos'; },
  actas: () => { const A = window.__DIGESTO_ACTAS; if(!A||!A.actas) return '';
    return nf.format(A.actas.length) + ' actas transcriptas'; },
  /* la cifra que importa de esa página son los períodos, no las cuatro
     ordenanzas de la época que llegaron al corpus */
  facto: () => '6 períodos sin Concejo · medio siglo',
  aut: () => '1870 – 2026 · presidentes, intendentes y comisionados',
  dec: () => 'publicados en el SIBOM · 2017 – 2026',
  ed:  () => 'con clave'
};

/* ---------- los nueve destinos ---------- */
const D = [
  { g:'Secciones de esta página' },
  { k:'nov',  ic:'novedades',   t:'Novedades',      tab:'tab-nov',
    d:'Lo sancionado en las últimas sesiones y en qué estado de promulgación quedó cada ordenanza.', n:'nov' },
  { k:'idx',  ic:'indice',      t:'Índice',         tab:'tab-indice',
    d:'El corpus entero ordenado por las once raíces temáticas de la Ley Orgánica, con la ficha de cada instrumento.', n:'idx' },
  { k:'dig',  ic:'digesto',     t:'Digesto oficial', tab:'tab-dig',
    d:'El Índice General del Digesto Municipal: materia, tema y subtema, tal como la administración ordenó su derecho.', n:'dig' },
  { k:'est',  ic:'estadistica', t:'Estadística',    tab:'tab-estad',
    d:'Qué dice el archivo sobre sí mismo: producción por año y mandato, materias, vacíos y trama de citas.', n:'est' },
  { g:'Otras páginas del archivo' },
  { k:'actas', ic:'actas',       t:'Actas históricas 1870-1895', href:'actas-historicas.html',
    d:'Las actas de la Corporación Municipal transcriptas paleográficamente, con la foto de cada foja.', n:'actas' },
  { k:'facto', ic:'facto',       t:'Períodos de facto 1930-1983', href:'periodos-de-facto.html',
    d:'Los seis períodos sin Concejo Deliberante: quién gobernó, con qué régimen legal y qué normas quedaron.', n:'facto' },
  { k:'aut',   ic:'autoridades', t:'Historia de nuestras autoridades', href:'autoridades.html',
    d:'Presidentes municipales, intendentes, interinos y comisionados, período por período.', n:'aut' },
  { k:'dec',   ic:'decretos',    t:'Decretos del Ejecutivo', href:'decretos.html',
    d:'El registro de los decretos del Departamento Ejecutivo publicados en el boletín oficial de la Provincia.', n:'dec' },
  { g:'Carga' },
  { k:'ed',   ic:'edicion',     t:'Edición',        tab:'tab-ed', llave:true,
    d:'Incorporar el texto de una norma que falta, o corregir un asiento. Acceso con clave.', n:'ed' }
];

/* ---------- 1. cabecera ---------- */
function cabecera(){
  const dek = document.querySelector('.mast .dek');
  if (dek && !dek.dataset.pt) {
    dek.dataset.pt = '1';
    const txt = dek.textContent.replace(/\s+/g, ' ').trim();
    const corte = txt.indexOf('. ');
    if (corte > 30 && corte < txt.length - 20) {
      const uno = txt.slice(0, corte + 1), resto = txt.slice(corte + 1).trim();
      dek.innerHTML = '';
      dek.append(document.createTextNode(uno + ' '));
      const m = document.createElement('span'); m.className = 'dek-m'; m.textContent = resto;
      dek.appendChild(m);
      const b = document.createElement('button');
      b.type = 'button'; b.className = 'dek-tog'; b.textContent = 'qué registra cada asiento +';
      b.setAttribute('aria-expanded', 'false');
      b.addEventListener('click', () => {
        const ab = dek.classList.toggle('abierta');
        b.setAttribute('aria-expanded', String(ab));
        b.textContent = ab ? 'menos −' : 'qué registra cada asiento +';
      });
      dek.appendChild(b);
    }
  }
  const mi = document.querySelector('.mast-in');
  if (!mi || document.querySelector('.mast-vivo')) return;
  const rango = (tileS(0) || '').split('·')[0].trim();
  const p = document.createElement('p');
  p.className = 'mast-vivo';
  p.innerHTML =
    '<span class="mv"><b id="mv-tot">—</b> instrumentos indexados</span>' +
    (rango ? '<span class="mv"><b>' + rango.replace(/\s*–\s*/, '–') + '</b> de archivo continuo</span>' : '') +
    '<span class="mv"><b>11</b> raíces temáticas, 52 categorías</span>';
  const ref = document.getElementById('strip-mast') || mi.lastElementChild;
  mi.insertBefore(p, ref);
  const b = p.querySelector('#mv-tot');
  let contada = false;
  vigilarTotal(t => {
    if (contada) { b.textContent = nf.format(t); return; }
    contada = true; cuenta(b, t);
  });
}

/* cifra que cuenta, como el resto de la capa visual */
function cuenta(n, fin){
  if (!n) return;
  if (RED || !isFinite(fin) || fin < 20) { n.textContent = nf.format(fin || 0); return; }
  const t0 = performance.now(), dur = 1100;
  const paso = now => {
    /* el reloj del cuadro puede venir antes que t0: sin este tope, el primer
       cuadro escribiría un número negativo */
    const k = Math.max(0, Math.min(1, (now - t0) / dur)), e = 1 - Math.pow(1 - k, 3);
    n.textContent = nf.format(Math.round(fin * e));
    if (k < 1) requestAnimationFrame(paso);
  };
  requestAnimationFrame(paso);
}

/* ---------- 2. barra de secciones ---------- */
const ROT = { 'actas-historicas.html':['actas','Actas 1870-95'],
              'periodos-de-facto.html':['facto','Períodos de facto'],
              'autoridades.html':['autoridades','Autoridades'],
              'decretos.html':['decretos','Decretos D.E.'] };
function barra(){
  const tin = document.querySelector('.tabs-in');
  if (!tin) return;
  let primero = null;
  tin.querySelectorAll('.tab-enlace').forEach(a => {
    const h = (a.getAttribute('href') || '').split('#')[0];
    const r = ROT[h]; if (!r) return;
    if (!primero) primero = a;
    a.innerHTML = ico(r[0]) + '<span class="tb-t">' + r[1] + '</span>' + ico('externo', 'ico-x');
  });
  if (primero && !tin.querySelector('.tab-sep')) {
    const s = document.createElement('span');
    s.className = 'tab-sep'; s.setAttribute('aria-hidden', 'true');
    tin.insertBefore(s, primero);
  }
  // el indicador deslizante de la capa visual se recalcula con el ancho nuevo
  setTimeout(() => dispatchEvent(new Event('resize')), 80);
  /* La barra se desplaza cuando no entran los diez accesos. El velo de cada
     lado avisa que sigue, y el acceso elegido se trae a la vista solo. */
  const caja = document.querySelector('.tabs');
  if (caja) {
    const ver = () => {
      const fin = tin.scrollWidth - tin.clientWidth - tin.scrollLeft;
      caja.classList.toggle('des-der', fin > 6);
      caja.classList.toggle('des-izq', tin.scrollLeft > 6);
    };
    tin.addEventListener('scroll', ver, { passive: true });
    addEventListener('resize', ver);
    if (document.fonts) document.fonts.ready.then(ver);
    setTimeout(ver, 150);
    const traer = () => {
      const t = tin.querySelector('.tab[aria-selected="true"]');
      if (!t) return;
      const i = t.offsetLeft, f = i + t.offsetWidth;
      if (i < tin.scrollLeft) tin.scrollTo({ left: Math.max(0, i - 16), behavior: RED ? 'auto' : 'smooth' });
      else if (f > tin.scrollLeft + tin.clientWidth)
        tin.scrollTo({ left: f - tin.clientWidth + 16, behavior: RED ? 'auto' : 'smooth' });
    };
    new MutationObserver(() => { traer(); setTimeout(ver, 400); })
      .observe(tin, { subtree: true, attributes: true, attributeFilter: ['aria-selected'] });
  }
}

/* ---------- 3. portal ---------- */
function portal(){
  const home = document.getElementById('bq-home');
  if (!home || document.getElementById('pt-sec')) return;
  const sec = document.createElement('section');
  sec.className = 'temas pt-sec'; sec.id = 'pt-sec';
  sec.innerHTML = '<div class="sec-h"><h2>Recorrer el Digesto</h2><span>nueve entradas</span></div>' +
    '<p class="sec-p">Cada acceso abre una manera distinta de leer el mismo archivo: por lo último sancionado, ' +
    'por materia, por la clasificación oficial, por los números, o por los documentos que están fuera del ' +
    'corpus del Concejo.</p><div class="pt-g" id="pt-g"></div>';
  const g = sec.querySelector('.pt-g');
  D.forEach(x => {
    if (x.g) { const h = document.createElement('p'); h.className = 'pt-gr'; h.textContent = x.g; g.appendChild(h); return; }
    const el = document.createElement(x.href ? 'a' : 'button');
    el.className = 'pt' + (x.llave ? ' llave' : '');
    if (x.href) el.href = x.href; else el.type = 'button';
    el.innerHTML = '<span class="pt-ic">' + ico(x.ic) + '</span>' +
      '<span class="pt-t">' + x.t + (x.href ? ico('externo', 'ico-x') : '') + '</span>' +
      '<span class="pt-d">' + x.d + '</span>' +
      '<span class="pt-n">' + (x.n ? dato(DATOS[x.n]) : '') + '</span>';
    if (x.tab) el.addEventListener('click', () => {
      const b = document.getElementById(x.tab);
      if (b) { b.click(); scrollTo({ top: 0, behavior: RED ? 'auto' : 'smooth' }); }
    });
    g.appendChild(el);
  });
  const slot = home.querySelector('[data-alc-slot="bus"]');
  if (slot && slot.nextSibling) home.insertBefore(sec, slot.nextSibling);
  else home.insertBefore(sec, home.firstChild);
  // las cifras que no estaban listas al construir se completan después
  const tarjetas = Array.from(g.querySelectorAll('.pt')), reales = D.filter(d => !d.g);
  [900, 2200, 4000].forEach(ms => setTimeout(() => {
    tarjetas.forEach((el, i) => {
      const x = reales[i]; if (!x || !x.n) return;
      const n = el.querySelector('.pt-n'); if (n && !n.textContent) n.textContent = dato(DATOS[x.n]);
    });
  }, ms));
  // el total del corpus llega cuando termina de contarse
  const iIdx = reales.findIndex(x => x.n === 'idx');
  if (iIdx >= 0 && tarjetas[iIdx]) {
    const n = tarjetas[iIdx].querySelector('.pt-n');
    vigilarTotal(() => { n.textContent = dato(DATOS.idx); });
  }
}

function arrancar(){ try { cabecera(); } catch(e){} try { barra(); } catch(e){} try { portal(); } catch(e){} }
if (document.readyState === 'loading') addEventListener('DOMContentLoaded', () => setTimeout(arrancar, 0));
else setTimeout(arrancar, 0);
})();
