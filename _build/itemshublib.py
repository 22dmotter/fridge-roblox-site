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
HUB_MOD_TZ = "2026-12-12T12:00:00-05:00"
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
            "i": it["img"], "p": D.sort_value(it), "r": it.get("rap"), "a": it["pub"], "o": pos[id(it)],
            "q": " ".join([it["name"], it["type_label"], cat["label"], cat["singular"], it["creator"], it["key"].replace("-", " ")]).lower(),
        })
    return _json.dumps({"v": 1, "items": rows}, ensure_ascii=False, separators=(",", ":"))


def ver(text):
    return _hl.md5(text.encode("utf-8")).hexdigest()[:8]


JS = r"""
(function(){
var root=document.getElementById('ih');if(!root||root.getAttribute('data-page')!=='1'||!window.fetch)return;
var mode=root.getAttribute('data-mode'),lock=root.getAttribute('data-cat')||'all',BATCH=+root.getAttribute('data-batch')||24;
var grid=document.getElementById('ih-grid'),tools=root.querySelector('.ih-tools'),qEl=document.getElementById('ih-q'),sortEl=document.getElementById('ih-sort'),
countEl=root.querySelector('.ih-count'),more=root.querySelector('.ih-more'),empty=root.querySelector('.ih-empty'),pager=root.querySelector('.ih-pager');
var sBtns=[].slice.call(root.querySelectorAll('[data-status]')),cLinks=[].slice.call(root.querySelectorAll('.ih-cats a[data-cat]'));
var st={q:'',status:'all',cat:lock,sort:'new',shown:BATCH},all=[],timer;
var ESC={'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'};
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return ESC[c];});}
function norm(s){s=String(s).toLowerCase();return s.normalize?s.normalize('NFD').replace(/[\u0300-\u036f]/g,''):s;}
function card(it){return '<li class="ip-card"><span class="ip-img"><img src="'+esc(it.i)+'" width="420" height="420" alt="'+esc(it.n)+' Roblox item thumbnail" loading="lazy" decoding="async"></span><div class="ip-b"><p class="ip-t">'+esc(it.t)+'</p><h3><a href="'+esc(it.u)+'">'+esc(it.n)+'</a></h3><span class="ip-badge '+it.k+'">'+esc(it.b)+'</span><span class="ip-go">How to get it \u2192</span></div></li>';}
function ok(it,skip){
 if(skip!=='q'&&st.q){var w=norm(st.q).split(/\s+/);for(var i=0;i<w.length;i++){if(w[i]&&it.q.indexOf(w[i])<0)return false;}}
 if(skip!=='status'&&st.status!=='all'&&it.g!==st.status)return false;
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
 empty.hidden=list.length>0;more.hidden=n>=list.length;more.textContent='Load more ('+(list.length-n)+' left)';
 sBtns.forEach(function(b){var s=b.getAttribute('data-status'),c=all.filter(function(it){return ok(it,'status')&&(s==='all'||it.g===s);}).length;
  b.querySelector('span').textContent=c;b.setAttribute('aria-pressed',s===st.status?'true':'false');});
 if(mode==='hub')cLinks.forEach(function(a){var c=a.getAttribute('data-cat'),k=all.filter(function(it){return ok(it,'cat')&&(c==='all'||it.c===c);}).length;
  a.querySelector('span').textContent=k;if(c===st.cat){a.classList.add('is-on');a.setAttribute('aria-current','true');}else{a.classList.remove('is-on');a.removeAttribute('aria-current');}});
 sync();}
function reset(){st.shown=BATCH;render();}
fetch(root.getAttribute('data-index'),{credentials:'same-origin'}).then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(d){
 all=d.items.map(function(it){it.q=norm(it.q);return it;});
 if(lock!=='all')all=all.filter(function(it){return it.c===lock;});
 var p=new URLSearchParams(location.search);
 if(p.get('q'))st.q=p.get('q');if(['free','paid','offsale'].indexOf(p.get('status'))>=0)st.status=p.get('status');
 if(mode==='hub'&&p.get('cat')&&cLinks.some(function(a){return a.getAttribute('data-cat')===p.get('cat');}))st.cat=p.get('cat');
 if(SORT[p.get('sort')])st.sort=p.get('sort');
 qEl.value=st.q;sortEl.value=st.sort;tools.hidden=false;if(pager)pager.hidden=true;render();
 var on=root.querySelector('.ih-cats a.is-on');if(on&&on.parentNode.offsetLeft>0){var ul=on.closest('ul');ul.scrollLeft=Math.max(0,on.parentNode.offsetLeft-ul.offsetLeft-16);}
}).catch(function(e){root.setAttribute('data-ih-error',String(e&&e.message||e));});
qEl.addEventListener('input',function(){clearTimeout(timer);timer=setTimeout(function(){st.q=qEl.value.trim();reset();},120);});
qEl.closest('form').addEventListener('submit',function(e){e.preventDefault();st.q=qEl.value.trim();reset();});
sortEl.addEventListener('change',function(){st.sort=sortEl.value;reset();});
sBtns.forEach(function(b){b.addEventListener('click',function(){st.status=b.getAttribute('data-status');reset();});});
if(mode==='hub')cLinks.forEach(function(a){a.addEventListener('click',function(e){if(!all.length||e.metaKey||e.ctrlKey||e.shiftKey)return;e.preventDefault();st.cat=a.getAttribute('data-cat');reset();});});
more.addEventListener('click',function(){st.shown+=BATCH;render();});
empty.querySelector('button').addEventListener('click',function(){st.q='';qEl.value='';st.status='all';if(mode==='hub')st.cat='all';reset();});
})();
"""

CSS = r"""
/* ===== Roblox items hub (ih-) ===== */
.ih .sx-intro{max-width:70ch}
.ih-cats-wrap{position:relative;margin:6px 0 4px}
.ih-cats{display:flex;gap:8px;list-style:none;margin:0;padding:6px 0 10px;overflow-x:auto;overscroll-behavior-x:contain;scrollbar-width:none;-webkit-overflow-scrolling:touch;-webkit-mask-image:linear-gradient(90deg,#000 0,#000 calc(100% - 28px),transparent 100%);mask-image:linear-gradient(90deg,#000 0,#000 calc(100% - 28px),transparent 100%)}
.ih-cats::-webkit-scrollbar{display:none}
.ih-cats li{flex:none}
.ih-cats a{display:inline-flex;align-items:center;gap:6px;min-height:40px;padding:8px 14px;border-radius:999px;border:1px solid var(--hl2);background:var(--card);color:#e6eef5;font-weight:700;font-size:.88rem;text-decoration:none;white-space:nowrap}
.ih-cats a span{font-size:.75rem;color:var(--mut);font-weight:700}
.ih-cats a:hover{border-color:var(--acc);color:#fff}
.ih-cats a.is-on{background:var(--acc);border-color:var(--acc);color:var(--ink)}.ih-cats a.is-on span{color:var(--ink)}
.ih-cats li:last-child{padding-right:24px}
.ih-tools{display:grid;gap:10px;margin:8px 0 6px;padding:12px;background:var(--card);border:1px solid var(--hl);border-radius:14px}
.ih-tools[hidden]{display:none}
.ih-search{display:flex;margin:0}
.ih-search input{flex:1;min-width:0;background:var(--bg2);border:1px solid var(--line);color:var(--txt);border-radius:999px;padding:11px 16px;font:inherit;font-size:16px}
.ih-search input:focus{outline:2px solid var(--acc);border-color:transparent}
.ih-row{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center;justify-content:space-between}
.ih-status{display:flex;flex-wrap:wrap;gap:6px}
.ih-status button{display:inline-flex;align-items:center;gap:6px;min-height:38px;padding:7px 12px;border-radius:999px;border:1px solid var(--hl2);background:var(--bg2);color:#e6eef5;font:inherit;font-weight:700;font-size:.85rem;cursor:pointer}
.ih-status button span{font-size:.74rem;color:var(--mut)}
.ih-status button.s-free{border-color:rgba(74,222,128,.5)}.ih-status button.s-paid{border-color:rgba(255,176,32,.5)}.ih-status button.s-off{border-color:rgba(167,139,250,.55)}
.ih-status button[aria-pressed=true]{background:#e6eef5;border-color:#e6eef5;color:var(--ink)}.ih-status button[aria-pressed=true] span{color:var(--ink)}
.ih-status button.s-free[aria-pressed=true]{background:#4ade80;border-color:#4ade80}.ih-status button.s-paid[aria-pressed=true]{background:var(--acc2);border-color:var(--acc2)}.ih-status button.s-off[aria-pressed=true]{background:#c4b5fd;border-color:#c4b5fd}
.ih-sort{display:inline-flex;align-items:center;gap:8px;font-size:.85rem;color:var(--mut);font-weight:700}
.ih-sort select{background:var(--bg2);border:1px solid var(--line);color:var(--txt);border-radius:10px;padding:8px 10px;font:inherit;font-size:.9rem;min-height:38px}
.ih-count{margin:8px 0 12px;font-size:.88rem;color:var(--mut);font-weight:700}
.ih-empty{background:var(--card);border:1px dashed var(--hl2);border-radius:14px;padding:18px;text-align:center;color:#cbd8e3}
.ih-empty button{margin-left:6px;background:none;border:0;color:var(--acc);font:inherit;font-weight:800;cursor:pointer;text-decoration:underline}
.ih-more{display:block;margin:16px auto 0;min-width:220px;font:inherit;font-weight:800;cursor:pointer}
.ih-more[hidden],.ih-empty[hidden],.ih-pager[hidden]{display:none}
.ih-pager{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:18px 0 0}
.ih-pager a,.ih-pager span{display:inline-flex;align-items:center;justify-content:center;min-width:42px;min-height:42px;padding:0 12px;border-radius:999px;border:1px solid var(--hl2);background:var(--card);color:#e6eef5;font-weight:700;text-decoration:none}
.ih-pager .ih-gap{border:0;background:none;min-width:20px;padding:0}.ih-pager span[aria-current]{background:var(--acc);border-color:var(--acc);color:var(--ink)}
.ih-catgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;list-style:none;margin:0;padding:0}
.ih-catgrid a{display:flex;flex-direction:column;gap:2px;padding:14px 16px;background:var(--card);border:1px solid var(--hl);border-radius:14px;text-decoration:none;color:#fff;font-weight:800;box-shadow:var(--sh)}
.ih-catgrid a:hover{border-color:var(--acc)}
.ih-catgrid a span{font-size:.8rem;color:var(--mut);font-weight:700}
@media(min-width:640px){.ih-catgrid{grid-template-columns:repeat(4,minmax(0,1fr))}.ih-tools{grid-template-columns:minmax(0,1fr)}}
"""


# ----------------------------------------------------------------------------- HTML blocks
def _cat_chips(active="all", counts=None):
    counts = counts or {}
    allc = len(ITEMS)
    out = [f'<li><a href="{HUB_SLUG}" data-cat="all"{" class=\"is-on\" aria-current=\"page\"" if active == "all" else ""}>All items <span>{allc}</span></a></li>']
    for c in cats_in_use():
        n = len(items_in(c["id"]))
        on = ' class="is-on" aria-current="page"' if active == c["id"] else ""
        out.append(f'<li><a href="{c["slug"]}" data-cat="{c["id"]}"{on}>{esc(c["label"])} <span>{n}</span></a></li>')
    return '<nav class="ih-cats-wrap" aria-label="Item categories"><ul class="ih-cats">' + "".join(out) + "</ul></nav>"


def _tools(scope_items):
    cnt = {g: sum(1 for i in scope_items if GROUP_OF[i["kind"]] == g) for g in ("free", "paid", "offsale")}
    btn = (f'<button type="button" data-status="all" aria-pressed="true">All <span>{len(scope_items)}</span></button>'
           + "".join(f'<button type="button" class="s-{cls}" data-status="{g}" aria-pressed="false">{lbl} <span>{cnt[g]}</span></button>'
                     for g, lbl, cls in (("free", "Free", "free"), ("paid", "Paid", "paid"), ("offsale", "Off sale", "off"))))
    opts = "".join(f'<option value="{v}">{esc(t)}</option>' for v, t in SORTS)
    return ('<div class="ih-tools" hidden><form class="ih-search" role="search" action="#items" onsubmit="return false">'
            '<label class="skip" for="ih-q">Search items</label>'
            '<input id="ih-q" type="search" placeholder="Search items by name or type\u2026" autocomplete="off" enterkeyhint="search"></form>'
            f'<div class="ih-row"><div class="ih-status" role="group" aria-label="Filter by price">{btn}</div>'
            f'<label class="ih-sort" for="ih-sort">Sort<select id="ih-sort">{opts}</select></label></div></div>')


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
    """The browse block: category chips, search/filter/sort tools (shown by the script), the card grid, Load more, pager."""
    pages = paginate(default_order(scope))
    cards = "".join(card(i) for i in pages[n - 1])
    shown = len(pages[n - 1])
    start = (n - 1) * PAGE_SIZE
    count = (f"Showing {start + 1}\u2013{start + shown} of {len(scope)} items" if len(pages) > 1 else f"Showing all {len(scope)} items")
    idx_ver = ver(index_json())
    return (f'<section class="sx ih" id="ih" aria-labelledby="items-h" data-mode="{mode}" data-cat="{cat_id}" data-page="{n}" data-batch="{PAGE_SIZE}" data-index="{INDEX_PATH}?v={idx_ver}">'
            f'<div class="sx-h" id="items"><h2 id="items-h">{esc(heading)}</h2></div>'
            f'<p class="sx-intro">{intro}</p>{_cat_chips(cat_id)}{_tools(scope)}'
            f'<p class="ih-count" aria-live="polite">{count}</p><ul class="ip-grid ih-grid" id="ih-grid">{cards}</ul>'
            '<p class="ih-empty" hidden>No items match these filters. <button type="button">Clear filters</button></p>'
            '<button type="button" class="btn ghost ih-more" hidden>Load more</button>'
            f'{_pager(base_slug, n, len(pages))}</section>'
            f'<script src="{JS_PATH}?v={ver(JS)}" defer></script>')


def hub_intro():
    return (f'Every item guide on the site is listed here, newest first. Each card links to a page with the item ID, the price and the steps to get it, '
            f'and each page shows the date its price was checked, most recently {IPL.LATEST_HUMAN}. Search by name, filter by free, paid or off sale, '
            'pick a category, or sort by price, name or RAP. Free and paid prices are Roblox\'s own, and Limited items show RAP. Item images: Roblox.')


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
             "their prices and how to get each. Keep browsing!")
    else:
        t = f"Roblox {label}: Page {n} of {pages}"
        d = (f"Page {n} of {pages} of our Roblox {label.lower()} list, with more items, the price we saw on Roblox and the steps "
             "to get each one on your avatar. Keep browsing now!")
    return t, d
