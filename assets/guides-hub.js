(function(){
var d=document,$=function(s,r){return (r||d).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||d).querySelectorAll(s))};
var hdr=$('header.top'),bar=$('.cx-bar');
function metrics(){var r=d.documentElement.style;if(hdr)r.setProperty('--hh',hdr.offsetHeight+'px');if(bar){var f=$('.cx-find',bar),chips=$('.cx-chips',bar);var h=chips?chips.offsetHeight:0;if(window.innerWidth>=760&&f)h=Math.max(h,f.offsetHeight);r.setProperty('--bh',h+'px')}}
metrics();window.addEventListener('resize',metrics);
var input=$('[data-gh-filter]'),cards=$$('[data-card]'),secs=$$('[data-cx-sec]'),wraps=$$('[data-cx-wrap]'),pins=$$('[data-pin]'),empty=$('#cx-empty'),status=$('#gh-status'),chips=$$('.cx-chip[data-f]'),active='all';
function match(c,f){if(f==='all')return true;var k=f.slice(0,2),v=f.slice(2);if(k==='t:')return(' '+c.getAttribute('data-topics')+' ').indexOf(' '+v+' ')>-1;if(k==='g:')return c.getAttribute('data-game')===v;return true}
function run(){var q=input?input.value.trim().toLowerCase():'',terms=q?q.split(/\s+/):[],shown=0,filtering=!!q||active!=='all';
 cards.forEach(function(c){var s=c.getAttribute('data-search')||'',ok=match(c,active)&&terms.every(function(t){return s.indexOf(t)>-1});c.hidden=!ok;if(ok)shown++});
 secs.forEach(function(s){s.hidden=!$$('[data-card]',s).some(function(c){return !c.hidden})});
 wraps.forEach(function(w){w.hidden=!$$('[data-cx-sec]',w).some(function(s){return !s.hidden})});
 pins.forEach(function(p){p.hidden=filtering});
 if(empty)empty.classList.toggle('show',filtering&&shown===0);
 if(status)status.textContent=filtering?(shown+' of '+cards.length+' guides'):'';
 var c2=$('#cx-count');if(c2)c2.textContent=filtering?(shown+' of '+cards.length):''}
function pick(f){active=f;chips.forEach(function(c){c.setAttribute('aria-pressed',c.getAttribute('data-f')===f?'true':'false')});run()}
chips.forEach(function(c){c.addEventListener('click',function(){var f=c.getAttribute('data-f');pick(active===f&&f!=='all'?'all':f)})});
if(input){input.addEventListener('input',run);var form=input.form;if(form)form.addEventListener('submit',function(e){e.preventDefault()});
 var m=/[?&]q=([^&]*)/.exec(location.search);if(m){try{input.value=decodeURIComponent(m[1].replace(/\+/g,' '))}catch(e){}}}
run();
var top=$('.cx-top');
if(top){var tick=false;window.addEventListener('scroll',function(){if(tick)return;tick=true;requestAnimationFrame(function(){top.classList.toggle('show',window.scrollY>700);tick=false})},{passive:true})}
})();
