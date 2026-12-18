"""Roblox items hub: the browse block on roblox-items.html, the category pages (roblox-items-<category>.html),
static pagination pages for crawlers and no-JS readers, the search index (assets/items-index.json) and the
small script that adds search, filters, sort and "Load more" (assets/items-hub.js).

How it scales: every page is plain HTML first. PAGE_SIZE cards are rendered per static page, and extra pages
(roblox-items-page-2.html, roblox-items-hats-page-2.html, ...) are generated with noindex,follow so crawlers can
reach every item without thin pages landing in the index. With JavaScript, page 1 loads the full index once and
filters it in the browser, showing PAGE_SIZE cards at a time behind a "Load more" button."""
import hashlib as _hl
import html as _h
import json as _json
import re as _re

import itempageslib as IPL
import itemsdata as D

PAGE_SIZE = 24                      # cards per static page and per "Load more" batch
HUB_SLUG = "roblox-items.html"
INDEX_PATH = "assets/items-index.json"
JS_PATH = "assets/items-hub.js"
# The hub layout itself changed on this date; the hub's "Last updated" is the later of this and the newest item check.
HUB_MOD_TZ = "2026-12-12T15:57:00-05:00"
HUB_MOD_ISO = HUB_MOD_TZ[:10]

ITEMS = IPL.ITEMS
CATEGORIES = [c for c in IPL.CATEGORIES]
CAT_BY_ID = {c["id"]: c for c in CATEGORIES}
GROUP_OF = {"free": "free", "paid": "paid", "limited": "offsale", "offsale": "offsale"}
SORTS = [("new", "Newest added"), ("name", "Name A\u2013Z"), ("price-asc", "Price: low to high"),
         ("price-desc", "Price: high to low"), ("rap", "RAP: high to low")]


def esc(s):
    return _h.escape(str(s), quote=True)


def default_order(items):
    """Static order = the script's default sort: newest added first, then data-file order."""
    pos = {id(i): n for n, i in enumerate(ITEMS)}
    return sorted(items, key=lambda i: (-_ts(i["pub"]), pos[id(i)]))


def _ts(iso):
    import datetime as dt
    return dt.datetime.fromisoformat(iso).timestamp()


def cats_in_use():
    """Categories that have at least one item, in data/item_categories.json order."""
    used = {i["category"] for i in ITEMS}
    return [c for c in CATEGORIES if c["id"] in used]


def items_in(cat_id=None):
    return [i for i in ITEMS if cat_id is None or i["category"] == cat_id]


def page_slug(base_slug, n):
    return base_slug if n == 1 else base_slug.replace(".html", f"-page-{n}.html")


def paginate(items):
    pages = [items[i:i + PAGE_SIZE] for i in range(0, len(items), PAGE_SIZE)] or [[]]
    return pages


def card(it):
    return IPL.card(it)


# ----------------------------------------------------------------------------- search index + script
def index_json():
    pos = {id(i): n for n, i in enumerate(ITEMS)}
    rows = []
    for it in default_order(ITEMS):
        cat = CAT_BY_ID[it["category"]]
        rows.append({
            "u": it["slug"], "n": it["name"], "c": it["category"], "g": GROUP_OF[it["kind"]],
            "t": it["type_label"], "b": it["badge"],
            "k": {"free": "ip-free", "paid": "ip-paid", "limited": "ip-ltd", "offsale": "ip-ltd"}[it["kind"]],
            "s": it["kind"], "e": 1 if it.get("event") else 0, "d": 1 if it.get("value_disputed") else 0,
            "i": it["img"], "p": D.sort_value(it), "r": it.get("rap"), "a": it["pub"], "o": pos[id(it)],
            "q": " ".join([it["name"], it["type_label"], cat["label"], cat["singular"], it["creator"], it["key"].replace("-", " "), "event " + it["event"] if it.get("event") else ""]).lower(),
        })
    return _json.dumps({"v": 2, "items": rows}, ensure_ascii=False, separators=(",", ":"))


def ver(text):
    return _hl.md5(text.encode("utf-8")).hexdigest()[:8]


JS = r"""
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
"""

CSS = r"""
/* ===== Roblox items hub (ih-): category tiles, sticky filter bar, search, pager ===== */
.ih{scroll-margin-top:80px}
.ih .sx-intro{max-width:70ch;margin:0 0 14px;color:var(--mut);font-size:.95rem;line-height:1.6}
[data-js][hidden]{display:none!important}
#items{scroll-margin-top:calc(var(--ih-top,0px) + 12px)}
.ih-cats-wrap{position:relative;margin:2px 0 0}
.ih-cats{display:flex;gap:10px;list-style:none;margin:0;padding:4px 2px 14px;overflow-x:auto;overscroll-behavior-x:contain;scroll-snap-type:x proximity;scrollbar-width:none;-webkit-overflow-scrolling:touch;-webkit-mask-image:linear-gradient(90deg,#000 0,#000 calc(100% - 26px),transparent 100%);mask-image:linear-gradient(90deg,#000 0,#000 calc(100% - 26px),transparent 100%)}
.ih-cats::-webkit-scrollbar{display:none}
.ih-cats li{flex:0 0 108px;scroll-snap-align:start}
.ih-cats li:last-child{margin-right:24px}
.ih-cats a{position:relative;display:flex;flex-direction:column;align-items:center;gap:9px;height:100%;padding:14px 8px 12px;border-radius:16px;background:rgba(255,255,255,.03);border:1px solid var(--hl2);color:#e6eef5;font-weight:600;font-size:.86rem;line-height:1.2;text-align:center;text-decoration:none;transition:border-color .16s,transform .16s,background .16s}
.ih-cats a:hover{border-color:var(--acc);transform:translateY(-2px);color:#fff}
.ih-cats a:active{transform:none}
.ix-th{display:grid;place-items:center;width:64px;height:64px;border-radius:16px;background:rgba(255,255,255,.03);color:var(--acc);overflow:hidden}
.ix-th img{display:block;width:100%;height:100%;object-fit:contain;padding:4px}
.ih-cats .ih-n{position:absolute;top:8px;right:8px;min-width:24px;padding:1px 7px;border-radius:999px;background:rgba(10,15,20,.82);border:1px solid var(--hl2);font-size:.72rem;font-weight:600;color:var(--mut)}
.ih-cats a.is-on{border-color:var(--acc);background:rgba(255,255,255,.03);box-shadow:0 0 0 1px var(--acc) inset}
.ih-cats a.is-on .ih-n{background:var(--acc);border-color:var(--acc);color:var(--ink)}
.ih-search{display:flex;margin:0 0 10px}
.ih-search input{flex:1;min-width:0;background:var(--bg2);border:1px solid var(--hl2);color:var(--txt);border-radius:999px;padding:12px 18px;font:inherit;font-size:16px}
.ih-search input:focus{outline:2px solid var(--acc);border-color:transparent}
.ih-bar{position:sticky;top:var(--ih-top,0px);z-index:4;margin:2px -6px 0;padding:6px 6px 8px;background:rgba(255,255,255,.03)}
.ih-status{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:4px;padding:4px;background:#131d28;border:1px solid var(--hl2);border-radius:14px;box-shadow:0 6px 18px rgba(0,0,0,.35)}
.ih-status button{--dc:var(--acc);display:inline-flex;align-items:center;justify-content:center;gap:5px;min-height:42px;padding:6px 2px;border:0;border-radius:10px;background:transparent;color:#cbd8e3;font:inherit;font-weight:600;font-size:.8rem;white-space:nowrap;cursor:pointer;transition:background .15s,color .15s}
.ih-status button:before{content:"";flex:none;width:8px;height:8px;border-radius:50%;background:var(--dc)}
.ih-status button.s-free{--dc:#4ade80}.ih-status button.s-paid{--dc:#ffc966}.ih-status button.s-off{--dc:#c4b5fd}
.ih-status button.s-event{--dc:#7dd3fc}
.ih-status button .ih-n{font-size:.7rem;font-weight:600;color:var(--mut)}
.ih-status button:hover{background:rgba(255,255,255,.06)}
.ih-status button[aria-pressed=true]{background:var(--dc);color:var(--ink)}
.ih-status button[aria-pressed=true]:before{background:var(--ink)}
.ih-status button[aria-pressed=true] .ih-n{color:var(--ink)}
.ih-meta{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px 12px;margin:6px 0 14px}
.ih-count{margin:0;font-size:.88rem;color:var(--mut);font-weight:600}
.ih-sort{display:inline-flex;align-items:center;gap:8px;font-size:.82rem;color:var(--mut);font-weight:600;letter-spacing:0}
.ih-sort select{background:#131d28;border:1px solid var(--hl2);color:var(--txt);border-radius:10px;padding:8px 10px;font:inherit;font-size:.9rem;font-weight:600;letter-spacing:0;text-transform:none;min-height:40px}
.ih-empty{background:var(--card);border:1px dashed var(--hl2);border-radius:16px;padding:22px;text-align:center;color:#cbd8e3}
.ih-empty button{margin-left:6px;background:none;border:0;color:var(--acc);font:inherit;font-weight:600;cursor:pointer;text-decoration:underline}
.ih-more{display:block;margin:18px auto 0;min-width:240px;font:inherit;font-weight:600;cursor:pointer}
.ih-more[hidden],.ih-empty[hidden],.ih-pager[hidden]{display:none}
.ih-pager{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:20px 0 0}
.ih-pager a,.ih-pager span{display:inline-flex;align-items:center;justify-content:center;min-width:42px;min-height:42px;padding:0 12px;border-radius:999px;border:1px solid var(--hl2);background:var(--card);color:#e6eef5;font-weight:600;text-decoration:none}
.ih-pager .ih-gap{border:0;background:none;min-width:20px;padding:0}.ih-pager span[aria-current]{background:var(--acc);border-color:var(--acc);color:var(--ink)}
.ih-catgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;list-style:none;margin:0;padding:0}
.ih-catgrid a{display:flex;flex-direction:column;gap:2px;padding:14px 16px;background:rgba(255,255,255,.03);border:1px solid var(--hl2);border-radius:14px;text-decoration:none;color:#fff;font-weight:600;box-shadow:var(--sh);transition:border-color .16s,transform .16s}
.ih-catgrid a:hover{border-color:var(--acc);transform:translateY(-2px)}
.ih-catgrid a span{font-size:.8rem;color:var(--mut);font-weight:600}
@media(min-width:640px){.ih-catgrid{grid-template-columns:repeat(4,minmax(0,1fr))}.ih-status button{font-size:.88rem;gap:7px}.ih-status button .ih-n{font-size:.76rem}}
@media(min-width:960px){.ih-cats{display:grid;grid-template-columns:repeat(auto-fit,minmax(104px,1fr));overflow:visible;-webkit-mask-image:none;mask-image:none;padding-bottom:6px}.ih-cats li,.ih-cats li:last-child{flex:none;margin-right:0}.ih-bar{margin:2px 0 0;padding-left:0;padding-right:0}.ih-status{max-width:560px}}
@media(prefers-reduced-motion:reduce){.ih-cats a,.ih-catgrid a,.ip-card,.ip-card img{transition:none!important}}
"""


# ----------------------------------------------------------------------------- HTML blocks
_SVG = '<svg viewBox="0 0 24 24" width="34" height="34" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round">%s</svg>'
# Categories whose thumbnails are weak (grey figures, dark clothing) get a drawn icon instead.
_CAT_ICONS = {
    "clothing": _SVG % '<path d="M8.5 3 3 6.2l2 4 2-1V21h10V9.2l2 1 2-4L15.5 3a3.6 3.6 0 0 1-7 0z"/>',
    "animation": _SVG % '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m10 9 5 3-5 3z"/>',
    "emote": _SVG % '<circle cx="12" cy="12" r="9"/><path d="M8.5 14.5c1 1.5 2.2 2.2 3.5 2.2s2.5-.7 3.5-2.2M9 9.5h.01M15 9.5h.01"/>',
    "bundle": _SVG % '<path d="M12 3 3.5 7.5v9L12 21l8.5-4.5v-9z"/><path d="M3.5 7.5 12 12l8.5-4.5M12 12v9"/>',
}
_ALL_ICON = ('<svg viewBox="0 0 24 24" width="30" height="30" aria-hidden="true" fill="currentColor"><rect x="3" y="3" width="8" height="8" rx="2"/>'
             '<rect x="13" y="3" width="8" height="8" rx="2"/><rect x="3" y="13" width="8" height="8" rx="2"/><rect x="13" y="13" width="8" height="8" rx="2"/></svg>')


def _cat_chips(active="all", counts=None):
    """Category tiles: a thumbnail of the newest item in the category, its name and its item count.
    They stay real links (category pages); the script turns them into filters on the hub."""
    allc = len(ITEMS)
    out = [f'<li><a href="{HUB_SLUG}" data-cat="all"{" class=\"is-on\" aria-current=\"page\"" if active == "all" else ""}>'
           f'<span class="ix-th">{_ALL_ICON}</span>All items<span class="ih-n">{allc}</span></a></li>']
    for c in cats_in_use():
        its = items_in(c["id"])
        n = len(its)
        thumb = default_order(its)[0]["img"]
        inner = _CAT_ICONS.get(c["id"]) or f'<img src="{thumb}" width="64" height="64" alt="" loading="lazy" decoding="async">'
        on = ' class="is-on" aria-current="page"' if active == c["id"] else ""
        out.append(f'<li><a href="{c["slug"]}" data-cat="{c["id"]}"{on}><span class="ix-th">{inner}</span>'
                   f'{esc(c["label"])}<span class="ih-n">{n}</span></a></li>')
    return '<nav class="ih-cats-wrap" aria-label="Item categories"><ul class="ih-cats">' + "".join(out) + "</ul></nav>"


def _bar(scope_items, with_search):
    """Search (category pages only; the hub has it in the hero), the sticky price filter, and the count + sort line."""
    cnt = {g: sum(1 for i in scope_items if GROUP_OF[i["kind"]] == g) for g in ("free", "paid", "offsale")}
    btn = (f'<button type="button" data-status="all" aria-pressed="true">All <span class="ih-n">{len(scope_items)}</span></button>'
           + "".join(f'<button type="button" class="s-{cls}" data-status="{g}" aria-pressed="false">{lbl} <span class="ih-n">{cnt[g]}</span></button>'
                     for g, lbl, cls in (("free", "Free", "free"), ("paid", "Paid", "paid"), ("offsale", "Off sale", "off")))
           + f'<button type="button" class="s-event" data-status="event" aria-pressed="false">Event <span class="ih-n">{sum(1 for i in scope_items if i.get("event"))}</span></button>')
    opts = "".join(f'<option value="{v}">{esc(t)}</option>' for v, t in SORTS)
    search = ('<form class="ih-search" role="search" action="#items" onsubmit="return false" data-js hidden>'
              '<label class="skip" for="ih-q">Search items</label>'
              '<input id="ih-q" class="ih-qin" type="search" placeholder="Search items by name or type\u2026" autocomplete="off" enterkeyhint="search"></form>') if with_search else ""
    bar = f'<div class="ih-bar" data-js hidden><div class="ih-status" role="group" aria-label="Filter by price">{btn}</div></div>'
    return search, bar, opts


def _pager(base_slug, n, pages):
    if pages <= 1:
        return ""
    parts = []
    if n > 1:
        parts.append(f'<a href="{page_slug(base_slug, n - 1)}" rel="prev">\u2190 Prev</a>')
    # First, last and two either side of the current page, with gaps marked, so the pager stays short at any size.
    keep = sorted({1, pages} | {k for k in range(n - 2, n + 3) if 1 <= k <= pages})
    prev = 0
    for k in keep:
        if k - prev > 1:
            parts.append('<span class="ih-gap" aria-hidden="true">\u2026</span>')
        parts.append(f'<span aria-current="page">{k}</span>' if k == n else f'<a href="{page_slug(base_slug, k)}">{k}</a>')
        prev = k
    if n < pages:
        parts.append(f'<a href="{page_slug(base_slug, n + 1)}" rel="next">Next \u2192</a>')
    return f'<nav class="ih-pager" aria-label="Item list pages">{"".join(parts)}</nav>'


def browse(scope, n, heading, intro, base_slug, mode, cat_id="all"):
    """The browse block: category tiles, sticky price filter, count and sort, the card grid, Load more, pager."""
    pages = paginate(default_order(scope))
    cards = "".join(card(i) for i in pages[n - 1])
    shown = len(pages[n - 1])
    start = (n - 1) * PAGE_SIZE
    count = (f"Showing {start + 1}\u2013{start + shown} of {len(scope)} items" if len(pages) > 1 else f"Showing all {len(scope)} items")
    idx_ver = ver(index_json())
    search, bar, opts = _bar(scope, with_search=(mode != "hub"))
    meta = (f'<div class="ih-meta"><p class="ih-count" aria-live="polite">{count}</p>'
            f'<label class="ih-sort" for="ih-sort" data-js hidden>Sort<select id="ih-sort">{opts}</select></label></div>')
    return (f'<section class="sx ih" id="ih" aria-labelledby="items-h" data-mode="{mode}" data-cat="{cat_id}" data-page="{n}" data-batch="{PAGE_SIZE}" data-index="{INDEX_PATH}?v={idx_ver}">'
            f'<div class="sx-h" id="items"><h2 id="items-h">{esc(heading)}</h2></div>'
            f'<p class="sx-intro">{intro}</p>{_cat_chips(cat_id)}{search}{bar}{meta}'
            f'<ul class="ip-grid ih-grid" id="ih-grid">{cards}</ul>'
            '<p class="ih-empty" hidden>No items match these filters. <button type="button">Clear filters</button></p>'
            '<button type="button" class="btn ghost ih-more" hidden>Load more</button>'
            f'{_pager(base_slug, n, len(pages))}</section>'
            f'<script src="{JS_PATH}?v={ver(JS)}" defer></script>')


def hub_intro():
    return (f'Newest guides come first. Pick a category tile, filter by price, or open any card for the item ID, the price and the steps to get it. '
            f'Prices were last checked on {IPL.LATEST_HUMAN}. Free and paid prices are Roblox\'s own, Limited items show RAP, and item images come from Roblox.')


def hub_browse(n=1):
    return browse(ITEMS, n, "Browse Roblox items", hub_intro(), HUB_SLUG, "hub")


def category_grid():
    lis = "".join(f'<li><a href="{c["slug"]}">{esc(c["label"])}<span>{len(items_in(c["id"]))} item{"s" if len(items_in(c["id"])) != 1 else ""}</span></a></li>' for c in cats_in_use())
    return f'<ul class="ih-catgrid">{lis}</ul>'


def hub_pages():
    """Number of static hub pages (page 1 is roblox-items.html)."""
    return len(paginate(ITEMS))


# ----------------------------------------------------------------------------- category pages
def cat_dates(c):
    its = items_in(c["id"])
    last = max(i["checked_iso"] for i in its)
    mod = max([i["mod_tz"] for i in its] + [c["published"]], key=_ts)
    return last, D.human(last), mod


def word_count_text(paras):
    return len(_re.findall(r"[A-Za-z0-9][A-Za-z0-9'\u2019\-,.]*", " ".join(paras)))


def cat_word_count(c):
    """Own-words intro only (cards and source lists do not count toward the 250-word rule)."""
    return word_count_text(c["intro"])


def _sec(i, h, inner):
    return (f'<section class="sx" id="{i}" aria-labelledby="{i}-h"><div class="sx-h"><h2 id="{i}-h">{h}</h2>'
            f'<a class="sx-top" href="#top">Back to top <span aria-hidden="true">\u2191</span></a></div>{inner}</section>')


def cat_body(c, byline_html, n=1):
    scope = items_in(c["id"])
    base = c["slug"]
    pages = len(paginate(scope))
    h1 = c["h1"] if n == 1 else f'{c["label"]}: page {n} of {pages}'
    lede = c["intro"][0] if n == 1 else f'More Roblox {c["label"].lower()} from our item guides. This is page {n} of {pages}.'
    hero = (f'<section class="hh" id="top"><div class="wrap">{{CRUMBS}}<div class="hh-in" style="max-width:760px">'
            f'<p class="hh-kicker">{esc(c["kicker"])}</p><h1>{esc(h1)}</h1><p class="hh-lede">{esc(lede)}</p>'
            f'<p class="hh-meta">{byline_html}</p></div></div></section>')
    intro = (f'All {len(scope)} {esc(c["label"].lower())} we have a guide for. Each card links to the item\'s own page with its price, '
             'status and the steps to get it.')
    grid = browse(scope, n, f'Browse Roblox {c["label"].lower()}', intro, base, "cat", c["id"])
    if n > 1:
        return hero + f'<div class="wrap it">{grid}<p class="sx-also" style="margin-top:28px">Back to <a href="{base}">{esc(c["label"])} page 1</a> \u00b7 <a href="{HUB_SLUG}">all Roblox items</a></p></div>'
    about = _sec("about", f'About Roblox {esc(c["label"].lower())}', "".join(f'<p class="it-p">{esc(p)}</p>' for p in c["intro"][1:]))
    others = _sec("more", "More item categories", category_grid() +
                  f'<p class="sx-also" style="margin-top:18px">Back to <a href="{HUB_SLUG}">all Roblox items</a> \u00b7 <a href="how-to-get-free-items-roblox.html">how to get free items on Roblox</a> \u00b7 <a href="roblox-promo-codes.html">Roblox promo codes</a> \u00b7 <a href="how-to-get-off-sale-roblox-items.html">how to get off-sale items</a></p>')
    src = "".join(f'<li><a href="{esc(s["url"])}" rel="nofollow noopener" target="_blank">{esc(s["title"])}</a><span>Used for: {esc(s["used_for"])}</span></li>' for s in c["sources"])
    srcs = _sec("sources", "Sources", '<p class="sx-intro">The facts in the introduction come from the item guides linked above. Each of those was checked against at least two sources, listed here.</p>'
                f'<ul class="it-src">{src}</ul>')
    return hero + f'<div class="wrap it">{grid}{about}{others}{srcs}</div>'


def cat_ld(c, base_url, person, org, page_items):
    url = base_url + c["slug"]
    last, _, mod = cat_dates(c)
    return [{"@context": "https://schema.org", "@type": "CollectionPage", "@id": url + "#webpage", "name": c["h1"], "headline": c["title"],
             "description": c["description"], "url": url, "datePublished": c["published"], "dateModified": mod, "inLanguage": "en",
             "author": person, "publisher": org, "isPartOf": {"@type": "WebSite", "name": "Roblox Guides", "url": base_url},
             "mainEntity": {"@type": "ItemList", "numberOfItems": len(items_in(c["id"])),
                            "itemListElement": [{"@type": "ListItem", "position": k + 1, "name": i["name"], "url": base_url + i["slug"]} for k, i in enumerate(page_items)]}}]


def hub_itemlist_ld(base_url):
    its = paginate(default_order(ITEMS))[0]
    return {"@context": "https://schema.org", "@type": "ItemList", "name": "Roblox item guides", "numberOfItems": len(ITEMS),
            "itemListElement": [{"@type": "ListItem", "position": k + 1, "name": i["name"], "url": base_url + i["slug"]} for k, i in enumerate(its)]}


def page_meta(kind, n, pages, label=None):
    """Title/description for static pages 2+ (noindex,follow). Unique per page number."""
    if kind == "hub":
        t = f"Roblox Items List: Page {n} of {pages}"
        d = (f"Page {n} of {pages} of the Roblox items list on Roblox Guides, with more free, paid and off-sale avatar items, "
             "their prices and how to get each. Keep browsing.")
    else:
        t = f"Roblox {label}: Page {n} of {pages}"
        d = (f"Page {n} of {pages} of our Roblox {label.lower()} list, with more items, the price we saw on Roblox and the steps "
             "to get each one on your avatar. Keep browsing now.")
    return t, d
