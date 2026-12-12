"""Road to Area 51 game wiki (December 12, 2026): overview hub, classes, game passes and bosses pages.

The codes page and the beginner guide live in _build/g/ (d20, d21) so they flow through the normal guide pipeline.
Every fact shown needs two sources. Where sources disagree, the majority value is shown with a note; otherwise the item
is left out and listed in the research notes. Passes, badges, creation date, player limit and live stats were read from
the Roblox APIs on December 12, 2026. Images are the official Road to Area 51 thumbnails, pass icons and badge icons
downloaded from Roblox's thumbnail API.
"""
import os, html, hashlib
import hubkit as HK

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKED = "2026-12-12"
CHECKED_HUMAN = "December 12, 2026"
MOD_TZ = "2026-12-12T09:30:00-05:00"
HUB = "roblox-road-to-area-51.html"
GUIDE = "road-to-area-51-guide.html"
CODES = "road-to-area-51-codes.html"
CLASSES = "road-to-area-51-classes.html"
PASSES = "road-to-area-51-game-passes.html"
BOSSES = "road-to-area-51-bosses.html"
GAME = "Road to Area 51"
GAME_URL = "https://www.roblox.com/games/115862955981341/Road-to-Area-51"
A = "assets/area51/"

SRC = {
    "roblox": ("Road to Area 51 on Roblox (official game page; game, pass and badge data read from the Roblox APIs on December 12, 2026)", GAME_URL),
    "ath_start": ("AllThingsHow: Road to Area 51 starter guide, crash site to the Ironback (December 8, 2026)", "https://allthings.how/road-to-area-51-starter-guide-crash-site-to-the-ironback/"),
    "ath_classes": ("AllThingsHow: Road to Area 51 classes and vehicles (December 10, 2026)", "https://allthings.how/road-to-area-51-classes-and-vehicles-every-stamp-price-and-truck-stat/"),
    "cave": ("CaveCasualties: Road to Area 51 wiki (December 10, 2026)", "https://cavecasualties.org/road-to-area-51/"),
    "cave_classes": ("CaveCasualties: Road to Area 51 classes and Stamps prices (December 10, 2026)", "https://cavecasualties.org/road-to-area-51/classes/"),
    "nine5": ("9to5Gaming: Road to Area 51 beginner's guide (December 11, 2026)", "https://9to5gaming.com/road-to-area-51-beginners-guide/"),
    "nine5_en": ("9to5Gaming: Road to Area 51 enemies (December 11, 2026)", "https://9to5gaming.com/road-to-area-51-enemies/"),
    "bloxron": ("Bloxron: Road to Area 51 wiki (December 9, 2026)", "https://bloxron.com/road-to-area-51"),
    "bloxgamer": ("Bloxgamer: Road to Area 51 beginner guide (December 12, 2026)", "https://bloxgamer.com/guides/road-to-area-51-beginner-guide-truck-fuel-loot-stamps-and-classes/"),
    "bloxradar": ("BloxRadar: Road to Area 51 codes and player count (December 12, 2026)", "https://bloxradar.app/g/road-to-area-51-10776816185"),
    "newtoplay": ("NewToPlay: Road to Area 51 (December 12, 2026)", "https://newtoplay.com/games/road-to-area-51"),
    "org_boss": ("roadtoarea51.org: Road to Area 51 bosses (December 9, 2026)", "https://roadtoarea51.org/wiki/bosses/"),
    "org_pass": ("roadtoarea51.org: Road to Area 51 game passes (December 9, 2026)", "https://roadtoarea51.org/game-pass/"),
    "w_boss": ("road-toarea51.wiki: Bosses, crew rescues and badges (December 7, 2026)", "https://road-toarea51.wiki/bosses-and-badges"),
    "wiki_gp": ("roadtoarea-51.wiki: Game passes guide (December 6, 2026)", "https://roadtoarea-51.wiki/players/gamepasses/"),
    "wikisite": ("roadtoarea51.site: Road to Area 51 wiki (December 6, 2026)", "https://www.roadtoarea51.site/"),
    "den": ("Roblox Den: Road to Area 51 codes (December 12, 2026)", "https://robloxden.com/game-codes/road-to-area-51"),
    "gamesgg": ("games.gg: Road to Area 51 codes (December 12, 2026)", "https://games.gg/roblox/guides/road-to-area-51-codes/"),
    "pgg_tier": ("Pro Game Guides: Road to Area 51 class tier list (December 10, 2026)", "https://progameguides.com/roblox/road-to-area-51-class-tier-list/"),
}

# name, price text, price number (None = not bought), perks in our words
CLASS_ROWS = [
    ("Survivor", "Free", 0, "The default for everyone. No special perk."),
    ("Medic", "75", 75, "Teammates are revived and healed in half the time. You start with 2 first aid kits."),
    ("Mechanic", "75", 75, "Workbench upgrades cost 25% less, and every run begins with 25 extra scrap."),
    ("Scavenger", "175", 175, "You can see loot through walls. Comes with a crowbar and a Hiking Pack that adds 5 backpack slots."),
    ("Firebug", "175", 175, "Three Molotovs that slowly refill. Fire spreads between enemies and burns twice as hard."),
    ("Hustler", "250", 250, "Loot sells for 1.5x at the trading post, and you get $100 at the start of each run."),
    ("Trucker", "250", 250, "The truck burns 30% less fuel while you ride, goes 10% faster with you driving, and you get a free gas can each run."),
    ("Sharpshooter", "250", 250, "Headshots hit 25% harder. A steady scope and a Scout Rifle with a 4x scope come with the class."),
    ("Tinfoil", "250", 250, "Finds alien tech you can sell, shows aliens through walls and cuts the damage they deal by 25%."),
    ("Vampire", "375", 375, "Landing hits heals you and you move faster at night, but sunlight burns. Starts with a cane."),
    ("Juggernaut", "500", 500, "Helmet and plates halve incoming damage and block knockback, at the cost of moving 10% slower."),
    ("Lazarus", "500", 500, "Once per run you get back up on your own, and a shockwave goes off when you do."),
    ("Grey", "Beat Area 51", None, "Not for sale. Aliens leave you alone until you strike first, and you can see in the dark."),
]
PASS_ROWS = [
    # name, slug, price, status, what it does (our words)
    ("Big Backpack", "big-backpack", "79", "On sale", "Adds 5 more slots to your backpack on every run, on top of whatever pack you already wear."),
    ("Shotgun", "shotgun", "99", "On sale", "You begin each run armed with a pump shotgun and 24 shells."),
    ("Supply Pass", "supply-pass", "149", "On sale", "Every run starts with $200 extra, a first aid kit, a gas can and some pistol ammo."),
    ("Pro Pack", "pro-pack", "199", "On sale", "The big starter bundle: $500 extra, a pump shotgun with 32 shells, 2 first aid kits, 2 gas cans and spare ammo."),
    ("2x Money", "2x-money", "249", "On sale", "You earn double cash on every run."),
    ("2x Health", "2x-health", "299", "On sale", "Your maximum health is doubled on every run."),
    ("VIP", "vip", "399", "On sale", "A golden look for your name, truck, trailer, flag and starter gear, and every run pays 10% more Stamps."),
    ("Limited Tank", "limited-tank", "—", "Not for sale", "The Ironclad: a missile tank truck with its own gunner seat and tank trailer. Only 100 were ever offered."),
]
BADGES = [
    ("Hit the Road", "hit-the-road", "Climb onto the truck to start a run."),
    ("Made It Out", "made-it-out", "Reach Area 51 and escape alive."),
]
GIANTS = ["The Stiltwalker", "The Lamplighter", "The Grinning Man", "The Sand Worm", "Patient Zero"]


def esc(s):
    return html.escape(str(s), quote=True)


def _ver(rel):
    fp = os.path.join(HERE, "..", rel)
    try:
        return rel + "?v=" + hashlib.md5(open(fp, "rb").read()).hexdigest()[:8]
    except OSError:
        return rel


def _check(t, d, p):
    if len(t) > 60 or not (140 <= len(d) <= 160):
        raise SystemExit(f"area51 SEO {p}: T{len(t)} D{len(d)}")


def _src_list(keys):
    return '<ul class="small">' + "".join(f'<li><a href="{SRC[k][1]}" rel="noopener" target="_blank">{esc(SRC[k][0])}</a></li>' for k in keys) + "</ul>"


def _faq_html(faq):
    return "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)


def _faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def _game_ld():
    return {"@type": "VideoGame", "name": GAME, "gamePlatform": "Roblox", "url": GAME_URL,
            "author": {"@type": "Organization", "name": "Road to Area 51 group"}}


def _article(BASE, path, headline, desc, image, PERSON, ORG):
    return {"@context": "https://schema.org", "@type": "Article", "headline": headline, "description": desc,
            "image": [BASE + image], "datePublished": MOD_TZ, "dateModified": MOD_TZ, "author": PERSON, "publisher": ORG,
            "mainEntityOfPage": {"@type": "WebPage", "@id": BASE + path}, "about": _game_ld()}


def _img(rel, alt, w, h, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{esc(_ver(rel))}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async">'


def _hero(kicker, h1, lede, bg, links=None):
    return HK.hero(kicker, h1, lede, bg, links or [], CHECKED, CHECKED_HUMAN)


def _subnav(active):
    items = [(HUB, "Overview"), (GUIDE, "Beginner guide"), (CODES, "Codes"), (CLASSES, "Classes"), (PASSES, "Game passes"), (BOSSES, "Bosses")]
    return HK.subnav(items, active, "Road to Area 51 pages")


def _paid_total():
    return sum(r[2] for r in CLASS_ROWS if r[2])


# ---------------- hub ----------------
def hub_faq():
    return [
        ("What is Road to Area 51 on Roblox?", "A free co-op survival game from the Road to Area 51 group, created on November 15, 2026. Up to four players share one flatbed truck and drive 51 miles from farm towns into an alien desert, trying to break into Area 51 and end the invasion."),
        ("How many players can play Road to Area 51 together?", "Up to four players ride in one truck. A server holds up to 50 players in total, according to Roblox's game data."),
        ("Is Road to Area 51 free to play?", "Yes. The full run is free. Seven optional game passes cost between 79 and 399 Robux, and none is needed to finish a run."),
        ("How many classes are in Road to Area 51?", "Thirteen in all. Survivor is free, eleven more cost between 75 and 500 Stamps, and Grey is a reward for clearing the game."),
        ("What are the working Road to Area 51 codes?", "Eight codes were working on December 12, 2026: OGFLAG, LAUNCH30, MORESTAMPS, 5KLIKES, 7500likes, 10KLIKES, 15KLIKES and 20KLIKES. Open our codes page for the rewards and how to redeem them."),
        ("What is the final boss in Road to Area 51?", "The Overseer waits inside Area 51 at the end of the road. You must knock out the base's three power relays first, and beating the Overseer and escaping earns the Made It Out badge."),
    ]


def hub_body():
    cats = [
        (GUIDE, "Beginner guide", "Fuel, scrap, first run", "official-thumb-3", "Official Road to Area 51 artwork of a truck with a bed gun firing at zombies"),
        (CODES, "Codes", "8 working codes", "official-thumb-4", "Official Road to Area 51 artwork of a cartoon green alien peeking over a fence"),
        (CLASSES, "Classes", "13 classes, Stamp prices", "official-thumb-1", "Official Road to Area 51 artwork looking out of a truck cab at a giant spider-like creature"),
        (PASSES, "Game passes", "7 on sale, Robux prices", "official-thumb-5", "Official Road to Area 51 artwork of a giant alien chasing a flatbed truck"),
        (BOSSES, "Bosses", "Giants and the Overseer", "official-thumb-2", "Official Road to Area 51 artwork of a huge smiling giant towering over a truck in a storm"),
    ]
    cards = "".join(
        f'<article class="hc"><div class="hc-m" aria-hidden="true">{_img(A + im + ".webp", alt, 768, 432)}</div>'
        f'<div class="hc-b"><div class="hc-k"><span>{esc(sub)}</span></div><h3><a href="{h}">{esc(t)}</a></h3></div></article>'
        for h, t, sub, im, alt in cats)
    facts = [
        ("Creator", "Road to Area 51 group on Roblox"),
        ("Created", "November 15, 2026"),
        ("Route", "51 miles, from farm towns to the alien desert"),
        ("Crew size", "Up to 4 players per truck"),
        ("Server size", "Up to 50 players"),
        ("Cost", "Free, with 7 optional Robux passes"),
        ("Badges", "2: Hit the Road and Made It Out"),
    ]
    frows = "".join(f'<tr><th scope="row">{esc(k)}</th><td>{esc(v)}</td></tr>' for k, v in facts)
    lede = ("Everything we can confirm about the Roblox alien-highway survival game: working codes, all 13 classes with Stamp prices, "
            "game passes, bosses and a first-run guide, each fact checked against two sources.")
    links = [(GUIDE, "Beginner guide"), (CODES, "Codes"), (CLASSES, "Classes"), (PASSES, "Game passes"), (BOSSES, "Bosses"), (GAME_URL, "Play on Roblox", True)]
    return f"""{_hero("Roblox game wiki · Road to Area 51", "Road to Area 51 <b>Wiki</b>", lede, A + "official-thumb-5.webp", links)}
<div class="wrap hub-page a51-page">
{_subnav(HUB)}
{HK.stats([("13", "classes"), ("8", "working codes"), ("7", "passes on sale"), ("4", "players per truck"), ("2", "badges")])}
<section class="sx" aria-labelledby="about-a51"><div class="sx-h"><h2 id="about-a51">What Is Road to Area 51?</h2></div>
<p>Road to Area 51 is a free Roblox survival game that went live on November 15, 2026. A crew of up to four climbs onto an old flatbed truck and drives 51 miles of open road, starting in quiet farm towns and ending in the desert outside the secret base. Along the way you keep the tank full, build upgrades, search houses and cars for things to sell, and fend off zombies, aliens and giant monsters by day and by night. Several outlets compare it to Dead Rails, because the whole crew moves together and the journey itself is the challenge.</p>
<p>It took off quickly. When we read Roblox's public numbers on the morning of December 12, more than 100,000 people were playing at once and the game had passed 36 million visits, which put it among the top few games on both the Up-and-Coming and Top Trending lists. Bloxgamer's daily peaks went from 8,647 players on December 4 to 89,151 on December 11, and BloxRadar's numbers show the same steep climb, so this wiki is built for a lot of brand-new players.</p>
{_img(A + "official-thumb-5.webp", "Official Road to Area 51 artwork: a giant grey alien chasing a flatbed truck across a desert highway", 768, 432, "a51-wide")}
<p class="small">Official game artwork © Road to Area 51 group, from the game's Roblox page.</p>
</section>
<section class="sx" aria-labelledby="cats-h"><div class="sx-h"><h2 id="cats-h">Browse the Road to Area 51 Wiki</h2></div>
<div class="hgrid">{cards}</div></section>
<section class="sx" aria-labelledby="start-h"><div class="sx-h"><h2 id="start-h">Beginner's Path: Your First Run</h2></div>
<ol class="steps">
<li><strong>Redeem the codes.</strong> The <a href="{CODES}">codes page</a> has 8 working codes, which add up to about 350 free Stamps and an OG Flag.</li>
<li><strong>Spend your first Stamps on a class.</strong> Medic and Mechanic both cost 75. See the <a href="{CLASSES}">classes page</a> to compare all 13.</li>
<li><strong>Fuel up and build the Bed Gun.</strong> At the crash site, fill the tank and spend 20 scrap at the workbench before driving off.</li>
<li><strong>Watch the fuel gauge.</strong> Gas cans, bodies, siphoned cars and town pumps all refill the tank, and an empty tank stops the truck cold.</li>
<li><strong>Sell loot at the first safe zone.</strong> Most guides call it Elder Creek. Sell, refuel and restock before heading deeper.</li>
<li><strong>Save enough ammo for the base.</strong> The Overseer is the last fight, and the <a href="{BOSSES}">bosses page</a> explains what we know about it.</li>
</ol>
<p>The full walkthrough, with a table of truck upgrades and fuel sources, is in our <a href="{GUIDE}">Road to Area 51 beginner guide</a>.</p>
</section>
<section class="sx" aria-labelledby="facts-h"><div class="sx-h"><h2 id="facts-h">Road to Area 51 at a Glance</h2></div>
<div class="table-wrap"><table class="a51-table"><caption>Road to Area 51 quick facts (checked {CHECKED_HUMAN})</caption><tbody>{frows}</tbody></table></div>
<p class="small">The creation date, crew size, server size and badge list come from Roblox's own game data and match the CaveCasualties and NewToPlay pages. Pass prices come from Roblox and are confirmed by NewToPlay and two fan wikis.</p>
</section>
<section class="sx" aria-labelledby="loop-h"><div class="sx-h"><h2 id="loop-h">How Progress Works</h2></div>
<p>There are three kinds of money, and only one of them carries over between runs. <strong>Cash</strong> comes from selling loot and pays for fuel, guns and ammo in towns. <strong>Scrap</strong> comes from salvaging metal and fights, and it pays for upgrades at the truck workbench. Both reset at the end of a run. <strong>Stamps</strong> are the lasting currency: you earn them from codes, the daily login streak and finished runs, and you spend them in the lobby on classes. Stamps can also be bought with Robux, and the VIP pass adds 10% more per run.</p>
<p>That split is why the first thing to do in a new account is redeem codes and buy a class. It gives every future run a built-in advantage that does not disappear when your truck explodes.</p>
</section>
<section class="sx" aria-labelledby="upd-h"><div class="sx-h"><h2 id="upd-h">Updates and Events</h2></div>
<p>The developers do not publish a public changelog, so this list is built from Roblox's own event listings and game records. Times are Eastern.</p>
<div class="table-wrap"><table class="a51-table"><caption>Road to Area 51 timeline</caption><thead><tr><th scope="col">Date</th><th scope="col">What happened</th></tr></thead><tbody>
<tr><td>November 15, 2026</td><td>The developer group publishes the game on Roblox.</td></tr>
<tr><td>December 6, 2026</td><td>The "Area51 Release Patch 1" event begins on the game page (4:00 PM) and runs until December 13 at 4:00 PM.</td></tr>
<tr><td>December 12, 2026</td><td>A mystery event named "???" is scheduled to start at 5:00 PM and run until December 19. Nothing about its content has been announced, so we will add details once they are live.</td></tr>
</tbody></table></div>
</section>
<section class="sx" aria-labelledby="more-h"><div class="sx-h"><h2 id="more-h">How We Checked This Wiki</h2></div>
<p>Road to Area 51 is only weeks old and fans have already built several wikis, but they copy each other and sometimes disagree. We publish a fact only when two sources agree. Where a number differs, we use the version most sources give and say so, and where we could not find that agreement, we left the item out. Look for the "What's confirmed and what isn't" box on the guide and codes pages for the full list of things we skipped.</p>
<p>Want a similar game wiki? Browse them all on the <a href="games.html">Games page</a>, or try <a href="roblox-snipe-for-animals.html">Snipe For Animals</a>, another December trending game.</p>
</section>
<section class="sx" aria-labelledby="src-h"><div class="sx-h"><h2 id="src-h">Sources</h2></div>
{_src_list(["roblox", "cave", "cave_classes", "ath_start", "ath_classes", "nine5", "nine5_en", "bloxron", "bloxgamer", "bloxradar", "newtoplay", "org_boss", "w_boss", "den", "gamesgg"])}
<p class="small">Images: official Road to Area 51 thumbnails, game pass icons and badge icons © Road to Area 51 group, downloaded from Roblox. Roblox Guides is not affiliated with the Road to Area 51 group or Roblox Corporation.</p>
</section>
<section class="faq sx" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">Road to Area 51 FAQ</h2>{_faq_html(hub_faq())}</section>
</div>"""


# ---------------- classes ----------------
def classes_faq():
    return [
        ("How many classes are in Road to Area 51?", "Thirteen. One is free, eleven are bought with 75 to 500 Stamps each, and the last, Grey, is earned by finishing the game."),
        ("What is the cheapest class in Road to Area 51?", "Medic and Mechanic cost 75 Stamps each. Survivor is free, but it has no perk."),
        ("How do you unlock the Grey class?", "Beat Area 51 by defeating the Overseer and escaping alive. Grey cannot be bought with Stamps."),
        ("Which class should you buy first?", "Medic if you play with friends who go down a lot, and Mechanic if scrap is holding your truck back. Both cost 75 Stamps."),
        ("How much does every class cost together?", f"Buying all eleven paid classes costs {_paid_total():,} Stamps."),
    ]


def classes_body():
    rows = []
    for n, price, num, perk in CLASS_ROWS:
        sv = num if num is not None else 9999
        rows.append(f'<tr><th scope="row">{esc(n)}</th><td data-sort="{sv}">{esc(price)}{" Stamps" if num else ""}</td><td>{esc(perk)}</td></tr>')
    th = "".join(f'<th scope="col"><button type="button">{h}</button></th>' for h in ["Class", "Price", "What you get"])
    tbl = (f'<div class="table-wrap"><table class="wiki-sort a51-table"><caption>All 13 Road to Area 51 classes (checked {CHECKED_HUMAN})</caption>'
           f'<thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>')
    lede = "All 13 classes with their Stamp prices and perks, what to buy first, and how to unlock the free Grey class."
    return f"""{_hero("Road to Area 51 game wiki · Classes", "Road to Area 51 <b>Classes</b>", lede, A + "official-thumb-1.webp", [(HUB, "Wiki home"), (CODES, "Codes"), (GUIDE, "Beginner guide")])}
<div class="wrap hub-page a51-page">
{_subnav(CLASSES)}
{HK.stats([("13", "classes"), ("75", "cheapest paid price"), ("500", "most expensive"), (f"{_paid_total():,}", "to buy every paid class")])}
<section class="sx" aria-labelledby="all-h"><div class="sx-h"><h2 id="all-h">All Road to Area 51 Classes</h2></div>
<p>A class is a loadout you choose in the lobby before a run. It gives you a starting item or two and a passive perk that lasts the whole drive. You buy classes with Stamps, and once bought they stay unlocked, so you can switch between any you own before each run. Tap a column heading to sort.</p>
{tbl}
<p class="small">Prices and perks match the AllThingsHow and CaveCasualties lists, which read them from the in-game lobby shop. The perks are described here in our own words.</p>
</section>
<section class="sx" aria-labelledby="first-h"><div class="sx-h"><h2 id="first-h">Which Class Should You Buy First?</h2></div>
<p>This is our own reading of the perks, not an official ranking. The free codes on our <a href="{CODES}">codes page</a> add up to roughly 350 Stamps, so most new players can afford several cheap classes right away.</p>
<ul>
<li><strong>Playing with a crew of three or four:</strong> start with Medic. When one player goes down, faster revives keep the run alive. Add Mechanic later so the whole truck gets cheaper upgrades.</li>
<li><strong>Driving a lot:</strong> Trucker is the first 250 Stamp class to save for. Less fuel use and a free gas can every run remove the most common reason for a failed trip.</li>
<li><strong>Playing alone:</strong> nobody can revive you, so Juggernaut or Lazarus are the long-term goals, with Scavenger as a cheap step along the way because it helps you loot quickly.</li>
<li><strong>Short on cash in town:</strong> Hustler sells loot at 1.5x, so give your best finds to the Hustler.</li>
<li><strong>Heading to the base:</strong> Tinfoil and Sharpshooter make alien fights easier, since you can see enemies through walls or pick them off at range.</li>
</ul>
</section>
<section class="sx" aria-labelledby="stamps-h"><div class="sx-h"><h2 id="stamps-h">How to Get Stamps</h2></div>
<ul>
<li><strong>Codes:</strong> start with the free ones on our <a href="{CODES}">codes page</a>.</li>
<li><strong>Daily login streak:</strong> claim the reward in the lobby each day.</li>
<li><strong>Finished runs:</strong> each trip pays out some Stamps on the results screen.</li>
<li><strong>The enemy index:</strong> meeting new enemies and passing kill milestones pays Stamps over time.</li>
<li><strong>Robux packs:</strong> the Shop sells Stamp packs. They cost real money and the price has changed from day to day, so check the Shop before buying.</li>
<li><strong>VIP pass:</strong> adds 10% more Stamps from every run. See the <a href="{PASSES}">game passes page</a>.</li>
</ul>
</section>
<section class="sx" aria-labelledby="grey-h"><div class="sx-h"><h2 id="grey-h">How to Unlock Grey</h2></div>
<p>Grey is the only class you cannot buy. It unlocks the first time you beat Area 51, which means defeating the Overseer and getting out alive. Aliens ignore a Grey player until that player attacks one, and the class also has night sight. Read our <a href="{BOSSES}">bosses page</a> for what we know about the final fight.</p>
</section>
<section class="sx" aria-labelledby="src-h"><div class="sx-h"><h2 id="src-h">Sources</h2></div>
{_src_list(["ath_classes", "cave_classes", "nine5", "cave", "pgg_tier", "bloxgamer", "org_pass", "roblox"])}
<p class="small">We did not copy any tier list. Rankings from Pro Game Guides and others are opinions that disagree with each other, so we only publish confirmed prices and perks and keep our advice labelled as ours.</p>
</section>
<section class="faq sx" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">Road to Area 51 Classes FAQ</h2>{_faq_html(classes_faq())}</section>
<p>Back to the <a href="{HUB}">Road to Area 51 wiki</a> · <a href="{PASSES}">game passes</a> · <a href="{GUIDE}">beginner guide</a></p>
</div>"""


# ---------------- passes ----------------
def passes_faq():
    return [
        ("How many game passes does Road to Area 51 have?", "Eight passes exist and seven are on sale: Big Backpack, Shotgun, Supply Pass, Pro Pack, 2x Money, 2x Health and VIP. The eighth, the Limited Tank, is no longer for sale."),
        ("How much do the Road to Area 51 game passes cost?", "From 79 Robux for Big Backpack up to 399 for VIP. Buying all seven on-sale passes costs 1,473 Robux in total."),
        ("Do you need a game pass to beat Road to Area 51?", "No. Every pass is optional and the game can be finished without buying one."),
        ("What does the VIP pass do in Road to Area 51?", "It is mostly a gold-themed cosmetic set, and it also raises the Stamps you earn from each run by 10%."),
        ("Is the Limited Tank still for sale?", "No. The Ironclad missile tank was limited to 100 copies and Roblox now lists it as not for sale."),
    ]


def passes_body():
    items = []
    for name, slug, price, status, desc in PASS_ROWS:
        price_txt = f"R$ {price}" if price != "—" else "Not for sale"
        items.append(f'<li class="a51-store"><span class="a51-store-ic">{_img(A + "pass-" + slug + ".webp", name + " game pass icon", 150, 150)}</span>'
                     f'<span><b>{esc(name)}</b> <small>{esc(price_txt)}</small><em>{esc(desc)}</em></span></li>')
    total = sum(int(p) for _, _, p, s, _ in PASS_ROWS if s == "On sale")
    bd = "".join(
        f'<li class="a51-store"><span class="a51-store-ic">{_img(A + "badge-" + s + ".webp", n + " badge icon", 150, 150)}</span><span><b>{esc(n)}</b><em>{esc(d)}</em></span></li>'
        for n, s, d in BADGES)
    lede = "Every Road to Area 51 game pass with its Robux price and what it gives, which ones are worth your Robux, and the two badges."
    return f"""{_hero("Road to Area 51 game wiki · Game passes", "Road to Area 51 <b>Game Passes</b>", lede, A + "official-thumb-4.webp", [(HUB, "Wiki home"), (CLASSES, "Classes"), (GAME_URL, "Play on Roblox", True)])}
<div class="wrap hub-page a51-page">
{_subnav(PASSES)}
{HK.stats([("8", "passes listed"), ("7", "on sale"), ("79", "cheapest, in Robux"), (f"{total:,}", "all seven, in Robux")])}
<section class="sx" aria-labelledby="all-h"><div class="sx-h"><h2 id="all-h">All Road to Area 51 Game Passes</h2></div>
<p>These are permanent purchases made with Robux, not the Xbox subscription of the same name. Prices and descriptions are read from Roblox's own pass list on {CHECKED_HUMAN}. Nothing here is needed to finish a run, and the free route through the game is the same either way.</p>
<ul class="a51-store-list">{"".join(items)}</ul>
<p class="small">Six of the prices are confirmed by NewToPlay and two fan wikis (roadtoarea-51.wiki and roadtoarea51.site). Roblox and NewToPlay show VIP on sale at 399 and roadtoarea51.org lists it as on sale, while two older fan wikis still call it not for sale, so we use the majority. One older fan wiki gave the Limited Tank a price of 999 Robux, but Roblox, roadtoarea51.org and the other wiki list it as not for sale.</p>
</section>
<section class="sx" aria-labelledby="buy-h"><div class="sx-h"><h2 id="buy-h">Which Pass Is Worth Buying?</h2></div>
<p>The advice below is ours, based on what each pass changes, and none of it is required.</p>
<ul>
<li><strong>Big Backpack (79):</strong> the cheapest pass and the most useful one for whoever loots, since a full pack is the main thing that slows a looting trip.</li>
<li><strong>Shotgun (99) or Pro Pack (199):</strong> good for crews that lose to early fights. The Pro Pack includes the same shotgun plus cash, healing and fuel.</li>
<li><strong>Supply Pass (149):</strong> a smaller starter bundle if you mainly want extra money and a gas can at the start.</li>
<li><strong>2x Money (249):</strong> pays off if you plan to play many long runs and sell lots of loot.</li>
<li><strong>2x Health (299):</strong> a safety net for night fights, but fuel and crew still matter more.</li>
<li><strong>VIP (399):</strong> mostly cosmetic, with 10% more Stamps per run as its only gameplay effect. Free codes give more Stamps for nothing.</li>
</ul>
<p>Spending Stamps rather than Robux? Start on the <a href="{CLASSES}">classes page</a>, and redeem the free <a href="{CODES}">codes</a> before you buy anything.</p>
</section>
<section class="sx" aria-labelledby="badge-h"><div class="sx-h"><h2 id="badge-h">Badges</h2></div>
<p>Roblox lists exactly two badges for the game. On December 12, Roblox's badge stats showed that about 94% of players had Hit the Road and about 21% had Made It Out.</p>
<ul class="a51-store-list">{bd}</ul>
</section>
<section class="sx" aria-labelledby="src-h"><div class="sx-h"><h2 id="src-h">Sources</h2></div>
{_src_list(["roblox", "newtoplay", "org_pass", "wiki_gp", "wikisite", "w_boss", "bloxron"])}
<p class="small">Pass and badge icons © Road to Area 51 group, from Roblox.</p>
</section>
<section class="faq sx" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">Road to Area 51 Game Passes FAQ</h2>{_faq_html(passes_faq())}</section>
<p>Back to the <a href="{HUB}">Road to Area 51 wiki</a> · <a href="{CLASSES}">classes</a> · <a href="{CODES}">codes</a></p>
</div>"""


# ---------------- bosses ----------------
def bosses_faq():
    return [
        ("Who is the final boss of Road to Area 51?", "The Overseer. It waits inside Area 51 after you knock out the base's three power relays, and it fights in two phases."),
        ("What are the giants in Road to Area 51?", "Patient Zero, the Sand Worm, the Grinning Man, the Lamplighter and the Stiltwalker are the five named giants."),
        ("How do you beat the Ironback?", "Step out of the red lines it draws on the road before each slam, and aim at the glowing orange underbelly. Fill the tank before the fight starts."),
        ("What do you get for beating the Overseer?", "Escaping Area 51 alive earns the Made It Out badge, and beating the game unlocks the free Grey class."),
        ("Is the boss order the same every run?", "Not clearly. The Overseer is always last, but guides disagree on whether the road bosses always come in the same order."),
    ]


def bosses_body():
    giants = "".join(f"<li>{esc(g)}</li>" for g in GIANTS)
    lede = "Every giant and boss on the road to Area 51, what we can confirm about the Ironback and the Overseer, and what guides still disagree on."
    return f"""{_hero("Road to Area 51 game wiki · Bosses", "Road to Area 51 <b>Bosses</b>", lede, A + "official-thumb-2.webp", [(HUB, "Wiki home"), (GUIDE, "Beginner guide"), (CLASSES, "Classes")])}
<div class="wrap hub-page a51-page">
{_subnav(BOSSES)}
{HK.stats([("5", "giants named"), ("1", "final boss"), ("3", "power relays"), ("2", "badges")])}
<section class="sx" aria-labelledby="over-h"><div class="sx-h"><h2 id="over-h">Giants and Bosses on the Road</h2></div>
<p>Road to Area 51 mixes ordinary zombies and aliens with huge named monsters. Two sources agree on the five roaming giants below:</p>
<ul class="a51-giants">{giants}</ul>
<p>Outside that list, the Ironback is the early armored boss many crews meet first, and the Overseer is the final boss in the base. We can only confirm a few details about each, so we have kept this page to the facts that more than one guide supports.</p>
</section>
<section class="sx" aria-labelledby="iron-h"><div class="sx-h"><h2 id="iron-h">The Ironback</h2></div>
<p>The Ironback is a large, armored, four-legged alien that most guides place on the highway after the Hollow Pines tunnel. Before it slams down, red lines appear on the road, so the safest play is to step out of them rather than stay under its feet. Its soft spot is the glowing orange underbelly, which is where your shots should go. It is smart to fill the tank before the fight, so the truck can still move if you need to back away.</p>
</section>
<section class="sx" aria-labelledby="giants-h"><div class="sx-h"><h2 id="giants-h">The Giants</h2></div>
<ul>
<li><strong>The Stiltwalker:</strong> a tall creature on stilt-like legs that strides across the plains. Keep the truck out of its path.</li>
<li><strong>The Sand Worm:</strong> bursts up from beneath the desert road, so do not park on open sand.</li>
<li><strong>The Grinning Man, the Lamplighter and Patient Zero:</strong> each is a named giant. Guides have not yet described their attacks in a way two sources agree on.</li>
</ul>
<p>Guides do not agree on the order. One wiki lists a fixed run of Ironback, Stiltwalker, Patient Zero and the Sand Worm, while another recorded a run that met the Lamplighter and the Grinning Man instead, so expect variation from run to run.</p>
</section>
<section class="sx" aria-labelledby="ov-h"><div class="sx-h"><h2 id="ov-h">The Overseer: Final Boss</h2></div>
<p>The Overseer is always the last fight. It waits inside Area 51, and you have to destroy the base's three power relays before you can get to it. It fights in two phases. Escaping Area 51 alive earns the Made It Out badge, and beating the game unlocks the free Grey class. Guides disagree about the arena: one says you must shoot shield emitters, another mentions Tesla cores, so we do not describe the mechanic until two sources match. Bring plenty of ammo and healing, and make sure someone in your crew has a class that keeps teammates alive. Our <a href="{CLASSES}">classes page</a> shows which ones help.</p>
</section>
<section class="sx" aria-labelledby="src-h"><div class="sx-h"><h2 id="src-h">Sources</h2></div>
{_src_list(["nine5_en", "org_boss", "w_boss", "ath_start", "cave", "nine5", "roblox"])}
</section>
<section class="faq sx" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">Road to Area 51 Bosses FAQ</h2>{_faq_html(bosses_faq())}</section>
<p>Back to the <a href="{HUB}">Road to Area 51 wiki</a> · <a href="{GUIDE}">beginner guide</a> · <a href="{CODES}">codes</a></p>
</div>"""


CSS = r"""
/* ===== Road to Area 51 hub ===== */
.a51-wide{width:100%;height:auto;border-radius:14px;border:1px solid var(--hl);margin:8px 0 4px}
.a51-table th[scope=row]{text-align:left}
.a51-store-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr;gap:10px}
.a51-store{display:flex;gap:12px;align-items:center;background:var(--card);border:1px solid var(--hl);border-radius:12px;padding:10px}
.a51-store-ic{flex:0 0 56px;height:56px;border-radius:10px;background:#0e1620;display:flex;align-items:center;justify-content:center}
.a51-store-ic img{width:48px;height:48px;object-fit:contain}
.a51-store b{font-size:.95rem}.a51-store small{color:var(--acc);font-weight:700;margin-left:6px}.a51-store em{display:block;font-style:normal;font-size:.84rem;color:#b3c4d2}
.a51-giants{columns:2;padding-left:1.2em}
@media(min-width:640px){.a51-store-list{grid-template-columns:repeat(2,1fr)}.a51-giants{columns:3}}
"""


def write_pages(page, write, BASE, ORG, PERSON):
    crumbs = [("Home", "index.html"), ("Games", "games.html"), (GAME, HUB)]
    paths = []
    t = "Road to Area 51 Wiki: Codes, Classes & Guide"
    d = "Road to Area 51 wiki: 8 working codes, all 13 classes with Stamp prices, game passes, bosses and a first-run guide, every fact checked twice. Start here!"
    _check(t, d, HUB)
    og = A + "official-thumb-5.webp"
    ld = [
        {"@context": "https://schema.org", "@type": "CollectionPage", "name": t, "description": d, "url": BASE + HUB, "datePublished": MOD_TZ,
         "dateModified": MOD_TZ, "author": PERSON, "publisher": ORG, "about": _game_ld(), "primaryImageOfPage": BASE + og},
        dict({"@context": "https://schema.org"}, **_game_ld(), image=BASE + og,
             description="A free Roblox co-op survival game: up to four players drive a flatbed truck 51 miles to break into Area 51."),
        {"@context": "https://schema.org", "@type": "ItemList", "name": "Road to Area 51 wiki pages", "numberOfItems": 5, "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "url": BASE + p} for i, (n, p) in enumerate(
                [("Beginner guide", GUIDE), ("Codes", CODES), ("Classes", CLASSES), ("Game passes", PASSES), ("Bosses", BOSSES)])]},
        _faq_ld(hub_faq()),
    ]
    write(HUB, page(HUB, t, d, crumbs, hub_body(), active=HUB, og_type="website", image=BASE + _ver(og),
                    image_alt="Official Road to Area 51 artwork of a giant alien chasing a flatbed truck", ld=ld).replace("<body>", '<body class="home a51">', 1))
    paths.append(HUB)
    specs = [
        (CLASSES, "Road to Area 51 Classes: Prices, Perks & Picks",
         "All 13 Road to Area 51 classes with Stamp prices and perks, which to buy first with your free code Stamps, and how to unlock Grey. Plan your upgrades now!",
         classes_body(), "Classes", A + "official-thumb-1.webp", "Official Road to Area 51 artwork looking out of a truck cab at a giant spider-like creature",
         "Road to Area 51 classes", [(r[0], "") for r in CLASS_ROWS], classes_faq()),
        (PASSES, "Road to Area 51 Game Passes: Prices & What They Do",
         "Every Road to Area 51 game pass with its Robux price and effect, from the 79 Robux Big Backpack to VIP, plus which ones are worth buying. Compare them now!",
         passes_body(), "Game passes", A + "official-thumb-4.webp", "Official Road to Area 51 artwork of a cartoon green alien peeking over a fence",
         "Road to Area 51 game passes", [(r[0], "") for r in PASS_ROWS], passes_faq()),
        (BOSSES, "Road to Area 51 Bosses & Giants: Overseer Guide",
         "Road to Area 51 bosses explained: the five giants, the Ironback's weak spot, the Overseer final boss and what guides still disagree on. Read the guide now!",
         bosses_body(), "Bosses", A + "official-thumb-2.webp", "Official Road to Area 51 artwork of a huge smiling giant towering over a truck in a storm",
         "Road to Area 51 giants and bosses", [(g, "") for g in GIANTS] + [("The Ironback", ""), ("The Overseer", "")], bosses_faq()),
    ]
    for path, t, d, body, crumb, img, alt, lname, items, faq in specs:
        _check(t, d, path)
        ld = [_article(BASE, path, t, d, img, PERSON, ORG),
              {"@context": "https://schema.org", "@type": "ItemList", "name": lname, "numberOfItems": len(items),
               "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n} for i, (n, _) in enumerate(items)]},
              _faq_ld(faq)]
        h = page(path, t, d, crumbs + [(crumb, path)], body, active=HUB, og_type="article", image=BASE + _ver(img), image_alt=alt, ld=ld)
        write(path, h.replace("<body>", '<body class="home a51">', 1))
        paths.append(path)
    for p in paths:
        print("area51", p)
    return paths, CHECKED
