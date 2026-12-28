"""One Block Horrors But Gun game hub and wiki pages (December 2026).

Every fact shown needs two independent sources. Where sources disagree, the majority value is shown with a note,
or a dash when there is no majority. Single-source items are left out (see /workspace/fridge-obhbg-research/REPORT.md).
Images: official Roblox screenshots, the game icon and game-pass icons for One Block Horrors But Gun (Sillymine Studios),
served from Roblox's image CDN. Class, mod, monster and badge tiles are our own placeholders because Roblox publishes
no art for them. Fridge has no video of this game, so the embedded run is another creator's, credited.
"""
import html, os, hashlib
import hubkit as HK

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKED = "2026-12-04"
CHECKED_HUMAN = "December 4, 2026"
HUB = "roblox-one-block-horrors-but-gun.html"
GUNS = "one-block-horrors-but-gun-guns.html"
CLASSES = "one-block-horrors-but-gun-classes.html"
SHOP = "one-block-horrors-but-gun-passes.html"
MONSTERS = "one-block-horrors-but-gun-monsters.html"
GUIDE = "one-block-horrors-but-gun-guide.html"
GAME_NAME = "One Block Horrors But Gun"
GAME_URL = "https://www.roblox.com/games/101616003958148/One-Block-Horrors-But-Gun"
VIDEO = ("CvloYVFLxxU", "One Block Horrors But Gun Roblox Full Gameplay: Nights 1–10, The Anomaly, Minigun (No Commentary)", "TagBoom", "2026-11-30T10:25:15-08:00")
CRED = "© Sillymine Studios, from Roblox"

SRC = {
    "roblox": ("One Block Horrors But Gun on Roblox (official game page, Sillymine Studios; game passes read from the Roblox APIs on December 4, 2026)", GAME_URL),
    "wiki": ("One Block Horrors But Gun Wiki (oneblockhorrorsbutgun.wiki): guides hub", "https://oneblockhorrorsbutgun.wiki/guides/"),
    "wikishop": ("oneblockhorrorsbutgun.wiki: Shop & Diamonds guide", "https://oneblockhorrorsbutgun.wiki/guides/shop-and-diamonds/"),
    "wikiclass": ("oneblockhorrorsbutgun.wiki: Classes guide", "https://oneblockhorrorsbutgun.wiki/guides/classes/"),
    "wikijournal": ("oneblockhorrorsbutgun.wiki: Monster Journal guide", "https://oneblockhorrorsbutgun.wiki/guides/monster-journal/"),
    "wikibadges": ("oneblockhorrorsbutgun.wiki: Badges guide", "https://oneblockhorrorsbutgun.wiki/guides/badges/"),
    "wikiprog": ("oneblockhorrorsbutgun.wiki: Block Progress guide", "https://oneblockhorrorsbutgun.wiki/guides/block-progress/"),
    "wikivill": ("oneblockhorrorsbutgun.wiki: Villager Trades guide", "https://oneblockhorrorsbutgun.wiki/guides/villager-trades/"),
    "wikistart": ("oneblockhorrorsbutgun.wiki: Getting Started guide", "https://oneblockhorrorsbutgun.wiki/guides/getting-started/"),
    "wikiupd": ("oneblockhorrorsbutgun.wiki: first update notes", "https://oneblockhorrorsbutgun.wiki/updates/first-update-nov-27/"),
    "guidewiki": ("One Block Horrors But Gun Guide Wiki (oneblockhorrorsbutgunguide.wiki): all known guns", "https://oneblockhorrorsbutgunguide.wiki/guns/known-guns/"),
    "aprasi": ("Aprasi: One Block Horrors But Gun guide, how to play and survive Night 1 (November 29, 2026)", "https://www.aprasi.com/blogs/trending-topics/one-block-horrors-but-gun-guide"),
    "9to5": ("9to5Gaming: One Block Horrors But Gun beginner's guide", "https://9to5gaming.com/one-block-horrors-but-gun/"),
    "9to5c": ("9to5Gaming: One Block Horrors But Gun classes guide", "https://9to5gaming.com/one-block-horrors-but-gun-classes/"),
    "9to5b": ("9to5Gaming: One Block Horrors But Gun badges and rewards (November 30, 2026)", "https://9to5gaming.com/badges-one-block-horrors-but-gun/"),
    "gsw": ("GameStratWiki: One Block Horrors But Gun beginner's guide (December 1, 2026)", "https://gamestratwiki.com/one-block-horrors-but-gun-2/"),
    "gswb": ("GameStratWiki: One Block Horrors But Gun badges overview", "https://gamestratwiki.com/one-block-horrors-but-gun-badges/"),
    "tw": ("TechWiser: One Block Horrors But Gun classes tier list (December 1, 2026)", "https://techwiser.com/one-block-horrors-but-gun-tier-list/"),
    "rbxbyte": ("RbxByte: all badges in One Block Horrors But Gun (November 30, 2026)", "https://rbxbyte.com/all-badges-in-one-block-horrors-but-gun-unlock-requirements-difficulty-guide.html"),
    "bloxnew": ("BloxNew: One Block Horrors But Gun codes and guide (updated December 1, 2026)", "https://bloxnew.com/one-block-horrors-but-gun/"),
    "rdb": ("Roblox Database: One Block Horrors But Gun codes (December 3, 2026)", "https://robloxdatabase.com/game-codes/one-block-horrors-but-gun-codes/"),
    "dor": ("DOR: One Block Horrors But Gun Roblox guide (December 1, 2026)", "https://clip.dor.gg/en/blog/one-block-horrors-but-gun-roblox-guide"),
    "rovitals": ("RoVitals: One Block Horrors But Gun live player count and stats", "https://rovitals.com/game/101616003958148"),
    "bloxodes": ("Bloxodes: One Block Horrors But Gun stats", "https://bloxodes.com/stats/games/one-block-horrors-but-gun-10777355901"),
    "bloxbunny": ("BloxBunny: One Block Horrors But Gun player count and history", "https://bloxbunny.com/games/10777355901/one-block-horrors-but-gun"),
    "vid_tb": ("TagBoom: One Block Horrors But Gun full gameplay, Nights 1 to 10 (YouTube)", "https://www.youtube.com/watch?v=CvloYVFLxxU"),
    "vid_rf": ("Roblofix: How to survive nights in One Block Horrors But Gun (YouTube)", "https://www.youtube.com/watch?v=9gIE4IF4g0I"),
}

# name, slug, robux (None = off sale), added (Eastern), what it does (our wording), status note
PASSES = [
    ("Night Vision", "night-vision", 149, "Nov 17", "Lets you see in the dark. Switch it on from the options menu or with the N key.", ""),
    ("VIP", "vip", 199, "Nov 17", "A gold [VIP] tag in chat and on the player list, plus a small gift at the start of each match.", ""),
    ("x2 Drops", "x2-drops", 199, "Nov 17", "Doubles what your one block drops.", ""),
    ("Starter Pack", "starter-pack", 199, "Nov 17", "Each match you start with a Gold Deagle, an AKM and 64 Enchanted Golden Apples.", ""),
    ("Grappling Hook", "grappling-hook", 249, "Nov 26", "A rope-swing tool for crossing gaps, with 48 blocks of rope every match.", ""),
    ("OP Turret", "op-turret", 299, "Nov 26", "A minigun turret in every match that shoots monsters inside 24 blocks.", ""),
    ("Omni Pickaxe", "omni-pickaxe", 399, "Nov 17", "Breaks almost any block at once, triples your drops and never wears out.", ""),
    ("Jetpack", "jetpack", 599, "Nov 26", "Hold jump to fly. It refuels when you land and comes with you every match.", ""),
    ("OP Gun", "op-gun", 999, "Nov 17", "Kills any monster in one shot, with full ammo, and comes back when you respawn.", "Raised from 499 to 999 Robux on Nov 30."),
    ("Orbital Railgun", "orbital-railgun", None, "Nov 28", "A strike from orbit every two minutes that clears every monster inside a 24-block radius.", "Off sale on Dec 4."),
    ("Monster Morph", "monster-morph", None, "Nov 26", "Lets you play as a monster, with 5 to choose from.", "Off sale on Dec 4."),
]
PASS_ON_SALE = [p for p in PASSES if p[2]]

# name, diamonds, effect
MODS = [
    ("Banish", 10, "Removes the nearest monster"),
    ("Mega Torch", 12, "Stops monsters spawning within 32 blocks"),
    ("Turret", 19, "Shoots monsters within 24 blocks"),
    ("Grapple (1 Life)", 19, "Swing across gaps; lost when you die"),
    ("Yeet", 39, "Launches the nearest monster away"),
    ("OP Jetpack (1 Life)", 39, "Hold jump to fly; lost when you die"),
    ("Nuke", 39, "Kills every monster"),
]
SHOP_GUNS = [("Pistol", 4), ("Rifle", 8), ("Super Gun", 12), ("OP Gun", 39)]
PACKS = [("Handful of Diamonds", 20, 99), ("Bag of Diamonds", 100, 400), ("Chest of Diamonds", 250, 900), ("Mountain of Diamonds", 700, 2500)]

# name, diamonds, stars, starter tool, L1, L2, L3
CLASS_ROWS = [
    ("Miner", 10, 1, "Iron Pickaxe", "Iron pickaxe", "Digs faster", "Helmet lamp"),
    ("Scout", 40, 1, "Torches (64)", "64 torches", "Runs faster", "Next-monster radar"),
    ("Lumberjack", 60, 2, "Netherite Axe", "Netherite axe", "Logs drop x10", "Chops 2x faster"),
    ("Trapper (Judelow)", 80, 2, "Oak Trapdoors (64)", "64 oak trapdoors", "+128 trapdoors", "Trapdoors fling monsters"),
    ("Villager", 150, 2, "—", "Iron pickaxe and axe", "64 emeralds", "32 iron golem eggs"),
    ("Big Guy", 250, 3, "Shield", "Shield (3 blocks)", "+10 hearts", "Shield (5 blocks) and 1.5x size"),
    ("DrDonut", 400, 3, "Totems", "8 totems", "32 totems", "Safe-place switch"),
    ("Wembu", 600, 3, "Mace", "Self-flying elytra", "Head bonk x5 and stun", "High bonk kills"),
]

NIGHT1 = [
    ("Shy Guy", "Usually the first journal entry. This is the monster that normally earns First Encounter."),
    ("Goatman", "Shows up early in Night 1."),
    ("The Mimicer", "Also an early arrival, around the same time as the Goatman."),
    ("Whispering Spirit", "Comes with its own on-screen warning, so you know it has spawned."),
    ("Cave Dweller", "Its entry arrived alongside the Monster Spotter badge."),
    ("The Fallen", "A late-night arrival."),
    ("Fade Stalker", "A late addition, often logged right around dawn."),
]

# badge, stars, goal, group
BADGES = [
    ("First Encounter", 1, "Meet your first monster", "Monsters"),
    ("Monster Spotter", 1, "Meet five different monsters", "Monsters"),
    ("First Night", 1, "Survive your first night", "Survival"),
    ("First Blood", 1, "Kill your first monster", "Combat"),
    ("Monster Scholar", 2, "Meet 15 different monsters", "Monsters"),
    ("Three Nights", 2, "Survive three nights in one match", "Survival"),
    ("Giant Sighting", 3, "Encounter a giant monster", "Monsters"),
    ("Seven Nights", 3, "Survive seven nights in one match", "Survival"),
    ("Full Journal", 4, "Meet every monster in the game", "Monsters"),
    ("Ten Nights", 4, "Survive ten nights in one match", "Survival"),
]

EVENTS = [
    ("November 17, 2026", "Game released by Sillymine Studios; the Night Vision, VIP, x2 Drops, Starter Pack, Omni Pickaxe and OP Gun passes were created the same day", "Roblox pass records, trackers"),
    ("November 26, 2026", "Grappling Hook, Jetpack, OP Turret and Monster Morph passes added", "Roblox pass records, DOR"),
    ("November 27, 2026", "First post-launch update", "Aprasi, oneblockhorrorsbutgun.wiki"),
    ("November 28, 2026", "Orbital Railgun pass added", "Roblox pass records, DOR"),
    ("November 30, 2026", "OP Gun pass price raised from 499 to 999 Robux", "BloxNew, Roblox pass records"),
    ("December 1, 2026", "Latest game update recorded by trackers", "RoVitals, BloxNew, DOR"),
    ("December 5, 2026", "A \"NEW UPDATE\" event is listed; its contents have not been announced", "BloxNew, oneblockhorrorsbutgun.wiki"),
]

NIGHT_TIMELINE = [
    ("0:00", "You land on the floating one-block island", "Aprasi, oneblockhorrorsbutgun.wiki"),
    ("0:35", "The \"Night falls\" countdown ends and monsters begin to spawn", "Aprasi, oneblockhorrorsbutgun.wiki, DOR"),
    ("About 3 minutes later", "Night 1 ends with a \"Dawn! You survived.\" message", "Aprasi, oneblockhorrorsbutgun.wiki"),
    ("About 5 minutes in", "A first run, from play pad to first dawn, usually lasts this long", "Aprasi, oneblockhorrorsbutgun.wiki"),
]


def esc(s):
    return html.escape(str(s), quote=True)


def _ver(rel):
    fp = os.path.join(HERE, "..", rel)
    try:
        return rel + "?v=" + hashlib.md5(open(fp, "rb").read()).hexdigest()[:8]
    except OSError:
        return rel


def _img(rel, alt, w, h, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{esc(_ver(rel))}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async">'


GLYPHS = {
    "gun": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M1.5 10.2h13.2l1.1-1.7h2.2v1.7h4.5v2.2h-4.6l-.9 1.2H13l-1.4 4.4H8.9l.7-4.4H1.5z"/></svg>',
    "class": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="7.5" r="4"/><path d="M4 21c0-4.6 3.6-8 8-8s8 3.4 8 8z"/></svg>',
    "mod": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 2 5 13.5h6L9.5 22 19 9.5h-6.2z"/></svg>',
    "monster": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5c-4.4 0-7.5 3.2-7.5 7.7V21l2.6-2.2 2.4 2.2 2.5-2.2 2.5 2.2 2.4-2.2 2.6 2.2V10.2c0-4.5-3.1-7.7-7.5-7.7zM9 9.5a1.6 1.6 0 1 1 0 3.2 1.6 1.6 0 0 1 0-3.2zm6 0a1.6 1.6 0 1 1 0 3.2 1.6 1.6 0 0 1 0-3.2z"/></svg>',
    "badge": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.2l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.1l-5.9 3.1 1.2-6.5L2.5 9.1l6.6-.9z"/></svg>',
}
STAR_COLOR = {1: "#6fbf73", 2: "#4f9be8", 3: "#c07cff", 4: "#ffb020"}


def thumb(kind, name, color, real=None, alt=""):
    if real:
        return f'<span class="sfa-th sfa-th-real" style="--rar:{color}">{_img(real, alt or name, 150, 150)}</span>'
    return f'<span class="sfa-th sfa-th-ph" style="--rar:{color}" role="img" aria-label="{esc(name)} placeholder tile">{GLYPHS[kind]}</span>'


def pass_thumb(slug, name):
    return thumb("gun", name, "#ffb020", real=f"assets/obhbg/pass-{slug}.webp", alt=f"{name} game pass icon, {CRED}")


def _star(n):
    return "★" * n


def _table(cols, rows, caption, cls="sfa-table", sort=True):
    def head(h):
        return f'<button type="button">{h}</button>' if sort else h
    th = "".join(f'<th scope="col">{head(h)}</th>' for h in cols)
    return (f'<div class="table-wrap"><table class="{"wiki-sort " if sort else ""}{cls}"><caption>{esc(caption)}</caption>'
            f'<thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>')


def counts():
    return dict(classes=len(CLASS_ROWS), badges=len(BADGES), passes=len(PASSES), on_sale=len(PASS_ON_SALE), mods=len(MODS),
                shop_guns=len(SHOP_GUNS), night1=len(NIGHT1), journal=33, class_total=sum(c[1] for c in CLASS_ROWS),
                pass_total=sum(p[2] for p in PASS_ON_SALE))


def _check(t, d, p):
    if len(t) > 60 or not (140 <= len(d) <= 160):
        raise SystemExit(f"obhbg SEO {p}: T{len(t)} D{len(d)}")


def _src_list(keys):
    return "<ul class=\"small\">" + "".join(f'<li><a href="{SRC[k][1]}" rel="noopener" target="_blank">{esc(SRC[k][0])}</a></li>' for k in keys) + "</ul>"


def _faq_html(faq):
    return "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)


def _faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def _game_ld():
    return {"@type": "VideoGame", "name": GAME_NAME, "gamePlatform": "Roblox", "url": GAME_URL,
            "author": {"@type": "Organization", "name": "Sillymine Studios"}}


def _article(BASE, path, headline, desc, image, PERSON, ORG):
    return {"@context": "https://schema.org", "@type": "Article", "headline": headline, "description": desc,
            "image": [BASE + image], "datePublished": CHECKED, "dateModified": CHECKED, "author": PERSON, "publisher": ORG,
            "mainEntityOfPage": {"@type": "WebPage", "@id": BASE + path}, "about": _game_ld()}


def _hero(kicker, h1, lede, bg, links=None):
    return HK.hero(kicker, h1, lede, bg, links or [], CHECKED, CHECKED_HUMAN)


def _subnav(active):
    items = [(HUB, "Overview"), (GUNS, "Guns"), (CLASSES, "Classes"), (SHOP, "Passes & shop"), (MONSTERS, "Monsters & badges"), (GUIDE, "Beginner guide")]
    return HK.subnav(items, active, "One Block Horrors But Gun pages")


def _robux_range(d):
    lo, hi = round(d * 2500 / 700), round(d * 99 / 20)
    return f"{lo} to {hi}"


def _srcs_foot(keys):
    return (f'<section class="sx" aria-labelledby="src-h"><div class="sx-h"><h2 id="src-h">Sources</h2></div>{_src_list(keys)}'
            f'<p class="small">Official images {CRED}. Roblox Guides is not affiliated with Sillymine Studios or Roblox Corporation.</p></section>')


def _faq_sec(title, faq):
    return f'<section class="faq sx" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">{esc(title)}</h2>{_faq_html(faq)}</section>'


# ---------------- hub ----------------
def hub_faq():
    c = counts()
    return [
        ("What is One Block Horrors But Gun?", "A Roblox survival shooter from Sillymine Studios, released on November 17, 2026. You break a single regenerating block for loot and guns, then defend your floating island from monsters that spawn at night, alone or in a server of up to 18 players."),
        ("How many guns are in One Block Horrors But Gun?", "The official game description promises more than 90 guns in the block's loot pool. Public sources only name a handful of them, so this wiki lists the eight we can confirm, plus the four guns and seven mods sold in the diamond shop."),
        ("Are there any One Block Horrors But Gun codes?", "No. BloxNew, Roblox Database and the One Block Horrors But Gun Guide Wiki all report no working codes as of early December 2026, and the Roblox page does not mention any. One badge guide says codes exist, but it names none, so we treat that as an outlier."),
        ("How long is the first night?", "After landing, you have around 35 seconds until it gets dark. The first night then continues for about three minutes and ends with the Dawn message. A first run from play pad to dawn takes about five minutes."),
        ("How many classes are there and what do they cost?", f"Eight, from the 10-diamond Miner to the 600-diamond Wembu. All eight together cost {c['class_total']:,} diamonds. Diamonds come from badges, journal entries and long survival streaks, or from Robux packs."),
        ("How many badges does One Block Horrors But Gun have?", "Ten, ranked from one to four stars. They cover meeting monsters, your first kill and surviving up to ten nights in a single match, and each one pays out Diamonds."),
        ("Is One Block Horrors But Gun free?", f"Yes. The game is free to play. Nine optional game passes cost between 149 and 999 Robux, {c['pass_total']:,} Robux for all of them, and diamond packs are sold separately."),
        ("What is the Dec 5 update in One Block Horrors But Gun?", "A \"NEW UPDATE\" event is listed for Saturday, December 5, 2026. The developer has not published what it contains, so we will add details once two sources can confirm them."),
    ]


def hub_body():
    c = counts()
    cards = [
        (GUNS, "Guns", "8 confirmed · 4 shop guns", "official-thumb-gold-deagle", "Official One Block Horrors But Gun artwork of a player aiming a gold Desert Eagle at a monster"),
        (CLASSES, "Classes", f"{c['classes']} classes · {c['class_total']:,} diamonds in all", "official-thumb-plank-bridge", "Official One Block Horrors But Gun artwork of a player with an AKM facing monsters on an oak plank bridge"),
        (SHOP, "Passes & shop", f"{c['passes']} passes · {c['mods']} mods · 4 diamond packs", "passes-collage", "Collage of the official One Block Horrors But Gun game pass icons"),
        (MONSTERS, "Monsters & badges", f"{c['night1']} named of {c['journal']} · {c['badges']} badges", "official-thumb-tall-horrors", "Official One Block Horrors But Gun artwork of two tall monsters towering over a player on the block"),
        (GUIDE, "Beginner guide", "Night 1, platform and void tips", "official-thumb-plank-bridge", "Official One Block Horrors But Gun artwork of a plank bridge with a chest and a torch"),
    ]
    cards_html = "".join(
        f'<article class="hc"><div class="hc-m" aria-hidden="true">{_img("assets/obhbg/" + im + ".webp", alt, 768, 432)}</div>'
        f'<div class="hc-b"><div class="hc-k"><span>{esc(sub)}</span></div><h3><a href="{h}">{esc(t)}</a></h3></div></article>'
        for h, t, sub, im, alt in cards)
    vid, vtitle, vch, _ = VIDEO
    lede = ("Guns, classes, passes, shop prices, night-one monsters and all ten badges for Sillymine Studios' one-block survival shooter, "
            "with every fact checked against two sources.")
    extra = [(GUNS, "Guns"), (CLASSES, "Classes"), (SHOP, "Passes & shop"), (MONSTERS, "Monsters & badges"), (GUIDE, "Beginner guide"), (GAME_URL, "Play on Roblox", True)]
    tl = _table(["When", "What happens", "Where it is reported"], [f"<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(s)}</td></tr>" for a, b, s in NIGHT_TIMELINE], "One Block Horrors But Gun first-run timeline (checked December 4, 2026)", sort=False)
    cur = _table(["Currency", "How you get it", "What it buys"], [
        "<tr><td>Diamonds</td><td>Badges, new journal entries, finishing runs, or Robux diamond packs</td><td>Classes in the lobby, plus guns and mods in the shop</td></tr>",
        "<tr><td>Emeralds</td><td>Trading with villagers on nearby islands, or the Villager class</td><td>Tools, weapons and a Golem Egg from villagers</td></tr>",
        "<tr><td>Robux</td><td>Your Roblox balance</td><td>Game passes and diamond packs</td></tr>"], "One Block Horrors But Gun currencies at a glance", sort=False)
    ev = _table(["Date", "What changed", "Where it is recorded"], [f"<tr><td>{esc(d)}</td><td>{esc(w)}</td><td>{esc(s)}</td></tr>" for d, w, s in EVENTS], "One Block Horrors But Gun timeline", sort=False)
    return f"""{_hero("Roblox game wiki · Sillymine Studios", "One Block Horrors But Gun <b>Wiki</b>", lede, "assets/obhbg/official-thumb-gold-deagle.webp", extra)}
<div class="wrap hub-page sfa-page obh-page">
{_subnav(HUB)}
{HK.stats([(c["classes"], "classes"), (c["badges"], "badges"), (c["passes"], "game passes"), (c["mods"], "shop mods"), (c["shop_guns"], "shop guns"), (f"{c['night1']} of {c['journal']}", "monsters named")])}
<section class="sx" aria-labelledby="about-obh"><div class="sx-h"><h2 id="about-obh">What Is One Block Horrors But Gun?</h2></div>
<p>One Block Horrors But Gun is a Roblox survival shooter from Sillymine Studios that went live on November 17, 2026. It became one of the platform's busiest games almost at once. By December 4, trackers counted more than 28 million visits, and the player count peaked at roughly 108,000 on November 29. On December 4, trackers put it anywhere from about 55,000 to 73,000 players online. Servers hold 18 people, and from the lobby you can start a run alone or on a play pad for a party of 3, 5 or 10. It plays on PC, phone and tablet, and phones get aim assist.</p>
<p>Every match starts on a floating island made of a single grass block. You break that block again and again. It grows back each time, and every break pays out wood, dirt, gift chests and weapons, drawn from a loot pool the studio puts at more than 90 guns. A progress counter in the corner starts at 0/25, and an early \"Step 1: Forest\" message hints that the block moves through themed stages. About 35 seconds after you land, night falls, monsters spawn, and you hold them off with whatever you have gathered until the dawn message appears. Then you break the block again, build a bigger platform and a bigger arsenal, and repeat. The pages on this wiki cover each part of that loop so you can spend your first diamonds and Robux on things that actually help.</p>
{_img("assets/obhbg/official-thumb-tall-horrors.webp", "Official One Block Horrors But Gun artwork: a player with an AKM standing on the grass block while two very tall monsters loom overhead", 768, 432, "sfa-wide")}
<p class="small">Official game artwork {CRED}, from the One Block Horrors But Gun Roblox page.</p>
</section>
<section class="sx" aria-labelledby="cats-h"><div class="sx-h"><h2 id="cats-h">Browse the One Block Horrors But Gun Wiki</h2></div>
<div class="hgrid">{cards_html}</div></section>
<section class="sx" aria-labelledby="start-h"><div class="sx-h"><h2 id="start-h">Your First Run in Five Steps</h2></div>
<ol class="steps">
<li><strong>Wait for the island to appear.</strong> You can fall out of the world if you run the instant you load in. If that happens, respawn and stand on the block before moving.</li>
<li><strong>Break the block non-stop and keep your planks.</strong> Day lasts about 35 seconds, so every swing counts. Place Oak Planks outward in a ring so you have room to move on the edge of the void.</li>
<li><strong>Get any gun in your hands.</strong> Open every gift chest you see, then test the gun once so you know how it fires. The <a href="{GUNS}">guns page</a> covers what you can actually buy and where.</li>
<li><strong>Fight from the middle of your platform.</strong> Falling is a bigger killer than monsters in early runs, so never shoot with the drop behind you. The <a href="{MONSTERS}">monsters page</a> lists the seven you can meet on Night 1.</li>
<li><strong>Spend diamonds on utility first.</strong> The 12-diamond Mega Torch protects a 32-block area for the whole squad, which is better value than a shop pistol. See <a href="{SHOP}">passes and shop prices</a>, then pick a class on the <a href="{CLASSES}">classes page</a> once badges start paying out.</li>
</ol>
<p>The <a href="{GUIDE}">beginner guide</a> walks through the same run in more detail, including controls, squad roles and the most common mistakes.</p>
</section>
<section class="sx" aria-labelledby="tl-h"><div class="sx-h"><h2 id="tl-h">The Night Timeline</h2></div>
<p>Your first match runs on a very tight clock. Later nights are not documented yet, so this table only covers what two sources agree on.</p>
{tl}
<p class="small">The clock covers the very first night only. A tracker snapshot cannot tell us how long Night 2 or Night 10 lasts, so we have left those out.</p>
</section>
<section class="sx" aria-labelledby="cur-h"><div class="sx-h"><h2 id="cur-h">Diamonds, Emeralds and Robux: What Each One Does</h2></div>
<p>The game runs on three different currencies, and mixing them up is a common way to waste money. This table keeps them straight.</p>
{cur}
<p>Diamonds do the most work. Because badges and journal entries give them out for free, you can unlock the cheaper classes without spending a Robux, and our <a href="{CLASSES}">classes page</a> shows what each unlock costs.</p>
</section>
<section class="sx" aria-labelledby="upd-h"><div class="sx-h"><h2 id="upd-h">Updates and Events</h2></div>
<p>The studio does not publish patch notes, so this timeline is built from what Roblox itself records, such as when each game pass was created, plus what trackers and guides report. Dates are Eastern.</p>
{ev}
<p>New content has been landing every few days, and the pass list shows where the studio is investing: movement tools (Jetpack, Grappling Hook) and automatic defenses (OP Turret, Orbital Railgun) arrived within the first two weeks. We will add the December 5 update here once it is live and two sources describe it.</p>
</section>
<section class="sx" aria-labelledby="vid-h"><div class="sx-h"><h2 id="vid-h">Watch a Full Run</h2></div>
<p>Fridge hasn't made a One Block Horrors But Gun video yet, so here is a run from another creator, {esc(vch)}, that plays through the first ten nights without commentary and is a good way to see the pacing before you try it yourself.</p>
<div class="yt" data-id="{vid}" data-title="{esc(vtitle)}"><a href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noopener" aria-label="Play video: {esc(vtitle)}"><img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="YouTube thumbnail: {esc(vtitle)} by {esc(vch)}" loading="lazy" width="480" height="360"><span class="yt-play" aria-hidden="true"></span></a></div>
<p class="small">Video by {esc(vch)} on YouTube, embedded with YouTube's player. Not made by or affiliated with Roblox Guides.</p>
</section>
<section class="sx" aria-labelledby="more-h"><div class="sx-h"><h2 id="more-h">How We Checked This Wiki</h2></div>
<p>A fact only appears here when two independent sources agree. Prices, descriptions and sale status for the game passes come straight from Roblox's own listing, read on {CHECKED_HUMAN}. Diamond prices, class perks and badge goals are each backed by at least two guides, and where guides disagree we show the majority value or a dash. The game is under three weeks old, so plenty is still unknown.</p>
<p>We left some things out on purpose. Only one outlet publishes a ranked list of the classes, and the unofficial wiki that repeats it adds nothing new, so we describe each class by what it does instead of ranking it. Gun names such as the M134 Minigun and Devotion appear in just one guide. The one-time Robux prices some trackers list for pistols and rifles come from a single catalog snapshot. Nothing about bosses has been named by two sources. Want something specific? Start with the <a href="{GUNS}">guns</a>, <a href="{CLASSES}">classes</a>, <a href="{SHOP}">passes</a> or <a href="{MONSTERS}">monsters</a> pages, or see every game we cover on the <a href="games.html">Games page</a>. If you like survival games, our <a href="roblox-snipe-for-animals.html">Snipe For Animals hub</a> works the same way.</p>
</section>
{_srcs_foot(["roblox", "wiki", "guidewiki", "aprasi", "9to5", "9to5c", "9to5b", "gsw", "gswb", "tw", "rbxbyte", "bloxnew", "rdb", "dor", "rovitals", "bloxodes", "bloxbunny", "vid_tb"])}
{_faq_sec("One Block Horrors But Gun FAQ", hub_faq())}
</div>"""


# ---------------- guns ----------------
def guns_rows():
    sp = pass_thumb("starter-pack", "Starter Pack (Gold Deagle and AKM)")
    return [
        ("Gold Deagle", "Starter Pack game pass", "199 Robux (pass)", "Given at the start of every match with the AKM and 64 Enchanted Golden Apples.", sp),
        ("AKM", "Starter Pack game pass", "199 Robux (pass)", "The pass's second gun, bought with the same 199 Robux.", sp),
        ("OP Gun (pass)", "OP Gun game pass", "999 Robux (pass)", "One shot kills any monster, ammo is full, and the gun is back after you respawn. It cost 499 until Nov 30.", pass_thumb("op-gun", "OP Gun pass")),
        ("Orbital Railgun", "Orbital Railgun game pass", "Off sale", "Calls down a strike from orbit every two minutes, wiping out monsters inside a 24-block radius.", pass_thumb("orbital-railgun", "Orbital Railgun pass")),
        ("Pistol", "Diamond shop, Guns tab", "4 diamonds", "The cheapest gun in the shop, and the one guides advise skipping if the block has already armed you.", thumb("gun", "Pistol", "#8fa3b5")),
        ("Rifle", "Diamond shop, Guns tab", "8 diamonds", "The second step of the Guns tab, at twice the Pistol's price.", thumb("gun", "Rifle", "#6fbf73")),
        ("Super Gun", "Diamond shop, Guns tab", "12 diamonds", "The third step of the Guns tab.", thumb("gun", "Super Gun", "#4f9be8")),
        ("OP Gun (shop)", "Diamond shop, Guns tab", "39 diamonds", "The most expensive gun in the Guns tab.", thumb("gun", "OP Gun shop version", "#ffb020")),
    ]


def guns_faq():
    return [
        ("How many guns are in One Block Horrors But Gun?", "More than 90, according to the official game description. We can only confirm eight names from two or more sources, so this list is not complete."),
        ("How do you get the Gold Deagle?", "It comes with the Starter Pack game pass, which costs 199 Robux and also gives you an AKM and 64 Enchanted Golden Apples at the start of every match."),
        ("What does the OP Gun do?", "The OP Gun pass kills any monster in one shot, starts with full ammo and returns after you respawn. It costs 999 Robux, up from 499 before November 30. A diamond-shop version also exists at 39 diamonds."),
        ("Which gun is the strongest?", "Nobody can say for sure yet. The developer has not published damage, fire rate or magazine sizes, and guide rankings are built on guesses. The most reliable advice is to test each gun you find and keep the one you hit with."),
        ("Where do you get guns for free?", "Break the one block and open gift chests. The loot pool contains the 90-plus guns, so you can find weapons without paying anything."),
    ]


def guns_body():
    rows = [f'<tr><th scope="row"><span class="sfa-nm">{th}<span>{esc(name)}</span></span></th><td>{esc(how)}</td><td>{esc(cost)}</td><td>{esc(note)}</td></tr>'
            for name, how, cost, note, th in guns_rows()]
    tbl = _table(["Gun", "How you get it", "Cost", "What we know"], rows, f"One Block Horrors But Gun guns confirmed by two or more sources (checked {CHECKED_HUMAN})")
    shop_rows = [f'<tr><th scope="row">{esc(n)}</th><td data-sort="{d}">{d}</td><td>{_robux_range(d)}</td></tr>' for n, d in SHOP_GUNS]
    shop = _table(["Shop gun", "Diamonds", "About this many Robux"], shop_rows, "Guns tab of the diamond shop, with the Robux value at the pack rates", sort=False)
    return f"""{_hero("One Block Horrors But Gun wiki", "One Block Horrors But Gun Guns: <b>Shop Prices &amp; Passes</b>", "Every gun that two or more sources confirm, with how you get it, what it costs in diamonds or Robux and what we still do not know.", "assets/obhbg/official-thumb-gold-deagle.webp")}
<div class="wrap hub-page sfa-page obh-page">
{_subnav(GUNS)}
<p class="lead">One Block Horrors But Gun advertises more than 90 guns, but the studio has not published a weapon list, damage numbers or a drop table, and the guides that exist name only a few. This page lists the eight guns we can confirm from at least two sources, grouped by where they come from: the starter and premium passes, the diamond shop and the block's own loot pool. Everything else stays off the page until it is verified, so you will not find invented stats here.</p>
<h2 id="list">All Confirmed One Block Horrors But Gun Guns</h2>
<p>Tap a column to sort. Pass icons are the official ones from Roblox; the other rows use a plain placeholder tile because Roblox publishes no per-gun artwork.</p>
{tbl}
<h2 id="how">How You Get Guns</h2>
<p>There are three routes, and the best players mix them. The first is free: keep breaking the one block and open every gift chest, because the loot pool holds the full set of more than 90 guns. The second is the diamond shop, opened with the B key, whose Guns tab sells four weapons. The third is Robux game passes, which hand you a premium gun at the start of every match. The block is the main route, so a shop gun is mostly a fallback for runs where the loot has not armed you.</p>
<h2 id="shop">Shop Guns and What They Cost</h2>
<p>The shop sells guns for diamonds, and diamonds cost real money at 3.6 to 4.95 Robux each depending on the pack. That makes the cheap guns surprisingly inexpensive in Robux terms and the top one a real purchase. Two guides agree on every price in the table below.</p>
{shop}
<p class="small">Robux values are our own arithmetic: the diamond price times the cheapest and dearest pack rates (about 3.57 and 4.95 Robux per diamond). Sources do not say whether a shop gun lasts one run or stays with you, so check the shop text before you pay.</p>
<h2 id="pass-guns">Guns That Come From Game Passes</h2>
<p>Four weapons come from passes, and each one works differently. The Starter Pack (199 Robux) is the cheapest and gives you two real guns, the Gold Deagle and the AKM, plus the apples. The OP Gun pass (999 Robux) is the strongest on paper, since it kills any monster in one shot and keeps full ammo, which is also why it is the priciest; the studio doubled its price on November 30. The Orbital Railgun pass was added on November 28 and was off sale on December 4. Browse every pass, with icons and prices, on the <a href="{SHOP}">passes and shop page</a>.</p>
<h2 id="pick">Picking a Gun When Nobody Has Published Stats</h2>
<p>With no official damage numbers, you need a simple test. Fire each new gun at a monster in daylight and note how often you land shots, how long reloading takes and how fast it empties. Keep the one you hit with most often as your main. Guides also suggest carrying two different types, for example the AKM as a rifle and the Gold Deagle as a sidearm, so you can switch when an empty magazine catches you out. Watch your ammo whenever you swap, because the OP Gun's full-ammo promise is listed as its own feature, which hints that other guns can run dry.</p>
<h2 id="unknown">What Is Not Confirmed</h2>
<ul>
<li><strong>Damage, fire rate and magazine size.</strong> No source gives repeatable numbers, so none appear here.</li>
<li><strong>Tier lists.</strong> The ranked gun lists we found describe generic weapon types rather than the game's real guns, so we did not use them.</li>
<li><strong>Single-source names.</strong> One guide mentions an AWP, an M134 Minigun and a Devotion LMG, and another reports an M4A1 at the Rifle's 8-diamond price. We could not match them to a second source, so they are not in the table. Two guides also mention an OP AWP pass; we could not find it on Roblox's pass list, where the one-shot pass is named OP Gun.</li>
<li><strong>One-time Robux prices for pistols and rifles.</strong> A single catalog snapshot lists them and nothing else backs it up.</li>
</ul>
<p>Next, compare the permanent perks of each <a href="{CLASSES}">class</a>, or see how the <a href="{MONSTERS}">monsters</a> you will face behave on Night 1. New here? Start with the <a href="{HUB}">hub</a> or the <a href="{GUIDE}">beginner guide</a>.</p>
{_srcs_foot(["roblox", "guidewiki", "wikishop", "aprasi", "wikiprog", "bloxnew", "rdb", "dor"])}
{_faq_sec("One Block Horrors But Gun Guns FAQ", guns_faq())}
</div>"""


# ---------------- classes ----------------
def classes_faq():
    c = counts()
    return [
        ("Which classes can you unlock?", f"Eight in total, from the Miner and Scout up to Big Guy, DrDonut and Wembu, with the Lumberjack, Trapper and Villager in between. Together they cost {c['class_total']:,} diamonds."),
        ("What is the cheapest class?", "The Miner, at 10 diamonds. It starts you with an iron pickaxe and later adds faster digging and a helmet lamp."),
        ("What is the most expensive class?", "Wembu, at 600 diamonds. It comes with a mace and a self-flying elytra, and its upgrades add head bonks, a stun and a finishing bonk."),
        ("How do you unlock classes?", "You pay diamonds in the lobby. There is no luck involved, and every class has a fixed price."),
        ("How do you earn diamonds?", "Unlock new Monster Journal entries, claim badges and finish runs. You can also buy diamond packs with Robux."),
        ("Which class should I buy first?", "The Miner is the cheapest, but the Scout gives more help for only 30 diamonds extra: 64 torches, faster running and a next-monster radar. Buy whichever you can afford first, then save for Big Guy or DrDonut."),
    ]


def classes_body():
    rows = []
    for n, d, s, tool, l1, l2, l3 in CLASS_ROWS:
        rows.append(f'<tr><th scope="row"><span class="sfa-nm">{thumb("class", n, STAR_COLOR[s])}<span>{esc(n)}</span></span></th><td data-sort="{d}">{d}</td><td data-sort="{s}"><span class="obh-star" style="--rar:{STAR_COLOR[s]}">{_star(s)}</span></td>'
                    f'<td>{esc(tool)}</td><td>{esc(l1)}</td><td>{esc(l2)}</td><td>{esc(l3)}</td></tr>')
    tbl = _table(["Class", "Diamonds", "Stars", "Starter tool", "Level 1", "Level 2", "Level 3"], rows, f"One Block Horrors But Gun classes with cost and upgrade perks (checked {CHECKED_HUMAN})")
    cum = 0
    path_rows = []
    for n, d, *_r in CLASS_ROWS:
        cum += d
        path_rows.append(f"<tr><td>{esc(n)}</td><td>{d}</td><td>{cum:,}</td></tr>")
    path_t = _table(["Class", "Cost", "Total spent so far"], path_rows, "Running diamond total, cheapest class first", sort=False)
    best_rows = [f"<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c_)}</td></tr>" for a, b, c_ in [
        ("Staying alive", "DrDonut", "Totems give you extra chances, and level 3 adds a safe-place switch"),
        ("Holding a doorway", "Big Guy", "A bigger shield, ten more hearts and a larger body soak hits for the squad"),
        ("Seeing threats early", "Scout", "Torches, speed and a radar for the next monster for just 40 diamonds"),
        ("Building a platform fast", "Lumberjack", "Ten times the logs and double chopping speed"),
        ("Playing aggressively", "Wembu", "Elytra and bonk attacks reward players who are already confident")]]
    best_t = _table(["If you want", "Look at", "Why"], best_rows, "Our read on the best class for each goal, based on the perks above", sort=False)
    total = counts()["class_total"]
    return f"""{_hero("One Block Horrors But Gun wiki", "One Block Horrors But Gun Classes: <b>Costs &amp; Perks</b>", "All eight classes with diamond cost, star rating, starter tool and every upgrade level, plus what to buy first.", "assets/obhbg/official-thumb-plank-bridge.webp")}
<div class="wrap hub-page sfa-page obh-page">
{_subnav(CLASSES)}
<p class="lead">Classes are the game's permanent unlocks. You buy each one in the lobby with diamonds, with no luck involved, and each brings a starter tool plus three upgrade levels of passive bonuses. There are eight, they range from 10 to 600 diamonds, and buying all of them costs {total:,} diamonds. Four guides agree on every price and perk in the table below, with two small gaps that we show as a dash or a note.</p>
<h2 id="list">All One Block Horrors But Gun Classes</h2>
<p>Tap a column to sort. Stars show the tier the guides use, from one to three. The tiles are our own placeholders, because the game publishes no class artwork, and the colours only mark the star tier.</p>
{tbl}
<p class="small">Two details differ between guides. The Villager's starter tool is listed as iron tools in one guide and as emeralds in another, so it is a dash here. DrDonut starts with totems, but the guides give different counts for the starting stack, so we only show what each upgrade level adds.</p>
<h2 id="order">What to Buy and When</h2>
<p>Diamonds come slowly at first, so the order matters. This table shows the running total if you bought the classes from cheapest to dearest. Most players will stop long before the end of it.</p>
{path_t}
<p>A sensible plan is to pick up the Miner or the Scout with the first badge rewards, because both cost very little. After that, save for either Big Guy (250) or DrDonut (400). Big Guy is the better pick if you often play in a squad and want to guard a doorway, while DrDonut suits anyone chasing the Three, Seven and Ten Nights badges, since totems and the safe-place switch keep long runs alive. Wembu, at 600, is the one to buy last: flying with an elytra near a void edge is a good way to waste an expensive class if you are not yet comfortable on the island.</p>
<h2 id="best">Which Class Fits Your Playstyle?</h2>
{best_t}
<p class="small">This is our own reading of the perks, not an official ranking. A published tier list puts DrDonut and Big Guy on top, which matches the table, but it is the only one we found, so we do not repeat its full ranking.</p>
<h2 id="diamonds">How to Earn Diamonds Without Paying</h2>
<ul>
<li><strong>Badges.</strong> All ten badges give diamonds. The one-star badges are quick wins on your first nights; see the <a href="{MONSTERS}#badges">badge list</a>.</li>
<li><strong>Monster Journal entries.</strong> Each new monster you meet unlocks an entry, and guides report that this pays out diamonds. There are 33 entries to collect.</li>
<li><strong>Finishing runs.</strong> Guides list finishing tough runs as a diamond source alongside badges and journal entries. The Ten Nights badge is the long-run goal.</li>
<li><strong>Robux packs.</strong> The Mountain pack is the cheapest per diamond; compare all four on the <a href="{SHOP}#packs">shop page</a>.</li>
</ul>
<p>The sources do not publish how many diamonds each badge or entry pays, so we will not guess. Check the lobby's Badges menu to see the reward before you chase one. Ready to play? The <a href="{GUIDE}">beginner guide</a> shows how to get through Night 1, and the <a href="{HUB}">hub</a> links everything else.</p>
{_srcs_foot(["9to5c", "wikiclass", "tw", "gsw", "9to5", "wikibadges", "roblox"])}
{_faq_sec("One Block Horrors But Gun Classes FAQ", classes_faq())}
</div>"""


# ---------------- passes and shop ----------------
def shop_faq():
    c = counts()
    return [
        ("How many game passes does One Block Horrors But Gun have?", f"Eleven exist on Roblox. Nine are on sale between 149 and 999 Robux, and the Orbital Railgun and Monster Morph were off sale on December 4, 2026."),
        ("How much is the OP Gun pass?", "999 Robux. It cost 499 until November 30, when the price doubled. It kills any monster in one shot, keeps full ammo and returns when you respawn."),
        ("What is the cheapest game pass?", "Night Vision, at 149 Robux. It lets you see in the dark, and you can switch it on from the options menu or with the N key."),
        ("How much do diamonds cost in Robux?", "There are four packs: 20 diamonds for 99 Robux, 100 for 400, 250 for 900 and 700 for 2,500. The biggest pack is cheapest per diamond, at about 3.57 Robux each, and the smallest costs about 4.95."),
        ("What is the best thing to buy with diamonds?", "Guides point to the 12-diamond Mega Torch, which stops monsters spawning within 32 blocks for everyone in the server. The one-life Grapple and OP Jetpack are the riskiest buys, because you lose them if you fall."),
        ("What does the Starter Pack include?", "A Gold Deagle, an AKM and 64 Enchanted Golden Apples at the start of every match, for 199 Robux."),
        ("Is the Jetpack pass worth it?", "It costs 599 Robux, refuels on the ground and comes with you every match. The diamond version costs 39 diamonds and is lost when you die, so it only makes sense if you plan to fly in many matches."),
    ]


def shop_body():
    c = counts()
    rows = []
    for name, slug, rb, added, what, note in PASSES:
        rbtxt = f"{rb}" if rb else "Off sale"
        rows.append(f'<tr><th scope="row"><span class="sfa-nm">{pass_thumb(slug, name)}<span>{esc(name)}</span></span></th><td data-sort="{rb or 0}">{rbtxt}</td>'
                    f'<td>{esc(what)}</td><td>{esc(added)}</td><td>{esc(note) or "—"}</td></tr>')
    pt = _table(["Game pass", "Robux", "What it does", "Added (2026)", "Notes"], rows, f"One Block Horrors But Gun game passes, from Roblox (checked {CHECKED_HUMAN})")
    pack_rows = []
    for n, d, r in PACKS:
        pack_rows.append(f'<tr><th scope="row">{esc(n)}</th><td data-sort="{d}">{d}</td><td data-sort="{r}">{r:,}</td><td data-sort="{r/d:.3f}">{r/d:.2f}</td></tr>')
    pk = _table(["Pack", "Diamonds", "Robux", "Robux per diamond"], pack_rows, "One Block Horrors But Gun diamond packs")
    mod_rows = [f'<tr><th scope="row"><span class="sfa-nm">{thumb("mod", n, "#4f9be8")}<span>{esc(n)}</span></span></th><td data-sort="{d}">{d}</td><td>{_robux_range(d)}</td><td>{esc(e)}</td></tr>' for n, d, e in MODS]
    mt = _table(["Mod", "Diamonds", "About this many Robux", "What it does"], mod_rows, "One Block Horrors But Gun diamond shop mods")
    return f"""{_hero("One Block Horrors But Gun wiki", "One Block Horrors But Gun Passes: <b>Mods &amp; Diamond Prices</b>", "Every game pass with its Robux price, the four diamond packs, and the seven shop mods, with advice on what is worth buying first.", "assets/obhbg/passes-collage.webp")}
<div class="wrap hub-page sfa-page obh-page">
{_subnav(SHOP)}
<p class="lead">One Block Horrors But Gun is free, but it sells three kinds of extras. Game passes are one-off Robux purchases that work in every match. Diamonds are the lobby currency, and you can earn them for free or buy packs. Diamonds spend on classes, shop guns and temporary mods. This page lists all of them with prices read from Roblox's own pass records on {CHECKED_HUMAN}. Nine passes are on sale and cost {c['pass_total']:,} Robux together, and the cheapest is 149.</p>
<h2 id="passes">All One Block Horrors But Gun Game Passes</h2>
<p>Tap a column to sort. The icons are the passes' own artwork from Roblox. A pass is bought once and applies to every match, which sets it apart from the diamond mods below that are used up.</p>
{pt}
<p class="small">Descriptions are condensed from each pass's Roblox description. The Orbital Railgun and Monster Morph were off sale on December 4, so you cannot buy them right now. Roblox shows only the creation date, so the Added column is the day each pass appeared.</p>
<h2 id="packs">Diamond Packs</h2>
<p>Diamonds buy classes, shop guns and mods. Four packs sell them for Robux, and the bigger the pack, the cheaper each diamond is.</p>
{pk}
<p>The 20-diamond pack costs about 4.95 Robux per diamond, while the 700-diamond pack drops that to about 3.57, a 28% saving. Buy the largest pack you can justify, because the small ones are the worst value. If you only need a Miner or Scout, remember that badges pay out diamonds for free, as covered on the <a href="{CLASSES}#diamonds">classes page</a>.</p>
<h2 id="mods">Diamond Shop Mods</h2>
<p>The shop's Mods tab sells seven consumables. The two marked 1 Life vanish the moment you die, so they are dangerous near the edge of your island.</p>
{mt}
<p class="small">Robux values are our own arithmetic from the diamond price at the cheapest and dearest pack rates. The shop also sells four <a href="{GUNS}#shop">guns</a>.</p>
<h2 id="order">What to Buy First</h2>
<ol class="steps">
<li><strong>Nothing, for one match.</strong> Play a few free runs so you know what actually kills you. Falling off the island is the usual culprit, and no purchase fixes that.</li>
<li><strong>Mega Torch (12 diamonds).</strong> It stops spawns within 32 blocks and protects the entire squad. Two guides name it the best-value mod.</li>
<li><strong>A cheap class.</strong> Unlock the Miner or Scout with badge diamonds. See the <a href="{CLASSES}">classes</a>.</li>
<li><strong>A Robux pass, if you want one.</strong> x2 Drops (199) improves the thing you do the most, which is breaking the block. The Starter Pack (199) gives you two guns every match. Night Vision (149) helps if dark nights are your problem.</li>
<li><strong>Movement and power last.</strong> The Jetpack, Grappling Hook and OP Gun passes cost the most, and they help most after you can already stay on the platform.</li>
</ol>
<p>The 1-life Grapple costs about 68 to 94 Robux of diamonds each time you fall, and the 1-life OP Jetpack about 139 to 193. If you want to fly in more than three or four matches, the 599-Robux Jetpack pass works out cheaper.</p>
<h2 id="unconfirmed">What Is Not Confirmed</h2>
<ul>
<li>A pass called <strong>OP AWP</strong> appears in two guides, but Roblox's pass list shows no such pass, so we left it out.</li>
<li>Catalog items such as a Gun Turret and a Diamond Sword show up in only one tracker, so they are not listed.</li>
<li>One tracker lists one-life Robux prices (for example 99 for a jetpack). We could not find a second source, so we show diamond prices only.</li>
</ul>
<p>Back to the <a href="{HUB}">One Block Horrors But Gun wiki</a>, or learn how to survive Night 1 in the <a href="{GUIDE}">beginner guide</a>.</p>
{_srcs_foot(["roblox", "wikishop", "aprasi", "bloxnew", "dor", "rdb", "wiki", "guidewiki"])}
{_faq_sec("One Block Horrors But Gun Passes FAQ", shop_faq())}
</div>"""


# ---------------- monsters and badges ----------------
def monsters_faq():
    return [
        ("How many monsters are in One Block Horrors But Gun?", "The Monster Journal has 33 entries. Public sources only name seven of them, all from Night 1, so this wiki lists those seven."),
        ("Which monsters appear on Night 1?", "Seven names are reported from the first night: the Goatman, The Mimicer, The Fallen, Shy Guy, Whispering Spirit, Cave Dweller and Fade Stalker."),
        ("What is the total number of badges?", "Ten. Four are one-star, two are two-star, two are three-star and two are four-star. Each pays out diamonds."),
        ("What is the hardest badge?", "Full Journal and Ten Nights are both rated four stars. Full Journal needs every monster in the game, and Ten Nights needs ten nights survived in a single match."),
        ("How do I get the First Encounter badge?", "Meet your first monster. Guides say it is often Shy Guy, so it usually arrives on Night 1."),
        ("Are there bosses in One Block Horrors But Gun?", "Guides say bosses show up later in the game, but none are named by two sources yet, so we have not listed any."),
        ("Can you play as a monster?", "Yes, with the Monster Morph game pass. It lets you be a monster at any time and offers five to choose from, but it was off sale on December 4, 2026."),
    ]


def monsters_body():
    n1 = [f'<tr><th scope="row"><span class="sfa-nm">{thumb("monster", n, "#c07cff")}<span>{esc(n)}</span></span></th><td>{i + 1}</td><td>{esc(d)}</td></tr>' for i, (n, d) in enumerate(NIGHT1)]
    nt = _table(["Monster", "Order listed", "What guides say"], n1, f"Night 1 monsters in One Block Horrors But Gun (checked {CHECKED_HUMAN})", sort=False)
    br = [f'<tr><th scope="row"><span class="sfa-nm">{thumb("badge", n, STAR_COLOR[s])}<span>{esc(n)}</span></span></th><td data-sort="{s}"><span class="obh-star" style="--rar:{STAR_COLOR[s]}">{_star(s)}</span></td><td>{esc(g)}</td><td>{esc(grp)}</td></tr>' for n, s, g, grp in BADGES]
    bt = _table(["Badge", "Stars", "Goal", "Type"], br, f"All ten One Block Horrors But Gun badges (checked {CHECKED_HUMAN})")
    return f"""{_hero("One Block Horrors But Gun wiki", "One Block Horrors But Gun Monsters &amp; <b>Badges List</b>", "The seven Night 1 monsters guides name, how many are in the journal, and all ten badges with star ratings and goals.", "assets/obhbg/official-thumb-tall-horrors.webp")}
<div class="wrap hub-page sfa-page obh-page">
{_subnav(MONSTERS)}
<p class="lead">The Monster Journal fills in as you meet each creature, and it holds 33 entries in all. Only seven are named in public guides, every one of them from the first night, so that is what this page covers in detail. The rest of the page is a full list of the ten badges, which are the easiest source of free diamonds in the game and the reason most players start tracking monsters in the first place.</p>
<h2 id="night1">Night 1 Monsters</h2>
<p>Night falls about 35 seconds after you land, and these are the monsters guides say can show up during the roughly three-minute first night. The order is the one guides give, which is roughly the order you meet them. Each one unlocks a journal entry the first time you meet it.</p>
{nt}
<p class="small">The tiles are our own placeholders. The game does not publish monster art, so we do not show any. Health, damage and weakness values are not published by any source, so none appear here.</p>
<h2 id="journal">The Monster Journal</h2>
<p>The journal is a checklist of 33 creatures. Entries unlock the first time you meet a monster, and guides say each new entry pays out diamonds. Five entries earn Monster Spotter, 15 earn Monster Scholar and all 33 earn Full Journal. A giant encounter has its own badge. Seven of the 33 can appear on Night 1, so you have about a fifth of the book after a single run, and the rest wait on later nights. The fastest way to fill it is to survive longer, not to chase individual monsters.</p>
<h2 id="badges">All Ten Badges</h2>
<p>Tap a column to sort. Stars are the difficulty rating the guides use. Every badge pays out diamonds. The reward sizes are not published, so check the lobby's Badges menu for the exact amount.</p>
{bt}
<h2 id="route">A Sensible Route Through the Badges</h2>
<ol class="steps">
<li><strong>Night 1: the one-star quartet.</strong> First Encounter, First Night and First Blood arrive naturally if you survive to dawn and kill something. Monster Spotter needs five different monsters, which Night 1's seven can supply.</li>
<li><strong>Next few runs: Three Nights.</strong> Surviving three nights in a single match needs a plank ring and steady ammo. The <a href="{GUIDE}">beginner guide</a> covers both.</li>
<li><strong>Mid game: Monster Scholar and Giant Sighting.</strong> Fifteen different monsters means surviving past the first night, and Giant Sighting needs a giant to turn up.</li>
<li><strong>Late: Seven Nights, Ten Nights and Full Journal.</strong> These three are the four-star and three-star goals, and they ask for the longest runs in the game. Squad play and a class like <a href="{CLASSES}">DrDonut or Big Guy</a> help.</li>
</ol>
<h2 id="morph">Playing as a Monster</h2>
<p>The Monster Morph game pass flips the roles and lets you play as a monster, with five to choose from. It was off sale on December 4, 2026, so it cannot be bought for now. Check the <a href="{SHOP}">passes page</a> for its current status.</p>
<h2 id="unknown">What Is Not Confirmed</h2>
<ul>
<li><strong>The other 26 monsters.</strong> No two sources name them, so they are not listed.</li>
<li><strong>Bosses.</strong> Guides mention them only as something that arrives later. No boss has a name from two sources.</li>
<li><strong>Threat tier lists.</strong> The ranked monster lists we found describe invented monster types, not the game's real ones, so we ignored them.</li>
<li><strong>Diamond amounts</strong> for each badge or journal entry.</li>
</ul>
<p>Next, see what to <a href="{GUNS}">shoot them with</a> or return to the <a href="{HUB}">wiki home</a>.</p>
{_srcs_foot(["aprasi", "wikijournal", "wikibadges", "9to5b", "gswb", "rbxbyte", "dor", "wiki"])}
{_faq_sec("One Block Horrors But Gun Monsters &amp; Badges FAQ", monsters_faq())}
</div>"""


CSS = r"""
/* ===== One Block Horrors But Gun hub ===== */
.obh-star{color:var(--rar,#ffb020);font-weight:600;letter-spacing:2px;white-space:nowrap}
.obh-page .sfa-th-real img{object-fit:contain}
"""


def write_pages(page, write, BASE, ORG, PERSON):
    c = counts()
    crumbs = [("Home", "index.html"), ("Games", "games.html"), (GAME_NAME, HUB)]
    paths = []
    t = "One Block Horrors But Gun Wiki: Guns, Classes & Guide"
    d = f"One Block Horrors But Gun game wiki: {c['classes']} classes, {c['badges']} badges, {c['passes']} game passes, shop prices, Night 1 monsters, guns and a beginner guide. Start here."
    _check(t, d, HUB)
    vid, vtitle, vch, vdate = VIDEO
    og = "assets/obhbg/official-thumb-gold-deagle.webp"
    pages = [(GUNS, "Guns"), (CLASSES, "Classes"), (SHOP, "Passes & shop"), (MONSTERS, "Monsters & badges"), (GUIDE, "Beginner guide")]
    ld = [
        {"@context": "https://schema.org", "@type": "CollectionPage", "name": t, "description": d, "url": BASE + HUB, "datePublished": CHECKED,
         "dateModified": CHECKED, "author": PERSON, "publisher": ORG, "about": _game_ld(), "primaryImageOfPage": BASE + og},
        dict({"@context": "https://schema.org"}, **_game_ld(), image=BASE + og, description="A Roblox survival shooter by Sillymine Studios: break one regenerating block for guns, then hold your island against monsters each night."),
        {"@context": "https://schema.org", "@type": "ItemList", "name": "One Block Horrors But Gun wiki pages", "numberOfItems": len(pages), "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "url": BASE + p} for i, (p, n) in enumerate(pages)]},
        {"@context": "https://schema.org", "@type": "VideoObject", "name": vtitle, "description": f"One Block Horrors But Gun gameplay by {vch}, Nights 1 to 10.",
         "thumbnailUrl": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg", "uploadDate": vdate, "embedUrl": f"https://www.youtube.com/embed/{vid}", "contentUrl": f"https://www.youtube.com/watch?v={vid}"},
        _faq_ld(hub_faq()),
    ]
    write(HUB, page(HUB, t, d, crumbs, hub_body(), active=HUB, og_type="website", image=BASE + _ver(og),
                    image_alt="Official One Block Horrors But Gun artwork of a player holding a Gold Deagle in front of a tall monster", ld=ld).replace("<body>", '<body class="home sfa">', 1))
    paths.append(HUB)
    specs = [
        (GUNS, "One Block Horrors But Gun Guns List & Shop Prices",
         "All One Block Horrors But Gun guns confirmed by two or more sources, with shop prices in diamonds, pass guns and what is still unknown. Compare the list.",
         guns_body(), "Guns", "assets/obhbg/official-thumb-gold-deagle.webp", "Official One Block Horrors But Gun artwork of a Gold Deagle",
         "One Block Horrors But Gun guns", [(g[0], "") for g in guns_rows()], guns_faq()),
        (CLASSES, "One Block Horrors But Gun Classes: Costs & Perks",
         "All 8 One Block Horrors But Gun classes with diamond cost, stars, starter tool and upgrade levels, plus what to buy first and how to earn diamonds. See it all.",
         classes_body(), "Classes", "assets/obhbg/official-thumb-plank-bridge.webp", "Official One Block Horrors But Gun artwork of a plank bridge",
         "One Block Horrors But Gun classes", [(x[0], "") for x in CLASS_ROWS], classes_faq()),
        (SHOP, "One Block Horrors But Gun Passes, Mods & Diamond Prices",
         "Every One Block Horrors But Gun game pass with Robux prices, the four diamond packs and seven shop mods, plus what is worth buying first. Check the prices.",
         shop_body(), "Passes & shop", "assets/obhbg/passes-collage.webp", "Collage of the official One Block Horrors But Gun game pass icons",
         "One Block Horrors But Gun game passes", [(p[0], "") for p in PASSES], shop_faq()),
        (MONSTERS, "One Block Horrors But Gun Monsters & Badges List",
         "The seven Night 1 monsters named in One Block Horrors But Gun, the 33-entry journal and all 10 badges with star ratings and goals. Plan your route here.",
         monsters_body(), "Monsters & badges", "assets/obhbg/official-thumb-tall-horrors.webp", "Official One Block Horrors But Gun artwork of two tall monsters",
         "One Block Horrors But Gun badges", [(b[0], "") for b in BADGES], monsters_faq()),
    ]
    for path, t, d, body, crumb, img, alt, lname, items, faq in specs:
        _check(t, d, path)
        ld = [_article(BASE, path, t, d, img, PERSON, ORG),
              {"@context": "https://schema.org", "@type": "ItemList", "name": lname, "numberOfItems": len(items),
               "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n} for i, (n, _) in enumerate(items)]},
              _faq_ld(faq)]
        h = page(path, t, d, crumbs + [(crumb, path)], body, active=HUB, og_type="article", image=BASE + _ver(img), image_alt=alt, ld=ld)
        write(path, h.replace("<body>", '<body class="home sfa">', 1))
        paths.append(path)
    for p in paths:
        print("obhbg", p)
    return paths, CHECKED
