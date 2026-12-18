
(function(){
function openHash(){var id=decodeURIComponent(location.hash.slice(1));if(!id)return;var e=document.getElementById(id);var d=e&&e.closest('details');if(d&&!d.open){d.open=true;}}
openHash();window.addEventListener('hashchange',openHash);
var root=document.getElementById('ih');if(!root||root.getAttribute('data-page')!=='1'||!window.fetch)return;
var mode=root.getAttribute('data-mode'),lock=root.getAttribute('data-cat')||'all',BATCH=+root.getAttribute('data-batch')||24;
var grid=document.getElementById('ih-grid'),qEls=[].slice.call(document.querySelectorAll('.ih-qin')),sortEl=document.getElementById('ih-sort'),
countEl=root.querySelector('.ih-count'),more=root.querySelector('.ih-more'),empty=root.querySelector('.ih-empty'),pager=root.querySelector('.ih-pager'),
foundEl=document.querySelector('.ix-found'),hdr=document.querySelector('header.top');
var sBtns=[].slice.call(root.querySelectorAll('[data-status]')),cLinks=[].slice.call(root.querySelectorAll('.ih-cats a[data-cat]'));
var st={q:'',status:'all',cat:lock,sort:'new',shown:BATCH},all=[],timer;
var ESC={'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'};
var CH={free:'Free',paid:'On sale',limited:'Limited',offsale:'Off sale'};
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return ESC[c];});}
function norm(s){s=String(s).toLowerCase();return s.normalize?s.normalize('NFD').replace(/[\u0300-\u036f]/g,''):s;}
function card(it){return '<li class="ip-card ip-k-'+it.s+(it.e?' ip-ev':'')+'"><span class="ip-img"><img src="'+esc(it.i)+'" width="420" height="420" alt="'+esc(it.n)+' Roblox item thumbnail" loading="lazy" decoding="async"><span class="ip-chip">'+CH[it.s]+'</span>'+(it.e?'<span class="ip-ev-chip" title="Giftsplosion 2026 event item">Event</span>':'')+'</span><div class="ip-b"><p class="ip-t">'+esc(it.t)+'</p><h3><a href="'+esc(it.u)+'">'+esc(it.n)+'</a></h3><div class="ip-pr"><span class="ip-badge '+it.k+'">'+esc(it.b)+'</span>'+(it.e?'<span class="ip-badge ip-event" title="Giftsplosion 2026 event item"><span class="ip-ev-l">Giftsplosion</span><span class="ip-ev-s">Event</span></span>':'')+(it.d?'<span class="ip-dis">Value disputed</span>':'')+'</div><span class="ip-go">How to get it \u2192</span></div></li>';}
function ok(it,skip){
 if(skip!=='q'&&st.q){var w=norm(st.q).split(/\s+/);for(var i=0;i<w.length;i++){if(w[i]&&it.q.indexOf(w[i])<0)return false;}}
 if(skip!=='status'&&st.status!=='all'&&(st.status==='event'?!it.e:it.g!==st.status))return false;
 if(skip!=='cat'&&st.cat!=='all'&&it.c!==st.cat)return false;return true;}
function nl(x,y,d){if(x==null&&y==null)return 0;if(x==null)return 1;if(y==null)return -1;return d*(x-y);}
var SORT={'new':function(a,b){return a.a<b.a?1:a.a>b.a?-1:a.o-b.o;},
 'name':function(a,b){return a.n.localeCompare(b.n);},
 'price-asc':function(a,b){return nl(a.p,b.p,1)||a.n.localeCompare(b.n);},
 'price-desc':function(a,b){return nl(a.p,b.p,-1)||a.n.localeCompare(b.n);},
 'rap':function(a,b){return nl(a.r,b.r,-1)||a.n.localeCompare(b.n);}};
function sync(){if(!history.replaceState)return;var p=new URLSearchParams();if(st.q)p.set('q',st.q);if(st.status!=='all')p.set('status',st.status);
 if(mode==='hub'&&st.cat!=='all')p.set('cat',st.cat);if(st.sort!=='new')p.set('sort',st.sort);var s=p.toString();history.replaceState(null,'',location.pathname+(s?'?'+s:'')+location.hash);}
function render(){
 var list=all.filter(function(it){return ok(it);});list.sort(SORT[st.sort]||SORT['new']);
 var n=Math.min(st.shown,list.length);grid.innerHTML=list.slice(0,n).map(card).join('');
 countEl.textContent=list.length?(n<list.length?'Showing '+n+' of '+list.length+' items':'Showing all '+list.length+(list.length===1?' item':' items')):'No items match these filters';
 if(foundEl){foundEl.hidden=!st.q;foundEl.querySelector('.ih-fn').textContent=list.length+(list.length===1?' match':' matches');}
 empty.hidden=list.length>0;more.hidden=n>=list.length;more.textContent='Load more ('+(list.length-n)+' left)';
 sBtns.forEach(function(b){var s=b.getAttribute('data-status'),c=all.filter(function(it){return ok(it,'status')&&(s==='all'||(s==='event'?it.e:it.g===s));}).length;
  b.querySelector('.ih-n').textContent=c;b.setAttribute('aria-pressed',s===st.status?'true':'false');});
 if(mode==='hub')cLinks.forEach(function(a){var c=a.getAttribute('data-cat'),k=all.filter(function(it){return ok(it,'cat')&&(c==='all'||it.c===c);}).length;
  a.querySelector('.ih-n').textContent=k;if(c===st.cat){a.classList.add('is-on');a.setAttribute('aria-current','true');}else{a.classList.remove('is-on');a.removeAttribute('aria-current');}});
 sync();}
function reset(){st.shown=BATCH;render();}
function offs(){var pos=hdr?getComputedStyle(hdr).position:'';root.style.setProperty('--ih-top',(pos==='sticky'||pos==='fixed')?hdr.offsetHeight+'px':'0px');}
offs();window.addEventListener('resize',offs);
function reveal(){[].forEach.call(document.querySelectorAll('[data-js]'),function(e){e.hidden=false;});}
fetch(root.getAttribute('data-index'),{credentials:'same-origin'}).then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(d){
 all=d.items.map(function(it){it.q=norm(it.q);return it;});
 if(lock!=='all')all=all.filter(function(it){return it.c===lock;});
 var p=new URLSearchParams(location.search);
 if(p.get('q'))st.q=p.get('q');if(['free','paid','offsale','event'].indexOf(p.get('status'))>=0)st.status=p.get('status');
 if(mode==='hub'&&p.get('cat')&&cLinks.some(function(a){return a.getAttribute('data-cat')===p.get('cat');}))st.cat=p.get('cat');
 if(SORT[p.get('sort')])st.sort=p.get('sort');
 qEls.forEach(function(e){e.value=st.q;});sortEl.value=st.sort;reveal();offs();if(pager)pager.hidden=true;render();
 var on=root.querySelector('.ih-cats a.is-on');if(on&&on.parentNode.offsetLeft>0){var ul=on.closest('ul');ul.scrollLeft=Math.max(0,on.parentNode.offsetLeft-ul.offsetLeft-16);}
}).catch(function(e){root.setAttribute('data-ih-error',String(e&&e.message||e));});
function setQ(v,from){st.q=v.trim();qEls.forEach(function(e){if(e!==from)e.value=v;});reset();}
qEls.forEach(function(e){e.addEventListener('input',function(){clearTimeout(timer);timer=setTimeout(function(){setQ(e.value,e);},120);});
 e.closest('form').addEventListener('submit',function(ev){ev.preventDefault();setQ(e.value,e);var t=document.getElementById('items');if(t&&e.closest('form').hasAttribute('data-scroll')&&t.scrollIntoView)t.scrollIntoView({behavior:'smooth',block:'start'});});});
sortEl.addEventListener('change',function(){st.sort=sortEl.value;reset();});
sBtns.forEach(function(b){b.addEventListener('click',function(){st.status=b.getAttribute('data-status');reset();});});
if(mode==='hub')cLinks.forEach(function(a){a.addEventListener('click',function(e){if(!all.length||e.metaKey||e.ctrlKey||e.shiftKey)return;e.preventDefault();st.cat=a.getAttribute('data-cat');reset();});});
more.addEventListener('click',function(){st.shown+=BATCH;render();});
empty.querySelector('button').addEventListener('click',function(){st.q='';qEls.forEach(function(e){e.value='';});st.status='all';if(mode==='hub')st.cat='all';reset();});
})();
