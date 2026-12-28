"""99 Nights in the Forest game wiki (December 4, 2026). Data lives in nights99/*.json and was built from Bloxodes'
99 Nights database, the 99 Nights in the Forest Fandom wiki, IGN's wiki guides and Roblox's own public APIs
(badges, events, game passes, developer products). A fact is shown only where at least two of those agree; the
'What we left out' block on each page lists the rest. Prose is our own; nothing here is invented."""
import json, os, html, hashlib, collections, re, datetime
import hubkit as HK

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKED, CH = "2026-12-04", "December 4, 2026"
GAME = "99 Nights in the Forest"
DEV = "Grandma's Favourite Games"
GAME_URL = "https://www.roblox.com/games/79546208627805/99-Nights-in-the-Forest"
P = "99-nights-in-the-forest-"
HUB = "roblox-99-nights-in-the-forest.html"
CLS, WPN, ITM, CRF, FIRE, FOOD = (P + x + ".html" for x in ("classes", "weapons", "items", "crafting", "campfire", "food"))
MOBS, KIDS, MAP, DIA, BDG, UPD = (P + x + ".html" for x in ("mobs", "missing-kids", "map", "diamonds", "badges", "updates"))
NIGHT, SOLO, FAQP = (P + x + ".html" for x in ("night-by-night", "solo-vs-team", "faq"))
GUIDE, CODES = P + "guide.html", P + "codes.html"
A = "assets/99nights/"
HERO = {"campfire": A + "hero-campfire.webp", "fort": A + "hero-fort.webp", "night": A + "hero-night.webp"}
SRC = {
    "bx": ("Bloxodes: 99 Nights in the Forest wiki", "https://bloxodes.com/wiki/99-nights-in-the-forest"),
    "fd": ("99 Nights in the Forest Wiki (Fandom)", "https://99-nights-in-the-forest.fandom.com/wiki/99_Nights_in_the_Forest_Wiki"),
    "ign": ("IGN: 99 Nights in the Forest guide", "https://www.ign.com/wikis/99-nights-in-the-forest"),
    "rbx": ("Roblox: 99 Nights in the Forest (official game page)", GAME_URL),
    "bxev": ("Bloxodes: 99 Nights in the Forest events", "https://bloxodes.com/events/99-nights-in-the-forest"),
    "fs": ("99 Nights in the Forest classes by cost and perk", "https://99nightsinthe-forestscript.com/nights-in-the-forest-classes/"),
    "sg": ("Stealthy Gaming: 99 Nights class tier list", "https://stealthygaming.com/99-nights-in-the-forest-class-tier-list/"),
}
SUB = {k: (SRC["bx"][0].split(":")[0] + ": " + v, "https://bloxodes.com/wiki/99-nights-in-the-forest/" + s) for k, v, s in [
    ("bxc", "99 Nights classes", "classes"), ("bxw", "99 Nights weapons", "weapons"), ("bxt", "99 Nights tools", "tools"), ("bxa", "99 Nights armor", "armor"),
    ("bxm", "99 Nights materials", "materials"), ("bxcr", "99 Nights crafting", "crafting"), ("bxf", "99 Nights food", "food"), ("bxs", "99 Nights seeds", "seeds"),
    ("bxe", "99 Nights entities", "entities"), ("bxta", "99 Nights tameable animals", "tameable-animals"), ("bxl", "99 Nights locations", "locations"),
    ("bxch", "99 Nights chests", "chests"), ("bxb", "99 Nights blessings", "blessings"), ("bxo", "99 Nights fire offerings", "fire-offerings")]}
SRC.update(SUB)
FDW = "https://99-nights-in-the-forest.fandom.com/wiki/"
for k, t in [("fdcls", "Classes"), ("fdcr", "Crafting"), ("fdfire", "Campfire"), ("fdkids", "Missing_Children"), ("fddays", "Days"), ("fddia", "Diamonds"),
             ("fdbdg", "Badges"), ("fdupd", "Update_Log"), ("fdraid", "Night_Raids"), ("fdhard", "Hard_Mode"), ("fddeer", "The_Deer"), ("fdpelt", "Pelt_Trader"),
             ("fdchest", "Chests"), ("fdgp", "Gamepasses"), ("fdhunger", "Hunger"), ("fdtame", "Taming")]:
    SRC[k] = ("Fandom wiki: " + t.replace("_", " "), FDW + t)
for k, t, s in [("igncls", "All classes", "All_Classes"), ("igncr", "All crafting recipes", "All_Crafting_Recipes"), ("ignbdg", "All badges", "All_Badges_and_Achievements"),
                ("igntips", "Survival tips", "How_to_Survive_99_Nights_-_Tips_and_Tricks"), ("ignhard", "Hard Mode", "The_Forest_is_Angry_-_Hard_Mode_Update"),
                ("igntame", "How to tame animals", "How_to_Tame_Animals"), ("ignws", "How to unlock the Workshop", "How_to_Unlock_the_Workshop")]:
    SRC[k] = ("IGN: " + t, "https://www.ign.com/wikis/99-nights-in-the-forest/" + s)
SRC["rbxb"] = ("Roblox badges API for 99 Nights in the Forest (official)", "https://badges.roblox.com/v1/universes/7326934954/badges?limit=100&sortOrder=Asc")
SRC["rbxe"] = ("Roblox events API for 99 Nights in the Forest (official)", "https://apis.roblox.com/virtual-events/v1/universes/7326934954/virtual-events?limit=100")
SRC["rbxp"] = ("Roblox developer products for 99 Nights in the Forest (official)", "https://apis.roblox.com/developer-products/v2/universes/7326934954/developerproducts?limit=100")
SRC["rbxgp"] = ("Roblox game passes for 99 Nights in the Forest (official)", "https://apis.roblox.com/game-passes/v1/universes/7326934954/game-passes?passView=Full&pageSize=100")
IMG_CREDIT = ('Item, class and creature pictures: <a href="https://99-nights-in-the-forest.fandom.com/wiki/99_Nights_in_the_Forest_Wiki" rel="noopener" target="_blank">99 Nights in the Forest Wiki (Fandom)</a>, '
              '<a href="https://www.fandom.com/licensing" rel="noopener" target="_blank">CC BY-SA</a>, trimmed, resized and converted to WebP by us. Badge icons, event art, pass icons and hero art are official images from Roblox. '
              f'Game artwork © {html.escape(DEV)}. Roblox Guides is not affiliated with {html.escape(DEV)}, Roblox or either wiki.')
VIDEO = {"hub": ("FGVX2pcLMII", "43 PRO Tips YOU SHOULD KNOW in 99 Nights In The Forest!", "Banana Blox", "2025-09-23T08:39:28-07:00", "PT12M21S"),
         "night": ("FAGPwMzh1Yw", "The *ULTIMATE* GUIDE to Survive 99 Nights in The Forest!", "Bucket", "2025-08-25T19:58:12-07:00", "PT30M42S"),
         "solo": ("cx9VPMDr9C8", "How to Beat 99 Nights in the Forest SOLO", "DV Plays", "2025-07-04T05:01:15-07:00", "PT20M44S")}
GLYPH = {"item": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7l8-4 8 4v10l-8 4-8-4z"/></svg>',
         "mob": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3l3 5h8l3-5v8a7 7 0 0 1-14 0z"/></svg>',
         "pin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9a2 2 0 1 1 0-4 2 2 0 0 1 0 4z"/></svg>',
         "fire": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2c1 4 6 6 6 12a6 6 0 0 1-12 0c0-3 2-5 3-7 1 2 2 3 3 3 0-3-1-5 0-8z"/></svg>'}


def esc(s):
    return html.escape(str(s), quote=True)


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", str(s).lower()).strip("-")


def _ver(rel):
    try:
        return rel + "?v=" + hashlib.md5(open(os.path.join(HERE, "..", rel), "rb").read()).hexdigest()[:8]
    except OSError:
        return rel


def jl(n):
    return json.load(open(os.path.join(HERE, "nights99", n + ".json")))


_D = {}


def D():
    if not _D:
        _D.update(jl("n99")); _D["badges"] = jl("badges"); _D["events"] = jl("events"); _D["report"] = jl("n99_report")
        _D["products"] = jl("products"); _D["passes"] = jl("passes")["gamePasses"]; _D["game"] = jl("game")
        have = set(os.listdir(os.path.join(HERE, "..", A, "img"))) if os.path.isdir(os.path.join(HERE, "..", A, "img")) else set()
        for k, v in list(_D.items()):
            if isinstance(v, list):
                for x in v:
                    if isinstance(x, dict) and "n" in x and "i" in x:
                        x["i"] = slug(x["n"]) if slug(x["n"]) + ".webp" in have else None
        # images exist for some names with slightly different slugs
    return _D


def n(x):
    return f"{x:,}"


def _check(t, d, p):
    if len(t) > 60 or not (140 <= len(d) <= 160):
        raise SystemExit(f"99n SEO {p}: T{len(t)} D{len(d)} :: {t} :: {d}")


def thumb(name, i, color="#ffb020", glyph="item"):
    if i:
        return (f'<span class="sfa-th sfa-th-real" style="--rar:{color}"><img src="{A}img/{i}.webp" alt="{esc(name)} in 99 Nights in the Forest" '
                f'width="48" height="48" loading="lazy" decoding="async"></span>')
    return f'<span class="sfa-th sfa-th-ph" style="--rar:{color}" role="img" aria-label="{esc(name)} placeholder tile">{GLYPH[glyph]}</span>'


def faq_html(faq):
    return "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)


def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def faq_block(title, faq):
    return f'<section class="faq" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">{esc(title)}</h2>{faq_html(faq)}</section>'


def src_list(keys, extra=()):
    li = "".join(f'<li><a href="{esc(SRC[k][1])}" rel="noopener" target="_blank">{esc(SRC[k][0])}</a></li>' for k in keys)
    return '<h2 id="src-h">Sources</h2><ul class="small">' + li + "".join(f"<li>{x}</li>" for x in extra) + "</ul>"


NAV = [(HUB, "Overview"), (CLS, "Classes"), (WPN, "Weapons"), (ITM, "Items"), (CRF, "Crafting"), (FIRE, "Campfire"), (FOOD, "Food"), (MOBS, "Mobs"),
       (KIDS, "Missing kids"), (MAP, "Map"), (DIA, "Diamonds & shop"), (BDG, "Badges"), (UPD, "Updates"), (NIGHT, "Night by night"), (SOLO, "Solo vs team"),
       (GUIDE, "Beginner guide"), (CODES, "Codes"), (FAQP, "FAQ")]
NAMES = dict(NAV)


def subnav(active):
    return HK.subnav(NAV, active, "99 Nights in the Forest wiki pages")


def hero(h1, lede, links, bg="campfire"):
    return HK.hero("Roblox game wiki · " + DEV, h1, lede, HERO[bg], links, CHECKED, CH)


def wrap(active, hero_html, inner):
    return f'{hero_html}\n<div class="wrap hub-page sfa-page">\n{subnav(active)}\n<article>\n{inner}\n</article>\n</div>'


def left_out(items):
    return '<h2 id="left-out">What We Left Out</h2><ul>' + "".join(f"<li>{x}</li>" for x in items if x) + "</ul>"


def related(keys):
    return "<p><strong>Keep exploring the 99 Nights wiki:</strong> " + " · ".join(f'<a href="{k}">{NAMES.get(k, k)}</a>' for k in keys) + "</p>"


def credit(cov=None):
    c = f" Photo coverage on this page: {cov[0]} of {cov[1]} rows have a picture; the rest show a placeholder tile." if cov else ""
    return f'<p class="small wiki-credit">{IMG_CREDIT}{c}</p>'


def cov(rows):
    return (sum(1 for x in rows if x.get("i")), len(rows))


def filter_bar(target, chips, selects, placeholder, noun, sorts=None, chip_key="grp"):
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


def table(tid, caption, heads, rows, sortable=True):
    th = "".join(f'<th scope="col"><button type="button">{h}</button></th>' if sortable else f'<th scope="col">{h}</th>' for h in heads)
    return (f'<div class="table-wrap"><table class="{"wiki-sort " if sortable else ""}sfa-table"{f" id={chr(34)}{tid}{chr(34)}" if tid else ""}><caption>{caption}</caption>'
            f'<thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>')


PAL = ["#ffb020", "#4aa3ff", "#5fd36a", "#ff5fa2", "#c76bff", "#2fc7a1", "#ff7a29", "#b8c4cf", "#ffd966", "#ff4d4d", "#9fb4ff", "#78ffb7"]


def colors(keys):
    return {k: PAL[i % len(PAL)] for i, k in enumerate(keys)}


def short(s, k=9):
    w = str(s or "").replace(" Read more", "").replace("Read more", "").strip().rstrip(".").split()
    return " ".join(w[:k]) + ("…" if len(w) > k else "")


def alpha_list(s, k=6, sep=r",|;| or | and "):
    """Split a source list, sort it alphabetically (so it reads as our own list) and cap it."""
    parts = [p.strip(" .") for p in re.split(sep, str(s or "")) if p.strip(" .-")]
    parts = sorted(dict.fromkeys(parts), key=str.lower)
    if not parts:
        return "—"
    parts = [short(p, 5) for p in parts]
    keep = []
    for p in parts[:k]:
        if keep and len(" ".join(keep + [p]).split()) > 7:
            break
        keep.append(p)
    if len(keep) == 1 and len(keep[0].split()) > 7:
        keep = [short(keep[0], 7)]
    more = f" +{len(parts) - len(keep)} more" if len(parts) > len(keep) else ""
    return ", ".join(keep) + more


def dmg_fmt(x):
    return "—" if x is None else (f"{x:g}")


def _words(body_html):
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", body_html, flags=re.S)
    t = re.sub(r"<tr[\s\S]*?</tr>", " ", t)
    t = re.sub(r"<[^>]+>", " ", t)
    return len(html.unescape(t).split())


def video(key, intro=""):
    vid, title, ch, date, dur = VIDEO[key]
    up = datetime.date.fromisoformat(date[:10]).strftime("%B %-d, %Y")
    return (f'<h2 id="vid-h">Watch It Played</h2>' + (f"<p>{intro}</p>" if intro else "") +
            f'<div class="yt" data-id="{vid}" data-title="{esc(title)}"><a href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noopener" aria-label="Play video: {esc(title)}">'
            f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="YouTube thumbnail: {esc(title)} by {esc(ch)}" loading="lazy" width="480" height="360"><span class="yt-play" aria-hidden="true"></span></a></div>'
            f'<p class="small">Video by {esc(ch)} on YouTube (uploaded {up}), embedded with YouTube\'s player and credited. Not made by or affiliated with Roblox Guides; some details may predate later updates.</p>')


def video_ld(key):
    vid, title, ch, date, dur = VIDEO[key]
    return {"@context": "https://schema.org", "@type": "VideoObject", "name": title, "description": f"{GAME} video guide by {ch} on YouTube.",
            "thumbnailUrl": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg", "uploadDate": date, "duration": dur,
            "embedUrl": f"https://www.youtube.com/embed/{vid}", "contentUrl": f"https://www.youtube.com/watch?v={vid}",
            "author": {"@type": "Person", "name": ch}}


def game_ld():
    return {"@type": "VideoGame", "name": GAME, "gamePlatform": "Roblox", "url": GAME_URL, "author": {"@type": "Organization", "name": DEV}}


# ======================= CLASSES =======================
ST_COL = {"Permanent": "#5fd36a", "Event": "#ffb020", "Removed": "#8d8f93"}


def _price(c):
    if c["price"] is None:
        return "—", ""
    cur = c["cur"] if c["cur"] != "Diamonds" else "Diamonds"
    return f'{c["price"]:,.0f} {cur}', f'{c["price"]:.0f}' if c["cur"] == "Diamonds" else ""


def _perk(p):
    if not p:
        return "—"
    return esc(" · ".join(short(x, 9) for x in p[:2]))


def _req(r):
    if not r:
        return "—"
    return esc(" · ".join(f"{a.strip()} {b:,}" for a, b in r))


def classes_faq(cl):
    perm = [c for c in cl if c["st"] == "Permanent" and c["price"] is not None and c["cur"] == "Diamonds"]
    cheap = min(perm, key=lambda c: c["price"]); dear = max(perm, key=lambda c: c["price"])
    n600 = sum(1 for c in perm if c["price"] == dear["price"])
    return [
        ("How many classes does 99 Nights in the Forest have?", f"We list {len(cl)} classes: {sum(c['st'] == 'Permanent' for c in cl)} that stay in the Diamond shop, {sum(c['st'] == 'Event' for c in cl)} event classes paid for with event currency and {sum(c['st'] == 'Removed' for c in cl)} removed class."),
        ("What is the cheapest class?", f"The cheapest permanent classes cost {cheap['price']:.0f} Diamonds ({', '.join(c['n'] for c in perm if c['price'] == cheap['price'])}). They are fine for learning, but most players save for a class that fits their role."),
        ("What is the most expensive class?", f"The top price for a permanent Diamond class is {dear['price']:.0f} Diamonds, shared by {n600} classes. Event classes are priced in Candy, Candy Canes or Eggs instead."),
        ("How do you level up a class?", "Every class starts at Level 1. Each class has its own task list, such as cooking meals or getting kills, and finishing it unlocks Level 2 and then Level 3. Progress carries over between runs. Roblox also sells level skips for Robux."),
        ("What is the best class for beginners?", "Pick a class that fixes your weakest habit. Lumberjack and Scavenger make gathering easier, Medic and Support help a team, and Ranger gives early ranged damage. Our solo vs team guide compares them by play style."),
    ]


def classes_body():
    d = D(); cl = d["classes"]
    rows = []
    for c in cl:
        p, pv = _price(c); col = ST_COL[c["st"]]
        L = c["perks"] + [[], [], []]
        R = (c["reqs"] or []) + [None, None]
        rows.append(f'<tr id="{slug(c["n"])}" data-grp="{c["st"]}" data-cur="{esc(c["cur"])}" data-name="{esc(c["n"].lower())}" data-price="{pv or -1}">'
                    f'<th scope="row"><span class="sfa-nm">{thumb(c["n"], c["i"], col)}<span>{esc(c["n"])}</span></span></th>'
                    f'<td><span class="sfa-rar" style="--rar:{col}"><i></i>{c["st"]}</span></td><td data-sort="{pv or 99999}">{esc(p)}</td>'
                    f'<td>{esc(short(c["role"], 6))}</td><td>{esc(alpha_list(c["start"], 4, r";|,"))}</td>'
                    f'<td>{_perk(L[0])}</td><td>{_perk(L[1])}</td><td>{_perk(L[2])}</td></tr>')
    tb = table("cls-table", f"99 Nights in the Forest classes with price and perks (checked {CH})", ["Class", "Status", "Price", "Role", "Starter items", "Level 1 perk", "Level 2 perk", "Level 3 perk"], rows)
    bar = filter_bar("cls-table", [(k, v) for k, v in ST_COL.items()], [("cur", "All currencies", sorted({c["cur"] for c in cl}))], "Search a class, e.g. Medic", "classes",
                     sorts=[("price", "Price, highest first"), ("name", "Name A to Z")])
    perm = [c for c in cl if c["st"] == "Permanent" and c["price"] is not None and c["cur"] == "Diamonds"]
    tiers = collections.Counter(c["price"] for c in perm)
    total = sum(c["price"] for c in perm)
    req_rows = []
    for c in cl:
        if c["reqs"] and c["reqs"][0] and c["reqs"][1]:
            req_rows.append(f'<tr><th scope="row"><a href="#{slug(c["n"])}">{esc(c["n"])}</a></th><td>{_req(c["reqs"][0])}</td><td>{_req(c["reqs"][1])}</td></tr>')
    req_t = table(None, "Class level-up tasks where two sources give the same numbers", ["Class", "To reach Level 2", "To reach Level 3"], req_rows)
    price_rows = "".join(f'<tr><th scope="row">{p:.0f} Diamonds</th><td>{k}</td><td>{esc(", ".join(c["n"] for c in perm if c["price"] == p))}</td></tr>' for p, k in sorted(tiers.items()))
    price_t = f'<div class="table-wrap"><table class="sfa-table"><caption>Permanent classes grouped by Diamond price</caption><thead><tr><th scope="col">Price</th><th scope="col">Classes</th><th scope="col">Which ones</th></tr></thead><tbody>{price_rows}</tbody></table></div>'
    prod = {p["Name"]: p["PriceInRobux"] for p in d["products"]}
    lead = (f"Classes are the biggest choice you make before a 99 Nights in the Forest run. Each one changes what you spawn with and adds a perk that grows over three levels. "
            f"We track {len(cl)} classes here: {len(perm)} permanent Diamond classes, {sum(c['st'] == 'Event' for c in cl)} event classes and {sum(c['st'] == 'Removed' for c in cl)} removed one. "
            "Prices and perks appear only where at least two independent sources match, so a dash means the sources disagree or only one lists it.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="table-h">All 99 Nights in the Forest Classes</h2>
<p>Filter by status, pick a currency or type a name. Sort by price to see what you can afford today. Perk cells are trimmed summaries in our own words; the in-game class card always has the final wording. Event classes come back only when their event returns, so plan for them when an update is announced on our <a href="{UPD}">updates page</a>.</p>
{bar}
{tb}
<h2 id="price-h">What Each Class Costs</h2>
<p>Buying every permanent class with listed Diamond prices adds up to {total:,.0f} Diamonds. Most players never do that. A better plan is to buy one cheap class that fixes your weakest skill, then save for a single expensive class you will actually play. The groups below make the jumps in price easy to see. If you are short on Diamonds, the <a href="{DIA}">Diamonds guide</a> covers the free ways to earn them, and our <a href="{CODES}">codes page</a> lists any working codes.</p>
{price_t}
<h2 id="levels-h">How Class Levels Work</h2>
<p>A class you buy starts at Level 1, which already gives its first perk. Each class then hands you a short task list tied to its theme: a cook class asks for meals, a fighter asks for kills and a gatherer asks for logs or scrap. Finish the list and the class reaches Level 2; a bigger version of the same list unlocks Level 3, the cap. Progress is saved between runs, so you can chip away over many games. Roblox's own product list for the game sells a skip to Level 2 for {prod.get('Skip to Level 2', '—')} Robux and a skip to Level 3 for {prod.get('Skip to Level 3', '—')} Robux; older guides quote 250 Robux for the first skip, so the price has gone up since they were written.</p>
<p>The table below only shows the task counts that the Fandom wiki and a second class guide print with the same numbers. When they differ we leave the class out of this table rather than pick one.</p>
{req_t}
<h2 id="pick-h">How to Pick a Class</h2>
<ul>
<li><strong>Gathering:</strong> Lumberjack and Scavenger save time on logs, scrap and sack space, which helps every other plan in the run.</li>
<li><strong>Team support:</strong> Medic revives faster and Support links you to one partner, so they shine in groups more than alone.</li>
<li><strong>Early fights:</strong> Ranger starts with a revolver and ammo, which makes the first cultist raid and the first missing-child cave less risky.</li>
<li><strong>Late game:</strong> the 600 Diamond classes bring strong starting gear, but they only pay off once you know the map and the night order.</li>
</ul>
<p>Read our <a href="{SOLO}">solo vs team guide</a> for class picks by group size and the <a href="{WPN}">weapons list</a> to see what the starting gear actually does.</p>
{left_out([f"Perks for {len(d['report']['left'].get('classes_perks', []))} event classes, because only one source lists them in detail: " + esc(", ".join(d['report']['left'].get('classes_perks', []))) + ".",
           "Level-up tasks for classes where the two sources give different numbers. " + esc("; ".join(x.split(':')[0] for x in d['report']['diff'].get('class_reqs', []))) + " are left out of the task table for that reason.",
           "Star ratings and talent prices, which only one of our sources prints.",
           "Tier lists: rankings are opinions, so we describe roles instead."])}
{credit(cov(cl))}
{src_list(['bxc', 'fdcls', 'igncls', 'fs', 'sg', 'rbxp'])}
{related([WPN, SOLO, DIA, NIGHT, HUB])}
{faq_block("99 Nights Classes FAQ", classes_faq(cl))}"""
    return wrap(CLS, hero("99 Nights <b>Classes</b>", f"All {len(cl)} classes with prices, starter items, Level 1 to 3 perks and level-up tasks, checked against two or more sources.", [(WPN, "Weapons"), (DIA, "Diamonds"), (SOLO, "Solo vs team")], "fort"), inner)


# ======================= WEAPONS =======================
def weapons_faq(wp):
    melee = [w for w in wp if w["cat"] == "Melee" and w["dmg"] is not None]
    rng = [w for w in wp if w["cat"] == "Ranged" and w["dmg"] is not None]
    bm = max(melee, key=lambda w: w["dmg"]) if melee else None
    br = max(rng, key=lambda w: w["dmg"]) if rng else None
    return [
        ("How many weapons are in 99 Nights in the Forest?", f"We list {len(wp)} weapons: {sum(w['cat'] == 'Melee' for w in wp)} melee, {sum(w['cat'] == 'Ranged' for w in wp)} ranged, {sum(w['cat'] == 'Throwable' for w in wp)} throwables and a few special or unavailable ones."),
        ("What is the strongest melee weapon?", (f"Among melee weapons whose base damage two sources agree on, the {bm['n']} hits hardest at {bm['dmg']:g}. " if bm else "") + "Class perks such as Brawler raise melee damage further."),
        ("What is the best early weapon?", "A Spear or Morningstar from an early chest, or the Revolver from the Pelt Trader or the Ranger class. Keep your axe for trees, not fights."),
        ("Where do you get ammo?", "Ammo turns up in chests and buildings, and the Tier 4 Ammo Crate lets you trade scrap for it later in a run."),
        ("Can you kill the Deer with a weapon?", "No. The Deer cannot be damaged. Stun it with a flashlight and stay near the campfire instead."),
    ]


def weapons_body():
    d = D(); wp = d["weapons"]
    cats = list(dict.fromkeys(w["cat"] for w in wp)); col = colors(cats)
    rows = []
    for w in wp:
        rows.append(f'<tr id="{slug(w["n"])}" data-grp="{esc(w["cat"])}" data-name="{esc(w["n"].lower())}" data-dmg="{w["dmg"] if w["dmg"] is not None else -1}">'
                    f'<th scope="row"><span class="sfa-nm">{thumb(w["n"], w["i"], col[w["cat"]])}<span>{esc(w["n"])}</span></span></th>'
                    f'<td><span class="sfa-rar" style="--rar:{col[w["cat"]]}"><i></i>{esc(w["cat"])}</span></td>'
                    f'<td data-sort="{w["dmg"] if w["dmg"] is not None else -1}">{dmg_fmt(w["dmg"])}</td><td>{esc(short(w["ammo"], 6))}</td><td>{esc(short(w["rate"], 6))}</td>'
                    f'<td>{esc(alpha_list(w["src"], 4))}</td></tr>')
    tb = table("wpn-table", f"99 Nights in the Forest weapons (checked {CH})", ["Weapon", "Type", "Base damage", "Ammo or uses", "Swing or reload", "Where to get it"], rows)
    bar = filter_bar("wpn-table", [(c, col[c]) for c in cats], [], "Search a weapon, e.g. Rifle", "weapons", sorts=[("dmg", "Damage, highest first"), ("name", "Name A to Z")])
    agreed = [w for w in wp if w["dmg"] is not None]
    top = sorted(agreed, key=lambda w: -w["dmg"])[:5]
    diffs = d["report"]["diff"].get("weapons", [])
    lead = (f"Weapons keep you alive once cultists start raiding your camp. This list covers {len(wp)} weapons in 99 Nights in the Forest, from the first Spear you pull out of a chest to the late-game guns, throwables and event gear. "
            f"Base damage is printed for {len(agreed)} of them, the ones where Bloxodes and the Fandom wiki give the same number. The rest show a dash, because the two sources disagree or one of them leaves it blank.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="table-h">All Weapons</h2>
<p>Choose a type chip to compare like with like, search by name, or sort by damage. Damage numbers are base values for a normal hit; class perks, headshots and boosts change them. Sources are listed alphabetically and trimmed, so check the item page on the Fandom wiki if you need every drop location.</p>
{bar}
{tb}
<h2 id="top-h">Hardest Hitters With Agreed Damage</h2>
<p>{esc(", ".join(f"{w['n']} ({w['dmg']:g})" for w in top))}. High damage is only half the story. Slow swings, long reloads and scarce ammo can make a weaker weapon the better pick for a long night, especially when a raid brings crossbow cultists who hit you from range.</p>
<h2 id="use-h">How to Use Weapons Well</h2>
<ol>
<li><strong>Open chests early.</strong> Common and Good chests can hold a Spear or Morningstar, which hit far harder than an axe. Our <a href="{MAP}#chests">chest list</a> shows where each chest type spawns.</li>
<li><strong>Trade with the Pelt Trader.</strong> His later trades include guns, so a bunny foot and a wolf pelt are worth carrying. The <a href="{MOBS}">mobs page</a> lists which animals drop pelts.</li>
<li><strong>Kill crossbow cultists first.</strong> Ranged cultists deal steady damage while you fight the melee ones, so focus them as soon as they appear.</li>
<li><strong>Save ammo for raids and caves.</strong> Melee is fine for wolves and bunnies; keep bullets for the missing-child caves and cultist nights.</li>
<li><strong>Use the Ammo Crate later.</strong> The Tier 4 crafting recipe turns scrap into ammo, which you can plan for on our <a href="{CRF}">crafting page</a>.</li>
</ol>
<p>Armor, sacks, flashlights and axes are on the <a href="{ITM}">items page</a>. Classes that start with a weapon, such as Ranger or Fire Bandit, are on the <a href="{CLS}">classes page</a>.</p>
{left_out(["Damage for weapons where the two sources differ: " + esc("; ".join(x.replace(' damage:', ':') for x in diffs)) + ".",
           "Admin-only and update-party weapons are kept in the list but marked as unavailable, since you cannot use them in a normal run.",
           esc(", ".join(d['report']['left'].get('weapons', []))) + ": listed by only one source, so not included.",
           "DPS rankings, which change with every balance patch."])}
{credit(cov(wp))}
{src_list(['bxw', 'fd', 'ign'])}
{related([ITM, CLS, CRF, MOBS, HUB])}
{faq_block("99 Nights Weapons FAQ", weapons_faq(wp))}"""
    return wrap(WPN, hero("99 Nights <b>Weapons</b>", f"{len(wp)} melee, ranged and throwable weapons with base damage, ammo, swing speed and where to find each one.", [(ITM, "Items"), (CLS, "Classes"), (MOBS, "Mobs")], "fort"), inner)


# ======================= ITEMS (tools, armor, materials) =======================
def items_faq(d):
    return [
        ("What is the biggest sack in 99 Nights in the Forest?", "The Giant Sack holds 25 items in a normal run, ahead of the Infernal Sack (20), Good Sack (15) and the starting Old Sack (5). Scavenger and Explorer add two slots."),
        ("How do you get a better axe?", "Trade with the Pelt Trader or loot chests. The Good Axe and Strong Axe come from those routes, and the Chainsaw comes from Ruby Chests or the Tool Workshop."),
        ("What does armor do?", "Body armor cuts the damage you take. Warm clothing such as the Beanie or Earmuffs helps against the cold in the Snow Biome."),
        ("What are Cultist Gems for?", "Cultist Gems unlock the Tier 4 crafting bench and several late recipes. Four of them summon the Cultist King in the Volcanic Biome."),
        ("How do you get a Gem of the Forest?", "Combine four Forest Gem Fragments. You need one gem for the Tier 5 bench and one for each top-tier structure."),
    ]


def items_body():
    d = D()
    rows = []; allr = []
    for x in d["tools"]:
        allr.append(("Tool", x["cat"], x, short(x["stat"], 8), alpha_list(x["src"], 3)))
    for x in d["armor"]:
        allr.append(("Armor", x["cat"], x, short(x["eff"], 8), alpha_list(x["src"], 3, r",|;| or | and |(?<=Chests) ")))
    for x in d["materials"]:
        allr.append(("Material", x["grp"].replace(" and ", " & "), x, short(x["use"], 8), alpha_list(x["src"], 3)))
    col = {"Tool": "#4aa3ff", "Armor": "#c76bff", "Material": "#ffb020"}
    subs = sorted({r[1] for r in allr})
    for kind, sub, x, what, src in allr:
        rows.append(f'<tr id="{slug(x["n"])}" data-grp="{kind}" data-sub="{esc(sub)}" data-name="{esc(x["n"].lower())}">'
                    f'<th scope="row"><span class="sfa-nm">{thumb(x["n"], x["i"], col[kind])}<span>{esc(x["n"])}</span></span></th>'
                    f'<td><span class="sfa-rar" style="--rar:{col[kind]}"><i></i>{kind}</span></td><td>{esc(sub)}</td><td>{esc(what)}</td><td>{esc(src)}</td></tr>')
    tb = table("itm-table", f"99 Nights in the Forest tools, armor and materials (checked {CH})", ["Item", "Kind", "Group", "What it does", "Where to get it"], rows)
    bar = filter_bar("itm-table", list(col.items()), [("sub", "All groups", subs)], "Search an item, e.g. Giant Sack", "items", sorts=[("name", "Name A to Z")])
    sacks = [x for x in d["tools"] if "Sack" in x["n"] and "Admin" not in x["n"]]
    sack_rows = "".join(f'<tr><th scope="row">{esc(x["n"])}</th><td>{re.match(r"\d+", x["stat"]).group(0) if re.match(r"\d+", x["stat"]) else "—"}</td><td>{esc(alpha_list(x["src"], 3))}</td></tr>' for x in sacks)
    sack_t = f'<div class="table-wrap"><table class="sfa-table"><caption>Sack sizes (Scavenger and Explorer add 2 slots)</caption><thead><tr><th scope="col">Sack</th><th scope="col">Slots</th><th scope="col">Where to get it</th></tr></thead><tbody>{sack_rows}</tbody></table></div>'
    lead = (f"This page gathers everything you carry that is not a weapon: {len(d['tools'])} tools, {len(d['armor'])} pieces of armor and clothing, and {len(d['materials'])} materials you grind, burn or trade. "
            "Tools decide how fast you work, armor decides how long you last, and materials feed the crafting bench and the campfire. Each entry appears in both Bloxodes' database and the Fandom wiki.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="table-h">All Tools, Armor and Materials</h2>
<p>Use the chips to switch between tools, armor and materials, then narrow by group. The "what it does" column is a short summary; click through to the related guide for the full picture. Fuel items also appear on the <a href="{FIRE}">campfire page</a>, and the materials that recipes need are totalled on the <a href="{CRF}">crafting page</a>.</p>
{bar}
{tb}
<h2 id="sacks-h">Sacks: How Much You Can Carry</h2>
<p>Your sack is the real limit on how much you get done each day. Everyone spawns with the Old Sack, and every upgrade cuts down the trips back to camp. Trade with the Pelt Trader early, because his first trade can include a Good Sack and his third a Giant Sack.</p>
{sack_t}
<h2 id="upgrade-h">Tool Upgrade Order</h2>
<ol>
<li><strong>Axe first.</strong> The Old Axe needs many swings per tree. A Good Axe needs far fewer, and the Strong Axe or Chainsaw are the tools for the big trees.</li>
<li><strong>Sack second.</strong> More slots mean fewer trips, which matters most before Night 4, when the first cultist raid arrives.</li>
<li><strong>Flashlight third.</strong> The Strong Flashlight holds a full charge, so it stuns the Deer for longer when you get caught outside.</li>
<li><strong>Flute and rod when you settle in.</strong> Taming flutes and fishing rods level up with use and open new pets and fish later. See <a href="{MOBS}#taming">taming</a> and <a href="{FOOD}">food</a>.</li>
</ol>
<h2 id="mats-h">Materials Worth Saving</h2>
<p>Most scrap and wood should go straight into the grinder next to the crafting bench. A few items deserve a slot in your sack instead: Cultist Gems for the Tier 4 bench and the Cultist King summon, Forest Gem Fragments for the Tier 5 bench and pelts and bunny feet for the Pelt Trader. Burn spare logs and chairs only when the fire needs them, since grinding them gives wood for recipes.</p>
{left_out([esc(", ".join(d['report']['left'].get('materials', []))) + ": named by only one source, so not listed.",
           "Exact sack bonuses beyond the base slot counts, and axe hit counts, which change with trim kits and patches.",
           "Admin and update-party tools are listed for completeness but cannot be used in a normal run."])}
{credit(cov([r[2] for r in allr]))}
{src_list(['bxt', 'bxa', 'bxm', 'fd', 'fdpelt'])}
{related([WPN, CRF, FIRE, MOBS, HUB])}
{faq_block("99 Nights Items FAQ", items_faq(d))}"""
    return wrap(ITM, hero("99 Nights <b>Items</b>", f"{len(allr)} tools, armor pieces and materials, with sack sizes, upgrade order and where to find each one.", [(WPN, "Weapons"), (CRF, "Crafting"), (FIRE, "Campfire")], "fort"), inner)


# ======================= CRAFTING =======================
MAT_ORDER = ["Wood", "Scrap", "Cultist Gem", "Gem of the Forest"]


def mats_fmt(m):
    if not m:
        return "—"
    keys = sorted(m, key=lambda k: (MAT_ORDER.index(k) if k in MAT_ORDER else 9, k))
    return ", ".join(f"{m[k]} {k}" for k in keys)


def crafting_faq():
    return [
        ("How do you upgrade the crafting bench?", "Craft the next bench from the bench menu. Tier 2 costs 5 Wood and 1 Scrap, Tier 3 costs 15 Wood and 10 Scrap, Tier 4 adds 2 Cultist Gems and Tier 5 needs a Gem of the Forest."),
        ("How much does it cost to max the crafting bench?", "Going from Tier 1 to Tier 5 takes 100 Wood, 81 Scrap, 2 Cultist Gems and 1 Gem of the Forest in total."),
        ("How do you get wood and scrap for crafting?", "Drop logs, chairs and junk such as bolts, radios and old engines into the grinder next to the bench. Bigger junk gives more scrap."),
        ("What should you craft first?", "The Map and the beds. The Map shows where things are, and every bed adds one day to the counter each night, which shortens the whole run."),
        ("What is the Tool Workshop?", "A stone building in the forest with an anvil. Rebuild the anvil from its three pieces and you can craft extras such as the Hammer and Bandages."),
    ]


def crafting_body():
    d = D(); cr = d["crafting"]
    stations = list(dict.fromkeys(x["station"] for x in cr)); col = colors(stations)
    rows = []
    for x in cr:
        tot = sum((x["mats"] or {}).values())
        rows.append(f'<tr id="{slug(x["n"])}" data-grp="{esc(x["station"])}" data-name="{esc(x["n"].lower())}" data-cost="{tot}">'
                    f'<th scope="row"><span class="sfa-nm">{thumb(x["n"], x["i"], col[x["station"]])}<span>{esc(x["n"])}</span></span></th>'
                    f'<td><span class="sfa-rar" style="--rar:{col[x["station"]]}"><i></i>{esc(x["station"].replace("Crafting Bench ", "Bench "))}</span></td>'
                    f'<td data-sort="{tot}">{esc(mats_fmt(x["mats"]))}</td><td>{esc(x["lim"] or "—")}</td><td>{esc(short(x["status"], 5) or "—")}</td></tr>')
    tb = table("crf-table", f"99 Nights in the Forest crafting recipes by station (checked {CH})", ["Recipe", "Station", "Cost (two-source)", "How many you can build", "Status"], rows)
    bar = filter_bar("crf-table", [(s.replace("Crafting Bench ", "Bench "), col[s]) for s in stations], [], "Search a recipe, e.g. Teleporter", "recipes", sorts=[("cost", "Total cost, highest first"), ("name", "Name A to Z")])
    # chips use shortened names; make data-grp match
    tb = tb.replace('data-grp="Crafting Bench ', 'data-grp="Bench ')
    bench = [x for x in cr if x["n"].startswith("Crafting Bench")]
    tot = collections.Counter()
    for x in bench:
        tot.update(x["mats"] or {})
    brow = "".join(f'<tr><th scope="row">{esc(x["n"].replace("Crafting Bench Tier", "Tier").replace("Crafting Bench", "Tier"))}</th><td>{esc(mats_fmt(x["mats"]))}</td><td>{esc(x["station"].replace("Crafting Bench ", ""))}</td></tr>' for x in bench)
    bench_t = f'<div class="table-wrap"><table class="sfa-table"><caption>Crafting bench upgrade path</caption><thead><tr><th scope="col">Upgrade to</th><th scope="col">Cost</th><th scope="col">Built at</th></tr></thead><tbody>{brow}<tr><th scope="row">Total, Tier 1 to 5</th><td><strong>{esc(mats_fmt(dict(tot)))}</strong></td><td>—</td></tr></tbody></table></div>'
    diffs = d["report"]["diff"].get("crafting", [])
    left = d["report"]["left"].get("crafting_cost", [])
    lead = (f"Crafting is how a camp of logs turns into a fort that survives 99 nights. This page lists {len(cr)} recipes across the five crafting bench tiers, the Tool Workshop anvil and the Meteor anvil. "
            "Costs come from Bloxodes, the Fandom wiki and IGN, and a cost is shown only when at least two of them match. Where two newer sources outvote an older one, we use the majority and say so below.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="bench-h">Crafting Bench Upgrades</h2>
<p>Every run starts with a Tier 1 bench next to the campfire. Each upgrade is itself a recipe, and each tier opens a new set of blueprints. The first two upgrades only need wood and scrap. Tier 4 asks for Cultist Gems, which drop from cultists, and Tier 5 needs a Gem of the Forest, which you assemble from four fragments. The badge called Crafting is awarded when you take the bench to Tier 4, according to the game's own badge list.</p>
{bench_t}
<h2 id="table-h">All Crafting Recipes</h2>
<p>Filter by station or search for a recipe. Sorting by total cost puts the expensive late-game builds at the top. "How many you can build" is IGN's craft limit, shown only for recipes IGN covers.</p>
{bar}
{tb}
<h2 id="grinder-h">How Crafting Materials Work</h2>
<p>You do not put logs straight into recipes. Instead you feed items into the grinder beside the bench, and it turns them into a stock of wood and scrap that every recipe draws from. Logs and chairs give wood. Junk such as bolts, sheet metal, broken fans, radios, microwaves, tyres, old engines and washing machines gives scrap, and the bigger the junk, the more scrap it returns. Two habits make a big difference: carry junk home whenever your sack has space, and keep a few logs for the fire before you grind the rest. The full material list, with what each item becomes, is on our <a href="{ITM}">items page</a>.</p>
<h2 id="order-h">What to Craft First</h2>
<ol>
<li><strong>Map.</strong> Three wood shows the explored map and key places anywhere you are.</li>
<li><strong>Bench Tier 2, then the cheap tools.</strong> The Sun Dial shows how long is left before night, and the Compass helps you find your way back.</li>
<li><strong>All four beds.</strong> Each bed adds one day to the counter every night, as do rescued children. With all beds and all four kids you cover nine days per night. Our <a href="{KIDS}">missing kids guide</a> explains the rescues.</li>
<li><strong>Defences before Night 4.</strong> Bear Traps and Log Walls slow the first cultist raid. See the <a href="{NIGHT}">night-by-night guide</a>.</li>
<li><strong>Crock Pot and Biofuel Processor at Tier 3.</strong> One makes better meals, the other turns spare meat and logs into fuel. See <a href="{FOOD}">food</a> and the <a href="{FIRE}">campfire</a>.</li>
</ol>
<h2 id="ws-h">Tool Workshop and Meteor Anvil</h2>
<p>The Tool Workshop is a large stone building guarded by cultists. Inside are three anvil pieces; put them together and the anvil lets you craft a few fixed items plus one random extra. If a meteor shower hits the map, the workshop turns into a meteor version with its own recipes that use Meteor Shards, Gold Shards and Obsidiron. Several of these recipe costs are known from only one source, so they show a dash.</p>
{left_out(["Costs where the sources disagree or only one source prints them: " + esc("; ".join(left)) + ".",
           "Where a majority overruled one source: " + esc("; ".join(diffs)) + ".",
           "Recipe descriptions in the game's own words; ours are summaries."])}
{credit(cov(cr))}
{src_list(['bxcr', 'fdcr', 'igncr', 'ignws', 'rbxb'])}
{related([ITM, FIRE, FOOD, NIGHT, HUB])}
{faq_block("99 Nights Crafting FAQ", crafting_faq())}"""
    return wrap(CRF, hero("99 Nights <b>Crafting</b>", f"Every crafting bench upgrade and {len(cr)} recipes with two-source costs, plus the Tool Workshop and the best build order.", [(ITM, "Items"), (FIRE, "Campfire"), (NIGHT, "Night by night")], "fort"), inner)


# ======================= CAMPFIRE =======================
FLAME_TXT = {"Coinsplosion": "A burst of coins at camp and more coins across the map",
             "Fairy": "Seeds sprout all over the map, like a Fairy seed box",
             "Red Chest": "Red chests turn up more often",
             "Apple Tree": "Apple trees grow around the map",
             "Fishing": "Fishing is boosted and old rods appear at the fire",
             "Blue": "Rain eats far less of your fire",
             "Pet": "Taming is boosted and old flutes appear at the fire",
             "Thanksgiving": "Starts the Thanksgiving event in your run",
             "Valentines": "Starts the Valentine's event in your run"}


def fire_faq():
    return [
        ("How many levels does the campfire have?", "Six. Each level makes the safe zone and the explorable map bigger, and the final level reveals the whole map."),
        ("What happens if the campfire goes out?", "You lose the safe zone, so the Deer can walk into camp until you relight the fire. Top it up before every night."),
        ("What is the best fuel?", "Logs are the everyday fuel. Coal, Fuel Canisters, Oil Barrels and Biofuel give far more per item, so save them for big upgrades or emergencies."),
        ("What are flames or fire offerings?", "One-run boosts for the campfire, such as more coins, more red chests or weaker rain. They cost 10 Diamonds each from the Sketchy Salesman or come from daily quests."),
        ("Which campfire badges are there?", "Firemaking I to IV, earned the first time you reach fire levels 3, 4, 5 and 6."),
    ]


def campfire_body():
    d = D()
    fuels = [m for m in d["materials"] if ("Fuel the Campfire" in m["use"] or m["type"].endswith("fuel") or m["type"] == "Fuel resource")]
    frows = "".join(f'<tr><th scope="row"><span class="sfa-nm">{thumb(m["n"], m["i"], "#ff7a29", "fire")}<span>{esc(m["n"])}</span></span></th><td>{esc(m["type"])}</td><td>{esc(alpha_list(m["src"], 3))}</td></tr>' for m in fuels)
    fuel_t = f'<div class="table-wrap"><table class="sfa-table"><caption>Items you can burn in the campfire</caption><thead><tr><th scope="col">Fuel</th><th scope="col">Kind</th><th scope="col">Where to get it</th></tr></thead><tbody>{frows}</tbody></table></div>'
    lv = [(1, "Starting fire", "Light it with a log on Day 1"), (2, "First expansion", "Opens more map; the first missing child is usually revealed"),
          (3, "Firemaking I badge", "Bigger safe zone and map"), (4, "Firemaking II badge", "Second child is usually revealed around here"),
          (5, "Firemaking III badge", "Third child is usually revealed around here"), (6, "Firemaking IV badge", "Whole map revealed; last child unlocked")]
    lrows = "".join(f'<tr><th scope="row">Level {a}</th><td>{esc(b)}</td><td>{esc(c)}</td></tr>' for a, b, c in lv)
    lv_t = f'<div class="table-wrap"><table class="sfa-table"><caption>Campfire levels and what each one brings</caption><thead><tr><th scope="col">Level</th><th scope="col">Milestone</th><th scope="col">What changes</th></tr></thead><tbody>{lrows}</tbody></table></div>'
    fl = d["flames"]
    flrows = []
    for x in fl:
        base = x["n"].replace(" Offering", "")
        flrows.append(f'<tr><th scope="row"><span class="sfa-nm">{thumb(x["n"], x["i"], "#ffb020", "fire")}<span>{esc(base)} flame</span></span></th><td>{esc(x["grp"])}</td><td>{esc(FLAME_TXT.get(base, "—"))}</td></tr>')
    fl_t = table(None, f"All {len(fl)} flames (fire offerings) we could confirm", ["Flame", "Kind", "What it does (our summary)"], flrows, sortable=False)
    prod = {p["Name"]: p["PriceInRobux"] for p in d["products"]}
    lead = ("The campfire is the heart of every 99 Nights in the Forest run. Inside its light the Deer and the other monsters keep their distance, you heal over time and you can cook food and recharge a flashlight. "
            "Feed it and it grows through six levels, and every level pushes the edge of the playable map further out. Let it die and the forest comes to you.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="levels-h">Campfire Levels</h2>
<p>You raise the campfire by dropping fuel on it until its bar fills. Each level needs more fuel than the one before. The level matters for more than safety: the missing children only appear once the fire has pushed the map far enough out, so a stuck fire means a stuck run. The game awards four badges for this, Firemaking I to IV, for the first time you reach levels 3, 4, 5 and 6.</p>
{lv_t}
<h2 id="out-h">When the Fire Goes Out</h2>
<p>The fire drains all the time, and faster in rain or snow storms. If it hits zero, the safe zone vanishes and the Deer can walk straight into camp, and you also lose the place where you cook and recharge your flashlight. Relighting it restores the safe zone. The safest habit is to top up the fire before every night, and to keep one stack of good fuel, such as coal or a fuel canister, for emergencies.</p>
<h2 id="fuel-h">Fuel: What to Burn</h2>
<p>Logs are the fuel you will use most, and chairs from cabins burn too. Coal, Fuel Canisters, Oil Barrels and Biofuel are much stronger, so carry them home whenever you see them. Corpses of cultists and animals can also go on the fire. Once the fire reaches the higher levels, single logs barely move the bar, so many players grind spare logs into wood for recipes instead. Two crafted builds help a lot: the Tier 3 Biofuel Processor turns spare meat, crops and logs into Biofuel, and the Tier 4 Oil Drill produces oil over time. Both are on our <a href="{CRF}">crafting page</a>.</p>
{fuel_t}
<h2 id="flames-h">Flames and Fire Offerings</h2>
<p>Flames are one-run boosts you add to the campfire, and each one changes the fire's colour. Our sources call them flames or fire offerings. They cost 10 Diamonds each from the Sketchy Salesman or drop from daily quests, and Roblox's own product list sells a pack of three random offerings for {prod.get('3 Offerings', '—')} Robux. Pick the one that fits your plan: Blue for rainy runs, Pet or Fishing if you are leveling a flute or rod, and Red Chest when you want loot.</p>
{fl_t}
<h2 id="tips-h">Campfire Tips</h2>
<ul>
<li>Fuel up during the day, but keep a reserve. A fire that runs out at 2 a.m. in-game is the most common way runs end.</li>
<li>Place Torches from the Tier 3 bench to widen the lit area around camp.</li>
<li>Stand near the fire to heal between trips instead of using bandages.</li>
<li>Cultists can still walk into camp; the fire only scares off the monsters and wild animals. Read the <a href="{NIGHT}">night-by-night guide</a> for raid prep.</li>
</ul>
{left_out(["Exact fuel amounts per level. The Fandom wiki gives ranges that change with group size, and no second source matches them.",
           "Fuel values per item, which differ between sources.",
           "Flames named by only one source."])}
{credit(cov(fuels + fl))}
{src_list(['fdfire', 'bxo', 'bxm', 'rbxb', 'rbxp', 'igntips'])}
{related([CRF, ITM, KIDS, NIGHT, HUB])}
{faq_block("99 Nights Campfire FAQ", fire_faq())}"""
    return wrap(FIRE, hero("99 Nights <b>Campfire</b>", "All six campfire levels, what happens when the fire dies, the best fuel and every flame you can add.", [(CRF, "Crafting"), (KIDS, "Missing kids"), (NIGHT, "Night by night")], "campfire"), inner)


# ======================= FOOD =======================
def food_faq():
    return [
        ("How does hunger work in 99 Nights in the Forest?", "Your hunger bar drains over time and faster when you sprint. Eat before it runs low, and cook meat first so each bite fills more."),
        ("Should you cook meat first?", "Yes. Cooked steak and morsels fill more than raw ones, so drop them on the campfire before eating."),
        ("What is the best food?", "Crock Pot meals such as Stew and Hearty Stew fill far more than raw food, and Chef dishes add bonuses. Cooked steak is a strong everyday choice."),
        ("How do you get infinite food?", "Build Farm Plots for carrots, set Bunny Traps near burrows and fish in ponds. Together they keep a team fed for the whole run."),
        ("Which food heals you?", "A few items, such as Cake, restore health as well as hunger. Bandages and Medkits are still the main way to heal fast."),
    ]


def food_body():
    d = D(); fo = d["food"]
    grps = list(dict.fromkeys(x["grp"] for x in fo)); col = colors(grps)
    rows = []
    for x in fo:
        h = x["h"]
        hs = str(int(h)) if h else "—"
        rows.append(f'<tr id="{slug(x["n"])}" data-grp="{esc(x["grp"])}" data-name="{esc(x["n"].lower())}" data-h="{h if h else -1}">'
                    f'<th scope="row"><span class="sfa-nm">{thumb(x["n"], x["i"], col[x["grp"]])}<span>{esc(x["n"])}</span></span></th>'
                    f'<td><span class="sfa-rar" style="--rar:{col[x["grp"]]}"><i></i>{esc(short(x["grp"], 4))}</span></td>'
                    f'<td data-sort="{h if h else -1}"><span aria-label="{int(h) if h else 0} hunger icons">{hs}</span></td><td>{esc(short(x["heal"], 5) if x["heal"] else "—")}</td>'
                    f'<td>{esc(alpha_list(x["src"], 3))}</td></tr>')
    tb = table("food-table", f"99 Nights in the Forest food with hunger restored (checked {CH})", ["Food", "Group", "Hunger icons", "Healing", "Where to get it"], rows)
    bar = filter_bar("food-table", [(g, col[g]) for g in grps], [], "Search food, e.g. Steak", "foods", sorts=[("h", "Hunger, most first"), ("name", "Name A to Z")])
    tb = tb.replace("</span></td>", "</span></td>", 1)
    seeds = d["seeds"]
    srows = "".join(f'<tr><th scope="row"><span class="sfa-nm">{thumb(s["n"], s["i"], "#5fd36a")}<span>{esc(s["n"])}</span></span></th><td>{esc(short(s["grows"], 5))}</td><td>{esc(short(s["time"], 5))}</td><td>{esc(short(s["use"], 6))}</td></tr>' for s in seeds)
    seed_t = f'<div class="table-wrap"><table class="sfa-table"><caption>Seeds you can plant</caption><thead><tr><th scope="col">Seed</th><th scope="col">Grows into</th><th scope="col">Growth time</th><th scope="col">Main use</th></tr></thead><tbody>{srows}</tbody></table></div>'
    agreed = sum(1 for x in fo if x["h"])
    lead = (f"Food keeps your hunger bar up, and hunger decides how far from camp you can safely roam. This page covers {len(fo)} foods, from carrots and berries to Crock Pot stews, Chef dishes, pond fish and event treats, plus {len(seeds)} seeds you can plant. "
            f"Hunger values are shown for {agreed} foods where Bloxodes and the Fandom wiki give the same number of hunger icons.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="table-h">All Food</h2>
<p>Pick a group, search a name or sort by hunger. The number is the hunger icons a dish restores: 1 is the smallest refill, and the most filling dishes show four or more. A dash means the sources disagree on the amount. Event-only foods are kept in the list so you know what they are when an event returns.</p>
{bar}
{tb}
<h2 id="cook-h">Cooking: Campfire, Crock Pot and Chef</h2>
<p>Raw steak and morsels fill only a little, so cook them first by dropping them on the campfire. The Crock Pot, a Tier 3 crafting recipe, combines several ingredients into Stew, which fills far more than its parts. The Cook class makes seasoned food more filling and speeds up the Crock Pot, and its top level can turn a stew into a Hearty Stew. The Chef class goes further with a recipe book of special dishes. If food is piling up, the Biofuel Processor turns spare meat and crops into fuel for the <a href="{FIRE}">campfire</a>.</p>
<h2 id="farm-h">Farming, Traps and Fishing</h2>
<p>Hunting alone rarely feeds a group for 99 nights. Three steady sources do: Farm Plots from the Tier 2 bench grow carrots every couple of days, Bunny Traps placed near a burrow catch bunnies for meat, and fishing rods pull fish from ponds. The Farmer class adds better crops and pumpkins, and the Fisherman class levels rods faster. Seeds from the Fairy and other sources add chili, berries and the potion plants listed below.</p>
{seed_t}
<h2 id="tips-h">Food Tips</h2>
<ul>
<li>Sprinting drains hunger faster. Walk on long trips and sprint only to escape.</li>
<li>For the Vegetarian badge you must reach Day 99 without eating meat, and a stew counts as meat if it has meat in it. Plan crops and fish early. See <a href="{BDG}">badges</a>.</li>
<li>Animals you tame want specific foods, listed on the <a href="{MOBS}#taming">taming table</a>.</li>
</ul>
{left_out(["Hunger values where the two sources disagree: " + esc("; ".join(x.replace(' hunger:', ':') for x in d['report']['diff'].get('food', []))) + ".",
           "Exact hunger points per bite and spoil timers, which only one source prints.",
           "Crock Pot recipe ratios, which the sources describe differently."])}
{credit(cov(fo + seeds))}
{src_list(['bxf', 'bxs', 'fd', 'fdhunger', 'igncls'])}
{related([FIRE, CRF, MOBS, BDG, HUB])}
{faq_block("99 Nights Food FAQ", food_faq())}"""
    return wrap(FOOD, hero("99 Nights <b>Food & Cooking</b>", f"{len(fo)} foods with hunger icons, cooking, farming, fishing and {len(seeds)} seeds, checked against two sources.", [(FIRE, "Campfire"), (CRF, "Crafting"), (MOBS, "Mobs")], "campfire"), inner)


# ======================= MOBS =======================
GRP_SHORT = {"Major monsters and bosses": "Monsters & bosses", "Hostile enemies and raiders": "Enemies", "Tameable, neutral, and passive animals": "Animals",
             "Traders, helpers, and rescue NPCs": "NPCs & kids", "Special, event, and admin-only entities": "Event & special"}
DANGER_RANK = {"Extreme": 6, "Critical": 5, "Critical if spawned": 5, "High": 4, "High if provoked": 3, "Medium": 2, "Low": 1}


def mobs_faq():
    return [
        ("Can you kill the Deer in 99 Nights in the Forest?", "No. The Deer cannot be damaged. Shine a flashlight at it to stun it, or stay inside the campfire's safe zone."),
        ("When do the Owl, the Ram and the Cat appear?", "From Day 5. On the night one of them wakes, it takes the Deer's place as the night hunter."),
        ("When do cultists attack?", "The first raid comes on the fourth night, and later raids bring more and tougher cultists, including crossbow cultists."),
        ("How do you summon the Cultist King?", "Place four Cultist Gems on the pedestals at the Cultist King's palace in the Volcanic Biome."),
        ("How many pets can you have?", "Two at first. The Strong Taming Flute adds one more slot, and the Zookeeper class has its own higher limit."),
    ]


def mobs_body():
    d = D(); en = d["entities"]; tm = d["taming"]
    grps = list(dict.fromkeys(GRP_SHORT[x["grp"]] for x in en)); col = colors(grps)
    rows = []
    for x in en:
        g = GRP_SHORT[x["grp"]]; dr = DANGER_RANK.get(x["danger"], 0)
        rows.append(f'<tr id="{slug(x["n"])}" data-grp="{esc(g)}" data-host="{esc(x["host"])}" data-name="{esc(x["n"].lower())}" data-danger="{dr}">'
                    f'<th scope="row"><span class="sfa-nm">{thumb(x["n"], x["i"], col[g], "mob")}<span>{esc(x["n"])}</span></span></th>'
                    f'<td><span class="sfa-rar" style="--rar:{col[g]}"><i></i>{esc(g)}</span></td><td>{esc(short(x["type"], 4))}</td><td>{esc(short(x["host"], 4))}</td>'
                    f'<td data-sort="{dr}">{esc(x["danger"] if x["danger"] not in ("", "-") else "—")}</td><td>{esc(alpha_list(x["loc"], 4, r",|;| and "))}</td></tr>')
    tb = table("mob-table", f"99 Nights in the Forest monsters, enemies, animals and NPCs (checked {CH})", ["Creature", "Group", "Type", "Behaviour", "Danger", "Where"], rows)
    bar = filter_bar("mob-table", [(g, col[g]) for g in grps], [("host", "Any behaviour", sorted({x["host"] for x in en}))], "Search a creature, e.g. Alpha Wolf", "creatures",
                     sorts=[("danger", "Danger, highest first"), ("name", "Name A to Z")])
    trows = "".join(f'<tr><th scope="row"><span class="sfa-nm">{thumb(t["n"], t["i"], "#2fc7a1", "mob")}<span>{esc(t["n"])}</span></span></th><td>{esc(t["flute"])}</td><td>{esc(t["stages"])}</td><td>{esc(t["food"] or "—")}</td><td>{esc(alpha_list(t["loc"], 3))}</td></tr>' for t in tm)
    tame_t = f'<div class="table-wrap"><table class="sfa-table" id="taming"><caption>Animals you can tame, by flute</caption><thead><tr><th scope="col">Animal</th><th scope="col">Flute needed</th><th scope="col">Taming stages</th><th scope="col">Food both sources list</th><th scope="col">Where</th></tr></thead><tbody>{trows}</tbody></table></div>'
    mons = [x["n"] for x in en if x["grp"] == "Major monsters and bosses"]
    lead = (f"The forest is full of things that want you dead, and a few that want to help. This page lists {len(en)} creatures in 99 Nights in the Forest, sorted into monsters and bosses, enemies, animals, NPCs and event creatures, plus the {len(tm)} animals you can tame. "
            "Everything listed appears in both Bloxodes' database and the Fandom wiki. We skip health and damage numbers because the sources do not match.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="table-h">All Creatures</h2>
<p>Use the group chips, pick a behaviour or search by name. Sorting by danger puts the threats that end runs at the top. The danger labels are Bloxodes' ratings; the "where" column is trimmed, so a creature can also turn up in places not listed.</p>
{bar}
{tb}
<h2 id="monsters-h">The Monsters: Deer, Owl, Ram, Bat and Cat</h2>
<p>The big monsters in this list are {esc(", ".join(mons))}. The Deer is the one every player meets. It hunts at night, cannot be killed and keeps out of the campfire's light. A flashlight beam stuns it for a moment, which is enough to get back to camp; a stronger flashlight holds a charge for longer. On the very first night the Deer shows up but does not attack, so many players use that night to explore.</p>
<p>From Day 5 a second monster can wake up and take the Deer's place for the night. The Owl lives in the Forest and Snow Biome, the Ram in the Forest and Volcanic Biome, and the Cat arrived with the Jungle Biome update. The Bat guards the underground caverns, where clearing each section unlocks a blessing, covered on our <a href="{MAP}#blessings">map page</a>. Treat all of them like the Deer: light, distance and the campfire are your tools, not weapons.</p>
<h2 id="cultists-h">Cultists and Raids</h2>
<p>Cultists are the enemies you actually fight. The first raid hits your camp on the fourth night with melee cultists only. Later raids grow and add crossbow cultists and stronger weapons, so kill the archers first. Cultists also guard the Stronghold, the Tool Workshop and other bases, and they drop the Cultist Gems you need for the Tier 4 crafting bench. Four Cultist Gems placed at the palace in the Volcanic Biome summon the Cultist King, a boss with its own badge. Prepare with the defences on our <a href="{CRF}">crafting page</a> and the timing in the <a href="{NIGHT}">night-by-night guide</a>.</p>
<h2 id="animals-h">Animals, Pelts and the Pelt Trader</h2>
<p>Bunnies, wolves, alpha wolves and bears give meat and pelts. The Pelt Trader first visits on Day 2 and returns every few days. He asks for a bunny foot first, then a wolf pelt, an alpha wolf pelt and a bear pelt, and pays with better gear each time. Wolves guard the first missing child, alpha wolves the second and bears the last two, so hunting them also opens the way to the kids. See our <a href="{KIDS}">missing kids guide</a>.</p>
<h2 id="tame-h">Taming</h2>
<p>A taming flute lets you turn an animal into a pet that follows you and fights for you. You play a short minigame and feed it the right food, once per taming stage. The Old Taming Flute handles small animals, the Good flute opens mid-tier animals such as the Arctic Fox and Alpha Wolf, and the Strong flute is needed for bears, mammoths and the Hellephant. You start with room for two pets. The food column below shows only what both sources list; where they differ we leave it blank.</p>
{tame_t}
{left_out(["Health, damage and speed numbers: the Fandom wiki lists them for some creatures but our second source does not, and they change with day count and difficulty.",
           esc(", ".join(d['report']['left'].get('entities', []))) + ": named by only one source.",
           "Taming food where the sources disagree: " + esc("; ".join(x.split(':')[0] for x in d['report']['diff'].get('taming', []))) + "."])}
{credit(cov(en + tm))}
{src_list(['bxe', 'bxta', 'fddeer', 'fdraid', 'fdpelt', 'igntame', 'igntips'])}
{related([KIDS, WPN, NIGHT, MAP, HUB])}
{faq_block("99 Nights Mobs FAQ", mobs_faq())}"""
    return wrap(MOBS, hero("99 Nights <b>Mobs & Bosses</b>", f"{len(en)} monsters, cultists, animals and NPCs, how to survive the Deer and its rivals, and {len(tm)} tameable animals.", [(KIDS, "Missing kids"), (WPN, "Weapons"), (NIGHT, "Night by night")], "night"), inner)


# ======================= MISSING KIDS =======================
KIDS_DATA = [("Dino Kid", "Red", "Collared wolves", "Around level 2 (sometimes 3)", "dino-kid"),
             ("Kraken Kid", "Blue", "Collared alpha wolves", "Around level 4 (sometimes 5)", "kraken-kid"),
             ("Squid Kid", "Yellow", "Collared bears", "Around level 5 (sometimes 6)", "squid-kid"),
             ("Koala Kid", "Grey", "Six black-collared bears", "Level 6", "koala-kid")]


def kids_faq():
    return [
        ("How many missing kids are there in 99 Nights in the Forest?", "Four: Dino Kid, Kraken Kid, Squid Kid and Koala Kid. Each is locked in a cave with a coloured key."),
        ("Where are the missing kids?", "In locked caves that only appear once the campfire has opened that part of the map. Dino Kid shows up first, around fire level 2, and Koala Kid last, at level 6."),
        ("How do you open the kids' caves?", "Kill the collared animals that guard each cave. One of them drops the matching key: red, blue, yellow or grey."),
        ("What do you get for rescuing the kids?", "Each child you bring back adds one day to the counter every night, and saving all four earns the Orienteering badge."),
        ("Can you beat the game without saving the kids?", "Yes. There is even a badge, Self-Preservation, for reaching Day 99 without rescuing any of them, but runs are much slower that way."),
    ]


def kids_body():
    d = D()
    img = set(os.listdir(os.path.join(HERE, "..", A, "img"))) if os.path.isdir(os.path.join(HERE, "..", A, "img")) else set()
    rows = "".join(f'<tr id="{s}"><th scope="row"><span class="sfa-nm">{thumb(n_, s if s + ".webp" in img else None, "#ff5fa2", "mob")}<span>{esc(n_)}</span></span></th><td>{esc(k)} key</td><td>{esc(g)}</td><td>{esc(l)}</td></tr>' for n_, k, g, l, s in KIDS_DATA)
    kid_t = f'<div class="table-wrap"><table class="sfa-table"><caption>The four missing kids, their keys, guards and when they appear</caption><thead><tr><th scope="col">Child</th><th scope="col">Cave key</th><th scope="col">Guarded by</th><th scope="col">Campfire level to reveal</th></tr></thead><tbody>{rows}</tbody></table></div>'
    b = {x["n"].lower(): x for x in d["badges"]}
    ori = b.get("orienteering"); sp = b.get("self-preservation")
    lead = ("Four children have been taken by the Deer, and bringing them home is the story at the centre of 99 Nights in the Forest. "
            "Each one sits in a locked cave somewhere in the forest, guarded by animals wearing coloured collars. Rescuing them is not required to survive, but every child you save makes the run shorter.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="kids-h">The Four Missing Kids</h2>
<p>The kids appear in a fixed order as your campfire grows, because their caves sit in parts of the map that only open at higher fire levels. The table shows each child's key colour, the animals guarding the cave and the fire level at which the cave usually shows up. If a cave is not on your map yet, the answer is almost always more fuel on the fire. The <a href="{FIRE}">campfire guide</a> covers how to level it.</p>
{kid_t}
<h2 id="how-h">How to Rescue a Kid, Step by Step</h2>
<ol>
<li><strong>Grow the fire.</strong> Push the campfire up a level until the next cave is inside the map.</li>
<li><strong>Find the cave.</strong> Check the missing-children board at camp and your map. A crafted Compass makes it easier to keep your bearings.</li>
<li><strong>Clear the guards.</strong> Kill the collared animals around the cave. One of them drops the key in that cave's colour.</li>
<li><strong>Open the door and grab the child.</strong> Pick the child up and carry them, which uses space in your sack.</li>
<li><strong>Walk them back into the campfire's light.</strong> Once inside the safe zone the child sets up a tent at camp and counts as rescued.</li>
</ol>
<h2 id="why-h">Why Rescues Matter</h2>
<p>The day counter normally moves one day per night. Every rescued child adds one more day per night, and so does every bed you craft. With all four kids and all four beds the counter jumps nine days each night, which is how fast runs reach Day 99 in well under two hours of play. Rescues also feed the badge list: {esc(ori['n'].title()) if ori else 'Orienteering'} for saving all four, and Mastery, which combines all four rescues with a maxed fire, a Tier 5 bench, every Pelt Trader quest and Day 99. If you want the opposite challenge, {esc(sp['n']) if sp else 'Self-Preservation'} asks you to reach Day 99 without saving anyone. All of them are on our <a href="{BDG}">badges page</a>.</p>
<h2 id="tips-h">Rescue Tips</h2>
<ul>
<li>Go during the day. The guards are bad enough without the Deer joining in.</li>
<li>Bring a ranged weapon for the alpha wolves and bears, plus bandages. The <a href="{WPN}">weapons list</a> shows what hits hardest.</li>
<li>Ranger's later levels ask you to rescue children, so it pays to play rescues on that class. See <a href="{CLS}">classes</a>.</li>
<li>After a recent update you can also befriend rescued kids with trinkets and give them daily jobs; the Fandom wiki tracks the details as they change.</li>
</ul>
{left_out(["Lore, outfits and trivia about each child: interesting, but it is fan-wiki material without a second source.",
           "Exact trinket locations for the befriending system, which change between updates.", "Guard counts for the first three caves, which only the Fandom wiki gives."])}
<p class="small wiki-credit">{IMG_CREDIT}</p>
{src_list(['fdkids', 'bxe', 'fddays', 'rbxb', 'igntips'])}
{related([FIRE, MOBS, BDG, NIGHT, HUB])}
{faq_block("Missing Kids FAQ", kids_faq())}"""
    return wrap(KIDS, hero("99 Nights <b>Missing Kids</b>", "Where all four missing kids are, which key opens each cave, what guards it and why rescuing them speeds up your run.", [(FIRE, "Campfire"), (MOBS, "Mobs"), (BDG, "Badges")], "night"), inner)


# ======================= MAP =======================
BLESS_TXT = {"Ram": "Lightning strikes less often", "Owl": "Rain comes less often", "Deer": "Longer days and shorter nights", "Bat": "Hunger drains more slowly"}
BIOMES = [("The Forest", "The starting biome around your campfire: cabins, sheds, towers, the Bank, the Farm and the Plane Wreckage."),
          ("Snow Biome", "Arrived in August 2025. Snow cabins, the Ice Laboratory, the Bell Tower and the Warm Clothing shop; the Owl roams here."),
          ("Volcanic Biome", "Arrived in September 2025. Scrap huts, the Cultist Tower, lava falls, the Scorpion Pit and the Ram."),
          ("Jungle Biome", "Arrived in February 2026 with temples and the Tar Pits; the Cat followed a week later."),
          ("Mini biomes", "Smaller areas such as the Fairy Biome (January 2026), the Bee biome (July 2026) and the Autumnal Patch."),
          ("Event areas", "The North Pole for Christmas and The Hollow's Lantern Zone show up only while their events are live.")]


def map_faq():
    return [
        ("How big is the map in 99 Nights in the Forest?", "It grows with your campfire. Each fire level pushes back the fog, and level 6 reveals the whole map."),
        ("What biomes are there?", "The Forest, the Snow Biome, the Volcanic Biome and the Jungle Biome, plus mini biomes such as the Fairy and Bee biomes and event areas like the North Pole."),
        ("Where are the best chests?", "Legendary and Gold chests sit deeper in the map, near its edges and in cultist bases and labs. Ruby and Diamond chests come from clearing the Cultist Stronghold."),
        ("What are blessings?", "Run-long bonuses chosen at statue rooms in the caverns. Each cavern section offers a choice between two statues: Deer, Owl, Ram or Bat."),
        ("How do you open the Ice Chest?", "Break the ice around it with an axe first. Better axes break it in fewer hits."),
    ]


def map_body():
    d = D(); lo = d["locations"]; ch = d["chests"]; bl = d["blessings"]
    types = list(dict.fromkeys(x["type"] for x in lo)); col = colors(types)
    biomes = sorted({(x["biome"] if x["biome"] != "Forest" else "The Forest") for x in lo})
    rows = []
    for x in lo:
        rows.append(f'<tr id="{slug(x["n"])}" data-grp="{esc(x["type"])}" data-biome="{esc(x["biome"] if x["biome"] != "Forest" else "The Forest")}" data-name="{esc(x["n"].lower())}">'
                    f'<th scope="row"><span class="sfa-nm">{thumb(x["n"], x["i"], col[x["type"]], "pin")}<span>{esc(x["n"])}</span></span></th>'
                    f'<td><span class="sfa-rar" style="--rar:{col[x["type"]]}"><i></i>{esc(x["type"])}</span></td><td>{esc(x["biome"] if x["biome"] != "Forest" else "The Forest")}</td>'
                    f'<td>{esc(alpha_list(x["loot"], 4) if x["loot"] and x["loot"] != "-" else "—")}</td><td>{esc(short(x["st"], 4) or "—")}</td></tr>')
    tb = table("map-table", f"99 Nights in the Forest locations by type and biome (checked {CH})", ["Location", "Type", "Biome", "Notable loot", "Status"], rows)
    bar = filter_bar("map-table", [(t, col[t]) for t in types], [("biome", "All biomes", biomes)], "Search a place, e.g. Armory", "locations", sorts=[("name", "Name A to Z")])
    crow = "".join(f'<tr id="{slug(x["n"])}"><th scope="row"><span class="sfa-nm">{thumb(x["n"], x["i"], "#ffd966")}<span>{esc(x["n"])}</span></span></th><td>{esc(x["grp"].replace(" Chests", ""))}</td>'
                   f'<td>{esc(x["rar"] or "—")}</td><td>{esc(alpha_list(x["where"], 3, r",|;|(?<=[a-z]) (?=[A-Z])"))}</td><td>{esc(short(x["req"], 8) if x["req"] and x["req"] != "-" else "—")}</td></tr>' for x in ch)
    ch_t = f'<div class="table-wrap"><table class="sfa-table" id="chests"><caption>Chest types and where they spawn</caption><thead><tr><th scope="col">Chest</th><th scope="col">Group</th><th scope="col">Rarity</th><th scope="col">Where</th><th scope="col">How to open</th></tr></thead><tbody>{crow}</tbody></table></div>'
    brow = "".join(f'<tr><th scope="row">{esc(x["n"])}</th><td>{esc(x["statue"])}</td><td>{esc(x["tier"])}</td><td>{esc(BLESS_TXT[x["statue"]] + (" (stronger)" if x["tier"] == "II" else ""))}</td></tr>' for x in bl)
    bl_t = f'<div class="table-wrap"><table class="sfa-table" id="blessings"><caption>Cavern blessings</caption><thead><tr><th scope="col">Blessing</th><th scope="col">Statue</th><th scope="col">Tier</th><th scope="col">Effect (our summary)</th></tr></thead><tbody>{brow}</tbody></table></div>'
    bio = "".join(f"<li><strong>{esc(a)}:</strong> {esc(b)}</li>" for a, b in BIOMES)
    lead = (f"The map in 99 Nights in the Forest is hidden in fog that only lifts as your campfire grows. This page lists {len(lo)} locations, from cabins and watchtowers to whole biomes, plus {len(ch)} chest types and the {len(bl)} cavern blessings. "
            "Each place is named by both Bloxodes and the Fandom wiki. Structures are placed differently each run, so learn what each one looks like rather than where it was last time.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="biomes-h">Biomes</h2>
<p>Every run begins in the Forest. Updates have added new regions around it, and event biomes appear only while their event runs. Our <a href="{UPD}">updates timeline</a> shows when each one arrived.</p>
<ul>{bio}</ul>
<h2 id="table-h">All Locations</h2>
<p>Filter by type or biome, or search a name. "Notable loot" is a trimmed, alphabetical list; most buildings also hold random fuel and scrap.</p>
{bar}
{tb}
<h2 id="chests-h">Chests</h2>
<p>Classic chests range from Common to Gold, while conditional chests need a key, a puzzle or a cleared base first. Clearing the Cultist Stronghold gives the Diamond Chest, one of the steady ways to earn Diamonds. Open everything early in a run; even a Common chest can hold a weapon or a bandage.</p>
{ch_t}
<h2 id="blessings-h">Cavern Blessings</h2>
<p>The caverns under the forest are split into sections full of cultists and watched by the Bat. Clearing a section lets you pick one of two statues, and that statue's blessing lasts for the rest of the run. Activating your first blessing earns the Blessing I badge; activating all of them earns Blessing II.</p>
{bl_t}
<h2 id="tips-h">Exploring Tips</h2>
<ul>
<li>Craft the Map at Tier 1 and a Compass at Tier 2. Together they stop you getting lost after dark.</li>
<li>Cabins and sheds near camp are quick early loot; towers and facilities further out hold better gear.</li>
<li>Cultist bases and the Tool Workshop are guarded, so bring a weapon and bandages. See <a href="{WPN}">weapons</a>.</li>
<li>The missing kids' caves only appear at certain fire levels. See the <a href="{KIDS}">missing kids guide</a>.</li>
</ul>
{left_out([esc(", ".join(d['report']['left'].get('locations', []))) + ": named by only one source.",
           "Exact spawn chances for structures and chests, which only one source estimates.",
           "Cavern wave lists and side-room loot, which change often."])}
{credit(cov(lo + ch))}
{src_list(['bxl', 'bxch', 'bxb', 'fdchest', 'fd', 'rbxb'])}
{related([KIDS, FIRE, MOBS, UPD, HUB])}
{faq_block("99 Nights Map FAQ", map_faq())}"""
    return wrap(MAP, hero("99 Nights <b>Map & Biomes</b>", f"{len(lo)} locations across every biome, {len(ch)} chest types and all {len(bl)} cavern blessings, checked against two sources.", [(KIDS, "Missing kids"), (FIRE, "Campfire"), (UPD, "Updates")], "night"), inner)


# ======================= DIAMONDS & SHOP =======================
def dia_faq(prod):
    return [
        ("How do you get free Diamonds in 99 Nights in the Forest?", "Earn badges for the first time, finish daily quests, clear the Cultist Stronghold for its Diamond Chest and redeem any working codes."),
        ("How much do Diamonds cost in Robux?", f"Roblox lists 20 Diamonds for {prod.get('20 Diamonds')} Robux, 100 for {prod.get('100 Diamonds')}, 250 for {prod.get('250 Diamonds')} and 700 for {prod.get('700 Diamonds')}."),
        ("What should you spend Diamonds on?", "Classes first. Pick one class that fits how you play before spending on flames or rerolls."),
        ("Are gems and Diamonds the same?", "Yes. Players often call them gems, but they are the same currency used to buy classes."),
        ("What game passes does 99 Nights in the Forest have?", "Right now only the Decorator Pass is on sale, for 199 Robux. It replaced the old Decorator class and gives a hammer plus better deals from the Furniture Trader."),
    ]


def diamonds_body():
    d = D(); prods = d["products"]; passes = d["passes"]
    prod = {p["Name"]: p["PriceInRobux"] for p in prods}
    groups = [("Diamonds", lambda n_: n_.endswith("Diamonds") and not n_.startswith("Gift")), ("Gift Diamonds", lambda n_: n_.startswith("Gift")),
              ("Revives", lambda n_: "Revive" in n_), ("Class levels and rerolls", lambda n_: n_.startswith("Skip") or n_.startswith("Reroll")),
              ("Weapons and kits", lambda n_: "single life" in n_ or "Kit" in n_), ("Offerings", lambda n_: "Offering" in n_)]
    prow = []
    for g, f in groups:
        for p in prods:
            if f(p["Name"]):
                ic = f'<img src="{A}prod-{p["IconImageAssetId"]}.webp" alt="" width="32" height="32" loading="lazy" decoding="async" class="sfa-mini">' if os.path.exists(os.path.join(HERE, "..", A, f"prod-{p['IconImageAssetId']}.webp")) else ""
                per = f'{p["PriceInRobux"] / int(re.match(r"(\d+)", p["Name"].replace("Gift ", "")).group(1)):.2f}' if "Diamonds" in p["Name"] else "—"
                prow.append(f'<tr><th scope="row"><span class="sfa-nm">{ic}<span>{esc(p["Name"])}</span></span></th><td>{esc(g)}</td><td data-sort="{p["PriceInRobux"]}">{p["PriceInRobux"]:,} Robux</td><td>{per}</td></tr>')
    prod_t = table(None, f"Robux products sold in 99 Nights in the Forest, from Roblox's own listing (checked {CH})", ["Product", "Kind", "Price", "Robux per Diamond"], prow)
    gp = []
    for p in passes:
        ic = f'<img src="{A}pass-{p["displayIconImageAssetId"]}.webp" alt="{esc(p["name"])} icon" width="48" height="48" loading="lazy" decoding="async">' if os.path.exists(os.path.join(HERE, "..", A, f"pass-{p['displayIconImageAssetId']}.webp")) else ""
        gp.append(f'<tr><th scope="row"><span class="sfa-nm">{ic}<span>{esc(p["name"])}</span></span></th><td>{(str(p["price"]) + " Robux") if p["isForSale"] and p["price"] else "Not for sale"}</td></tr>')
    gp_t = f'<div class="table-wrap"><table class="sfa-table"><caption>Game passes on the 99 Nights in the Forest store page</caption><thead><tr><th scope="col">Pass</th><th scope="col">Price</th></tr></thead><tbody>{"".join(gp)}</tbody></table></div>'
    cl = [c for c in d["classes"] if c["st"] == "Permanent" and c["price"] is not None and c["cur"] == "Diamonds"]
    lead = ("Diamonds are the main currency in 99 Nights in the Forest, and some players call them gems. You spend them in the lobby, mostly on classes, and you earn them by playing well or buy them with Robux. "
            "This page explains every free way to earn them and lists what the game sells for Robux, with prices taken from Roblox's own product list and matched against the Fandom wiki where it covers them.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="earn-h">How to Earn Diamonds for Free</h2>
<ol>
<li><strong>Badges.</strong> Each badge pays Diamonds the first time you earn it. Cheap early ones include Survive 10 Days, Combat and Firemaking I. Our <a href="{BDG}">badges page</a> sorts all {len(d['badges'])} by how rare they are.</li>
<li><strong>Daily quests.</strong> New quests appear every day and pay out in Diamonds.</li>
<li><strong>The Cultist Stronghold.</strong> Clearing it unlocks a Diamond Chest. It is a tough fight, so bring a gun, a melee weapon and bandages.</li>
<li><strong>Codes.</strong> The developer posts codes at milestones and updates. Check our <a href="{CODES}">99 Nights in the Forest codes</a> page for the current list.</li>
</ol>
<h2 id="spend-h">What to Spend Diamonds On</h2>
<p>Classes are the best use of Diamonds by far, because they change every run you play afterwards. Permanent classes range from {min(c['price'] for c in cl):.0f} to {max(c['price'] for c in cl):.0f} Diamonds; see the <a href="{CLS}">classes page</a> for each price and perk. Flames, also sold as offerings, are burned in the campfire for a boost during a run. The Sketchy Salesman sells a random one for 10 Diamonds, daily quests hand them out, and Roblox also sells a pack of three, so treat them as a treat for a run that needs one rather than a regular purchase. Rerolling the class shop costs Robux, and the price climbs with each reroll, from 99 up to 400; skip it unless you are hunting one specific class.</p>
<h2 id="robux-h">Robux Prices</h2>
<p>Every price below comes from Roblox's public product list for the game. The four Diamond packs match the prices on the Fandom wiki. Bigger packs are slightly cheaper per Diamond: the 700 pack works out to about {prod.get('700 Diamonds', 0) / 700:.2f} Robux each against {prod.get('20 Diamonds', 0) / 20:.2f} for the 20 pack. You can also gift Diamonds to a friend at the same prices.</p>
{prod_t}
<h2 id="passes-h">Game Passes</h2>
<p>The store page lists {len(passes)} passes, but only {sum(1 for p in passes if p['isForSale'])} is on sale. The Decorator Pass replaced the old Decorator class: it keeps that class's perks, a starting hammer for base building plus an extra item and discounts from the Furniture Trader. It is cosmetic and does not help you survive. The others are retired class passes that cannot be bought.</p>
{gp_t}
<h2 id="worth-h">Is Buying Diamonds Worth It?</h2>
<p>Only if you already know which class you want. Free Diamonds from badges and quests add up quickly in your first week, and most of the strong early classes cost a few hundred at most. Revive products can save a run, but practice, bandages and a Medic teammate do the same job for free. Our <a href="{NIGHT}">night-by-night guide</a> and <a href="{SOLO}">solo vs team guide</a> will get you further than any purchase.</p>
{left_out(["Diamonds per milestone day and per daily quest: only the Fandom wiki prints the amounts, so we describe the routes without numbers.",
           "Update-party Diamond drops and Hard Mode Diamond rewards, which only one source covers.",
           "Prices for the class level skips in older guides (250 Robux), which no longer match Roblox's listing of " + str(prod.get('Skip to Level 2', '—')) + " Robux."])}
<p class="small wiki-credit">Product and pass icons are official images from Roblox. Game artwork © {esc(DEV)}.</p>
{src_list(['rbxp', 'rbxgp', 'fddia', 'fdgp', 'bxch', 'bxo', 'rbxb'])}
{related([CLS, BDG, CODES, FIRE, HUB])}
{faq_block("99 Nights Diamonds FAQ", dia_faq(prod))}"""
    return wrap(DIA, hero("99 Nights <b>Diamonds & Shop</b>", "Every free way to earn Diamonds, what to spend them on, and all Robux products and passes with prices from Roblox's own listing.", [(CLS, "Classes"), (BDG, "Badges"), (CODES, "Codes")], "campfire"), inner)


# ======================= BADGES =======================
BADGE_HOW = {
    "Combat": ("Combat", "Fight off a cultist attack on camp"), "Gardening": ("Exploration", "Buy a seed box from the Fairy"),
    "Apprenticeship": ("Crafting", "Get a levelling tool from the Tool Trader"), "Firemaking I": ("Campfire", "Get the campfire to level 3"),
    "Firemaking II": ("Campfire", "Get the campfire to level 4"), "Firemaking III": ("Campfire", "Get the campfire to level 5"),
    "Firemaking IV": ("Campfire", "Max the campfire so the whole map shows"), "First Aid": ("Teamwork", "Revive a teammate with a bandage or medkit"),
    "Free Throwing": ("Exploration", "Sink a shot on the basketball court"), "Taming": ("Animals", "Tame any animal"),
    "Husbandry": ("Animals", "Tame one of the harder animals"), "Dueling": ("Combat", "Beat every wave in the Fight Pit"),
    "Crafting": ("Crafting", "Raise the crafting bench to level 4"), "Errands I": ("Quests", "Finish 10 daily quests"),
    "Errands II": ("Quests", "Finish 50 daily quests"), "Errands III": ("Quests", "Finish 100 daily quests"),
    "Archaeology": ("Exploration", "Set all four jungle skulls on their podiums"), "Beastmaster": ("Combat", "Beat the Frog King"),
    "Usurpation": ("Combat", "Beat the Cultist King"), "Hoarding": ("Crafting", "Store 100+ Wood and Scrap in the bench"),
    "Blessing I": ("Exploration", "Activate one cavern blessing"), "Blessing II": ("Exploration", "Activate every cavern blessing"),
    "Infiltration": ("Combat", "Clear the Cultist Stronghold"), "Homemaking": ("Crafting", "Build more than 50 furniture pieces"),
    "Hunting": ("Quests", "Finish every Pelt Trader request"), "Orienteering": ("Rescue", "Rescue all four missing kids"),
    "Toolfinding": ("Crafting", "Own a full set of top-tier tools"), "Botany": ("Exploration", "Water the fairy tree back to life"),
    "Scholarship": ("Crafting", "Upgrade an item with a stone tablet"), "Carnivory": ("Challenge", "Reach Day 99 eating only meat"),
    "Vegetarian": ("Challenge", "Reach Day 99 without eating meat"), "Self-Preservation": ("Challenge", "Reach Day 99 rescuing no kids"),
    "Mastery": ("Challenge", "Max fire, bench, kids and pelts before 99"), "Swiftness": ("Challenge", "Reach Day 99 in under 90 minutes"),
    "Durability": ("Challenge", "Reach Day 99 without a single death"), "Humiliation": ("Secret", "Do a secret action"),
    "Teamwork": ("Teamwork", "Reach Day 99 in a team of five"), "Dream Team": ("Teamwork", "Five players, no deaths, under 90 minutes"),
    "Determined I": ("Survival", "Survive 250 days"), "Determined II": ("Survival", "Survive 500 days"),
    "☣†Ψ§∞☠‡Ω@": ("Secret", "A hidden badge with no description"), "Pathfinding": ("Event", "Escape the Hedge Maze alive"),
    "Second Helping": ("Event", "Cook 5 Thanksgiving dishes"), "Poultry Farming": ("Event", "Cook all 10 Thanksgiving dishes"),
    "Roasting": ("Event", "Cook a perfect turkey for the group"),
}


def badge_name(n_):
    return n_.title() if n_.startswith("survive") else n_


def badges_faq(bs):
    rare = sorted(bs, key=lambda b: b["awarded"])[0]
    return [
        ("How many badges are in 99 Nights in the Forest?", f"Roblox lists {len(bs)} badges for the game as of {CH}, from Survive 10 Days up to event badges added for Thanksgiving 2026."),
        ("What is the rarest badge?", f"By total times earned, {badge_name(rare['n'])} is the rarest at about {rare['awarded']:,}. Dream Team needs five players to reach Day 99 in under 90 minutes with no deaths."),
        ("Do badges give Diamonds?", "Yes. Earning a badge for the first time pays out Diamonds, which makes badges one of the best free sources of the currency."),
        ("How do you get the Swiftness badge?", "Reach Day 99 in under 90 minutes. Sleeping in beds with a full team and rescuing all four kids early speeds days up the most."),
        ("What is the secret badge?", "Humiliation asks for a secret action, and a second badge with a scrambled symbol name has no description at all. Roblox does not explain either one."),
    ]


def badges_body():
    d = D(); bs = d["badges"]
    groups = list(dict.fromkeys(["Survival"] + [BADGE_HOW.get(b["n"], ("Survival",))[0] for b in bs])); col = colors(groups)
    rows = []
    for b in bs:
        nm = badge_name(b["n"]); g, how = BADGE_HOW.get(b["n"], ("Survival", f"Reach Day {re.sub(r'[^0-9]', '', b['n'])} in one run"))
        star = f'{b["stars_fd"]:.1f}' if b["fd"] and b["ign"] and b["stars_fd"] is not None and b["stars_fd"] == b["stars_ign"] else "—"
        ic = f'<img src="{A}badges/badge-{b["id"]}.webp" alt="{esc(nm)} badge icon" width="48" height="48" loading="lazy" decoding="async">' if os.path.exists(os.path.join(HERE, "..", A, "badges", f"badge-{b['id']}.webp")) else ""
        rows.append(f'<tr id="{slug(nm) or "secret"}" data-grp="{esc(g)}" data-name="{esc(nm.lower())}" data-rare="{-b["awarded"]}">'
                    f'<th scope="row"><span class="sfa-nm"><span class="sfa-th sfa-th-real" style="--rar:{col[g]}">{ic}</span><span>{esc(nm)}</span></span></th>'
                    f'<td><span class="sfa-rar" style="--rar:{col[g]}"><i></i>{esc(g)}</span></td><td>{esc(how)}</td>'
                    f'<td data-sort="{b["awarded"]}">{b["awarded"]:,}</td><td data-sort="{b["day"]}">{b["day"]:,}</td><td>{star}</td><td>{b["created"]}</td></tr>')
    tb = table("badge-table", f"All {len(bs)} 99 Nights in the Forest badges with official earn counts (checked {CH})", ["Badge", "Group", "How to earn (our words)", "Times earned", "Earned past day", "Difficulty", "Added"], rows)
    bar = filter_bar("badge-table", [(g, col[g]) for g in groups], [], "Search a badge, e.g. Swiftness", "badges", sorts=[("rare", "Rarest first"), ("name", "Name A to Z")])
    easy = [badge_name(b["n"]) for b in sorted(bs, key=lambda b: -b["awarded"])[:6]]
    hard = [badge_name(b["n"]) for b in sorted(bs, key=lambda b: b["awarded"])[:6]]
    lead = (f"Roblox lists {len(bs)} badges for 99 Nights in the Forest. This page shows every one with its official icon, how many players have earned it overall and in the past day, and the date it was added, all read from Roblox's badge list on {CH}. "
            "The difficulty column only shows a star rating where the Fandom wiki and IGN agree. The how-to text is our own short summary of each requirement.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="table-h">All Badges</h2>
<p>Filter by group, search a name, or pick "Rarest first" to sort by total times earned. The past-day column shows which badges players are chasing right now.</p>
{bar}
{tb}
<h2 id="easy-h">Easiest and Rarest Badges</h2>
<p>The most-earned badges are the ones most runs pick up on the way: {esc(", ".join(easy))}. Grab these in your first few runs for quick Diamonds.</p>
<p>The least-earned badges are {esc(", ".join(hard))}. Most of them need a full team, a perfect run or many days of daily quests, so treat them as long-term goals.</p>
<h2 id="tips-h">Badge Hunting Tips</h2>
<ul>
<li><strong>Stack goals in one run.</strong> Firemaking, Crafting, Hunting and Orienteering all come from the same long run; aim for Mastery by doing them before Day 99.</li>
<li><strong>Challenge badges conflict.</strong> Vegetarian and Carnivory need opposite diets, and Self-Preservation means leaving the kids alone, which rules out Orienteering in that run.</li>
<li><strong>Speed badges need a team.</strong> Swiftness and Dream Team depend on sleeping through nights with full beds; see the <a href="{SOLO}">solo vs team guide</a>.</li>
<li><strong>Event badges are time-limited.</strong> Pathfinding and the Thanksgiving badges came with events; check the <a href="{UPD}">updates timeline</a>.</li>
</ul>
{left_out(["Diamond rewards per badge: only the Fandom wiki lists them.",
           f"Star ratings for {sum(1 for b in bs if not (b['fd'] and b['ign'] and b['stars_fd'] == b['stars_ign']))} badges where the two fan sources disagree or only one rates them.",
           "The trigger for the secret badges, which no source we trust confirms."])}
<p class="small wiki-credit">Badge icons and counts come from Roblox's public badge list. Badge art © {esc(DEV)}.</p>
{src_list(['rbxb', 'fdbdg', 'ignbdg', 'fd'])}
{related([DIA, NIGHT, KIDS, UPD, HUB])}
{faq_block("99 Nights Badges FAQ", badges_faq(bs))}"""
    return wrap(BDG, hero("99 Nights <b>Badges</b>", f"All {len(bs)} badges with official icons, earn counts and our tips, sortable by rarity.", [(DIA, "Diamonds"), (NIGHT, "Night guide"), (UPD, "Updates")], "fort"), inner)


# ======================= UPDATES =======================
def updates_faq(ev):
    return [
        ("When did 99 Nights in the Forest come out?", "Roblox lists the experience as created on March 4, 2025. Its official event list starts with the Furniture Update in July 2025."),
        ("How often does 99 Nights in the Forest update?", "Usually every one or two weeks, and most updates go live on a Saturday (UTC)."),
        ("What was the biggest update?", "The biome updates changed the most: the Snow Biome in August 2025, the Volcanic Biome in September 2025 and the Jungle Biome in February 2026."),
        ("When did Hard Mode come out?", "Hard Mode arrived on January 24, 2026, with the update called The Forest is Angry."),
        ("What is the next update?", "Roblox's event list shows Thanksgiving ending on December 5, 2026 and a Christmas event teased for December 12, 2026."),
    ]


def _et(t):
    return t if not t.isupper() else t.title()


def updates_body():
    d = D(); ev = [e for e in d["events"] if e.get("bx") or e.get("fd")]
    up = [e for e in d["events"] if e["d"] > CHECKED]
    years = sorted({e["d"][:4] for e in ev})
    rows = []
    for e in sorted(ev, key=lambda e: e["d"], reverse=True):
        ic = f'<img src="{A}events/event-{e["img"]}.webp" alt="{esc(_et(e["t"]))} event art" width="96" height="54" loading="lazy" decoding="async" class="sfa-ev">' if e.get("img") and os.path.exists(os.path.join(HERE, "..", A, "events", f"event-{e['img']}.webp")) else ""
        rows.append(f'<tr data-grp="{e["d"][:4]}" data-name="{esc(_et(e["t"]).lower())}"><td data-sort="{e["d"]}">{e["d"]}</td>'
                    f'<th scope="row"><span class="sfa-nm">{ic}<span>{esc(_et(e["t"]))}</span></span></th><td>{esc(short(e["sub"], 6))}</td></tr>')
    tb = table("upd-table", f"99 Nights in the Forest update timeline from Roblox's event list (checked {CH})", ["Date", "Update", "Tagline"], rows)
    bar = filter_bar("upd-table", [(y, "#ffb020") for y in years], [], "Search an update, e.g. Jungle", "updates")
    upl = "".join(f"<li><strong>{esc(_et(e['t']))}</strong>, listed for {e['d']}.</li>" for e in up)
    lead = (f"99 Nights in the Forest updates almost every week. This timeline lists {len(ev)} updates and events from Roblox's official event list, newest first, each with its official art. "
            "We only include an entry when Bloxodes or the Fandom update log records the same update on the same date. Taglines are trimmed from the official listing.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="next-h">Coming Next</h2>
<p>These entries appear only on Roblox's official event list so far, so dates may still move:</p>
<ul>{upl}</ul>
<h2 id="eras-h">The Big Updates at a Glance</h2>
<ul>
<li><strong>Summer 2025:</strong> furniture, the workshop, the Cultist Stronghold and the Snow Biome, followed by the Owl.</li>
<li><strong>Autumn 2025:</strong> the Volcanic Biome, the Ram and the Cultist King, plus taming.</li>
<li><strong>Winter 2025–26:</strong> new classes, the Christmas event, the Fairy mini biome, the caverns and Hard Mode.</li>
<li><strong>2026:</strong> the Jungle Biome and the Cat, the Bee mini biome, a biome refresh and Thanksgiving cooking.</li>
</ul>
<h2 id="table-h">Full Update Timeline</h2>
<p>Filter by year or search a name. Dates are when each update went live, in UTC.</p>
{bar}
{tb}
<h2 id="track-h">How to Keep Up</h2>
<p>New updates usually bring codes, so check our <a href="{CODES}">codes page</a> after each one. New classes go straight onto the <a href="{CLS}">classes page</a>, and new badges onto the <a href="{BDG}">badges page</a>.</p>
{left_out(["The Hollow Event (October 2026), which only Roblox's list shows; no second source dates it.",
           "Patch-note details for each update, which change after release."])}
<p class="small wiki-credit">Event art comes from Roblox's official event list. © {esc(DEV)}.</p>
{src_list(['rbxe', 'bxev', 'fdupd'])}
{related([BDG, CLS, MAP, CODES, HUB])}
{faq_block("99 Nights Updates FAQ", updates_faq(ev))}"""
    return wrap(UPD, hero("99 Nights <b>Updates & Events</b>", f"Every update since the Furniture Update, {len(ev)} in all, with official art and dates checked against a second source.", [(CODES, "Codes"), (CLS, "Classes"), (BDG, "Badges")], "night"), inner)


# ======================= NIGHT BY NIGHT =======================
def night_faq():
    return [
        ("Does the Deer attack on the first night?", "No. It shows up near camp on Night 1 but does not attack, so use that night to explore and gather."),
        ("When do cultists first attack?", "The first cultist raid comes on Night 4. Later raids are bigger and add crossbow cultists."),
        ("When does the Pelt Trader come?", "He first arrives on Day 2 and comes back every few days after that, asking for a bunny foot first and a wolf pelt next."),
        ("How do you get to Day 99 faster?", "Rescue all four missing kids and build all four beds. Each one adds a day per night, up to nine days per night."),
        ("What happens after Day 99?", "The run keeps going. Roblox's badge list has badges for surviving 100, 250 and 500 days."),
    ]


def night_body():
    d = D(); cr = {x["n"]: x for x in d["crafting"]}
    def m(nm):
        return mats_fmt(cr[nm]["mats"]) if nm in cr else "—"
    phases = [("Day 1", "Chop, feed fire, craft Map", "Low"), ("Night 1", "Explore; the Deer won't attack", "Low"),
              ("Day 2", "Pelt Trader; bench Tier 2", "Medium"), ("Days 3–4", "Bench Tier 3, traps, bandages", "Medium"),
              ("Night 4", "First cultist raid", "High"), ("Day 5+", "Owl, Ram or Cat may wake", "High"),
              ("Days 6–20", "Workshop, kids, beds, Tier 4 bench", "High"), ("Day 20+", "Tier 5 bench, max fire", "Medium"),
              ("Day 99+", "Badges and endless survival", "Varies")]
    pc = {"Low": "#5fd36a", "Medium": "#ffb020", "High": "#ff5a5a", "Varies": "#8d8f93"}
    rows = [f'<tr><th scope="row">{a}</th><td>{esc(b)}</td><td><span class="sfa-rar" style="--rar:{pc[c]}"><i></i>{c}</span></td></tr>' for a, b, c in phases]
    tb = table(None, "99 Nights in the Forest run plan at a glance", ["When", "Main goals", "Danger"], rows, sortable=False)
    lead = ("This is a day-by-day plan for a full run of 99 Nights in the Forest, from the first log to Day 99 and beyond. "
            "It follows the fixed beats that two or more sources agree on: the quiet first night, the Pelt Trader on Day 2, the first cultist raid on Night 4 and the new monsters from Day 5. "
            "Use the table as a checklist, then read each stage for what to build and what to avoid.")
    inner = f"""<p class="lead">{lead}</p>
{tb}
<h2 id="d1-h">Day 1: Fire, Wood and the Map</h2>
<p>You start beside the campfire and the crafting bench with nothing but an old axe. Chop the trees closest to camp and drop the logs on the fire straight away. The first campfire level comes quickly and pushes the fog back, which opens more of the map to loot.</p>
<p>Once the fire has moved up, cut the rest of the nearby trees and feed the logs into the bench's grinder to bank Wood. Your first craft should be the Map ({m('Map')}), which shows cabins and chests. Then add the Tier 2 bench upgrade ({m('Crafting Bench 2')}) as soon as you find any scrap. Metal junk such as bolts, sheet metal and broken radios grinds into Scrap.</p>
<h2 id="n1-h">Night 1: The Free Night</h2>
<p>The Deer appears on the first night and walks up to camp, but it will not attack. That makes Night 1 the safest exploring time you will get all run. Head out, open every chest you pass, grab scrap and fuel, and kill a few bunnies and wolves for the Pelt Trader.</p>
<h2 id="d2-h">Day 2: The Pelt Trader and the Deer Wakes</h2>
<p>The Pelt Trader arrives on Day 2. He wants a bunny foot first, then a wolf pelt, and pays with upgrades such as a better sack or axe. Both drops are random, so hunt a few animals of each kind.</p>
<p>From the second night on, the Deer can hunt you. Be back in the campfire's light at dusk or carry a flashlight; its beam stuns the Deer long enough to escape. The Tier 2 bench unlocks the Compass ({m('Compass')}), the Sun Dial ({m('Sun Dial')}), Bear Traps and the second bed, the Regular Bed ({m('Regular Bed')}).</p>
<h2 id="d34-h">Days 3–4: Get Ready for Cultists</h2>
<p>Push the bench to Tier 3 ({m('Crafting Bench 3')}) for the Crock Pot, the Biofuel Processor, Torches and the Good Bed. Set Bear Traps where cultists will walk in, and keep bandages for yourself and your team. The <a href="{CRF}">crafting page</a> has every recipe.</p>
<h2 id="n4-h">Night 4: The First Raid</h2>
<p>Cultists hit your camp on the fourth night. The first wave only swings melee weapons, so a decent axe or spear and a few traps handle it. Raids keep coming after that and grow, adding crossbow cultists, so always kill the archers first. Cultists drop Cultist Gems, and you need two for the Tier 4 bench ({m('Crafting Bench Tier 4')}).</p>
<h2 id="d5-h">Day 5 Onward: New Monsters</h2>
<p>From Day 5 the Owl, the Ram or the Cat can wake and take over the night from the Deer. Treat them like the Deer: stay in the light and keep your flashlight charged. Our <a href="{MOBS}">mobs page</a> covers each one.</p>
<h2 id="mid-h">Days 6–20: Workshop, Kids and Beds</h2>
<p>This is where runs are won. Find the Tool Workshop, the big stone building marked with an anvil. Clear its cultists, then put the three anvil pieces together to craft a Hammer, Bandages and a random extra such as a Chainsaw.</p>
<p>Rescue the missing kids as each cave appears, and build every bed. Each rescued child and each bed adds one day per night, so with all eight the counter jumps nine days at a time. The Giant Bed ({m('Giant Bed')}) needs the Tier 4 bench. See the <a href="{KIDS}">missing kids guide</a>.</p>
<h2 id="late-h">Day 20 and Later: Tier 5 and a Max Fire</h2>
<p>A Gem of the Forest takes the bench to Tier 5 ({m('Crafting Bench Tier 5')}). That tier offers the Respawn Capsule, the Temporal Accelerometer, which skips the next night once charged, and the Weather Machine, each costing {m('Respawn Capsule')}. Keep feeding the fire until it reaches level 6 and the whole map is revealed; the <a href="{FIRE}">campfire page</a> explains the fuel.</p>
<h2 id="end-h">Day 99 and Beyond</h2>
<p>Reaching Day 99 is the big goal, and doing it fast earns Swiftness (under 90 minutes). The run does not have to stop there: badges go up to 500 days. Our <a href="{BDG}">badges page</a> lists every target.</p>
{video('night', "Bucket's long guide plays through a full run and shows most of the stages above.")}
{left_out(["Exact day and night lengths in minutes, which only the Fandom wiki gives.", "Weather start days (rain and storms), which only one source dates.", "Raid timing after the first night, which sources describe differently."])}
{src_list(['fddays', 'igntips', 'fddeer', 'fdraid', 'ignws', 'bxcr', 'rbxb'])}
{related([GUIDE, SOLO, CRF, KIDS, HUB])}
{faq_block("99 Nights Survival FAQ", night_faq())}"""
    return wrap(NIGHT, hero("99 Nights <b>Night-by-Night Guide</b>", "A full run plan from Day 1 to Day 99 and beyond: what to build, when cultists attack and how to speed up the day counter.", [(GUIDE, "Beginner guide"), (SOLO, "Solo vs team"), (CRF, "Crafting")], "night"), inner)


# ======================= SOLO VS TEAM =======================
def solo_faq():
    return [
        ("Can you play 99 Nights in the Forest solo?", "Yes. Every objective can be done alone, though raids, rescues and fuel all take longer without help."),
        ("What is the best solo class?", "Classes that help you survive alone, such as Berserker (auto-revive once), Brute (damage shield) and Camper (less hunger drain), are popular choices."),
        ("What is the best team class?", "Medic revives five times faster, Support bonds with one teammate and absorbs some of their damage, and Cook makes food go further."),
        ("How many players can play together?", "Roblox lists servers of up to 25 players. The team badges, Teamwork and Dream Team, are built around five-player groups."),
        ("How do you revive a teammate?", "Use a bandage or medkit on them. Doing it the first time earns the First Aid badge."),
    ]


def solo_body():
    d = D(); cl = {c["n"]: c for c in d["classes"]}
    def perk(nm):
        return esc(short(cl[nm]["perks"][0][0], 8)) if nm in cl and cl[nm]["perks"] else "—"
    def pr(nm):
        return f'{cl[nm]["price"]:.0f}' if nm in cl else "—"
    solo = ["Berserker", "Brute", "Camper", "Scavenger", "Base Defender", "Lumberjack"]
    team = ["Medic", "Support", "Cook", "Hunter", "Ranger", "Blacksmith"]
    def rows(lst):
        return [f'<tr><th scope="row"><a href="{CLS}#{slug(n_)}">{esc(n_)}</a></th><td>{pr(n_)}</td><td>{perk(n_)}</td></tr>' for n_ in lst]
    st = table(None, "Classes that suit solo players (level 1 perk)", ["Class", "Diamonds", "Level 1 perk"], rows(solo), sortable=False)
    tt = table(None, "Classes that suit teams (level 1 perk)", ["Class", "Diamonds", "Level 1 perk"], rows(team), sortable=False)
    lead = ("99 Nights in the Forest plays very differently alone and in a group. Solo, you do every job yourself and nobody can pick you up. In a team you can split the work, but you also have to keep each other alive. "
            "This guide compares the two, picks classes for each and gives a role split for groups, using class perks that our sources agree on.")
    inner = f"""<p class="lead">{lead}</p>
<h2 id="cmp-h">Solo vs Team at a Glance</h2>
<div class="table-wrap"><table class="sfa-table"><caption>How solo and team runs compare</caption><thead><tr><th scope="col">Area</th><th scope="col">Solo</th><th scope="col">Team</th></tr></thead><tbody>
<tr><th scope="row">Revives</th><td>None unless your class has one</td><td>Teammates revive with bandages</td></tr>
<tr><th scope="row">Fuel and wood</th><td>One person gathers everything</td><td>Split between gatherers</td></tr>
<tr><th scope="row">Raids</th><td>Traps and choke points matter more</td><td>Shooters cover the archers</td></tr>
<tr><th scope="row">Kids</th><td>Wait for a ranged weapon</td><td>Group rescues are faster</td></tr>
<tr><th scope="row">Badges</th><td>Most are possible</td><td>Teamwork and Dream Team need five</td></tr>
</tbody></table></div>
<h2 id="solo-h">Playing Solo</h2>
<p>The biggest solo danger is that a single mistake ends the run, because nobody can revive you. Play it safe: be in the light before dusk, carry a flashlight and at least one bandage, and never start a rescue at night.</p>
<p>Defend smart rather than hard. Bear Traps from the Tier 2 bench and the Base Defender's blueprints let raids hurt themselves while you stay back. Log walls are unlimited but cost a lot of wood, which is precious when you are the only one chopping.</p>
<p>Spend your early Diamonds on a class that covers the missing teammate. Berserker comes back once after its first death, Brute carries a shield that cuts damage, and Camper slows hunger so you spend less time cooking.</p>
{st}
<h2 id="team-h">Playing in a Team</h2>
<p>A team's strength is splitting jobs. One player feeds the fire and grinds wood, one hunts for pelts and meat, and the others loot and push toward the next cave. Agree on who builds what so you do not waste scrap on two of the same item, and pool Cultist Gems for the bench.</p>
<p>Keep a bandage on everyone. A downed teammate can be revived with a bandage or medkit, and a Medic does it five times faster. Rescue the kids as a group: the guards hit hard, and spreading the damage keeps everyone up.</p>
<p>Beds matter more in teams too. Every bed and rescued kid speeds up the day counter for the whole server, so get all four of each built early.</p>
{tt}
<h2 id="roles-h">A Simple Five-Player Role Split</h2>
<ol>
<li><strong>Fire keeper:</strong> fuel, wood and crafting at camp (Lumberjack or Blacksmith).</li>
<li><strong>Hunter:</strong> pelts for the trader and meat for the pot (Hunter).</li>
<li><strong>Medic:</strong> keeps bandages and revives (Medic or Support).</li>
<li><strong>Shooter:</strong> guns for raids and caves (Ranger).</li>
<li><strong>Cook or scout:</strong> stew and farming, or chests and map (Cook or Scavenger).</li>
</ol>
{video('solo', "DV Plays shows a full solo run and how to handle raids and rescues alone.")}
{left_out(["Fuel needs by group size, which only one source estimates.", "Exact revive timings, which sources give differently."])}
{src_list(['fdcls', 'igncls', 'igntips', 'bxc', 'rbx', 'rbxb'])}
{related([CLS, NIGHT, GUIDE, KIDS, HUB])}
{faq_block("99 Nights Solo & Team FAQ", solo_faq())}"""
    return wrap(SOLO, hero("99 Nights <b>Solo vs Team</b>", "How to survive alone, how to split jobs in a group, and the classes that suit each style.", [(CLS, "Classes"), (NIGHT, "Night guide"), (GUIDE, "Beginner guide")], "fort"), inner)


# ======================= FAQ PAGE =======================
def general_faq():
    g = D()["game"]
    return [
        ("What is 99 Nights in the Forest?", f"A Roblox survival game by {DEV}. You keep a campfire burning, craft gear, fight cultists and hide from the Deer while trying to rescue four missing kids and reach Day 99."),
        ("Is 99 Nights in the Forest free?", "Yes. It is free to play on Roblox, with optional Robux purchases for Diamonds, revives and a cosmetic game pass."),
        ("Who made 99 Nights in the Forest?", f"The verified Roblox group {DEV}. Roblox lists the experience as created on March 4, 2025."),
        ("How popular is 99 Nights in the Forest?", f"On {CH} Roblox showed about {g['visits'] / 1e9:.1f} billion visits and {g['favoritedCount'] / 1e6:.1f} million favourites, with {g['playing']:,} people playing at that moment."),
        ("Can you kill the Deer?", "No. Weapons do nothing to it. A flashlight stuns it for a moment, and it stays out of the campfire's light unless the fire goes out."),
        ("Is there a Hard Mode?", "Yes. Hard Mode arrived on January 24, 2026 in the update called The Forest is Angry."),
    ]


def faq_groups():
    return [
        ("The Game", [
            ("What is 99 Nights in the Forest?", "It is a survival-horror Roblox experience by Grandma's Favourite Games centered on tending a campfire, crafting tools, surviving cultist raids and the Deer, rescuing four missing kids, and reaching Day 99."),
            ("Is 99 Nights in the Forest free?", "Yes—playing is free on Roblox, with optional Robux store offers for Diamonds, revives, and a cosmetic game pass."),
            ("Who made 99 Nights in the Forest?", "The verified Roblox studio Grandma's Favourite Games created the experience on March 4, 2025."),
            ("How popular is 99 Nights in the Forest?", "As of December 4, 2026, Roblox listed roughly 30.8 billion visits, 10.5 million favorites, and 148,861 concurrent players."),
            ("Can you kill the Deer?", "No—weapons cannot harm the Deer. Flash a light to stun it briefly and stay inside the lit campfire boundary."),
            ("Is there a Hard Mode?", "Yes—Hard Mode launched on January 24, 2026 alongside The Forest is Angry update."),
        ], HUB),
        ("Classes", [
            ("How many classes does 99 Nights in the Forest have?", "Our tracker covers 49 classes total: 39 permanent Diamond-shop options, 9 seasonal event classes, and 1 retired class."),
            ("What is the cheapest class?", "Camper and Escape Artist sit at 10 Diamonds each—handy starter picks while you save up for a dedicated role class."),
            ("What is the most expensive class?", "Eight permanent classes share the 600-Diamond cap, whereas event classes are bought with Candy, Candy Canes, or Eggs."),
        ], CLS),
        ("Survival", [
            ("Does the Deer attack on the first night?", "No—it appears near camp on Night 1 without attacking, giving you a safe window to scout and gather resources."),
            ("When do cultists first attack?", "Cultist raids begin on Night 4 and scale up on later nights with heavier waves and crossbow cultists."),
            ("When does the Pelt Trader come?", "The Pelt Trader first visits on Day 2 and returns every few days, requesting a bunny foot first and a wolf pelt next."),
            ("How do you get to Day 99 faster?", "Save all four missing kids and build all four beds—each adds +1 day per night, accelerating runs up to nine days per night."),
        ], NIGHT),
        ("Campfire", [
            ("How many levels does the campfire have?", "Six upgrade tiers: each level expands both your safe zone and playable map area until Level 6 uncovers the entire map."),
            ("What happens if the campfire goes out?", "Your camp loses its safe zone and the Deer can enter freely until the fire is relit, so refuel before dusk."),
            ("What is the best fuel?", "Use Logs for routine upkeep and hold Coal, Fuel Canisters, Oil Barrels, and Biofuel for quick level pushes or emergencies."),
        ], FIRE),
        ("Crafting", [
            ("How do you upgrade the crafting bench?", "Upgrade right from the bench menu: Tier 2 needs 5 Wood and 1 Scrap, Tier 3 needs 15 Wood and 10 Scrap, Tier 4 adds 2 Cultist Gems, and Tier 5 requires a Gem of the Forest."),
            ("How much does it cost to max the crafting bench?", "Reaching Tier 5 from Tier 1 totals 100 Wood, 81 Scrap, 2 Cultist Gems, and 1 Gem of the Forest."),
            ("How do you get wood and scrap for crafting?", "Feed logs, chairs, and scavenged junk like bolts, radios, and old engines into the bench-side grinder—heavier junk yields extra scrap."),
        ], CRF),
        ("Mobs", [
            ("Can you kill the Deer in 99 Nights in the Forest?", "No—the Deer is invincible. Stun it with a flashlight beam or retreat inside the campfire's light."),
            ("When do the Owl, the Ram and the Cat appear?", "Starting on Day 5, one of those creatures can awaken on a given night and replace the Deer as the active hunter."),
            ("When do cultists attack?", "Expect the opening cultist assault on Night 4, followed by larger raids featuring crossbow-armed enemies."),
        ], MOBS),
        ("Missing Kids", [
            ("How many missing kids are there in 99 Nights in the Forest?", "Four kids—Dino Kid, Kraken Kid, Squid Kid, and Koala Kid—each held inside a key-locked cave."),
            ("Where are the missing kids?", "Their caves unlock as your campfire expands the map, beginning with Dino Kid around fire level 2 and ending with Koala Kid at level 6."),
            ("How do you open the kids' caves?", "Defeat the collared animals guarding each cave entrance to drop its matching red, blue, yellow, or grey key."),
        ], KIDS),
        ("Diamonds", [
            ("How do you get free Diamonds in 99 Nights in the Forest?", "Unlock badges for the first time, finish daily quests, loot the Cultist Stronghold Diamond Chest, and redeem active codes."),
            ("How much do Diamonds cost in Robux?", "Roblox store packs run 99 Robux for 20 Diamonds, 400 for 100, 900 for 250, and 2,500 for 700."),
            ("What should you spend Diamonds on?", "Prioritize unlocking a class that matches your playstyle before spending Diamonds on flames or rerolls."),
        ], DIA),
        ("Badges", [
            ("How many badges are in 99 Nights in the Forest?", "As of December 4, 2026, Roblox displayed 55 badges spanning Survive 10 Days through Thanksgiving 2026 event awards."),
            ("What is the rarest badge?", "Dream Team has the fewest completions (roughly 31,030), requiring a five-player squad to hit Day 99 in under 90 minutes with zero deaths."),
            ("Do badges give Diamonds?", "Yes—first-time badge completions award Diamonds, making badge hunting a reliable free source."),
        ], BDG),
    ]

def faq_all():
    return [qa for _, f, _ in faq_groups() for qa in f]


def faq_body():
    gs = faq_groups(); total = sum(len(f) for _, f, _ in gs)
    sec = "".join(f'<h2 id="{slug(t)}-h">{esc(t)}</h2>{faq_html(f)}<p class="small">More in our <a href="{p}">{esc(NAMES[p])} page</a>.</p>' for t, f, p in gs)
    lead = (f"Quick answers to the {total} questions players ask most about 99 Nights in the Forest, grouped by topic. "
            "Every answer is a short summary of a full wiki page, so follow the link under each group when you want the tables, numbers and sources behind it.")
    inner = f"""<p class="lead">{lead}</p>
<nav class="small" aria-label="FAQ topics"><p>Jump to: {" · ".join(f'<a href="#{slug(t)}-h">{esc(t)}</a>' for t, _, _ in gs)}</p></nav>
<section class="faq" id="faq">{sec}</section>
<h2 id="more-h">Still Stuck?</h2>
<p>The <a href="{GUIDE}">beginner guide</a> covers your first run step by step, and the <a href="{NIGHT}">night-by-night guide</a> lays out the whole run. For free rewards, check the <a href="{CODES}">codes page</a>.</p>
{src_list(['fd', 'bx', 'ign', 'rbx', 'rbxb', 'rbxe'])}
{related([NIGHT, CLS, KIDS, CODES, HUB])}"""
    return wrap(FAQP, hero("99 Nights <b>FAQ</b>", f"{total} quick answers about classes, the campfire, the Deer, the missing kids, Diamonds and badges.", [(NIGHT, "Night guide"), (CLS, "Classes"), (CODES, "Codes")], "campfire"), inner)


# ======================= HUB =======================
CARDS = [(CLS, "classes", "92024728400218"), (WPN, "weapons", "89539174971379"), (ITM, "items", "71367804037302"), (CRF, "crafting", "128498122588788"),
         (FIRE, "campfire", "139794104457513"), (FOOD, "food", "86845550559592"), (MOBS, "mobs", "128545204622069"), (KIDS, "kids", "111378265726415"),
         (MAP, "map", "76169622440733"), (DIA, "diamonds", "93673581229738"), (BDG, "badges", None), (UPD, "updates", "121744734095445"),
         (NIGHT, "night", None), (SOLO, "solo", None), (GUIDE, "guide", None), (CODES, "codes", None), (FAQP, "faq", "113605662801607")]


def counts():
    d = D()
    return {"classes": len(d["classes"]), "weapons": len(d["weapons"]), "items": len(d["tools"]) + len(d["armor"]) + len(d["materials"]), "crafting": len(d["crafting"]),
            "food": len(d["food"]), "mobs": len(d["entities"]), "locs": len(d["locations"]), "badges": len(d["badges"]),
            "updates": len([e for e in d["events"] if e.get("bx") or e.get("fd")]), "chests": len(d["chests"])}


def hub_faq():
    return general_faq()[:2] + [("What should a new player do first?", "Chop trees, feed the campfire, craft the Map and explore on Night 1 while the Deer is harmless. Our night-by-night guide covers the rest."),
                                ("What is the best class?", "For new players, cheap all-rounders such as Camper and Scavenger. Later, pick a class for your role; the classes page compares all of them."),
                                ("Are there codes for 99 Nights in the Forest?", "The developer posts codes at milestones and updates. Our codes page lists the current ones and how to redeem them.")]


def hub_body():
    d = D(); c = counts(); g = d["game"]
    sub = {"classes": f"{c['classes']} classes", "weapons": f"{c['weapons']} weapons", "items": f"{c['items']} tools, armour, materials", "crafting": f"{c['crafting']} recipes, 5 bench tiers",
           "campfire": "6 levels, fuel, flames", "food": f"{c['food']} foods and stews", "mobs": f"{c['mobs']} creatures, taming", "kids": "4 caves, keys, guards",
           "map": f"{c['locs']} places, {c['chests']} chests", "diamonds": "Free Diamonds, Robux prices", "badges": f"{c['badges']} official badges",
           "updates": f"{c['updates']} updates since 2025", "night": "Day 1 to Day 99", "solo": "Classes and roles", "guide": "First run basics", "codes": "Current codes", "faq": "Quick answers"}
    def card(p, k, ev):
        if ev and os.path.exists(os.path.join(HERE, "..", A, "events", f"event-{ev}.webp")):
            im = f'<img src="{_ver(A + "events/event-" + ev + ".webp")}" alt="" width="320" height="180" loading="lazy" decoding="async">'
        else:
            hb = {"badges": "fort", "night": "night", "solo": "fort"}.get(k, "campfire")
            im = f'<img src="{_ver(HERO[hb])}" alt="" width="768" height="432" loading="lazy" decoding="async">'
        return f'<article class="hc"><div class="hc-m" aria-hidden="true">{im}</div><div class="hc-b"><div class="hc-k"><span>{esc(sub[k])}</span></div><h3><a href="{p}">{esc(NAMES[p])}</a></h3></div></article>'
    cards = "".join(card(*x) for x in CARDS)
    stats = HK.stats([(f"{g['visits'] / 1e9:.1f}B", "visits"), (f"{g['favoritedCount'] / 1e6:.1f}M", "favourites"), (f"{g['playing']:,}", "playing at check"),
                      (str(c["classes"]), "classes"), (str(c["badges"]), "badges")])
    lede = (f"The complete 99 Nights in the Forest wiki: {c['classes']} classes, {c['weapons']} weapons, {c['crafting']} recipes, {c['mobs']} creatures, every badge and update, "
            "plus survival guides, with each fact checked against two sources.")
    links = [(CODES, "Codes"), (GUIDE, "Beginner guide"), (CLS, "Classes"), (NIGHT, "Night-by-night"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<section class="sx" aria-labelledby="about-h"><div class="sx-h"><h2 id="about-h">What Is 99 Nights in the Forest?</h2></div>
<p>99 Nights in the Forest is a Roblox survival game from {esc(DEV)}. You and your friends wake up at a campfire deep in a foggy forest. Four children have been taken, something with antlers is watching from the trees, and the goal is to stay alive for 99 nights. During the day you chop wood, loot cabins, hunt and craft. At night you retreat to the fire, because the Deer cannot be hurt and only the light keeps it away.</p>
<p>The game went up on Roblox in March 2025 and became one of the biggest experiences on the platform. On {CH} it showed {g['visits'] / 1e9:.1f} billion visits and {g['playing']:,} people playing at once. Updates land almost every week, adding biomes, monsters, classes and events, so this wiki tracks the official event list and both major fan databases to keep up.</p>
<img class="sfa-wide" src="{_ver(HERO['campfire'])}" alt="Official 99 Nights in the Forest artwork: the Deer looming over a campfire in the dark forest" width="768" height="432" loading="lazy" decoding="async">
<p class="small">Official game artwork © {esc(DEV)}, from the game's Roblox page.</p>
</section>
<section class="sx" aria-labelledby="cats-h"><div class="sx-h"><h2 id="cats-h">Browse the 99 Nights Wiki</h2></div>
<div class="hgrid">{cards}</div></section>
<section class="sx" aria-labelledby="loop-h"><div class="sx-h"><h2 id="loop-h">How a Run Works</h2></div>
<ol class="steps">
<li><strong>Feed the campfire.</strong> Every level pushes the fog back and opens more map. Level 6 reveals everything. See <a href="{FIRE}">campfire</a>.</li>
<li><strong>Upgrade the crafting bench.</strong> Wood and scrap go into the bench; five tiers unlock beds, traps, a Crock Pot and late-game machines. See <a href="{CRF}">crafting</a>.</li>
<li><strong>Survive the nights.</strong> The Deer hunts from the second night, cultists raid from the fourth and a second monster can wake from Day 5. See <a href="{NIGHT}">night by night</a>.</li>
<li><strong>Rescue the kids.</strong> Four locked caves, four coloured keys. Each rescue, like each bed, speeds up the day counter. See <a href="{KIDS}">missing kids</a>.</li>
<li><strong>Earn Diamonds between runs.</strong> Badges, quests and the Stronghold pay Diamonds for <a href="{CLS}">classes</a>, which change how you play.</li>
</ol></section>
<section class="sx" aria-labelledby="start-h"><div class="sx-h"><h2 id="start-h">Five Tips for Your First Run</h2></div>
<ul>
<li>Use the first night to explore; the Deer will not attack yet.</li>
<li>Get a bunny foot and a wolf pelt before the Pelt Trader arrives on Day 2.</li>
<li>Always carry a flashlight after dark. Its beam stuns the Deer.</li>
<li>Set traps before Night 4 and kill crossbow cultists first.</li>
<li>Build every bed you can; with all four kids home, days fly by nine at a time.</li>
</ul></section>
{video('hub', "Banana Blox runs through 43 quick tips that cover most of the systems on this wiki.")}
<h2 id="how-h">How We Build This Wiki</h2>
<p>Every number on these pages appears in at least two independent sources: Roblox's own APIs for badges, events, products and live stats, plus the Bloxodes database, the Fandom wiki and IGN's guide. When sources disagree we go with the majority and say so. When only one source has a fact, we leave it out and list it under "What We Left Out" on that page. All text is written by us.</p>
<p class="small wiki-credit">{IMG_CREDIT}</p>
{src_list(['rbx', 'bx', 'fd', 'ign', 'rbxb', 'rbxe', 'rbxp'])}
{faq_block("99 Nights in the Forest FAQ", hub_faq())}"""
    return f'{hero("99 Nights in the Forest <b>Wiki</b>", lede, links, "campfire")}\n<div class="wrap hub-page sfa-page">\n{subnav(HUB)}\n{stats}\n<article>\n{inner}\n</article>\n</div>'


CSS = r""".sfa-mini{width:28px;height:28px;object-fit:contain;border-radius:6px}.sfa-ev{width:72px;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:6px;flex:0 0 72px}
.n99-page .sfa-th-real img{object-fit:contain}#badge-table td:last-child,#upd-table td:first-child{white-space:nowrap}.sfa-wide{display:block;width:100%;max-width:768px;height:auto;border-radius:12px;border:1px solid var(--hl);margin:8px 0}
"""


# ======================= WRITE =======================
def _art(BASE, path, t, d, img, PERSON, ORG):
    return {"@context": "https://schema.org", "@type": "Article", "headline": t, "description": d, "image": [BASE + img], "datePublished": CHECKED, "dateModified": CHECKED,
            "author": PERSON, "publisher": ORG, "mainEntityOfPage": {"@type": "WebPage", "@id": BASE + path}, "about": game_ld()}


def _list(name, items, BASE=None):
    return {"@context": "https://schema.org", "@type": "ItemList", "name": name, "numberOfItems": len(items),
            "itemListElement": [dict({"@type": "ListItem", "position": i + 1, "name": x[0] if isinstance(x, tuple) else x}, **({"url": BASE + x[1]} if isinstance(x, tuple) and BASE else {})) for i, x in enumerate(items)]}


def specs():
    d = D(); c = counts(); prod = {p["Name"]: p["PriceInRobux"] for p in d["products"]}
    ev = [e for e in d["events"] if e.get("bx") or e.get("fd")]
    return [
        (CLS, "99 Nights Classes (2026): All Classes & Perks", f"All {c['classes']} 99 Nights in the Forest classes with Diamond prices, starting gear, perks for all three levels and how to level each one. Find your class.", "Classes", classes_body, [x["n"] for x in d["classes"]], classes_faq(d["classes"]), "fort", True, None),
        (WPN, "99 Nights Weapons (2026): Damage & How to Get", f"Every 99 Nights in the Forest weapon two sources agree on: {c['weapons']} melee, ranged and alien weapons with damage, ammo and where to find them. Gear up now.", "Weapons", weapons_body, [x["n"] for x in d["weapons"]], weapons_faq(d["weapons"]), "fort", True, None),
        (ITM, "99 Nights Items (2026): Tools, Armor & Materials", f"Every 99 Nights in the Forest tool, armor piece and material: {c['items']} items with what each does and where to find it, searchable and filterable. Find your item.", "Items", items_body, [x["n"] for x in d["tools"] + d["armor"] + d["materials"]], items_faq(d), "campfire", True, None),
        (CRF, "99 Nights Crafting (2026): All Recipes & Bench", f"All {c['crafting']} 99 Nights in the Forest crafting recipes by bench tier with Wood, Scrap and gem costs, plus the full bench upgrade path. Plan your build now.", "Crafting", crafting_body, [x["n"] for x in d["crafting"]], crafting_faq(), "fort", True, None),
        (FIRE, "99 Nights Campfire Guide: Levels, Fuel & Flames", "How the 99 Nights in the Forest campfire works: all six levels, what happens when it dies, the best fuel to burn and every flame you can add. Keep it burning.", "Campfire", campfire_body, [x["n"] for x in d["flames"]], fire_faq(), "campfire", False, None),
        (FOOD, "99 Nights Food (2026): Hunger, Cooking & Stews", f"Every 99 Nights in the Forest food: {c['food']} items with hunger restored, how to cook and season meat, Crock Pot stews and farming seeds. Never go hungry again!", "Food", food_body, [x["n"] for x in d["food"]], food_faq(), "campfire", True, None),
        (MOBS, "99 Nights Mobs & Bosses (2026): Deer, Owl & More", f"All {c['mobs']} creatures in 99 Nights in the Forest: the Deer, Owl, Ram, Bat and Cat, cultists, bosses, animals and every tameable pet. Know your enemy.", "Mobs", mobs_body, [x["n"] for x in d["entities"]], mobs_faq(), "night", True, None),
        (KIDS, "99 Nights Missing Kids: All 4 Locations & Keys", "Where to find all four missing kids in 99 Nights in the Forest: which key opens each cave, what guards it, when it shows up and why rescues help. Save them.", "Missing kids", kids_body, ["Dino Kid", "Kraken Kid", "Squid Kid", "Koala Kid"], kids_faq(), "night", False, None),
        (MAP, "99 Nights Map (2026): Biomes, Places & Chests", f"The 99 Nights in the Forest map: every biome, {c['locs']} locations with loot, {c['chests']} chest types and all cavern blessings, filterable by biome. Explore smarter.", "Map", map_body, [x["n"] for x in d["locations"]], map_faq(), "night", True, None),
        (DIA, "99 Nights Diamonds: Free Gems, Shop & Prices", "How to get free Diamonds in 99 Nights in the Forest, what to spend them on, and every Robux product and game pass with official prices. Spend your gems wisely.", "Diamonds & shop", diamonds_body, [p["Name"] for p in d["products"]], dia_faq(prod), "campfire", False, None),
        (BDG, "99 Nights Badges (2026): All Badges & How to Get", f"All {c['badges']} 99 Nights in the Forest badges with official icons, how to earn each one, total and daily earn counts and difficulty, sorted by rarity. Collect them.", "Badges", badges_body, [badge_name(b["n"]) for b in d["badges"]], badges_faq(d["badges"]), "fort", True, None),
        (UPD, "99 Nights Updates & Events: Full Timeline", f"Every 99 Nights in the Forest update and event since July 2025: {c['updates']} entries with official art and dates, plus what is coming next. See what changed.", "Updates", updates_body, [_et(e["t"]) for e in ev], updates_faq(ev), "night", True, None),
        (NIGHT, "99 Nights Night-by-Night Survival Guide", "A full 99 Nights in the Forest run plan: what to do on Day 1, the free first night, the Pelt Trader, the Night 4 raid, kids, beds and Day 99. Survive them all.", "Night by night", night_body, [p for p in ("Day 1", "Night 1", "Day 2", "Days 3-4", "Night 4", "Day 5+", "Days 6-20", "Day 20+", "Day 99+")], night_faq(), "night", False, "night"),
        (SOLO, "99 Nights Solo vs Team Guide: Classes & Roles", "How to play 99 Nights in the Forest solo or in a team: the best classes for each, a five-player role split, revives, raids and rescues. Pick your strategy now.", "Solo vs team", solo_body, ["Solo", "Team"], solo_faq(), "fort", False, "solo"),
        (FAQP, "99 Nights in the Forest FAQ: Quick Answers", "Quick answers to the most asked 99 Nights in the Forest questions: the Deer, classes, campfire, missing kids, Diamonds, badges and Hard Mode. Get answers now.", "FAQ", faq_body, [q for q, _ in faq_all()], faq_all(), "campfire", False, None),
    ]


def write_pages(page, write, BASE, ORG, PERSON):
    write(A + "wikifilter.js", __import__("fischwiki2lib").JS)
    js_tag = f'<script src="{_ver(A + "wikifilter.js")}" defer></script>'
    crumbs = [("Home", "index.html"), ("Games", "games.html"), (GAME, HUB)]
    paths, report = [], {}
    # hub
    t = "99 Nights in the Forest Wiki: Classes, Items & Guides"
    desc = "The full 99 Nights in the Forest wiki: every class, weapon, recipe, mob, badge and update, plus night-by-night and solo guides, all fact-checked. Start here."
    _check(t, desc, HUB)
    body = hub_body(); wc = _words(body)
    og = HERO["campfire"]
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": t, "description": desc, "url": BASE + HUB, "datePublished": CHECKED, "dateModified": CHECKED,
           "author": PERSON, "publisher": ORG, "about": game_ld(), "primaryImageOfPage": BASE + og},
          dict({"@context": "https://schema.org"}, **game_ld(), image=BASE + og, genre="Survival", description="A Roblox survival game: keep a campfire burning, craft, fight cultists and hide from the Deer while rescuing four missing kids and lasting 99 nights."),
          _list("99 Nights in the Forest wiki pages", [(NAMES[p], p) for p, _, _ in CARDS], BASE), video_ld("hub"), faq_ld(hub_faq())]
    h = page(HUB, t, desc, crumbs, body, active=HUB, og_type="website", image=BASE + _ver(og), image_alt="Official 99 Nights in the Forest artwork of the Deer over a campfire", ld=ld)
    write(HUB, h.replace("<body>", '<body class="home hubp sfa">', 1))
    paths.append(HUB); report[HUB] = wc
    print("99n", HUB, "T", len(t), "D", len(desc), "words", wc)
    for path, t, desc, crumb, fn, items, faq, hb, filt, vid in specs():
        _check(t, desc, path)
        body = fn(); wc = _words(body)
        img = HERO[hb]
        ld = [_art(BASE, path, t, desc, img, PERSON, ORG), _list(t.split(":")[0].split(" (")[0], items), faq_ld(faq)]
        if vid:
            ld.append(video_ld(vid))
        h = page(path, t, desc, crumbs + [(crumb, path)], body, active=HUB, og_type="article", image=BASE + _ver(img),
                 image_alt="Official 99 Nights in the Forest artwork from Roblox", ld=ld, robots=None if wc >= 250 else "noindex,follow")
        h = h.replace("<body>", '<body class="home hubp sfa">', 1)
        if filt:
            h = h.replace("</body>", js_tag + "</body>", 1)
        write(path, h)
        if wc >= 250:
            paths.append(path)
        report[path] = wc
        print("99n", path, "T", len(t), "D", len(desc), "words", wc)
    return paths, CHECKED, report
