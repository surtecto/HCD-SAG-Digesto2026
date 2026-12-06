(function(){
  var $=function(i){return document.getElementById(i)}, T=$('tn'); if(!T) return;
  var R=[].slice.call(T.tBodies[0].rows), n=function(s){return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'')};
  R.forEach(function(r){r.__t=n(r.textContent)});
  function f(){ var q=n($('fq').value.trim()).split(/\s+/).filter(Boolean), p=$('fp').value, e=$('fe').value, u=$('ff').value, c=0;
    R.forEach(function(r){ var ok=(!p||r.dataset.per===p)&&(!e||r.dataset.est===e)&&(!u||r.dataset.fu===u)&&q.every(function(w){return r.__t.indexOf(w)>=0}); r.hidden=!ok; if(ok)c++ });
    $('cu').textContent=c===R.length?R.length+' normas':c+' de '+R.length+' normas'+(c?'':' · ninguna coincide con el filtro'); }
  ['fq','fp','fe','ff'].forEach(function(i){$(i).addEventListener(i==='fq'?'input':'change',f)});
  document.querySelectorAll('.irn').forEach(function(a){a.addEventListener('click',function(){ $('fq').value='';$('fe').value='';$('ff').value='';$('fp').value=a.dataset.per;f() })});
  f();
})();
