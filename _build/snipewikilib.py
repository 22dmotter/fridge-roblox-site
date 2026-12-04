"""Snipe For Animals game hub and wiki pages (December 2026).

Data: snipe_data.json (Animal Index readings) plus the gun, dummy and store tables below.
Every fact shown needs two independent sources. Where two sources disagree and a third breaks the tie,
the majority value is shown with a note naming the outlier; otherwise a dash. Single-source items are
left out and listed in the research notes (/workspace/fridge-snipe-research/REPORT.md).
Images: official Roblox game thumbnails, developer-product, game-pass and badge icons for Snipe For Animals
(Marde Studios), downloaded from the Roblox thumbnails API. Fridge has no Snipe For Animals video yet,
so there are no frames from his channel here.
"""
import json, os, html, hashlib
import hubkit as HK

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKED = "2026-12-03"
CHECKED_HUMAN = "December 3, 2026"
HUB = "roblox-snipe-for-animals.html"
ANIMALS = "snipe-for-animals-animals.html"
GUNS = "snipe-for-animals-guns.html"
ITEMS = "snipe-for-animals-items.html"
GUIDE = "snipe-for-animals-guide.html"
CODES = "snipe-for-animals-codes.html"
GAME_URL = "https://www.roblox.com/games/134649509355224/Snipe-For-Animals"
VIDEO = ("M_zjTXArO9c", "Noob to Master in Snipe for Animals Noob to Pro!", "JONA G.", "2026-12-01T21:00:24+00:00")

SRC = {
    "roblox": ("Snipe For Animals on Roblox (official game page, Marde Studios; game, store, badge and event data read from the Roblox APIs on December 3, 2026)", GAME_URL),
    "cave": ("CaveCasualties: Snipe for Animals wiki (checked December 3, 2026)", "https://cavecasualties.org/snipe-for-animals/"),
    "caveguns": ("CaveCasualties: Snipe for Animals guns, dummies and Range", "https://cavecasualties.org/snipe-for-animals/guns/"),
    "gsw": ("GameStratWiki: All guns in Snipe For Animals (December 2, 2026)", "https://gamestratwiki.com/snipe-animals-guns/"),
    "ath_guns": ("AllThingsHow: Snipe for Animals guns and dummies guide (November 30, 2026)", "https://allthings.how/snipe-for-animals-guns-and-dummies-guide-every-price-and-range-gain/"),
    "ath_luck": ("AllThingsHow: Snipe for Animals luck and mutations (December 3, 2026)", "https://allthings.how/snipe-for-animals-luck-and-mutations-how-dice-rolls-work/"),
    "ath_range": ("AllThingsHow: How luck rolls and Range training work (December 2, 2026)", "https://allthings.how/snipe-for-animals-guide-how-luck-rolls-and-range-training-work/"),
    "sfa": ("snipeforanimals.org: guns, animals and areas", "https://snipeforanimals.org/guns/"),
    "db": ("Snipe For Animals DB: training dummies", "https://snipeforanimalsdb.wiki/dummies"),
    "dbguns": ("Snipe For Animals DB: guns", "https://snipeforanimalsdb.wiki/guns"),
    "vid_aa": ("AA Man: Catch Eternal animals and full Index in Snipe For Animals (YouTube gameplay, Animal Index screens)", "https://www.youtube.com/watch?v=7797hH0aDrw"),
    "vid_ma": ("Malka Roblox: Snipe For Animals, finishing the Index (YouTube gameplay, Animal Index screens)", "https://www.youtube.com/watch?v=8U0Ga-E4OSE"),
    "vid_jg": ("JONA G.: Noob to Master in Snipe for Animals (YouTube gameplay)", "https://www.youtube.com/watch?v=M_zjTXArO9c"),
}

# name, rarity, price text, sort value, dice text, note
GUN_ROWS = [
    ("Sidekick", "Common", "Free (starter)", 0, "1", ""),
    ("Bandit Six", "Common", "—", None, "—", "Only one source prints a price."),
    ("Thumper", "Common", "$2K", 2e3, "2", ""),
    ("Prairie Lever", "Common", "$25K", 25e3, "2", ""),
    ("Talon", "Uncommon", "$300K", 3e5, "3", ""),
    ("Bushwhacker", "Uncommon", "$1.5M", 1.5e6, "3", "First gun with a scope (Snipe For Animals DB)."),
    ("Ridgeback", "Uncommon", "$20M", 2e7, "4", ""),
    ("Longhorn", "Uncommon", "$300M", 3e8, "—", "snipeforanimals.org tags it Common; three other sources say Uncommon."),
    ("Riptide", "Rare", "$3B", 3e9, "—", ""),
    ("Glacier", "Rare", "$40B", 4e10, "—", "snipeforanimals.org also saw $10B earlier in one run; three sources give $40B."),
    ("Stormcaller", "Rare", "$500B", 5e11, "6", "snipeforanimals.org also saw $50B earlier in one run."),
    ("Venomfang", "Epic", "$6T", 6e12, "—", ""),
    ("Hexblade", "Epic", "$75T", 7.5e13, "—", "snipeforanimals.org read $7.5T; three sources give $75T."),
    ("Overdrive", "Epic", "$750T", 7.5e14, "—", ""),
    ("Magma Core", "Legendary", "$6Qa", 6e15, "—", "snipeforanimals.org read $60Qa; three sources give $6Qa."),
    ("Sunspear", "Legendary", "—", None, "—", "Sources disagree on the price ($40Qa vs $400Qa)."),
    ("Phoenix", "Legendary", "$300Qa", 3e17, "—", ""),
    ("Dragonbone", "Mythic", "—", None, "—", "GameStratWiki spells it Dragonborne. Price sources disagree ($1.5Qi vs $1.5Qa)."),
    ("Void Reaper", "Mythic", "—", None, "—", "Only one source prints a price."),
    ("Celestial Eclipse", "Mythic", "—", None, "—", "Only one source prints a price."),
    ("Abductor", "Cosmic", "$300Qi", 3e20, "—", "GameStratWiki, and Sportskeeda as cited by CaveCasualties."),
]
GUN_RARITY_ORDER = ["Common", "Uncommon", "Rare", "Epic", "Legendary", "Mythic", "Cosmic"]

# dummy, price, sort, range per shot
DUMMIES = [
    ("Wood Dummy", "Free (starter)", 0, "+1"),
    ("Straw Dummy", "$1.5K", 1.5e3, "—"),
    ("Stone Dummy", "$5K", 5e3, "—"),
    ("Cactus Dummy", "$15K", 1.5e4, "+10"),
    ("Knight Dummy", "$60K", 6e4, "+15"),
    ("Pirate Dummy", "$250K", 2.5e5, "+25"),
    ("Gold Dummy", "$1M", 1e6, "+50"),
    ("Candy Dummy", "$4M", 4e6, "+100"),
    ("Ice Dummy", "$15M", 1.5e7, "+150"),
    ("Coral Dummy", "$60M", 6e7, "+250"),
    ("Electric Dummy", "$250M", 2.5e8, "—"),
]

# official Roblox store (APIs, December 3, 2026): name, robux, icon, what it is (our words)
STORE = [
    ("x2 Range (game pass)", "149", "pass-x2-range", "Permanent pass that doubles the Range you gain from training."),
    ("x2 Cash (game pass)", "99", "pass-x2-cash", "Permanent pass that doubles the cash your animals make."),
    ("Gold Dice", "27", "gold-dice", "Extra dice that add to your luck roll."),
    ("Rainbow Dice", "69", "rainbow-dice", "A stronger dice add-on for the luck roll."),
    ("Void Dice", "299", "void-dice", "A higher dice tier for the luck roll."),
    ("Glitch Dice", "499", "glitch-dice", "The priciest dice add-on in the store."),
    ("Scaled Egg, single or bundle", "79 / 199 / 649", "scaled-egg", "Hatches animals for the Scaled tab in the Index's Limited section; bundles of 3 and 10 cost less each."),
    ("Rainbow Egg, single or 3-pack", "99 / 249", "rainbow-egg", "Egg sold for Robux in the store."),
    ("Super Lucky Snipe, single or bundle", "14 / 39 / 123", "super-lucky-snipe", "Boosts the luck on a shot; sold singly, as 3 or as 10."),
    ("Range Packs (three sizes)", "39 / 99 / 179", "range-pack-1", "Instant Range, in small, medium and large sizes."),
    ("Money Packs (four sizes)", "24 / 59 / 79 / 199", "money-pack-1", "Instant cash, in four sizes from smallest to largest."),
    ("x2 Offline Earnings", "39", "x2-offline-earnings", "Doubles what your pen makes while you are away."),
    ("Bounty Reroll or New Bounties", "9 / 29", "bounty-reroll", "Swap one daily quest, or get a fresh set of three."),
    ("2x Frost Chance", "49", "2x-frost-chance", "Doubles one Frost Machine attempt. Added December 3, 2026."),
]
BADGES = [
    ("Rookie Hunter", "rookie-hunter", "Catch your first animal"),
    ("Chasing Rainbows", "chasing-rainbows", "Catch a Rainbow animal"),
    ("Collector", "collector", "Finish one stage of the Animal Index"),
    ("Lucky Shot", "lucky-shot", "Land a catch rarer than 1 in 25,000"),
    ("Big Game Hunter", "big-game-hunter", "Catch a Colossal animal"),
    ("Mystery Solved", "mystery-solved", "Catch a Mystery animal"),
    ("One in a Million", "one-in-a-million", "Land a catch rarer than 1 in 1,000,000"),
    ("Master Hunter", "master-hunter", "Finish every stage of the Animal Index"),
]
EVENTS = [
    ("November 14, 2026", "Game created on Roblox by Marde Studios", "Roblox games API"),
    ("November 19, 2026", "Robux store opens: x2 Range and x2 Cash passes, dice, eggs, Lucky Snipes, Range and Money Packs", "Roblox store API"),
    ("November 26, 2026", "Bounty Reroll and New Bounties go on sale for the Bounty Hunter's daily quests", "Roblox store API"),
    ("November 28, 2026", "UPDATE 1 + Admin Abuse event, 8:00 to 10:00 AM ET", "Roblox events API"),
    ("December 1, 2026", "Eight badges added, including Colossal, Mystery and one-in-a-million catches", "Roblox badges API"),
    ("December 3, 2026", "2x Frost Chance added for the new Frost Machine", "Roblox store API"),
    ("December 5, 2026", "Winter is Coming! (Winter Update) event, 8:00 to 10:00 AM ET, listed as \"New content!\"", "Roblox events API"),
]


def esc(s):
    return html.escape(str(s), quote=True)


def _ver(rel):
    fp = os.path.join(HERE, "..", rel)
    try:
        return rel + "?v=" + hashlib.md5(open(fp, "rb").read()).hexdigest()[:8]
    except OSError:
        return rel


def load():
    with open(os.path.join(HERE, "snipe_data.json"), encoding="utf-8") as f:
        return json.load(f)


def rc(data, r):
    return data["rarity_colors"].get(r or "", "#5b6b7a")


def swatch(data, r):
    if not r:
        return "—"
    return f'<span class="sfa-rar" style="--rar:{rc(data, r)}"><i aria-hidden="true"></i>{esc(r)}</span>'


# Real per-entry art we could source: official Marde Studios art only. Everything else gets a rarity-coloured placeholder.
REAL_THUMBS = {("animal", "Cloud Dragon"): ("assets/snipe/animal-cloud-dragon.webp", "Cloud Dragon, cropped from the official Snipe For Animals store artwork (© Marde Studios, from Roblox)")}
GLYPHS = {
    "animal": '<svg viewBox="0 0 24 24" aria-hidden="true"><ellipse cx="12" cy="16" rx="5" ry="4.2"/><ellipse cx="5.2" cy="11" rx="2" ry="2.7"/><ellipse cx="9.3" cy="6.6" rx="2" ry="2.8"/><ellipse cx="14.7" cy="6.6" rx="2" ry="2.8"/><ellipse cx="18.8" cy="11" rx="2" ry="2.7"/></svg>',
    "gun": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M1.5 10.2h13.2l1.1-1.7h2.2v1.7h4.5v2.2h-4.6l-.9 1.2H13l-1.4 4.4H8.9l.7-4.4H1.5z"/></svg>',
    "dummy": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="9" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="9" r="3.4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="9" r="1.1"/><path d="M11 15.5h2V22h-2z"/></svg>',
}


def thumb(kind, name, color):
    real = REAL_THUMBS.get((kind, name))
    if real:
        return f'<span class="sfa-th sfa-th-real" style="--rar:{color}">{_img(real[0], real[1], 160, 160)}</span>'
    return f'<span class="sfa-th sfa-th-ph" style="--rar:{color}" role="img" aria-label="{esc(name)} placeholder tile">{GLYPHS[kind]}</span>'


def counts(data):
    named = [a for ar in data["areas"] for a in ar["animals"]]
    return dict(areas=len(data["areas"]), named=len(named), translated=sum(1 for a in named if a["translated"]),
                rarities=len(data["rarity_order"]), guns=len(GUN_ROWS), dummies=len(DUMMIES), store=len(STORE), badges=len(BADGES))


def _check(t, d, p):
    if len(t) > 60 or not (140 <= len(d) <= 160):
        raise SystemExit(f"snipe SEO {p}: T{len(t)} D{len(d)}")


def _src_list(keys):
    return "<ul class=\"small\">" + "".join(f'<li><a href="{SRC[k][1]}" rel="noopener" target="_blank">{esc(SRC[k][0])}</a></li>' for k in keys) + "</ul>"


def _faq_html(faq):
    return "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)


def _faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def _game_ld(BASE):
    return {"@type": "VideoGame", "name": "Snipe For Animals", "gamePlatform": "Roblox", "url": GAME_URL,
            "author": {"@type": "Organization", "name": "Marde Studios"}}


def _article(BASE, path, headline, desc, image, PERSON, ORG):
    return {"@context": "https://schema.org", "@type": "Article", "headline": headline, "description": desc,
            "image": [BASE + image], "datePublished": CHECKED, "dateModified": CHECKED, "author": PERSON, "publisher": ORG,
            "mainEntityOfPage": {"@type": "WebPage", "@id": BASE + path}, "about": _game_ld(BASE)}


def _img(rel, alt, w, h, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{esc(_ver(rel))}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async">'


def _hero(kicker, h1, lede, bg, links=None):
    return HK.hero(kicker, h1, lede, bg, links or [], CHECKED, CHECKED_HUMAN)


def _subnav(active):
    items = [(HUB, "Overview"), (ANIMALS, "Animals"), (GUNS, "Guns"), (ITEMS, "Dummies & items"), (GUIDE, "Beginner guide"), (CODES, "Codes")]
    return HK.subnav(items, active, "Snipe For Animals pages")


def _rarity_table(data):
    where = {}
    for ar in data["areas"]:
        for a in ar["animals"]:
            if a["rarity"]:
                where.setdefault(a["rarity"], []).append(ar["area"])
    rows = []
    for i, r in enumerate(data["rarity_order"]):
        first = where.get(r, [])
        seen = ", ".join(dict.fromkeys(first)) if first else ("Planet Alien slot (name unconfirmed)" if r == "Eternal" else ("Mystery tab" if r == "Mystery" else "—"))
        n = sum(1 for ar in data["areas"] for a in ar["animals"] if a["rarity"] == r)
        rows.append(f'<tr><td data-sort="{i}">{i + 1 if r != "Mystery" else "Special"}</td><th scope="row">{swatch(data, r)}</th><td><code>{rc(data, r)}</code></td><td data-sort="{n}">{n}</td><td>{esc(seen)}</td></tr>')
    th = "".join(f'<th scope="col"><button type="button">{h}</button></th>' for h in ["Tier", "Rarity", "Index colour", "Named animals", "Areas where it shows up"])
    return (f'<div class="table-wrap"><table class="wiki-sort sfa-table"><caption>Snipe For Animals rarities, lowest to highest, with the slot colour from the Animal Index (checked {CHECKED_HUMAN})</caption>'
            f'<thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>')


# ---------------- hub ----------------
def hub_faq(data):
    c = counts(data)
    return [
        ("What is Snipe For Animals on Roblox?", "A Roblox tycoon from Marde Studios, created on November 14, 2026. You shoot animals down a long lane, keep what you catch in a pen that earns cash every second, and spend it on better guns and training dummies so you can reach farther areas."),
        ("How many rarities are in Snipe For Animals?", f"Two gameplay recordings show {c['rarities'] - 1} rarities on the Animal Index, from Common to Eternal, plus a separate Mystery tag for the Mystery tab. Eternal only appears on one Planet Alien slot so far."),
        ("How many animals are in Snipe For Animals?", f"The Animal Index counter reads 162: eight animals in each of 18 areas plus 18 Mystery animals. We list {c['named']} of them by name because a second source confirms each one."),
        ("What is the rarest rarity in Snipe For Animals?", "Eternal is the highest tier seen on the Index, above Cosmic and Ethereal. One Planet Alien slot carries it in both recordings we checked."),
        ("When is the Snipe For Animals winter update?", "Marde Studios lists the Winter is Coming! event on Roblox for Saturday, December 5, 2026, from 8:00 to 10:00 AM Eastern. The listing only says \"New content!\", so we will add details once they are live."),
        ("Is Snipe For Animals free?", "Yes. It is free on Roblox. Two optional game passes cost Robux (x2 Range for 149 and x2 Cash for 99), and the store sells dice, eggs and one-off packs."),
    ]


def hub_body(data):
    c = counts(data)
    cats = [
        (ANIMALS, "Animals", f"{c['named']} named · {c['areas']} areas", "official-thumb-cloud-dragon", "Snipe For Animals official thumbnail showing biome blocks and the Cloud Dragon"),
        (GUNS, "Guns", f"{c['guns']} guns · prices and dice", "official-thumb-rifle", "Snipe For Animals official thumbnail of a sniper rifle"),
        (ITEMS, "Dummies & items", f"{c['dummies']} dummies · store · badges", "official-thumb-scope-phoenix", "Snipe For Animals official thumbnail looking through a scope at a phoenix"),
        (GUIDE, "Beginner guide", "Range, dummies, upgrade order", "official-thumb-mystery-bird", "Snipe For Animals official thumbnail with a mystery bird silhouette"),
        (CODES, "Codes", "Working codes", "official-thumb-shadow-dragon", "Snipe For Animals official thumbnail with a crowned shadow dragon"),
    ]
    cards = "".join(
        f'<article class="hc"><div class="hc-m" aria-hidden="true">{_img("assets/snipe/" + im + ".webp", alt, 768, 432)}</div>'
        f'<div class="hc-b"><div class="hc-k"><span>{esc(sub)}</span></div><h3><a href="{h}">{esc(t)}</a></h3></div></article>'
        for h, t, sub, im, alt in cats)
    area_rows = []
    for ar in data["areas"]:
        rs = [a["rarity"] for a in ar["animals"] if a["rarity"]]
        top = max(rs, key=lambda r: data["rarity_order"].index(r)) if rs else None
        area_rows.append(f'<tr><th scope="row"><a href="{ANIMALS}#{_aid(ar["area"])}">{esc(ar["area"])}</a></th><td>{esc(ar["range"] or "—")}</td><td>{len(ar["animals"])} of 8</td><td>{swatch(data, top)}</td></tr>')
    area_rows.append(f'<tr><th scope="row"><a href="{ANIMALS}#mystery">Mystery</a></th><td>—</td><td>0 of 18</td><td>{swatch(data, "Mystery")}</td></tr>')
    ev = "".join(f"<tr><td>{esc(d)}</td><td>{esc(w)}</td><td>{esc(s)}</td></tr>" for d, w, s in EVENTS)
    vid, vtitle, vch, _ = VIDEO
    lede = (f"Every rarity, all {c['named']} confirmed animals, {c['guns']} guns, {c['dummies']} training dummies and the Robux store for Marde Studios' sniping tycoon, "
            "with each fact checked against two sources.")
    extra = [(ANIMALS, "Animals"), (GUNS, "Guns"), (ITEMS, "Dummies & items"), (GUIDE, "Beginner guide"), (CODES, "Codes"), (GAME_URL, "Play on Roblox", True)]
    return f"""{_hero("Roblox game hub · Marde Studios", "Snipe For Animals <b>Wiki &amp; Hub</b>", lede, "assets/snipe/official-thumb-cloud-dragon.webp", extra)}
<div class="wrap hub-page sfa-page">
{_subnav(HUB)}
{HK.stats([(c["rarities"] - 1, "rarities + Mystery"), (c["named"], "animals named"), (c["areas"] + 1, "Index tabs"), (c["guns"], "guns"), (c["dummies"], "dummies")])}
<section class="sx" aria-labelledby="about-sfa"><div class="sx-h"><h2 id="about-sfa">What Is Snipe For Animals?</h2></div>
<p>Snipe For Animals is a Roblox tycoon from Marde Studios that went up on November 14, 2026. By early December it was one of the biggest games on the platform, with around 80,000 people online at once and more than 18 million visits. Servers hold six players, and each player gets a plot with a pen, a training dummy and a ledge that looks down a long lane of themed areas.</p>
<p>The idea is simple. You aim down the lane, hit an animal, and your gun rolls dice that decide how lucky the catch is. The egg then hatches into an animal with a size and sometimes a mutation, and you put it in your pen, where it pays you cash every second. That cash buys better guns, which roll more dice, and better dummies, which raise your Range faster. Range is the only thing that opens the next area, and each area has rarer animals than the last. Everything on this hub exists to help you move through that loop with fewer wasted purchases.</p>
{_img("assets/snipe/official-thumb-cloud-dragon.webp", "Official Snipe For Animals artwork: a player sniping across coloured biome blocks toward a Cloud Dragon", 768, 432, "sfa-wide")}
<p class="small">Official game artwork © Marde Studios, from the Snipe For Animals Roblox page.</p>
</section>
<section class="sx" aria-labelledby="cats-h"><div class="sx-h"><h2 id="cats-h">Browse the Snipe For Animals Wiki</h2></div>
<div class="hgrid">{cards}</div></section>
<section class="sx" aria-labelledby="start-h"><div class="sx-h"><h2 id="start-h">Beginner's Path: Your First Hour</h2></div>
<ol class="steps">
<li><strong>Redeem the codes first.</strong> The <a href="{CODES}">codes page</a> lists the working boosts. Save the 2x Training boost for when you are standing at your dummy.</li>
<li><strong>Fill every pen slot.</strong> An empty slot earns nothing. After each run of shots, open My Animals and press Equip Best so your top earners are placed.</li>
<li><strong>Train on the dummy between runs.</strong> Your pen keeps paying while you train. The free Wood Dummy gives +1 Range a shot, so the $15K Cactus Dummy (+10) is the first purchase that really changes your pace.</li>
<li><strong>Buy the Bushwhacker at $1.5M.</strong> It is the first gun with a scope and rolls three dice, which makes the far end of the lane much easier to hit.</li>
<li><strong>Climb the dummy ladder before chasing guns.</strong> Gold ($1M), Candy ($4M), Ice ($15M) and Coral ($60M) get you from Desert at 15K Range to Swamp at 200K. A gun cannot hit anything past your Range.</li>
<li><strong>Do the Bounty Hunter's three daily quests.</strong> Finishing all three gives a Mystery Egg, and each quest has a free reroll.</li>
</ol>
<p>Our <a href="{GUIDE}">Snipe For Animals beginner guide</a> has the full shot math for every Range gate and the upgrade order in more detail.</p>
</section>
<section class="sx" aria-labelledby="rar-h"><div class="sx-h"><h2 id="rar-h">Snipe For Animals Rarities and Colours</h2></div>
<p>Each animal has a rarity, shown as a label over its head when you scope in and as the background colour of its slot in the Animal Index. We sampled the colours below from Index screens in two separate gameplay recordings, so they match what you see in the game. Tap a column to sort.</p>
{_rarity_table(data)}
<p class="small">Rarity names and order come from the Animal Index in the AA Man and Malka Roblox recordings and match the list on CaveCasualties. Eternal shows up as "Abadi" and "Éternel" in those two translated game clients. Mutations (Silver, Gold, Ruby, Rainbow) and sizes (Big to Colossal) sit on top of rarity and are covered on the <a href="{ITEMS}#mutations">items page</a>.</p>
</section>
<section class="sx" aria-labelledby="areas-h"><div class="sx-h"><h2 id="areas-h">Areas and Range Gates</h2><a class="sx-all" href="{ANIMALS}">All animals <span aria-hidden="true">→</span></a></div>
<p>The lane is split into areas, and each one opens when your Range passes its gate. The Index lists them in this order. A dash in the Range column means fewer than two sources agree on the number, so check the NEXT bar at the top of your screen instead.</p>
<div class="table-wrap"><table class="sfa-table"><caption>Snipe For Animals Index areas in order (checked {CHECKED_HUMAN})</caption><thead><tr><th scope="col">Area</th><th scope="col">Range to unlock</th><th scope="col">Animals named here</th><th scope="col">Highest rarity named</th></tr></thead><tbody>{"".join(area_rows)}</tbody></table></div>
<p class="small">Gates: CaveCasualties, AllThingsHow, Snipe For Animals DB, togame.io and the HUD bar in recordings. Gates for Forest, Ocean, Deep Sea, Circus and the later areas each come from a single source, so they are left out until a second source confirms them.</p>
</section>
<section class="sx" aria-labelledby="upd-h"><div class="sx-h"><h2 id="upd-h">Updates and Events</h2></div>
<p>Marde Studios does not publish a changelog, so this timeline is dated from what Roblox itself records: when store items and badges were created and when the studio scheduled events. Times are Eastern.</p>
<div class="table-wrap"><table class="sfa-table"><caption>Snipe For Animals timeline from Roblox's own records</caption><thead><tr><th scope="col">Date</th><th scope="col">What changed</th><th scope="col">Where it is recorded</th></tr></thead><tbody>{ev}</tbody></table></div>
<p>The newest item hints at what winter brings: the 2x Frost Chance product, added on December 3, describes a Frost Machine that tries to turn one of your animals Frost. The store text says the odds are shown before you press upgrade and that you keep the animal whether the attempt works or not. We will add the machine's details once the December 5 update is live and two sources show it.</p>
</section>
<section class="sx" aria-labelledby="vid-h"><div class="sx-h"><h2 id="vid-h">Watch a Full Run</h2></div>
<p>Fridge hasn't made a Snipe For Animals video yet, so here is a run from another creator, {esc(vch)}, that goes from a fresh start to late-game guns and shows most of the screens covered on this hub.</p>
<div class="yt" data-id="{vid}" data-title="{esc(vtitle)}"><a href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noopener" aria-label="Play video: {esc(vtitle)}"><img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="YouTube thumbnail: {esc(vtitle)} by {esc(vch)}" loading="lazy" width="480" height="360"><span class="yt-play" aria-hidden="true"></span></a></div>
<p class="small">Video by {esc(vch)} on YouTube, embedded with YouTube's player. Not made by or affiliated with Roblox Guides.</p>
</section>
<section class="sx" aria-labelledby="more-h"><div class="sx-h"><h2 id="more-h">How We Checked This Hub</h2></div>
<p>Facts appear here only when two independent sources agree. For animals, the two sources are Animal Index screens in two separate gameplay recordings, one played on an Indonesian client and one on a French client, and we checked names against CaveCasualties, AllThingsHow and snipeforanimals.org where they cover the same animal. Nine animals only appear under translated names in both recordings, such as Harimau Kertas and Tigre de papier. We list those under the English meaning both translations share and mark them with an asterisk, because the English game label may be worded a little differently. Store prices, badges and event dates come straight from Roblox's own records.</p>
<p>Want something else? The <a href="{GUIDE}">beginner guide</a> covers zones and upgrade order, and <a href="{CODES}">Snipe For Animals codes</a> lists working boosts. For a game with a similar pen loop, see <a href="throw-food-for-animals-codes.html">Throw Food For Animals</a>. All our game hubs are on the <a href="games.html">Games page</a>.</p>
</section>
<section class="sx" aria-labelledby="src-h"><div class="sx-h"><h2 id="src-h">Sources</h2></div>
{_src_list(["roblox", "vid_aa", "vid_ma", "vid_jg", "cave", "caveguns", "gsw", "ath_guns", "ath_luck", "ath_range", "sfa", "db"])}
<p class="small">Images: official Snipe For Animals thumbnails, store icons and badge icons © Marde Studios, downloaded from Roblox. Roblox Guides is not affiliated with Marde Studios or Roblox Corporation.</p>
</section>
<section class="faq sx" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">Snipe For Animals FAQ</h2>{_faq_html(hub_faq(data))}</section>
</div>"""


def _aid(a):
    return a.lower().replace(" ", "-")


# ---------------- animals ----------------
def animals_faq(data):
    c = counts(data)
    return [
        ("How many animals are in Snipe For Animals?", f"162 on the Animal Index: eight in each of 18 areas and 18 in the Mystery tab. This list names {c['named']} that a second source confirms."),
        ("What is the rarest animal in Snipe For Animals?", "The highest named tier we could confirm is Cosmic, held by the Three-Headed Dragon and Thunder Dragon in Myth. An Eternal slot exists in Planet Alien, but only one recording shows its name."),
        ("Where do you find Secret animals in Snipe For Animals?", "Secret animals start in Ocean and Deep Sea (World Serpent, Kraken, Leviathan) and appear in most later areas, including Dino, Circus, Spooky, Volcano, Sakura, Robot City and Kingdom."),
        ("What do you get for finishing an area in the Index?", "Each completed area gives a trail that adds a permanent cash bonus. The Myth area's Legend Trail is +18% in two sources; the other trail bonuses were only seen once."),
    ]


def animals_body(data):
    c = counts(data)
    order = data["rarity_order"]
    rows = []
    for ai, ar in enumerate(data["areas"]):
        for a in ar["animals"]:
            r = a["rarity"]
            nm = esc(a["name"]) + ("<sup>*</sup>" if a["translated"] else "")
            rows.append(f'<tr data-area="{esc(ar["area"])}" data-rar="{esc(r or "")}" data-name="{esc(a["name"].lower())}">'
                        f'<th scope="row"><span class="sfa-nm">{thumb("animal", a["name"], rc(data, r))}<span>{nm}</span></span></th><td data-sort="{order.index(r) if r else 99}">{swatch(data, r)}</td>'
                        f'<td data-sort="{ai}"><a href="#{_aid(ar["area"])}">{esc(ar["area"])}</a></td><td>{esc(ar["range"] or "—")}</td></tr>')
    th = "".join(f'<th scope="col"><button type="button">{h}</button></th>' for h in ["Animal", "Rarity", "Area", "Area Range gate"])
    chips = '<button type="button" class="sfa-chip" data-rar="" aria-pressed="true">All</button>' + "".join(
        f'<button type="button" class="sfa-chip" data-rar="{esc(r)}" aria-pressed="false" style="--rar:{rc(data, r)}">{esc(r)}</button>'
        for r in order if any(a["rarity"] == r for ar in data["areas"] for a in ar["animals"]))
    opts = '<option value="">All areas</option>' + "".join(f'<option>{esc(ar["area"])}</option>' for ar in data["areas"])
    sections = []
    for ar in data["areas"]:
        tiles = "".join(f'<li class="sfa-tile" style="--rar:{rc(data, a["rarity"])}">{thumb("animal", a["name"], rc(data, a["rarity"]))}<div><b>{esc(a["name"])}{"*" if a["translated"] else ""}</b><span>{esc(a["rarity"] or "rarity unconfirmed")}</span></div></li>' for a in ar["animals"])
        note = f'<p class="small">{esc(ar["note"])}</p>' if ar["note"] else ""
        sections.append(f'<section class="sfa-area" aria-labelledby="{_aid(ar["area"])}"><h3 id="{_aid(ar["area"])}">{esc(ar["area"])} <small>Range: {esc(ar["range"] or "—")} · {len(ar["animals"])} of 8 named</small></h3><ul class="sfa-tiles">{tiles}</ul>{note}</section>')
    mystery_note = next((ar for ar in []), None)
    return f"""{_hero("Snipe For Animals wiki", "Snipe For Animals Animals List: <b>Every Rarity</b>", f"All {c['named']} confirmed animals from the Animal Index, sorted by area with their in-game rarity colours. Filter by rarity, area or name.", "assets/snipe/official-thumb-shadow-dragon.webp")}
<div class="wrap hub-page sfa-page">
{_subnav(ANIMALS)}
<p class="lead">The Animal Index is the game's own checklist: 18 areas of eight animals each, plus an 18-slot Mystery tab, for 162 in total. We read every tab in two complete gameplay recordings and kept only names and rarities that both show, or that one shows and another guide confirms. That leaves {c['named']} named animals. The rest are counted below so you know exactly what is missing and why.</p>
<h2 id="table-h">All Snipe For Animals Animals</h2>
<p>Use the chips to show one rarity, pick an area, or type a name. Tap any column heading to sort. Animals marked with an asterisk appear under translated names in both recordings; we list them by the English meaning the two translations share. Marde Studios has not released a picture for each animal, so most rows carry a paw tile in the rarity colour; Cloud Dragon uses a crop of the studio's own store art (© Marde Studios, from Roblox).</p>
<div class="sfa-filter" data-target="sfa-animals">
<div class="sfa-chips" role="group" aria-label="Filter by rarity">{chips}</div>
<div class="sfa-fields"><label class="skip" for="sfa-area">Area</label><select id="sfa-area">{opts}</select>
<label class="skip" for="sfa-q">Search animals</label><input id="sfa-q" type="search" placeholder="Search, e.g. Kraken" autocomplete="off"></div>
<p class="sfa-count small" aria-live="polite"></p>
</div>
<div class="table-wrap"><table class="wiki-sort sfa-table" id="sfa-animals"><caption>Snipe For Animals animals by area and rarity (Animal Index, checked {CHECKED_HUMAN})</caption><thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<h2 id="areas-h">Animals by Area</h2>
<p>Areas run from the Farm right next to your plot to Planet Alien at the far end of the lane. Each card's colour is the animal's rarity. A higher area does not mean every animal in it is rare: Savanna still has a Common Meerkat, while Myth starts at Ancient. What changes is the ceiling, and from Ocean onward every area includes at least one Secret or better.</p>
{"".join(sections)}
<section class="sfa-area" aria-labelledby="mystery"><h3 id="mystery">Mystery <small>18 slots</small></h3><p>The Mystery tab sits after Planet Alien and uses its own purple Mystery tag instead of a normal rarity. Its slots are filled by Mystery animals, and Roblox added a "Mystery Solved" badge for catching one on December 1. Names in this tab were only on screen once each, so we are not listing them yet. Below the regular tabs, the Index also has a Limited section with a Scaled tab tied to the Scaled Egg sold in the store.</p></section>
<h2 id="how-h">How to Catch Rarer Animals</h2>
<p>Three things decide what you can catch. Range decides which areas you can reach, and only training on your dummy raises it. Your gun decides how many dice roll after a hit, and more dice push the luck number higher. The luck number then shifts the odds toward bigger sizes and mutations. Read the rarity label over each animal before you shoot, and spend your shots on the highest tier in reach rather than the closest target. See the <a href="{GUNS}">guns list</a> for dice counts and the <a href="{ITEMS}#mutations">items page</a> for sizes and mutations.</p>
<h2 id="verify">What's Confirmed and What Isn't</h2>
<ul>
<li><strong>Confirmed:</strong> the 162 total, the 18 area tabs and their order, {c['named']} names and their rarities (two Desert rarities are shown as a dash), the rarity colours, and the Legend Trail's +18% cash bonus.</li>
<li><strong>Translated names ({c['translated']}):</strong> Demon King, Paper Tiger, Lucky Cat, Saw Mantis, Rocket Rhino, Mecha Gorilla, Mechanical Owl, Chick Emperor and Dragon Knight. Both clients agree on the meaning, but neither shows the English label.</li>
<li><strong>Left out (one source only):</strong> two Desert animals, one Kingdom animal, seven Planet Alien animals and all Mystery names.</li>
</ul>
<h2 id="src-h">Sources</h2>
{_src_list(["vid_aa", "vid_ma", "cave", "ath_luck", "ath_guns", "sfa", "roblox"])}
<section class="faq" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">Snipe For Animals Animals FAQ</h2>{_faq_html(animals_faq(data))}</section>
<p>Back to the <a href="{HUB}">Snipe For Animals hub</a> · <a href="{GUIDE}">beginner guide</a> · <a href="{CODES}">codes</a></p>
</div>"""


# ---------------- guns ----------------
def guns_faq():
    return [
        ("What is the best gun in Snipe For Animals?", "The Abductor, a Cosmic gun, is the last gun in the shop and costs $300Qi. In practice the best gun is the newest one you can afford without skipping your next dummy."),
        ("What is the first gun with a scope in Snipe For Animals?", "The Bushwhacker, an Uncommon gun for $1.5M. It also rolls three dice."),
        ("How many dice does the Ridgeback have?", "Four. It costs $20M and is the usual pick before you farm the Snow area."),
        ("Do guns add Range in Snipe For Animals?", "No. Guns only change your dice and luck. Range comes from training on your dummy."),
        ("How many guns are in Snipe For Animals?", "21 guns are listed by two or more sources, from the free Sidekick to the Cosmic Abductor."),
    ]


def guns_body(data):
    rows = []
    for name, r, price, sv, dice, note in GUN_ROWS:
        rows.append(f'<tr><th scope="row"><span class="sfa-nm">{thumb("gun", name, rc(data, r))}<span>{esc(name)}</span></span></th><td data-sort="{GUN_RARITY_ORDER.index(r)}">{swatch(data, r)}</td>'
                    f'<td data-sort="{sv if sv is not None else ""}">{esc(price)}</td><td data-sort="{dice if dice != "—" else ""}">{esc(dice)}</td><td>{esc(note)}</td></tr>')
    th = "".join(f'<th scope="col"><button type="button">{h}</button></th>' for h in ["Gun", "Rarity", "Price (cash)", "Dice", "Notes"])
    priced = sum(1 for g in GUN_ROWS if g[3] is not None)
    return f"""{_hero("Snipe For Animals wiki", "Snipe For Animals Guns List: <b>Prices &amp; Dice</b>", f"All {len(GUN_ROWS)} guns in Gun Shop order with rarity, cash price and dice count, cross-checked across four guides and gameplay.", "assets/snipe/official-thumb-rifle.webp")}
<div class="wrap hub-page sfa-page">
{_subnav(GUNS)}
<p class="lead">Guns in Snipe For Animals do one job: they decide how many dice roll after a hit, and the dice multiply into the luck number that shapes your catch. They never add Range. The Gun Shop next to your plot sells all {len(GUN_ROWS)} for in-game cash, and a "NEW GUN UNLOCKED!" popup appears when the next one is ready to buy. {priced} prices are confirmed by two or more sources.</p>
<h2 id="list">All Snipe For Animals Guns</h2>
<p>Tap a column to sort. Prices use the game's short forms: K thousand, M million, B billion, T trillion, Qa quadrillion and Qi quintillion. A dash means fewer than two sources agree. The dice column only shows counts two sources give.</p>
<div class="table-wrap"><table class="wiki-sort sfa-table"><caption>Snipe For Animals guns in shop order (checked {CHECKED_HUMAN})</caption><thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<h2 id="dice">How Gun Dice Work</h2>
<p>When a shot connects, every die on your gun lands on a multiplier, and the game multiplies them together into a single Luck number shown on screen. A higher number moves the odds toward bigger sizes and mutations such as Silver, Gold, Ruby and Rainbow. A high roll improves your odds but guarantees nothing, so a big number can still hatch an ordinary animal.</p>
<p>Dice counts climb slowly early on. The Sidekick rolls one, Thumper and Prairie Lever two, Talon and Bushwhacker three, and the Ridgeback four. AllThingsHow counts six on the Stormcaller, matching GameStratWiki. GameStratWiki also lists golden and rainbow dice on the later guns, but no second source confirms those exact mixes, so we leave them out.</p>
<h2 id="when">When to Buy Your Next Gun</h2>
<p>Gun prices jump by roughly ten times per step, and so does what your pen earns once you reach a new area. That is why the best order alternates between guns and dummies instead of saving for one. Here is our rule of thumb, worked out from the confirmed prices:</p>
<ul>
<li><strong>Early ($2K to $300K):</strong> pick up Thumper, Prairie Lever and Talon as soon as you can, but buy the $15K Cactus Dummy first. Ten times the Range per shot beats one extra die at this stage.</li>
<li><strong>The scope step ($1.5M):</strong> the Bushwhacker is worth buying right after the Gold Dummy, because the scope makes far targets easier to hit.</li>
<li><strong>Snow push ($20M):</strong> buy the Ridgeback around the Candy and Ice dummies, before you start farming Snow.</li>
<li><strong>Later:</strong> once a gun stops landing the top rarity in your area, buy the next one, as long as it does not delay a dummy that opens a new area.</li>
</ul>
<h2 id="verify">What's Confirmed and What Isn't</h2>
<ul>
<li><strong>Confirmed:</strong> all {len(GUN_ROWS)} gun names and rarities, the shop order, {priced} prices, and the dice counts shown.</li>
<li><strong>Majority value with a note:</strong> Longhorn's rarity and the Glacier, Stormcaller, Hexblade and Magma Core prices. snipeforanimals.org saw different prices during one recorded run and suggests the shop may scale them. Three other sources agree on the values shown.</li>
<li><strong>Shown as a dash:</strong> prices for Bandit Six, Sunspear, Dragonbone, Void Reaper and Celestial Eclipse, and dice counts beyond the ones listed.</li>
</ul>
<h2 id="src-h">Sources</h2>
{_src_list(["gsw", "caveguns", "ath_guns", "ath_luck", "sfa", "dbguns"])}
<section class="faq" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">Snipe For Animals Guns FAQ</h2>{_faq_html(guns_faq())}</section>
<p>Next: <a href="{ITEMS}">training dummies and items</a> · <a href="{ANIMALS}">animals list</a> · <a href="{HUB}">Snipe For Animals hub</a></p>
</div>"""


# ---------------- items ----------------
def items_faq():
    return [
        ("What is the best dummy in Snipe For Animals?", "The newest one you can afford. Each tier raises Range per shot, from +1 on the free Wood Dummy to +250 on the $60M Coral Dummy, and later dummies keep going."),
        ("What mutations are in Snipe For Animals?", "Silver, Gold, Ruby and Rainbow are confirmed, and a Frost Machine for Frost animals is arriving with the winter update. Sizes run Big, Large, Huge, Massive and Colossal."),
        ("What do the Snipe For Animals game passes do?", "x2 Range (149 Robux) doubles Range from training for good. x2 Cash (99 Robux) doubles what your animals earn."),
        ("How do you get a Mystery Egg in Snipe For Animals?", "Finish all three of the Bounty Hunter's daily quests. Each quest has a free reroll if you would rather swap it."),
    ]


def items_body(data):
    drows = "".join(f'<tr><th scope="row"><span class="sfa-nm">{thumb("dummy", n, "#c79e6a")}<span>{esc(n)}</span></span></th><td data-sort="{sv}">{esc(p)}</td><td data-sort="{r.strip("+") if r != "—" else ""}">{esc(r)}</td></tr>' for n, p, sv, r in DUMMIES)
    dth = "".join(f'<th scope="col"><button type="button">{h}</button></th>' for h in ["Dummy", "Price (cash)", "Range per shot"])
    store = "".join(f'<li class="sfa-store"><span class="sfa-store-ic">{_img("assets/snipe/" + ic + ".webp", n + " icon from the Snipe For Animals store", 128, 128)}</span><span><b>{esc(n)}</b><small>{esc(" or ".join("R$" + x.strip() for x in rb.split("/")))}</small><em>{esc(w)}</em></span></li>' for n, rb, ic, w in STORE)
    badges = "".join(f'<li class="sfa-store"><span class="sfa-store-ic">{_img("assets/snipe/badge-" + ic + ".webp", n + " badge icon", 96, 96)}</span><span><b>{esc(n)}</b><em>{esc(how)}</em></span></li>' for n, ic, how in BADGES)
    return f"""{_hero("Snipe For Animals wiki", "Snipe For Animals Items: <b>Dummies, Store &amp; Badges</b>", f"Every training dummy with its price and Range per shot, the sizes and mutations, all {len(STORE)} Robux store items and the {len(BADGES)} badges.", "assets/snipe/official-thumb-scope-phoenix.webp")}
<div class="wrap hub-page sfa-page">
{_subnav(ITEMS)}
<p class="lead">Guns get the attention, but the things on this page decide how fast you actually progress. Your dummy sets how quickly Range grows, sizes and mutations set what a catch is worth, and the free rewards and store items speed both up. Prices for dummies come from the game's upgrade signs as reported by at least two sources. Store prices and badges come straight from Roblox.</p>
<h2 id="dummies">Training Dummies and Range per Shot</h2>
<p>Your dummy stands on your plot. Step into the circle next to it and you keep firing at it automatically, gaining Range with every hit until you press Leave. A sign beside the dummy sells the next tier, and later tiers appear through a "NEW DUMMY UNLOCKED!" popup. Range per shot is the base value; the x2 Range pass, the training code and the free chest boost double it.</p>
<div class="table-wrap"><table class="wiki-sort sfa-table"><caption>Snipe For Animals training dummies (checked {CHECKED_HUMAN})</caption><thead><tr>{dth}</tr></thead><tbody>{drows}</tbody></table></div>
<p class="small">Prices: CaveCasualties, Snipe For Animals DB and AllThingsHow. Straw and Stone show a dash for Range per shot because the sources give different numbers, and nobody has confirmed the Electric Dummy's. Dummies after Electric exist too. The Obsidian Dummy is named by two sources, but its price and the later Pumpkin, Fire, Samurai and Robot tiers have only one source each, so they are not in the table.</p>
<p><strong>What the numbers mean:</strong> going from Jungle (3K) to Desert (15K) takes 1,200 shots on the Cactus Dummy, 480 on the Pirate and 240 on the Gold. Each dummy upgrade usually pays for itself within one area. That is why we suggest buying the next dummy before the next gun almost every time.</p>
<h2 id="mutations">Sizes and Mutations</h2>
<p>Every catch hatches with a size and sometimes a mutation, and both multiply the animal's cash per second. They are separate from rarity, so a Big Silver Common can out-earn a plain animal one tier up.</p>
<div class="table-wrap"><table class="sfa-table"><caption>Snipe For Animals sizes and mutations</caption><thead><tr><th scope="col">Type</th><th scope="col">Confirmed values</th><th scope="col">Notes</th></tr></thead><tbody>
<tr><th scope="row">Size</th><td>Normal, Big, Large, Huge, Massive, Colossal</td><td>Colossal is the top size, and Roblox has a Big Game Hunter badge for catching one.</td></tr>
<tr><th scope="row">Mutation</th><td>Silver, Gold, Ruby, Rainbow</td><td>Rainbow is the strongest and has its own Chasing Rainbows badge.</td></tr>
<tr><th scope="row">Frost (coming)</th><td>Frost Machine</td><td>The 2x Frost Chance store item describes it. It arrives with the December 5 winter update.</td></tr>
</tbody></table></div>
<p class="small">Sizes: AllThingsHow, CaveCasualties and the Big Game Hunter badge. Mutations: CaveCasualties, Snipe For Animals DB, GameStratWiki and AllThingsHow. Nobody has published the exact multipliers, so we don't list any.</p>
<h2 id="free">Free Rewards</h2>
<ul>
<li><strong>Codes:</strong> boosts like 2x Money and 2x Training. See the <a href="{CODES}">Snipe For Animals codes</a> page.</li>
<li><strong>Free chest:</strong> it sits beside the Gun Shop. Give the game a thumbs-up and join the studio's Roblox group, and it hands you double cash and double Range for ten minutes.</li>
<li><strong>Bounty Hunter daily quests:</strong> three a day, each with a free reroll. Finishing all three gives a Mystery Egg.</li>
<li><strong>Index trails:</strong> completing an area's eight animals unlocks a trail with a permanent cash bonus. Myth's Legend Trail gives +18%.</li>
</ul>
<h2 id="store">Robux Store and Game Passes</h2>
<p>Everything in the game can be earned with cash, but these optional items cost Robux. Prices are read from Roblox's own store data on {CHECKED_HUMAN}. Of these, the x2 Range pass makes the biggest long-term difference, because it doubles every training shot for good, while packs and dice are spent once.</p>
<ul class="sfa-store-list">{store}</ul>
<h2 id="badges">Badges</h2>
<p>Marde Studios added all eight badges on December 1, 2026. Two of them reward finishing the Animal Index, so the <a href="{ANIMALS}">animals list</a> doubles as a badge checklist.</p>
<ul class="sfa-store-list">{badges}</ul>
<h2 id="src-h">Sources</h2>
{_src_list(["roblox", "caveguns", "db", "ath_guns", "ath_range", "ath_luck", "cave", "gsw", "vid_jg"])}
<p class="small">Store, pass and badge icons © Marde Studios, from Roblox.</p>
<section class="faq" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">Snipe For Animals Items FAQ</h2>{_faq_html(items_faq())}</section>
<p>Back to the <a href="{HUB}">Snipe For Animals hub</a> · <a href="{GUNS}">guns list</a> · <a href="{GUIDE}">beginner guide</a></p>
</div>"""


CSS = r"""
/* ===== Snipe For Animals hub ===== */
.sfa-wide{width:100%;height:auto;border-radius:14px;border:1px solid var(--hl);margin:8px 0 4px}
.sfa-rar{display:inline-flex;align-items:center;gap:7px;font-weight:700;white-space:nowrap}
.sfa-rar i{width:.95em;height:.95em;border-radius:4px;background:var(--rar);box-shadow:0 0 0 1px rgba(255,255,255,.18),0 0 8px var(--rar)}
.sfa-table th[scope=row]{text-align:left}
.sfa-filter{display:flex;flex-direction:column;gap:10px;margin:0 0 12px;z-index:3;background:rgba(10,15,20,.94);padding:10px 0;border-bottom:1px solid var(--hl)}
.sfa-chips{display:flex;gap:6px;overflow-x:auto;padding-bottom:2px}
.sfa-chip{flex:none;cursor:pointer;font:inherit;font-size:.8rem;font-weight:700;padding:6px 11px;border-radius:999px;border:1px solid var(--hl2);background:transparent;color:#e6eef5;border-left:4px solid var(--rar,var(--acc))}
.sfa-chip[aria-pressed=true]{background:var(--hl2);border-color:var(--rar,var(--acc))}
.sfa-fields{display:flex;gap:8px}.sfa-fields select,.sfa-fields input{height:40px;border-radius:10px;border:1px solid var(--hl2);background:rgba(255,255,255,.04);color:var(--txt);font:inherit;padding:0 12px}
.sfa-fields input{flex:1;min-width:0}
.sfa-count{margin:0}
.sfa-area{margin:26px 0 0}.sfa-area h3{margin:0 0 10px;font-size:1.15rem}.sfa-area h3 small{font-weight:600;color:var(--mut);font-size:.8rem;margin-left:6px}
.sfa-tiles{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,1fr);gap:8px}
.sfa-tile{display:flex;flex-direction:column;gap:2px;padding:10px 12px;border-radius:12px;background:linear-gradient(135deg,color-mix(in srgb,var(--rar) 34%,#0f1720),#0f1720);border:1px solid color-mix(in srgb,var(--rar) 70%,transparent)}
.sfa-nm{display:inline-flex;align-items:center;gap:10px}
.sfa-th{flex:none;display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;border-radius:11px;overflow:hidden;border:1px solid color-mix(in srgb,var(--rar) 75%,transparent);background:linear-gradient(145deg,color-mix(in srgb,var(--rar) 55%,#0f1720),color-mix(in srgb,var(--rar) 18%,#0b1118));box-shadow:0 0 10px color-mix(in srgb,var(--rar) 30%,transparent)}
.sfa-th svg{width:62%;height:62%;fill:currentColor;color:color-mix(in srgb,var(--rar) 35%,#fff);opacity:.9}
.sfa-th img{width:100%;height:100%;object-fit:cover;display:block}
.sfa-tile{flex-direction:row!important;align-items:center;gap:10px!important}
.sfa-tile .sfa-th{width:44px;height:44px}.sfa-tile div{display:flex;flex-direction:column;min-width:0}
.sfa-tile b{font-size:.92rem}.sfa-tile span{font-size:.76rem;color:#d6e1ea;font-weight:600}
.sfa-store-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr;gap:10px}
.sfa-store{display:flex;gap:12px;align-items:center;background:var(--card);border:1px solid var(--hl);border-radius:12px;padding:10px}
.sfa-store-ic{flex:0 0 56px;height:56px;border-radius:10px;background:#0e1620;display:flex;align-items:center;justify-content:center}
.sfa-store-ic img{width:48px;height:48px;object-fit:contain}
.sfa-store b{display:block;font-size:.95rem}.sfa-store small{color:var(--acc);font-weight:700}.sfa-store em{display:block;font-style:normal;font-size:.84rem;color:#b3c4d2}
@media(min-width:640px){.sfa-tiles{grid-template-columns:repeat(4,1fr)}.sfa-store-list{grid-template-columns:repeat(2,1fr)}.sfa-filter{flex-direction:row;flex-wrap:wrap;align-items:center}.sfa-chips{flex:1 1 100%}}
@media(min-width:900px){.sfa-filter{position:sticky;top:118px}}
"""

JS = r"""(function(){var f=document.querySelector('.sfa-filter');if(!f)return;var t=document.getElementById(f.getAttribute('data-target'));if(!t)return;
var rows=[].slice.call(t.querySelectorAll('tbody tr')),chips=[].slice.call(f.querySelectorAll('.sfa-chip')),sel=f.querySelector('select'),q=f.querySelector('input'),out=f.querySelector('.sfa-count'),rar='';
function run(){var s=(q.value||'').trim().toLowerCase(),a=sel.value,n=0;rows.forEach(function(r){var ok=(!rar||r.getAttribute('data-rar')===rar)&&(!a||r.getAttribute('data-area')===a)&&(!s||r.getAttribute('data-name').indexOf(s)>-1);r.hidden=!ok;if(ok)n++;});out.textContent=n+' of '+rows.length+' animals shown';}
chips.forEach(function(c){c.addEventListener('click',function(){rar=c.getAttribute('data-rar');chips.forEach(function(x){x.setAttribute('aria-pressed',x===c?'true':'false');});run();});});
sel.addEventListener('change',run);q.addEventListener('input',run);run();})();
"""


def write_pages(page, write, BASE, ORG, PERSON):
    data = load()
    c = counts(data)
    crumbs = [("Home", "index.html"), ("Games", "games.html"), ("Snipe For Animals", HUB)]
    write("assets/snipe/snipe.js", JS)
    js_tag = f'<script src="{_ver("assets/snipe/snipe.js")}" defer></script>'
    paths = []

    t = "Snipe For Animals Wiki: Rarities, Animals & Guns"
    d = f"Snipe For Animals hub: all {c['rarities'] - 1} rarities with in-game colours, {c['named']} confirmed animals, {c['guns']} guns, training dummies, Robux store items and events. Start here!"
    _check(t, d, HUB)
    vid, vtitle, vch, vdate = VIDEO
    og = "assets/snipe/official-thumb-cloud-dragon.webp"
    ld = [
        {"@context": "https://schema.org", "@type": "CollectionPage", "name": t, "description": d, "url": BASE + HUB, "datePublished": CHECKED,
         "dateModified": CHECKED, "author": PERSON, "publisher": ORG, "about": _game_ld(BASE), "primaryImageOfPage": BASE + og},
        dict({"@context": "https://schema.org"}, **_game_ld(BASE), image=BASE + og, description="A Roblox sniping tycoon by Marde Studios: catch animals, keep them in a pen for cash, train Range and unlock new areas."),
        {"@context": "https://schema.org", "@type": "ItemList", "name": "Snipe For Animals wiki pages", "numberOfItems": 5, "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "url": BASE + p} for i, (n, p) in enumerate([("Animals", ANIMALS), ("Guns", GUNS), ("Dummies and items", ITEMS), ("Beginner guide", GUIDE), ("Codes", CODES)])]},
        {"@context": "https://schema.org", "@type": "VideoObject", "name": vtitle, "description": f"Snipe For Animals gameplay by {vch}, from a new account to late-game guns.",
         "thumbnailUrl": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg", "uploadDate": vdate, "embedUrl": f"https://www.youtube.com/embed/{vid}", "contentUrl": f"https://www.youtube.com/watch?v={vid}"},
        _faq_ld(hub_faq(data)),
    ]
    write(HUB, page(HUB, t, d, crumbs, hub_body(data), active=HUB, og_type="website", image=BASE + _ver(og),
                    image_alt="Official Snipe For Animals artwork with biome blocks and the Cloud Dragon", ld=ld).replace("<body>", '<body class="home sfa">', 1))
    paths.append(HUB)

    specs = [
        (ANIMALS, "Snipe For Animals Animals List: All Rarities (2026)",
         f"Every confirmed Snipe For Animals animal: {c['named']} names by area with rarity colours from Common to Eternal, filterable by rarity. See the full list!",
         animals_body(data), "Animals", "assets/snipe/official-thumb-shadow-dragon.webp", "Official Snipe For Animals artwork of a crowned shadow dragon",
         "Snipe For Animals animals", [(a["name"], ar["area"]) for ar in data["areas"] for a in ar["animals"]], animals_faq(data), True),
        (GUNS, "Snipe For Animals Guns List: Prices, Rarity & Dice",
         f"All {len(GUN_ROWS)} Snipe For Animals guns in shop order with rarity, cash price and dice count, from the free Sidekick to the Cosmic Abductor. Compare now!",
         guns_body(data), "Guns", "assets/snipe/official-thumb-rifle.webp", "Official Snipe For Animals artwork of a sniper rifle",
         "Snipe For Animals guns", [(g[0], g[1]) for g in GUN_ROWS], guns_faq(), False),
        (ITEMS, "Snipe For Animals Dummies, Items & Store List",
         f"Snipe For Animals items: {len(DUMMIES)} training dummies with prices and Range per shot, sizes, mutations, Robux store items and all 8 badges. Plan your upgrades!",
         items_body(data), "Dummies & items", "assets/snipe/official-thumb-scope-phoenix.webp", "Official Snipe For Animals artwork through a scope at a phoenix",
         "Snipe For Animals training dummies", [(x[0], "") for x in DUMMIES], items_faq(), False),
    ]
    for path, t, d, body, crumb, img, alt, lname, items, faq, filt in specs:
        _check(t, d, path)
        h1 = t.split(":")[0]
        ld = [_article(BASE, path, t, d, img, PERSON, ORG),
              {"@context": "https://schema.org", "@type": "ItemList", "name": lname, "numberOfItems": len(items),
               "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n} for i, (n, _) in enumerate(items)]},
              _faq_ld(faq)]
        html_ = page(path, t, d, crumbs + [(crumb, path)], body, active=HUB, og_type="article", image=BASE + _ver(img), image_alt=alt, ld=ld)
        html_ = html_.replace("<body>", '<body class="home sfa">', 1)
        if filt:
            html_ = html_.replace("</body>", js_tag + "</body>", 1)
        write(path, html_)
        paths.append(path)
    for p in paths:
        print("snipe", p)
    return paths, CHECKED
