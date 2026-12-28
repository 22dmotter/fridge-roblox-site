"""RIVALS game wiki (December 5, 2026). Weapon, map and rank data lives in rivals/*.json and was merged from the RIVALS Fandom
wiki, the RIVALS Miraheze wiki, Bloxodes' RIVALS database and the RIVALS article on the Roblox Fandom wiki, with a few
newer facts (Holodome, Spear price, controls) matched against named guides. A fact is shown only where at least two
sources agree; otherwise it is a dash and the 'What we left out' block says why. Prose is our own; nothing is invented."""
import json, os, html, hashlib, re
import hubkit as HK
import rivals_notes as RN

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKED, CH = "2026-12-05", "December 5, 2026"
GAME = "RIVALS"
DEV = "Nosniy Games"
GAME_URL = "https://www.roblox.com/games/17625359962/RIVALS"
HUB = "rivals-wiki.html"
WPN, MAPS, MODES, RANK, COS, KEYS, CTRL, GUIDE, TIER, FAQP = (
    "rivals-" + x + ".html" for x in ("weapons", "maps", "game-modes", "ranked", "skins-wraps-charms", "keys-currency", "controls-settings",
                                      "beginner-guide", "tier-list", "faq"))
CODES = "rivals-codes.html"
A = "assets/rivals/"
FDW = "https://robloxrivals.fandom.com/wiki/"
MHW = "https://robloxrivals.miraheze.org/wiki/"
BXW = "https://bloxodes.com/wiki/rivals/"
SRC = {
    "fd": ("Roblox RIVALS Wiki (Fandom)", FDW + "Roblox_Rivals_Wiki"),
    "mh": ("RIVALS Wiki (Miraheze)", MHW + "Main_Page"),
    "bxw": ("Bloxodes: all RIVALS weapons, costs and unlock routes", BXW + "weapons"),
    "bxm": ("Bloxodes: RIVALS maps", BXW + "maps"), "bxg": ("Bloxodes: RIVALS gamemodes", BXW + "gamemodes"),
    "bxr": ("Bloxodes: RIVALS ranks", BXW + "ranks"), "bxc": ("Bloxodes: RIVALS currencies", BXW + "currencies"),
    "bxl": ("Bloxodes: RIVALS loot boxes", BXW + "loot-boxes"), "bxs": ("Bloxodes: RIVALS skins", BXW + "skins"),
    "bxwr": ("Bloxodes: RIVALS wraps", BXW + "wraps"), "bxch": ("Bloxodes: RIVALS charms", BXW + "charms"), "bxf": ("Bloxodes: RIVALS finishers", BXW + "finishers"),
    "bxb": ("Bloxodes: RIVALS beginner's guide", "https://bloxodes.com/articles/rivals-beginner-guide"),
    "rbx": ("Roblox Wiki (Fandom): RIVALS", "https://roblox.fandom.com/wiki/Nosniy_Games/RIVALS"),
    "game": ("RIVALS on Roblox (official game page)", GAME_URL),
    "ts": ("Timesaver: RIVALS Holodome key price and how to get it", "https://timesaver.gg/blog/roblox-rivals-holodome"),
    "ts4": ("Timesaver: RIVALS Season 4 Part 2 and Update 25 notes", "https://timesaver.gg/blog/roblox-rivals-season-4"),
    "u7": ("U7BUY: RIVALS Holodome guide", "https://www.u7buy.com/blog/rivals-holodome-guide/"),
    "sg": ("Stealthy Gaming: RIVALS weapon tier list and costs", "https://stealthygaming.com/rivals-weapon-tier-list/"),
    "pgg": ("Pro Game Guides: RIVALS controls for PC, controller and mobile", "https://progameguides.com/roblox/roblox-rivals-controls-pc-controller-and-mobile-layouts/"),
    "dg": ("Deltia's Gaming: RIVALS controls guide", "https://deltiasgaming.com/roblox-rivals-controls-guide/"),
    "gr": ("Gaming Route: RIVALS best settings", "https://gamingroute.com/rivals-best-settings/"),
    "rfw": ("RIVALS FPS Wiki: settings guide", "https://rivalsfps.wiki/guides/settings-guide/"),
}
for k, t in [("fdmaps", "Maps"), ("fdmodes", "Gamemodes"), ("fdrank", "Ranked"), ("fdkeys", "Keys"), ("fdcur", "Currencies"), ("fdskins", "Skins"),
             ("fdwraps", "Wraps"), ("fdcharms", "Charms"), ("fdfin", "Finishers"), ("fdemo", "Emotes"), ("fdcon", "Contracts"), ("fdtasks", "Tasks"),
             ("fdglory", "Glory"), ("fdwpn", "Weapons"), ("fdcases", "Skin_Cases"), ("fdwb", "Wrap_Box_1"), ("fdcc", "Charm_Capsule"), ("fdfp", "Finisher_Pack"),
             ("fdswc", "Standard_Weapon_Crate"), ("fdjs", "Jump_Shard")]:
    SRC[k] = ("RIVALS Fandom wiki: " + t.replace("_", " "), FDW + t)
for k, t in [("mhrank", "Ranked"), ("mhkeys", "Keys"), ("mhmaps", "Maps")]:
    SRC[k] = ("RIVALS Miraheze wiki: " + t, MHW + t)
LIC = '<a href="https://www.fandom.com/licensing" rel="noopener" target="_blank">CC BY-SA</a>'
IMG_CREDIT = (f'Weapon, map, rank and currency pictures: <a href="{FDW}Roblox_Rivals_Wiki" rel="noopener" target="_blank">Roblox RIVALS Wiki (Fandom)</a>, '
              f'used under {LIC}; downscaled and converted to WebP by us. Game artwork © Nosniy Games. Not affiliated with Nosniy Games or Roblox.')
TYPE_COL = {"Standard": "#b8c4cf", "Prime": "#5fb8ff", "Contraband": "#ff5f6d"}
SLOTS = ["Primary", "Secondary", "Melee", "Utility"]
SLOT_COL = {"Primary": "#ffb020", "Secondary": "#4aa3ff", "Melee": "#ff5fa2", "Utility": "#5fd36a"}


def esc(s):
    return html.escape(str(s), quote=True)


def _ver(rel):
    try:
        return rel + "?v=" + hashlib.md5(open(os.path.join(HERE, "..", rel), "rb").read()).hexdigest()[:8]
    except OSError:
        return rel


def jl(n):
    return json.load(open(os.path.join(HERE, "rivals", n + ".json")))


_D = {}
MERGED = True   # one-page-per-weapon pages were merged into the weapons page (Dec 2026)


def D():
    if not _D:
        _D["w"] = jl("weapons"); _D["maps"] = jl("maps"); _D["report"] = jl("report")
        have = set(os.listdir(os.path.join(HERE, "..", A, "weapons")))
        for w in _D["w"]:
            w["img"] = w["slug"] if w["slug"] + ".webp" in have else None
            w["old"] = "rivals-" + w["slug"] + ".html"   # merged into the weapons page (Dec 2026); nginx 301s the old URL
            w["path"] = WPN + "#about-" + w["slug"]
            w["role"], w["play"], w["tips"], w["pairs"] = RN.W[w["n"]]
    return _D


def W():
    return D()["w"]


def WBY():
    return {w["n"]: w for w in W()}


def _check(t, d, p):
    if len(t) > 60 or not (140 <= len(d) <= 160):
        raise SystemExit(f"rivals SEO {p}: T{len(t)} D{len(d)} :: {t} :: {d}")


def _words(body_html):
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", body_html, flags=re.S)
    t = re.sub(r"<tr[\s\S]*?</tr>", " ", t)
    t = re.sub(r"<[^>]+>", " ", t)
    return len(html.unescape(t).split())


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


NAV = [(HUB, "Overview"), (WPN, "Weapons"), (TIER, "Tier list"), (MAPS, "Maps"), (MODES, "Game modes"), (RANK, "Ranked"),
       (COS, "Skins & cosmetics"), (KEYS, "Keys & currency"), (CTRL, "Controls"), (GUIDE, "Beginner guide"), (CODES, "Codes"), (FAQP, "FAQ")]
NAMES = dict(NAV)
HERO = {"arena": A + "maps/arena.webp", "crossroads": A + "maps/crossroads.webp", "docks": A + "maps/docks.webp", "station": A + "maps/station.webp",
        "onyx": A + "maps/onyx.webp", "bridge": A + "maps/bridge.webp", "splash": A + "maps/splash.webp", "construction": A + "maps/construction.webp",
        "museum": A + "maps/museum.webp", "village": A + "maps/village.webp", "chess": A + "maps/chess.webp", "playground": A + "maps/playground.webp"}


def subnav(active):
    return HK.subnav(NAV, active, "RIVALS wiki pages")


def hero(h1, lede, links, bg="arena"):
    return HK.hero("Roblox game wiki · " + DEV, h1, lede, HERO[bg], links, CHECKED, CH)


def wrap(active, hero_html, inner):
    return f'{hero_html}\n<div class="wrap hub-page sfa-page">\n{subnav(active)}\n<article>\n{inner}\n</article>\n</div>'


def left_out(items):
    return '<h2 id="left-out">What We Left Out</h2><ul>' + "".join(f"<li>{x}</li>" for x in items if x) + "</ul>"


def related(keys):
    return "<p><strong>Keep exploring the RIVALS wiki:</strong> " + " · ".join(f'<a href="{k}">{NAMES.get(k, k)}</a>' for k in keys) + "</p>"


def credit(extra=""):
    return f'<p class="small wiki-credit">{IMG_CREDIT}{extra}</p>'


def photo_slot(what):
    """A visible, empty spot for Fridge's own gameplay screenshots (filled later by dropping a file in assets/rivals/shots/)."""
    return ""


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


def wthumb(w, size=48):
    if w.get("img"):
        return (f'<span class="sfa-th sfa-th-real rvth" style="--rar:{TYPE_COL[w["type"]]}"><img src="{_ver(A + "weapons/sm/" + w["img"] + ".webp")}" '
                f'alt="{esc(w["n"])} weapon icon in RIVALS" width="{size}" height="{size}" loading="lazy" decoding="async"></span>')
    return f'<span class="sfa-th sfa-th-ph" style="--rar:{TYPE_COL[w["type"]]}" role="img" aria-label="{esc(w["n"])} (no picture yet)"></span>'


def wname(w, link=True):
    nm = f'<a href="{w["path"]}">{esc(w["n"])}</a>' if link else esc(w["n"])
    return f'<span class="sfa-nm">{wthumb(w)}{nm}</span>'


def badge(t):
    return f'<span class="sfa-rar" style="--rar:{TYPE_COL.get(t, "#b8c4cf")}"><i></i>{esc(t)}</span>'


def n(x):
    return f"{x:,}"


# ---------------- weapon facts ----------------
def cost_txt(w, short=False):
    if w.get("mode_only"):
        return f"{w['mode_only']} only" if not short else "Mode-only"
    if w.get("shards"):
        return f"{w['shards']} Jump Shards"
    if w.get("keys") == 0:
        return "Free"
    if w.get("keys") is None:
        return "—"
    return f"{n(w['keys'])} Keys"


def cost_sort(w):
    if w.get("mode_only"):
        return 99999
    if w.get("shards"):
        return 9.5
    return w["keys"] if w.get("keys") is not None else 99998


def unlock_txt(w):
    if w.get("mode_only"):
        return f"Only in {w['mode_only']}"
    if w.get("shards"):
        return "Collect 9 Jump Shards"
    if w.get("keys") == 0:
        return "Free starter weapon"
    s = f"Buy for {n(w['keys'])} Keys"
    if w.get("bundle"):
        s += f" or the {w['bundle']['name']}"
    return s


def fmt_num(x, unit=""):
    if x is None:
        return "—"
    v = int(x) if float(x).is_integer() else x
    return f"{v}{unit}"


def move_txt(x):
    if x is None:
        return "—"
    return "Normal" if x == 0 else (f"+{x:g}%" if x > 0 else f"{x:g}%")


def mag_label(w):
    if w["n"] in ("Flamethrower", "Chainsaw"):
        return "Fuel"
    return "Charges" if w["cat"] == "Utility" else "Magazine"


def stat_rows(w):
    s = w["stats"]
    rows = [("Damage per hit", fmt_num(s.get("damage"))), ("Cooldown between uses" if w["cat"] == "Utility" else "Fire cooldown", fmt_num(s.get("cooldown"), "s")),
            (mag_label(w), fmt_num(s.get("mag"))), ("Move speed while held", move_txt(s.get("move")))]
    return rows


# ---------------- weapons list page ----------------
def weapons_faq():
    ws = W(); free = [w["n"] for w in ws if w.get("keys") == 0]
    buy = [w for w in ws if w.get("keys")]
    hi = max(buy, key=lambda w: w["keys"]); lo = min(buy, key=lambda w: w["keys"])
    return [("How many weapons are in RIVALS?", f"We list {len(ws)} weapons: {sum(1 for w in ws if not w.get('mode_only'))} you can unlock and {sum(1 for w in ws if w.get('mode_only'))} that only appear in special modes such as RIVALS RNG and Gun Game."),
            ("Which RIVALS weapons are free?", f"Four: the {', '.join(free[:-1])} and {free[-1]} sit in your loadout from your first match. The rest have to be bought with Keys or Jump Shards, or only appear inside one mode."),
            ("What is the most expensive weapon in RIVALS?", f"The {hi['n']} at {n(hi['keys'])} Keys. The cheapest paid unlock is the {lo['n']} at {n(lo['keys'])} Keys."),
            ("What do Standard, Prime and Contraband mean?", "They are the three weapon types. Standard weapons are the cheap core pool, Prime weapons cost a few hundred Keys and often come in Robux bundles, and Contraband weapons have the most unusual mechanics and highest prices."),
            ("How do I get the Jump Pad?", "The Jump Pad is not sold for Keys. You unlock it by collecting nine Jump Shards hidden around several maps.")]


def weapons_body():
    ws = W(); rows = []
    for w in sorted(ws, key=lambda x: (SLOTS.index(x["cat"]), cost_sort(x), x["n"])):
        s = w["stats"]
        rows.append(f'<tr id="{w["slug"]}" data-grp="{w["cat"]}" data-type="{w["type"]}" data-name="{esc(w["n"].lower())}" data-cost="{cost_sort(w)}" data-dmg="{s.get("damage") if s.get("damage") is not None else -1}">'
                    f'<td>{wname(w)}</td><td>{esc(w["cat"])}</td><td>{badge(w["type"])}</td><td>{esc(unlock_txt(w))}</td>'
                    f'<td data-sort="{cost_sort(w)}">{esc(cost_txt(w))}</td><td data-sort="{s.get("damage") if s.get("damage") is not None else -1}">{fmt_num(s.get("damage"))}</td>'
                    f'<td>{esc(w["role"])}</td></tr>')
    cnt = {c: sum(1 for w in ws if w["cat"] == c) for c in SLOTS}
    fb = filter_bar("wpn-table", [(c, SLOT_COL[c]) for c in SLOTS], "Search weapons, e.g. Katana", "weapons",
                    sorts=[("cost", "Key cost, high to low"), ("dmg", "Damage, high to low"), ("name", "Name A to Z")], selects=[("type", "Any type", ["Standard", "Prime", "Contraband"])])
    tbl = table("wpn-table", f"All {len(ws)} RIVALS weapons with slot, type, unlock and Key cost (checked {CH}). Click a column to sort.",
                ["Weapon", "Slot", "Type", "How to unlock", "Cost", "Damage", "What it does"], rows)
    mode = [w["n"] for w in ws if w.get("mode_only")]
    bund = [w for w in ws if w.get("bundle")]
    rep = D()["report"]
    lede = (f"Every weapon in RIVALS in one sortable table: {len(ws)} weapons across the four loadout slots, with each one's type, unlock route, Key price and base damage. "
            "Click any name to jump to our notes on how to play it, further down this page.")
    links = [(TIER, "Tier list"), (KEYS, "How to get Keys"), (CODES, "Free Key codes"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<p class="lead">A RIVALS loadout always has four slots: one Primary, one Secondary, one Melee and one Utility. There are {cnt['Primary']} primaries, {cnt['Secondary']} secondaries, {cnt['Melee']} melee weapons and {cnt['Utility']} utilities in the table below. Prices are in Keys, the currency you earn by playing, and only show where at least two sources agree.</p>
{fb}
{tbl}
{credit(f" All {sum(1 for w in ws if w.get('img'))} of {len(ws)} weapons have a picture.")}
<h2 id="types">Standard, Prime and Contraband Weapons</h2>
<p>Every weapon carries one of three type labels, which tell you roughly what it costs and how unusual it is. <strong>Standard</strong> weapons are the backbone of the game: the four free starters plus cheap unlocks that mostly cost between 5 and 75 Keys. <strong>Prime</strong> weapons sit a step up at a few hundred Keys, and many of them are also sold in Robux bundles. <strong>Contraband</strong> weapons have the strangest mechanics, such as portals, vortexes and grappling hooks, and the highest Key prices.</p>
<p>Type is not the same as strength. The free Assault Rifle is still one of the most reliable primaries, and plenty of top players run cheap Standard melee weapons such as the Katana and Scythe. Check our <a href="{TIER}">tier list</a> before you spend.</p>
<h2 id="start">The Free Starter Loadout</h2>
<p>New accounts start with the Assault Rifle, Handgun, Fists and Grenade. That set covers every range, so there is no rush to replace it. A sensible first purchase fixes one specific weakness: a Katana or Scythe for a better melee, a Shorty or Uzi for close-range backup, or a Medkit for sustain once you can afford it.</p>
<h2 id="bundles">Robux Bundles</h2>
<p>{len(bund)} weapons can also be unlocked through a Robux bundle as well as Keys. The bundle name is in each weapon's notes below; we list the Robux price only where two sources match. Bundles are a shortcut, never a requirement: every weapon in the table except the mode-exclusive ones and the Jump Pad can be bought with Keys you earn by playing.</p>
<h2 id="modes">Mode-Exclusive Weapons</h2>
<p>{len(mode)} weapons cannot be bought at all: {', '.join(mode[:-1])} and {mode[-1]}. They only appear in RIVALS RNG, where a dice rolls random weapons, and some also appear in Gun Game, which ends on the Glass Cannon and Glast Shard. They are listed for completeness and have notes below like every other weapon.</p>
<h2 id="how">How We Checked These Numbers</h2>
<p>Slots and types come from the RIVALS Fandom wiki's weapon list and match Bloxodes' weapon database. Key prices match on at least two of the Fandom wiki, the Miraheze wiki, Bloxodes and the Roblox Fandom RIVALS article, with the newest additions also checked against named guides. Damage is the base damage per hit, shown only where the Fandom wiki agrees with a second source; Update 25 changed damage drop-off for many guns, so where sources disagree we show a dash instead of guessing.</p>
{weapon_notes(ws)}
{faq_block("RIVALS Weapons FAQ", weapons_faq())}
{left_out(["Damage for " + str(sum(1 for w in ws if w['stats'].get('damage') is None)) + " weapons: the wikis we checked list different numbers (often because of the Update 25 drop-off changes), so the column shows a dash.",
           "Robux prices for retired or one-source bundles, such as the Season 1 Bundle that once included the Warper and the Medkit Bundle price.",
           "Skin, wrap and charm lists per weapon. See the <a href='" + COS + "'>cosmetics page</a> for how those work."])}
{related([TIER, KEYS, CODES, GUIDE, FAQP])}
{src_list(["fdwpn", "mh", "bxw", "rbx", "ts", "sg"])}"""
    return wrap(WPN, hero("RIVALS <b>Weapons</b>", lede, links, "crossroads"), inner)


def weapon_notes(ws):
    """Our own play notes for every weapon, merged here from the old one-page-per-weapon layout (Dec 2026)."""
    out = ['<h2 id="notes">How to Play Every Weapon</h2><p>Short notes in our own words for each weapon: what it is good at, a few tips and what to pair it with. Grouped by slot, cheapest first.</p>']
    for w in sorted(ws, key=lambda x: (SLOTS.index(x["cat"]), cost_sort(x), x["n"])):
        tips = "".join(f"<li>{esc(t)}</li>" for t in w["tips"])
        pairs = ", ".join(esc(x) for x in w["pairs"])
        b = w.get("bundle") or {}
        bun = (f' Also in the {esc(b["name"])}' + (f' ({n(b["robux"])} Robux)' if b.get("robux") else "") + '.') if b.get("name") else ""
        out.append(f'<section class="am-note" id="about-{w["slug"]}"><h3>{wthumb(w)} {esc(w["n"])}</h3>'
                   f'<p class="small">{esc(w["cat"])} &middot; {esc(w["type"])} &middot; {esc(unlock_txt(w))}{bun}</p>'
                   f'<p><strong>{esc(w["role"])}.</strong> {esc(w["play"])}</p><ul>{tips}</ul><p class="small">Pairs well with: {pairs}.</p></section>')
    return "\n".join(out)


# ---------------- individual weapon pages ----------------
def _wfaq(w):
    nm = w["n"]; s = w["stats"]
    tier = TIER_OF.get(nm)
    q = [(f"How do you get the {nm} in RIVALS?", _unlock_sentence(w)),
         (f"What type of weapon is the {nm}?", f"The {nm} is a {w['type']} {w['cat'].lower()} weapon. {w['play'].split('. ')[0].rstrip('.')}.")]
    if s.get("damage") is not None:
        q.append((f"How much damage does the {nm} do?", f"The {nm} deals {fmt_num(s['damage'])} damage per hit before any drop-off or headshot bonus, according to the wikis we checked."))
    if tier:
        q.append((f"Is the {nm} good in RIVALS?", f"In our tier list the {nm} is {tier[0]} tier for its slot. {tier[1]} This is our opinion, not an official ranking."))
    if w["pairs"]:
        q.append((f"What goes well with the {nm}?", f"Our pick is the {', '.join(w['pairs'][:-1])} and {w['pairs'][-1]}, which cover the ranges and jobs the {nm} does not."))
    return q


def _unlock_sentence(w):
    nm = w["n"]
    if w.get("mode_only"):
        return f"You cannot buy the {nm}. It only appears in {w['mode_only']}, so the only way to use it is to play that mode."
    if w.get("shards"):
        return f"Collect nine Jump Shards. They are hidden on several maps, and once you have all nine the {nm} unlocks; it is not sold for Keys."
    if w.get("keys") == 0:
        return f"You already have it. The {nm} is part of the free starter loadout every player gets."
    s = f"Open the Weapons menu and buy it for {n(w['keys'])} Keys."
    if w.get("bundle"):
        b = w["bundle"]
        s += f" It is also included in the {b['name']} ({n(b['robux'])} Robux) in the Shop."
    return s


def _infobox(w):
    col = TYPE_COL[w["type"]]
    rows = [("Slot", w["cat"]), ("Type", w["type"]), ("How to get", unlock_txt(w).replace(" or the ", " or ")), ("Cost", cost_txt(w))]
    if w.get("bundle"):
        rows.append(("Bundle", f"{n(w['bundle']['robux'])} Robux"))
    rows += [(k, v) for k, v in stat_rows(w)]
    dl = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in rows)
    img = (f'<img src="{_ver(A + "weapons/" + w["img"] + ".webp")}" width="400" height="400" alt="{esc(w["n"])} weapon icon from RIVALS on Roblox">'
           if w.get("img") else f'<div class="rv-noimg" role="img" aria-label="No picture of the {esc(w["n"])} yet"></div>')
    return (f'<aside class="wiki-infobox" aria-label="{esc(w["n"])} facts">\n'
            f'<figure class="wiki-art fisch-rod-art rv-art rarity-rod" style="--rarity:{col};--rarity-glow:{col}66">\n{img}\n'
            f'<figcaption>Icon: <a href="{esc(w["img_src"])}" rel="noopener" target="_blank">RIVALS Wiki (Fandom)</a>, CC BY-SA; art © Nosniy Games</figcaption>\n</figure>\n'
            f'<div class="wiki-ibox-body">\n<p class="wiki-ibox-kicker">RIVALS · {esc(w["cat"])} weapon</p>\n'
            f'<p class="wiki-ibox-name"><span class="rod-swatch" style="--rarity:{col};--rarity-glow:{col}66" aria-hidden="true"></span>{esc(w["n"])}</p>\n'
            f'<dl>{dl}</dl>\n</div>\n</aside>')


def weapon_title(w):
    t = f"{w['n']} in Rivals: Stats, Unlock & Tips"
    return t


def weapon_desc(w):
    nm = w["n"]
    if w.get("mode_only"):
        heads = [f"The {nm} in RIVALS: a mode-exclusive {w['cat'].lower()} weapon you only get in {w['mode_only'].replace(' and ', ' & ')}."]
        tails = [" Stats, how it works, tips and FAQs.", " Stats, how it works and tips.", " Its stats, how it works, tips and FAQs.", " Its stats, how it works, best uses, tips and FAQs."]
    elif w.get("keys") == 0:
        heads = [f"The {nm} in RIVALS: a free starter {w['cat'].lower()} weapon."]
        tails = [" Stats, how it plays, tips, loadout partners and FAQs.", " Stats, how it plays, tips and loadout partners.", " Full stats, how it plays, best uses, tips, loadout partners and FAQs."]
    else:
        heads = [f"The {nm} in RIVALS: a {w['type']} {w['cat'].lower()} that costs {cost_txt(w)}."]
        tails = [" Stats, how to unlock it, tips and loadout partners.", " Stats, how to unlock, tips and loadout partners.", " Stats, unlock steps, tips and loadout partners.", " Full stats, how to unlock it, best uses, tips and loadout partners.", " Full stats, how to unlock it, best uses, tips, loadout partners and FAQs."]
    ctas = [" Read the full guide now!", " Read the full guide!", " Read the guide!", " Read it now!", " Learn it!", " Read the guide."]
    best = None
    for h in heads:
        for tl in tails:
            for c in ctas:
                d = h + tl + c
                if 140 <= len(d) <= 160:
                    return d
                if len(d) < 140 and (best is None or len(d) > len(best)):
                    best = d
    raise SystemExit(f"rivals desc {nm}: {best} ({len(best or '')})")


def weapon_body(w):
    ws = W(); by = WBY(); nm = w["n"]; s = w["stats"]
    same = sorted([x for x in ws if x["cat"] == w["cat"] and not x.get("mode_only")], key=lambda x: (cost_sort(x), x["n"]))
    lead = (f"The {nm} is a {w['type']} {w['cat'].lower()} weapon in RIVALS, the Roblox shooter by Nosniy Games. "
            + (f"It is free for every player." if w.get("keys") == 0 else f"It costs {cost_txt(w)}." if w.get("keys") else
               ("It unlocks with Jump Shards rather than Keys." if w.get("shards") else f"It only appears in {w['mode_only']}."))
            + f" In short: {w['role'][0].lower() + w['role'][1:]}.")
    # unlock steps
    if w.get("mode_only"):
        steps = [f"Queue {w['mode_only'].split(' and ')[0]} from the Play menu when it is in rotation" + (" or play Gun Game" if "Gun Game" in w["mode_only"] else "") + ".",
                 "The weapon is handed to you by the mode; it never goes into your normal loadout.",
                 "Practise its basics in that mode, since you cannot test it in the Shooting Range like an owned weapon."]
    elif w.get("shards"):
        steps = ["Look for the floating Jump Shards placed on several maps (Bridge, Construction, Crossroads, Docks and Station are listed with one).",
                 "Pick up each shard you find; progress carries between matches.", "Once you hold nine Jump Shards, the Jump Pad unlocks in your Utility slot."]
    elif w.get("keys") == 0:
        steps = ["Nothing to do: the weapon is already in your loadout from your first match.", "Equip it from the Loadout screen if you swapped it out earlier.",
                 "Try it in the Shooting Range to get a feel for it before ranked play."]
    else:
        steps = [f"Earn {n(w['keys'])} Keys from tasks, contracts and codes (see our <a href=\"{KEYS}\">Keys guide</a> and <a href=\"{CODES}\">RIVALS codes</a>).",
                 f"Open the Weapons menu in the lobby, find the {nm} under {w['cat']} and buy it.",
                 f"Equip it in your {w['cat']} slot and test it in the Shooting Range first."]
        if w.get("bundle"):
            steps.append(f"Or skip the grind: the {w['bundle']['name']} costs {n(w['bundle']['robux'])} Robux and includes the {nm}.")
    st = "".join(f"<tr><th scope='row'>{esc(k)}</th><td>{esc(v)}</td></tr>" for k, v in stat_rows(w))
    st_tbl = f"<div class='table-wrap'><table><caption>{esc(nm)} stats (checked {CH})</caption><thead><tr><th scope='col'>Stat</th><th scope='col'>Value</th></tr></thead><tbody>{st}</tbody></table></div>"
    missing = [k for k, v in stat_rows(w) if v == "—"]
    miss_txt = (f" A dash means the sources disagree or only one lists it: here that is {', '.join(m.lower() for m in missing)}." if missing else " Every stat in the table matched in at least two sources.")
    tips = "".join(f"<li>{esc(t)}</li>" for t in w["tips"])
    pairs = [by[p] for p in w["pairs"] if p in by]
    pair_html = ""
    if pairs:
        pair_html = (f'<h2 id="pairs">Good Loadout Partners for the {esc(nm)} (Our Take)</h2>'
                     f"<p>These are our picks to cover what the {esc(nm)} lacks, not official recommendations:</p><ul>"
                     + "".join(f'<li><a href="{p["path"]}">{esc(p["n"])}</a> ({esc(p["cat"].lower())}): {esc(p["role"][0].lower() + p["role"][1:])}.</li>' for p in pairs) + "</ul>")
    cmp_rows = "".join(f"<tr><td>{wname(x, x is not w)}{' <span class=\"small\">(this weapon)</span>' if x is w else ''}</td><td>{badge(x['type'])}</td><td data-sort='{cost_sort(x)}'>{esc(cost_txt(x))}</td>"
                       f"<td data-sort='{x['stats'].get('damage') if x['stats'].get('damage') is not None else -1}'>{fmt_num(x['stats'].get('damage'))}</td></tr>" for x in same)
    cmp_html = "" if w.get("mode_only") else (f'<h2 id="compare">{esc(nm)} vs Other {esc(w["cat"])} Weapons</h2><p>Every {esc(w["cat"].lower())} you can unlock, cheapest first, so you can see where the {esc(nm)} sits:</p>'
                                              + table(None, f"RIVALS {w['cat'].lower()} weapons by cost", ["Weapon", "Type", "Cost", "Damage"], [cmp_rows]))
    tier = TIER_OF.get(nm)
    tier_html = (f'<p>In <a href="{TIER}">our tier list</a> the {esc(nm)} sits in <strong>{tier[0]} tier</strong> for {esc(w["cat"].lower())} weapons. {esc(tier[1])}</p>' if tier else
                 f"<p>Because it only shows up in {esc(w['mode_only'] or 'special modes')}, we leave it out of the tier list.</p>")
    srcs = [("fd", FDW + nm.replace(" ", "_")), ("mh", MHW + nm.replace(" ", "_")), ("bxw", None)]
    src_html = ('<h2 id="src-h">Sources</h2><ul class="small">'
                f'<li><a href="{esc(FDW + nm.replace(" ", "_"))}" rel="noopener" target="_blank">RIVALS Fandom wiki: {esc(nm)}</a></li>'
                f'<li><a href="{esc(MHW + nm.replace(" ", "_"))}" rel="noopener" target="_blank">RIVALS Miraheze wiki: {esc(nm)}</a></li>'
                f'<li><a href="{esc(SRC["bxw"][1])}" rel="noopener" target="_blank">{esc(SRC["bxw"][0])}</a></li>'
                f'<li><a href="{esc(SRC["rbx"][1])}" rel="noopener" target="_blank">{esc(SRC["rbx"][0])}</a></li>'
                + (f'<li><a href="{esc(SRC["ts"][1])}" rel="noopener" target="_blank">{esc(SRC["ts"][0])}</a></li><li><a href="{esc(SRC["u7"][1])}" rel="noopener" target="_blank">{esc(SRC["u7"][0])}</a></li>' if nm == "Holodome" else "")
                + (f'<li><a href="{esc(SRC["sg"][1])}" rel="noopener" target="_blank">{esc(SRC["sg"][0])}</a></li><li><a href="{esc(SRC["ts4"][1])}" rel="noopener" target="_blank">{esc(SRC["ts4"][0])}</a></li>' if nm in ("Spear", "Holodome") else "")
                + "</ul>")
    faq = _wfaq(w)
    body = f"""<div class="wrap wiki-page">{{CRUMBS}}
{subnav(WPN)}
<article>
<div class="wiki-item">
<header class="wiki-head">
<p class="wiki-kicker"><a href="{WPN}">RIVALS weapons</a> · {esc(w['cat'])}</p>
<h1>{esc(weapon_title(w))}</h1>
<p class="updated">By <a href="about.html" rel="author">Fridge</a> · Last updated: <time datetime="{CHECKED}">{CH}</time></p>
</header>
<div class="wiki-main">
<p class="lead">{esc(lead)}</p>
<h2 id="get">How Do You Unlock the {esc(nm)} in RIVALS?</h2>
<p>{esc(_unlock_sentence(w))}</p>
<ol>{''.join(f'<li>{x}</li>' for x in steps)}</ol>
<h2 id="stats">{esc(nm)} Stats</h2>
<p>Base numbers from the RIVALS wikis, shown only where the Fandom wiki and at least one other source agree.{esc(miss_txt)}</p>
{st_tbl}
<h2 id="play">How the {esc(nm)} Plays</h2>
<p>{esc(w['play'])}</p>
{tier_html}
<h2 id="tips">Best Uses and Tips</h2>
<ul>{tips}</ul>
{pair_html}
{cmp_html}
{faq_block(f"{nm} FAQ", faq)}
<h2 id="verify">How We Checked This Page</h2>
<p>Slot, type and price were matched across the RIVALS Fandom wiki, Bloxodes and either the Miraheze wiki or the Roblox Fandom RIVALS table on {CH}. The tips and loadout ideas are our own advice from how the weapon works, not copied from those pages. If the game changes a number before we update this page, the in-game Weapons menu is always right.</p>
{credit()}
{src_html}
<p><a href="{WPN}">← All RIVALS weapons</a> · <a href="{HUB}">RIVALS wiki home</a></p>
</div>
{_infobox(w)}
</div>
</article>
</div>"""
    return body, faq


# ---------------- tier list ----------------
TIERS = {
    "Primary": [("S", ["Assault Rifle", "Permafrost", "Burst Rifle"]), ("A", ["Energy Rifle", "Sniper", "Crossbow", "Distortion", "Shotgun", "Paintball Gun"]),
                ("B", ["Bow", "Gunblade", "RPG", "Grenade Launcher", "Wildcat", "Flamethrower"]), ("C", ["Minigun"])],
    "Secondary": [("S", ["Exogun"]), ("A", ["Revolver", "Shorty", "Uzi", "Energy Pistols", "Daggers"]), ("B", ["Handgun", "Spray", "Slingshot", "Warper"]), ("C", ["Flare Gun"])],
    "Melee": [("S", ["Katana", "Scythe"]), ("A", ["Knife", "Trowel", "Spear"]), ("B", ["Riot Shield", "Chainsaw"]), ("C", ["Battle Axe", "Maul", "Fists"])],
    "Utility": [("S", ["Medkit"]), ("A", ["Freeze Ray", "Grenade", "Molotov", "Subspace Tripmine"]),
                ("B", ["Holodome", "Grappler", "Satchel", "Smoke Grenade", "Jump Pad", "War Horn", "Warpstone"]), ("C", ["Flashbang"])],
}
TIER_WHY = {"S": "It fits almost any loadout and rarely feels like the wrong pick.", "A": "It is strong in the right hands or on the right map.",
            "B": "It works, but it needs a specific plan or team to shine.", "C": "It is fun or situational, but other picks in the slot usually do the job better."}
TIER_OF = {nm: (t, TIER_WHY[t]) for slot in TIERS.values() for t, lst in slot for nm in lst}
TIER_COL = {"S": "#ff5f6d", "A": "#ffb020", "B": "#5fd36a", "C": "#4aa3ff"}


def tier_faq():
    return [("What is the best weapon in RIVALS?", "In our view the free Assault Rifle is still the safest primary, with the Exogun, Katana, Scythe and Medkit leading their slots. That is opinion; the best pick depends on your aim and the map."),
            ("Is this an official RIVALS tier list?", "No. Nosniy Games does not publish one. This is our own ranking, and each weapon's page explains how it plays so you can disagree with us."),
            ("What is the best free loadout?", "The starter loadout of Assault Rifle, Handgun, Fists and Grenade is genuinely good. The first cheap upgrades most players make are a Katana or Scythe in the melee slot."),
            ("Why is the Minigun so low?", "It hits hard, but the slow movement and spin-up make it easy to punish in the small duels that most of RIVALS is played in."),
            ("Are mode-exclusive weapons ranked?", "No. Weapons that only appear in RIVALS RNG or Gun Game cannot go in a normal loadout, so they are left out.")]


def tier_body():
    by = WBY(); out = []
    for slot in SLOTS:
        rows = []
        for t, lst in TIERS[slot]:
            chips = "".join(f'<li><a class="rv-tchip" href="{by[x]["path"]}">{wthumb(by[x], 40)}<span>{esc(x)}</span></a></li>' for x in lst)
            rows.append(f'<div class="rv-tier"><div class="rv-tl" style="--tc:{TIER_COL[t]}">{t}</div><ul class="rv-tw">{chips}</ul></div>')
        why = " ".join(f"<strong>{esc(x)}</strong>: {esc(by[x]['role'][0].lower() + by[x]['role'][1:])}." for x in TIERS[slot][0][1])
        out.append(f'<h2 id="{slot.lower()}">Best {slot} Weapons</h2><div class="rv-tiers">{"".join(rows)}</div><p>Top of the slot: {why}</p>')
    lede = "Our take on every unlockable RIVALS weapon, slot by slot, from S tier to C tier, with a short reason for each pick and the best loadouts to build."
    links = [(WPN, "All weapons"), (GUIDE, "Beginner guide"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<p class="lead"><strong>This tier list is our opinion.</strong> It is not an official ranking and it is not taken from any other site. We ranked weapons by how often they feel like a good choice across 1v1 to 5v5 duels, how forgiving they are, and how well they cover other slots. Mode-exclusive weapons are left out because you cannot equip them normally.</p>
<h2 id="how">How to Read the Tiers</h2>
<ul><li><strong>S</strong>: {TIER_WHY['S']}</li><li><strong>A</strong>: {TIER_WHY['A']}</li><li><strong>B</strong>: {TIER_WHY['B']}</li><li><strong>C</strong>: {TIER_WHY['C']}</li></ul>
{''.join(out)}
<h2 id="loadouts">Loadouts We Like</h2>
<ul>
<li><strong>Free and solid:</strong> <a href="{by['Assault Rifle']['path']}">Assault Rifle</a>, <a href="{by['Handgun']['path']}">Handgun</a>, <a href="{by['Katana']['path']}">Katana</a>, <a href="{by['Grenade']['path']}">Grenade</a>. Swap the Fists for a 45-Key Katana and the starter kit gets a bullet answer.</li>
<li><strong>Long range:</strong> <a href="{by['Sniper']['path']}">Sniper</a>, <a href="{by['Uzi']['path']}">Uzi</a>, <a href="{by['Scythe']['path']}">Scythe</a>, <a href="{by['Freeze Ray']['path']}">Freeze Ray</a>. Snipe, dash away, and freeze anyone who rushes you.</li>
<li><strong>Close-range rush:</strong> <a href="{by['Shotgun']['path']}">Shotgun</a>, <a href="{by['Revolver']['path']}">Revolver</a>, <a href="{by['Knife']['path']}">Knife</a>, <a href="{by['Flashbang']['path']}">Flashbang</a>. Flash the corner, then push.</li>
<li><strong>Team support:</strong> <a href="{by['Burst Rifle']['path']}">Burst Rifle</a>, <a href="{by['Exogun']['path']}">Exogun</a>, <a href="{by['Trowel']['path']}">Trowel</a>, <a href="{by['Medkit']['path']}">Medkit</a>. Walls and heals keep a 3v3 or 5v5 alive.</li>
</ul>
<h2 id="change">Why Tiers Change</h2>
<p>RIVALS gets regular balance updates, and a single patch can move a weapon up or down. Update 25 alone changed damage drop-off on many guns and buffed the Permafrost, so treat this list as a snapshot from {CH}. If a weapon you love sits low, it may still be the right pick for your style; the per-weapon pages explain how each one plays.</p>
{faq_block("RIVALS Tier List FAQ", tier_faq())}
{credit()}
{related([WPN, GUIDE, RANK, MAPS, FAQP])}
{src_list(["fdwpn", "bxw", "sg", "ts4"], ["Weapon mechanics behind each grade come from the sources above; the grades themselves are ours."])}"""
    return wrap(TIER, hero("RIVALS <b>Tier List</b>: Best Weapons", lede, links, "onyx"), inner)


# ---------------- maps ----------------
def maps_faq():
    m = D()["maps"]["maps"]
    return [("How many maps does RIVALS have?", f"We cover {sum(1 for x in m if x['grp'] == 'Regular')} regular maps and {sum(1 for x in m if x['grp'] == 'Big')} Big maps that you can get in normal play. On top of that there are legacy versions for private servers, experimental maps and special mode maps."),
            ("What are Big maps in RIVALS?", "Larger versions of regular arenas made for bigger teams. They are used for 3v3 and up, plus modes such as Free For All and Team Deathmatch."),
            ("Which maps are in Ranked?", "Only a competitive pool. The table marks which formats (1v1, 2v2 or 3v3) each map is in, where our sources agree."),
            ("What is the newest RIVALS map?", "Clash, added in Season 4 Part 2 in November 2026 for 1v1 and 2v2, including Ranked."),
            ("Where are the Jump Shards?", "Several maps hide one, including Bridge, Construction, Crossroads, Docks and Station. Collect nine to unlock the Jump Pad.")]


def maps_body():
    md = D()["maps"]; ms = md["maps"]
    DC = {"Easy": "#5fd36a", "Medium": "#ffb020", "Hard": "#ff5f6d"}
    rows = []
    for m in ms:
        im = (f'<span class="sfa-th sfa-th-real rv-mapth"><img src="{_ver(A + "maps/sm/" + m["img"] + ".webp")}" alt="{esc(m["n"])} map in RIVALS" width="96" height="54" loading="lazy" decoding="async"></span>' if m.get("img") else "")
        rk = "—" if m.get("ranked_unsure") else (", ".join(m["ranked"]) if m["ranked"] else "No")
        d = m["diff"] or "—"
        rows.append(f'<tr id="map-{m["img"] or m["n"].lower()}" data-grp="{m["grp"]}" data-name="{esc(m["n"].lower())}"><td><span class="sfa-nm">{im}{esc(m["n"])}</span></td><td>{m["grp"]}</td>'
                    f'<td data-sort="{ {"Easy": 1, "Medium": 2, "Hard": 3}.get(m["diff"], 9)}">' + (f'<span class="sfa-rar" style="--rar:{DC[d]}"><i></i>{d}</span>' if d in DC else "—") + f'</td>'
                    f'<td>{esc(m["creator"] or "—")}</td><td>{esc(rk)}</td></tr>')
    fb = filter_bar("map-table", [("Regular", "#4aa3ff"), ("Big", "#c76bff")], "Search maps, e.g. Docks", "maps")
    tbl = table("map-table", f"RIVALS maps with difficulty, creator and Ranked formats (checked {CH})", ["Map", "Group", "Difficulty", "Built by", "Ranked"], rows)
    feat = [m for m in ms if m["n"] in ("Arena", "Crossroads", "Docks", "Station", "Bridge", "Construction", "Onyx", "Splash")]
    cards = "".join(f'<figure class="rv-mapcard"><img src="{_ver(A + "maps/" + m["img"] + ".webp")}" alt="The {esc(m["n"])} map in RIVALS" width="640" height="360" loading="lazy" decoding="async">'
                    f'<figcaption><strong>{esc(m["n"])}</strong>{(" · " + esc(m["diff"])) if m["diff"] else ""} · <a href="{esc(m["src"])}" rel="noopener" target="_blank">image: RIVALS Wiki (Fandom)</a></figcaption></figure>' for m in feat)
    lede = f"Every regular and Big map in RIVALS with a picture, difficulty, who built it and whether it is in the Ranked pool, plus tips for the maps you will see most."
    links = [(MODES, "Game modes"), (RANK, "Ranked"), (GAME_URL, "Play on Roblox", True)]
    notes = md["notes"]
    inner = f"""<p class="lead">Matches in RIVALS start with a quick map vote. Small duels use the regular arenas, while 3v3 and larger matches move to the Big versions. Each map has a difficulty colour in the vote screen: green for Easy, yellow for Medium and red for Hard.</p>
<div class="rv-mapgrid">{cards}</div>
{fb}
{tbl}
{credit(f" {sum(1 for m in ms if m.get('img'))} of {len(ms)} maps have a picture.")}
<h2 id="groups">Regular, Big and Other Maps</h2>
<p><strong>Regular maps</strong> are the everyday arenas for 1v1 and 2v2. <strong>Big maps</strong> stretch the same themes out for 3v3, 4v4 and 5v5 and for big-lobby modes like Free For All and Team Deathmatch. Beyond those, the game keeps <strong>legacy</strong> versions of reworked maps for private servers, a handful of <strong>experimental</strong> maps that may change or vanish, and special maps used by modes such as Spleef and Hardcore Parkour. We only list the regular and Big maps in the table because the others change too often for two sources to agree.</p>
<p>The newest arena is <strong>Clash</strong>, which arrived with Season 4 Part 2 in November 2026 for 1v1 and 2v2 play, Ranked included.</p>
<h2 id="tips">Map Tips That Work Everywhere</h2>
<ul><li>Spend your first match on a new map learning where the high ground is; most RIVALS maps are mirrored, so what you learn on one side works on the other.</li>
<li>On Hard maps such as Construction, Dimension and Onyx, falling is a real threat. Movement tools like the Scythe or Grappler are worth more there.</li>
<li>Long maps like Docks reward a Sniper or Crossbow; tight ones like Arena and Backrooms favour shotguns and melee.</li>
<li>Map contracts reward round wins on each map, Ranked included, so playing a variety of maps pays out over time.</li></ul>
<h2 id="shards">Jump Shards</h2>
<p>Some maps hide a Jump Shard. Bloxodes lists one on Bridge, Construction, Crossroads, Docks and Station, and nine shards unlock the <a href="{WBY()['Jump Pad']['path']}">Jump Pad</a> utility, the only weapon you cannot buy with Keys.</p>
<h2 id="ranked">Maps in Ranked</h2>
<p>Ranked uses a smaller, competitive map pool, and the pool differs between 1v1, 2v2 and 3v3. Before each Ranked match, three maps are offered and each team bans one. See our <a href="{RANK}">Ranked guide</a> for the full ban rules.</p>
{faq_block("RIVALS Maps FAQ", maps_faq())}
{left_out(["Difficulty and creator for maps where only one source lists them (shown as a dash)."] + [esc(x) + "." for x in notes] +
           ["Legacy, experimental and special maps (Baseplate, Legacy Docks, Gate, Brawl, Factory and others): their status changes too often for two sources to match.",
            "Mode screenshots: we found no licensed game mode screenshots, so the modes page uses map pictures only where relevant."])}
{related([MODES, RANK, WPN, GUIDE])}
{src_list(["fdmaps", "bxm", "fdrank", "rbx", "ts4"])}"""
    return wrap(MAPS, hero("RIVALS <b>Maps</b>", lede, links, "docks"), inner)


# ---------------- game modes ----------------
MODES_STD = [("1v1 to 5v5 Duels", "The core of the game. Teams of one to five fight best-of rounds after a map vote, and the first team to win five rounds takes the match. Matches of 3v3 and above are played on the Big maps."),
             ("Beginner 2v2", "A starter queue only open to new accounts with few wins. It always uses the Arena map and briefly shows enemies through walls at the start of a round so newcomers learn where fights happen."),
             ("Ranked", "Competitive 1v1, 2v2 and 3v3 with ELO, map and weapon bans and seasonal rewards. It has its own entry requirements; see the Ranked guide."),
             ("Free For All", "A 16-player, eight-minute brawl on a Big map. The top five scorers count as winners. Players have 100 health and the War Horn, Riot Shield, Smoke Grenade and Flashbang are banned."),
             ("Team Deathmatch", "Two teams race to 250 points over eight minutes, with two points per elimination and players able to join mid-match. Health is 100 and the same four weapons as Free For All are banned."),
             ("Gun Game", "Everyone works through the same weapon ladder. Each elimination or assist gives a point and a new weapon, while your melee stays the same. The ladder finishes on the Glass Cannon and then the Glast Shard.")]
MODES_ROT = [("1v1v1 / 2v2v2 / 3v3v3", "Normal duel rules with three teams at once, always on Big maps."),
             ("Spleef", "No player damage at all: armed with a Crossbow and Grenade, you shoot out floor tiles under the other team across three random layers. Three points wins."),
             ("Juggernaut", "One player becomes a 3,000-health, low-gravity Juggernaut against seven hunters with normal 100 health."),
             ("Swift Standoff", "Everyone has 1 health, a Revolver with a single round and a Knife that can dash."),
             ("Default Duel", "Everyone is forced onto the free loadout: Assault Rifle, Handgun, Fists and Grenade."),
             ("Bunny Sniping", "Gravity is turned way down, and you can only pick from a short list: Crossbow, Sniper, Flare Gun, Shorty, Katana, Scythe, Subspace Tripmine or Flashbang."),
             ("Tag Team", "Players fight one at a time while teammates watch, until one team runs out. Three points wins."),
             ("Chicken Game", "Red light, green light: moving, shooting or scoping while the screen is red eliminates you."),
             ("RIVALS RNG", "Your only loadout item is the RNG Dice. Each roll hands you a random weapon (mode-only ones can show up too), and you can keep up to two rolls in hand."),
             ("Head Honcho", "Each team protects a Honcho armed with Fists and a random utility while the others carry Handguns. Lose the Honcho, lose the round."),
             ("Hardcore Parkour", "Teams race through randomly built obby stages instead of shooting. First to three round wins."),
             ("Double Trouble", "Dual-wielding: your primary and secondary are equipped together, and so are your melee and utility."),
             ("Mirror Matchup", "Every player gets the same random loadout each round, including weapons nobody owns."),
             ("Limitless Loadout", "Slot rules are switched off, so you can bring any weapon in any of the four slots.")]
MODES_EV = [("Easy Exploits", "An April Fools' joke mode that hands everyone a built-in triggerbot, aim lock and wallhacks. Outside April Fools' Day it only turns up in certain private servers."),
            ("Zombie Tower", "A cooperative climb up a tower through waves of zombies, from the 2026 Spooky Event.")]


def modes_faq():
    return [("How many game modes does RIVALS have?", f"We count {len(MODES_STD)} always-on modes, {len(MODES_ROT)} rotating modes that share one slot, and occasional event modes such as Easy Exploits and Zombie Tower."),
            ("What is the best mode for beginners?", "Beginner 2v2 if you can still queue it; it is limited to new accounts and always on Arena. After that, Gun Game is a great way to try every weapon."),
            ("How often does the rotating mode change?", "Our sources disagree: the Fandom wiki says a new rotating mode comes up every hour, while Bloxodes describes a daily change. Either way the list loops, so missed modes come back."),
            ("Are any weapons blocked in FFA or TDM?", "The War Horn, Riot Shield, Smoke Grenade and Flashbang."),
            ("Duel Zone pads or the Play button: which should I use?", "Duel Zone pads in the lobby match you with players in the same server for standard duels and three-team matches. The Play button matchmakes across servers and covers every mode, Ranked included.")]


def modes_body():
    def sec(lst):
        return "".join(f'<h3>{esc(nm)}</h3><p>{esc(d)}</p>' for nm, d in lst)
    lede = "Every RIVALS game mode explained in plain words: the always-on duels, Ranked, Free For All, Team Deathmatch and Gun Game, every rotating mode and the event specials."
    links = [(RANK, "Ranked guide"), (MAPS, "Maps"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<p class="lead">RIVALS splits its modes into three groups. Standard modes are always there. Rotating modes share a single slot that cycles through a list. Event modes appear only for special occasions. All of them are reached from the Play button in the lobby, and standard duels can also be started from the Duel Zone pads.</p>
<h2 id="standard">Standard Modes (Always On)</h2>
{sec(MODES_STD)}
<h2 id="rotating">Rotating Modes</h2>
<p>One slot in the Play menu holds a rotating mode that changes on a timer and loops once it reaches the end of its list. Sources disagree on how often it changes (hourly on the Fandom wiki, daily on Bloxodes), so check the Play menu for the current one.</p>
{sec(MODES_ROT)}
<h2 id="event">Event Modes</h2>
{sec(MODES_EV)}
<h2 id="pick">Which Mode Should You Play?</h2>
<ul><li><strong>Learning the game:</strong> Beginner 2v2, then normal 1v1 and 2v2 duels.</li>
<li><strong>Trying weapons you do not own:</strong> Gun Game, Mirror Matchup and RIVALS RNG all hand you weapons for free.</li>
<li><strong>Warming up your aim:</strong> Free For All has constant action, and Default Duel puts everyone on the same free loadout.</li>
<li><strong>Climbing:</strong> Ranked, once you meet the requirements in our <a href="{RANK}">Ranked guide</a>.</li>
<li><strong>Taking a break from aim:</strong> Hardcore Parkour and Spleef need movement more than shooting.</li></ul>
<h2 id="queue">Duel Zone vs the Play Button</h2>
<p>Every lobby has a Duel Zone with pads for each team size. Stand on a pad, ready up, and you fight players from the same server. The Play button instead matchmakes you across servers and is the only way into Ranked, the big-lobby modes and the rotating slot.</p>
{faq_block("RIVALS Game Modes FAQ", modes_faq())}
{left_out(["How often the rotating slot changes: the Fandom wiki says hourly and Bloxodes says daily, so we describe both.",
           "Gargoyle Tower and other past event modes that only one source covers in detail.",
           "Mode screenshots: we found no licensed screenshots of the modes themselves. Fridge's own gameplay shots can go in each section later."])}
{related([RANK, MAPS, WPN, GUIDE])}
{src_list(["fdmodes", "bxg", "rbx"])}"""
    return wrap(MODES, hero("RIVALS <b>Game Modes</b>", lede, links, "station"), inner)


# ---------------- ranked ----------------
RANKS = [("Bronze", "0", "III, II, I"), ("Silver", "600", "III, II, I"), ("Gold", "1,200", "III, II, I"), ("Platinum", "1,800", "III, II, I"),
         ("Diamond", "2,400", "III, II, I"), ("Onyx", "3,000", "III, II, I"), ("Nemesis", "3,600", "Single tier"), ("Archnemesis", "Top 200 players", "Single tier")]


def rank_faq():
    return [("How do you unlock Ranked in RIVALS?", "Play 10 standard duels, reach level 100, complete 50 tasks, have a Roblox account at least 30 days old that is verified and age-checked. Spending 200 Robux in RIVALS skips the requirements."),
            ("What are the RIVALS ranks in order?", "Bronze, Silver, Gold, Platinum, Diamond, Onyx, Nemesis and Archnemesis. Bronze to Onyx each have three divisions 200 ELO apart."),
            ("How does ELO decay work?", "From Onyx I up, you need 10 Ranked duels every 3 days. Miss that and you lose 100 ELO a day until you play or fall to 3,000 ELO."),
            ("What is an ELO Shield?", "A daily shield that stops ELO loss for one match. It is used up win or lose, does not stack, and stops being handed out from Platinum I upward."),
            ("What do you get for Archnemesis?", "Past seasons gave the top 200 a Mythical Arch weapon skin, such as the Arch Katana in Season 0 and the Arch Uzi in Season 3.")]


def rank_body():
    ic = lambda r: f'<img src="{_ver(A + "icons/rank-" + r.lower() + ".webp")}" alt="{esc(r)} rank icon in RIVALS" width="40" height="40" loading="lazy" decoding="async">'
    rows = [f'<tr><td><span class="sfa-nm"><span class="sfa-th sfa-th-real">{ic(r)}</span>{esc(r)}</span></td><td>{esc(e)}</td><td>{esc(s)}</td></tr>' for r, e, s in RANKS]
    tbl = table(None, f"RIVALS ranks and the ELO each one starts at (checked {CH})", ["Rank", "Starts at (ELO)", "Divisions"], rows, sortable=False)
    lede = "How Ranked works in RIVALS: how to unlock it, every rank and the ELO it needs, bans, ELO Shields, decay, penalties and the rewards for each season."
    links = [(MODES, "Game modes"), (TIER, "Tier list"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<p class="lead">Ranked is the competitive side of RIVALS. You play 1v1, 2v2 or 3v3, win or lose ELO each match, and climb from Bronze to Nemesis. The top 200 players on the leaderboard hold the Archnemesis rank.</p>
<h2 id="unlock">How to Unlock Ranked</h2>
<p>Ranked has entry rules to keep out throwaway accounts. You need all of these:</p>
<ul><li>10 standard duels played (wins and losses both count)</li><li>Level 100</li><li>50 tasks completed</li><li>A Roblox account at least 30 days old</li><li>A verified Roblox account that has passed Roblox's age check</li></ul>
<p>Alternatively, spending 200 Robux in RIVALS removes every requirement. After you get in, 10 placement matches decide your starting rank, and your finish last season nudges where you land.</p>
<h2 id="ranks">Every Rank and the ELO It Needs</h2>
{tbl}
<p>Each division from Bronze to Onyx spans 200 ELO, so Bronze III starts at 0, Bronze II at 200, Bronze I at 400 and Silver III at 600. Nemesis is one open tier above 3,600 ELO, and Archnemesis is simply the top 200 on the leaderboard.</p>
{credit()}
<h2 id="bans">Bans and Match Rules</h2>
<p>Before each match three maps are offered. Each team bans one, and the map left over is played. Each team also bans two weapons. The free starter weapons can only be banned if every player owns more than four weapons in that slot, so owning a full category protects your default picks.</p>
<p>Ranked also changes a few settings: third-person view is off, aim assist is weaker, and you can change your loadout at most twice per duel. Win streaks are safe while you play Ranked.</p>
<h2 id="shields">ELO Shields</h2>
<p>Once your rank is revealed you get one ELO Shield a day. It blocks the ELO loss from one match but is spent whether you win or lose, and shields never stack. From Platinum I upward the free daily shield stops, so every loss counts.</p>
<h2 id="decay">ELO Decay</h2>
<p>From Onyx I upward you must play 10 Ranked duels every 3 days. If you do not, 100 ELO drains each day until you play again or drop to 3,000 ELO.</p>
<h2 id="penalty">Leaving and Party Rules</h2>
<p>Leaving a Ranked match counts as a loss and locks you out of matchmaking for 15 minutes. If you queue with friends, everyone in the party has to be within 400 ELO of each other.</p>
<h2 id="rewards">Season Rewards</h2>
<p>At the end of each season you are paid in Glory, a currency for the Ranked Shop, based on your wins and final ELO. A Ranked Contract also tracks your wins and ends with a free skin at 200 wins. The top 200 have received a Mythical Arch skin, such as the Arch Katana in Season 0 and the Arch Uzi in Season 3.</p>
<h2 id="climb">Tips for Climbing</h2>
<ul><li>Play on maps you know; use your map ban on the one you are worst at.</li><li>Own more than four weapons in a slot so your defaults cannot be banned out.</li><li>Use your daily shield early while you are still below Platinum.</li><li>Pick reliable weapons over flashy ones; our <a href="{TIER}">tier list</a> is a starting point.</li></ul>
{faq_block("RIVALS Ranked FAQ", rank_faq())}
{left_out(["The extra trusted-device and hardware checks: one source lists them, another does not, so we only mention the account checks they share.",
           "Arch skins for Seasons 1, 2 and 4: the Fandom wiki lists more names than Bloxodes, which says the Season 4 reward was not yet announced.",
           "The exact Glory formula and per-season Ranked Contract tiers, which only one source spells out."])}
{related([MODES, MAPS, TIER, KEYS])}
{src_list(["fdrank", "mhrank", "bxr", "fdglory"])}"""
    return wrap(RANK, hero("RIVALS <b>Ranked</b> Guide", lede, links, "onyx"), inner)


# ---------------- cosmetics ----------------
def cos_faq():
    return [("Do skins change weapon stats in RIVALS?", "No. Skins, wraps, charms and finishers are cosmetic only. Some skins add new sounds or animations, but none change damage or speed."),
            ("How do you get free skins?", "Earn Skin Tickets, mostly from the Season Pass, and use them on a Skin Case. Ranked players can also buy Glorious skins with Glory."),
            ("How much is a Wrap Box?", "5 Keys. Each one gives a random wrap for a random weapon. Wrap Box 1, 2 and 3 are separate pools at the same price."),
            ("How do you get charms?", "Charm Capsules cost 3 Keys each, and weapon contracts, map contracts, codes and bundles also give charms."),
            ("What is a finisher?", "A visual effect that plays on an enemy you eliminate. Finisher Packs cost 10 Keys.")]


def cos_body():
    box = lambda k, alt: f'<img class="rv-ico" src="{_ver(A + "icons/" + k + ".webp")}" alt="{esc(alt)}" width="80" height="80" loading="lazy" decoding="async">'
    lede = "How RIVALS cosmetics work: skins, wraps, charms, finishers and emotes, what each one changes, and every way to get them with Keys, Skin Tickets, Glory or Robux."
    links = [(KEYS, "Keys & cases"), (CODES, "Codes"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<p class="lead">Nothing you buy for looks in RIVALS changes how a weapon performs. Cosmetics are pure style, and there are five kinds: skins, wraps, charms, finishers and emotes. Here is what each one is and the cheapest way to get it.</p>
<h2 id="skins">Skins</h2>
<p>A skin replaces a weapon's model with a new design, and some also bring their own sounds or animations. Most come from Skin Cases, which cost 249 Robux each or can be opened with Skin Tickets. The three permanent cases are always in the Shop, and seasonal Spooky, Festive and Summer cases come back with their events. A small rotating set of skins is also sold directly in the Daily Shop.</p>
<p>The free route is Skin Tickets, which you mostly earn from the Season Pass. Ranked players have a second route: Glorious skins in the Ranked Shop, bought with Glory at the end of a season.</p>
<h2 id="wraps">Wraps</h2>
<div class="rv-row">{box("box-wrap-box", "Wrap Box from RIVALS")}<p>A wrap swaps the colour or pattern on a weapon or skin. Some wraps apply to one random weapon; universal wraps cover every weapon you own, including ones you buy later. The usual source is a Wrap Box at 5 Keys, which gives one random wrap for a random weapon. Wrap Box 1, 2 and 3 are different pools rather than better tiers. Wraps also come from weapon contracts, the Daily Shop, chests and the Season Pass.</p></div>
<h2 id="charms">Charms</h2>
<div class="rv-row">{box("box-charm-capsule", "Charm Capsule from RIVALS")}<p>Charms are small trinkets that hang off a weapon. A Charm Capsule costs just 3 Keys, making it the cheapest container in the game. Charms also drop from weapon and map contracts, chests, codes, bundles and the Season Pass, and ranked seasons hand out a charm showing your final rank.</p></div>
<h2 id="finishers">Finishers</h2>
<div class="rv-row">{box("box-finisher-pack", "Finisher Pack from RIVALS")}<p>A finisher is the effect that plays on an opponent when you eliminate them. Finisher Packs cost 10 Keys and there are two pools, Finisher Pack and Finisher Pack 2. Event chests, bundles and the Season Pass give finishers too.</p></div>
<h2 id="emotes">Emotes</h2>
<p>Emotes let you dance, pose or show off. They come from the Daily Shop for Keys, bundles, the Season Pass and events.</p>
<h2 id="contracts">Contracts: Free Cosmetics for Playing</h2>
<p>Every weapon has contracts that pay out as you use it: some count eliminations or damage, others count time with the weapon in your loadout. Early steps give Keys and Charm Capsules, and later ones unlock wraps and a charm for that weapon. Map contracts work the same way with round wins on each map. Just playing a weapon you like steadily unlocks its cosmetics.</p>
<h2 id="spend">Is It Worth Spending on Cosmetics?</h2>
<p>Our advice: weapons first. A new weapon changes every match, while cosmetics only change how it looks. Once your loadout options feel complete, leftover Keys go furthest on Charm Capsules and Wrap Boxes, and Skin Tickets from the Season Pass cover skins for free players.</p>
{credit()}
{faq_block("RIVALS Cosmetics FAQ", cos_faq())}
{left_out(["Exact counts of skins, wraps, charms and finishers: Bloxodes and the Fandom wiki count them differently, and both change every update.",
           "How many Skin Tickets open a case and the Daily Shop prices, which we found in only one source each.",
           "Full lists of every skin and wrap. The Fandom wiki keeps those up to date."])}
{related([KEYS, CODES, RANK, WPN])}
{src_list(["fdskins", "fdwraps", "fdcharms", "fdfin", "fdemo", "fdcon", "bxs", "bxwr", "bxch", "bxf", "bxl", "rbx"])}"""
    return wrap(COS, hero("RIVALS <b>Skins, Wraps &amp; Charms</b>", lede, links, "splash"), inner)


# ---------------- keys & currency ----------------
CURR = [("Keys", "Keys", "The main currency. Buys weapons, wraps, charms, finishers, emotes, boxes and packs, Daily Shop refreshes and win streak recovery.", "Tasks, contracts, codes, the Prize Wheel and Robux bundles"),
        ("Skin Tickets", "Skin Tickets", "Opens Skin Cases and buys certain Daily Shop skins.", "Mainly the Season Pass"),
        ("Glory", "Glory", "Spent only in the Ranked Shop on Glorious cosmetics.", "End of each Ranked season, based on wins and final ELO"),
        ("Jump Shard", "Jump Shard", "Unlocks the Jump Pad once you have nine.", "Hidden on several maps"),
        ("Candy", "Candy", "Spooky event chest and shop.", "Spooky events"),
        ("Crystals", "Crystals", "Festive event chest, Festive Wrap Boxes and shop.", "Festive events"),
        ("Pearls", "Pearls", "Summer event chest and shop.", "Summer events")]
BUNDLES = [("Key Bundle", 49, 10), ("Mega Key Bundle", 199, 40), ("Super Key Bundle", 449, 90), ("Ultra Key Bundle", 2199, 450), ("Legendary Key Bundle", 4999, 1100)]
BOXES = [("Charm Capsule", "box-charm-capsule", "3 Keys", "One random charm"), ("Wrap Box (1, 2 or 3)", "box-wrap-box", "5 Keys", "One random wrap for a random weapon"),
         ("Finisher Pack (1 or 2)", "box-finisher-pack", "10 Keys", "One random finisher"), ("Skin Case (1, 2 or 3)", None, "249 Robux or Skin Tickets", "One random weapon skin"),
         ("Festive Wrap Box", None, "10 Crystals", "Festive wraps (event only)"), ("Haunted / Jolly / Tropical Chest", None, "30 of the event currency", "Event cosmetics"),
         ("Standard Weapon Crate", "box-standard-weapon-crate", "Free", "A weapon unlock, from the advent calendar or a welcome-back gift")]


def keys_faq():
    return [("How do you get Keys fast in RIVALS?", "Do your daily tasks every day, redeem every active code, and play weapons you have not maxed so their contracts pay out. Robux bundles are the only instant option."),
            ("How much do Key bundles cost?", "10 Keys for 49 Robux, 40 for 199, 90 for 449, 450 for 2,199 and 1,100 for 4,999 Robux. Regional pricing can change these."),
            ("What should I spend Keys on first?", "Weapons. A Katana, Scythe or Medkit changes far more matches than any cosmetic."),
            ("Are there RIVALS codes for free Keys?", "Yes, Nosniy Games releases codes for small amounts of Keys. Our RIVALS codes page lists the working ones."),
            ("Do event currencies expire?", "Candy, Crystals and Pearls belong to their events. Spend them before the event shop closes.")]


def keys_body():
    ic = lambda k: f'<img src="{_ver(A + "icons/cur-" + k.lower().replace(" ", "-") + ".webp")}" alt="{esc(k)} currency icon in RIVALS" width="40" height="40" loading="lazy" decoding="async">'
    crow = [f'<tr><td><span class="sfa-nm"><span class="sfa-th sfa-th-real">{ic(k)}</span>{esc(nm)}</span></td><td>{esc(use)}</td><td>{esc(get)}</td></tr>' for k, nm, use, get in CURR]
    ctbl = table(None, f"RIVALS currencies, what they buy and where they come from (checked {CH})", ["Currency", "What it buys", "How to earn it"], crow, sortable=False)
    brow = [f'<tr><td>{esc(nm)}</td><td data-sort="{r}">{n(r)} Robux</td><td data-sort="{k}">{n(k)} Keys</td><td data-sort="{r / k:.2f}">{r / k:.1f} Robux</td></tr>' for nm, r, k in BUNDLES]
    btbl = table("bundle-table", "RIVALS Key bundles and Robux per Key", ["Bundle", "Price", "Keys", "Robux per Key"], brow)
    bxrow = []
    for nm, k, cost, what in BOXES:
        im = f'<span class="sfa-th sfa-th-real"><img src="{_ver(A + "icons/" + k + ".webp")}" alt="{esc(nm)} in RIVALS" width="40" height="40" loading="lazy" decoding="async"></span>' if k else ""
        bxrow.append(f'<tr><td><span class="sfa-nm">{im}{esc(nm)}</span></td><td>{esc(cost)}</td><td>{esc(what)}</td></tr>')
    bxtbl = table(None, "RIVALS cases, boxes, packs and crates", ["Container", "Cost", "What you get"], bxrow, sortable=False)
    lede = "Everything about Keys and the other RIVALS currencies: how to earn Keys for free, Key bundle prices, and what every case, box, pack and crate costs and gives you."
    links = [(CODES, "Free Key codes"), (COS, "Cosmetics"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<p class="lead">Keys are the currency that runs RIVALS. You earn them by playing, and they buy nearly everything, weapons included. A few other currencies cover skins, Ranked rewards, the Jump Pad and seasonal events.</p>
<h2 id="currencies">Every RIVALS Currency</h2>
{ctbl}
<h2 id="earn">How to Earn Keys for Free</h2>
<ol><li><strong>Daily tasks.</strong> New tasks arrive every day and pay Keys; keeping a streak going raises the rewards. New players also get a one-time set of beginner tasks.</li>
<li><strong>Weapon contracts.</strong> Every weapon pays out as you use it; the first playtime step gives a Key after just a few minutes, so each new weapon you try pays a little back.</li>
<li><strong>Map contracts.</strong> Winning rounds on each map earns rewards over time.</li>
<li><strong>Codes.</strong> Check our <a href="{CODES}">RIVALS codes</a> page for the current free Keys.</li>
<li><strong>The Prize Wheel.</strong> Daily tasks hand out free spins, and most rolls pay Keys or Goodie Bags.</li></ol>
<h2 id="bundles">Key Bundles for Robux</h2>
<p>If you would rather pay, Keys come in five Robux bundles. Bigger bundles give a little more per Robux, and the larger ones add extra items such as Charm Capsules and wraps.</p>
{btbl}
<h2 id="boxes">Cases, Boxes, Packs and Crates</h2>
{bxtbl}
<p>The cheap end is all Keys: a Charm Capsule for 3, a Wrap Box for 5 and a Finisher Pack for 10. Numbered boxes are separate design pools at the same price, not upgrades. Skin Cases cost Robux but the permanent ones also accept Skin Tickets. Event chests cost 30 of that event's currency, and the free Standard Weapon Crate is the only container that gives you a weapon.</p>
<h2 id="spend">How We Would Spend Keys</h2>
<p>Unlock weapons first, starting with the slot you like least in the free loadout. Cheap Standard weapons such as the Katana (45 Keys) or Scythe (40 Keys) are strong buys. Save for a Prime pick like the Medkit or Exogun next. Put spare Keys into Charm Capsules and Wrap Boxes only when your loadout feels complete.</p>
{credit()}
{faq_block("RIVALS Keys FAQ", keys_faq())}
{left_out(["Exact daily task rewards and streak bonuses, which change often and differ between sources.",
           "Season Pass level prices and the contents of each tier, listed on only one source.",
           "Bonus items inside each Key bundle beyond the Key amount, where the two wikis list different extras."])}
{related([CODES, COS, WPN, RANK])}
{src_list(["fdkeys", "mhkeys", "fdcur", "bxc", "bxl", "fdcc", "fdwb", "fdfp", "fdcases", "fdswc", "fdtasks", "fdcon"])}"""
    return wrap(KEYS, hero("RIVALS <b>Keys &amp; Currency</b>", lede, links, "bridge"), inner)


# ---------------- controls ----------------
CTRL_PC = [("Move", "W A S D"), ("Jump", "Space"), ("Sprint", "Shift"), ("Fire / main attack", "Left mouse button"), ("Aim down sights / alt attack", "Right mouse button"),
           ("Reload", "R"), ("Crouch and slide", "C (some guides list Ctrl)"), ("Melee ability", "F"), ("Utility ability", "G")]


def ctrl_faq():
    return [("How do you slide in RIVALS?", "Sprint, then press crouch (C by default). The game even has a beginner task that asks you to slide three times in the Shooting Range."),
            ("Can you change keybinds in RIVALS?", "Yes. Open Settings in the lobby; keybinds, crosshair and most toggles can be changed there."),
            ("What platforms is RIVALS on?", "PC, phone, tablet, Xbox and PlayStation. Controller and touch players should follow the on-screen layout."),
            ("What settings do good players use?", "Common picks are Auto Sprint and Easy Slide on, camera shake off and a static crosshair. They are preferences, not rules."),
            ("Why does my aim feel different in Ranked?", "Ranked turns off third-person view and weakens aim assist, so practise in normal duels with the same settings.")]


def ctrl_body():
    rows = [f"<tr><td>{esc(a)}</td><td><kbd>{esc(k)}</kbd></td></tr>" for a, k in CTRL_PC]
    tbl = table(None, "Default RIVALS controls on PC (keyboard and mouse)", ["Action", "Default key"], rows, sortable=False)
    lede = "The default RIVALS controls on PC, how they work on controller and mobile, and the settings worth changing for smoother movement and aim."
    links = [(GUIDE, "Beginner guide"), (WPN, "Weapons"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<p class="lead">RIVALS uses standard shooter controls, so most players feel at home quickly. Below are the defaults on keyboard and mouse that at least two guides agree on, followed by the settings that make the biggest difference.</p>
<h2 id="pc">PC Controls</h2>
{tbl}
<p>Every key can be rebound in Settings. Most weapons use left click for their main attack and right click to aim or trigger a second action, such as the Katana's deflect or the Scythe's dash. The F and G keys let you use your melee and utility abilities without swapping to them first.</p>
<h2 id="console">Controller and Mobile</h2>
<p>RIVALS runs on PC, phones, tablets, Xbox and PlayStation. On touch screens every action has an on-screen button, including separate buttons for your melee and utility abilities. Controller layouts follow the usual shooter pattern with triggers to aim and fire. Because button layouts can change between updates, the in-game layout is the one to trust.</p>
<h2 id="move">Movement Basics</h2>
<p>Slide by sprinting and pressing crouch. A slide jump, where you jump right after the slide starts, keeps your speed and makes you harder to hit. Explosives such as the RPG can launch you upward when they go off near your feet. Strafing side to side while you shoot is the simplest way to dodge return fire.</p>
<h2 id="settings">Settings Worth Changing</h2>
<p>These are popular choices from settings guides and player habit, not official advice:</p>
<ul><li><strong>Auto Sprint on</strong> so you never have to hold the sprint key.</li><li><strong>Easy Slide on</strong> to make slides trigger more reliably.</li>
<li><strong>Camera shake off</strong> so explosions do not throw your aim around.</li><li><strong>Static crosshair on</strong> so it stays the same size while you move.</li>
<li><strong>Slide on Left Shift</strong> if you use Auto Sprint, so movement stays under one finger.</li></ul>
<h2 id="sens">Sensitivity</h2>
<p>There is no correct sensitivity. Start where flicking from one side of your screen to the other feels comfortable, then nudge it in small steps over several matches. Changing it every game makes your aim worse, not better.</p>
{faq_block("RIVALS Controls FAQ", ctrl_faq())}
{left_out(["The full controller button map: the guides we checked list different buttons for some actions.",
           "Recommended DPI and sensitivity numbers, which are personal preference and vary between guides."])}
{related([GUIDE, WPN, MODES, FAQP])}
{src_list(["bxb", "pgg", "dg", "gr", "rfw", "fdtasks", "rbx"])}"""
    return wrap(CTRL, hero("RIVALS <b>Controls &amp; Settings</b>", lede, links, "construction"), inner)


# ---------------- beginner guide ----------------
def guide_faq():
    return [("Is RIVALS hard for beginners?", "It is fast, but the Beginner 2v2 queue and free Shooting Range make the start easy. Most new players are competitive within a few sessions."),
            ("What should I buy first in RIVALS?", "A melee upgrade such as the Katana or Scythe is the most popular first buy, since both are cheap and change how you fight."),
            ("How do you win a match in RIVALS?", "Win five rounds. A round is won by eliminating the whole enemy team."),
            ("Where can I test weapons for free?", "The Shooting Range in the lobby lets you try any weapon before you buy it."),
            ("When can I play Ranked?", "After 10 duels, level 100 and 50 tasks, on a verified account at least 30 days old. See our Ranked guide.")]


def guide_body():
    by = WBY()
    lede = "New to RIVALS? This beginner guide covers how matches work, your free loadout, what to buy first, how to earn Keys, and the habits that win more duels."
    links = [(WPN, "Weapons"), (CTRL, "Controls"), (CODES, "Free Keys"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<p class="lead">RIVALS is a first-person shooter on Roblox by Nosniy Games. You fight in duels from 1v1 up to 5v5, and the first team to win five rounds takes the match. It is quick to learn and hard to master, which is why it is one of the most played shooters on Roblox.</p>
<h2 id="match">How a Match Works</h2>
<p>You spawn in a lobby with shops, leaderboards and a Shooting Range. Queue from the Duel Zone pads or the Play button, vote on a map, and fight. Each round ends when one team is fully eliminated, and five round wins wins the match. Between rounds you can tweak your loadout.</p>
<h2 id="loadout">Your Free Loadout</h2>
<p>Every loadout has four slots, and you start with a full set for free: the <a href="{by['Assault Rifle']['path']}">Assault Rifle</a>, <a href="{by['Handgun']['path']}">Handgun</a>, <a href="{by['Fists']['path']}">Fists</a> and <a href="{by['Grenade']['path']}">Grenade</a>. It is a balanced kit, so learn it properly before spending anything.</p>
<h2 id="steps">Your First Hour, Step by Step</h2>
<ol><li>Visit the Shooting Range and break a few targets. The beginner tasks reward this with Keys.</li>
<li>Practise sliding: sprint, then crouch. It is the most important movement skill in the game.</li>
<li>Play Beginner 2v2 while you can; it is only for new accounts and always uses the Arena map.</li>
<li>Redeem every working code on our <a href="{CODES}">RIVALS codes page</a> for free Keys.</li>
<li>Spend your first Keys on one weapon that fixes a weakness, then keep playing to fill its contract.</li></ol>
<h2 id="buy">What to Buy First</h2>
<ul><li><a href="{by['Katana']['path']}">Katana</a> (45 Keys): deflects bullets back at shooters.</li>
<li><a href="{by['Scythe']['path']}">Scythe</a> (40 Keys): a dash for dodging and chasing.</li>
<li><a href="{by['Shorty']['path']}">Shorty</a> (20 Keys) or <a href="{by['Uzi']['path']}">Uzi</a> (20 Keys): strong close-range backup.</li>
<li><a href="{by['Medkit']['path']}">Medkit</a> (300 Keys): a long-term goal that adds healing.</li></ul>
<p>Test each one in the Shooting Range first; it costs nothing to try. Our <a href="{TIER}">tier list</a> ranks every slot.</p>
<h2 id="habits">Habits That Win Duels</h2>
<ul><li>Switch to your secondary instead of reloading in the open; it is faster.</li>
<li>Strafe while you shoot so you are harder to hit.</li>
<li>Take the high ground early, and use cover between every fight.</li>
<li>Learn what counters what: the Spray and Exogun go through a Riot Shield, and Crossbow bolts ignore a Katana deflect.</li>
<li>Play several maps so you learn where fights happen on each one.</li></ul>
<h2 id="keys">Earning Keys</h2>
<p>Keys come from daily tasks, weapon and map contracts, codes and the Prize Wheel. Doing your daily tasks every day is the steadiest income. Our <a href="{KEYS}">Keys guide</a> covers the details, including what each box and case costs.</p>
<h2 id="next">Where to Go Next</h2>
<p>Once you are comfortable, try the rotating modes on our <a href="{MODES}">game modes page</a>, learn the maps on our <a href="{MAPS}">maps page</a>, and when you meet the requirements, jump into <a href="{RANK}">Ranked</a>.</p>
{faq_block("RIVALS Beginner FAQ", guide_faq())}
{credit()}
{related([WPN, TIER, CTRL, KEYS, CODES])}
{src_list(["bxb", "rbx", "fdtasks", "fdmodes", "bxw", "fdrank"])}"""
    return wrap(GUIDE, hero("RIVALS <b>Beginner Guide</b>", lede, links, "arena"), inner)


# ---------------- FAQ ----------------
def faq_all():
    ws = W()
    return [("What is RIVALS on Roblox?", "A first-person shooter by Nosniy Games where you fight 1v1 to 5v5 duels. The first team to win five rounds wins the match."),
            ("Who made RIVALS?", "Nosniy Games, a Roblox group led by Nosniy and SenseiWarrior. The game launched in June 2024."),
            ("Is RIVALS free?", "Yes. It is free to play, every weapon you can own can be unlocked with Keys you earn, and the starter loadout is free."),
            ("How many weapons are in RIVALS?", f"We list {len(ws)} weapons across Primary, Secondary, Melee and Utility, including {sum(1 for w in ws if w.get('mode_only'))} mode-exclusive ones."),
            ("What is the best weapon in RIVALS?", "Our pick for a safe all-rounder is the free Assault Rifle; for melee the Katana and Scythe, and for utility the Medkit. See the tier list."),
            ("How do you get Keys?", "Daily tasks, weapon and map contracts, codes, the Prize Wheel and Robux bundles."),
            ("Are there codes for RIVALS?", "Yes. Codes give small amounts of Keys or wraps; our RIVALS codes page keeps a checked list."),
            ("How do you unlock Ranked?", "10 duels, level 100, 50 tasks and a verified, age-checked account at least 30 days old, or spend 200 Robux to skip the requirements."),
            ("What are the RIVALS ranks?", "Bronze, Silver, Gold, Platinum, Diamond, Onyx, Nemesis and Archnemesis, which is the top 200."),
            ("How do you get the Jump Pad?", "Collect nine Jump Shards hidden on maps such as Bridge, Construction, Crossroads, Docks and Station."),
            ("Do skins give an advantage?", "No. Skins, wraps, charms and finishers are cosmetic only."),
            ("What platforms can you play RIVALS on?", "PC, phones, tablets, Xbox and PlayStation."),
            ("How do you slide?", "Sprint, then press crouch (C by default)."),
            ("What is RIVALS RNG?", "A rotating mode where everyone uses the RNG Dice to roll random weapons, including some you cannot get anywhere else.")]


def faqp_body():
    lede = "Quick answers to the most asked RIVALS questions: weapons, Keys, codes, Ranked, the Jump Pad, cosmetics, platforms and controls, each linking to the full guide."
    links = [(WPN, "Weapons"), (RANK, "Ranked"), (CODES, "Codes"), (GAME_URL, "Play on Roblox", True)]
    groups = [("Basics", faq_all()[:3]), ("Weapons and Keys", faq_all()[3:7]), ("Ranked", faq_all()[7:9]), ("Everything else", faq_all()[9:])]
    secs = "".join(f'<h2 id="g{i}">{esc(g)}</h2>' + faq_html(q) for i, (g, q) in enumerate(groups))
    inner = f"""<p class="lead">Short answers first, with a link to the page that covers each topic in depth. Every factual answer comes from at least two sources; the "best weapon" answers are our opinion and say so.</p>
<section class="faq" id="faq">{secs}</section>
<h2 id="more">Still Stuck?</h2>
<p>Most questions are covered in more detail elsewhere in this wiki: the <a href="{WPN}">weapons list</a> for prices and stats, the <a href="{GUIDE}">beginner guide</a> for your first hours, the <a href="{RANK}">Ranked guide</a> for competitive play and the <a href="{KEYS}">Keys guide</a> for currency and boxes. If something looks out of date, the game itself is the final word; tell us through the contact page and we will fix it.</p>
{related([WPN, TIER, GUIDE, RANK, KEYS, CODES])}
{src_list(["rbx", "fd", "bxw", "bxr", "fdrank", "fdkeys", "bxb"])}"""
    return wrap(FAQP, hero("RIVALS <b>FAQ</b>", lede, links, "crossroads"), inner)


# ---------------- hub ----------------
CARDS = [(WPN, "weapons", "crossroads"), (TIER, "tier", "onyx"), (MAPS, "maps", "docks"), (MODES, "modes", "station"), (RANK, "ranked", "chess"),
         (COS, "cos", "splash"), (KEYS, "keys", "bridge"), (CTRL, "ctrl", "construction"), (GUIDE, "guide", "arena"), (CODES, "codes", "playground"), (FAQP, "faq", "museum")]


def hub_faq():
    return [
        ("What is RIVALS on Roblox?", "RIVALS is a round-based Roblox FPS from Nosniy Games featuring 1v1 through 5v5 arena duels where the first side to five round wins takes the match."),
        ("Who made RIVALS?", "The game is developed by Nosniy Games (led by Nosniy and SenseiWarrior) and debuted on Roblox in June 2024."),
        ("Is RIVALS free?", "Yes—RIVALS is free to play, starts every player with a usable loadout, and lets you unlock all standard weapons with Keys earned through gameplay."),
        ("What is the best weapon in RIVALS?", "For a dependable all-round setup, we favor the free Assault Rifle paired with the Katana or Scythe for melee and the Medkit for utility—full rankings sit on our tier list."),
        ("Are there codes for RIVALS?", "Yes—official RIVALS promo codes occasionally award bonus Keys or weapon wraps; check our RIVALS codes page for verified active drops."),
    ]


def hub_body():
    ws = W(); ms = D()["maps"]["maps"]
    sub = {"weapons": f"{len(ws)} weapons, sortable", "tier": "Our picks, S to C", "maps": f"{len(ms)} maps with pictures", "modes": "Duels, Ranked, rotating", "ranked": "Ranks, ELO, bans",
           "cos": "Skins, wraps, charms", "keys": "Keys, bundles, cases", "ctrl": "PC, mobile, settings", "guide": "Your first hour", "codes": "Free Keys", "faq": "Quick answers"}
    def card(p, k, bg):
        im = f'<img src="{_ver(HERO[bg])}" alt="" width="640" height="360" loading="lazy" decoding="async">'
        return f'<article class="hc"><div class="hc-m" aria-hidden="true">{im}</div><div class="hc-b"><div class="hc-k"><span>{esc(sub[k])}</span></div><h3><a href="{p}">{esc(NAMES[p])}</a></h3></div></article>'
    cards = "".join(card(*x) for x in CARDS)
    stats = HK.stats([(str(len(ws)), "weapons"), (str(sum(1 for w in ws if w.get("img"))), "with pictures"), (str(len(ms)), "maps"), ("8", "ranks"), ("4", "loadout slots")])
    by = WBY()
    feat = [by[x] for x in ("Assault Rifle", "Katana", "Scythe", "Exogun", "Sniper", "Medkit", "Distortion", "Holodome")]
    strip = "".join(f'<li><a class="rv-tchip" href="{w["path"]}">{wthumb(w, 40)}<span>{esc(w["n"])}</span></a></li>' for w in feat)
    lede = (f"The complete RIVALS wiki in our own words: all {len(ws)} weapons with stats and pictures, a tier list, every map and mode, Ranked, Keys, cosmetics and controls, "
            "with each fact checked against two sources.")
    links = [(CODES, "Codes"), (GUIDE, "Beginner guide"), (WPN, "Weapons"), (TIER, "Tier list"), (GAME_URL, "Play on Roblox", True)]
    inner = f"""<section class="sx" aria-labelledby="about-h"><div class="sx-h"><h2 id="about-h">What Is RIVALS?</h2></div>
<p>RIVALS is a fast first-person shooter on Roblox made by Nosniy Games. Players fight duels from 1v1 to 5v5, and the first team to win five rounds wins the match. A loadout always has four slots, Primary, Secondary, Melee and Utility, and you unlock new weapons with Keys earned by playing. On top of normal duels there is a Ranked ladder, big-lobby modes such as Free For All and Team Deathmatch, and a rotating slot of party modes like RIVALS RNG and Spleef.</p>
{stats}</section>
<section class="sx" aria-labelledby="pages-h"><div class="sx-h"><h2 id="pages-h">Explore the RIVALS Wiki</h2></div><div class="hgrid">{cards}</div></section>
<section class="sx" aria-labelledby="pop-h"><div class="sx-h"><h2 id="pop-h">Popular Weapons</h2></div><ul class="rv-tw rv-strip">{strip}</ul>
<p>The weapons page has a sortable table plus our own notes on every weapon: how to play it, quick tips and loadout partners. Start with the <a href="{WPN}">full weapons table</a> or jump to our <a href="{TIER}">tier list</a>.</p></section>
<section class="sx" aria-labelledby="start-h"><div class="sx-h"><h2 id="start-h">New Player? Start Here</h2></div>
<ol><li>Read the <a href="{GUIDE}">beginner guide</a> and the <a href="{CTRL}">controls page</a>.</li><li>Redeem the current <a href="{CODES}">RIVALS codes</a> for free Keys.</li>
<li>Pick your first weapon with the <a href="{TIER}">tier list</a>, then test it in the Shooting Range.</li><li>When you meet the requirements, climb the <a href="{RANK}">Ranked ladder</a>.</li></ol></section>
<section class="sx" aria-labelledby="how-h"><div class="sx-h"><h2 id="how-h">How This Wiki Is Made</h2></div>
<p>Every price, stat and rule on these pages was checked against at least two sources, mainly the RIVALS Fandom and Miraheze wikis, Bloxodes and the Roblox Fandom wiki, on {CH}. Where they disagree we either go with the majority and say so, or show a dash. All the writing is our own, the tier list is clearly our opinion, and weapon, map and rank pictures come from the RIVALS Fandom wiki under its CC BY-SA licence. Fridge's own gameplay screenshots will be added over time.</p></section>
{faq_block("RIVALS Wiki FAQ", hub_faq())}
{credit()}
{src_list(["game", "fd", "mh", "bxw", "rbx"])}"""
    return f'{hero("Roblox <b>RIVALS Wiki</b>", lede, links, "arena")}\n<div class="wrap hub-page sfa-page">\n{subnav(HUB)}\n<article>\n{inner}\n</article>\n</div>'


def specs():
    ws = W(); ms = D()["maps"]["maps"]
    return [
        (WPN, "RIVALS Weapons List (2026): Costs & Unlocks", f"All {len(ws)} RIVALS weapons in one sortable table: slot, type, Key cost, unlock route and damage, with a page and picture for each one. Find your weapon.", "Weapons", weapons_body, [(w["n"], w["path"]) for w in ws], weapons_faq(), "crossroads", True),
        (TIER, "RIVALS Tier List (2026): Best Weapons by Slot", "Our RIVALS weapon tier list for every slot, S to C, with a reason for each pick and four loadouts to try. Clearly labelled as our opinion. See the picks.", "Tier list", tier_body, [x for s in SLOTS for _, l in TIERS[s] for x in l], tier_faq(), "onyx", False),
        (MAPS, "RIVALS Maps (2026): Every Map, Difficulty & Ranked", f"All {len(ms)} regular and Big RIVALS maps with pictures, difficulty, who built them and which are in Ranked, plus map tips and Jump Shard spots. Learn the maps.", "Maps", maps_body, [m["n"] for m in ms], maps_faq(), "docks", True),
        (MODES, "RIVALS Game Modes: Duels, Ranked & Rotating", "Every RIVALS game mode explained: duels, Ranked, Free For All, Team Deathmatch, Gun Game, all rotating modes and event specials. Find your mode.", "Game modes", modes_body, [x[0] for x in MODES_STD + MODES_ROT + MODES_EV], modes_faq(), "station", False),
        (RANK, "RIVALS Ranked Guide: Ranks, ELO & Requirements", "How RIVALS Ranked works: unlock requirements, all 8 ranks with ELO, bans, ELO Shields, decay, penalties and season rewards, plus climbing tips. Start climbing.", "Ranked", rank_body, [r[0] for r in RANKS], rank_faq(), "onyx", False),
        (COS, "RIVALS Skins, Wraps, Charms & Finishers Guide", "How RIVALS skins, wraps, charms, finishers and emotes work, what they cost in Keys, Skin Tickets or Robux and how to get them free. Plan your cosmetics now.", "Skins & cosmetics", cos_body, ["Skins", "Wraps", "Charms", "Finishers", "Emotes"], cos_faq(), "splash", False),
        (KEYS, "RIVALS Keys Guide: Currency, Bundles & Cases", "How to earn Keys in RIVALS for free, every currency explained, Key bundle prices per Robux and what each case, box, pack and crate costs. Spend smarter now.", "Keys & currency", keys_body, [c[1] for c in CURR], keys_faq(), "bridge", False),
        (CTRL, "RIVALS Controls & Best Settings (PC & Mobile)", "Default RIVALS controls for PC with controller and mobile notes, how to slide and slide jump, plus the settings worth changing for better aim. Set up now.", "Controls", ctrl_body, [a for a, _ in CTRL_PC], ctrl_faq(), "construction", False),
        (GUIDE, "RIVALS Beginner Guide: How to Play & Win", "New to RIVALS? How matches work, your free loadout, what to buy first, how to earn Keys and the habits that win more duels, step by step. Start winning now.", "Beginner guide", guide_body, ["How a match works", "Free loadout", "First hour", "What to buy", "Habits", "Keys"], guide_faq(), "arena", False),
        (FAQP, "RIVALS FAQ: Weapons, Keys, Ranked & More", "Quick answers to the most asked RIVALS questions: weapons, Keys, codes, Ranked, the Jump Pad, cosmetics, platforms and controls, each with a link. Get answers.", "FAQ", faqp_body, [q for q, _ in faq_all()], faq_all(), "crossroads", False),
    ]


CSS = r"""
.rv-art img{background:rgba(255,255,255,.03)}
.rv-noimg{width:200px;height:200px;margin:0 auto;border:2px dashed var(--line);border-radius:14px}
.rvth img{object-fit:contain}
.rv-mapth{width:96px!important;height:54px!important;border-radius:6px;overflow:hidden}
.rv-mapth img{width:96px;height:54px;object-fit:cover}
.rv-mapgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px;margin:14px 0 18px}
.rv-mapcard{margin:0;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden}
.rv-mapcard img{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover}
.rv-mapcard figcaption{padding:7px 10px;font-size:.78rem;color:var(--mut)}
.rv-mapcard figcaption strong{color:var(--txt,inherit)}
.rv-tiers{display:flex;flex-direction:column;gap:8px;margin:10px 0 12px}
.rv-tier{display:flex;align-items:stretch;gap:10px;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden}
.rv-tl{flex:0 0 52px;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:1.4rem;background:var(--tc);color:#111}
.rv-tw{list-style:none;margin:0;padding:8px;display:flex;flex-wrap:wrap;gap:8px}
.rv-tchip{display:inline-flex;align-items:center;gap:6px;padding:4px 10px 4px 4px;border:1px solid var(--line);border-radius:999px;background:rgba(255,255,255,.03);text-decoration:none;font-weight:600;font-size:.85rem}
.rv-tchip:hover{border-color:var(--acc)}
.rv-tchip .sfa-th{width:32px;height:32px}
.rv-tchip .sfa-th img{width:32px;height:32px}
.rv-strip{padding:0;margin:8px 0}
.rv-row{display:flex;gap:14px;align-items:flex-start}
.rv-ico{flex:0 0 auto;width:80px;height:80px;object-fit:contain}
kbd{display:inline-block;padding:1px 7px;border:1px solid var(--line);border-bottom-width:2px;border-radius:6px;font:inherit;font-size:.85em;background:rgba(255,255,255,.04)}
@media(max-width:600px){.rv-row{flex-direction:column}.rv-tl{flex-basis:40px;font-size:1.15rem}}
"""


def _art(BASE, path, t, d, img, PERSON, ORG):
    return {"@context": "https://schema.org", "@type": "Article", "headline": t, "description": d, "image": [BASE + img], "datePublished": CHECKED, "dateModified": CHECKED,
            "author": PERSON, "publisher": ORG, "mainEntityOfPage": {"@type": "WebPage", "@id": BASE + path}, "about": game_ld()}


def _list(name, items, BASE=None):
    return {"@context": "https://schema.org", "@type": "ItemList", "name": name, "numberOfItems": len(items),
            "itemListElement": [dict({"@type": "ListItem", "position": i + 1, "name": x[0] if isinstance(x, tuple) else x}, **({"url": BASE + x[1]} if isinstance(x, tuple) and BASE else {})) for i, x in enumerate(items)]}


def game_ld():
    return {"@type": "VideoGame", "name": GAME, "gamePlatform": "Roblox", "url": GAME_URL, "author": {"@type": "Organization", "name": DEV}}


def write_pages(page, write, BASE, ORG, PERSON):
    write(A + "wikifilter.js", __import__("fischwiki2lib").JS)
    js_tag = f'<script src="{_ver(A + "wikifilter.js")}" defer></script>'
    crumbs = [("Home", "index.html"), ("Games", "games.html"), ("RIVALS Wiki", HUB)]
    paths, report = [], {}
    t = "RIVALS Wiki: Weapons, Tier List, Maps & Guides"
    desc = "The full RIVALS wiki in our own words: every weapon with stats and pictures, a tier list, maps, modes, Ranked, Keys and controls, all fact-checked. Start here."
    _check(t, desc, HUB)
    body = hub_body(); wc = _words(body)
    og = HERO["arena"]
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": t, "description": desc, "url": BASE + HUB, "datePublished": CHECKED, "dateModified": CHECKED,
           "author": PERSON, "publisher": ORG, "about": game_ld(), "primaryImageOfPage": BASE + og},
          dict({"@context": "https://schema.org"}, **game_ld(), image=BASE + og, genre="First-person shooter", description="A Roblox first-person shooter by Nosniy Games: 1v1 to 5v5 duels where the first team to five round wins takes the match."),
          _list("RIVALS wiki pages", [(NAMES[p], p) for p, _, _ in CARDS], BASE), faq_ld(hub_faq())]
    h = page(HUB, t, desc, crumbs[:2] + [("RIVALS Wiki", HUB)], body, active=HUB, og_type="website", image=BASE + _ver(og), image_alt="The Arena map in RIVALS on Roblox", ld=ld)
    write(HUB, h.replace("<body>", '<body class="home hubp sfa">', 1))
    paths.append(HUB); report[HUB] = wc
    print("rivals", HUB, "T", len(t), "D", len(desc), "words", wc)
    for path, t, desc, crumb, fn, items, faq, hb, filt in specs():
        _check(t, desc, path)
        body = fn(); wc = _words(body)
        img = HERO[hb]
        ld = [_art(BASE, path, t, desc, img, PERSON, ORG), _list(t.split(":")[0].split(" (")[0], items, BASE), faq_ld(faq)]
        h = page(path, t, desc, crumbs + [(crumb, path)], body, active=HUB, og_type="article", image=BASE + _ver(img),
                 image_alt="A RIVALS map from the RIVALS Fandom wiki", ld=ld, robots=None if wc >= 250 else "noindex,follow")
        h = h.replace("<body>", '<body class="home hubp sfa">', 1)
        if filt:
            h = h.replace("</body>", js_tag + "</body>", 1)
        write(path, h)
        if wc >= 250:
            paths.append(path)
        report[path] = wc
        print("rivals", path, "T", len(t), "D", len(desc), "words", wc)
    for w in ([] if MERGED else W()):
        path = w["path"]; t = weapon_title(w); desc = weapon_desc(w)
        _check(t, desc, path)
        body, faq = weapon_body(w); wc = _words(body)
        img = A + "weapons/" + w["img"] + ".webp" if w.get("img") else HERO["arena"]
        art = _art(BASE, path, t, desc, img, PERSON, ORG)
        art["about"] = [game_ld(), {"@type": "Thing", "name": f"{w['n']} ({w['cat']} weapon in RIVALS)"}]
        art["articleSection"] = "RIVALS Wiki"
        ld = [art, faq_ld(faq)]
        h = page(path, t, desc, crumbs + [("Weapons", WPN), (w["n"], path)], body, active=HUB, og_type="article", image=BASE + _ver(img),
                 image_alt=f"{w['n']} weapon icon from RIVALS", ld=ld, robots=None if wc >= 250 else "noindex,follow")
        write(path, h)
        if wc >= 250:
            paths.append(path)
        report[path] = wc
    lo = sorted((v, k) for k, v in report.items())[:5]
    print("rivals weapon pages", len(W()), "lowest word counts", lo)
    return paths, CHECKED, report
