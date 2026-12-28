"""Adopt Me! game wiki (December 6, 2026). Pet and egg data lives in adoptme/*.json and was cross-checked between the Adopt Me!
Fandom wiki and at least one of Gamersberg's Adopt Me wiki, the Adopt Me! Miraheze wiki, Bloxodes' Adopt Me database and the egg
pages of both wikis. Christmas 2026 facts were matched across the Fandom event page and named news guides. A fact is shown only
where two sources agree; otherwise it is left out or shown as a dash and listed in 'What we left out'. Prose is our own; there are
no trade values, odds or codes we could not source twice."""
import json, os, html, hashlib, re
import hubkit as HK
import adoptme_notes as AN

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKED, CH = "2026-12-06", "December 6, 2026"
GAME = "Adopt Me!"
DEV = "Uplift Games"
GAME_URL = "https://www.roblox.com/games/920587237/Adopt-Me"
HUB = "adopt-me-wiki.html"
PETS, EGGS, NEON, AGES, POT, TRADE, BUCKS, GUIDE, FAQP, XMAS = (
    "adopt-me-" + x + ".html" for x in ("pets", "eggs", "neon-pets", "pet-ages", "potions", "trading", "bucks", "beginner-guide", "faq",
                                        "christmas-update-2026"))
CODES = "adopt-me-codes.html"
A = "assets/adoptme/"
FDW = "https://adoptme.fandom.com/wiki/"
GBW = "https://www.gamersberg.com/adopt-me/wiki/"
BXW = "https://bloxodes.com/wiki/adopt-me/"
SRC = {
    "game": ("Adopt Me! on Roblox (official game page)", GAME_URL),
    "fd": ("Adopt Me! Wiki (Fandom)", FDW + "Adopt_Me!_Wiki"),
    "fdpets": ("Adopt Me! Wiki (Fandom): Pets", FDW + "Pets"),
    "fdneon": ("Adopt Me! Wiki (Fandom): Neon Pets", FDW + "Neon_Pets"),
    "fdmega": ("Adopt Me! Wiki (Fandom): Mega Neons", FDW + "Mega_Neons"),
    "fdpot": ("Adopt Me! Wiki (Fandom): Potions", FDW + "Potions"),
    "fdxp": ("Adopt Me! Wiki (Fandom): Age-Up / XP Potion", FDW + "XP_Potion"),
    "fdride": ("Adopt Me! Wiki (Fandom): Ride-A-Pet Potion", FDW + "Ride-A-Pet_Potion"),
    "fdfly": ("Adopt Me! Wiki (Fandom): Fly-A-Pet Potion", FDW + "Fly-A-Pet_Potion"),
    "fdbucks": ("Adopt Me! Wiki (Fandom): Bucks", FDW + "Bucks"),
    "fdjobs": ("Adopt Me! Wiki (Fandom): Jobs", FDW + "Jobs"),
    "fdtask": ("Adopt Me! Wiki (Fandom): Task Board", FDW + "Task_Board"),
    "fdstar": ("Adopt Me! Wiki (Fandom): Star Rewards", FDW + "Star_Rewards"),
    "fdtrade": ("Adopt Me! Wiki (Fandom): Trade System", FDW + "Trade_System"),
    "fdlic": ("Adopt Me! Wiki (Fandom): Trade License", FDW + "Trade_License"),
    "fdxmas": ("Adopt Me! Wiki (Fandom): Christmas Event (2026)", FDW + "Christmas_Event_(2026)"),
    "fdgb": ("Adopt Me! Wiki (Fandom): Gingerbread", FDW + "Gingerbread"),
    "fdeggs": ("Adopt Me! Wiki (Fandom): Eggs", FDW + "Eggs"),
    "gbpets": ("Gamersberg: Adopt Me pets", GBW + "pets"),
    "gbeggs": ("Gamersberg: Adopt Me eggs", GBW + "eggs"),
    "gbneon": ("Gamersberg: how Neon and Mega Neon work", GBW + "neon-pets"),
    "gbpot": ("Gamersberg: all Adopt Me potions", GBW + "potions"),
    "gbtrade": ("Gamersberg: how trading works in Adopt Me", GBW + "trading"),
    "bxpets": ("Bloxodes: all Adopt Me pets with rarity and source", BXW + "pets"),
    "bxeggs": ("Bloxodes: Adopt Me eggs", BXW + "eggs"),
    "bxages": ("Bloxodes: Adopt Me pet ages", BXW + "pet-ages"),
    "bxpot": ("Bloxodes: Adopt Me potions", BXW + "potions"),
    "bxneeds": ("Bloxodes: Adopt Me pet needs and Bucks rewards", BXW + "pet-needs"),
    "bxtask": ("Bloxodes: Adopt Me Task Board tasks", BXW + "task-board-tasks"),
    "bxstar": ("Bloxodes: Adopt Me Star Rewards", BXW + "star-rewards"),
    "mh": ("Adopt Me! Wiki (Miraheze)", "https://adoptme.miraheze.org/wiki/Main_Page"),
    "bloxb": ("BloxB: Adopt Me Christmas update 2026", "https://www.bloxb.com/news/adopt-me-christmas-update-2026-4-new-pets-baby-shortcake-bat-dragon-gingerbread-farming"),
    "rosen": ("Rosenberry Rooms: Mistletoe Mimics event guide", "https://www.rosenberryrooms.com/complete-adopt-me-mistletoe-mimics-event-guide/"),
    "roonby": ("Roonby: Mistletoe Mimics update guide", "https://roonby.com/2026/12/06/adopt-me-mistletoe-mimics-update-guide-new-pets-items-gingerbread-and-minigame-tips/"),
    "techno": ("TechnoSports: Mistletoe Mimics patch notes", "https://gaming.technosports.co.in/adopt-me-christmas-mistletoe-mimics-update-patch-notes-2026/"),
    "bloxdesk": ("BloxDesk: Adopt Me news", "https://getbloxdesk.com/adopt-me/news/"),
    "xglorm": ("Adopt Me! Glormies on X: new rarity colours", "https://x.com/AMGlormies/status/2043788065039163623"),
    "xrep": ("Adopt Me Reporters on X: new rarity colours", "https://x.com/AMReporters/status/2043835694960070849"),
}
LIC = '<a href="https://www.fandom.com/licensing" rel="noopener" target="_blank">CC BY-SA</a>'
IMG_CREDIT = (f'Pet and egg pictures: <a href="{FDW}Adopt_Me!_Wiki" rel="noopener" target="_blank">Adopt Me! Wiki (Fandom)</a>, used under {LIC}; '
              f'trimmed, resized and converted to WebP by us (the banner collages are built from the same pictures). Game artwork © Uplift Games. '
              f'Not affiliated with Uplift Games or Roblox.')
# In-game rarity colours since the April 2026 change: white, green, blue, purple, orange
RARS = ["Common", "Uncommon", "Rare", "Ultra-Rare", "Legendary"]
RAR_COL = {"Common": "#e9eef3", "Uncommon": "#5fd36a", "Rare": "#4aa3ff", "Ultra-Rare": "#b56cff", "Legendary": "#ff9a2e"}
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def esc(s):
    return html.escape(str(s), quote=True)


def _ver(rel):
    try:
        return rel + "?v=" + hashlib.md5(open(os.path.join(HERE, "..", rel), "rb").read()).hexdigest()[:8]
    except OSError:
        return rel


def human(iso):
    if not iso:
        return "—"
    y, m, d = iso.split("-")
    return f"{MONTHS[int(m) - 1]} {int(d)}, {y}"


def jl(n):
    return json.load(open(os.path.join(HERE, "adoptme", n + ".json")))


_D = {}
MERGED = True   # one-page-per-pet pages were merged into the pets list (Dec 2026)


def D():
    if not _D:
        _D["p"] = jl("pets"); _D["e"] = jl("eggs")
        have = set(os.listdir(os.path.join(HERE, "..", A, "pets")))
        for p in _D["p"]:
            p["img"] = p["slug"] if p["slug"] + ".webp" in have else None
            p["old"] = "adopt-me-" + p["slug"] + ".html"   # merged into the pets list (Dec 2026); nginx 301s the old URL
            p["path"] = PETS + "#about-" + p["slug"]
            p["note"] = AN.N[p["n"]]
    return _D


def PL():
    return D()["p"]


def PBY():
    return {p["n"]: p for p in PL()}


def EL():
    return D()["e"]


def _check(t, d, p):
    if len(t) > 60 or not (140 <= len(d) <= 160):
        raise SystemExit(f"adoptme SEO {p}: T{len(t)} D{len(d)} :: {t} :: {d}")


def _words(body_html):
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", body_html, flags=re.S)
    t = re.sub(r"<tr[\s\S]*?</tr>", " ", t)
    t = re.sub(r"<[^>]+>", " ", t)
    return len(html.unescape(t).split())


def fit(heads, tails, ctas, what):
    best = None
    for h in heads:
        for tl in tails:
            for c in ctas:
                d = h + tl + c
                if 140 <= len(d) <= 160:
                    return d
                if len(d) < 140 and (best is None or len(d) > len(best)):
                    best = d
    raise SystemExit(f"adoptme desc {what}: {best} ({len(best or '')})")


def faq_html(faq):
    return "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)


def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def faq_block(title, faq):
    return f'<section class="faq" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">{esc(title)}</h2>{faq_html(faq)}</section>'


def src_list(keys, extra=()):
    li = "".join(f'<li><a href="{esc(SRC[k][1])}" rel="noopener" target="_blank">{esc(SRC[k][0])}</a></li>' for k in keys)
    li += "".join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(t)}</a></li>' for t, u in extra)
    return '<h2 id="src-h">Sources</h2><ul class="small">' + li + "</ul>"


NAV = [(HUB, "Overview"), (PETS, "Pets list"), (EGGS, "Eggs"), (NEON, "Neon & Mega Neon"), (AGES, "Pet ages"), (POT, "Potions"),
       (TRADE, "Trading"), (BUCKS, "Bucks"), (XMAS, "Christmas 2026"), (GUIDE, "Beginner guide"), (CODES, "Codes"), (FAQP, "FAQ")]
NAMES = dict(NAV)
HERO = {"pets": A + "hero/pets-collage.webp", "eggs": A + "hero/eggs.webp", "xmas": A + "hero/xmas-2026.webp", "dragons": A + "hero/dragons.webp",
        "starters": A + "hero/starters.webp", "legends": A + "hero/legends.webp", "magic": A + "hero/magic.webp"}


def subnav(active):
    return HK.subnav(NAV, active, "Adopt Me wiki pages")


def hero(h1, lede, links, bg="pets"):
    return HK.hero("Roblox game wiki · " + DEV, h1, lede, HERO[bg], links, CHECKED, CH)


def wrap(active, hero_html, inner):
    return f'{hero_html}\n<div class="wrap hub-page sfa-page">\n{subnav(active)}\n<article>\n{inner}\n</article>\n</div>'


def left_out(items):
    return '<h2 id="left-out">What We Left Out</h2><ul>' + "".join(f"<li>{x}</li>" for x in items if x) + "</ul>"


def related(keys):
    return "<p><strong>Keep exploring the Adopt Me wiki:</strong> " + " · ".join(f'<a href="{k}">{NAMES.get(k, k)}</a>' for k in keys) + "</p>"


def credit(extra=""):
    return f'<p class="small wiki-credit">{IMG_CREDIT}{extra}</p>'


def table(tid, caption, heads, rows, sortable=True):
    th = "".join(f'<th scope="col"><button type="button">{h}</button></th>' if sortable else f'<th scope="col">{h}</th>' for h in heads)
    return (f'<div class="table-wrap"><table class="{"wiki-sort " if sortable else ""}sfa-table"{f" id={chr(34)}{tid}{chr(34)}" if tid else ""}><caption>{caption}</caption>'
            f'<thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>')


def filter_bar(target, chips, placeholder, noun, sorts=None, chip_key="grp", selects=()):
    c = f'<button type="button" class="sfa-chip" data-key="{chip_key}" data-val="" aria-pressed="true">All</button>' + "".join(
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


def badge(r):
    return f'<span class="sfa-rar am-rar" style="--rar:{RAR_COL.get(r, "#b8c4cf")}"><i></i>{esc(r)}</span>'


def pthumb(p, size=48):
    if p.get("img"):
        return (f'<span class="sfa-th sfa-th-real amth" style="--rar:{RAR_COL[p["r"]]}"><img src="{_ver(A + "pets/sm/" + p["img"] + ".webp")}" '
                f'alt="{esc(p["n"])} pet in Adopt Me" width="{size}" height="{size}" loading="lazy" decoding="async"></span>')
    return f'<span class="sfa-th sfa-th-ph" style="--rar:{RAR_COL[p["r"]]}" role="img" aria-label="{esc(p["n"])} (no picture yet)"></span>'


def pname(p, link=True):
    nm = f'<a href="{p["path"]}">{esc(p["n"])}</a>' if link else esc(p["n"])
    return f'<span class="sfa-nm">{pthumb(p)}{nm}</span>'


def ethumb(e, size=48):
    return (f'<span class="sfa-th sfa-th-real amth" style="--rar:#ffd166"><img src="{_ver(A + "eggs/sm/" + e["slug"] + ".webp")}" '
            f'alt="{esc(e["n"])} in Adopt Me" width="{size}" height="{size}" loading="lazy" decoding="async"></span>')


def n(x):
    return f"{x:,}"


STATUS = {"trade": "Trade only", "available": "Still obtainable", "event": "On sale now (Christmas 2026)"}
KIND = {"event": "Event shop pet", "egg": "Retired egg pet", "retired": "Retired Egg pet", "stars": "Star Rewards pet", "starter": "Starter pet",
        "nursery": "Nursery egg pet", "xmas": "Christmas 2026 pet", "robux": "Robux shop pet"}


def parts(p):
    s = p["neon"][1]
    if "(" in s or " with " in s or "different" in s or "by day" in s:
        return s
    xs = [x.strip() for x in re.split(r", | and ", s) if x.strip()]
    xs = sorted(xs)
    return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else xs[0]


def pct(x):
    return ("%g" % x) + "%"


# ---------------- shared guide facts ----------------
AGES_N = ["Newborn", "Junior", "Pre-Teen", "Teen", "Post-Teen", "Full Grown"]
AGES_NEON = ["Reborn", "Twinkle", "Sparkle", "Flare", "Sunshine", "Luminous"]
TRICKS = ["Sit", "Lay down", "Bounce", "Roll over", "Backflip", "Dance"]


# ---------------- pets list ----------------
def pets_faq():
    ps = PL()
    leg = sum(1 for p in ps if p["r"] == "Legendary")
    return [("How many pets are in Adopt Me?", "Hundreds, and new ones arrive with almost every weekly update. The wikis we checked count them differently because of retired and event pets, so we do not quote a single total. This page covers the 40 pets people search for most."),
            ("What are the rarities in Adopt Me?", "There are five: Common, Uncommon, Rare, Ultra-Rare and Legendary. Since April 2026 the game shows them in white, green, blue, purple and orange, and this wiki uses the same colours."),
            ("What is the rarest pet in Adopt Me?", "There is no official ranking. Pets from old events and retired eggs, such as the Shadow Dragon, Bat Dragon and Giraffe, can no longer be bought or hatched from a shop egg, which is why players treat them as the rarest."),
            ("Which legendary pets can you still get?", "From this list, the Unicorn and Dragon (Retired Egg), the Golden and Diamond Dragon (Gemstone Egg, bought with Stars), the Alicorn (Cracked, Pet and Royal Eggs) and the new Strawberry Hatchlings while the Christmas event runs."),
            ("How do I get a pet in Adopt Me?", "Hatch an egg from the Nursery, buy a pet in an event shop, earn one with Stars or event currency, or trade with another player. The pet notes on this page explain the route for each one.")]


def pets_body():
    ps = PL(); rows = []
    for p in sorted(ps, key=lambda x: (-RARS.index(x["r"]), x["rel"], x["n"])):
        rows.append(f'<tr id="{p["slug"]}" data-grp="{p["r"]}" data-status="{STATUS[p["status"]]}" data-name="{esc(p["n"].lower())}" data-rel="{p["rel"].replace("-", "")}">'
                    f'<td>{pname(p)}</td><td data-sort="{RARS.index(p["r"])}">{badge(p["r"])}</td><td>{esc(p["origin"])}</td><td>{esc(p["price"])}</td>'
                    f'<td data-sort="{p["rel"].replace("-", "")}">{human(p["rel"])}</td><td>{esc(STATUS[p["status"]])}</td></tr>')
    cnt = {r: sum(1 for p in ps if p["r"] == r) for r in RARS}
    fb = filter_bar("pet-table", [(r, RAR_COL[r]) for r in reversed(RARS)], "Search pets, e.g. Shadow Dragon", "pets",
                    sorts=[("rel", "Newest first"), ("name", "Name A to Z")], selects=[("status", "Any status", list(STATUS.values()))])
    tbl = table("pet-table", f"{len(ps)} popular Adopt Me pets with rarity, origin, price and status (checked {CH}). Click a column to sort.",
                ["Pet", "Rarity", "Where it came from", "Price", "Released", "Status"], rows)
    tiers = "".join(f'<li>{badge(r)} <strong>{r}</strong>: {cnt[r]} of the pets below. {TIER_TXT[r]}</li>' for r in reversed(RARS))
    avail = [p for p in ps if p["status"] in ("available", "event")]
    lede = ("The Adopt Me pets list players search for most: 40 pets with rarity, how each one was released, what it cost and whether you can still get it. "
            "Click any name to jump to our notes on that pet further down this page.")
    links = [(EGGS, "Eggs and odds"), (NEON, "Neon pets"), (XMAS, "Christmas 2026 pets"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<p class="lead">Adopt Me has hundreds of pets, but most searches are about the same few dozen: the famous event dragons, the legendaries from retired eggs, the free starters and whatever is new this week. This list covers {len(ps)} of them. Facts are shown only where the Adopt Me Fandom wiki and at least one other source agree, and you can filter by rarity or search by name.</p>
{fb}
{tbl}
{credit(f" All {sum(1 for p in ps if p.get('img'))} of {len(ps)} pets have a picture.")}
<h2 id="rarity">Adopt Me Rarity Tiers and Colours</h2>
<p>Every pet has one of five rarities. Rarity decides how many tasks a pet needs to grow up, which egg tier it hatches from and, in practice, how much other players want it. In April 2026 Adopt Me switched to a simpler colour scheme, and the badges on this wiki match it:</p>
<ul class="am-tiers">{tiers}</ul>
<h2 id="still">Pets You Can Still Get</h2>
<p>Most famous pets are trade-only, but {len(avail)} on this list can still be earned in the game right now: {', '.join(f'<a href="{p["path"]}">{esc(p["n"])}</a>' for p in avail)}. Everything else came from an event shop or an egg that has left the game, so the only way to get one today is a trade (or an old egg someone never opened).</p>
<h2 id="why">Why Old Pets Are So Wanted</h2>
<p>When an event ends or an egg is retired, the number of those pets in the game stops growing. Players keep using them to make Neons and Mega Neons, which takes four pets each time, so the supply of normal copies slowly shrinks. That is the simple reason the 2019 Halloween and Christmas pets are still the most requested in trading. We do not publish trade values: they change every week and the value sites disagree, so check a live list before you accept a deal.</p>
<h2 id="how">How We Checked This List</h2>
<p>Rarity, release date, price and origin for each pet come from the Adopt Me Fandom wiki and were matched against Gamersberg's pet pages, the Miraheze wiki, Bloxodes' pet database, or the egg pages on two wikis. Hatch chances are shown on pet pages only where two sources give the same number. The descriptions are written by us.</p>
{pet_notes(ps)}
{faq_block("Adopt Me Pets FAQ", pets_faq())}
{left_out(["Popular pets we could not confirm in two sources, such as the Queen Bee, Peacock, Griffin, Snow Owl, Axolotl, Sugar Glider, Hedgehog, Dalmatian and Sloth. They will get pages once a second source covers them.",
           "A total pet count: the Fandom wiki and Bloxodes list different totals.", "Trade values of any kind."])}
{related([EGGS, NEON, AGES, TRADE, XMAS, FAQP])}
{src_list(["fdpets", "gbpets", "bxpets", "mh", "xglorm", "xrep"])}"""
    return wrap(PETS, hero("Adopt Me <b>Pets List</b>", lede, links, "pets"), inner)


def pet_notes(ps):
    """Our own write-up for every pet, merged here from the old one-page-per-pet layout (Dec 2026)."""
    out = ['<h2 id="notes">Notes on Every Pet</h2><p>Our own short write-up for each pet in the table, newest rarity first. The table above has the hard facts; these notes cover why players want each one.</p>']
    for p in sorted(ps, key=lambda x: (-RARS.index(x["r"]), x["rel"], x["n"])):
        out.append(f'<section class="am-note" id="about-{p["slug"]}"><h3>{pthumb(p)} {esc(p["n"])}</h3>'
                   f'<p class="small">{badge(p["r"])} {esc(p["origin"])} &middot; released {human(p["rel"])} &middot; {esc(STATUS[p["status"]])}</p>'
                   f'<p>{esc(p["note"])}</p></section>')
    return "\n".join(out)


TIER_TXT = {"Legendary": "The rarest tier and the slowest to raise. Event dragons and unicorns live here.",
            "Ultra-Rare": "A step below legendary, often the second prize in an egg or event.",
            "Rare": "The middle tier; many egg pets you will hatch on the way to a legendary.",
            "Uncommon": "Quick to raise and common in eggs, but old uncommons can still be wanted.",
            "Common": "The fastest pets to grow up, which makes them ideal first Neon projects."}


# ---------------- individual pet pages ----------------
def pet_title(p):
    return f"{p['n']} in Adopt Me: How to Get It"


def pet_desc(p):
    nm = p["n"]; r = p["r"].lower()
    a = "an" if r[0] in "aeiou" else "a"
    if p["status"] == "trade":
        heads = [f"How to get the {nm} in Adopt Me: {a} {r} pet from the {p['origin']}, now trade-only.", f"How to get the {nm} in Adopt Me, {a} trade-only {r} pet.",
                 f"How to get the {nm} in Adopt Me."]
    elif p["status"] == "event":
        heads = [f"How to get the {nm} in Adopt Me: {a} {r} Christmas 2026 pet for {p['price']}.", f"How to get the {nm} in Adopt Me, {a} new {r} pet."]
    else:
        heads = [f"How to get the {nm} in Adopt Me: {a} {r} pet you can still get from the {p['origin']}.", f"How to get the {nm} in Adopt Me, {a} {r} pet you can still get.",
                 f"How to get the {nm} in Adopt Me."]
    tails = [" Release date, price, Neon look and FAQs.", " Release, price, Neon glow and FAQs.", " Price, Neon look and FAQs.", " Release date, price, Neon look, aging tips and FAQs.",
             " Its release date, price, Neon look, aging tips and FAQs.", " Its release date, price, Neon and Mega Neon look, aging tips, trading advice and FAQs."]
    ctas = [" Read the full guide now!", " Read the full guide!", " Read the guide!", " Read it now!", " Read the guide.", " See it!"]
    return fit(heads, tails, ctas, nm)


def _get_sentence(p):
    nm = p["n"]; k = p["kind"]
    if k == "xmas":
        cur = "Robux" if "Robux" in p["price"] else "Gingerbread"
        return (f"Buy it during the Christmas Event (2026) for {p['price']}." + (" Earn Gingerbread from the Mistletoe Mimics minigame, gifting Uplifting Presents and ice skating, then spend it at the Toy Store." if cur == "Gingerbread" else " It is sold in the event area for the whole event.")
                + " After the event it will only be available through trading.")
    if k == "retired":
        return f"Hatch a Retired Egg, which costs 600 Bucks in the Nursery, or trade for it. The {nm} is one of the egg's legendaries" + (f", with a {p['chance']} chance per egg." if p["chance"] else ".")
    if k == "starter":
        return f"Every new player hatches a free Starter Egg, which gives a Cat, Dog or one of two other common pets. You can also hatch the {nm} from the Retired Egg for 600 Bucks, or trade for one."
    if k == "stars":
        return f"Log in every day to earn Stars, then buy a Gemstone Egg for 28 Stars in Star Rewards. The {nm} is one of the egg's legendaries; the legendary tier as a whole is 10% per egg. You can also trade for it."
    if k == "nursery":
        return "Hatch a Cracked Egg (350 Bucks), Pet Egg (600 Bucks) or Royal Egg (1,450 Bucks) from the Nursery, or trade for it. The Royal Egg has the best legendary chance of the three at 8%, against 3% for the Pet Egg and 1.5% for the Cracked Egg."
    if k == "egg":
        if p["origin"] in ("Blue Egg",):
            return f"Only by trading. The {nm} came from the Blue Egg in the original 2019 pets update, and that egg is long gone."
        ch = f" Its hatch chance was {p['chance']} per egg." if p["chance"] else ""
        return f"Only by trading now (or by hatching an old {p['origin']} someone kept). The {nm} came from the {p['origin']}, which is no longer sold.{ch}"
    left = f" It left the game on {human(p['left'])}." if p.get("left") else ""
    return f"Only by trading. The {nm} was sold for {p['price']} during the {p['origin']}{' (Pet Shop and Shop menu)' if k == 'robux' else ''}, and it is no longer on sale.{left}"


def _steps(p):
    k = p["kind"]
    if k == "xmas":
        if "Robux" in p["price"]:
            return ["Join Adopt Me while the Christmas Event (2026) is running.", f"Find the {p['n']} in the event area and buy it for {p['price']}.", "Feed and care for it to start aging it up, or check the <a href=\"" + XMAS + "\">Christmas 2026 page</a> for the matching crib."]
        return ["Collect Gingerbread: play Mistletoe Mimics in the Toy Store, place Uplifting Presents under other players' trees and skate on the frozen lake.",
                f"Save up {p['price']}. The 1.25x Gingerbread multiplier (50 Robux) speeds this up but is optional.", f"Buy the {p['n']} at the Toy Store before the event ends."]
    if k in ("retired", "nursery", "starter", "stars"):
        e = {"retired": "Retired Egg", "nursery": "Royal Egg (best odds) or a cheaper Cracked or Pet Egg", "starter": "Starter Egg (free) or Retired Egg", "stars": "Gemstone Egg"}[k]
        how = "Earn Stars by logging in each day (1 Star per day)." if k == "stars" else "Earn Bucks from pet needs, the Task Board and jobs (see our <a href=\"" + BUCKS + "\">Bucks guide</a>)."
        return [how, f"Buy a {e}.", "Complete pet needs until the egg hatches, or use an Instant Hatch Potion.", "Not lucky? Trade for it instead; it is one of the easier legendaries to find." if p["r"] == "Legendary" else "Keep hatching or trade for it."]
    return ["Get your Trade License at the Safety Hub if the pet is Ultra-Rare or Legendary (see our <a href=\"" + TRADE + "\">trading guide</a>).",
            "Look for a player offering it, in your server or on the Trading Hub.", "Check a current value list before you agree, and only trade through the in-game trade window."]


def _infobox(p):
    col = RAR_COL[p["r"]]
    rows = [("Rarity", p["r"]), ("Type", KIND[p["kind"]]), ("Origin", p["origin"]), ("Price", p["price"]), ("Released", human(p["rel"])),
            ("Status", STATUS[p["status"]])]
    if p.get("left"):
        rows.append(("Left the game", human(p["left"])))
    rows.append(("Hatch chance", p["chance"] or "—") if p["kind"] in ("egg", "retired", "starter", "stars", "nursery") else None)
    rows.append(("Neon glow", p["neon"][0].capitalize() if p.get("neon") else "—"))
    dl = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in [r for r in rows if r][:9])
    img = (f'<img src="{_ver(A + "pets/" + p["img"] + ".webp")}" width="400" height="400" alt="{esc(p["n"])}, a {esc(p["r"].lower())} pet in Adopt Me on Roblox">'
           if p.get("img") else f'<div class="am-noimg" role="img" aria-label="No picture of the {esc(p["n"])} yet"></div>')
    fdp = FDW + p["n"].replace(" ", "_")
    return (f'<aside class="wiki-infobox" aria-label="{esc(p["n"])} facts">\n'
            f'<figure class="wiki-art fisch-rod-art am-art rarity-rod" style="--rarity:{col};--rarity-glow:{col}66">\n{img}\n'
            f'<figcaption>Picture: <a href="{esc(fdp)}" rel="noopener" target="_blank">Adopt Me! Wiki (Fandom)</a>, CC BY-SA; art © Uplift Games</figcaption>\n</figure>\n'
            f'<div class="wiki-ibox-body">\n<p class="wiki-ibox-kicker">Adopt Me · {esc(p["r"])} pet</p>\n'
            f'<p class="wiki-ibox-name"><span class="rod-swatch" style="--rarity:{col};--rarity-glow:{col}66" aria-hidden="true"></span>{esc(p["n"])}</p>\n'
            f'<dl>{dl}</dl>\n</div>\n</aside>')


def _pfaq(p):
    nm = p["n"]
    q = [(f"How can you get the {nm} in Adopt Me?", _get_sentence(p)),
         (f"What rarity is the {nm}?", f"The {nm} is {('an' if p['r'][0] in 'AEIOU' else 'a')} {p['r']} pet, shown in {COLN[p['r']]} in the game.")]
    q.append((f"When did the {nm} come out?", f"The {nm} first appeared on {human(p['rel'])}" + (f", together with the {p['origin']}." if p["kind"] in ("event", "egg", "xmas") else ".")
              + (f" Its last day on sale was {human(p['left'])}." if p.get("left") else "")))
    if p.get("neon"):
        q.append((f"What does a Neon {nm} look like?", f"Its glow is {p['neon'][0]}. Parts that light up: {parts(p)}. The Mega Neon version lights up the same spots with shifting colours."))
    q.append((f"Can you still get the {nm}?", {"trade": f"Not from the shop. The {nm} is trade-only now.", "available": f"Yes. The {nm} can still be hatched in the game today.",
                                                "event": f"Yes, while the Christmas Event (2026) runs. After that it becomes trade-only."}[p["status"]]))
    q.append((f"What is the {nm} worth?", "We do not list trade values. They change every week and the value sites disagree, so compare two live value lists before you trade."))
    return q


COLN = {"Common": "white", "Uncommon": "green", "Rare": "blue", "Ultra-Rare": "purple", "Legendary": "orange"}
TASK_TXT = {"Legendary": "Legendary pets need the most tasks of any rarity to reach Full Grown, so plan for a long grind or save Age-Up Potions for it.",
            "Ultra-Rare": "Ultra-Rare pets need more tasks than Rare and below, but noticeably fewer than a Legendary.",
            "Rare": "Rare pets sit in the middle: slower than Common and Uncommon pets, faster than Ultra-Rare and Legendary ones.",
            "Uncommon": "Uncommon pets need only slightly more tasks than Commons, so they grow up quickly.",
            "Common": "Common pets need the fewest tasks of any rarity, so they are the quickest to raise."}


def pet_body(p):
    ps = PL(); nm = p["n"]
    a = "an" if p["r"][0] in "AEIOU" else "a"
    lead = (f"The {nm} is {a} {p['r']} pet in Adopt Me, the Roblox pet game by Uplift Games. It was released on {human(p['rel'])}"
            + (f" as part of the {p['origin']}" if p["kind"] in ("event", "xmas") else f" and comes from the {p['origin']}" if p["kind"] != "robux" else "")
            + f", and today it is {STATUS[p['status']].lower()}.")
    same = sorted([x for x in ps if x["r"] == p["r"]], key=lambda x: (x["rel"], x["n"]))
    cmp_rows = "".join(f"<tr><td>{pname(x, x is not p)}{' <span class=\"small\">(this pet)</span>' if x is p else ''}</td><td>{esc(x['origin'])}</td>"
                       f"<td data-sort='{x['rel'].replace('-', '')}'>{human(x['rel'])}</td><td>{esc(STATUS[x['status']])}</td></tr>" for x in same)
    cmp_html = (f'<h2 id="compare">Other {esc(p["r"])} Pets on This Wiki</h2><p>Every {esc(p["r"].lower())} pet with its own page here, oldest first:</p>'
                + table(None, f"{p['r']} pets in Adopt Me covered by this wiki", ["Pet", "Origin", "Released", "Status"], [cmp_rows]))
    neon_html = ""
    if p.get("neon"):
        neon_html = (f'<h2 id="neon">Neon and Mega Neon {esc(nm)}</h2><p>Fuse four Full Grown {esc(nm)}s in the Neon Cave to get a Neon {esc(nm)}. '
                     f'Its glow colour is <strong>{esc(p["neon"][0])}</strong>, showing on these parts: {esc(parts(p))}. Age four Neons to Luminous and fuse them again for a Mega Neon, which glows on the same parts while cycling through colours. '
                     f'That is 16 normal pets for one Mega Neon, which is why Mega Neons of trade-only pets are so rare. Full steps are in our <a href="{NEON}">Neon guide</a>.</p>')
    else:
        neon_html = (f'<h2 id="neon">Neon and Mega Neon {esc(nm)}</h2><p>Like almost every tradable pet, the {esc(nm)} can be made Neon by fusing four Full Grown copies in the Neon Cave, and Mega Neon by fusing four Luminous Neons. '
                     f'We have not listed its glow colour because only one of our sources describes it. See the <a href="{NEON}">Neon guide</a> for the steps.</p>')
    trick_html = ""
    if p.get("tricks"):
        tr = "".join(f"<tr><th scope='row'>{esc(a_)}</th><td>{esc(t)}</td></tr>" for a_, t in p["tricks"])
        trick_html = (f'<h2 id="tricks">{esc(nm)} Tricks by Age</h2><p>Each age unlocks one trick. The Fandom wiki and Gamersberg list the same set for the {esc(nm)}:</p>'
                      f"<div class='table-wrap'><table><caption>{esc(nm)} tricks (checked {CH})</caption><thead><tr><th scope='col'>Age</th><th scope='col'>Trick</th></tr></thead><tbody>{tr}</tbody></table></div>")
    tips = []
    if p["status"] == "trade":
        tips = [f"Get your Trade License first: the {nm} is {p['r']}, and " + ("Ultra-Rare and Legendary items need the license to trade." if p["r"] in ("Legendary", "Ultra-Rare") else "you can trade it without the license, but having one lets you report scams."),
                "Ask for offers rather than naming a price. Values move week to week, and offers show you what people will really pay.",
                "Use the Trading Hub to reach players in every server, and never hand pets over outside the trade window."]
    elif p["status"] == "event":
        tips = ["Buy it before the event ends. Event pets go off sale for good and become trade-only.", "Gingerbread does not carry over after the Winter Event, so spend it rather than saving it.",
                "If you only want one Christmas pet, check the full price list on our Christmas 2026 page first."]
    else:
        tips = ["Hatching is luck. Budget for several eggs and keep the non-legendary hatches for your own Neon projects.", "Use Task Board rewards and daily Stars to cut the cost of each attempt.",
                "If you already have three, one more copy makes a Neon; trading for the last one is often quicker than hatching."]
    tip_html = "".join(f"<li>{esc(t)}</li>" for t in tips)
    srcs = list(p["src"])
    if p["kind"] in ("egg", "retired", "starter", "stars", "nursery"):
        for e in EL():
            if e["n"] in (p["origin"],) or (p["kind"] == "nursery" and e["n"] in ("Cracked Egg", "Pet Egg", "Royal Egg")) or (p["kind"] == "starter" and e["n"] in ("Starter Egg", "Retired Egg")):
                srcs += e["src"]
    if p["kind"] == "xmas":
        srcs += [SRC["fdxmas"], SRC["bloxb"], SRC["rosen"], SRC["roonby"]]
    src_html = '<h2 id="src-h">Sources</h2><ul class="small">' + "".join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(t)}</a></li>' for t, u in srcs) + "</ul>"
    faq = _pfaq(p)
    miss = []
    if not p.get("neon"): miss.append("Neon glow colour")
    if p["kind"] in ("egg", "retired", "starter", "stars", "nursery") and not p["chance"]: miss.append("exact hatch chance")
    miss_txt = (f" Not shown because only one source has it: {', '.join(miss)}." if miss else "")
    body = f"""<div class="wrap wiki-page">{{CRUMBS}}
{subnav(PETS)}
<article>
<div class="wiki-item">
<header class="wiki-head">
<p class="wiki-kicker"><a href="{PETS}">Adopt Me pets</a> · {esc(p['r'])}</p>
<h1>{esc(pet_title(p))}</h1>
<p class="updated">By <a href="about.html" rel="author">Fridge</a> · Last updated: <time datetime="{CHECKED}">{CH}</time></p>
</header>
<div class="wiki-main">
<p class="lead">{esc(lead)}</p>
<p>{esc(p['note'])}</p>
<h2 id="get">How to Get the {esc(nm)} in Adopt Me</h2>
<p>{esc(_get_sentence(p))}</p>
<ol>{''.join(f'<li>{x}</li>' for x in _steps(p))}</ol>
<h2 id="facts">{esc(nm)} Facts at a Glance</h2>
<p>Rarity {esc(p['r'])}, released {human(p['rel'])}, price {esc(p['price'])}. Every fact in the box on this page matched in at least two sources on {CH}.{esc(miss_txt)}</p>
{neon_html}
<h2 id="age">How Long the {esc(nm)} Takes to Grow Up</h2>
<p>Pets age through six stages, Newborn to Full Grown, by completing needs such as feeding, sleeping and trips to school. {esc(TASK_TXT[p['r']])} An Age-Up Potion adds 30 tasks of progress to any pet that is not yet Full Grown. Our <a href="{AGES}">pet ages guide</a> covers the stages and tricks.</p>
{trick_html}
<h2 id="tips">Tips for the {esc(nm)}</h2>
<ul>{tip_html}</ul>
{cmp_html}
{faq_block(f"{nm} FAQ", faq)}
<h2 id="verify">How We Checked This Page</h2>
<p>We matched rarity, release date, origin and price across the Adopt Me Fandom wiki and at least one of Gamersberg, the Miraheze wiki, Bloxodes or the egg pages on two wikis{', plus named Christmas 2026 news guides' if p['kind'] == 'xmas' else ''}. The description and tips are our own. If the game changes something before we update, the in-game shop or egg screen is always right.</p>
{credit()}
{src_html}
<p><a href="{PETS}">← All Adopt Me pets</a> · <a href="{HUB}">Adopt Me wiki home</a></p>
</div>
{_infobox(p)}
</div>
</article>
</div>"""
    return body, faq


# ---------------- eggs ----------------
def eggs_faq():
    return [("What is the best egg in Adopt Me?", "For legendary odds among Bucks eggs, the Royal Egg: 8% legendary for 1,450 Bucks. The Gemstone Egg (28 Stars) is 10% legendary and 90% ultra-rare, but Stars only come from daily logins."),
            ("What is the current egg in Adopt Me?", "The Fairytale Egg, released on August 29, 2026 for 750 Bucks. It replaced the Endangered Egg."),
            ("What are the odds of a legendary from a Cracked Egg?", "1.5%. A Pet Egg is 3% and a Royal Egg 8%; both wikis we checked list the same numbers."),
            ("Can you still get the Safari, Jungle or Farm Egg?", "No. Those eggs were sold for a few months each in 2019 and 2020 and then retired. Their pets now come from trading or from old eggs players kept."),
            ("How many tasks does it take to hatch an egg?", "It depends on the egg: the Starter Egg needs 3, the Cracked Egg 4, the Pet, Retired, Fairytale and Gemstone Eggs 5, and the Royal Egg 6. An Instant Hatch Potion skips the wait.")]


def odds_cells(e):
    return "".join(f'<td data-sort="{o}">{pct(o) if o else "—"}</td>' for o in e["odds"])


def eggs_body():
    es = EL(); by = PBY()
    cur = [e for e in es if e["status"] == "available"]; old = [e for e in es if e["status"] == "retired"]
    def row(e):
        return (f'<tr id="{e["slug"]}"><td><span class="sfa-nm">{ethumb(e)}<a href="#egg-{e["slug"]}">{esc(e["n"])}</a></span></td><td>{esc(e["price"])}</td>'
                f'<td data-sort="{e["rel"].replace("-", "")}">{human(e["rel"])}' + (f' to {human(e["until"])}' if e.get("until") else "") + f'</td>{odds_cells(e)}</tr>')
    heads = ["Egg", "Price", "Sold", "Common", "Uncommon", "Rare", "Ultra-Rare", "Legendary"]
    t1 = table("egg-now", f"Adopt Me eggs you can get now, with hatch odds per rarity (checked {CH})", heads, [row(e) for e in cur])
    t2 = table("egg-old", "Retired Adopt Me eggs and their odds", heads, [row(e) for e in old])
    cards = ""
    for e in es:
        pl = ""
        if e["pets"]:
            items = []
            for pn, pr in sorted(e["pets"], key=lambda x: (-RARS.index(x[1]) if x[1] in RARS else 0, x[0])):
                p = by.get(pn)
                nm = f'<a href="{p["path"]}">{esc(pn)}</a>' if p else esc(pn)
                items.append(f'<li>{nm}' + (f' <span class="am-dot" style="--rar:{RAR_COL[pr]}" title="{esc(pr)}"></span>' if pr in RAR_COL else "") + "</li>")
            pl = f'<ul class="am-eggpets">{"".join(items)}</ul>'
        else:
            pl = '<p class="small">The pet pool changes often or only one wiki lists it, so we do not list it.</p>'
        cards += (f'<article class="am-egg" id="egg-{e["slug"]}"><img src="{_ver(A + "eggs/" + e["slug"] + ".webp")}" alt="{esc(e["n"])} in Adopt Me" width="120" height="120" loading="lazy" decoding="async">'
                  f'<div><h3>{esc(e["n"])}</h3><p class="small">{esc(e["price"])} · {"on sale now" if e["status"] == "available" else "retired"}'
                  + (f' · {e["tasks"]} tasks to hatch' if e.get("tasks") else "") + f'</p>{pl}</div></article>')
    lede = "Every Adopt Me egg we could check twice: the eggs on sale now, the famous retired eggs, their prices and the hatch odds for each rarity, with the pets inside each one."
    links = [(PETS, "Pets list"), (BUCKS, "Earn Bucks"), (XMAS, "Christmas 2026"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<p class="lead">Eggs are the main way to get new pets in Adopt Me. You buy one, carry it while you complete needs, and after a few tasks it hatches into a random pet. Each egg has fixed odds for each rarity, so the price you pay is really a price for a chance at a legendary. Only odds that match on the Adopt Me Fandom wiki and Gamersberg are shown.</p>
<h2 id="now">Eggs You Can Get Now</h2>
{t1}
<p>Bucks eggs are sold in the Nursery. The Basic and Crystal Eggs cost Pet Releaser Tickets, and the Gemstone Egg costs Stars from Star Rewards.</p>
<h2 id="retired">Retired Eggs</h2>
{t2}
<p>Each limited Bucks egg was sold for 750 Bucks and replaced by the next one a few months later. Once an egg is retired its pets stop being made, which is why the Safari, Jungle and Farm Eggs produced so many of today's most wanted pets.</p>
<h2 id="pets">What Is Inside Each Egg</h2>
<p>Pets that both wikis list for each egg. Coloured dots show rarity, and names with a link jump to our notes in the pets list.</p>
<div class="am-eggs">{cards}</div>
{credit()}
<h2 id="which">Which Egg Should You Buy?</h2>
<p>If you want a legendary and only have Bucks, the Royal Egg is the best bet per egg at 8%, but it costs over four Cracked Eggs. Per Buck, four Cracked Eggs (1,400 Bucks) give roughly a 6% chance of at least one legendary, so the Royal Egg is still better value. The current limited egg, the Fairytale Egg, has 3% legendary odds and is the only way to hatch its pets while it lasts. If you log in daily, save your Stars for the Gemstone Egg: 90% ultra-rare and 10% legendary.</p>
<h2 id="how">How We Checked These Odds</h2>
<p>Prices, release dates and odds come from the Adopt Me Fandom wiki and Gamersberg's egg pages, and we only show a number where both match. Gamersberg splits some legendary tiers into two lines, so we added those together before comparing.</p>
{faq_block("Adopt Me Eggs FAQ", eggs_faq())}
{left_out(["The pet pools of the Basic and Crystal Eggs, which change and are listed by only one wiki.", "Odds for individual pets inside a tier (for example each Gemstone Egg legendary), unless two sources give the same number.",
           "Older limited eggs such as the Japan, Ocean, Desert, Garden and Woodland Eggs, which we have not checked twice yet.", "The Tilcayo in the Gemstone Egg, listed by only one wiki."])}
{related([PETS, BUCKS, POT, AGES, FAQP])}
{src_list(["fdeggs", "gbeggs", "bxeggs"])}"""
    return wrap(EGGS, hero("Adopt Me <b>Eggs</b> and Odds", lede, links, "eggs"), inner)


# ---------------- neon ----------------
def neon_faq():
    return [("How do you make a Neon pet in Adopt Me?", "Raise four pets of the same kind to Full Grown, take them to the Neon Cave under the bridge between Adoption Island and the Neighborhood, and place one on each glowing circle. They fuse into one Neon pet."),
            ("How do you make a Mega Neon?", "Age four Neon pets of the same kind to Luminous, the last Neon age, and fuse them in the Neon Cave the same way."),
            ("How many pets do you need for a Mega Neon?", "Sixteen normal pets: four for each of the four Neons."),
            ("Does a Neon keep Fly and Ride?", "Yes. If any pet you fuse can fly or be ridden, the Neon or Mega Neon keeps that ability."),
            ("When were Neon and Mega Neon pets added?", "Neon pets arrived on July 13, 2019, and Mega Neons on April 17, 2020.")]


def neon_body():
    ps = [p for p in PL() if p.get("neon")]
    rows = [f'<tr data-grp="{p["r"]}"><td>{pname(p)}</td><td>{badge(p["r"])}</td><td>{esc(p["neon"][0])}</td><td>{esc(parts(p))}</td></tr>' for p in ps]
    tbl = table("neon-table", f"Neon glow colours for {len(ps)} popular pets (both sources agree)", ["Pet", "Rarity", "Glow colour", "Glowing parts"], rows)
    age = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in zip(AGES_N, AGES_NEON))
    lede = "How Neon and Mega Neon pets work in Adopt Me: where the Neon Cave is, how many pets you need, the Neon age names, and the glow colours of popular pets."
    links = [(AGES, "Pet ages"), (POT, "Potions"), (PETS, "Pets list"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<p class="lead">A Neon pet is a glowing version of a normal pet, and a Mega Neon is a Neon whose glow cycles through colours. Both are made by fusing pets in the Neon Cave, and both are the main long-term goal for many players. Here is the whole process, step by step.</p>
<h2 id="neon">How to Make a Neon Pet</h2>
<ol><li>Get four pets of the same kind, for example four Dogs.</li><li>Raise all four to Full Grown by completing needs, or use Age-Up Potions to speed it up.</li>
<li>Go to the Neon Cave, under the main bridge between Adoption Island and the Neighborhood.</li><li>Place each pet on one of the glowing circles. A pet that is not Full Grown will not fuse.</li>
<li>The four pets fuse into one Neon pet, which glows on certain parts of its body.</li></ol>
<p>The glow colour depends on the pet. If any of the four had friendship levels, those levels carry over to the new Neon.</p>
<h2 id="mega">How to Make a Mega Neon</h2>
<p>Neon pets keep aging, but their ages have new names. When four Neons of the same kind reach Luminous, the Neon version of Full Grown, place them in the Neon Cave the same way. They fuse into a Mega Neon that glows on the same parts as the Neon, but in colours that keep changing. Mega Neons were added on April 17, 2020, about nine months after Neons arrived on July 13, 2019.</p>
<div class="table-wrap"><table><caption>Normal and Neon age names</caption><thead><tr><th scope="col">Normal pet</th><th scope="col">Neon pet</th></tr></thead><tbody>{age}</tbody></table></div>
<p>A Neon needs the same number of tasks to reach each stage as a normal pet of the same rarity, so a Legendary Neon is as slow to raise as a Legendary pet.</p>
<h2 id="cost">What a Mega Neon Really Costs</h2>
<p>One Mega Neon uses four Neons, and each Neon uses four Full Grown pets, so you need sixteen copies of the same pet. For a Common pet from the free Starter Egg that is a fun project. For a trade-only legendary it is a huge undertaking, which is exactly why Mega Neon versions of old event pets are so rare.</p>
<h2 id="fly">Fly and Ride on Neon Pets</h2>
<p>You only need one Fly or Ride pet among the ones you fuse: the Neon (and later the Mega Neon) keeps the ability. You can also give a Neon a Ride-A-Pet or Fly-A-Pet Potion after it is made.</p>
<h2 id="colours">Neon Colours of Popular Pets</h2>
{tbl}
<p>Pets missing from this table are only described by one of our sources. Each pet page explains its own Neon look.</p>
{credit()}
<h2 id="tips">Our Tips for Neon Projects</h2>
<ul><li>Start with a Common or Uncommon pet. They need the fewest tasks, so your first Neon takes days rather than weeks.</li><li>Save Age-Up Potions from friendship levels for the slow Legendary and Ultra-Rare pets.</li>
<li>Make a list of the four pets you need before you start, so you are not surprised by one slow Legendary.</li><li>Fuse in one go: the cave needs all four pets at once.</li></ul>
{faq_block("Neon Pets FAQ", neon_faq())}
{left_out(["Glow colours for pets described by only one source.", "Which special pets cannot be made Neon; only one source lists them."])}
{related([AGES, POT, PETS, TRADE, FAQP])}
{src_list(["fdneon", "fdmega", "fdpets", "gbneon", "bxages"])}"""
    return wrap(NEON, hero("Adopt Me <b>Neon</b> and Mega Neon Pets", lede, links, "dragons"), inner)


# ---------------- ages ----------------
def ages_faq():
    return [("What are the pet ages in Adopt Me?", "Six. A pet starts as a Newborn, then becomes a Junior, Pre-Teen, Teen and Post-Teen before it is finally Full Grown. On a Neon the six steps are named Reborn, Twinkle, Sparkle, Flare, Sunshine, then Luminous."),
            ("How do pets age up in Adopt Me?", "By completing their needs, such as feeding, sleeping, showers and trips to school or the campsite. Enough completed needs move a pet to its next age."),
            ("Do legendary pets take longer to grow?", "Yes. The higher the rarity, the more tasks each age needs, so a Legendary is the slowest pet to raise."),
            ("What happens after Full Grown?", "The pet starts filling a Friendship Bar. Each full level gives you an Age-Up Potion to use on another pet."),
            ("Can you use an Age-Up Potion on a Full Grown pet?", "No. It works on any pet that is not Full Grown yet, but not on eggs or Full Grown pets.")]


def ages_body():
    rows = "".join(f"<tr><td>{i + 1}</td><td>{a}</td><td>{b}</td><td>{t}</td></tr>" for i, (a, b, t) in enumerate(zip(AGES_N, AGES_NEON, TRICKS)))
    lede = "How aging works in Adopt Me: the six pet ages, the matching Neon ages, the trick each age unlocks, how rarity changes the grind and what Friendship Levels give you."
    links = [(NEON, "Neon guide"), (POT, "Potions"), (BUCKS, "Bucks"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<p class="lead">Every pet in Adopt Me starts as a Newborn and grows up as you look after it. Growing pets matters for more than looks: Full Grown is the stage you need for Neon pets, and each new age unlocks a trick. Here is how the system works.</p>
<h2 id="stages">The Six Pet Ages</h2>
<div class="table-wrap"><table><caption>Pet ages, Neon ages and the standard trick for each (checked {CH})</caption><thead><tr><th scope="col">#</th><th scope="col">Normal age</th><th scope="col">Neon age</th><th scope="col">Trick unlocked</th></tr></thead><tbody>{rows}</tbody></table></div>
<p>Some pets swap the standard trick for a special one, such as Shadow Breath on the Shadow Dragon or Frost Breath on the Frost Dragon. Each pet page lists its tricks where two sources agree.</p>
<h2 id="tasks">How Pets Age Up</h2>
<p>Pets age by completing needs: hungry, thirsty, sleepy, dirty, bored, school, camping and more. Each completed need adds progress, and enough progress moves the pet to the next age. Needs also pay Bucks, so raising pets and earning money happen at the same time. See the <a href="{BUCKS}">Bucks guide</a> for what each need pays.</p>
<h2 id="rarity">Rarity Changes the Grind</h2>
<p>The higher a pet's rarity, the more tasks each age needs. A Common pet grows up quickly, while a Legendary takes many times longer. Neon pets follow the same rule, so a Legendary Neon is just as slow to take to Luminous. If you are planning a Neon, this is the single biggest factor in how long it will take.</p>
<h2 id="potions">Speeding It Up With Potions</h2>
<p>An Age-Up Potion adds 30 tasks of progress to a pet that is not Full Grown. The Tiny Age Potion adds 3 tasks. Neither works on eggs or Full Grown pets. Because higher rarities need more tasks, potions save the most time on Legendary and Ultra-Rare pets. More in our <a href="{POT}">potions guide</a>.</p>
<h2 id="friend">Friendship Levels After Full Grown</h2>
<p>Once a pet is Full Grown it stops aging and starts filling a Friendship Bar instead. Every full level gives you an Age-Up Potion, which you can then use on a younger pet. Friendship Levels were added on July 13, 2023. When you fuse pets into a Neon or Mega Neon, their levels carry over.</p>
<h2 id="tips">Our Aging Tips</h2>
<ul><li>Put a bed, a shower and food and water bowls in your house so the common needs can be done at home.</li><li>Work on the pet that is closest to its next age when you only have a few minutes.</li>
<li>Spend Age-Up Potions on the pet that needs the most tasks, not the one you happen to be holding.</li><li>Use the Task Board: its daily tasks reward Bucks and a prize while you age pets anyway.</li></ul>
{faq_block("Pet Ages FAQ", ages_faq())}
{left_out(["Exact task counts per age for each rarity: the sources we checked do not give one matching table.", "Pet Pen numbers, which only one source covers in detail."])}
{related([NEON, POT, BUCKS, PETS, FAQP])}
{src_list(["fdpets", "bxages", "gbneon", "fdxp", "gbpot"])}"""
    return wrap(AGES, hero("Adopt Me <b>Pet Ages</b> and Aging", lede, links, "starters"), inner)


# ---------------- potions ----------------
POTS_AGE = [("Tiny Age Potion", "3 tasks", "Guide achievements, pet age-up rewards"), ("Age-Up Potion", "30 tasks", "Friendship levels, pet age-up rewards"),
            ("Sugar Skull Potion", "45 tasks", "Retired; trading only"), ("Super Age-Up Potion", "183 tasks", "Was 225 Robux; no longer sold")]
POTS_SKY = [("Big Head Potion", "10 Bucks", "Gives you a bigger head"), ("Hyperspeed Potion", "40 Bucks", "Makes you walk faster; stacks"),
            ("Anti-gravity Potion", "99 Bucks", "Makes you jump higher; stacks"), ("Small Sip Potion", "250 Bucks", "Shrinks a pet for a while"),
            ("Big Brew Potion", "350 Bucks", "Makes a pet bigger for a while"), ("Grow Potion", "395 Bucks", "Makes you bigger"), ("Translucent Tea Potion", "600 Bucks", "Makes a pet see-through for a while")]


def pot_faq():
    return [("How much is a Fly Potion in Adopt Me?", "The Fly-A-Pet Potion costs 255 Robux and the Ride-A-Pet Potion 130 Robux, both in the Sky Castle or the Shop menu. Each one works on one pet, forever."),
            ("How many tasks does an Age-Up Potion give?", "It adds 30 tasks' worth of growth in one go. Eggs and pets that are already Full Grown can't take it."),
            ("How do you get free Age-Up Potions?", "Raise a pet to Full Grown and keep doing its needs. Every full Friendship Level gives you one Age-Up Potion."),
            ("Where do you buy potions in Adopt Me?", "Most fun potions are sold for Bucks in the Sky Castle. Ride and Fly Potions cost Robux. Age potions mostly come from rewards rather than a shop."),
            ("Can you trade potions?", "Most potions can be traded, including Ride and Fly Potions. The Instant Hatch Potion cannot.")]


def pot_body():
    r1 = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in POTS_AGE)
    r2 = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in POTS_SKY)
    lede = "Every Adopt Me potion worth knowing: Ride and Fly Potions, the age potions that skip tasks, and the Sky Castle potions you buy with Bucks, with prices checked twice."
    links = [(AGES, "Pet ages"), (NEON, "Neon guide"), (BUCKS, "Earn Bucks"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<p class="lead">Potions in Adopt Me do three main jobs: they give a pet the power to fly or be ridden, they skip part of the aging grind, or they just do something silly for a few minutes. Here are the ones players ask about most, with prices where two sources agree.</p>
<h2 id="ride-fly">Ride-A-Pet and Fly-A-Pet Potions</h2>
<p>These are the two potions everyone wants. Feed a Ride-A-Pet Potion to a pet and you can ride it forever; a Fly-A-Pet Potion lets it fly forever. The Ride Potion costs <strong>130 Robux</strong> and the Fly Potion <strong>255 Robux</strong>, in the Sky Castle or the Shop menu. Each potion works on one pet only, and players, babies and eggs cannot drink them. A pet that has both is called a "fly ride" pet, and when you fuse pets into a Neon, just one fly or ride pet among them passes the power on.</p>
<h2 id="age">Age Potions</h2>
<div class="table-wrap"><table><caption>Adopt Me age potions (checked {CH})</caption><thead><tr><th scope="col">Potion</th><th scope="col">Progress</th><th scope="col">How to get it</th></tr></thead><tbody>{r1}</tbody></table></div>
<p>None of the age potions work on eggs or Full Grown pets. The Age-Up Potion is the one you will use most, because every Friendship Level on a Full Grown pet gives you one for free. Save them for Legendary and Ultra-Rare pets, which need the most tasks per age.</p>
<h2 id="sky">Sky Castle Potions</h2>
<div class="table-wrap"><table><caption>Sky Castle potions bought with Bucks</caption><thead><tr><th scope="col">Potion</th><th scope="col">Price</th><th scope="col">What it does</th></tr></thead><tbody>{r2}</tbody></table></div>
<p>These are cheap fun items rather than progress. Several of them also drop as pet age-up rewards, so check your backpack before you buy.</p>
<h2 id="hatch">Instant Hatch Potion</h2>
<p>The Instant Hatch gamepass costs 35 Robux. With it, an egg that has not hatched yet can be hatched straight away with an Instant Hatch Potion, which is used up after one go and cannot be traded.</p>
<h2 id="tips">Our Potion Tips</h2>
<ul><li>Buy Ride and Fly Potions for a pet you plan to keep, or for one of the four pets you are about to make Neon.</li><li>Do not drink Age-Up Potions on Common pets unless you are rushing a Neon; they go further on rarer pets.</li>
<li>Many potions turn up as rewards when pets age up, so the cheap Sky Castle ones are rarely worth farming Bucks for.</li></ul>
{faq_block("Adopt Me Potions FAQ", pot_faq())}
{left_out(["The November 2026 renaming of the Age-Up Potion to XP Potion and the new Bonus potions: only one source covers them so far.", "Whether the Super Age-Up Potion will return; one source says it may, another lists it as retired.",
           "The older Ride-A-Pet price of 150 Robux, which one Fandom page still mentions; the potion's own page and Bloxodes both say 130 Robux now."])}
{related([AGES, NEON, BUCKS, TRADE, FAQP])}
{src_list(["fdpot", "fdride", "fdfly", "fdxp", "gbpot", "bxpot"])}"""
    return wrap(POT, hero("Adopt Me <b>Potions</b> Guide", lede, links, "magic"), inner)


# ---------------- trading ----------------
def trade_faq():
    return [("How do you trade in Adopt Me?", "Click the player, choose Trade and wait for them to accept. Add items with the plus button, wait for the short countdown, and both press Accept."),
            ("How many items can you trade at once?", "Up to 18 each. The limit was 4 at first, rose to 9 on November 5, 2020, and to 18 on May 5, 2023."),
            ("How do you get the Trade License?", "Take the test at the Safety Hub on Adoption Island. You decide whether three scenarios are safe or scams, and you can retry until you pass."),
            ("Do you need a Trade License?", "Only to trade Ultra-Rare and Legendary items. It also lets you see your recent trades and report scammers."),
            ("What does the unfair trade warning mean?", "The game thinks the trade is lopsided. One player is warned that scamming can get them banned and the other that they might be getting scammed.")]


def trade_body():
    lede = "How trading works in Adopt Me: sending a trade, the 18-item limit, the Trade License test, the unfair-trade warning, the Trading Hub and how to stay safe. No made-up values."
    links = [(PETS, "Pets list"), (NEON, "Neon pets"), (FAQP, "FAQ"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<p class="lead">Trading is how most players get the pets they cannot hatch any more. The system has a few rules and safety checks that are worth knowing before you put a legendary on the table. This page covers how it works; it does not list trade values, because those change constantly and the value sites rarely agree.</p>
<h2 id="how">How a Trade Works</h2>
<ol><li>Select the other player, pick <strong>Trade</strong> from the menu and wait for them to say yes or no.</li><li>Add items with the green plus button. Click an item in the window to take it back out.</li>
<li>A short countdown restarts every time either side changes the offer, so nobody can accept by accident right after a swap.</li><li>When it ends, both players press Accept. Leaving the game or pressing Decline cancels the trade.</li></ol>
<h2 id="limit">How Many Items You Can Trade</h2>
<p>Each player can put up to <strong>18 items</strong> in one trade. It started at 4, went up to 9 with the trading update of November 5, 2020, and doubled to 18 on May 5, 2023, when trade chat notifications were added as well.</p>
<h2 id="license">The Trade License</h2>
<p>You need a Trade License to trade Ultra-Rare and Legendary items. Get it by taking the short test at the Safety Hub on Adoption Island: you see three scenarios and decide whether each one is safe or a scam. If you get one wrong you can simply try again. Hold the license and tap the screen to see your trades from the last 30 days and to report a scammer.</p>
<h2 id="unfair">The Unfair-Trade Warning</h2>
<p>If the game judges a trade to be very lopsided, it shows a pop-up. The player getting the better deal is reminded that scamming is a bannable offence, and the other player is warned that they might be getting scammed. Treat it as a reason to stop and double-check, not as a value calculator.</p>
<h2 id="hub">The Trading Hub</h2>
<p>The Trading Hub lets you post a trade listing that players in every server can see and make offers on. It is the easiest way to find a specific pet without hopping between servers.</p>
<h2 id="safe">Our Safety Rules</h2>
<ul><li>Only ever trade through the trade window. "Trust trades", drop trades and promises to pay later are how most pets get stolen.</li><li>Never share your password or log in through a link someone sends you.</li>
<li>Check two different live value lists before a big trade, and remember they are opinions, not official prices.</li><li>Got scammed anyway? Use your Trade License to report that trade.</li></ul>
<h2 id="values">Why We Do Not List Values</h2>
<p>Adopt Me has no official value list. Community sites each run their own, they disagree with each other, and they change every week as new pets arrive and old ones get made into Neons. Rather than publish a number that is out of date tomorrow, our pet pages tell you how rare a pet is and whether you can still get it, which is what really drives what people will offer.</p>
{faq_block("Adopt Me Trading FAQ", trade_faq())}
{left_out(["Trade values and demand ratings.", "The Trading Hub listing price and extra slot cost, which only one source lists.", "The backpack-viewing feature details, covered by only one source."])}
{related([PETS, NEON, CODES, GUIDE, FAQP])}
{src_list(["fdtrade", "fdlic", "gbtrade"])}"""
    return wrap(TRADE, hero("Adopt Me <b>Trading</b> Guide", lede, links, "legends"), inner)


# ---------------- bucks ----------------
NEEDS = [("Sleepy", 10), ("Hungry", 12), ("Thirsty", 12), ("Dirty", 15), ("Catch", 12), ("Potty", 12), ("Ride", 12), ("Walk", 12), ("Pet Me", 12),
         ("Bored", 20), ("School", 20), ("Beach Party", 20), ("Salon", 20), ("Pizza Party", 20), ("Camping", 16)]


def bucks_faq():
    return [("How do you get Bucks fast in Adopt Me?", "Do needs for several pets at once, especially the 20-Bucks location needs, and finish your Task Board tasks every day for 25 Bucks each plus a prize."),
            ("Which need gives the most Bucks?", "The location needs such as School, Salon, Bored, Beach Party and Pizza Party give 20 Bucks each, more than feeding or sleeping."),
            ("How much does the Task Board pay?", "25 Bucks for each of the first three daily tasks, plus a rotating prize such as a gift or an egg."),
            ("Are there codes for free Bucks?", "Not right now. Adopt Me codes are rare and have mostly given stickers or boosts. See our Adopt Me codes page for the latest."),
            ("Can you buy Bucks with Robux?", "Yes, Bucks are sold for Robux in the shop, but every egg and most items can be bought with Bucks you earn by playing.")]


def bucks_body():
    rows = "".join(f"<tr><td>{a}</td><td data-sort='{b}'>{b} Bucks</td></tr>" for a, b in sorted(NEEDS, key=lambda x: -x[1]))
    lede = "How to earn Bucks in Adopt Me without spending Robux: what each pet need pays, the Task Board, jobs, Star Rewards and the habits that add up to the most Bucks."
    links = [(EGGS, "What to spend on"), (CODES, "Adopt Me codes"), (GUIDE, "Beginner guide"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<p class="lead">Bucks are Adopt Me's main currency. You spend them on eggs, food, toys, vehicles, houses and furniture, and you earn them simply by playing. Here is where they come from and how to earn more in the same amount of time.</p>
<h2 id="needs">Bucks From Pet and Baby Needs</h2>
<p>Most Bucks come from completing needs for your pets (and babies). Each need pays a fixed amount:</p>
{table("needs", f"Bucks per completed need (checked {CH})", ["Need", "Reward"], [rows])}
<p>Location needs, the ones that send you to a building or area, pay the most. They take longer to finish than feeding or sleeping, but they pay almost double, so they are worth the walk.</p>
<h2 id="task">The Task Board</h2>
<p>The Task Board gives you daily tasks such as completing needs on a pet of a certain rarity or visiting other players' homes. Each of the first three pays 25 Bucks, and finishing them also gives a prize that changes every day. During the Christmas Event (2026) there are extra event tasks that reward Uplifting Presents instead.</p>
<h2 id="jobs">Jobs</h2>
<p>You can take a job at places like the Pizza Shop or the Salon and earn Bucks for working there. It is a useful extra when your pets have no needs, but needs and the Task Board pay better for the time.</p>
<h2 id="stars">Stars and Daily Logins</h2>
<p>Logging in each day earns 1 Star. Stars are spent in the Star Rewards shop, which since September 11, 2026 sells items for fixed Star prices, from 1 Star for small potions and gifts up to 28 Stars for the Gemstone Egg. Stars are not Bucks, but they buy things you would otherwise pay Bucks for.</p>
<h2 id="spend">What to Spend Bucks On First</h2>
<ol><li>Food and drink for your pets, so needs never stall.</li><li>A Cracked Egg (350 Bucks) or Pet Egg (600 Bucks) for more pets to raise.</li><li>Save for the Royal Egg (1,450 Bucks) if you want the best legendary chance.</li><li>Furniture that completes needs at home, such as a bed, a shower and food bowls, so you do not have to travel.</li></ol>
<h2 id="tips">Our Bucks Tips</h2>
<ul><li>Stock food, drinks and a bed at home so quick needs never send you across the map.</li><li>Do your Task Board every day; the prizes are often worth more than the Bucks.</li><li>Ignore "free Bucks generators". They are scams that want your password.</li></ul>
{faq_block("Adopt Me Bucks FAQ", bucks_faq())}
{left_out(["The daily Bucks cap and double-Bucks weekend amounts, which only one source gives.", "Exact job pay rates, listed by only one source.", "Robux-to-Bucks bundle prices, which we did not check twice."])}
{related([EGGS, CODES, GUIDE, AGES, FAQP])}
{src_list(["fdbucks", "bxneeds", "fdtask", "bxtask", "fdjobs", "fdstar", "bxstar"])}"""
    return wrap(BUCKS, hero("Adopt Me <b>Bucks</b> Guide", lede, links, "pets"), inner)


# ---------------- christmas 2026 ----------------
XITEMS = [("Strawberry Hatchlings", "Pet", "Legendary", "1,000 Robux"), ("Twin Strawberry Crib", "Item", "—", "1,000 Bucks"), ("Strawberry Stroller", "Stroller", "Rare", "12,000 Gingerbread"),
          ("Strawberry Pacifier", "Item", "Rare", "6,000 Gingerbread"), ("Clockwork Mouse", "Pet", "Common", "4,500 Gingerbread"), ("Teddy Bear Friend", "Pet", "Uncommon", "11,000 Gingerbread"),
          ("Ezo Flying Squirrel", "Pet", "Ultra-Rare", "70,000 Gingerbread"), ("Pinecone Leash", "Item", "Common", "750 Gingerbread"), ("Gift Bow", "Item", "Common", "900 Gingerbread"),
          ("Back Gift Pile", "Item", "Uncommon", "1,400 Gingerbread"), ("Teddy Bear Hood", "Item", "Rare", "5,200 Gingerbread")]


def xmas_faq():
    return [("When did the Adopt Me Christmas update 2026 come out?", "Week 1, called Mistletoe Mimics, went live around midday Eastern Time on Saturday, December 5, 2026. The sources we checked put week 1 running until December 11."),
            ("What are the new pets in the Adopt Me Christmas update?", "Four. The Legendary Strawberry Hatchlings cost 1,000 Robux, and the other three use Gingerbread: the Common Clockwork Mouse is 4,500, the Uncommon Teddy Bear Friend 11,000 and the Ultra-Rare Ezo Flying Squirrel 70,000."),
            ("How do you get Gingerbread fast?", "Play the Mistletoe Mimics minigame in the Toy Store, place Uplifting Presents under other players' Christmas trees, and do the ice skating. The 1.25x multiplier (50 Robux) helps but is optional."),
            ("How much Gingerbread do you need for everything?", "111,750 Gingerbread buys every Gingerbread pet and item in week 1, according to two separate guides."),
            ("Does Gingerbread carry over?", "No. It is an event currency, so spend it before the Winter Event ends.")]


def xmas_body():
    by = PBY()
    rows = []
    for nm, ty, rr, pr in XITEMS:
        p = by.get(nm)
        cell = pname(p) if p else esc(nm)
        rows.append(f'<tr><td>{cell}</td><td>{esc(ty)}</td><td>{badge(rr) if rr in RAR_COL else "—"}</td><td>{esc(pr)}</td></tr>')
    tbl = table("xmas-items", f"Everything new in Christmas 2026 week 1 (checked {CH})", ["Pet or item", "Type", "Rarity", "Price"], rows, sortable=False)
    xp = [by[x] for x in ("Strawberry Hatchlings", "Clockwork Mouse", "Teddy Bear Friend", "Ezo Flying Squirrel")]
    strip = "".join(f'<li><a class="am-tchip" href="{p["path"]}">{pthumb(p, 40)}<span>{esc(p["n"])}</span></a></li>' for p in xp)
    lede = "Everything in the Adopt Me Christmas update 2026, week 1 (Mistletoe Mimics): the four new pets, every item and price, how to earn Gingerbread fast and what to buy first."
    links = [(PETS, "Pets list"), (EGGS, "Eggs"), (CODES, "Codes"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<p class="lead">The 2026 Christmas event in Adopt Me started on Saturday, December 5, 2026, with week 1, called <strong>Mistletoe Mimics</strong>. It went live around midday Eastern Time and, according to the sources we checked, week 1 runs until Thursday, December 11. It brings four pets, a Toy Store full of Gingerbread items, a hide-and-seek minigame and snow across Adoption Island. Everything below was confirmed by at least two sources.</p>
<h2 id="pets">The Four New Pets</h2>
<ul class="rv-tw rv-strip">{strip}</ul>
<p>The <a href="{by['Strawberry Hatchlings']['path']}">Strawberry Hatchlings</a> are the Legendary Robux pet, twin baby bat dragons from the NPC Barbara, for 1,000 Robux. The other three are bought with Gingerbread at the Toy Store: the <a href="{by['Clockwork Mouse']['path']}">Clockwork Mouse</a> (Common), the <a href="{by['Teddy Bear Friend']['path']}">Teddy Bear Friend</a> (Uncommon) and the <a href="{by['Ezo Flying Squirrel']['path']}">Ezo Flying Squirrel</a> (Ultra-Rare), the big prize of the week.</p>
<h2 id="items">Every New Pet and Item With Prices</h2>
{tbl}
<p>Buying every Gingerbread pet and item costs 111,750 Gingerbread in total. The Ezo Flying Squirrel alone is 70,000 of that, so decide early whether it is your goal. The stroller is listed as the Strawberry Stroller by two guides; one wiki calls it the Strawberry Basket Stroller.</p>
{credit()}
<h2 id="gingerbread">How to Earn Gingerbread</h2>
<p>Gingerbread is the event currency. It buys almost everything new, and it does not carry over once the Winter Event is over. The three main ways to earn it in week 1:</p>
<ul><li><strong>Mistletoe Mimics</strong>: the new minigame in the Toy Store. Both sides earn Gingerbread, so every round pays something.</li>
<li><strong>Uplifting Presents</strong>: place presents under the Christmas trees in other players' Pet Pens to earn Gingerbread. Billy sells them for 500 Bucks each, up to three per day.</li>
<li><strong>Ice skating</strong>: snow covers the island and there are skating races on the frozen lake.</li></ul>
<p>A 1.25x Gingerbread multiplier costs 50 Robux and lasts for the whole event. A growing pile of bonus Gingerbread also builds up for you to collect.</p>
<h2 id="mimics">How Mistletoe Mimics Works</h2>
<p>Mistletoe Mimics is a prop-hunt game across three floors of the Toy Store. Players are split into Hiders and Seekers. Hiders turn into a random object, such as a toy or a piece of furniture, and can reroll to become something else. Seekers carry a candy cane and swing it at objects to find hidden players. Both roles earn Gingerbread, and Hiders earn more the longer they stay hidden. Two guides say a new round starts about every six minutes; one wiki says ten, so we go with the majority but expect it may change.</p>
<h2 id="extras">Other Christmas Additions</h2>
<ul><li>Pet Pens now have Christmas trees you can decorate, which is also where friends leave Uplifting Presents.</li><li>The Advent Calendar opened on December 1. Opening twenty doors in total unlocks the Fairy Sleigh Stroller.</li>
<li>Snow covers Adoption Island for the season.</li></ul>
<h2 id="plan">What to Buy First (Our Take)</h2>
<p>If you want everything, start with the cheap Clockwork Mouse and Pinecone Leash so you have something early, then save hard for the Ezo Flying Squirrel. If you only want one pet, skip the accessories and go straight for the squirrel. More pets usually arrive in later weeks of the Winter Event, so keep a little Gingerbread back rather than spending every last piece on day one.</p>
{faq_block("Adopt Me Christmas 2026 FAQ", xmas_faq())}
{left_out(["The event end date: one wiki gives January 2, 2027, while the update notes as reported by the guides we read do not give one.", "The exact start minute: sources say between 12:05 and 12:15 PM ET.",
           "Gingerbread amounts per activity, the minigame's maximum payout and the Ezo Flying Squirrel throwing activity, each covered by only one source.", "Pets and items for later weeks, which are not out yet."])}
{related([PETS, EGGS, CODES, BUCKS, FAQP])}
{src_list(["fdxmas", "bloxb", "rosen", "roonby", "techno", "bloxdesk", "fdgb"])}"""
    return wrap(XMAS, hero("Adopt Me <b>Christmas Update 2026</b>", lede, links, "xmas"), inner)


# ---------------- beginner guide ----------------
def guide_faq():
    return [("What should I do first in Adopt Me?", "Follow the opening steps to get your free Starter Egg, hatch it by caring for it, then start earning Bucks from your pet's needs."),
            ("How do I get my first legendary in Adopt Me?", "Save Bucks for eggs (the Royal Egg has the best legendary chance), log in daily for Stars toward the Gemstone Egg, or trade once you have pets people want."),
            ("Is Adopt Me free to play?", "Yes. Robux buy shortcuts like Ride and Fly Potions and some event pets, but eggs, houses and most items can be bought with Bucks you earn by playing."),
            ("How do I make my pet fly?", "Feed it a Fly-A-Pet Potion, which costs 255 Robux, or trade for a pet that already flies."),
            ("Who makes Adopt Me?", "Adopt Me is made by Uplift Games and is played on Roblox.")]


def guide_body():
    lede = "New to Adopt Me? Your first hour, step by step: hatching your first pet, earning Bucks, raising pets, making your first Neon, trading safely and what to save for."
    links = [(BUCKS, "Earn Bucks"), (EGGS, "Eggs"), (TRADE, "Trading"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<p class="lead">Adopt Me is a Roblox game about raising pets, decorating a house and trading with other players. There is no way to lose, so the "goal" is whatever you want it to be: a dream pet, a full Neon collection or a huge house. Here is how to get going quickly.</p>
<h2 id="start">Step 1: Hatch Your First Pet</h2>
<p>New players get a free Starter Egg. Carry it and complete its needs, and after three tasks it hatches into a Cat, Dog or another common pet. From then on, needs keep popping up above your pet's head: food, water, sleep, a bath, a trip to school and more.</p>
<h2 id="bucks">Step 2: Earn Bucks While You Raise It</h2>
<p>Every completed need pays Bucks, from 10 for sleeping up to 20 for location needs like school or the salon. Do your three daily Task Board tasks for 25 Bucks each and a prize. Our <a href="{BUCKS}">Bucks guide</a> lists every need.</p>
<h2 id="eggs">Step 3: Buy More Eggs</h2>
<p>Once you have a few hundred Bucks, buy a Cracked Egg (350 Bucks) or Pet Egg (600 Bucks) in the Nursery. Every new pet brings its own needs, and every need pays Bucks. Save up for the Royal Egg (1,450 Bucks) if you want the best legendary odds. See the <a href="{EGGS}">eggs page</a> for every egg and its odds.</p>
<h2 id="grow">Step 4: Grow Pets and Make a Neon</h2>
<p>Pets go from Newborn to Full Grown in six ages. Four Full Grown pets of the same kind can be fused into a Neon in the Neon Cave under the bridge. Your free Cat or Dog is the perfect first Neon because Common pets grow up fastest. Read the <a href="{NEON}">Neon guide</a> and the <a href="{AGES}">pet ages guide</a>.</p>
<h2 id="trade">Step 5: Start Trading (Safely)</h2>
<p>Pass the Trade License test at the Safety Hub so you can trade Ultra-Rare and Legendary pets. Only trade through the trade window, never give your password to anyone, and ignore "free Bucks" or "legendary code" offers: they are always scams. Our <a href="{TRADE}">trading guide</a> explains the rest.</p>
<h2 id="daily">Step 6: Build a Daily Routine</h2>
<ul><li>Log in for your daily Star.</li><li>Clear the Task Board.</li><li>Do needs for several pets at once.</li><li>Check the current event, such as the <a href="{XMAS}">Christmas 2026 update</a>, for limited pets.</li><li>Look at our <a href="{CODES}">Adopt Me codes</a> page now and then.</li></ul>
<h2 id="mistakes">Beginner Mistakes to Avoid</h2>
<ul><li>Spending all your Bucks on furniture before you have enough pets to earn more.</li><li>Using Age-Up Potions on Common pets when a Legendary would benefit more.</li><li>Accepting trades because of the other player's promises. If it is not in the window, it is not part of the deal.</li></ul>
{faq_block("Adopt Me Beginner FAQ", guide_faq())}
{related([BUCKS, EGGS, NEON, TRADE, PETS, FAQP])}
{src_list(["game", "fdpets", "fdbucks", "bxneeds", "fdeggs", "gbeggs", "fdlic", "gbtrade"])}"""
    return wrap(GUIDE, hero("Adopt Me <b>Beginner Guide</b>", lede, links, "starters"), inner)


# ---------------- FAQ ----------------
def faq_all():
    return [
        ("What are the rarities in Adopt Me?", "Adopt Me splits pets into five tiers—Common, Uncommon, Rare, Ultra-Rare, and Legendary—color-coded white, green, blue, purple, and orange since April 2026."),
        ("What is the rarest pet in Adopt Me?", "Uplift does not publish an official rarity chart, so traders treat retired event and old-egg pets like the Shadow Dragon, Bat Dragon, and Giraffe as the scarcest."),
        ("Which legendary pets can you still get?", "Currently obtainable legendaries on our list include the Unicorn and Dragon (Retired Egg), Golden and Diamond Dragon (Star-bought Gemstone Egg), Alicorn (Cracked, Pet, and Royal Eggs), and the Christmas event's Strawberry Hatchlings."),
        ("What is the best egg in Adopt Me?", "Among Bucks eggs, the 1,450-Bucks Royal Egg offers the top legendary rate at 8%, while the daily-login Gemstone Egg (28 Stars) splits 10% legendary and 90% ultra-rare."),
        ("What is the current egg in Adopt Me?", "The active gumball-machine egg is the 750-Bucks Fairytale Egg, which took over from the Endangered Egg on August 29, 2026."),
        ("How do you make a Neon pet in Adopt Me?", "Grow four matching pets to Full Grown, visit the Neon Cave beneath the bridge linking Adoption Island to the Neighborhood, and place them on the four glowing pads to combine them."),
        ("How many pets do you need for a Mega Neon?", "You need 16 regular copies of the same pet—enough to build four separate Luminous Neons."),
        ("What are the pet ages in Adopt Me?", "Standard pets progress through six stages (Newborn, Junior, Pre-Teen, Teen, Post-Teen, Full Grown), while Neons use Reborn, Twinkle, Sparkle, Flare, Sunshine, and Luminous."),
        ("How much is a Fly Potion in Adopt Me?", "In the Shop menu or Sky Castle, a Fly-A-Pet Potion runs 255 Robux and a Ride-A-Pet Potion runs 130 Robux; each permanently upgrades one pet."),
        ("How many tasks does an Age-Up Potion give?", "One Age-Up Potion grants 30 tasks of aging immediately, though you cannot feed it to eggs or Full Grown pets."),
        ("How do you get the Trade License?", "Visit the Adoption Island Safety Hub and pass the three-scenario scam quiz; if you miss a question, you can retake it right away."),
        ("How many items can you trade at once?", "Each player can put up to 18 items in a single trade window—expanded from 4 to 9 on November 5, 2020, and to 18 on May 5, 2023."),
        ("How do you get Bucks fast in Adopt Me?", "Stack needs across multiple pets at once—prioritizing 20-Bucks location tasks—and complete daily Task Board goals for 25 Bucks apiece plus a bonus reward."),
        ("When did the Adopt Me Christmas update 2026 come out?", "Week 1 (Mistletoe Mimics) launched around noon Eastern on Saturday, December 5, 2026, running through December 11 according to the sources we checked."),
        ("What are the new pets in the Adopt Me Christmas update?", "Four holiday pets arrived in Week 1. The Legendary Strawberry Hatchlings cost 1,000 Robux. For Gingerbread, you can get the Common Clockwork Mouse at 4,500, the Uncommon Teddy Bear Friend at 11,000, or the Ultra-Rare Ezo Flying Squirrel at 70,000."),
        ("Are there codes for free Bucks?", "No active Bucks codes exist right now—official Adopt Me codes rarely appear and usually award stickers or temporary boosts."),
    ]


def faqp_body():
    lede = "Quick answers to the most asked Adopt Me questions: pets, rarities, eggs, Neons, aging, potions, trading, Bucks, codes and the Christmas 2026 update, each with a link."
    links = [(PETS, "Pets list"), (EGGS, "Eggs"), (XMAS, "Christmas 2026"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<p class="lead">The questions we see most about Adopt Me, answered in a line or two. Each answer links to the full guide, and every fact matched in at least two sources on {CH}.</p>
{faq_block("Adopt Me FAQ", faq_all())}
<h2 id="more">Where to Go Next</h2>
<ul><li><a href="{PETS}">Adopt Me pets list</a>: 40 popular pets with rarity, origin and status.</li><li><a href="{EGGS}">Eggs and odds</a>: every egg we could check twice.</li>
<li><a href="{NEON}">Neon and Mega Neon guide</a> and <a href="{AGES}">pet ages</a>.</li><li><a href="{POT}">Potions</a>, <a href="{TRADE}">trading</a> and <a href="{BUCKS}">Bucks</a>.</li>
<li><a href="{XMAS}">Christmas update 2026</a> and <a href="{CODES}">Adopt Me codes</a>.</li></ul>
<p>Spotted something out of date? Adopt Me updates every week, and the in-game shop is always right. We re-check these pages against our sources after each big update.</p>
{related([PETS, EGGS, NEON, TRADE, XMAS, GUIDE])}
{src_list(["game", "fdpets", "gbpets", "bxpets", "fdeggs", "gbeggs", "fdtrade", "fdxmas", "bloxb"])}"""
    return wrap(FAQP, hero("Adopt Me <b>FAQ</b>", lede, links, "legends"), inner)


# ---------------- hub ----------------
CARDS = [(PETS, "pets", "pets"), (EGGS, "eggs", "eggs"), (NEON, "neon", "dragons"), (AGES, "ages", "starters"), (POT, "pot", "magic"), (TRADE, "trade", "legends"),
         (BUCKS, "bucks", "eggs"), (XMAS, "xmas", "xmas"), (GUIDE, "guide", "starters"), (CODES, "codes", "magic"), (FAQP, "faq", "legends")]


def hub_faq():
    return [
        ("What is Adopt Me?", "Adopt Me! is Uplift Games' Roblox pet-raising and trading experience where you hatch eggs, decorate homes, grow pets across six age tiers, and fuse Neons and Mega Neons."),
        ("What are the rarities in Adopt Me?", "Pets fall into five rarity tiers—Common (white), Uncommon (green), Rare (blue), Ultra-Rare (purple), and Legendary (orange)—matching the April 2026 in-game palette."),
        ("How do you make a Neon pet in Adopt Me?", "Level four identical pets to Full Grown, head into the Neon Cave under the Adoption Island bridge, and set one on each pad to merge them into a Neon."),
        ("What are the new pets in the Adopt Me Christmas update?", "The Christmas 2026 launch brought four pets: the 1,000-Robux Strawberry Hatchlings plus three Gingerbread pets (Clockwork Mouse at 4,500, Teddy Bear Friend at 11,000, and Ezo Flying Squirrel at 70,000)."),
        ("Are trade values on this wiki?", "No—community trade value charts shift weekly and often contradict one another, so this wiki focuses on verified rarity tiers and current availability."),
    ]

def hub_body():
    ps = PL(); es = EL()
    sub = {"pets": f"{len(ps)} pets with pages", "eggs": f"{len(es)} eggs and odds", "neon": "Neon Cave, Mega Neons", "ages": "Six ages, tricks", "pot": "Ride, Fly, Age-Up",
           "trade": "License, limits, safety", "bucks": "Needs, Task Board, Stars", "xmas": "Mistletoe Mimics, week 1", "guide": "Your first hour", "codes": "Codes and free Bucks", "faq": "Quick answers"}
    def card(p, k, bg):
        im = f'<img src="{_ver(HERO[bg])}" alt="" width="640" height="320" loading="lazy" decoding="async">'
        return f'<article class="hc"><div class="hc-m" aria-hidden="true">{im}</div><div class="hc-b"><div class="hc-k"><span>{esc(sub[k])}</span></div><h3><a href="{p}">{esc(NAMES[p])}</a></h3></div></article>'
    cards = "".join(card(*x) for x in CARDS)
    stats = HK.stats([(str(len(ps)), "pet pages"), (str(sum(1 for p in ps if p.get("img"))), "with pictures"), (str(len(es)), "eggs"), ("5", "rarities"), ("6", "pet ages")])
    by = PBY()
    feat = [by[x] for x in ("Shadow Dragon", "Bat Dragon", "Frost Dragon", "Giraffe", "Owl", "Parrot", "Unicorn", "Ezo Flying Squirrel", "Strawberry Hatchlings", "Golden Dragon")]
    strip = "".join(f'<li><a class="am-tchip" href="{p["path"]}">{pthumb(p, 40)}<span>{esc(p["n"])}</span></a></li>' for p in feat)
    lede = (f"The Adopt Me game wiki in our own words: {len(ps)} popular pets with pictures, every egg and its odds, Neon and Mega Neon, ages, potions, trading, Bucks and the Christmas 2026 update, "
            "each fact checked against two sources.")
    links = [(CODES, "Codes"), (GUIDE, "Beginner guide"), (PETS, "Pets list"), (XMAS, "Christmas 2026"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<section class="sx" aria-labelledby="about-h"><div class="sx-h"><h2 id="about-h">What Is Adopt Me?</h2></div>
<p>Adopt Me! is one of the biggest games on Roblox, made by Uplift Games. You hatch pets from eggs, care for them until they grow up, and build and decorate your own house. Pets come in five rarities, from Common to Legendary, and four Full Grown pets of the same kind can be fused into a glowing Neon. Limited pets from events and retired eggs can only be traded for once they leave the shop, which is what makes trading such a big part of the game. New updates arrive almost every week, and right now the Christmas 2026 event is live.</p>
{stats}</section>
<section class="sx" aria-labelledby="pages-h"><div class="sx-h"><h2 id="pages-h">Explore the Adopt Me Wiki</h2></div><div class="hgrid">{cards}</div></section>
<section class="sx" aria-labelledby="pop-h"><div class="sx-h"><h2 id="pop-h">Popular Pets</h2></div><ul class="rv-tw rv-strip">{strip}</ul>
<p>The pets list has a sortable table plus our own notes on every pet: where it came from, whether you can still get it and why players want it. Start with the <a href="{PETS}">full pets list</a> or see what is in each <a href="{EGGS}">egg</a>.</p></section>
<section class="sx" aria-labelledby="start-h"><div class="sx-h"><h2 id="start-h">New Player? Start Here</h2></div>
<ol><li>Read the <a href="{GUIDE}">beginner guide</a> for your first hour.</li><li>Learn where Bucks come from in the <a href="{BUCKS}">Bucks guide</a>.</li>
<li>Pick an egg with the <a href="{EGGS}">eggs and odds page</a>.</li><li>Plan your first Neon with the <a href="{NEON}">Neon guide</a>, then check the <a href="{XMAS}">Christmas 2026 pets</a> before they leave.</li></ol></section>
<section class="sx" aria-labelledby="how-h"><div class="sx-h"><h2 id="how-h">How This Wiki Is Made</h2></div>
<p>Every rarity, price, date and odds figure on these pages was checked against at least two sources on {CH}: mainly the Adopt Me Fandom wiki together with Gamersberg, the Miraheze wiki, Bloxodes or news guides for the newest update. Where sources disagree we go with the majority and say so, or leave the fact out. We never publish trade values or codes we cannot confirm. All the writing is our own, and pet and egg pictures come from the Adopt Me Fandom wiki under its CC BY-SA licence.</p></section>
{faq_block("Adopt Me Wiki FAQ", hub_faq())}
{credit()}
{src_list(["game", "fd", "gbpets", "bxpets", "mh"])}"""
    return f'{hero("Roblox <b>Adopt Me Wiki</b>", lede, links, "pets")}\n<div class="wrap hub-page sfa-page">\n{subnav(HUB)}\n<article>\n{inner}\n</article>\n</div>'


def specs():
    ps = PL(); es = EL()
    return [
        (PETS, "Adopt Me Pets List (2026): Rarity & How to Get", f"The Adopt Me pets list: {len(ps)} popular pets with rarity, origin, price, release date and whether you can still get each one, plus a page per pet. See the list.", "Pets list", pets_body, [(p["n"], p["path"]) for p in ps], pets_faq(), "pets", True),
        (EGGS, "Adopt Me Eggs (2026): Every Egg, Odds & Pets", f"Every Adopt Me egg we could check twice: {len(es)} current and retired eggs with prices, hatch odds per rarity and the pets inside each one. Pick your next egg now.", "Eggs", eggs_body, [e["n"] for e in es], eggs_faq(), "eggs", False),
        (NEON, "Adopt Me Neon Pets & Mega Neon Guide (2026)", "How to make Neon and Mega Neon pets in Adopt Me: the Neon Cave, how many pets you need, Neon age names, Fly and Ride, and popular pets' glow colours. Start now.", "Neon & Mega Neon", neon_body, ["Make a Neon", "Make a Mega Neon", "Neon ages", "Fly and Ride", "Glow colours"], neon_faq(), "dragons", False),
        (AGES, "Adopt Me Pet Ages: Aging Guide & Tricks", "Adopt Me pet ages explained: all six ages and their Neon names, the trick each age unlocks, how rarity changes the grind and Friendship Levels. Read the guide.", "Pet ages", ages_body, AGES_N, ages_faq(), "starters", False),
        (POT, "Adopt Me Potions: Ride, Fly & Age-Up Guide", "Every Adopt Me potion worth knowing: Ride and Fly Potion prices, how many tasks each age potion skips and Sky Castle potions for Bucks. Read the guide.", "Potions", pot_body, [x[0] for x in POTS_AGE + POTS_SKY], pot_faq(), "magic", False),
        (TRADE, "Adopt Me Trading Guide: License, Limits & Safety", "How trading works in Adopt Me: sending trades, the 18-item limit, the Trade License test, unfair-trade warnings, the Trading Hub and safety. Trade smarter.", "Trading", trade_body, ["Send a trade", "Item limit", "Trade License", "Unfair warning", "Trading Hub", "Safety"], trade_faq(), "legends", False),
        (BUCKS, "Adopt Me Bucks Guide: How to Earn Money Fast", "How to earn Bucks in Adopt Me without Robux: what every pet need pays, Task Board rewards, jobs, daily Stars and what to buy first. Start earning now.", "Bucks", bucks_body, [x[0] for x in NEEDS], bucks_faq(), "eggs", False),
        (XMAS, "Adopt Me Christmas Update 2026: Pets & Items", "Adopt Me Christmas update 2026 week 1, Mistletoe Mimics: the four new pets, every item and price, how to earn Gingerbread and what to buy first. See it all.", "Christmas 2026", xmas_body, [x[0] for x in XITEMS], xmas_faq(), "xmas", False),
        (GUIDE, "Adopt Me Beginner Guide: How to Play & Start", "New to Adopt Me? Your first hour step by step: hatch your first pet, earn Bucks, buy eggs, make a Neon, trade safely and build a routine. Start now.", "Beginner guide", guide_body, ["Hatch your first pet", "Earn Bucks", "Buy eggs", "Grow and Neon", "Trade safely", "Daily routine"], guide_faq(), "starters", False),
        (FAQP, "Adopt Me FAQ: Pets, Eggs, Neons, Trading & More", "Quick answers to the most asked Adopt Me questions: pets, rarities, eggs, Neons, aging, potions, trading, Bucks, codes and Christmas 2026. Get your answers.", "FAQ", faqp_body, [q for q, _ in faq_all()], faq_all(), "legends", False),
    ]


CSS = r"""
.am-art img{background:rgba(255,255,255,.03)}
.am-noimg{width:200px;height:200px;margin:0 auto;border:2px dashed var(--line);border-radius:14px}
.amth img{object-fit:contain}
.am-tiers{list-style:none;padding:0;display:flex;flex-direction:column;gap:8px}
.am-tiers li{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.am-tchip{display:inline-flex;align-items:center;gap:6px;padding:4px 10px 4px 4px;border:1px solid var(--line);border-radius:999px;background:rgba(255,255,255,.03);text-decoration:none;font-weight:600;font-size:.85rem}
.am-tchip:hover{border-color:var(--acc)}
.am-tchip .sfa-th{width:32px;height:32px}.am-tchip .sfa-th img{width:32px;height:32px}
.am-eggs{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px;margin:12px 0 18px}
.am-egg{display:flex;gap:12px;align-items:flex-start;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px}
.am-egg img{flex:0 0 72px;width:72px;height:72px;object-fit:contain}
.am-egg h3{margin:0 0 2px;font-size:1rem}.am-egg p{margin:0 0 6px}
.am-eggpets{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:4px 10px;font-size:.85rem}
.am-dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--rar);vertical-align:middle;margin-left:2px}
"""


def _art(BASE, path, t, d, img, PERSON, ORG):
    return {"@context": "https://schema.org", "@type": "Article", "headline": t, "description": d, "image": [BASE + img], "datePublished": CHECKED, "dateModified": CHECKED,
            "author": PERSON, "publisher": ORG, "mainEntityOfPage": {"@type": "WebPage", "@id": BASE + path}, "about": game_ld()}


def _list(name, items, BASE=None):
    return {"@context": "https://schema.org", "@type": "ItemList", "name": name, "numberOfItems": len(items),
            "itemListElement": [dict({"@type": "ListItem", "position": i + 1, "name": x[0] if isinstance(x, tuple) else x}, **({"url": BASE + x[1]} if isinstance(x, tuple) and BASE else {})) for i, x in enumerate(items)]}


def game_ld():
    return {"@type": "VideoGame", "name": GAME, "gamePlatform": "Roblox", "url": GAME_URL, "author": {"@type": "Organization", "name": DEV}}


def _imgobj(BASE, p):
    return {"@context": "https://schema.org", "@type": "ImageObject", "contentUrl": BASE + A + "pets/" + p["img"] + ".webp", "name": f"{p['n']} in Adopt Me",
            "caption": f"The {p['n']}, a {p['r'].lower()} pet in Adopt Me", "width": 400, "height": 400, "encodingFormat": "image/webp",
            "creditText": "Adopt Me! Wiki (Fandom)", "license": "https://creativecommons.org/licenses/by-sa/3.0/",
            "acquireLicensePage": "https://www.fandom.com/licensing", "copyrightNotice": "Game artwork © Uplift Games"}


def write_pages(page, write, BASE, ORG, PERSON):
    write(A + "wikifilter.js", __import__("fischwiki2lib").JS)
    js_tag = f'<script src="{_ver(A + "wikifilter.js")}" defer></script>'
    crumbs = [("Home", "index.html"), ("Games", "games.html"), ("Adopt Me Wiki", HUB)]
    paths, report = [], {}
    t = "Adopt Me Wiki: Pets, Eggs, Neons & Guides (2026)"
    desc = "The Adopt Me game wiki in our own words: 40 pets with pictures, every egg and its odds, Neons, ages, potions, trading, Bucks and Christmas 2026. Start here."
    _check(t, desc, HUB)
    body = hub_body(); wc = _words(body)
    og = HERO["pets"]
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": t, "description": desc, "url": BASE + HUB, "datePublished": CHECKED, "dateModified": CHECKED,
           "author": PERSON, "publisher": ORG, "about": game_ld(), "primaryImageOfPage": BASE + og},
          dict({"@context": "https://schema.org"}, **game_ld(), image=BASE + og, genre="Pet simulation", description="A Roblox game by Uplift Games where players hatch, raise and trade pets and build their own house."),
          _list("Adopt Me wiki pages", [(NAMES[p], p) for p, _, _ in CARDS], BASE), faq_ld(hub_faq())]
    h = page(HUB, t, desc, crumbs[:2] + [("Adopt Me Wiki", HUB)], body, active=HUB, og_type="website", image=BASE + _ver(og), image_alt="Popular Adopt Me pets from the Adopt Me Fandom wiki", ld=ld)
    write(HUB, h.replace("<body>", '<body class="home hubp sfa">', 1))
    paths.append(HUB); report[HUB] = wc
    print("adoptme", HUB, "T", len(t), "D", len(desc), "words", wc)
    for path, t, desc, crumb, fn, items, faq, hb, filt in specs():
        _check(t, desc, path)
        body = fn(); wc = _words(body)
        img = HERO[hb]
        ld = [_art(BASE, path, t, desc, img, PERSON, ORG), _list(t.split(":")[0].split(" (")[0], items, BASE), faq_ld(faq)]
        h = page(path, t, desc, crumbs + [(crumb, path)], body, active=HUB, og_type="article", image=BASE + _ver(img),
                 image_alt="Adopt Me pets and eggs from the Adopt Me Fandom wiki", ld=ld, robots=None if wc >= 250 else "noindex,follow")
        h = h.replace("<body>", '<body class="home hubp sfa">', 1)
        if filt:
            h = h.replace("</body>", js_tag + "</body>", 1)
        write(path, h)
        if wc >= 250:
            paths.append(path)
        report[path] = wc
        print("adoptme", path, "T", len(t), "D", len(desc), "words", wc)
    for p in ([] if MERGED else PL()):
        path = p["path"]; t = pet_title(p); desc = pet_desc(p)
        _check(t, desc, path)
        body, faq = pet_body(p); wc = _words(body)
        img = A + "pets/" + p["img"] + ".webp" if p.get("img") else HERO["pets"]
        art = _art(BASE, path, t, desc, img, PERSON, ORG)
        art["about"] = [game_ld(), {"@type": "Thing", "name": f"{p['n']} ({p['r']} pet in Adopt Me)"}]
        art["articleSection"] = "Adopt Me Wiki"
        ld = [art, faq_ld(faq)] + ([_imgobj(BASE, p)] if p.get("img") else [])
        h = page(path, t, desc, crumbs + [("Pets", PETS), (p["n"], path)], body, active=HUB, og_type="article", image=BASE + _ver(img),
                 image_alt=f"{p['n']}, a {p['r'].lower()} pet in Adopt Me", ld=ld, robots=None if wc >= 250 else "noindex,follow")
        write(path, h)
        if wc >= 250:
            paths.append(path)
        report[path] = wc
    lo = sorted((v, k) for k, v in report.items())[:5]
    print("adoptme pet pages", len(PL()), "lowest word counts", lo)
    return paths, CHECKED, report
