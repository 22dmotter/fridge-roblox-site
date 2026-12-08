(function(){
var d=document,$=function(s,r){return (r||d).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||d).querySelectorAll(s))};
var hdr=$('header.top'),bar=$('.cx-bar');
function metrics(){var r=d.documentElement.style;if(hdr)r.setProperty('--hh',hdr.offsetHeight+'px');if(bar){var f=$('.cx-find',bar),chips=$('.cx-chips',bar);var h=chips?chips.offsetHeight:0;if(window.innerWidth>=760&&f)h=Math.max(h,f.offsetHeight);r.setProperty('--bh',h+'px')}}
metrics();window.addEventListener('resize',metrics);
/* copy buttons */
function flash(b,ok){var t=b.textContent;b.textContent=ok?'Copied':'Press Ctrl+C';b.classList.toggle('done',ok);setTimeout(function(){b.textContent='Copy';b.classList.remove('done')},1400)}
function legacy(text){var a=d.createElement('textarea');a.value=text;a.setAttribute('readonly','');a.style.position='fixed';a.style.opacity='0';d.body.appendChild(a);a.select();var ok=false;try{ok=d.execCommand('copy')}catch(e){}d.body.removeChild(a);return ok}
$$('.cx-copy').forEach(function(b){b.hidden=false;b.addEventListener('click',function(){var text=b.getAttribute('data-copy');if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(text).then(function(){flash(b,true)},function(){flash(b,legacy(text))})}else flash(b,legacy(text))})});
/* filter (text search, plus optional category chips with data-filter) */
var input=$('[data-cx-filter]'),fchips=$$('.cx-chip[data-filter]'),filt='all';
function setFilt(f){filt=f;fchips.forEach(function(c){c.setAttribute('aria-pressed',c.getAttribute('data-filter')===f?'true':'false')})}
if(input||fchips.length){
 var items=input?$$(input.getAttribute('data-items')):$$('[data-card],[data-card-chip]'),secs=$$('[data-cx-sec]'),wraps=$$('[data-cx-wrap]'),empty=$('#cx-empty'),count=$('#cx-count');
 var total=items.filter(function(e){return e.hasAttribute('data-card')}).length||items.length;
 function kindOk(e){if(filt==='all')return true;var k=' '+(e.getAttribute('data-kind')||'')+' ';return k.indexOf(' '+filt+' ')>-1}
 function run(){var q=input?input.value.trim().toLowerCase():'',terms=q?q.split(/\s+/):[],shown=0,hits=0,filtering=!!q||filt!=='all';
  items.forEach(function(e){var s=e.getAttribute('data-search')||'',ok=terms.every(function(t){return s.indexOf(t)>-1})&&kindOk(e);e.hidden=!ok;if(ok&&(e.hasAttribute('data-card')||!d.querySelector('[data-card]')))shown++;if(ok&&(e.hasAttribute('data-card')||e.hasAttribute('data-promo')||!d.querySelector('[data-card]')))hits++});
  secs.forEach(function(s){var any=$$('[data-card],[data-ref]',s).some(function(e){return !e.hidden});s.hidden=!any&&filtering});
  /* hide a chip-group label when every chip under it is filtered out */
  var lis=$$('.cx-chips>li');lis.forEach(function(l,i){if(!l.hasAttribute('data-grp'))return;var any=false;for(var j=i+1;j<lis.length&&!lis[j].hasAttribute('data-grp');j++){if(!lis[j].hidden){any=true;break}}l.hidden=!any&&filtering});
  wraps.forEach(function(w){w.hidden=!$$('[data-cx-sec]',w).some(function(s){return !s.hidden})&&filtering});
  if(empty)empty.classList.toggle('show',filtering&&hits===0);
  if(count)count.textContent=filtering?(shown+' of '+total+' games'):'';
 }
 fchips.forEach(function(c){c.addEventListener('click',function(ev){ev.preventDefault();var f=c.getAttribute('data-filter');setFilt(filt===f&&f!=='all'?'all':f);run()})});
 if(input){input.addEventListener('input',run);var form=input.form;if(form)form.addEventListener('submit',function(e){e.preventDefault()});}
 run();
}
/* scroll spy: highlight the chip for the game card under the bar and keep it visible in the bar */
var chips=$$('.cx-chip[data-for]');
if(chips.length&&bar){
 var byId={};chips.forEach(function(c){byId[c.getAttribute('data-for')]=c});
 var cards=$$('[data-card]').filter(function(e){return e.id&&byId[e.id]}),cur=null,list=$('.cx-chips'),busy=false,lock=0;
 function mark(c){if(c===cur)return;if(cur)cur.removeAttribute('aria-current');cur=c;if(!c)return;c.setAttribute('aria-current','true');
  if(list&&list.scrollWidth>list.clientWidth){var l=c.parentNode.offsetLeft-list.offsetLeft-24;list.scrollTo({left:Math.max(0,l),behavior:'smooth'})}}
 chips.forEach(function(c){c.addEventListener('click',function(){lock=Date.now()+1800;mark(c)})});
 function spy(){busy=false;if(Date.now()<lock)return;var line=bar.getBoundingClientRect().bottom+28,best=null,bt=-1e9;
  if(bar.getBoundingClientRect().top>(parseFloat(getComputedStyle(d.body).getPropertyValue("--hh"))||0)+2){mark(null);return}
  cards.forEach(function(e){if(e.hidden)return;var t=e.getBoundingClientRect().top;if(t<=line&&t>bt){bt=t;best=e}});
  mark(best?byId[best.id]:null)}
 window.addEventListener('scroll',function(){if(!busy){busy=true;requestAnimationFrame(spy)}},{passive:true});spy();
}
/* back to top */
var top=$('.cx-top');
if(top){var tick=false;window.addEventListener('scroll',function(){if(tick)return;tick=true;requestAnimationFrame(function(){top.classList.toggle('show',window.scrollY>700);tick=false})},{passive:true})}
})();
