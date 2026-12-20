"""Header "Games" dropdown, generated from the one game catalog the build already makes (build.py _all_games).

Hubs come first, then every other game, each with its official icon (or initials). A filter box appears once the
catalog is bigger than FILTER_MIN games, and a "View all games" link goes to games.html. A new game added to the
catalog shows up here automatically; nothing is listed by hand. nav() in build.py leaves a token that write()
swaps for the rendered menu, because pages are written before the catalog is final."""
import os, re

FILTER_MIN = 10
TOKEN_RE = re.compile(r"<!--GM:([^|]*)\|([^>]*?)-->")
_cache = {}


def small_icon(rel, root):
    """Return the path of a 72x72 copy of a game icon (made on demand with Pillow), or the original if that fails."""
    if not rel:
        return rel
    base, _, q = rel.partition("?")
    d, fn = os.path.split(base)
    sm_rel = f"{d}/sm/{fn}"
    src, dst = os.path.join(root, base), os.path.join(root, sm_rel)
    try:
        if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
            from PIL import Image
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            im = Image.open(src).convert("RGBA").resize((72, 72), Image.LANCZOS)
            im.save(dst, "WEBP", quality=82)
        return sm_rel + ("?" + q if q else "")
    except Exception:
        return rel


def render(games, hub_names, active, prefix, esc, root):
    key = (active, prefix, len(games))
    if key in _cache:
        return _cache[key]
    hubs = [g for g in games if g["name"] in hub_names]
    hubs.sort(key=lambda g: hub_names.index(g["name"]))
    rest = [g for g in games if g["name"] not in hub_names]

    def item(g):
        name = esc(g["name"])
        if g.get("img"):
            art = f'<span class="gm-ic"><img src="{prefix}{esc(small_icon(g["img"], root))}" alt="" width="36" height="36" loading="lazy" decoding="async"></span>'
        else:
            art = f'<span class="gm-ic gm-ph" style="--ph:{g["color"]}" aria-hidden="true">{esc(g["initials"])}</span>'
        cur = ' aria-current="page"' if g["hub"] == active else ""
        return f'<li><a class="gm-i" href="{prefix}{g["hub"]}" data-n="{esc(g["name"].lower())}"{cur}>{art}<span class="gm-n">{name}</span></a></li>'

    def sec(title, rows):
        if not rows:
            return ""
        return f'<div class="gm-sec"><p class="gm-h">{title}</p><ul class="gm-list">{"".join(item(g) for g in rows)}</ul></div>'

    flt = (f'<input class="gm-filter" type="search" placeholder="Filter {len(games)} games" aria-label="Filter games" autocomplete="off" hidden>'
           if len(games) > FILTER_MIN else "")
    games_cur = ' aria-current="page"' if active == "games.html" else ""
    in_menu = active == "games.html" or any(g["hub"] == active for g in games) or active in EXTRA_ACTIVE
    label_cur = " is-current" if in_menu else ""
    out = (f'<li class="nav-dd nav-games"><div class="nav-dd-label{label_cur}">'
           f'<a class="nav-dd-link" href="{prefix}games.html"{games_cur}>Games</a>'
           '<button type="button" class="nav-dd-btn" aria-expanded="false" aria-controls="nav-games-menu" aria-haspopup="true" aria-label="Games menu"><span class="caret" aria-hidden="true"></span></button></div>'
           f'<div id="nav-games-menu" class="gm-panel"><div class="gm-in"><div class="gm-bar">{flt}'
           f'<a class="gm-all" href="{prefix}games.html">View all games <span aria-hidden="true">→</span></a></div>'
           f'{sec("Game wikis", hubs)}{sec("More games", rest)}'
           '<p class="gm-empty" hidden>No game matches that. Try a shorter name.</p></div></div></li>')
    _cache[key] = out
    return out


# pages that belong to a game hub but are not the hub itself (keeps the Games label highlighted on them)
EXTRA_ACTIVE = set()


def fill(html_text, games, hub_names, esc, root):
    return TOKEN_RE.sub(lambda m: render(games, hub_names, m.group(2), m.group(1), esc, root), html_text)


CSS = r"""
/* ===== Games dropdown (gamesmenulib.py) ===== */
.gm-panel{display:none;position:absolute;z-index:9;left:0;right:0;top:100%;padding-top:6px}
.nav-dd.is-open>.gm-panel{display:block}
.gm-in{background:var(--card);border:1px solid var(--hl2);border-radius:14px;box-shadow:0 18px 50px rgba(0,0,0,.55);padding:0 12px 12px;max-height:min(74vh,640px);overflow-y:auto;overscroll-behavior:contain;scrollbar-width:thin}
.gm-bar{display:flex;gap:10px;align-items:center;position:sticky;top:0;z-index:2;margin:0 -12px 2px;padding:12px;background:var(--card);border-bottom:1px solid var(--hl)}
.gm-filter{flex:1;min-width:0;height:38px;border-radius:10px;border:1px solid var(--hl2);background:rgba(255,255,255,.05);color:var(--txt);font:inherit;font-size:.9rem;padding:0 12px}
.gm-filter:focus-visible{outline:2px solid var(--acc2);outline-offset:1px}
nav.main a.gm-all{flex:none;margin-left:auto;padding:7px 10px;border-radius:9px;color:var(--acc);font-weight:600;font-size:.86rem;white-space:nowrap}
nav.main a.gm-all:hover{color:#fff;background:var(--hl2);box-shadow:none}
.gm-h{margin:14px 4px 6px;font-size:.7rem;font-weight:600;letter-spacing:0;color:var(--mut)}
nav.main .gm-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr;gap:2px}
nav.main .gm-list li{min-width:0}
nav.main a.gm-i{display:flex;white-space:normal;align-items:center;gap:10px;min-height:46px;padding:5px 8px;border-radius:10px;color:var(--txt);font-weight:600;font-size:.9rem;line-height:1.25;box-shadow:none}
nav.main a.gm-i:hover,nav.main a.gm-i:focus-visible{background:var(--hl2);color:#fff;box-shadow:none}
nav.main a.gm-i:focus-visible{outline:2px solid var(--acc2);outline-offset:-2px}
nav.main a.gm-i[aria-current=page]{background:var(--hl);box-shadow:inset 3px 0 0 var(--acc)}
.gm-ic{flex:none;display:block;width:36px;height:36px;border-radius:10px;overflow:hidden;background:#0e1620;border:1px solid var(--hl)}
.gm-ic img{display:block;width:100%;height:100%;object-fit:cover}
.gm-ph{display:flex;align-items:center;justify-content:center;font-weight:600;font-size:.68rem;color:var(--ink);background:var(--ph,var(--acc))}
.gm-n{min-width:0;overflow-wrap:anywhere}
.gm-empty{margin:14px 4px 2px;color:var(--mut);font-size:.9rem}
@media(min-width:560px){nav.main .gm-list{grid-template-columns:repeat(2,1fr)}}
@media(min-width:900px){
header.top .bar{position:relative}
/* Dec 20, 2026: each dropdown panel is anchored to its own <li> (position:relative), left edge lined up with
   its trigger button. The Games mega menu used to make .nav-dd position:static and centre itself on the header
   bar, which also pushed the Events panel (right:0) to the right edge of the header. */
nav.main .nav-dd{position:relative}
.gm-panel{left:0;right:auto;width:min(760px,calc(100vw - 32px));max-width:none;margin:0;top:calc(100% + 4px);padding-top:8px}
nav.main .gm-list{grid-template-columns:repeat(3,1fr)}
}
"""

JS = r"""(function(){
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
"""
