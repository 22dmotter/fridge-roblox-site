(function(){var f=document.querySelector('.sfa-filter');if(!f)return;var t=document.getElementById(f.getAttribute('data-target'));if(!t)return;
var rows=[].slice.call(t.querySelectorAll('tbody tr')),chips=[].slice.call(f.querySelectorAll('.sfa-chip')),sel=f.querySelector('select'),q=f.querySelector('input'),out=f.querySelector('.sfa-count'),rar='';
function run(){var s=(q.value||'').trim().toLowerCase(),a=sel.value,n=0;rows.forEach(function(r){var ok=(!rar||r.getAttribute('data-rar')===rar)&&(!a||r.getAttribute('data-area')===a)&&(!s||r.getAttribute('data-name').indexOf(s)>-1);r.hidden=!ok;if(ok)n++;});out.textContent=n+' of '+rows.length+' animals shown';}
chips.forEach(function(c){c.addEventListener('click',function(){rar=c.getAttribute('data-rar');chips.forEach(function(x){x.setAttribute('aria-pressed',x===c?'true':'false');});run();});});
sel.addEventListener('change',run);q.addEventListener('input',run);run();})();
