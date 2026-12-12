"""Guides library (guides.html): the one page that lists every guide, laid out like the codes hub.

Hero with the blurred game background and real stat boxes, a sticky search + chip bar, then Most popular,
Trending, every game A-Z and general Roblox help, all using the homepage card component. Every number is
counted from the guides at build time. build.py calls build_guides(env) once the game catalog exists."""
import re

SLUG = "guides.html"
TITLE = "Roblox Guides, Codes & Walkthroughs (2026) | Fridge"
DESC = "Every Fridge Roblox guide in one place: The Forge, Fisch and trending game walkthroughs, two-source codes pages, events and tips. Search or browse a section!"
H1 = "Roblox Guides, Codes and Walkthroughs"
MIN_GAME_CHIP = 2            # a game gets its own filter chip once it has this many pages (any game is still searchable)
TOPIC_CHIPS = [("Codes", "Codes"), ("Guides", "Walkthroughs"), ("Tips", "Tips"), ("Events", "Events"), ("Macro", "Macros")]

CSS = r"""
/* ===== Guides library (body.cxp on guides.html) ===== */
.cx-chip{font:inherit;font-size:.84rem;font-weight:600;cursor:pointer}
.cx-chip[aria-pressed=true]{color:#fff;border-color:var(--acc);box-shadow:inset 0 -2px 0 var(--acc);background:#1a2634}
.gh-label{margin:36px 0 -22px;font-size:.78rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--acc)}
.gh-status{margin:18px 0 -26px;min-height:1.2em;font-size:.86rem;color:var(--mut)}
.gh-status:empty{margin-bottom:-26px}
.gh-h{display:flex;align-items:center;gap:12px;min-width:0}
.gh-h h2 small{font-size:.8rem;font-weight:600;color:var(--mut);margin-left:6px;letter-spacing:0}
.gh-hub{font-size:.84rem;font-weight:700;color:#cbd8e3;text-decoration:none;white-space:nowrap}
.gh-hub:hover{color:var(--acc)}
.gh-tools{display:flex;align-items:baseline;gap:16px;flex:none}
.gh-use{display:grid;gap:12px;grid-template-columns:1fr;margin:0;padding:0;list-style:none}
.gh-use li{background:var(--card);border:1px solid var(--hl);border-radius:14px;padding:14px 16px;box-shadow:var(--sh);color:#b3c4d2;font-size:.92rem;line-height:1.55}
.gh-use strong{color:#fff}
@media(min-width:760px){.gh-use{grid-template-columns:repeat(2,1fr);gap:14px}.gh-status{margin-bottom:-22px}}
@media(min-width:1040px){.sx[data-cx-sec] .hgrid.rows{grid-template-columns:repeat(3,1fr)}}
@media(max-width:759px){.cx-stats{grid-template-columns:repeat(2,minmax(0,1fr))}.cx-stats li{padding:8px 12px}.cx-stats b{font-size:1.1rem}}
@media(max-width:560px){.gh-hub{display:none}}
"""

JS = r"""(function(){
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
"""


WIKI_PAGES = {"roblox-one-block-horrors-but-gun.html", "roblox-the-forge.html", "roblox-fisch.html", "roblox-snipe-for-animals.html", "roblox-road-to-area-51.html"}


def build_guides(env):
    esc, human = env["esc"], env["human"]
    BY, guides, all_games, game_of, card_mod = env["BY"], env["guides"], env["all_games"], env["game_of"], env["card_mod"]
    HL, CBL, base = env["HL"], env["CBL"], env["BASE"]
    hc, _grid = HL.make_cards(env)
    icons = {i["name"]: i for i in all_games}
    items = [g for g in guides if not g.get("robots")]
    by_slug = {g["slug"] for g in items}

    def topics(g):
        t = [g["cat"].lower()]
        if re.search(r"\bbeginners?\b", (g["title"] + " " + g["h1"] + " " + g["kw_primary"]).lower()):
            t.append("beginner")
        return " ".join(t)

    def card(slug):
        g = BY[slug]
        h = hc(slug, row=True)
        extra = " ".join(x for x in (g["title"], g["h1"], game_of(g), g["cat"], g["kw_primary"]) if x).lower()
        attrs = f' data-card data-topics="{topics(g)}" data-game="{esc(game_of(g))}" data-search="{esc(extra)}"'
        return h.replace('<article class="hc hc--row"', f'<article class="hc hc--row"{attrs}', 1)

    def pinned(slugs):
        out = "".join(hc(s) for s in slugs if s in by_slug)
        return f'<div class="hgrid">{out}</div>'

    def ic(name, size="s"):
        it = icons.get(name) or {}
        if it.get("img"):
            return f'<span class="cx-ic {size}"><img src="{esc(it["img"])}" alt="" width="64" height="64" loading="lazy"></span>'
        ini = it.get("initials") or re.sub(r"[^A-Za-z0-9]", "", name)[:2].upper() or "RB"
        return f'<span class="cx-ic {size}" style="--ph:{it.get("color", "#ffb020")}" aria-hidden="true">{esc(ini)}</span>'

    def sid(name):
        return "g-" + re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")

    groups = {}
    for g in items:
        groups.setdefault(game_of(g), []).append(g)
    for k in groups:
        groups[k].sort(key=lambda g: (card_mod(g), g["date"], g["slug"]), reverse=True)
    games_sorted = sorted((k for k in groups if k != "Roblox"), key=lambda s: s.lower())
    general = groups.get("Roblox", [])

    n_items = len(items)
    n_games = len(games_sorted)
    n_codes = sum(1 for g in items if g["cat"] == "Codes")
    latest = max(card_mod(g) for g in items)

    def top_link():
        return '<a class="sx-top" href="#top">Back to top <span aria-hidden="true">↑</span></a>'

    def group(name, label, hub=None):
        gs = groups[name]
        hub_a = f'<a class="gh-hub" href="{hub}">{"Game wiki" if hub in WIKI_PAGES else "Game page"} →</a>' if hub else ""
        return (f'<section class="sx" id="{sid(name)}" aria-labelledby="{sid(name)}-h" data-cx-sec><div class="sx-h"><div class="gh-h">{ic(name, "r") if name != "Roblox" else ""}'
                f'<h2 id="{sid(name)}-h">{esc(label)}<small>{len(gs)} page{"s" if len(gs) != 1 else ""}</small></h2></div>'
                f'<div class="gh-tools">{hub_a}{top_link()}</div></div>'
                f'<div class="hgrid rows">{"".join(card(g["slug"]) for g in gs)}</div></section>')

    game_secs = "".join(group(n, n, icons.get(n, {}).get("hub")) for n in games_sorted)

    # --- chips ---
    def chip(f, label, n=None, icon=""):
        return (f'<li><button type="button" class="cx-chip{"" if icon else " is-text"}" data-f="{esc(f)}" aria-pressed="{"true" if f == "all" else "false"}">'
                f'{icon}{esc(label)}{f" <small>{n}</small>" if n is not None else ""}</button></li>')

    chip_items = chip("all", "All guides", n_items)
    for cat, label in TOPIC_CHIPS:
        n = sum(1 for g in items if g["cat"] == cat)
        if n:
            chip_items += chip("t:" + cat.lower(), label, n)
    nb = sum(1 for g in items if "beginner" in topics(g).split())
    if nb:
        chip_items += chip("t:beginner", "Beginner", nb)
    big = [n for n in games_sorted if len(groups[n]) >= MIN_GAME_CHIP]
    if big or general:
        chip_items += '<li class="cx-sep" aria-hidden="true"></li>'
    for n in big:
        chip_items += chip("g:" + n, n, len(groups[n]), ic(n, "s"))
    if general:
        chip_items += chip("g:Roblox", "Roblox help", len(general))

    bar = (f'<div class="cx-bar" role="navigation" aria-label="Search and filter guides"><div class="wrap">'
           f'<form class="cx-find" role="search" onsubmit="return false"><label for="cx-q">Search guides</label>'
           f'<input id="cx-q" type="search" placeholder="Search guides, e.g. Forge armor or Fisch" autocomplete="off" data-gh-filter><span class="cx-count" id="cx-count" aria-live="polite"></span></form>'
           f'<ul class="cx-chips">{chip_items}</ul></div></div>')

    hero = CBL.hero_html(
        "Guides library · December 2026", esc(H1),
        f"Every written guide behind the Fridge YouTube channel: {n_items} pages for {n_games} Roblox games plus general Roblox help. Search, filter by game or topic, or scroll the A–Z list.",
        [(n_items, "guides and codes pages"), (n_games, "games covered"), (n_codes, "codes pages"),
         (f'<time datetime="{latest}">{human(latest)}</time>', "latest update")],
        ('<strong>How we write these:</strong> a code, stat or date is published as fact only when two independent sources agree, and every page shows its sources and a last-updated date. '
         '<a href="about.html">How we research and update guides</a>'),
        CBL.byline_html(latest, human(latest)))

    pop = [s for s in HL.POPULAR_CARDS if s in by_slug]
    trend = [s for s in HL.TRENDING_CARDS + HL.TRENDING_MORE if s in by_slug]

    def pin_sec(sec_id, title, intro, slugs, right=""):
        return (f'<section class="sx" id="{sec_id}" aria-labelledby="{sec_id}-h" data-pin><div class="sx-h"><h2 id="{sec_id}-h">{title}</h2><div class="gh-tools">{right}{top_link()}</div></div>'
                f'<p class="sx-intro">{intro}</p>{pinned(slugs)}</section>')

    popular = pin_sec("popular", "Most popular guides", "The pages readers open most, from this site's own analytics over the last four weeks.", pop)
    trending = pin_sec("trending", "Trending on Roblox this week",
                       f"Guides for the games climbing Roblox's Top Trending and Top Playing Now charts, checked on {HL.TRENDING_CHECKED_HUMAN}.", trend,
                       '<a class="gh-hub" href="games.html">All games →</a>')

    gen_sec = group("Roblox", "General Roblox help") if general else ""
    use = f"""<section class="sx" id="how" aria-labelledby="how-h"><div class="sx-h"><h2 id="how-h">How to use this library</h2>{top_link()}</div><ul class="gh-use">
<li><strong>Start with your game.</strong> The <a href="games.html">Games page</a> shows every game we cover. One Block Horrors But Gun, The Forge, Fisch and Snipe For Animals have full game wikis: <a href="roblox-one-block-horrors-but-gun.html">the One Block Horrors But Gun wiki</a>, <a href="roblox-the-forge.html">The Forge wiki</a>, <a href="roblox-fisch.html">the Fisch wiki</a> and <a href="roblox-snipe-for-animals.html">the Snipe For Animals wiki</a>.</li>
<li><strong>Looking for codes?</strong> The <a href="{HL.CODES_HUB}.html">Roblox codes hub</a> lists every working code on one page, and the <a href="tag-codes.html">codes index</a> lists every codes page.</li>
<li><strong>Check the date.</strong> Every card shows when the guide was last updated, and every guide lists the sources it was checked against.</li>
<li><strong>Spotted something out of date?</strong> <a href="contact.html">Send a correction</a> and we'll recheck it.</li>
</ul></section>"""

    main = (f'<div class="wrap"><p class="gh-status" id="gh-status" role="status" aria-live="polite"></p>'
            f'{popular}{trending}<p class="gh-label" data-pin>Browse by game, A–Z</p>'
            f'<div data-cx-wrap>{game_secs}</div>{gen_sec}'
            f'<p class="cx-empty" id="cx-empty" role="status">No guides match that. Try a game name like "The Forge" or "Fisch", or clear the filter.</p>'
            f'{use}</div>')
    top = '<a class="cx-top" href="#top" aria-label="Back to top">↑</a>'
    body = hero + bar + main + top + f'<script src="assets/guides-hub.js?v={env["js_ver"]}" defer></script>'

    order = [g for n in games_sorted for g in groups[n]] + general
    meta = dict(n_items=n_items, n_games=n_games, n_codes=n_codes, latest=latest, order=order)
    return body, meta
