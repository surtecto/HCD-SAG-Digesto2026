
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
