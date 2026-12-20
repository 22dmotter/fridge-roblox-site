
(function(){
document.querySelectorAll('.yt[data-id]').forEach(function(box){var a=box.querySelector('a');if(!a)return;a.addEventListener('click',function(e){e.preventDefault();var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+box.dataset.id+'?autoplay=1&rel=0';f.title=box.dataset.title||'YouTube video';f.allow='accelerometer;autoplay;clipboard-write;encrypted-media;gyroscope;picture-in-picture';f.allowFullscreen=true;f.loading='lazy';box.innerHTML='';box.appendChild(f);});});
var input=document.getElementById('guide-search');if(!input)return;
var cards=[].slice.call(document.querySelectorAll('.card[data-search]'));var btns=[].slice.call(document.querySelectorAll('.filters button'));var empty=document.querySelector('.empty');var cat='all';
function run(){var q=input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);var shown=0;cards.forEach(function(c){var t=c.dataset.search;var ok=(cat==='all'||c.dataset.cat===cat)&&q.every(function(w){return t.indexOf(w)>-1});c.hidden=!ok;if(ok)shown++;});if(empty)empty.style.display=shown?'none':'block';}
btns.forEach(function(b){b.addEventListener('click',function(){cat=b.dataset.cat;btns.forEach(function(x){x.setAttribute('aria-pressed',x===b)});run();});});
var p=new URLSearchParams(location.search);if(p.get('q'))input.value=p.get('q');input.addEventListener('input',run);run();
})();
(function(){
var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var root=document.querySelector('.bg-fx');
if(!root)return;
if(reduce){root.parentNode&&root.parentNode.removeChild(root);return;}
var c=root.querySelector('canvas');
if(!c){c=document.createElement('canvas');root.appendChild(c);}
var ctx=c.getContext('2d',{alpha:true});
if(!ctx){root.parentNode&&root.parentNode.removeChild(root);return;}
var particles=[],running=false,raf=0,dpr=1,w=0,h=0,last=0;
function cap(){return window.innerWidth<640?25:60;}
function spawn(anywhere){
  var amber=Math.random()<0.55;
  return {x:Math.random()*w,y:anywhere?Math.random()*h:h+Math.random()*24,r:1+Math.random()*2,vx:(Math.random()-0.5)*8,vy:-(4+Math.random()*10),a:0.15+Math.random()*0.25,color:amber?'255,176,32':'230,238,245'};
}
function make(){var n=cap(),i;particles=[];for(i=0;i<n;i++)particles.push(spawn(true));}
function resize(){
  dpr=Math.min(window.devicePixelRatio||1,2);
  w=Math.max(1,window.innerWidth);h=Math.max(1,window.innerHeight);
  c.width=Math.floor(w*dpr);c.height=Math.floor(h*dpr);
  c.style.width=w+'px';c.style.height=h+'px';
  ctx.setTransform(dpr,0,0,dpr,0,0);
  if(particles.length!==cap())make();
}
function tick(ts){
  if(!running)return;
  var dt=last?Math.min(0.05,(ts-last)/1000):0.016,i,p;last=ts;
  ctx.clearRect(0,0,w,h);
  for(i=0;i<particles.length;i++){
    p=particles[i];
    p.vx+=(Math.random()-0.5)*2*dt;
    if(p.vx>10)p.vx=10;if(p.vx<-10)p.vx=-10;
    p.x+=p.vx*dt;p.y+=p.vy*dt;
    if(p.y+p.r<0){particles[i]=p=spawn(false);}
    if(p.x<-8)p.x=w+8;else if(p.x>w+8)p.x=-8;
    ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,Math.PI*2);
    ctx.fillStyle='rgba('+p.color+','+p.a+')';ctx.fill();
  }
  raf=requestAnimationFrame(tick);
}
function start(){if(running)return;running=true;last=0;raf=requestAnimationFrame(tick);}
function stop(){running=false;last=0;if(raf)cancelAnimationFrame(raf);}
window.addEventListener('resize',resize,{passive:true});
document.addEventListener('visibilitychange',function(){if(document.hidden)stop();else start();});
resize();start();
})();

(function(){
var tables=[].slice.call(document.querySelectorAll('table.wiki-sort'));
if(!tables.length)return;
function cellVal(cell){
  var s=((cell&& (cell.getAttribute('data-sort')||cell.textContent))||'').trim();
  var frac=s.match(/^1\/(\d+)$/);
  if(frac) return parseInt(frac[1],10);
  var num=s.replace(/[$,]/g,'');
  if(/^-?\d+(\.\d+)?x?$/.test(num)) return parseFloat(num);
  return s.toLowerCase();
}
function cmp(a,b){
  if(typeof a==='number' && typeof b==='number') return a-b;
  a=String(a); b=String(b);
  return a<b?-1:a>b?1:0;
}
tables.forEach(function(table){
  var heads=table.querySelectorAll('thead th');
  heads.forEach(function(th,idx){
    var btn=th.querySelector('button');
    if(!btn)return;
    btn.addEventListener('click',function(){
      var tbody=table.tBodies[0];
      var rows=[].slice.call(tbody.rows);
      var cur=btn.getAttribute('aria-sort');
      var dir=cur==='ascending'?'descending':'ascending';
      heads.forEach(function(h){var b=h.querySelector('button'); if(b)b.removeAttribute('aria-sort');});
      btn.setAttribute('aria-sort',dir);
      rows.sort(function(r1,r2){
        var v1=cellVal(r1.cells[idx]), v2=cellVal(r2.cells[idx]);
        var d=cmp(v1,v2);
        return dir==='ascending'?d:-d;
      });
      rows.forEach(function(r){tbody.appendChild(r);});
    });
  });
});
})();

(function(){
var input=document.getElementById('guide-search');if(!input)return;
var secs=[].slice.call(document.querySelectorAll('.hub-sec[data-hub]'));var pop=document.querySelectorAll('.hub-pinned');
function sync(){var q=input.value.trim();var act=document.querySelector('.filters button[aria-pressed="true"]');var filtering=q||(act&&act.dataset.cat!=='all');
pop.forEach(function(p){p.hidden=!!filtering;});
secs.forEach(function(s){var any=s.querySelector('.card[data-search]:not([hidden])');s.hidden=!any;});}
input.addEventListener('input',sync);[].slice.call(document.querySelectorAll('.filters button')).forEach(function(b){b.addEventListener('click',function(){setTimeout(sync,0);});});
setTimeout(sync,0);
})();

(function(){
var dd=document.querySelector('.nav-games');if(!dd)return;
var btn=dd.querySelector('.nav-dd-btn'),panel=dd.querySelector('.gm-panel'),f=dd.querySelector('.gm-filter'),empty=dd.querySelector('.gm-empty');
if(f)f.hidden=false;
var mq=window.matchMedia?window.matchMedia('(min-width:900px) and (hover:hover)'):{matches:false},t;
function set(o){btn.setAttribute('aria-expanded',o?'true':'false');dd.classList.toggle('is-open',o);}
function items(){return [].slice.call(panel.querySelectorAll('.gm-i')).filter(function(a){return !a.parentNode.hidden;});}
function filter(){var q=(f.value||'').trim().toLowerCase(),n=0;[].slice.call(panel.querySelectorAll('.gm-list li')).forEach(function(li){var a=li.firstChild,ok=!q||a.getAttribute('data-n').indexOf(q)>-1;li.hidden=!ok;if(ok)n++;});[].slice.call(panel.querySelectorAll('.gm-sec')).forEach(function(s){s.hidden=!s.querySelector('li:not([hidden])');});if(empty)empty.hidden=n>0;}
if(f)f.addEventListener('input',filter);
btn.addEventListener('click',function(e){e.stopPropagation();var o=btn.getAttribute('aria-expanded')==='true';set(!o);if(!o&&e.detail===0){var t=f||items()[0];if(t)t.focus();}});
dd.addEventListener('mouseenter',function(){if(mq.matches){clearTimeout(t);set(true);}});
dd.addEventListener('mouseleave',function(){if(mq.matches){t=setTimeout(function(){if(!dd.contains(document.activeElement)||document.activeElement===btn)set(false);},180);}});
document.addEventListener('click',function(e){if(!dd.contains(e.target))set(false);});
dd.addEventListener('focusout',function(e){if(e.relatedTarget&&!dd.contains(e.relatedTarget))set(false);});
dd.addEventListener('keydown',function(e){
 if(e.key==='Escape'){if(btn.getAttribute('aria-expanded')==='true'){set(false);btn.focus();e.stopPropagation();}return;}
 if(e.key!=='ArrowDown'&&e.key!=='ArrowUp')return;
 if(btn.getAttribute('aria-expanded')!=='true'){if(e.target===btn&&e.key==='ArrowDown'){set(true);e.preventDefault();var a=f||items()[0];if(a)a.focus();}return;}
 var seq=(f?[f]:[]).concat(items()),i=seq.indexOf(document.activeElement);
 if(i<0&&document.activeElement!==btn)return;
 e.preventDefault();var cols=(e.target.classList&&e.target.classList.contains('gm-i'))?(getComputedStyle(panel.querySelector('.gm-list')).gridTemplateColumns.split(' ').length||1):1;
 var step=e.key==='ArrowDown'?cols:-cols,n=document.activeElement===btn?0:i+step;
 if(f&&seq[i]===f)n=e.key==='ArrowDown'?1:0;
 if(n<0)n=0;if(n>=seq.length)n=seq.length-1;seq[n].focus();
});
})();

(function(){
var dd=document.querySelector('.nav-events');if(!dd)return;
var btn=dd.querySelector('.nav-dd-btn'),panel=dd.querySelector('.ev-panel');
var mq=window.matchMedia?window.matchMedia('(min-width:900px) and (hover:hover)'):{matches:false},t;
function set(o){btn.setAttribute('aria-expanded',o?'true':'false');dd.classList.toggle('is-open',o);}
function items(){return [].slice.call(panel.querySelectorAll('a'));}
btn.addEventListener('click',function(e){e.stopPropagation();var o=btn.getAttribute('aria-expanded')==='true';set(!o);if(!o&&e.detail===0){var a=items()[0];if(a)a.focus();}});
dd.addEventListener('mouseenter',function(){if(mq.matches){clearTimeout(t);set(true);}});
dd.addEventListener('mouseleave',function(){if(mq.matches){t=setTimeout(function(){if(!dd.contains(document.activeElement)||document.activeElement===btn)set(false);},180);}});
document.addEventListener('click',function(e){if(!dd.contains(e.target))set(false);});
dd.addEventListener('focusout',function(e){if(e.relatedTarget&&!dd.contains(e.relatedTarget))set(false);});
dd.addEventListener('keydown',function(e){
 if(e.key==='Escape'){if(btn.getAttribute('aria-expanded')==='true'){set(false);btn.focus();e.stopPropagation();}return;}
 if(e.key!=='ArrowDown'&&e.key!=='ArrowUp')return;
 var seq=items(),i=seq.indexOf(document.activeElement);
 if(btn.getAttribute('aria-expanded')!=='true'){if(e.target===btn&&e.key==='ArrowDown'){set(true);e.preventDefault();if(seq[0])seq[0].focus();}return;}
 if(i<0&&document.activeElement!==btn)return;
 e.preventDefault();var n=document.activeElement===btn?0:i+(e.key==='ArrowDown'?1:-1);
 if(n<0)n=0;if(n>=seq.length)n=seq.length-1;seq[n].focus();
});
})();

(function(){
var dds=[].slice.call(document.querySelectorAll('.nav-dd'));if(!dds.length)return;
var desk=window.matchMedia?window.matchMedia('(min-width:900px)'):{matches:true};
function place(dd){var p=dd.querySelector('.gm-panel,.ev-panel');if(!p)return;p.style.left='';
 if(!desk.matches||!dd.classList.contains('is-open'))return;
 var vw=document.documentElement.clientWidth,m=16,r=p.getBoundingClientRect(),dx=0;
 if(r.right>vw-m)dx=(vw-m)-r.right;
 if(r.left+dx<m)dx=m-r.left;
 if(dx)p.style.left=Math.round(dx)+'px';}
function all(){dds.forEach(place);}
if(window.MutationObserver)dds.forEach(function(dd){new MutationObserver(function(){place(dd);}).observe(dd,{attributes:true,attributeFilter:['class']});});
dds.forEach(function(dd){dd.addEventListener('click',function(){setTimeout(function(){place(dd);},0);});dd.addEventListener('mouseenter',function(){setTimeout(function(){place(dd);},0);});});
window.addEventListener('resize',all);
})();

(function(){
function wikiFitInfobox(){
  var box=document.querySelector(".wiki-infobox");
  if(!box) return;
  if(!window.matchMedia("(min-width: 900px)").matches){
    box.classList.remove("wiki-infobox-unstick");
    return;
  }
  box.classList.remove("wiki-infobox-unstick");
  var top=parseFloat(getComputedStyle(box).top);
  if(isNaN(top)) top=84;
  var budget=window.innerHeight-top-16;
  if(box.offsetHeight>budget) box.classList.add("wiki-infobox-unstick");
}
var wikiFitT;
function wikiFitSoon(){ clearTimeout(wikiFitT); wikiFitT=setTimeout(wikiFitInfobox,100); }
if(document.readyState==="complete") wikiFitInfobox();
else window.addEventListener("load", wikiFitInfobox);
window.addEventListener("resize", wikiFitSoon);
})();

(function(){
function bindSubnav(wrap){
  var nav=wrap.querySelector(".hub-subnav");
  if(!nav) return;
  var prev=wrap.querySelector(".hub-subnav-btn.prev");
  var next=wrap.querySelector(".hub-subnav-btn.next");
  function sync(){
    var max=nav.scrollWidth-nav.clientWidth;
    wrap.classList.toggle("can-left", nav.scrollLeft>2);
    wrap.classList.toggle("can-right", max>2 && nav.scrollLeft<max-2);
  }
  function go(dir){ nav.scrollBy({left:dir*Math.max(180,nav.clientWidth*0.7),behavior:"smooth"}); }
  if(prev) prev.addEventListener("click",function(){go(-1);});
  if(next) next.addEventListener("click",function(){go(1);});
  nav.addEventListener("scroll",sync,{passive:true});
  window.addEventListener("resize",sync);
  var cur=nav.querySelector("[aria-current=page]");
  if(cur) cur.scrollIntoView({inline:"center",block:"nearest",behavior:"auto"});
  sync();
  requestAnimationFrame(function(){ if(cur) cur.scrollIntoView({inline:"center",block:"nearest",behavior:"auto"}); sync(); });
}
document.querySelectorAll(".hub-subnav-wrap").forEach(bindSubnav);
})();


(function(){
  var el=document.querySelector("body.home .hr-board .hr-total b");
  if(!el) return;
  var raw=el.textContent.trim();
  var target=parseInt(raw.replace(/[^0-9]/g,""),10);
  if(!isFinite(target)||target<=0) return;
  var reduce=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if(reduce||!("IntersectionObserver" in window)||!window.requestAnimationFrame) return;
  // Reserve the width of the final number so the label beside it does not shift while counting.
  el.style.minWidth=raw.length+"ch";
  el.classList.add("hr-count");
  var DUR=1200, started=false;
  function easeOut(t){return 1-(1-t)*(1-t)*(1-t);}
  function run(){
    if(started) return;
    started=true;
    var t0=null;
    el.textContent="0";
    function frame(ts){
      if(t0===null) t0=ts;
      var p=Math.min(1,(ts-t0)/DUR);
      el.textContent=p<1?String(Math.round(target*easeOut(p))):raw;
      if(p<1) requestAnimationFrame(frame);
    }
    requestAnimationFrame(frame);
  }
  var io=new IntersectionObserver(function(entries){
    for(var i=0;i<entries.length;i++){
      if(entries[i].isIntersecting){ io.disconnect(); run(); break; }
    }
  },{threshold:0.35});
  io.observe(el.closest(".hr-board")||el);
})();

(function(){
var box=document.querySelector('.gs-filter');if(!box)return;
var h=document.getElementById('game-items');if(!h)return;
var tbl=null,n=h.nextElementSibling;while(n&&!tbl){if(n.matches&&n.matches('.tw'))tbl=n;else if(n.querySelector)tbl=n.querySelector('.tw');n=n.nextElementSibling;}
if(!tbl)return;
var rows=[].slice.call(tbl.querySelectorAll('tbody tr[data-gs]')),inp=box.querySelector('input'),out=box.querySelector('.gs-filter-n');
box.hidden=false;
function run(){var q=inp.value.trim().toLowerCase(),c=0;rows.forEach(function(r){var ok=!q||r.getAttribute('data-gs').indexOf(q)>-1;r.hidden=!ok;if(ok)c++;});
out.textContent=q?(c?c+' of '+rows.length+' featured games match':'No featured game or item matches that name.'):'';}
inp.addEventListener('input',run);
})();
