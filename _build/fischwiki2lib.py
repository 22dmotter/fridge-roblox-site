"""Fisch wiki, part 2 (December 4, 2026): fish, locations, mutations, enchantments, totems, NPCs and events,
plus the upgraded rods page. Data lives in fisch2/*.json and was kept only where at least two sources agree
(see the 'What we left out' block on each page). Prose is our own; nothing here is invented."""
import json, os, html, hashlib, collections, re
import hubkit as HK
import fischwikilib as FW

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKED, CH = "2026-12-04", "December 4, 2026"
HUB, RODS, BEST, BAIT, CODES, MACRO = "roblox-fisch.html", "fisch-rods.html", "fisch-best-rods.html", "fisch-bait.html", "fisch-codes.html", "fisch-macro.html"
FISH, LOCS, MUTS, ENCH, NPCS, EVTS, TOTS = ("fisch-fish.html", "fisch-locations.html", "fisch-mutations.html", "fisch-enchantments.html",
                                              "fisch-npcs.html", "fisch-events.html", "fisch-totems.html")
CRAFT = "fisch-crafting.html"
GAME_URL = "https://www.roblox.com/games/16732694052/Fisch"
HERO_BG = "assets/fisch/hub-hero.webp"
IMG = "assets/fisch/img/"
SRC = {
    "wiki": ("Official Fisch Wiki (fischipedia.org)", "https://fischipedia.org/wiki/Fisch_Wiki"),
    "bx": ("Bloxodes Fisch wiki", "https://bloxodes.com/wiki/fisch"),
    "fc": ("Fisch Calculator", "https://fischcalculator.com/"),
    "htf": ("How to Fisch", "https://howtofisch.wiki/"),
    "bxev": ("Bloxodes: When is the next Fisch update?", "https://bloxodes.com/events/fisch"),
}
RAR_COL = {"Trash": "#8d8f93", "Common": "#b8c4cf", "Uncommon": "#5fd36a", "Unusual": "#2fc7a1", "Rare": "#4aa3ff", "Legendary": "#ffb02e",
           "Mythical": "#c76bff", "Exotic": "#ff5fa2", "Secret": "#ff4d4d", "Divine Secret": "#ffd966", "Apex": "#ff7a29",
           "Relic": "#78ffb7", "Fragment": "#9fb4ff", "Gemstone": "#6ee7f2", "Seed": "#a8e063"}
RAR_ORDER = list(RAR_COL)
GLYPH = {"fish": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12c3-5 8-7 13-5l4-3v4l3 4-3 4v4l-4-3c-5 2-10 0-13-5z"/></svg>',
         "pin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9a2 2 0 1 1 0-4 2 2 0 0 1 0 4z"/></svg>',
         "person": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 12a5 5 0 1 0 0-10 5 5 0 0 0 0 10zm0 2c-5 0-9 2.5-9 6v2h18v-2c0-3.5-4-6-9-6z"/></svg>',
         "spark": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l2.4 6.6L21 11l-6.6 2.4L12 20l-2.4-6.6L3 11l6.6-2.4z"/></svg>'}


def esc(s):
    return html.escape(str(s), quote=True)


def slug(n):
    return re.sub(r"[^a-z0-9]+", "-", str(n).lower()).strip("-")


def _ver(rel):
    fp = os.path.join(HERE, "..", rel)
    try:
        return rel + "?v=" + hashlib.md5(open(fp, "rb").read()).hexdigest()[:8]
    except OSError:
        return rel


def jload(n):
    return json.load(open(os.path.join(HERE, "fisch2", n + ".json")))


def _check(t, d, p):
    if len(t) > 60 or not (140 <= len(d) <= 160):
        raise SystemExit(f"fisch2 SEO {p}: T{len(t)} D{len(d)}")


def thumb(kind, name, i, color, glyph):
    if i:
        return (f'<span class="sfa-th sfa-th-real" style="--rar:{color}"><img src="{IMG}{kind}/{i}.webp" alt="{esc(name)} from Fisch" '
                f'width="48" height="48" loading="lazy" decoding="async"></span>')
    return f'<span class="sfa-th sfa-th-ph" style="--rar:{color}" role="img" aria-label="{esc(name)} placeholder tile">{GLYPH[glyph]}</span>'


def faq_html(faq):
    return "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)


def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def src_list(keys, extra=()):
    li = "".join(f'<li><a href="{SRC[k][1]}" rel="noopener" target="_blank">{esc(SRC[k][0])}</a></li>' for k in keys)
    return '<ul class="small">' + li + "".join(f"<li>{x}</li>" for x in extra) + "</ul>"


def subnav(active):
    items = [(HUB, "Overview"), (RODS, "Rods"), (CRAFT, "Crafting"), (BEST, "Best rods"), (BAIT, "Bait"), (FISH, "Fish"), (LOCS, "Locations"), (MUTS, "Mutations"),
             (ENCH, "Enchantments"), (TOTS, "Totems"), (NPCS, "NPCs"), (EVTS, "Events"), (CODES, "Codes"), (MACRO, "Macro")]
    return HK.subnav(items, active, "Fisch wiki pages")


def hero(h1, lede, links):
    return HK.hero("Roblox game wiki · Fisching", h1, lede, HERO_BG, links, CHECKED, CH)


def n(x):
    return f"{x:,}"


def filter_bar(target, chips, selects, placeholder, noun, sorts=None, chip_key="rar"):
    c = '<button type="button" class="sfa-chip" data-key="%s" data-val="" aria-pressed="true">All</button>' % chip_key + "".join(
        f'<button type="button" class="sfa-chip" data-key="{chip_key}" data-val="{esc(v)}" aria-pressed="false" style="--rar:{col}">{esc(v)}</button>' for v, col in chips)
    sel = ""
    for key, label, opts in selects:
        sel += (f'<label class="skip" for="f-{key}">{esc(label)}</label><select id="f-{key}" data-key="{key}"><option value="">{esc(label)}</option>'
                + "".join(f"<option>{esc(o)}</option>" for o in opts) + "</select>")
    if sorts:
        sel += ('<label class="skip" for="f-sort">Sort rows</label><select id="f-sort" data-sort-select><option value="">Sort: default</option>'
                + "".join(f'<option value="{k}">{esc(l)}</option>' for k, l in sorts) + "</select>")
    return (f'<div class="sfa-filter" data-target="{target}" data-noun="{noun}"><div class="sfa-chips" role="group" aria-label="Filter">{c}</div>'
            f'<div class="sfa-fields"><label class="skip" for="f-q">Search</label><input id="f-q" type="search" placeholder="{esc(placeholder)}" autocomplete="off">{sel}</div>'
            f'<p class="sfa-count small" aria-live="polite"></p></div>')


JS = r"""(function(){var f=document.querySelector('.sfa-filter[data-noun]');if(!f)return;var t=document.getElementById(f.getAttribute('data-target'));if(!t)return;
var body=t.querySelector('tbody'),rows=[].slice.call(body.querySelectorAll('tr')),orig=rows.slice(),chips=[].slice.call(f.querySelectorAll('.sfa-chip')),sels=[].slice.call(f.querySelectorAll('select[data-key]')),q=f.querySelector('input'),out=f.querySelector('.sfa-count'),noun=f.getAttribute('data-noun'),st={},srt=f.querySelector('[data-sort-select]');
function run(){var s=(q.value||'').trim().toLowerCase(),n=0;rows.forEach(function(r){var ok=true;for(var k in st){if(st[k]&&r.getAttribute('data-'+k)!==st[k]){ok=false;break;}}if(ok&&s&&r.getAttribute('data-name').indexOf(s)<0)ok=false;r.hidden=!ok;if(ok)n++;});out.textContent=n+' of '+rows.length+' '+noun+' shown';}
chips.forEach(function(c){c.addEventListener('click',function(){var k=c.getAttribute('data-key');st[k]=c.getAttribute('data-val');chips.forEach(function(x){x.setAttribute('aria-pressed',x===c?'true':'false');});run();});});
sels.forEach(function(s){s.addEventListener('change',function(){st[s.getAttribute('data-key')]=s.value;run();});});
q.addEventListener('input',run);
if(srt){srt.addEventListener('change',function(){var k=srt.value;if(!k){orig.forEach(function(r){body.appendChild(r);});rows=orig.slice();run();return;}var d=k==='name'?1:-1;var arr=rows.slice().sort(function(a,b){if(k==='name')return a.getAttribute('data-name')<b.getAttribute('data-name')?-1:1;var x=parseFloat(a.getAttribute('data-'+k)),y=parseFloat(b.getAttribute('data-'+k));if(isNaN(x))x=-1e30;if(isNaN(y))y=-1e30;return (y-x);});arr.forEach(function(r){body.appendChild(r);});rows=arr;run();});}
var u=new URLSearchParams(location.search);sels.forEach(function(s){var v=u.get(s.getAttribute('data-key'));if(v){s.value=v;st[s.getAttribute('data-key')]=s.value;}});var qq=u.get('q');if(qq)q.value=qq;run();})();
"""



# ---------------- own-wording helpers ----------------
def reword_effect(l):
    """Rewrite one stat line in our own compact notation (None = drop the line)."""
    l = re.sub(r"\{\{[^{}]*\}\}", "", l).strip().rstrip(".").strip()
    if not l: return None
    m = re.match(r"^(\d+)% chance per fish movement to slash for \+?(\d+)% progress, stunning the fish for ([\d.]+) seconds$", l)
    if m: return f"Slash on fish movement: {m[1]}% chance, +{m[2]}% progress, {m[3]}s stun"
    m = re.match(r"^[Ee]very ([\d.]+) seconds (\d+)% chance to slash for \+?(\d+)% progress, stunning the fish for ([\d.]+) seconds$", l)
    if m: return f"Timed slash every {m[1]}s: {m[2]}% chance, +{m[3]}% progress, {m[4]}s stun"
    m = re.match(r"^(\d+)% chance every ([\d.]+) seconds to slash for ([\d.%–-]+) progress, scaling with Progress Speed$", l)
    if m: return f"Timed slash every {m[2]}s: {m[1]}% chance, {m[3]} progress scaling with Progress Speed"
    m = re.match(r"^(\d+)% chance per fish movement to freeze the fish for (\d+) seconds, with a cooldown of ([\d.]+) seconds$", l)
    if m: return f"Fish-movement freeze: {m[1]}% chance, {m[2]}s hold, {m[3]}s cooldown"
    m = re.match(r"^\+?(\d+)% chance to (?:catch a )?duplicate (?:caught )?fish with (.+)$", l) or re.match(r"^\+?(\d+)% [Cc]hance to duplicate with (.+)$", l)
    if m: return f"Duplicate catch as {m[2]}: {m[1]}% chance"
    m = re.match(r"^\+?(\d+)% chance to fully freeze a lured fish$", l)
    if m: return f"Full-freeze chance on a lured fish: +{m[1]}%"
    m = re.match(r"^Every perfect catch increases the following stats by (\d+)%, up to (\d+)%:$", l)
    if m: return f"Each perfect catch adds {m[1]}% (cap {m[2]}%) to:"
    m = re.match(r"^Failing to Perfect Catch reduces this by (\d+)%$", l)
    if m: return f"A missed perfect catch removes {m[1]}%"
    m = re.match(r"^(\d+)% chance for (.+)$", l)
    if m: return f"{m[2]} chance {m[1]}%"
    m = re.match(r"^(\d+)% [Cc]hance to give one of the following Mutations:$", l)
    if m: return f"{m[1]}% chance of one of these mutations:"
    m = re.match(r"^(×[\d.]+) XP from all catches$", l)
    if m: return f"XP gain {m[1]}"
    m = re.match(r"^([\d.]+)× chance for (.+)$", l)
    if m: return f"{m[2]} find rate {m[1]}×"
    m = re.match(r"^(\d+)% chance to catch Fish from a random location.*$", l)
    if m: return f"Random-location catch {m[1]}% (not most hunt, Limited or Special fish)"
    if l.startswith("Small chance to apply any location-specific"): return "Small per-cast chance of a local natural mutation"
    if l.startswith("Allows fishing in Drylands"): return "Lets you fish Drylands sand"
    m = re.match(r"^(-?\d+)% Fish Movement Speed if the rod has a form of slash penalty$", l)
    if m: return f"Fish Movement Speed {m[1]}% on rods with a slash penalty"
    m = re.match(r"^Outside of (.+):$", l)
    if m: return f"Without {m[1]}:"
    m = re.match(r"^During (.+):$", l)
    if m: return f"In {m[1]}:"
    m = re.match(r"^([+-]?[\d,.]+%?|\+inf|−[\d.]+%?)\s+(.+)$", l)
    if m and len(l.split()) <= 6: return f"{m[2]} {m[1]}"
    if len(l.split()) <= 3: return l
    return None


def reword_effects(lines):
    out = [reword_effect(x) for x in lines]
    kept = [x for x in out if x]
    return "; ".join(kept), len(kept) < len(lines)


TOT_FIX = {"Summons a Colossal Ethereal Dragon Hunt, Colossal Ancient Dragon Hunt, or Colossal Blue Dragon Hunt": "Starts a Colossal Dragon Hunt (Ethereal, Ancient or Blue)",
           "Resets all flowers in Living Garden and Verdant Pocket": "Regrows the flowers in Living Garden and Verdant Pocket",
           "Advances the daylight cycle": "Moves the clock on to the next phase of day",
           "Summons a Day or Night of the Luminous": "Starts a Day or Night of the Luminous"}


def reword_totem(e):
    e = (e or "").strip().rstrip(".")
    if e in TOT_FIX: return TOT_FIX[e]
    m = re.match(r"^Summons (?:an? |the )?(.+)$", e)
    if m: return f"Starts {m[1]}"
    m = re.match(r"^Sets the weather to (.+)$", e)
    if m: return f"Changes the weather to {m[1]}"
    m = re.match(r"^Starts (?:an? )?(.+)$", e)
    if m: return f"Triggers {m[1]}"
    return e or "—"


def reword_bestiary(src):
    m = re.match(r"^(\d+)% (.+) Bestiary$", src or "")
    if m and "," in m[2]:
        names = sorted(x.strip() for x in re.split(r",|&", m[2]) if x.strip())
        return f"Finish {m[1]}% of these bestiaries: " + " · ".join(names)
    return src or ""


# ---------------- data ----------------
_D = {}


def D():
    if not _D:
        _D["fish"] = jload("fish"); _D["mut"] = jload("mut"); _D["npc"] = jload("npc"); _D["ench"] = jload("ench")
        _D["tot"] = jload("totem"); _D["ev"] = jload("event"); _D["loc"] = jload("loc"); _D["rods"] = FW.load_rods()
        _D["baits"] = FW.load_baits()
    return _D


def rank(r):
    return RAR_ORDER.index(r) if r in RAR_ORDER else 99


def counts():
    d = D()
    fish = d["fish"]
    rc = collections.Counter(f["r"] for f in fish)
    ac = collections.Counter(f["a"] for f in fish)
    return dict(fish=len(fish), areas=len(ac), rar=rc, area=ac, mut=len(d["mut"]), ench=len(d["ench"]), npc=len(d["npc"]), quest=sum(1 for x in d["npc"] if x["q"]),
                tot=len(d["tot"]), ev=len(d["ev"]), loc=len(d["loc"]), rods=len(d["rods"]), baits=len(d["baits"]),
                photos=sum(1 for f in fish if f["i"]) + sum(1 for m in d["mut"] if m["i"]) + sum(1 for x in d["npc"] if x["i"]) + sum(1 for l in d["loc"] if l["i"]) + sum(1 for e in d["ev"] if e["i"]))


def photo_cov():
    d = D()
    return {"fish": (sum(1 for f in d["fish"] if f["i"]), len(d["fish"])), "mutations": (sum(1 for m in d["mut"] if m["i"]), len(d["mut"])),
            "NPCs": (sum(1 for x in d["npc"] if x["i"]), len(d["npc"])), "locations": (sum(1 for l in d["loc"] if l["i"]), len(d["loc"])),
            "events": (sum(1 for e in d["ev"] if e["i"]), len(d["ev"])), "rods": (len(d["rods"]), len(d["rods"]))}


IMG_CREDIT = ('Pictures: <a href="https://fischipedia.org/wiki/Fisch_Wiki" rel="noopener" target="_blank">Official Fisch Wiki (fischipedia.org)</a>, '
              'CC BY-NC-SA 4.0, resized and converted by us; game artwork © Fisching. Roblox Guides is not affiliated with Fisching, Roblox or the wiki.')


def article_ld(BASE, path, headline, desc, image, PERSON, ORG):
    return {"@context": "https://schema.org", "@type": "Article", "headline": headline, "description": desc, "image": [BASE + image],
            "datePublished": CHECKED, "dateModified": CHECKED, "author": PERSON, "publisher": ORG,
            "mainEntityOfPage": {"@type": "WebPage", "@id": BASE + path},
            "about": {"@type": "VideoGame", "name": "Fisch", "gamePlatform": "Roblox", "url": GAME_URL, "author": {"@type": "Organization", "name": "Fisching"}}}


def listld(name, items, BASE=None, path=None):
    return {"@context": "https://schema.org", "@type": "ItemList", "name": name, "numberOfItems": len(items),
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": x} for i, x in enumerate(items)]}


def wrap(active, hero_html, inner):
    return f'{hero_html}\n<div class="wrap hub-page sfa-page">\n{subnav(active)}\n<article>\n{inner}\n</article>\n</div>'


def left_out(items):
    return '<h2 id="left-out">What We Left Out</h2><ul>' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def related(keys):
    names = {FISH: "Fish by location", LOCS: "Locations", MUTS: "Mutations", ENCH: "Enchantments", TOTS: "Totems", NPCS: "NPCs", EVTS: "Events", RODS: "All rods",
             BEST: "Best rods", BAIT: "Bait", CODES: "Codes", HUB: "Fisch wiki", CRAFT: "Rod crafting recipes"}
    return "<p><strong>Keep exploring the Fisch wiki:</strong> " + " · ".join(f'<a href="{k}">{names[k]}</a>' for k in keys) + "</p>"


# ---------------- fish ----------------
def fish_faq():
    c = counts()
    top = c["area"].most_common(1)[0]
    return [
        ("How many fish are in Fisch?", f"Our list has {n(c['fish'])} permanent fish across {c['areas']} locations that two databases agree on for rarity and place. Event-only, removed and one-source entries are left out, so the real total in the game is higher."),
        ("Where can I catch the rarest fish in Fisch?", f"Open the Rarest catches table and pick the tier you want. Secret, Divine Secret and Apex fish each list the location both sources give. The location with the most fish overall is {top[0]} with {top[1]}."),
        ("What bait should I use for a specific fish?", "Search for the fish by name. The Bait column shows the baits both databases connect to it. If it says a dash, the databases did not agree on a bait, so any bait you own is a fair try."),
        ("Does weather, time of day or season matter in Fisch?", "For many fish, yes. Rows list a weather (Clear, Rain, Foggy, Windy or Stormy), a time (Day or Night) and seasons when both sources name one. Use the filters to find what is catchable right now."),
        ("Why is a fish I know missing from this list?", "We only publish a fish when two sources agree on its rarity and location. Limited-time fish, fish with conflicting data and entries listed by one source only are skipped and counted at the bottom of the page."),
        ("Are the pictures official?", "They are the fish icons used on the Official Fisch Wiki, which come from the game, shrunk to small files. Credit is at the bottom of the page."),
    ]


def fish_body():
    d = D(); c = counts(); fish = d["fish"]
    rows = []
    for f in fish:
        col = RAR_COL.get(f["r"], "#9aaabe")
        cond = []
        if f["w"]: cond.append("/".join(f["w"]))
        if f["t"]: cond.append("/".join(f["t"]))
        if f["s"] and len(f["s"]) < 4: cond.append("/".join(f["s"]))
        rows.append(f'<tr data-rar="{esc(f["r"])}" data-area="{esc(f["a"])}" data-name="{esc(f["n"].lower())}" data-rank="{rank(f["r"])}">'
                    f'<th scope="row"><span class="sfa-nm">{thumb("fish", f["n"], f["i"], col, "fish")}<span>{esc(f["n"])}</span></span></th>'
                    f'<td data-sort="{rank(f["r"])}"><span class="sfa-rar" style="--rar:{col}"><i></i>{esc(f["r"])}</span></td>'
                    f'<td data-sort="{esc(f["a"].lower())}"><a href="{LOCS}#{slug(f["a"])}">{esc(f["a"])}</a></td>'
                    f'<td>{esc(", ".join(f["b"]) or "—")}</td><td>{esc(" · ".join(cond) or "—")}</td></tr>')
    th = "".join(f'<th scope="col"><button type="button">{h}</button></th>' for h in ["Fish", "Rarity", "Location", "Bait", "Weather · time · season"])
    chips = [(r, RAR_COL[r]) for r in RAR_ORDER if c["rar"].get(r)]
    areas = sorted(c["area"])
    bar = filter_bar("fish-table", chips, [("area", "All locations", areas)], "Search a fish, e.g. Anchovy", "fish", sorts=[("rank", "Rarity, rarest first"), ("name", "Name A to Z")])
    # rarest catches
    rare = []
    for tier in ("Divine Secret", "Apex", "Secret"):
        fl = sorted([f for f in fish if f["r"] == tier], key=lambda f: (f["a"], f["n"]))
        li = "; ".join(f'{esc(f["n"])} ({esc(f["a"])})' for f in fl[:12])
        more = f" and {len(fl) - 12} more" if len(fl) > 12 else ""
        rare.append(f'<tr><th scope="row"><span class="sfa-rar" style="--rar:{RAR_COL[tier]}"><i></i>{tier}</span></th><td>{len(fl)}</td><td>{li}{more}</td></tr>')
    rare_t = f'<div class="table-wrap"><table class="sfa-table"><caption>Rarest catches by tier (checked {CH})</caption><thead><tr><th scope="col">Tier</th><th scope="col">Fish listed</th><th scope="col">Where to look</th></tr></thead><tbody>{"".join(rare)}</tbody></table></div>'
    ar = []
    for a, k in c["area"].most_common(12):
        top = max((f["r"] for f in fish if f["a"] == a), key=rank, default="")
        ar.append(f'<tr><th scope="row"><a href="{LOCS}#{slug(a)}">{esc(a)}</a></th><td>{k}</td><td>{esc(top)}</td></tr>')
    area_t = f'<div class="table-wrap"><table class="sfa-table"><caption>The 12 locations with the most listed fish</caption><thead><tr><th scope="col">Location</th><th scope="col">Fish</th><th scope="col">Highest tier here</th></tr></thead><tbody>{"".join(ar)}</tbody></table></div>'
    wc = collections.Counter(w for f in fish for w in f["w"]); tc = collections.Counter(t for f in fish for t in f["t"]); sc = collections.Counter(s for f in fish for s in f["s"])
    lead = (f"This is the working catalogue of Fisch's permanent fish: {n(c['fish'])} species across {c['areas']} locations, each with its rarity, where it lives, the baits tied to it and any weather, time or season it needs. "
            f"We kept a fish only when two separate databases agreed on its rarity and its location, which is why you will not find guesses here. Search by name, pick a rarity chip, narrow to one location, or sort by rarity to see what sits at the top.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="table-h">All Fisch Fish</h2>
<p>Use the chips to show one rarity, choose a location, or type part of a name. Tap a column heading to sort. A dash in the bait or conditions column means the two databases did not agree, so we say nothing rather than guess. Rarity colours are our own palette for readability; the game uses its own.</p>
{bar}
<div class="table-wrap"><table class="wiki-sort sfa-table" id="fish-table"><caption>Fisch fish by rarity and location (checked {CH})</caption><thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<h2 id="rare-h">Rarest Catches and Where to Find Them</h2>
<p>If you are chasing a collection, start at the top. Of the {n(c['fish'])} fish listed, {c['rar'].get('Secret', 0)} are Secret, {c['rar'].get('Divine Secret', 0)} are Divine Secret and {c['rar'].get('Apex', 0)} are Apex. Each tier below names the locations to fish in; the table above has the bait and conditions.</p>
{rare_t}
<h2 id="areas-h">Which Locations Have the Most Fish?</h2>
<p>{esc(c['area'].most_common(1)[0][0])} leads with {c['area'].most_common(1)[0][1]} listed fish, followed by {esc(c['area'].most_common(2)[1][0])} ({c['area'].most_common(2)[1][1]}) and {esc(c['area'].most_common(3)[2][0])} ({c['area'].most_common(3)[2][1]}). A big list is not the same as a good one: check the highest tier in each place before you sail. Every location has its own section on the <a href="{LOCS}">Fisch locations</a> page.</p>
{area_t}
<h2 id="cond-h">Weather, Time and Season</h2>
<p>Where both databases name a condition, we show it. {wc.get('Clear', 0)} fish list Clear weather, {wc.get('Rain', 0)} list Rain, {wc.get('Foggy', 0)} list Fog, {wc.get('Windy', 0)} list Wind and {wc.get('Stormy', 0)} list Storms. For time of day, {tc.get('Night', 0)} fish list Night and {tc.get('Day', 0)} list Day. Seasons are named for {sc.get('Summer', 0)} fish in Summer, {sc.get('Winter', 0)} in Winter, {sc.get('Spring', 0)} in Spring and {sc.get('Autumn', 0)} in Autumn. Because many fish list several conditions, the numbers add up to more than the fish count. Totems can change weather on demand, which is why our <a href="{TOTS}">totems page</a> is worth a look before a long session.</p>
<h2 id="tips-h">How to Use This List</h2>
<ol>
<li>Pick the rarity you are missing for your Bestiary or quest, then choose a location you can reach.</li>
<li>Check the bait column and equip a bait that matches, using the <a href="{BAIT}">Fisch bait list</a> to see where to get it.</li>
<li>Match the weather, time and season if the row lists them. Waiting out a storm costs less than a failed hunt.</li>
<li>Once a catch is in your bag, remember that <a href="{MUTS}">mutations</a> multiply its sell value before you sell.</li>
</ol>
{left_out([f"Fish that appeared in only one of the two main databases, plus event-only, removed and conflicting entries. Bloxodes lists 1,700 fish entries; {n(c['fish'])} survived a check against the Official Fisch Wiki.",
           "Bait, weather, time and season values that the two sources did not agree on are shown as a dash.",
           "Drop rates and sell prices: they differ between sources and update often, so we do not print them."])}
<p class="small wiki-credit">{IMG_CREDIT} Photo coverage: {photo_cov()['fish'][0]} of {photo_cov()['fish'][1]} fish; the rest show a placeholder tile.</p>
<h2 id="src-h">Sources</h2>
{src_list(['wiki', 'bx', 'fc'])}
{related([LOCS, MUTS, BAIT, TOTS, RODS, HUB])}
<section class="faq" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">Fisch Fish FAQ</h2>{faq_html(fish_faq())}</section>"""
    return wrap(FISH, hero("Fisch <b>Fish List</b>", f"{n(c['fish'])} permanent fish by location, rarity, bait, weather, time and season, kept only where two sources agree.", [(LOCS, "Locations"), (BAIT, "Bait"), (MUTS, "Mutations"), (RODS, "Rods")]), inner)


# ---------------- locations ----------------
def loc_info():
    d = D(); fish = d["fish"]
    by_f = collections.defaultdict(list); by_n = collections.defaultdict(list); by_r = collections.defaultdict(list)
    for f in fish: by_f[f["a"]].append(f)
    for x in d["npc"]: by_n[x["l"]].append(x)
    for r in d["rods"]:
        if r.get("location"): by_r[r["location"]].append(r)
    out = []
    for l in d["loc"]:
        nm = l["n"]
        fl = by_f.get(nm, []); nl = by_n.get(nm, []); rl = by_r.get(nm, [])
        if not (fl or nl or rl): continue
        out.append(dict(l, fish=fl, npcs=nl, rods=rl))
    return out


def loc_faq():
    li = loc_info()
    most = max(li, key=lambda x: len(x["fish"]))
    return [
        ("How many locations are in Fisch?", f"This page covers {len(li)} places that both of our sources describe, from Moosewood and the other starter islands to deep-sea zones. Fisch keeps adding areas, so the in-game map is always the final word."),
        ("Which Fisch location has the most fish?", f"{most['n']} lists the most fish in our data, with {len(most['fish'])}. See its section below for the rarest catches."),
        ("Where should a new player fish?", "Start in Moosewood, where the Merchant, the Appraiser and the Angler are all close together, then work out to the next island as your rod improves. The best rods page shows when to move on."),
        ("Which sea is a location in?", "Where both sources name a sea, we show First Sea or Second Sea in the location's section. If no sea is shown, the sources did not agree, or only one gave it."),
        ("Where do I buy rods?", "Each section lists rods tied to that location, such as shop stock or quest rewards. The full table with prices is on the Fisch rods page."),
    ]


def locations_body():
    d = D(); c = counts(); li = loc_info()
    import fisch_quests as FQ
    qloc = [(r["name"], r["slug"], (FQ._loc_for(FQ.Q[r["name"]]["area"]) or {}).get("n")) for r in d["rods"] if FQ.has(r["name"])]
    trs = []
    for x in sorted(li, key=lambda y: -len(y["fish"])):
        top = max((f["r"] for f in x["fish"]), key=rank, default="—")
        trs.append(f'<tr><th scope="row"><a href="#{slug(x["n"])}">{esc(x["n"])}</a></th><td>{esc(x["sea"] or "—")}</td><td data-sort="{len(x["fish"])}">{len(x["fish"])}</td><td>{esc(top)}</td><td data-sort="{len(x["npcs"])}">{len(x["npcs"])}</td><td data-sort="{len(x["rods"])}">{len(x["rods"])}</td></tr>')
    th = "".join(f'<th scope="col"><button type="button">{h}</button></th>' for h in ["Location", "Sea", "Fish listed", "Top tier", "NPCs", "Rods"])
    secs = []
    for x in li:
        nm = x["n"]
        fl = sorted(x["fish"], key=lambda f: (-rank(f["r"]), f["n"]))
        parts = []
        sea = f"It sits in the {esc(x['sea'])}. " if x["sea"] else ""
        if fl:
            rc = collections.Counter(f["r"] for f in fl)
            top = fl[0]["r"]
            names = ", ".join(esc(f["n"]) for f in fl[:4])
            tiers = ", ".join(f"{rc[r]} {r}" for r in sorted(rc, key=rank, reverse=True)[:4])
            parts.append(f"{sea}Both sources list {len(fl)} fish here, with the highest tier being {esc(top)}. The standouts are {names}. Tier counts, highest first: {esc(tiers)}.")
        elif sea:
            parts.append(sea.strip())
        if x["npcs"]:
            nn = ", ".join(esc(y["n"]) for y in x["npcs"][:10]); more = f" and {len(x['npcs']) - 10} more" if len(x["npcs"]) > 10 else ""
            parts.append(f"{len(x['npcs'])} regular NPCs are based here: {nn}{more}.")
        if x["rods"]:
            rr = ", ".join(f'<a href="{esc(r["slug"])}.html">{esc(r["name"])}</a>' for r in sorted(x["rods"], key=lambda r: r["name"])[:8]); more = f" and {len(x['rods']) - 8} more" if len(x["rods"]) > 8 else ""
            parts.append(f"Rods tied to this place: {rr}{more}.")
        import fisch_craft as FC_
        if nm == "Ancient Archives":
            parts.append("Crafting recipes for the rods made at the anvil here: " + ", ".join(f'<a href="{esc(r["slug"])}.html#craft">{esc(FC_.anchor(r["name"]))}</a>' for r in FC_._sort(d["rods"])) + f'. All of them are in the <a href="{CRAFT}">rod crafting recipes table</a>.')
        else:
            chere = [r for r in FC_._sort(d["rods"]) if r.get("location") == nm]
            if chere:
                parts.append("Rod crafting recipes tied to this place: " + ", ".join(f'<a href="{esc(r["slug"])}.html#craft">{esc(FC_.anchor(r["name"]))}</a>' for r in chere) + ".")
            if nm == "Ancient Isle":
                parts.append(f'Every crafted rod is made in the Ancient Archives cave behind the waterfall here; see the <a href="{CRAFT}">Fisch rod crafting recipes</a> for the anvil, the fragment door and all recipes.')
        qhere = [(rn, rs) for rn, rs, ln in qloc if ln == nm]
        if qhere:
            parts.append("Rod quest guides that start here: " + ", ".join(f'<a href="{esc(rs)}.html#quest">{esc(FQ.anchor(rn))}</a>' for rn, rs in qhere) + ".")
        link = f' <a href="{FISH}?area={esc(nm)}">See every fish here</a>.' if fl else ""
        pic = (f'<img class="fw-loc" src="{IMG}loc/{x["i"]}.webp" alt="{esc(nm)} in Fisch" width="480" height="270" loading="lazy" decoding="async">' if x["i"] else "")
        secs.append(f'<section class="sfa-area" aria-labelledby="{slug(nm)}"><h3 id="{slug(nm)}">{esc(nm)} <small>{len(fl)} fish · {len(x["npcs"])} NPCs</small></h3>{pic}<p>{" ".join(parts)}{link}</p></section>')
    seas = collections.Counter(x["sea"] for x in li if x["sea"])
    lead = (f"Fisch's map is split into seas, islands, caves and deep-water zones, and each one changes what you can catch and who you can talk to. This page walks through {len(li)} of them using only facts two databases agree on: "
            f"which sea a place belongs to, how many fish it lists and the best tier among them, which regular NPCs live there and which rods are tied to it.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="table-h">All Fisch Locations at a Glance</h2>
<p>Sort the table by fish count to see the busiest places, or jump straight to a section. {seas.get('First Sea', 0)} locations are confirmed as First Sea and {seas.get('Second Sea', 0)} as Second Sea; where the two sources disagree or only one names a sea, the cell shows a dash.</p>
<div class="table-wrap"><table class="wiki-sort sfa-table"><caption>Fisch locations with fish, NPC and rod counts (checked {CH})</caption><thead><tr>{th}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>
<h2 id="how-h">How to Plan a Fishing Trip</h2>
<p>Pick the tier you want from the <a href="{FISH}">fish list</a>, find the location that lists it, then check the section below for NPCs worth visiting on the way. Locations with an Angler, an Appraiser or a shop make good bases, because you can sell, re-roll <a href="{MUTS}">mutations</a> and restock without a long trip home. If you need weather you do not have, <a href="{TOTS}">totems</a> sold on the larger islands can change it.</p>
<h2 id="sections-h">Every Location</h2>
{"".join(secs)}
{left_out(["Locations that only one source describes, and any detail the two sources worded differently, such as long descriptions of sub-areas and exact coordinates.", "Sea names that are missing or disagree between sources are shown as a dash.", "Sub-areas inside a larger island are counted under the island unless both sources list them separately."])}
<p class="small wiki-credit">{IMG_CREDIT} Photo coverage: {photo_cov()['locations'][0]} of {photo_cov()['locations'][1]} locations.</p>
<h2 id="src-h">Sources</h2>
{src_list(['wiki', 'bx', 'fc'])}
{related([FISH, NPCS, TOTS, RODS, MUTS, HUB])}
<section class="faq" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">Fisch Locations FAQ</h2>{faq_html(loc_faq())}</section>"""
    return wrap(LOCS, hero("Fisch <b>Locations</b>", f"{len(li)} islands, caves and deep-sea zones with their fish, NPCs and rods, built from facts two sources agree on.", [(FISH, "Fish"), (NPCS, "NPCs"), (RODS, "Rods"), (BEST, "Best rods")]), inner)


# ---------------- mutations ----------------
def fmt_m(m):
    s = f"{m:g}"
    return s + "×"


CLS_COL = {"Regular": "#4aa3ff", "Limited / event": "#ffb02e", "Admin event": "#ff5fa2"}
TAGN = {"natural": "Natural catch", "appraisal": "Appraisal", "rod": "Rod", "bait": "Bait", "weather": "Weather", "event": "Event", "enchantment": "Enchantment"}


def mut_faq():
    d = D(); mm = d["mut"]
    top = mm[0]
    ap = sum(1 for m in mm if m["ap"])
    return [
        ("What is the best mutation in Fisch?", f"{top['n']} has the highest multiplier in our list at {fmt_m(top['m'])}, followed by {mm[1]['n']} ({fmt_m(mm[1]['m'])}) and {mm[2]['n']} ({fmt_m(mm[2]['m'])}). A higher multiplier is worth more only if you can actually roll it, so check the source column."),
        ("How do mutations affect sell value?", "A mutation multiplies the sell value of the fish it lands on. A fish worth 1,000 C$ sells for 10,000 C$ with a 10× mutation. Shiny and Sparkling add their own bonus on top."),
        ("Can you get mutations from the Appraiser?", f"Yes. The Appraiser in Moosewood re-rolls a fish's weight and mutation as if you had caught it again, for about 30% of the fish's current value, or 22.5% with the Appraiser's Luck gamepass. {ap} of the mutations here are marked as appraisable by both sources; the rest come only from rods, bait, weather, events or natural catches."),
        ("Can appraisal remove Shiny or Sparkling?", "No. Shiny and Sparkling stay on the fish. Appraisal can swap a mutation you like for a worse one, so do not gamble a high-multiplier fish just to see what happens."),
        ("Do my rod and enchantments help when appraising?", "No. Event boosts such as Mutation Surge and Shiny Surge apply to appraisal, but rod and enchantment bonuses do not."),
        ("How many mutations are in Fisch?", f"We list {len(mm)} mutations where at least two sources agree on the multiplier. Fisch Calculator counts around 390 including limited and admin ones."),
    ]


def mutations_body():
    d = D(); mm = d["mut"]; c = counts()
    cards = "".join(f'<li class="sfa-tile" style="--rar:{CLS_COL.get(m["c"], "#9aaabe")}">{thumb("mut", m["n"], m["i"], CLS_COL.get(m["c"], "#9aaabe"), "spark")}<div><b>{esc(m["n"])}</b><span>{fmt_m(m["m"])} sell value</span></div></li>' for m in mm[:12])
    rows = []
    for m in mm:
        col = CLS_COL.get(m["c"], "#9aaabe")
        ap = "Yes" if m["ap"] else ("No" if m["ap"] is False else "—")
        tags = ", ".join(TAGN[t] for t in m["tg"]) or "—"
        rows.append(f'<tr data-cls="{esc(m["c"] or "Unclassified")}" data-ap="{ap}" data-name="{esc(m["n"].lower())}" data-mult="{m["m"]}">'
                    f'<th scope="row"><span class="sfa-nm">{thumb("mut", m["n"], m["i"], col, "spark")}<span>{esc(m["n"])}</span></span></th>'
                    f'<td data-sort="{m["m"]}"><b>{fmt_m(m["m"])}</b></td><td>{esc(m["c"] or "—")}</td><td>{ap}</td><td>{esc(tags)}</td><td>{esc(m["ad"] or "—")}</td></tr>')
    th = "".join(f'<th scope="col"><button type="button">{h}</button></th>' for h in ["Mutation", "Multiplier", "Type", "Appraisable", "Where it comes from", "Added in"])
    chips = [(k, v) for k, v in CLS_COL.items()]
    bar = filter_bar("mut-table", chips, [("ap", "Appraisable?", ["Yes", "No"])], "Search a mutation, e.g. Aether", "mutations", sorts=[("mult", "Multiplier, highest first"), ("name", "Name A to Z")], chip_key="cls")
    cc = collections.Counter(m["c"] for m in mm)
    ap = sum(1 for m in mm if m["ap"])
    lead = (f"A mutation is a modifier on a fish that multiplies what it sells for, and some are worth more than ten times the base price. Here are {len(mm)} mutations whose multipliers two or more sources agree on, "
            f"with the type, whether the Appraiser can roll it, the kinds of source that produce it and the update that added it.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="top-h">The Most Valuable Mutations</h2>
<p>These twelve have the highest multipliers in the list. Rod-only and event-only mutations often sit at the top, so a big number does not mean you can roll it at will. Check the table for where each one comes from.</p>
<ul class="sfa-tiles">{cards}</ul>
<h2 id="table-h">All Fisch Mutations</h2>
<p>Filter by type, narrow to appraisable mutations, search by name or sort by multiplier. In the source column we show only the kinds of source that two databases both mention for that mutation, so an empty cell means we could not confirm one safely.</p>
{bar}
<div class="table-wrap"><table class="wiki-sort sfa-table" id="mut-table"><caption>Fisch mutations with multipliers (checked {CH})</caption><thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<h2 id="how-h">How Mutations Work</h2>
<p>When you reel in a fish, the game can attach one mutation to it. The multiplier then scales the sale. A fish worth 1,000 C$ with a 10× mutation sells for 10,000 C$, and Shiny or Sparkling stack on top of that. Most mutations come from a rod, bait, enchantment, weather or event that gives you a percentage chance on each catch. A few can also be rolled naturally on any catch, but at tiny odds. In our list, {cc.get('Regular', 0)} are regular mutations, {cc.get('Limited / event', 0)} are tied to limited or event content and {cc.get('Admin event', 0)} come from admin events.</p>
<h2 id="appraisal-h">Rolling Mutations With the Appraiser</h2>
<p>The Appraiser in Moosewood re-rolls a held fish's weight and mutation as if you had just caught it. The fee is about 30% of the fish's current value, dropping to 22.5% with the Appraiser's Luck gamepass. Three details save money. First, rod and enchantment bonuses do not apply to the roll, but event boosts such as Mutation Surge and Shiny Surge do. Second, Shiny and Sparkling can never be removed, though a mutation you already have can be replaced by something worse. Third, seasonal mutations can only be rolled during their season, and several special ones never come from appraisal. {ap} mutations in the table are confirmed appraisable by both sources.</p>
<h2 id="tips-h">Tips for Higher Sell Value</h2>
<ul>
<li>Match your rod to the mutation you want. Many rods give a fixed percentage chance of one mutation per catch; browse them on the <a href="{RODS}">Fisch rods</a> page.</li>
<li>Use enchantments that add mutation chance on a rod that has none of its own. See the <a href="{ENCH}">enchantments list</a> for the effects.</li>
<li>Time your appraisals for events that boost mutation or Shiny odds, and keep a fish you already like as is.</li>
<li>Totems can start a surge on demand; the <a href="{TOTS}">totems page</a> shows effects and prices.</li>
</ul>
{left_out([f"Mutations where the sources disagree on the multiplier, such as Tanned, Part and the status-only entries, and those listed in one source only. About {max(0, 390 - len(mm))} entries counted by Fisch Calculator are not shown.",
           "Exact drop percentages per rod or bait. They change between updates and the sources round them differently.",
           "Source kinds that only one database mentions are not printed."])}
<p class="small wiki-credit">{IMG_CREDIT} Photo coverage: {photo_cov()['mutations'][0]} of {photo_cov()['mutations'][1]} mutations; the rest show a placeholder tile.</p>
<h2 id="src-h">Sources</h2>
{src_list(['wiki', 'bx', 'fc', 'htf'])}
{related([FISH, ENCH, TOTS, RODS, LOCS, HUB])}
<section class="faq" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">Fisch Mutations FAQ</h2>{faq_html(mut_faq())}</section>"""
    return wrap(MUTS, hero("Fisch <b>Mutations</b>", f"{len(mm)} mutations with multipliers, appraisal rules and where each kind comes from, checked against two or more sources.", [(FISH, "Fish"), (ENCH, "Enchantments"), (TOTS, "Totems"), (RODS, "Rods")]), inner)


# ---------------- enchantments ----------------
ENCH_ORDER = ["Regular", "Exalted", "Cosmic", "Twisted", "Sovereign", "Limited", "Quest & special"]
ENCH_COL = {"Regular": "#b8c4cf", "Exalted": "#ffb02e", "Cosmic": "#c76bff", "Twisted": "#ff5fa2", "Sovereign": "#ffd966", "Limited": "#2fc7a1", "Quest & special": "#4aa3ff"}


def ench_faq():
    return [
        ("How do you enchant a rod in Fisch?", "Hold the rod you want to keep, hold an Enchant Relic and use it at the Keepers Altar. The altar only works at night, and the relic is used up. If it is daytime, wait out the cycle or use a Sundial Totem."),
        ("Where is the Keepers Altar?", "It is in a cavern under the Statue of Sovereignty, between Sunstone Island and Moosewood. You dock, climb into the mineshaft and walk to the circular stone at the back."),
        ("What is the difference between Enchant, Exalted, Cosmic and Sovereign relics?", "Enchant and Exalted relics give a primary enchantment from their own sets, and Exalted ones cannot stack with other primaries. Cosmic relics add a secondary enchantment, so they do not replace your primary. Sovereign relics are a late layer used with the pillars around the altar."),
        ("Should I enchant my starter rod?", "Usually not. Relics are scarce, so most guides save them for the Midas Rod and later rods you will keep for a long time."),
        ("How many enchantments are there?", "Both of our main sources count 29 regular, 8 Exalted, 8 Cosmic, 7 Twisted, 9 Sovereign and 12 limited enchantments, plus a few quest-only ones. This page lists the ones whose effects both sources agree on."),
    ]


def enchant_body():
    d = D(); ee = d["ench"]; g = collections.Counter(e["g"] for e in ee)
    rows = []
    for e in sorted(ee, key=lambda x: (ENCH_ORDER.index(x["g"]), x["n"])):
        col = ENCH_COL[e["g"]]
        rows.append(f'<tr data-tier="{esc(e["g"])}" data-name="{esc(e["n"].lower())}"><th scope="row"><span class="sfa-nm">{thumb("ench", e["n"], None, col, "spark")}<span>{esc(e["n"])}</span></span></th>'
                    f'<td><span class="sfa-rar" style="--rar:{col}"><i></i>{esc(e["g"])}</span></td><td>{esc(reword_effects(e["e"])[0])}</td></tr>')
    th = "".join(f'<th scope="col"><button type="button">{h}</button></th>' for h in ["Enchantment", "Set", "What it does"])
    chips = [(k, ENCH_COL[k]) for k in ENCH_ORDER if g.get(k)]
    bar = filter_bar("ench-table", chips, [], "Search an enchantment, e.g. Abyssal", "enchantments", chip_key="tier")
    lead = (f"Enchanting adds a bonus to a rod, and the right one can turn a decent rod into a money or XP machine. This page lists {len(ee)} enchantments with effects that the Official Fisch Wiki and a second database both back up, "
            "plus the rules for using relics at the Keepers Altar so you do not waste one.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="how-h">How Enchanting Works</h2>
<p>Enchanting happens at the Keepers Altar, a cavern under the Statue of Sovereignty between Sunstone Island and Moosewood. You equip the rod you want to improve, hold a relic and use it on the altar stone. It only works at night, so wait for dark or burn a Sundial Totem to skip the daylight. The relic is consumed and the rod shows its new enchantment. Different relic types roll from different sets, so a rare relic does not give you a common enchantment. Exalted enchantments take the same slot as other primaries, while Cosmic ones add a secondary on top, so you can pair one of each.</p>
<h2 id="table-h">All Listed Enchantments</h2>
<p>Pick a set to see only its enchantments, or search by name. Effects are short summaries of what both sources report; values are shown as the sources print them.</p>
{bar}
<div class="table-wrap"><table class="wiki-sort sfa-table" id="ench-table"><caption>Fisch enchantments and their effects (checked {CH})</caption><thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<h2 id="sets-h">The Relic Sets</h2>
<p>In our list, {g.get('Regular', 0)} enchantments come from regular Enchant Relics, {g.get('Exalted', 0)} from Exalted Relics, {g.get('Cosmic', 0)} from Cosmic Relics (the secondary slot), {g.get('Twisted', 0)} from Twisted Relics and {g.get('Sovereign', 0)} from the Sovereign system, which is the late-game combination layer used with the altar pillars. {g.get('Limited', 0)} are limited enchantments tied to seasonal events, and {g.get('Quest & special', 0)} are quest or special rewards. Limited ones can only be rolled while their event relic is available, so grab them when they appear.</p>
<h2 id="tips-h">Tips Before You Spend a Relic</h2>
<ul>
<li>Keep relics for a rod you will use for weeks. The <a href="{BEST}">best rods list</a> shows which ones are worth it.</li>
<li>Match the enchantment to the rod: mutation enchantments suit rods with no mutation of their own, and luck or progress enchantments help rods with weak stats. Compare rods on the <a href="{RODS}">rods page</a>.</li>
<li>Enchantments that add mutation chance work with the <a href="{MUTS}">mutations</a> list, which shows what each multiplier is worth.</li>
<li>Check the weather and time before you travel. A <a href="{TOTS}">Sundial Totem</a> skips the day.</li>
</ul>
{left_out(["Enchantments whose effects the two sources describe differently, including Chaotic, Quantum, Scrapper, Cryogenic, Spooky and Peppermint, are skipped until they match.",
           "Spear and harpoon enchantments and the affix system, which only one of the sources documents in detail.",
           "Relic drop odds, which vary between sources and updates."])}
<h2 id="src-h">Sources</h2>
{src_list(['wiki', 'bx', 'htf'])}
{related([MUTS, TOTS, RODS, BEST, LOCS, HUB])}
<section class="faq" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">Fisch Enchantments FAQ</h2>{faq_html(ench_faq())}</section>"""
    return wrap(ENCH, hero("Fisch <b>Enchantments</b>", f"{len(ee)} rod enchantments with effects, plus how relics and the Keepers Altar work, checked against two sources.", [(RODS, "Rods"), (MUTS, "Mutations"), (TOTS, "Totems"), (BEST, "Best rods")]), inner)


# ---------------- totems ----------------
def tot_cat(t):
    e = (t["ef"] or "") + " " + t["n"]
    if "Hunt" in e: return "Fish hunts"
    if "Surge" in e or "Luminous" in e: return "Surges"
    return "Weather and events"


TOT_COL = {"Weather and events": "#4aa3ff", "Fish hunts": "#ff7a29", "Surges": "#ffd966"}


def tot_faq():
    d = D(); tt = d["tot"]
    return [
        ("What do totems do in Fisch?", "A totem is a one-use item that changes the weather or starts a localized event when you use it. Our list covers weather totems, surge totems and fish hunt totems."),
        ("How many totems are there?", f"Both of our main sources agree on {len(tt)} currently obtainable totems. The Official Fisch Wiki counts a few more that can no longer be obtained."),
        ("Can I use a totem during the same weather?", "No. The game does not let you start a weather or event that is already running, so the Aurora Totem will not work during an Aurora."),
        ("Which totem skips the day?", "The Sundial Totem advances the daylight cycle. It is handy for the Keepers Altar, which only accepts relics at night."),
        ("Where do I buy totems?", "Prices and shops are in the table. The Daily Shop near Moosewood, the Black Market and Kaito's Weekly Shop also sell some at other prices; we only print a price that two sources both give."),
    ]


def totems_body():
    d = D(); tt = d["tot"]; c = counts()
    rows = []
    for t in tt:
        cat = tot_cat(t); col = TOT_COL[cat]
        price = f"{t['pr']:,} C$" + (f" · {t['wh']}" if t["wh"] else "") if t["pr"] and t["wh"] else "—"
        rows.append(f'<tr data-cat="{esc(cat)}" data-name="{esc(t["n"].lower())}" data-price="{t["pr"] or 0}"><th scope="row"><span class="sfa-nm">{thumb("totem", t["n"], None, col, "spark")}<span>{esc(t["n"])}</span></span></th>'
                    f'<td>{esc(reword_totem(t["ef"]))}</td><td data-sort="{t["pr"] or 0}">{esc(price)}</td><td>{esc(cat)}</td><td>{esc(t["st"] or "—")}</td></tr>')
    th = "".join(f'<th scope="col"><button type="button">{h}</button></th>' for h in ["Totem", "Effect", "Price and where", "Kind", "Status"])
    bar = filter_bar("tot-table", [(k, v) for k, v in TOT_COL.items()], [], "Search a totem, e.g. Aurora", "totems", sorts=[("price", "Price, highest first"), ("name", "Name A to Z")], chip_key="cat")
    cat = collections.Counter(tot_cat(t) for t in tt)
    priced = sum(1 for t in tt if t["pr"] and t["wh"])
    lead = (f"Totems are one-use items that let you take control of the weather and trigger events instead of waiting for them. This page lists all {len(tt)} currently obtainable totems with what each one does, "
            f"and a price and place wherever two sources print the same number.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="table-h">All Fisch Totems</h2>
<p>Search by name, filter by kind or sort by price. The price column only appears when both sources give the same amount; a dash means prices differ between sources or the totem comes from somewhere other than a C$ shop.</p>
{bar}
<div class="table-wrap"><table class="wiki-sort sfa-table" id="tot-table"><caption>Fisch totems, effects and prices (checked {CH})</caption><thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<h2 id="how-h">How Totems Work</h2>
<p>Equip a totem and interact with it to use it. The totem disappears and the weather or event starts for the server. You cannot start something that is already active. The {cat.get('Weather and events', 0)} weather and event totems change conditions such as rain, wind, fog, an Aurora or an Eclipse. The {cat.get('Surges', 0)} surge totems start boosts for Shiny or Mutation chances, or a Day or Night of the Luminous. The {cat.get('Fish hunts', 0)} hunt totems start a fish hunt for a big target such as a Megalodon, Kraken or Scylla. Because only {priced} totems have a confirmed price and place, check the shop in-game before you travel.</p>
<h2 id="tips-h">When Are Totems Worth It?</h2>
<ul>
<li>Use a Sundial Totem to reach night faster for the Keepers Altar. See <a href="{ENCH}">enchantments</a> for why night matters.</li>
<li>Pair a mutation or Shiny surge with fish you already like. A bigger multiplier on a big fish pays back more, and <a href="{MUTS}">mutations</a> explains how multipliers stack.</li>
<li>Choose weather that your target fish needs. The <a href="{FISH}">fish list</a> shows weather and time for each fish.</li>
<li>Hunts and storms can be crowded. Try them with friends or on a quiet server so you can enjoy the event.</li>
</ul>
{left_out(["Totems that Bloxodes does not list as obtainable now, including ones the Official Fisch Wiki marks as unobtainable.", "Prices that differ between sources, shop stock that rotates daily or weekly, and map coordinates.", "Exact event durations, which only one source gives."])}
<h2 id="src-h">Sources</h2>
{src_list(['wiki', 'bx'])}
{related([EVTS, ENCH, MUTS, FISH, LOCS, HUB])}
<section class="faq" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">Fisch Totems FAQ</h2>{faq_html(tot_faq())}</section>"""
    return wrap(TOTS, hero("Fisch <b>Totems</b>", f"{len(tt)} totems that change weather and start events, with effects and the prices two sources agree on.", [(EVTS, "Events"), (ENCH, "Enchantments"), (MUTS, "Mutations"), (FISH, "Fish")]), inner)


# ---------------- NPCs ----------------
def npc_faq():
    d = D(); c = counts()
    return [
        ("How many NPCs are in Fisch?", f"We list {c['npc']} regular NPCs that two sources place at the same location, and {c['quest']} of them give quests. Event NPCs and removed NPCs are left out because they are not always in the game."),
        ("Where are the Appraiser, Merchant and Angler?", "In Moosewood Village, next to each other on the main path up from the beach. Use the location filter to see every NPC in Moosewood."),
        ("Which NPCs give quests?", "Tap the Quest givers chip. A quest giver here has a quest page on the Official Fisch Wiki and is also listed as a quest giver on Bloxodes."),
        ("Why are some NPCs missing?", "We keep NPCs only when the wiki and a second database agree on the name and the location. Anything listed by one source, or in disagreement, is skipped."),
    ]


def npcs_body():
    d = D(); nn = d["npc"]; c = counts()
    import fisch_quests as FQ
    qg = {}
    for r in d["rods"]:
        if FQ.has(r["name"]):
            qg.setdefault(FQ.npc_short(r["name"]), []).append((r["name"], r["slug"]))
    loc_slugs = {slug(x["n"]) for x in loc_info()}
    locs = collections.Counter(x["l"] for x in nn)
    rows = []
    for x in nn:
        col = "#ffb02e" if x["q"] else "#4aa3ff"
        lk = f'<a href="{LOCS}#{slug(x["l"])}">{esc(x["l"])}</a>' if slug(x["l"]) in loc_slugs else esc(x["l"])
        ql = qg.get(x["n"], [])
        qlh = "".join(f'<br><a class="fq-link" href="{esc(rs)}.html#quest">{esc(FQ.anchor(rn))}</a>' for rn, rs in ql)
        rows.append(f'<tr data-q="{"Quest giver" if x["q"] else "Service or other"}" data-loc="{esc(x["l"])}" data-name="{esc(x["n"].lower())}"><th scope="row"><span class="sfa-nm">{thumb("npc", x["n"], x["i"], col, "person")}<span>{esc(x["n"])}{qlh}</span></span></th>'
                    f'<td data-sort="{esc(x["l"].lower())}">{lk}</td><td>{"Quest giver" if x["q"] else "—"}</td></tr>')
    th = "".join(f'<th scope="col"><button type="button">{h}</button></th>' for h in ["NPC", "Location", "Quests"])
    bar = filter_bar("npc-table", [("Quest giver", "#ffb02e"), ("Service or other", "#4aa3ff")], [("loc", "All locations", sorted(locs))], "Search an NPC, e.g. Appraiser", "NPCs", chip_key="q")
    top = locs.most_common(8)
    tt = "".join(f'<tr><th scope="row">{esc(l)}</th><td>{k}</td></tr>' for l, k in top)
    lead = (f"Fisch is full of people to talk to: shopkeepers, quest givers, trainers and the Appraiser who re-rolls your catch. This directory lists {c['npc']} regular NPCs and where each one stands, "
            f"{c['quest']} of whom give quests. Names and places are kept only when the Official Fisch Wiki and a second database agree.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="table-h">Fisch NPC Directory</h2>
<p>Filter by location, show only quest givers or search a name. Pictures are the NPC icons from the Official Fisch Wiki; a few NPCs have none, so they show a placeholder tile.</p>
{bar}
<div class="table-wrap"><table class="wiki-sort sfa-table" id="npc-table"><caption>Fisch NPCs by location (checked {CH})</caption><thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<h2 id="where-h">Where Most NPCs Live</h2>
<p>The busiest locations in our directory are listed below. If you are new, Moosewood is the best place to learn the ropes because the Merchant, Appraiser, Angler and Inn Keeper are all near the village. Sailing to a new island usually means meeting its own shopkeeper and quest giver.</p>
<div class="table-wrap"><table class="sfa-table"><caption>Locations with the most regular NPCs</caption><thead><tr><th scope="col">Location</th><th scope="col">NPCs</th></tr></thead><tbody>{tt}</tbody></table></div>
<h2 id="quests-h">How NPC Quests Work</h2>
<p>Quest givers hand out tasks that usually ask you to catch or turn in something and reward you with items, rods or progress. Several rods in the game unlock this way, so use the <a href="{RODS}#special-h">special rod unlocks</a> guide to see which NPC to visit. Quest givers who hand out a rod link straight to that rod's quest guide in the table above. The Angler appears on several islands and gives repeatable fish quests. Browse the <a href="{FISH}">fish list</a> to see what you can catch for him.</p>
{left_out(["Event NPCs and removed NPCs, even when the wiki still has a page for them.", "155 wiki NPC pages that have no matching entry in the second database or a different location, plus 250 more that are event-only or removed.", "Quest steps and dialogue, which are long and change with updates."])}
<p class="small wiki-credit">{IMG_CREDIT} Photo coverage: {photo_cov()['NPCs'][0]} of {photo_cov()['NPCs'][1]} NPCs.</p>
<h2 id="src-h">Sources</h2>
{src_list(['wiki', 'bx'])}
{related([LOCS, FISH, RODS, EVTS, HUB])}
<section class="faq" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">Fisch NPCs FAQ</h2>{faq_html(npc_faq())}</section>"""
    return wrap(NPCS, hero("Fisch <b>NPCs</b>", f"{c['npc']} regular NPCs with their locations, including {c['quest']} quest givers, where the wiki and a second source agree.", [(LOCS, "Locations"), (RODS, "Rods"), (FISH, "Fish"), (EVTS, "Events")]), inner)


# ---------------- events ----------------
import datetime as _dt

EV_NAME = {"2nd Anniversary": "Fisch's 2nd Anniversary", "Fischfest 2": "Fischfest 2026", "Fischfest 1": "Fischfest 2025", "Easter 2": "Easter Egg Hunt 2026",
           "Fischmas 2": "Fischmas 2025", "Fischgiving 2": "Fischgiving 2025", "Smurfs Movie Event": "Smurfs movie event", "FischFright 3": "FischFright 2026"}


def _dd(s):
    return _dt.date.fromisoformat(s).strftime("%b %-d, %Y")


def ev_faq():
    d = D(); ev = d["ev"]
    latest = ev[0]
    return [
        ("What was the latest Fisch event?", f"The most recent event both of our sources agree on is {EV_NAME.get(latest['wn'], latest['wn'])}, which ran from {_dd(latest['s'])} to {_dd(latest['e'])}. Check the in-game announcements for anything newer."),
        ("When is the next Fisch event?", "There is no fixed public schedule. The developers announce events shortly before they start, and Bloxodes notes that no new details had been announced at its last update. Watch the official Fisch Discord and in-game notices."),
        ("What do Fisch events give?", "Seasonal events usually add quests from NPCs, limited fish, special currency, bait crates and items. Many also add event mutations and enchantments, so check the mutations and enchantments pages."),
        ("Can I start events myself?", "Some of them. Totems can start weather and fish hunts. See the table of event totems on this page and the totems guide."),
        ("Why are only a few events listed?", "A date is printed only when two sources give the same start and end. Events with different dates, or listed by one source only, are skipped."),
    ]


def events_body():
    d = D(); ev = d["ev"]; tt = d["tot"]
    rows = []
    for e in ev:
        nm = EV_NAME.get(e["wn"], e["wn"])
        pic = thumb("event", nm, e["i"], "#ffb02e", "spark")
        alias = f' <span class="small">(Bloxodes: {esc(e["n"])})</span>' if slug(e["n"]) not in slug(nm) else ""
        days = (_dt.date.fromisoformat(e["e"]) - _dt.date.fromisoformat(e["s"])).days
        rows.append(f'<tr><th scope="row"><span class="sfa-nm">{pic}<span>{esc(nm)}{alias}</span></span></th><td data-sort="{e["s"]}">{_dd(e["s"])}</td><td>{_dd(e["e"])}</td><td>{days} days</td><td>{esc(e["ty"] or "—")}</td></tr>')
    th = "".join(f'<th scope="col"><button type="button">{h}</button></th>' for h in ["Event", "Starts", "Ends", "Length", "Kind"])
    trig = [t for t in tt if tot_cat(t) != "Weather and events" or any(k in (t["ef"] or "") for k in ("Storm", "Collapse", "Avalanche", "Blizzard", "Meteor", "Wrath", "Aurora", "Eclipse", "Moon", "Starfall"))]
    tr2 = "".join(f'<tr><th scope="row">{esc(t["n"])}</th><td>{esc(reword_totem(t["ef"]))}</td><td>{esc(f"{t["pr"]:,} C$ · {t["wh"]}") if t["pr"] and t["wh"] else "—"}</td></tr>' for t in trig)
    lead = (f"Events are the limited-time moments that change Fisch: new quests, special fish, boosted odds and seasonal prizes. Below is a dated timeline of {len(ev)} events whose start and end dates two sources agree on, "
            "plus the totems that let you start some localized events on your own.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="timeline-h">Fisch Event Timeline</h2>
<p>Newest first. Dates are the calendar days each event started and ended; the sources print times in Pacific or UTC, so we treat a one-day difference as the same event and show the day from the wiki.</p>
<div class="table-wrap"><table class="wiki-sort sfa-table"><caption>Fisch events with start and end dates (checked {CH})</caption><thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<h2 id="kinds-h">What Fisch Events Are Like</h2>
<p>Seasonal events such as FischFright, Fischgiving, Fischmas and Fischfest return each year with a new number, which is why you will see names like FischFright 3. They tend to bring quests from temporary NPCs, event fish, currency and bait crates, and often limited enchantments and mutations. Update events and expansions arrive without a fixed schedule, and the developers announce them close to the date. Because an event can remove its content when it ends, spend your tokens and relics before the last day.</p>
<h2 id="totem-h">Events You Can Start With a Totem</h2>
<p>These totems start a weather or hunt event on your server when you use them. The price shows only when both sources agree.</p>
<div class="table-wrap"><table class="sfa-table"><caption>Event and weather totems</caption><thead><tr><th scope="col">Totem</th><th scope="col">What it starts</th><th scope="col">Price and where</th></tr></thead><tbody>{tr2}</tbody></table></div>
<h2 id="tips-h">How to Get the Most From an Event</h2>
<ul>
<li>Read the event announcement on day one so you know where its quests and shop appear.</li>
<li>Catch event fish while you can. Fish and relics from past events may not return.</li>
<li>Look at the <a href="{ENCH}">enchantments</a> and <a href="{MUTS}">mutations</a> lists for limited effects that come with the event.</li>
<li>Check <a href="{CODES}">Fisch codes</a> for event-linked rewards that expire.</li>
</ul>
{left_out(["Events where the two sources give different dates, such as expansions that Bloxodes dates to the update weekend and the wiki to a longer window.", "Admin events, localized hunts and countdown events, which are documented by only one source in detail.", "Rewards lists and quest steps, which change by event and are long."])}
<p class="small wiki-credit">{IMG_CREDIT} Photo coverage: {photo_cov()['events'][0]} of {photo_cov()['events'][1]} events.</p>
<h2 id="src-h">Sources</h2>
{src_list(['wiki', 'bxev', 'bx'])}
{related([TOTS, ENCH, MUTS, NPCS, CODES, HUB])}
<section class="faq" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">Fisch Events FAQ</h2>{faq_html(ev_faq())}</section>"""
    return wrap(EVTS, hero("Fisch <b>Events</b>", f"A dated timeline of {len(ev)} Fisch events plus the totems that start weather and hunts, kept to dates two sources agree on.", [(TOTS, "Totems"), (ENCH, "Enchantments"), (MUTS, "Mutations"), (CODES, "Codes")]), inner)


# ---------------- rods (upgraded list page) ----------------
GSHORT = {"shop": "Shop", "crafted": "Crafted", "bestiary": "Bestiary", "quest": "Quest", "other": "Other"}
GCOL = {"shop": "#4aa3ff", "crafted": "#c76bff", "bestiary": "#2fc7a1", "quest": "#ffb02e", "other": "#b8c4cf"}
EVENT_COL = "#ff4d6d"


def rods_faq(rods):
    nq = sum(1 for x in rods if x["group"] == "quest"); nb = sum(1 for x in rods if x["group"] == "bestiary"); nc = sum(1 for x in rods if x["group"] == "crafted")
    by = {x["name"]: x for x in rods}
    return [
        ("What is the best rod in Fisch?", "The Official Fisch Wiki's progression guide ends with the Olympian Godbreaker and the Stellarwave Melody as the two best all-round rods, and Fisch Calculator agrees. Both are endgame goals, so see the best rods page for what to buy on the way."),
        ("How many rods are in Fisch?", f"This list has {len(rods)} currently obtainable rods whose stats two or more sources agree on: {sum(1 for x in rods if x['group'] == 'shop')} shop rods, {nc} crafted, {nb} from Bestiaries, {nq} from quests and {sum(1 for x in rods if x['group'] == 'other')} from levels, codes and other sources. It also lists the {len(EVENT_RODS)} limited Fischmas 3 rods, which stay available until January 9, 2027, plus the {len(FF_RODS)} rods from the December 19, 2026 Frozen Furnace update; rods from past events are not included."),
        ("What new rods were added to Fisch in December 2026?", "Fischmas 3 added the Nutcracker Caster, Gift Rod, Santa's Wishkeeper, Snowman Rod, Cookie Caster, Northstar Line, Milk Rod, Krampus-Kutter and Candy Cane-Clobber. The Frozen Furnace update on December 19, 2026 added Fallen Divinity, the Gemstone Rod and the Rod of The Nevermoor. All of them are in the Event filter, and the how to get section explains each unlock."),
        ("What is the best early rod in Fisch?", "Most guides go from the Flimsy Rod to the free Magma Rod, which the Orc at Roslit Bay hands over for one Pufferfish, then the Midas Rod from the Travelling Merchant for 55,000 C$."),
        ("How do I get quest rods in Fisch?", f"Use the Quest chip or the special rod unlocks section. {nq} rods come from NPCs, and each row names who hands it out and where. Some quest rods also have a level or C$ requirement."),
        ("What are Bestiary rods?", f"{nb} rods unlock after you complete a share of a location's Bestiary, such as 40% or 50% of a bestiary, and then buy the rod at the listed location, usually with a level or C$ gate."),
        ("How do crafted rods work?", f"{nc} rods are crafted at a crafting station from materials. The unlock section lists the materials, the level and the station location for each."),
        ("Which Fisch rod has the most Luck?", "Sort the table by Luck or pick Luck in the sort menu. Rods with extreme values often carry drawbacks or odd requirements, so read the passive column before you chase them."),
        ("Do rods have rarities?", "No. Fisch does not give rods rarity tiers. We colour each rod's tile with the name colour from the in-game rod menu."),
    ]


def _qlink(x, short=False):
    import fisch_quests as FQ
    if not FQ.has(x["name"]):
        return ""
    a = FQ.anchor(x["name"])
    return (f'<br><a class="fq-link" href="{esc(x["slug"])}.html#quest" title="{esc(a)}" aria-label="{esc(a)}">Quest guide →</a>')


def _clink(x):
    import fisch_craft as FC
    if not FC.has(x["name"]):
        return ""
    a = FC.anchor(x["name"])
    return (f'<br><a class="fq-link" href="{esc(x["slug"])}.html#craft" title="{esc(a)}" aria-label="{esc(a)}">Crafting guide →</a>')


RODS_MOD, RODS_MOD_HUMAN, RODS_MOD_TZ = "2026-12-23", "December 23, 2026", "2026-12-23T16:20:00-05:00"
EVENT_GUIDE = "fisch-fischmas-3-rods.html"
NP = "Not published yet"
# Fischmas 3 limited rods (event runs Dec 12, 2026 to Jan 9, 2027). Only facts two or more sources agree on; everything else says "Not published yet".
EVENT_RODS = [
    dict(name="Gift Rod", anchor="gift-rod", img="assets/fisch/rods/gift-rod.webp", how="Free Advent Calendar gift on December 25", loc="Moosewood",
         lure="125%", luck="125%", control="0.15", resil="25%", kg="100,000 kg", n=dict(lure=125, luck=125, control=0.15, resil=25, kg=100000),
         passive="15% chance for Gifted (2.5x), 30% in Winter"),
    dict(name="Nutcracker Caster", anchor="nutcracker-caster", img="assets/fisch/rods/nutcracker-caster.webp", how="Free Advent Calendar gift on December 5", loc="Moosewood",
         lure="60%", luck="100%", control="0.1", resil="15%", kg="75,000 kg", n=dict(lure=60, luck=100, control=0.1, resil=15, kg=75000),
         passive="Bite every 8 s: +15% progress; 25% Nutty (5x)"),
    dict(name="Santa's Wishkeeper", anchor="santas-wishkeeper", img=None, how="Reward for finishing Santa's questline", loc="North Pole",
         lure="125%", luck="255%", control="0.2", resil="25%", kg="No limit (∞)", n=dict(lure=125, luck=255, control=0.2, resil=25, kg=1e30),
         passive="35% Wonderstruck (8x), 10% Miraculous (12.25x)"),
    dict(name="Snowman Rod", anchor="snowman-rod", img=None, how="Sold for Peppermints at the event shop", loc="North Pole",
         lure="80%", luck="90%", control="0.05", resil="20%", kg="8,000 kg", n=dict(lure=80, luck=90, control=0.05, resil=20, kg=8000),
         passive="25% chance for Snowman (6x)", cost="2,500 Peppermints"),
    # Added December 20, 2026: other Fischmas 3 rods (version 2.14 lists seven rods; these five were missing from this list).
    dict(name="Cookie Caster", anchor="cookie-caster", img="assets/fisch/rods/cookie-caster.webp", how="Sold for Peppermints next to the Merchant in Winter Village", loc="Winter Village",
         lure="25%", luck="55%", control="0.1", resil="9%", kg="200 kg", n=dict(lure=25, luck=55, control=0.1, resil=9, kg=200),
         passive="25% chance for Cookie (5x); double chance for Sugar and Molasses Cookies", cost="500 Peppermints", new=True),
    dict(name="Northstar Line", anchor="northstar-line", img="assets/fisch/rods/northstar-line.webp", how="Sold for Peppermints near the big Christmas tree in Winter Village", loc="Winter Village",
         lure="99%", luck="125%", control="0.05", resil="25%", kg="100,000 kg", n=dict(lure=99, luck=125, control=0.05, resil=25, kg=100000),
         passive="25% chance for Northstar (10x); +5% Shiny and Sparkling; falling stars add progress", cost="12,000 Peppermints", new=True),
    dict(name="Milk Rod", anchor="milk-rod", img="assets/fisch/rods/milk-rod.webp", how="Reward for Santa's Tradition quest: find all 8 milk and cookies sets", loc="Snowfall Village",
         lure="100%", luck="125%", control="0.25", resil="10%", kg="Disputed (see note)", n=dict(lure=100, luck=125, control=0.25, resil=10),
         passive="+30% progress at the start of the reeling minigame", cost="Quest reward", new=True),
    dict(name="Krampus-Kutter", anchor="krampus-kutter", img="assets/fisch/rods/krampus-kutter.webp", how="Finish Santa's questline, clear the Supercomputer's Krampus Kraken step, then buy", loc="Santa's Workshop",
         lure="90%", luck="250%", control="0.1", resil="12%", kg="No limit (∞)", n=dict(lure=90, luck=250, control=0.1, resil=12, kg=1e30),
         passive="25% Nice (5.2x), 25% Naughty (2.5x); stats reroll every cast", cost="10,000 Peppermints", new=True),
    dict(name="Candy Cane-Clobber", anchor="candy-cane-clobber", img="assets/fisch/rods/candy-cane-clobber.webp", how="Build the Gumdrop bridge in Gingerbread Town with all 6 Gumdrops, then buy", loc="Gingerbread Town",
         lure="150%", luck="222%", control="0.1", resil="30%", kg="No limit (∞)", n=dict(lure=150, luck=222, control=0.1, resil=30, kg=1e30),
         passive="25% chance for Candied (7.8x), 50% on a perfect cast; Festive Axe adds progress", cost="20,000 Peppermints", new=True),
    # Added December 20, 2026: Frozen Furnace update (version 2.15, December 19, 2026).
    dict(name="Fallen Divinity", anchor="fallen-divinity", img=None, how="Complete Sno's three trials at the top of Snowcap Island", loc="Snowcap Island",
         lure="111%", luck="339%", control="0.11", resil="11%", kg="No limit (∞)", n=dict(lure=111, luck=339, control=0.11, resil=11, kg=1e30),
         passive="Angel's Blessing and Devil's Temptation modes; Perfectly Balanced with a partner", cost="Quest reward", new=True, ff=True),
    dict(name="Gemstone Rod", anchor="gemstone-rod", img="assets/fisch/rods/gemstone-rod.webp", how="Finish the Frost-Born Smith's three quests, then craft it (restricted until The Beauty of Geology)", loc="Frozen Furnace",
         lure="25%", luck="108%", control="-0.1", resil="-10%", kg="No limit (∞)", n=dict(lure=25, luck=108, control=-0.1, resil=-10, kg=1e30),
         passive="Bedazzled catches can bring up a gemstone", cost="1,500,000 C$ to craft", new=True, ff=True),
    dict(name="Rod of The Nevermoor", anchor="rod-of-the-nevermoor", img=None, how="Solve Yorick's riddles and quests, then craft it (restricted until Shoulder the Burden)", loc="Nevermoor",
         lure="120%", luck="280%", control="0.12", resil="-6,552,254%", kg="12,232,008 kg", n=dict(lure=120, luck=280, control=0.12, resil=-6552254, kg=12232008),
         passive="Black Ice 50% (6x), Glacial 25% (8x), Blue Ice 15% (8x), Dry Ice 10% (10x)", cost="3,000,000 C$ to craft", new=True, ff=True),
]
EVENT_TAG = '<br><span class="small">Limited event rod · Fischmas 3 · until Jan 9, 2027</span>'
FF_TAG = '<br><span class="small">New rod · Frozen Furnace update · Dec 19, 2026</span>'


def _event_rows():
    out = []
    for e in EVENT_RODS:
        new = e.get("new")
        link = f'#{e["anchor"]}' if new else f'{EVENT_GUIDE}#{e["anchor"]}'
        guide = (f'<a class="fq-link" href="#{e["anchor"]}">How to get ↓</a>' if new
                 else f'<a class="fq-link" href="{link}">Fischmas 3 rod guide →</a>')
        tag = FF_TAG if e.get("ff") else EVENT_TAG
        if e["img"]:
            icon = f'<span class="sfa-th sfa-th-real rodth" style="--rar:{EVENT_COL}"><img src="{FW._ver(e["img"])}" alt="{esc(e["name"])} rod icon" width="48" height="48" loading="lazy" decoding="async"></span>'
        else:
            icon = f'<span class="sfa-th sfa-th-ph" style="--rar:{EVENT_COL}" role="img" aria-label="{esc(e["name"])} placeholder tile">?</span>'
        cost = e.get("cost") or ("Free on its Advent day" if e["loc"] == "Moosewood" else "Quest reward")
        cells = "".join(f'<td data-sort="{e["n"].get(k, "")}">{esc(e[k])}</td>' for k in ("lure", "luck", "control", "resil")) + f'<td data-sort="{e["n"].get("kg", "")}">{esc(e["kg"])}</td>'
        n = e["n"]
        out.append(f'<tr data-grp="Event" data-loc="{esc(e["loc"])}" data-name="{esc(e["name"].lower())}" data-price="0" data-luck="{n.get("luck", "")}" data-lure="{n.get("lure", "")}" data-control="{n.get("control", "")}" data-resil="{n.get("resil", "")}" data-kg="{n.get("kg", "")}">'
                   f'<th scope="row"><span class="sfa-nm">{icon}<span><a href="{link}">{esc(e["name"])}</a>{tag}</span></span></th>'
                   f'<td><span class="sfa-rar" style="--rar:{EVENT_COL}"><i></i>Event</span></td>'
                   f'<td data-sort="0">{esc(cost)}</td><td>{esc(e["how"])}<br>{guide}</td><td>{esc(e["loc"])}</td>'
                   f'{cells}<td>{esc(e["passive"])}</td></tr>')
    return "".join(out)


def hero_dated(h):
    return h.replace(f'<time datetime="{CHECKED}">{CH}</time>', f'<time datetime="{RODS_MOD_TZ}">{RODS_MOD_HUMAN}</time>', 1)



FF_RODS = [e for e in EVENT_RODS if e.get("ff")]
NEW_RODS = [e for e in EVENT_RODS if e.get("new")]


def new_rods_html():
    W = "https://fischipedia.org/wiki/"
    rows = []
    for e in NEW_RODS:
        rows.append(f'<tr><th scope="row"><a href="#{e["anchor"]}">{esc(e["name"])}</a></th><td>{"Frozen Furnace" if e.get("ff") else "Fischmas 3"}</td>'
                    f'<td>{esc(e.get("cost") or "")}</td><td>{esc(e["lure"])}</td><td>{esc(e["luck"])}</td><td>{esc(e["control"])}</td><td>{esc(e["resil"])}</td><td>{esc(e["kg"])}</td></tr>')
    tbl_ = ('<div class="table-wrap"><table class="sfa-table"><caption>New Fisch rods added to this list on December 20, 2026</caption><thead><tr>'
            '<th scope="col">Rod</th><th scope="col">Update</th><th scope="col">Cost</th><th scope="col">Lure</th><th scope="col">Luck</th><th scope="col">Control</th><th scope="col">Resil.</th><th scope="col">Max kg</th>'
            '</tr></thead><tbody>' + "".join(rows) + '</tbody></table></div>')
    return f"""<h2 id="new-rods">New Fisch Rods in December 2026: How to Get Each One</h2>
<p>Two December updates brought new rods. Fischmas 3, live since December 12, 2026, added seven rods in total, and five of them were missing from this list until now. The Frozen Furnace update on December 19, 2026 added three more. Each rod below has its unlock steps, and every step and stat was checked against at least two sources on December 20, 2026.</p>
{tbl_}
<h3 id="fischmas-3-more">More Fischmas 3 rods</h3>
<p>The four Fischmas 3 rods already on this list are covered in the <a href="{EVENT_GUIDE}">new Fisch rods guide</a>. These five are the rest of the event's rod list. Peppermints are the event currency.</p>

<h3 id="cookie-caster">Cookie Caster</h3>
<p>The cheapest Peppermint rod of the event. Look for it beside the Merchant in Winter Village and buy it for 500 Peppermints. Its Cookie mutation, worth 5x the sale price, lands on about a quarter of catches, and it doubles your odds of pulling up Sugar Cookies and Molasses Cookies. Sources: <a href="{W}Cookie_Caster" rel="noopener" target="_blank">Official Fisch Wiki</a>, <a href="https://beebom.com/all-fischmas-3-rods-in-fisch/" rel="noopener" target="_blank">Beebom</a> and <a href="https://www.mrguider.org/articles/fisch-tier-list/" rel="noopener" target="_blank">MrGuider</a>.</p>

<h3 id="northstar-line">Northstar Line</h3>
<p>Sold for 12,000 Peppermints. From the huge Christmas tree in the middle of Winter Village, head left toward the nearby house and the rod is there. It rolls the Northstar mutation (10x) on a quarter of catches and adds 5% to both Shiny and Sparkling odds. During the minigame, groups of shining stars drop onto the fish every few seconds; each star raises the Northstar chance a little and adds progress while the fish is inside your bar. Sources: Official Fisch Wiki, Beebom and MrGuider.</p>

<h3 id="milk-rod">Milk Rod</h3>
<ol>
<li>Finish Santa's main questline at the North Pole first. The Tradition quest only opens after it.</li>
<li>Start Tradition, which asks you to eat the milk and cookies that villagers left out for Santa.</li>
<li>Find all 8 milk and cookies sets around Snowfall Village and the North Pole: on porches and steps of the houses by the big Christmas tree, on a table in the Merchant's shop, and at the lone icy house outside the village. They only appear once the quest has started.</li>
<li>The rod unlocks on its own once the eighth set is collected.</li>
</ol>
<p>The Milk Rod adds 30% progress as soon as reeling begins. Its max weight is disputed: the Official Fisch Wiki, Sportskeeda and MrGuider list no limit, while Pro Game Guides and TechWiser list 8,000 kg. Sources: <a href="{W}Milk_Rod" rel="noopener" target="_blank">Official Fisch Wiki</a>, <a href="https://www.sportskeeda.com/roblox-news/fisch-milk-rod-guide-tradition-quest" rel="noopener" target="_blank">Sportskeeda</a>, <a href="https://progameguides.com/roblox/how-to-get-the-milk-rod-in-fischmas-3-all-8-milk-cookies-location-guide/" rel="noopener" target="_blank">Pro Game Guides</a> and <a href="https://techwiser.com/fisch-milk-cookies-locations-milk-rod-guide/" rel="noopener" target="_blank">TechWiser</a>.</p>

<h3 id="krampus-kutter">Krampus-Kutter</h3>
<ol>
<li>Complete Santa's questline, including the gift chute fight where you catch the Krampus Kraken.</li>
<li>Go back to Santa's workshop and talk to the Supercomputer.</li>
<li>Show it the Krampus Kraken and choose to release the fish. The tube holding the rod then opens.</li>
<li>Buy the Krampus-Kutter for 10,000 Peppermints.</li>
</ol>
<p>Every cast rerolls this rod's stats, a bit like the Random Rod. Each fish has a 25% chance to be Nice (5.2x) and a 25% chance to be Naughty (2.5x), and its weight can swing up or down. Sources: <a href="{W}Krampus-Kutter" rel="noopener" target="_blank">Official Fisch Wiki</a>, <a href="https://www.sportskeeda.com/roblox-news/fisch-krampus-kutter-rod-guide-santa-s-supercomputer-quest" rel="noopener" target="_blank">Sportskeeda</a> and <a href="https://progameguides.com/roblox/how-to-get-krampus-kutter-rod-in-fischmas-3/" rel="noopener" target="_blank">Pro Game Guides</a>.</p>

<h3 id="candy-cane-clobber">Candy Cane-Clobber</h3>
<ol>
<li>Unlock Gingerbread Town through Santa's questline (the "A Small Problem" and "Some Assembly Required" steps).</li>
<li>Fish up all six Gumdrops. Cinnamon comes from Gingerbread Town, Frosty from the North Pole, Spruce from Tinsel Timberlands, Glacier from Northstar Castle and Minty from Winter Village, each at about 1 in 400. The Marshmallow Gumdrop can turn up anywhere, at about 1 in 1,000.</li>
<li>Return to Gingerbread Town and go to the lake at the back of town. Place the Gumdrops to form a bridge.</li>
<li>Cross the bridge and buy the Candy Cane-Clobber for 20,000 Peppermints.</li>
</ol>
<p>A Festive Axe builds up while the fish stays on your bar and slams it for extra progress. After three slams the axe breaks, and collecting the pieces boosts it again. Candied (7.8x) has a 25% chance, rising to 50% on a perfect cast. Sources: <a href="{W}Candy_Cane-Clobber" rel="noopener" target="_blank">Official Fisch Wiki</a>, <a href="https://beebom.com/fisch-candy-cane-clobber-rod/" rel="noopener" target="_blank">Beebom</a> and <a href="https://progameguides.com/roblox/how-to-get-all-6-gumdrops-in-fischmas-3-candy-cane-clobber-rod/" rel="noopener" target="_blank">Pro Game Guides</a>.</p>

<h3 id="frozen-furnace-rods">Frozen Furnace rods (December 19, 2026)</h3>
<p>All three Frozen Furnace rods sit behind Dr. Isbert's first questline, which opens the Packed Ice entrance and unlocks the Drill and Inferno Gloves. The <a href="{HUB}#frozen-furnace">Fisch wiki hub</a> sums up the update.</p>

<h3 id="fallen-divinity">Fallen Divinity</h3>
<ol>
<li>Climb to the top of Snowcap Island and talk to Sno.</li>
<li>First trial, Halo of Divinity: land 25 Blessed or Nice fish on your own line, land 25 perfect catches of Sunken or Naughty fish, and reel in the Halo of Divinity somewhere in Above the Clouds.</li>
<li>Second trial, the Unholy Trial: hook a Phantom Manatee on your own line, hook a Frostbite Monstrous Cusk, and present either an Albino Olympian Devil or a Darkened Krampus Kraken to Sno.</li>
<li>Third trial, the Divine Trial: reel in 10 Shiny fish yourself, make a perfect catch of a Heavenly fish while it is daytime, and deliver a Blessed Blobfish that is also Shiny or Sparkling.</li>
<li>Talk to Sno again to receive the rod.</li>
</ol>
<p>The rod has two modes. Angel's Blessing gives 2 extra fish on every other catch and can roll Blessed, Heavenly or Angelic. Devil's Temptation makes fish 50% bigger and can roll Demonic, Tormented or Sunken. If another player nearby uses the opposite mode, Perfectly Balanced turns on and boosts the rod. Sources: <a href="https://beebom.com/how-to-get-fallen-divinity-rod-in-fisch/" rel="noopener" target="_blank">Beebom</a>, <a href="https://www.sportskeeda.com/roblox-news/fisch-fallen-divinity-rod-guide" rel="noopener" target="_blank">Sportskeeda</a>, <a href="{W}Sno" rel="noopener" target="_blank">Official Fisch Wiki: Sno</a> and Of Zen and Computing.</p>

<h3 id="gemstone-rod">Gemstone Rod</h3>
<ol>
<li>Enter the Frozen Furnace and find the Frost-Born Smith by the forge and rod crafting table.</li>
<li>Reflame Smith's Fire: own any 2 of the Arctic, Avalanche, Summit, Crystalized, Ice Warpers, Cryolash or Challenger's rods, then bring back six specific mutated fish from the Northern Expedition.</li>
<li>Restoring The Furnace: bring Dry Ice, a Frozen Radiant Crystal, Glacial Logs, Chilled Iron Chunks, a Snowy Glacial Fragment and a Cryogenic Crystal from Corbin in Boreal Pines.</li>
<li>Lacking Ice-Smithing Resources: hand over the listed gems, such as Ruby, Lapis Lazuli, Amethyst, Opal, an Ashen Gem, a Radiant Crystal and Glass Diamonds. This unlocks the recipe.</li>
<li>Craft the rod at the Frozen Furnace crafting table or the Ancient Archives for 1,500,000 C$.</li>
<li>The Beauty of Geology: use the rod in the Frozen Furnace until its passive brings up a Tier 2 or rarer gemstone with Bedazzled (Lapis Lazuli does not count), then give it to the smith to lift the restriction.</li>
</ol>
<p>Sources: <a href="{W}Gemstone_Rod" rel="noopener" target="_blank">Official Fisch Wiki</a>, <a href="https://beebom.com/how-to-get-gemstone-rod-in-fisch/" rel="noopener" target="_blank">Beebom</a> and <a href="https://www.ofzenandcomputing.com/how-to-get-gemstone-rod-in-fisch/" rel="noopener" target="_blank">Of Zen and Computing</a>.</p>

<h3 id="rod-of-the-nevermoor">Rod of The Nevermoor</h3>
<ol>
<li>Finish Dr. Isbert's research so you have the Multi-Explorer Suit, then go to Yorick in Nevermoor.</li>
<li>Nevermoor: Dead of Night: witness a Moonlit Mirage, a Blue Moon and Absolute Darkness in The Depths, and bring back a Lunar Moonfish, a Chilled Moon Idol and a Blue Moon or Moon-Kissed Ancient Depth Serpent.</li>
<li>Art Imitates Art: solve four literary riddles, which point to an Electric King Jellyfish, a Friend Fish, a Harmonized Angelfish and a Mourned Skull.</li>
<li>The Light That Seeps Through: catch a Nevermoor Chunk with each of 10 different mutations in the Frozen Furnace.</li>
<li>Orchestra of Hierarchy: solve nine more riddles, each tied to a mutated catch in a different area.</li>
<li>Layers Beneath: fish up 3 Eternal Flames in the Scoria Reach volcano, place them on the pedestals in the Glacial Grotto, beat the Permafrost Hydra and catch it. Yorick then unlocks the recipe.</li>
<li>Craft the rod for 3,000,000 C$. It starts restricted.</li>
<li>Shoulder the Burden: bring Yorick 5 Nevermoor Chunks, then carry his burden, slowed, to the Heart of Ice near Heaven's Rod in the Northern Expedition. Winter Boots help with the slow movement.</li>
</ol>
<p>The unrestricted rod rolls four icy mutations: Black Ice (50%, 6x), Glacial (25%, 8x), Blue Ice (15%, 8x) and Dry Ice (10%, 10x). The Official Fisch Wiki calls this rod Nevermoor; guide sites use Rod of The Nevermoor. Sources: <a href="https://beebom.com/how-to-get-rod-of-the-nevermoor-in-fisch/" rel="noopener" target="_blank">Beebom</a>, <a href="https://techwiser.com/fisch-rod-of-nevermoor-riddle-answers/" rel="noopener" target="_blank">TechWiser</a>, <a href="https://www.mrguider.org/articles/fisch-yorick-questline-walkthrough-for-rod-of-nevermoor/" rel="noopener" target="_blank">MrGuider</a> and <a href="{W}Yorick" rel="noopener" target="_blank">Official Fisch Wiki: Yorick</a>.</p>
"""


def rods_body(rods):
    d = D(); c = counts()
    rows = []
    for x in sorted(rods, key=FW._sort_key):
        s = x["stats"]; col = x.get("color") or "#9aaabe"
        def nv(k):
            v = FW._num(s.get(k)); return "" if v is None else ("1e30" if v == float("inf") else f"{v:g}")
        rows.append(f'<tr data-grp="{GSHORT[x["group"]]}" data-loc="{esc(x.get("location") or "")}" data-name="{esc(x["name"].lower())}" data-price="{x.get("price") or 0}" data-luck="{nv("luck")}" data-lure="{nv("lure")}" data-control="{nv("control")}" data-resil="{nv("resilience")}" data-kg="{nv("max_weight")}">'
                    f'<th scope="row"><span class="sfa-nm"><span class="sfa-th sfa-th-real rodth" style="--rar:{esc(col)}"><img src="{esc(x["img"])}" alt="{esc(x["name"])} rod icon" width="48" height="48" loading="lazy" decoding="async"></span><a href="{esc(x["slug"])}.html">{esc(x["name"])}</a></span></th>'
                    f'<td><span class="sfa-rar" style="--rar:{GCOL[x["group"]]}"><i></i>{GSHORT[x["group"]]}</span></td>'
                    f'<td data-sort="{x.get("price") or 0}">{esc(FW.cost_text(x))}{_qlink(x)}</td><td>{esc(FW.how_short(x))}{_clink(x)}</td><td>{esc(x.get("location") or "—")}</td>'
                    f'<td data-sort="{nv("lure")}">{esc(FW.fmt_pct(s.get("lure")))}</td><td data-sort="{nv("luck")}">{esc(FW.fmt_pct(s.get("luck")))}</td>'
                    f'<td data-sort="{nv("control")}">{esc(FW.fmt_ctrl(s.get("control")))}</td><td data-sort="{nv("resilience")}">{esc(FW.fmt_pct(s.get("resilience")))}</td>'
                    f'<td data-sort="{nv("max_weight")}">{esc(FW.fmt_kg(s.get("max_weight")))}</td><td>{esc(FW._short_passive(x))}</td></tr>')
    rows.append(_event_rows())
    heads = ["Rod", "Type", "Cost", "How to get", "Location", "Lure", "Luck", "Control", "Resil.", "Max kg", "Passive (confirmed)"]
    th = "".join(f'<th scope="col"><button type="button">{h}</button></th>' for h in heads)
    locs = sorted({x.get("location") for x in rods if x.get("location")})
    bar = filter_bar("rods-table", [(GSHORT[g], GCOL[g]) for g in ("shop", "crafted", "bestiary", "quest", "other")] + [("Event", EVENT_COL)], [("loc", "All locations", locs)], "Search a rod, e.g. Midas", "rods",
                     sorts=[("price", "Price, highest first"), ("luck", "Luck, highest first"), ("lure", "Lure speed, highest first"), ("control", "Control, highest first"), ("resil", "Resilience, highest first"), ("kg", "Max weight, highest first"), ("name", "Name A to Z")], chip_key="grp")
    by = {x["name"]: x for x in rods}
    stages = [("Early game", FW.PATH[0:4], "Leave Moosewood and start earning: the free Magma Rod, the Midas Rod's sell-value boost and the Wisdom Rod for XP."),
              ("Mid game", FW.PATH[4:6], "Open the deeper seas with a rod that can reach them and keeps big fish on the line."),
              ("Late game", FW.PATH[6:11], "Weight, XP and a few special rods carry you toward the oath rods."),
              ("Endgame", FW.PATH[11:], "Level gates, finished Bestiaries and the two rods the progression guides end on.")]
    st_rows = []
    for lab, names, why in stages:
        chain = " → ".join(f'<a href="{esc(by[nm]["slug"])}.html">{esc(nm)}</a>' for nm in names if nm in by)
        st_rows.append(f'<tr><th scope="row">{lab}</th><td>{chain}</td><td>{esc(why)}</td></tr>')
    st_t = f'<div class="table-wrap"><table class="sfa-table"><caption>Fisch rods by stage (full reasoning on the best rods page)</caption><thead><tr><th scope="col">Stage</th><th scope="col">Rods in order</th><th scope="col">What you are doing</th></tr></thead><tbody>{"".join(st_rows)}</tbody></table></div>'
    # special unlocks
    q = sorted([x for x in rods if x["group"] == "quest"], key=lambda x: (x.get("location") or "", x["name"]))
    qrows = "".join(f'<tr><th scope="row"><a href="{esc(x["slug"])}.html">{esc(x["name"])}</a></th><td>{esc((x.get("hint") or FW.how_short(x)).rstrip("."))}</td><td>{esc(x.get("location") or "—")}</td><td>{esc(FW.cost_text(x))}{_qlink(x)}</td></tr>' for x in q)
    b = sorted([x for x in rods if x["group"] == "bestiary"], key=lambda x: (x.get("price") or 0))
    brows = "".join(f'<tr><th scope="row"><a href="{esc(x["slug"])}.html">{esc(x["name"])}</a></th><td>{esc((x.get("hint") or reword_bestiary(x.get("source")) or "").rstrip("."))}</td><td>{esc(x.get("location") or "—")}</td><td>{esc(FW.cost_text(x))}</td></tr>' for x in b)
    cr = sorted([x for x in rods if x["group"] == "crafted"], key=lambda x: (x.get("level") or 0, x["name"]))
    crows = "".join(f'<tr><th scope="row"><a href="{esc(x["slug"])}.html">{esc(x["name"])}</a>{_clink(x)}</th><td>{esc(", ".join((x.get("recipe") or {}).get("items") or []) or "—")}</td><td>{esc(x.get("location") or "—")}</td><td>{esc(("Level " + str(x["level"])) if x.get("level") else "—")}</td></tr>' for x in cr)
    def tbl(cap, h, body):
        return f'<div class="table-wrap"><table class="wiki-sort sfa-table"><caption>{cap}</caption><thead><tr>{"".join(f"<th scope=col><button type=button>{x}</button></th>" for x in h)}</tr></thead><tbody>{body}</tbody></table></div>'
    tiles = []
    for nm in FW.PATH:
        x = by.get(nm)
        if x:
            tiles.append(f'<a class="wiki-icon" href="{esc(x["slug"])}.html"><span class="wiki-icon-art rod-tile rarity-rod" style="{FW._rod_style(x)}"><img src="{esc(x["img"])}" width="239" height="450" alt="{esc(nm)} rod icon" loading="lazy"></span><span class="wiki-icon-name">{esc(nm)}</span><span class="wiki-icon-sub">{esc(FW.cost_text(x))}</span></a>')
    gal = '<div class="wiki-icons wiki-icons-lg">' + "".join(tiles) + "</div>"
    full = [x for x in rods if FW.is_full(x)]
    popular = " · ".join(f'<a href="{esc(x["slug"])}.html">{esc(x["name"])}</a>' for x in sorted(full, key=FW._sort_key))
    lead = (f"Every rod in Roblox Fisch in one searchable table: {len(rods)} year-round rods plus the {len(EVENT_RODS) - len(FF_RODS)} limited Fischmas 3 rods and the {len(FF_RODS)} rods from the December 19 Frozen Furnace update, with cost, location, Lure Speed, Luck, Control, Resilience, max weight and confirmed passive. "
            "Filter by how you get a rod, search by name, sort by any stat, and jump to the guide for each rod. Every stat was checked on "
            f"{FW.CHECKED_HUMAN} against the Official Fisch Wiki and at least one other source.")
    inner = f"""<p class="lead">{lead}</p>
<div class="callout"><strong>New here?</strong> Use the <a href="{BEST}">best Fisch rods progression list</a> to decide what to buy next. This page is the database: use it to compare any two rods or find how to unlock one.</div>
<h2 id="stage-h">Best Rods by Stage at a Glance</h2>
<p>The short version of the progression path. Each rod links to its own guide, and the best rods page explains why the order works.</p>
{st_t}
<h2 id="table-h">All Fisch Rods: Stats, Cost and Passives</h2>
<p>The chips show how a rod is obtained: Shop rods are bought outright, Crafted rods are made from materials, Bestiary rods unlock after finishing part of a Bestiary, Quest rods come from NPCs and Other covers levels, codes and one-off sources; the codes that work right now are on the <a href="fisch-codes.html">Fisch codes page</a>. The Event chip shows the {len(EVENT_RODS) - len(FF_RODS)} limited Fischmas 3 rods and the {len(FF_RODS)} rods added by the Frozen Furnace update on December 19, 2026. The Fischmas 3 rods are only around while the event runs, until January 9, 2027. The first four event rods link to their section of the <a href="{EVENT_GUIDE}">new Fisch rods guide</a>; the rods added on December 20 jump to the <a href="#new-rods">how to get section</a> below.</p>
<p>Tap any column heading, or use the sort menu, to rank rods by stat.</p>
{bar}
<div class="table-wrap"><table class="wiki-sort sfa-table" id="rods-table"><caption>Fisch rods with stats and how to get each (year-round rods checked {FW.CHECKED_HUMAN}; Fischmas 3 rods added December 12, 2026; Wishkeeper and Snowman Rod stats added December 19, 2026; eight more December rods added December 20, 2026)</caption><thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<p><strong>Popular rod guides:</strong> {popular}</p>
{new_rods_html()}
<h2 id="special-h">How to Unlock Special, Quest and Bestiary Rods</h2>
<p>Some of the best rods are not in a shop. They come from a quest, a finished Bestiary or a crafting station. Below, every such rod has the step that unlocks it and where to go.</p>
<h3 id="quest-h">Quest and NPC rods ({len(q)})</h3>
<p>Every quest rod now has a full walkthrough: tap <strong>Quest guide →</strong> in the Cost column for the NPC, each stage in order, the catches you need and the reward. Quick links:</p>
{FW.quest_links_html(rods, " fq-inline")}
{tbl("Quest and NPC rods and who gives them", ["Rod", "How to unlock", "Where", "Cost or level"], qrows)}
<h3 id="bestiary-h">Bestiary rods ({len(b)})</h3>
{tbl("Bestiary rods and their requirements", ["Rod", "Requirement", "Where to buy", "Cost or level"], brows)}
<h3 id="crafted-h">Crafted rods ({len(cr)})</h3>
<p>Every crafted rod now has a full recipe guide: tap <strong>Crafting guide →</strong> for the materials, where to get each one, the level, the C$ cost and the steps at the anvil. All recipes in one table are on the <a href="{CRAFT}">Fisch rod crafting recipes</a> page. Quick links:</p>
{FW.craft_links_html(rods, " fq-inline")}
{tbl("Crafted rods and their materials", ["Rod", "Materials", "Where", "Level"], crows)}
<h2 id="gallery-h">Rods on the Progression Path</h2>
<p>These {len(tiles)} rods form the standard path from the starter Flimsy Rod to the Stellarwave Melody. Pictures are the rod icons from the wiki.</p>
{gal}
<p class="small wiki-credit" id="icon-credit">{FW.ICON_CREDIT}. Photo coverage: {len(rods)} of {len(rods)} rods have an icon. Fridge is not affiliated with Fisching or the wiki.</p>
<h2 id="choose">How Do You Choose a Rod in Fisch?</h2>
<p>Lure Speed decides how fast fish bite, Luck shifts catches toward rarer fish, Control widens the reeling bar, Resilience calms the fish while you reel, and max weight caps how heavy a fish you can land. Early on, a rod's passive matters more than raw stats: the Midas Rod's guaranteed mutation raises every sale. Later, pair a rod with the right <a href="{BAIT}">bait</a>, an <a href="{ENCH}">enchantment</a> and a <a href="{MUTS}">mutation</a> plan, and fish where your rod's stats shine, which the <a href="{FISH}">fish list</a> and <a href="{LOCS}">locations</a> pages show.</p>
{left_out(["Past event rods and unobtainable rods. The current Fischmas 3 rods are listed above, but older limited rods from earlier events are not.", "Eight more December rods were added on December 20, 2026: five Fischmas 3 rods that version 2.14 of the game lists but this page did not show yet (Cookie Caster, Northstar Line, Milk Rod, Krampus-Kutter and Candy Cane-Clobber) and the three Frozen Furnace rods (Fallen Divinity, Gemstone Rod and Rod of The Nevermoor). Each stat and unlock step on them is backed by at least two sources.", "The Milk Rod's max weight is disputed: the Official Fisch Wiki, Sportskeeda and MrGuider say no limit, while Pro Game Guides and TechWiser say 8,000 kg, so the table marks it disputed.", "Pro Game Guides lists the Candy Cane-Clobber at 18,000 Peppermints; the Official Fisch Wiki and Beebom both say 20,000, so we show 20,000.", "Level gates that only the Official Fisch Wiki lists (Level 650 for the Krampus-Kutter, Level 500 for the Northstar Line) are left out until a second source confirms them.", "Santa's Wishkeeper and Snowman Rod stats were added on December 19, 2026, once the Official Fisch Wiki and a second, independent rod guide (Beebom for the Wishkeeper, BloxB for the Snowman Rod) agreed on them. The Snowman Rod's 2,500 Peppermint price is confirmed by the wiki, Beebom and BloxB.", "Any stat or passive where fewer than two sources agree. These show a dash or are left off the rod page.", "Pocket Tactics numbers that disagree with every other source, which often come from before a rebalance."])}
<h2 id="src-h">Sources</h2>
<ul class="small">
<li><a href="https://fischipedia.org/wiki/Fishing_Rods" rel="noopener" target="_blank">Official Fisch Wiki: Fishing Rods</a> and each rod's page (read {FW.CHECKED_HUMAN})</li>
<li><a href="{FW.SRC['Bloxodes'][1]}" rel="noopener" target="_blank">{esc(FW.SRC['Bloxodes'][0])}</a></li>
<li><a href="{FW.SRC['Pocket Tactics'][1]}" rel="noopener" target="_blank">{esc(FW.SRC['Pocket Tactics'][0])}</a></li>
<li><a href="{FW.SRC['game.guide'][1]}" rel="noopener" target="_blank">{esc(FW.SRC['game.guide'][0])}</a></li>
<li><a href="{FW.SRC['BloxGuidesGG'][1]}" rel="noopener" target="_blank">{esc(FW.SRC['BloxGuidesGG'][0])}</a></li>
</ul>
<p class="small">Several trackers appear to draw on the Official Fisch Wiki, so agreement mainly protects against typos and stale numbers.</p>
{related([BEST, BAIT, FISH, ENCH, MUTS, LOCS, CODES, HUB])}
<section class="faq" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">Fisch Rods FAQ</h2>{faq_html(rods_faq(rods))}</section>"""
    mod = dict(rods=len(rods))
    stats = [(len(rods), "rods"), (len(q), "quest rods"), (len(b), "Bestiary rods"), (len(cr), "crafted rods"), (sum(1 for x in rods if x["group"] == "shop"), "shop rods")]
    hero_h = hero("Fisch <b>Rods List</b>", f"All {len(rods)} year-round rods plus {len(EVENT_RODS) - len(FF_RODS)} limited Fischmas 3 rods and {len(FF_RODS)} Frozen Furnace rods, with two-source stats, filters, sorting, a stage-by-stage summary and how to unlock the quest, Bestiary and crafted ones.", [(BEST, "Best rods"), (BAIT, "Bait"), (FISH, "Fish"), (ENCH, "Enchantments")])
    hero_h = hero_dated(hero_h)
    return f'{hero_h}\n<div class="wrap hub-page sfa-page">\n{subnav(RODS)}\n{HK.stats(stats)}\n<article>\n{inner}\n</article>\n</div>'



# ---------------- crafting overview ----------------
def craft_faq():
    import fisch_craft as FC
    n = len(FC.C)
    free = [k for k, v in FC.C.items() if not v["cost"]]
    return [
        ("How many rods can you craft in Fisch?", f"We list {n} crafted rods with a recipe that two sources agree on. {len(free)} of them cost no C$ and only need materials."),
        ("Where do you craft rods in Fisch?", "At the Crafting Anvil at the end of the Ancient Archives, the cave behind the waterfall on the west side of Ancient Isle (GPS 5870, 160, 415)."),
        ("How do you open the Ancient Archives door?", "Place the Ancient, Solar, Earth and Deep Sea fragments on their matching pillars and turn each one to face front during an Eclipse. Current guides say a single player can do it, and the door then stays open."),
        ("What do you need to craft a rod in Fisch?", "The level shown in the recipe, the listed materials and, for some rods, a C$ fee. Items that must carry a mutation have to be that mutated version."),
        ("Which crafted rod is the cheapest to make?", "The Precision Rod: Level 25, no C$ cost, one Amethyst, two Driftwood and one Magic Thread."),
        ("Which crafted rod costs the most?", "That would be the Requiem. Its 15,000,000 C$ fee comes with a Level 1000 requirement and a pile of rare parts: five Requis Essence, one Requiem Core, an Awakened Omnithal and a Fossilized Plesiosaur."),
    ]


def crafting_body(rods):
    import fisch_craft as FC
    cr = FC._sort(rods)
    by = {x["name"]: x for x in cr}
    n = len(cr)
    free = [x for x in cr if not FC.C[x["name"]]["cost"]]
    cheap = [x for x in cr if 0 < FC.C[x["name"]]["cost"] <= 200000]
    mid = [x for x in cr if 200000 < FC.C[x["name"]]["cost"] <= 1000000]
    big = [x for x in cr if FC.C[x["name"]]["cost"] > 1000000]
    lk = lambda xs: ", ".join(f'<a href="{esc(x["slug"])}.html#craft">{esc(FC.anchor(x["name"]))}</a> (Level {esc(FC.C[x["name"]]["level"])})' for x in xs)
    idx = FC.material_index(rods)
    shared = sorted([(m, v) for m, v in idx.items() if len(v) > 1], key=lambda kv: (-len(kv[1]), kv[0]))
    srows = "".join(
        f'<tr><th scope="row">{esc(m)}</th><td>{len(v)}</td><td>{", ".join(f"""<a href="{esc(x["slug"])}.html#craft">{esc(x["name"])}</a> ({q}×)""" for x, q in v)}</td></tr>'
        for m, v in shared)
    lead = (f"Crafting is how you get {n} of Fisch's rods: you gather a short list of materials, reach the level shown in the recipe and use one anvil in the Ancient Archives. "
            f"This page puts every recipe in a single sortable table, explains where the anvil is and how to open its door, and links to a full guide for each rod. "
            f"Recipes follow the Official Fisch Wiki and game.guide, which agree on all {n}; where older guides differ, the rod's own guide says so.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="table-h">All {n} Fisch Rod Crafting Recipes</h2>
<p>Sort by level or C$ cost, or open a guide for the full material sources. Materials are shown as quantity × item.</p>
{FC.overview_table(rods)}
<p class="small wiki-credit" id="icon-credit">{FW.ICON_CREDIT}. Photo coverage: {sum(1 for x in cr if x.get("img"))} of {n} crafted rods have an icon.</p>
<h2 id="how-h">How Does Crafting Work in Fisch?</h2>
<p>Crafting rods happens at one station, the Crafting Anvil in the Ancient Archives. You open its menu, pick a rod and the anvil checks three things: your level, the items in your inventory and your C$. If all three are met, it takes the items and the fee and hands you the rod. Nothing is refunded if you craft the wrong rod, so read the recipe before you confirm.</p>
<p>Materials come from very different places. Gems fall from meteors on Ancient Isle, wood and driftwood are fished up, thread comes from chests and rare catches, and several rods ask for parts that quest givers hand out. Some recipe lines need an item that carries a mutation, such as Atlantean Driftwood or a Mourned Moonstone. A plain copy of the item will not do, so check the name in your inventory.</p>
<h2 id="station-h">Where Is the Fisch Crafting Station?</h2>
<p>Sail to Ancient Isle and find the waterfall on the island's west side. Behind it is a cave (GPS 5870, 160, 415) with a rope that drops into a chamber of four pillars. The anvil is at the far end of the archive beyond a round stone door, past a bridge with gaps. A glider makes the crossing easy.</p>
<h3 id="fragments-h">How do you open the Ancient Archives door?</h3>
<p>Four fragments open the door. Put each one on the pillar of its colour and turn the pillars to face front during an Eclipse. Older guides say it takes four players; the Official Fisch Wiki says it has needed only one person since update 1.75.0. After the first time, the door stays open for you.</p>
<ul>
<li><strong>Deep Sea Fragment:</strong> underwater at the western waterfall of Ancient Isle. Diving gear helps.</li>
<li><strong>Solar Fragment:</strong> at the top of the island, reachable by zipline. You can pick it up only during a Solar Eclipse.</li>
<li><strong>Earth Fragment:</strong> in a hidden leafy cave southwest of the peak, next to a small shop.</li>
<li><strong>Ancient Fragment:</strong> fished up around Ancient Isle. It is the rare one, so start early.</li>
</ul>
<p>Our <a href="{LOCS}#ancient-archives">Ancient Archives location entry</a> lists the rods tied to the cave, and <a href="{LOCS}#ancient-isle">Ancient Isle</a> shows the fish around the island.</p>
<h2 id="first-h">Which Crafted Rod Should You Make First?</h2>
<p>Start with the recipes that cost no C$: {lk(free)}. They need only materials, so you can make several as you level.</p>
<p>The next tier costs up to 200,000 C$: {lk(cheap)}. Mid-price crafts run to 1,000,000 C$: {lk(mid)}. The most expensive recipes cost over a million: {lk(big)}.</p>
<h2 id="shared-h">Materials Shared by More Than One Rod</h2>
<p>Farm these in bulk, because more than one recipe wants them.</p>
<div class="table-wrap"><table class="sfa-table"><caption>Crafting materials used by two or more rods</caption><thead><tr><th scope="col">Material</th><th scope="col">Rods</th><th scope="col">Used by</th></tr></thead><tbody>{srows}</tbody></table></div>
<h2 id="mistakes-h">Common Crafting Mistakes</h2>
<ul>
<li>Arriving at the anvil one item short. Count every line, including the C$ fee.</li>
<li>Handing in a plain item where the recipe asks for a mutated one.</li>
<li>Believing an old price or level. Several rods were rebalanced, and each guide lists where sources disagree.</li>
<li>Selling gems or thread you picked up by chance. Most recipes reuse them.</li>
</ul>
{left_out(["Drop rates quoted by only one guide.", "Sources for crafting items that no two guides agree on, such as Spiritbinder's Spirit items and Requis Essence.", "Limited-time or event-only crafts that are not in the standard recipe table."])}
<h2 id="src-h">Sources</h2>
<ul class="small">
<li><a href="https://fischipedia.org/wiki/Crafting" rel="noopener" target="_blank">Official Fisch Wiki: Crafting</a> (read {CH})</li>
<li><a href="https://www.game.guide/fisch-crafting" rel="noopener" target="_blank">Game.guide: Fisch crafting recipes</a></li>
<li><a href="https://fisch.wiki/wiki/ancient-archives/" rel="noopener" target="_blank">Fisch Wiki (fisch.wiki): Ancient Archives</a></li>
<li><a href="https://www.videogameschronicle.com/guide/fisch-ancient-archives-fragments/" rel="noopener" target="_blank">Video Games Chronicle: Ancient Archives fragments</a></li>
<li><a href="https://beebom.com/fisch-ancient-archives-fragments-guide/" rel="noopener" target="_blank">Beebom: Ancient Archives door</a></li>
</ul>
{related([RODS, BEST, LOCS, FISH, NPCS, HUB])}
<section class="faq" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">Fisch Rod Crafting FAQ</h2>{faq_html(craft_faq())}</section>"""
    return wrap(CRAFT, hero("Fisch <b>Rod Crafting</b>", f"All {n} crafted rods with level, C$ cost and materials, plus how to reach the anvil.", [(RODS, "Rods"), (BEST, "Best rods"), (LOCS, "Locations"), (FISH, "Fish")]), inner)


# ---------------- writer ----------------
def _words(body_html):
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", body_html, flags=re.S)
    t = re.sub(r"<tr[\s\S]*?</tr>", " ", t)  # table rows do not count toward original prose
    t = re.sub(r"<[^>]+>", " ", t)
    return len(html.unescape(t).split())


def write_pages(page, write, BASE, ORG, PERSON):
    d = D(); c = counts(); rods = d["rods"]
    import fisch_craft as FC_
    write("assets/fisch/wikifilter.js", JS)
    js_tag = f'<script src="{_ver("assets/fisch/wikifilter.js")}" defer></script>'
    crumbs = [("Home", "index.html"), ("Games", "games.html"), ("Fisch", HUB)]
    og = "assets/fisch/hub-hero.webp"
    specs = [
        (FISH, "Fisch Fish List (2026): All Fish by Location", f"Every Fisch fish two sources agree on: {n(c['fish'])} catches by location, rarity, bait, weather, time and season, with filters and search. Find your next catch.", "Fish", fish_body(), [f["n"] for f in d["fish"]], fish_faq(), True),
        (LOCS, "Fisch Locations (2026): Islands, Seas & Fish", f"Fisch locations guide: {c['loc']} islands, caves and deep-sea zones with their fish counts, regular NPCs, rods and seas, checked against two sources. Plan your trip.", "Locations", locations_body(), [x["n"] for x in loc_info()], loc_faq(), False),
        (MUTS, f"Fisch Mutations (2026): All {c['mut']} Multipliers", f"Every Fisch mutation with a two-source multiplier: {c['mut']} listed by value, type and source, plus how appraisal works and how to raise sell value. Check your catch.", "Mutations", mutations_body(), [m["n"] for m in d["mut"]], mut_faq(), True),
        (ENCH, "Fisch Enchantments (2026): Effects by Relic Set", f"All {c['ench']} Fisch enchantments with their effects by relic set, plus how the Keepers Altar works, what to enchant first and what to skip. Pick your next relic.", "Enchantments", enchant_body(), [e["n"] for e in d["ench"]], ench_faq(), True),
        (TOTS, "Fisch Totems (2026): Effects, Prices & Where to Buy", f"All {c['tot']} obtainable Fisch totems with what each does, which kind it is and the price both sources agree on, plus when a totem is worth using. See the list.", "Totems", totems_body(), [t["n"] for t in d["tot"]], tot_faq(), True),
        (NPCS, "Fisch NPCs (2026): Locations & Quest Givers", f"Directory of {c['npc']} Fisch NPCs by location, with {c['quest']} quest givers, where the wiki and a second source agree. Search or filter to find who to visit.", "NPCs", npcs_body(), [x["n"] for x in d["npc"]], npc_faq(), True),
        (CRAFT, "Fisch Rod Crafting Recipes (2026): All Materials", f"Every crafted Fisch rod in one table: {len(FC_.C)} recipes with level, C$ cost and materials, plus where the Ancient Archives anvil is and how to open it. See all.", "Crafting", crafting_body(rods), [k for k in FC_.names()], craft_faq(), True),
        (EVTS, "Fisch Events (2026): Timeline, Dates & Totems", f"Dated timeline of {c['ev']} Fisch events with start and end days two sources agree on, plus the totems that start weather and hunts. See what you missed.", "Events", events_body(), [e["wn"] for e in d["ev"]], ev_faq(), False),
    ]
    paths = []; report = {}
    for path, t, desc, crumb, body, items, faq, filt in specs:
        _check(t, desc, path)
        wc = _words(body)
        ld = [article_ld(BASE, path, t, desc, og, PERSON, ORG), listld(t.split(":")[0], items), faq_ld(faq)]
        if path == CRAFT:
            rod_imgs = [{"@type": "ImageObject", "url": BASE + x["img"], "caption": f"{x['name']} rod in Fisch",
                         "creditText": "Official Fisch Wiki, CC BY-NC-SA 4.0",
                         "license": "https://creativecommons.org/licenses/by-nc-sa/4.0/"}
                        for x in FC_._sort(rods) if x.get("img")]
            if rod_imgs:
                ld[0]["image"] = [BASE + og] + rod_imgs
            ld.append({"@context": "https://schema.org", "@type": "HowTo", "name": "How to craft a rod in Fisch", "description": "Reach the Ancient Archives anvil, open its door and craft a rod from its recipe in Roblox Fisch.",
                       "image": BASE + og, "tool": [{"@type": "HowToTool", "name": "Crafting Anvil (Ancient Archives)"}], "step": [
                           {"@type": "HowToStep", "position": 1, "name": "Collect the four fragments", "text": "Find the Deep Sea, Solar, Earth and Ancient fragments around Ancient Isle.", "url": BASE + path + "#fragments-h"},
                           {"@type": "HowToStep", "position": 2, "name": "Open the Ancient Archives door", "text": "Place each fragment on its pillar and turn it to face front during an Eclipse.", "url": BASE + path + "#fragments-h"},
                           {"@type": "HowToStep", "position": 3, "name": "Gather the materials", "text": "Collect every item in the rod's recipe and the C$ cost.", "url": BASE + path + "#table-h"},
                           {"@type": "HowToStep", "position": 4, "name": "Craft the rod", "text": "Cross the bridge to the Crafting Anvil, select the rod and confirm the craft.", "url": BASE + path + "#station-h"}], "inLanguage": "en"})
        h = page(path, t, desc, crumbs + [(crumb, path)], body, active=HUB, og_type="article", image=BASE + _ver(og), image_alt="Official Fisch artwork from Roblox", ld=ld,
                 robots=None if wc >= 250 else "noindex,follow")
        h = h.replace("<body>", '<body class="home hubp sfa">', 1)
        if filt:
            h = h.replace("</body>", js_tag + "</body>", 1)
        write(path, h)
        if wc >= 250:
            paths.append(path)
        report[path] = wc
        print("fisch2", path, "T", len(t), "D", len(desc), "prose words", wc)
    # upgraded rods page
    t = "Fisch Rods List (2026): Stats, Passives and How to Get"
    desc = f"Fisch rods list: {len(rods)} year-round rods, {len(EVENT_RODS) - len(FF_RODS)} Fischmas 3 rods and {len(FF_RODS)} Frozen Furnace rods, with stats and how to get each new rod. Compare them now."
    _check(t, desc, RODS)
    body = rods_body(rods)
    wc = _words(body)
    ogr = "assets/fisch/rods-og.webp"
    items = [x["name"] for x in sorted(rods, key=FW._sort_key)]
    ldr = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": t, "description": desc, "url": BASE + RODS, "datePublished": "2026-12-03", "dateModified": RODS_MOD_TZ,
            "author": PERSON, "publisher": ORG, "about": {"@type": "VideoGame", "name": "Fisch", "gamePlatform": "Roblox"}, "primaryImageOfPage": BASE + _ver(ogr)},
           {"@context": "https://schema.org", "@type": "ItemList", "name": "Fisch fishing rods", "numberOfItems": len(rods),
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": x["name"], "url": BASE + x["slug"] + ".html"} for i, x in enumerate(sorted(rods, key=FW._sort_key))]
                               + [{"@type": "ListItem", "position": len(rods) + j + 1, "name": e["name"], "url": BASE + EVENT_GUIDE + "#" + e["anchor"]} for j, e in enumerate(EVENT_RODS)]},
           faq_ld(rods_faq(rods))]
    ldr[1]["numberOfItems"] = len(rods) + len(EVENT_RODS)
    FW.LASTMOD[RODS] = RODS_MOD
    h = page(RODS, t, desc, crumbs + [("Rods", RODS)], body, active=HUB, og_type="website", image=BASE + _ver(ogr), image_alt="Fisch rods list: rod icons from the Official Fisch Wiki", ld=ldr)
    h = h.replace("<body>", '<body class="home hubp sfa">', 1).replace("</body>", js_tag + "</body>", 1)
    write(RODS, h)
    report[RODS] = wc
    print("fisch2", RODS, "T", len(t), "D", len(desc), "prose words", wc)
    return paths, CHECKED, report
