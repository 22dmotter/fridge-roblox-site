"""Half Punch game wiki pages (December 2026).

Every fact shown needs two independent sources. Where sources disagree, the majority value is shown with a note, or a dash
when there is no majority. Single-source items are left out (see /workspace/fridge-halfpunch-research/REPORT.md).
Images: official Roblox art, the game icon and game-pass icons for Half Punch (The Big G Studio), served as local webp.
Control, upgrade and item tiles are our own placeholders, because Roblox publishes no art for them. Fridge has no video of this
game, so the embedded video is another creator's, credited.
The beginner guide and the codes page are regular guide modules (g/d06, g/d07); this module builds the wiki home and its
reference pages and links to those two.
"""
import html, os, hashlib
import hubkit as HK

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKED = "2026-12-04"
CHECKED_HUMAN = "December 4, 2026"
HUB = "roblox-half-punch.html"
CONTROLS = "half-punch-controls.html"
UPGRADES = "half-punch-upgrades.html"
SHOP = "half-punch-passes.html"
COMBAT = "half-punch-combat.html"
MAPS = "half-punch-maps.html"
GUIDE = "half-punch-guide.html"
CODES = "half-punch-codes.html"
GAME_NAME = "Half Punch"
GAME_URL = "https://www.roblox.com/games/73547227876007/Half-Punch"
VIDEO = ("VXAFPLdXaXw", "Half Punch Guide! (TIPS & TRICKS) ROBLOX", "ItzVexo", "2026-11-22T08:26:49-08:00")
CRED = "© The Big G Studio, from Roblox"

SRC = {
    "roblox": ("Half Punch on Roblox (official game page, The Big G Studio; stats and game passes read from the Roblox APIs on December 4, 2026)", GAME_URL),
    "to5wiki": ("9to5Gaming: Half Punch wiki, controls, upgrades, maps and passes", "https://9to5gaming.com/half-punch-wiki/"),
    "to5begin": ("9to5Gaming: Half Punch beginner's guide, all controls and top tips", "https://9to5gaming.com/half-punch-beginners-guide/"),
    "to5upg": ("9to5Gaming: Half Punch upgrades guide, all 8 upgrades and tokens", "https://9to5gaming.com/half-punch-upgrades-guide/"),
    "hpwiki": ("halfpunch.wiki: Half Punch Wiki home", "https://halfpunch.wiki/"),
    "hpwikictl": ("halfpunch.wiki: controller bindings transcribed from the in-game panel (November 19, 2026)", "https://halfpunch.wiki/combat/half-punch-controls"),
    "hpwikiupg": ("halfpunch.wiki: Half Punch best upgrades, families and level-tier prices (November 19, 2026)", "https://halfpunch.wiki/upgrades/half-punch-best-upgrades"),
    "hporg": ("halfpunch.org: Half Punch Roblox guide and live stats (December 4, 2026)", "https://halfpunch.org/"),
    "hporgctl": ("halfpunch.org: Half Punch controls, PC, controller and mobile (November 25, 2026)", "https://halfpunch.org/controls/"),
    "hpgame": ("halfpunchgame.wiki: Half Punch Wiki guides", "https://halfpunchgame.wiki/"),
    "hproblox": ("halfpunchroblox.wiki: Half Punch upgrades, prices and best order (November 25, 2026)", "https://halfpunchroblox.wiki/upgrades/"),
    "rdb": ("Roblox Database: Half Punch wiki, knockouts, upgrades and shop (December 3, 2026)", "https://robloxdatabase.com/games/half-punch/"),
    "bloxgg": ("BloxGG: Half Punch codes, guide, passes and stats (December 3, 2026)", "https://bloxgg.org/games/half-punch/"),
    "rovitals": ("RoVitals: Half Punch live player count and stats", "https://rovitals.com/game/73547227876007"),
    "dztecs": ("DZTecs: Half Punch fighting controls and knockouts (Arabic)", "https://www.dztecs.com/gaming/roblox-half-punch-fighting-controls-knockouts/"),
    "rosen": ("Rosenberry Rooms: Half Punch guide, 12 tips to win more fights (updated November 24, 2026)", "https://www.rosenberryrooms.com/half-punch-guide-tips-tricks-controls-how-to-win-more-fights/"),
    "roonby": ("Roonby: Half Punch guide, tips, tricks and controls (November 23, 2026)", "https://roonby.com/2026/11/23/half-punch-guide-tips-tricks-controls-and-how-to-win-more-fights/"),
    "vbee": ("Vacancy Bee: Half Punch combos guide (November 30, 2026)", "https://vacancybee.com/half-punch-combos-guide/"),
    "vid": ("ItzVexo: Half Punch Guide! (Tips & Tricks), YouTube (November 22, 2026)", "https://www.youtube.com/watch?v=VXAFPLdXaXw"),
}

# name, slug, robux, what it does (our wording), note
PASSES = [
    ("Private Server Sandbox", "private-server-sandbox", 39, "Gives you a private server. The game description says bots live in private servers, so this is how you practise against them.",
     "Two older guides listed it as Private Server + at 25 Robux; the majority and Roblox's own listing say 39."),
    ("Kill/Ko Custom Sound", "kill-ko-custom-sound", 89, "Lets you choose the sound that plays when you knock someone out or finish them. You enter the sound's ID in the settings menu.", ""),
    ("X2 Earnings", "x2-earnings", 219, "Doubles the Kill Coins and KO Coins you earn.",
     "Two guides still print 249, an earlier price. Roblox's pass record shows 219 and the pass was last edited on November 30."),
    ("Auras", "auras", 220, "Unlocks the Aura tab on the top bar, which adds a glowing effect around your fighter.", ""),
    ("PERMANENT Monster", "permanent-monster", 4999, "Lets you turn into the Monster for good. You switch it on or off in settings.", "By far the dearest pass: 90% of the price of all five together."),
]
PASS_TOTAL = sum(p[2] for p in PASSES)

# name, panel label, max level, start value, what it does (our words), first-level Robux, glyph, colour
UPGRADE_ROWS = [
    ("Speed", "CURRENT", 10, "x1.0", "How fast you walk and run. The panel shows it as a multiplier.", "25", "bolt", "#4f9be8"),
    ("Energy (Stamina)", "CURRENT", 10, "x1.0", "The size of your stamina pool, the fuel for sprinting and attacking.", "25", "battery", "#3dbe8c"),
    ("Jump", "CURRENT", 5, "x0.85", "How hard you push off the ground. You start slightly below normal.", "25", "up", "#c07cff"),
    ("Height", "CURRENT", 5, "—", "Sold for Robux only, with no coin option. Guides disagree on what it changes, so no effect is listed.", "49", "ruler", "#ffb020"),
    ("Damage", "KO POWER", 10, "x1.00", "How hard your hits knock someone out.", "25", "fist", "#ff5d73"),
    ("Strength", "THROWBACK", 8, "—", "How far a hit or throw launches the other fighter.", "25", "burst", "#f08ab8"),
    ("Grab Strength", "GRAB POWER", 10, "x0.60", "How well you lift and hold someone you have grabbed.", "25", "hand", "#4ecdc4"),
    ("Grab Cooldown", "COOLDOWN", 10, "30 s", "How long you wait before you can grab again.", "25", "clock", "#e8890c"),
]

# input, action, who reports it
PC_ROWS = [
    ("Hold left mouse button", "Raise your right hand", "9to5Gaming, DZTecs"),
    ("Hold right mouse button", "Raise your left hand", "9to5Gaming, DZTecs"),
    ("Move the mouse with a hand raised", "Steers that arm; a fast swing is the punch", "9to5Gaming, DZTecs"),
    ("Double-click", "Jab (a short straight punch)", "9to5Gaming, DZTecs"),
    ("Alt + mouse", "Jab that you aim yourself", "9to5Gaming, DZTecs"),
    ("Both mouse buttons together", "High guard in front of your face", "9to5Gaming, DZTecs"),
    ("Q / E", "Grab with the left / right hand; press again to let go", "9to5Gaming, DZTecs, halfpunch.org"),
    ("Hold a click while grabbing", "Place the hand yourself instead of letting it reach", "9to5Gaming, DZTecs"),
    ("X", "Swap hands", "9to5Gaming, DZTecs, halfpunch.org"),
    ("F", "Kick", "9to5Gaming, DZTecs, halfpunch.org"),
    ("W A S D", "Move", "9to5Gaming, DZTecs"),
    ("Shift", "Sprint (a toggle: press once to start, again to stop)", "9to5Gaming, DZTecs, halfpunch.org"),
    ("Ctrl", "Crouch", "9to5Gaming, DZTecs"),
    ("Space", "Jump", "9to5Gaming, DZTecs"),
    ("W / S while airborne", "Front flip / back flip", "9to5Gaming, DZTecs"),
    ("A / D while airborne", "Cartwheel", "9to5Gaming, DZTecs"),
    ("R", "Turn lock-on on or off", "9to5Gaming, DZTecs, halfpunch.org"),
    ("Mouse wheel", "Zoom the camera", "9to5Gaming, DZTecs"),
    ("V", "Free the mouse so you can click the top menus; press again to lock it", "9to5Gaming, DZTecs"),
    ("Hold G", "Give up; press G again while down to respawn", "9to5Gaming, DZTecs"),
    ("H", "Hide the in-game help panel", "9to5Gaming, DZTecs"),
]
PAD_ROWS = [
    ("Left stick", "Move"), ("Right stick", "Turn the camera"), ("Hold RT / LT", "Raise your right / left hand"),
    ("Tap RT / LT", "Right / left hook"), ("Double-tap RT or LT", "Jab"), ("RT + LT together", "High guard"),
    ("Y + right stick", "Let go of whatever you are holding"), ("A", "Jump"), ("X", "Kick"),
    ("Hold B", "Crouch"), ("RB", "Crouch toggle"), ("D-pad left / right", "Swap hands"),
    ("D-pad up", "Hide the help panel; respawn when you are down"), ("Hold a direction after a fall", "Get back up"),
]

GLYPHS = {
    "bolt": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 2 5 13.5h6L9.5 22 19 9.5h-6.2z"/></svg>',
    "battery": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 3h8v2h2v16H6V5h2zm2 5v10h4V8z"/></svg>',
    "up": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3 4 12h5v9h6v-9h5z"/></svg>',
    "ruler": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11 2h2l5 5h-4v10h4l-5 5h-2l-5-5h4V7H6z"/></svg>',
    "fist": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 9a3 3 0 0 1 3-3h9a3 3 0 0 1 3 3v6a5 5 0 0 1-5 5h-3a6 6 0 0 1-6-6zm4 0v4h2V9zm4 0v4h2V9z"/></svg>',
    "burst": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 1.5l2.4 6.1 6.1-2.4-2.4 6.1 6.1 2.4-6.1 2.4 2.4 6.1-6.1-2.4L12 22.5l-2.4-6.1-6.1 2.4 2.4-6.1L1.5 12l6.1-2.4-2.4-6.1 6.1 2.4z"/></svg>',
    "hand": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 11V5a1.5 1.5 0 0 1 3 0v5h1V3.5a1.5 1.5 0 0 1 3 0V10h1V5.5a1.5 1.5 0 0 1 3 0V15a7 7 0 0 1-7 7h-1a6 6 0 0 1-5-2.7L3 14.5a1.6 1.6 0 0 1 2.5-2z"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm1 5v5.4l4 2.3-1 1.7-5-3V7z"/></svg>',
}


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


def thumb(kind, name, color, real=None, alt=""):
    if real:
        return f'<span class="sfa-th sfa-th-real" style="--rar:{color}">{_img(real, alt or name, 150, 150)}</span>'
    return f'<span class="sfa-th sfa-th-ph" style="--rar:{color}" role="img" aria-label="{esc(name)} placeholder tile">{GLYPHS[kind]}</span>'


def pass_thumb(slug, name):
    return thumb("fist", name, "#ff5d73", real=f"assets/halfpunch/pass-{slug}.webp", alt=f"{name} game pass icon, {CRED}")


def _table(cols, rows, caption, cls="sfa-table", sort=True):
    def head(h):
        return f'<button type="button">{h}</button>' if sort else h
    th = "".join(f'<th scope="col">{head(h)}</th>' for h in cols)
    return (f'<div class="table-wrap"><table class="{"wiki-sort " if sort else ""}{cls}"><caption>{esc(caption)}</caption>'
            f'<thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>')


def _check(t, d, p):
    if len(t) > 60 or not (140 <= len(d) <= 160):
        raise SystemExit(f"halfpunch SEO {p}: T{len(t)} D{len(d)}")


def _src_list(keys):
    return "<ul class=\"small\">" + "".join(f'<li><a href="{SRC[k][1]}" rel="noopener" target="_blank">{esc(SRC[k][0])}</a></li>' for k in keys) + "</ul>"


def _faq_html(faq):
    return "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)


def _faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def _game_ld():
    return {"@type": "VideoGame", "name": GAME_NAME, "gamePlatform": "Roblox", "url": GAME_URL,
            "author": {"@type": "Organization", "name": "The Big G Studio"}}


def _article(BASE, path, headline, desc, image, PERSON, ORG):
    return {"@context": "https://schema.org", "@type": "Article", "headline": headline, "description": desc,
            "image": [BASE + image], "datePublished": CHECKED, "dateModified": CHECKED, "author": PERSON, "publisher": ORG,
            "mainEntityOfPage": {"@type": "WebPage", "@id": BASE + path}, "about": _game_ld()}


def _hero(kicker, h1, lede, bg, links=None):
    return HK.hero(kicker, h1, lede, bg, links or [], CHECKED, CHECKED_HUMAN)


def _subnav(active):
    items = [(HUB, "Overview"), (CONTROLS, "Controls"), (UPGRADES, "Upgrades"), (SHOP, "Passes & shop"), (COMBAT, "Combat"),
             (MAPS, "Maps & servers"), (GUIDE, "Beginner guide"), (CODES, "Codes")]
    return HK.subnav(items, active, "Half Punch wiki pages")


def _srcs_foot(keys):
    return (f'<section class="sx" aria-labelledby="src-h"><div class="sx-h"><h2 id="src-h">Sources</h2></div>{_src_list(keys)}'
            f'<p class="small">Official images {CRED}. Roblox Guides is not affiliated with The Big G Studio or Roblox Corporation.</p></section>')


def _faq_sec(title, faq):
    return f'<section class="faq sx" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">{esc(title)}</h2>{_faq_html(faq)}</section>'


def _video_block(intro):
    vid, vtitle, vch, _ = VIDEO
    return f"""<section class="sx" aria-labelledby="vid-h"><div class="sx-h"><h2 id="vid-h">Watch It Played</h2></div>
<p>{intro}</p>
<div class="yt" data-id="{vid}" data-title="{esc(vtitle)}"><a href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noopener" aria-label="Play video: {esc(vtitle)}"><img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="YouTube thumbnail: {esc(vtitle)} by {esc(vch)}" loading="lazy" width="480" height="360"><span class="yt-play" aria-hidden="true"></span></a></div>
<p class="small">Video by {esc(vch)} on YouTube, embedded with YouTube's player. Not made by or affiliated with Roblox Guides.</p>
</section>"""


# ============================ HOME ============================
def hub_faq():
    return [
        ("What is Half Punch?", "A free Roblox fighting game from The Big G Studio, released on October 26, 2026. Every fighter is a ragdoll, you raise and swing each arm separately, and up to seven players share a server. The developer says it is inspired by the PC game Half Sword."),
        ("Are there any Half Punch codes?", "No. As of December 4, 2026, no tracker we checked lists a working code, and the Roblox page does not mention codes. We will add a code only if two independent sources confirm it."),
        ("How do I unlock grabbing in Half Punch?", "Join The Big G Studio's Roblox community. Press V to free your mouse, open Upgrades from the top bar and use the Join Community button on the Grab row. Grabbing and wall climbing both unlock."),
        ("Can I play Half Punch against bots?", "Yes, but only in a private server, which needs the 39-Robux Private Server Sandbox pass. The developer's description says to join a private server if you want bots."),
        ("How many players are in a Half Punch server?", "Up to seven. Public servers hold real players only."),
        ("How much do the game passes cost?", f"Five passes are on sale for {PASS_TOTAL:,} Robux in total: Private Server Sandbox (39), Kill/Ko Custom Sound (89), X2 Earnings (219), Auras (220) and PERMANENT Monster (4,999)."),
        ("How many upgrades does Half Punch have?", "Eight levelled upgrades: Speed, Energy, Jump, Height, Damage, Strength, Grab Strength and Grab Cooldown. Grabbing itself is a separate free unlock."),
        ("Is Half Punch free to play?", "Yes. Robux only buys upgrade levels, passes and extras."),
    ]


def hub_body():
    cards = [
        (CONTROLS, "Controls", "PC · controller · mobile", "official-thumb-blue-flame", "Official Half Punch artwork of two fighters trading a blue-flame punch in a castle courtyard"),
        (UPGRADES, "Upgrades", "8 stats · first-level prices", "official-thumb-pink-fighter", "Official Half Punch artwork of a masked fighter with glowing pink fists in front of a castle"),
        (SHOP, "Passes & shop", f"5 passes · {PASS_TOTAL:,} Robux in all", "passes-collage", "Collage of the official Half Punch game pass icons"),
        (COMBAT, "Combat", "Punches · grabs · kicks · walls", "official-thumb-fire-punch", "Official Half Punch artwork of a fire-wrapped punch landing on another fighter"),
        (MAPS, "Maps & servers", "2 maps · 7 players · bots", "official-thumb-flying-kick", "Official Half Punch artwork of a fighter kicked through the air above the clouds"),
        (GUIDE, "Beginner guide", "Your first fight, step by step", "official-thumb-pink-fighter", "Official Half Punch artwork of a masked fighter with glowing pink fists"),
        (CODES, "Codes", "0 working · last checked Dec 4", "official-thumb-fire-punch", "Official Half Punch artwork of a fire-wrapped punch"),
    ]
    cards_html = "".join(
        f'<article class="hc"><div class="hc-m" aria-hidden="true">{_img("assets/halfpunch/" + im + ".webp", alt, 768, 432)}</div>'
        f'<div class="hc-b"><div class="hc-k"><span>{esc(sub)}</span></div><h3><a href="{h}">{esc(t)}</a></h3></div></article>'
        for h, t, sub, im, alt in cards)
    lede = ("Controls, upgrades, game passes, combat, maps and a beginner guide for The Big G Studio's physics brawler, "
            "with every fact checked against two sources.")
    extra = [(CONTROLS, "Controls"), (UPGRADES, "Upgrades"), (SHOP, "Passes & shop"), (COMBAT, "Combat"), (GUIDE, "Beginner guide"), (CODES, "Codes"), (GAME_URL, "Play on Roblox", True)]
    facts = _table(["Detail", "What we found", "Where it is reported"], [
        "<tr><td>Developer</td><td>The Big G Studio (a Roblox group)</td><td>Roblox, Roblox Database, BloxGG</td></tr>",
        "<tr><td>Released</td><td>October 26, 2026</td><td>Roblox, Roblox Database, halfpunch.org</td></tr>",
        "<tr><td>Price</td><td>Free to play</td><td>Roblox, Roblox Database, halfpunch.org</td></tr>",
        "<tr><td>Players per server</td><td>Up to 7</td><td>Roblox, halfpunch.org, halfpunch.wiki, BloxGG</td></tr>",
        "<tr><td>Genre</td><td>Physics-based fighting, inspired by Half Sword</td><td>Roblox description, halfpunch.wiki, 9to5Gaming</td></tr>",
        "<tr><td>Currencies</td><td>Kill Coins and KO Coins</td><td>Roblox pass text, 9to5Gaming, halfpunch.org</td></tr>",
        "<tr><td>Maps</td><td>Arena and Rooftops, chosen by vote between rounds</td><td>9to5Gaming, DZTecs</td></tr>",
        "<tr><td>Likes</td><td>92% of votes</td><td>Roblox, Roblox Database, BloxGG, halfpunch.org</td></tr>",
    ], "Half Punch at a glance (checked December 4, 2026)", sort=False)
    ev = _table(["Date", "What happened", "Where it is recorded"], [
        "<tr><td>October 26, 2026</td><td>Half Punch is published on Roblox</td><td>Roblox, Roblox Database, halfpunch.org</td></tr>",
        "<tr><td>October 30, 2026</td><td>The Auras and Kill/Ko Custom Sound passes are created</td><td>Roblox pass records</td></tr>",
        "<tr><td>November 2, 2026</td><td>The Private Server Sandbox pass is created</td><td>Roblox pass records</td></tr>",
        "<tr><td>November 22, 2026</td><td>The X2 Earnings pass is created</td><td>Roblox pass records</td></tr>",
        "<tr><td>November 24, 2026</td><td>The PERMANENT Monster pass is created</td><td>Roblox pass records</td></tr>",
        "<tr><td>November 29, 2026</td><td>Busiest day recorded so far, about 76,600 players at once</td><td>RoVitals</td></tr>",
        "<tr><td>December 2, 2026</td><td>A game update is recorded</td><td>Roblox Database, BloxGG</td></tr>",
    ], "Half Punch timeline (dates in Eastern time)", sort=False)
    return f"""{_hero("Roblox game wiki · The Big G Studio", "Half Punch <b>Wiki: Controls, Upgrades &amp; Passes</b>", lede, "assets/halfpunch/official-thumb-pink-fighter.webp", extra)}
<div class="wrap hub-page sfa-page hp-page">
{_subnav(HUB)}
{HK.stats([("7", "players per server"), ("8", "upgrade stats"), ("5", "game passes"), ("2", "maps"), ("0", "working codes"), ("92%", "likes")])}
<section class="sx" aria-labelledby="about-hp"><div class="sx-h"><h2 id="about-hp">What Is Half Punch?</h2></div>
<p>Half Punch is a free Roblox brawler from The Big G Studio, published on October 26, 2026. The developer describes it as a physics-based fighting game inspired by Half Sword, a PC game where swinging a weapon is a physics problem instead of a button press. Half Punch brings that idea to bare hands. Your fighter is a floppy ragdoll, each arm is raised and swung on its own, and a hit lands harder the faster your fist travels and the closer it gets to the head. Swing at nothing and the momentum can drag you into a faceplant.</p>
<p>It took off quickly. By December 4, Roblox counted about 50 million visits, trackers showed between 40,000 and 53,000 players online, and roughly 92% of voters had liked it. Servers hold up to seven people, so every fight can turn into a pile-up, and the two coin types you earn by knocking people out pay for eight permanent upgrades. The pages on this wiki explain each system so you can spend your time and Robux well.</p>
{_img("assets/halfpunch/official-thumb-fire-punch.webp", "Official Half Punch artwork: two blocky fighters trade a fire-wrapped punch in a torch-lit castle courtyard", 768, 432, "sfa-wide")}
<p class="small">Official game artwork {CRED}, from the Half Punch Roblox page.</p>
</section>
<section class="sx" aria-labelledby="cats-h"><div class="sx-h"><h2 id="cats-h">Browse the Half Punch Wiki</h2></div>
<div class="hgrid">{cards_html}</div></section>
<section class="sx" aria-labelledby="start-h"><div class="sx-h"><h2 id="start-h">Your First Match in Five Steps</h2></div>
<ol class="steps">
<li><strong>Unlock grabbing before anything else.</strong> It costs nothing: join The Big G Studio's community from the Upgrades menu. The <a href="{GUIDE}">beginner guide</a> shows where the button is.</li>
<li><strong>Learn the hold-then-swing rhythm.</strong> Hold a mouse button to lift a hand, then sweep the mouse across a head. The <a href="{CONTROLS}">controls page</a> lists every input for PC, controller and mobile.</li>
<li><strong>Guard first, then trade.</strong> Pressing both buttons covers your face. Short jabs measure the distance before you commit to a full swing, as the <a href="{COMBAT}">combat page</a> explains.</li>
<li><strong>Watch your stamina.</strong> Sprinting and attacking spend it, so walk into fights and save your energy for swings.</li>
<li><strong>Spend your first coins on Damage and Energy.</strong> Guides mention these two most often for early buys. The <a href="{UPGRADES}">upgrades page</a> has the prices.</li>
</ol>
</section>
<section class="sx" aria-labelledby="facts-h"><div class="sx-h"><h2 id="facts-h">Half Punch Key Facts</h2></div>
<p>Each row below is backed by at least two sources. Roblox's own listing counts as one source, and we read it on {CHECKED_HUMAN}.</p>
{facts}
</section>
<section class="sx" aria-labelledby="upd-h"><div class="sx-h"><h2 id="upd-h">Updates and Timeline</h2></div>
<p>The developer does not publish patch notes that we could find, so this timeline is built from what Roblox itself records, such as when each game pass was created, plus what trackers report. Roblox's game record shows another update on December 4, but we have no second source describing it, so we only note that it exists.</p>
{ev}
<p>The pass dates show how fast the game grew in its first month: cosmetic passes arrived in the first week, the private-server pass followed, and the earnings booster and the huge Monster pass arrived in the fourth week. We will add new content here once two sources describe it.</p>
</section>
{_video_block("Fridge hasn't made a Half Punch video yet, so here is a tips-and-tricks run from another creator, ItzVexo. It shows the upgrade panel, the grab keys and how the jump slam works, which makes it a good preview before your first match.")}
<section class="sx" aria-labelledby="more-h"><div class="sx-h"><h2 id="more-h">How We Checked This Wiki</h2></div>
<p>A fact only appears here when two independent sources agree. Game pass prices and descriptions come straight from Roblox's own listing, read on {CHECKED_HUMAN}, and are matched against trackers. Where guides disagree, we show the majority value or a dash and name the outlier. Several Half Punch fan sites copy each other, so we count a site as independent only when it reached the fact by itself, for example by reading the in-game control panel.</p>
<p>We left some things out on purpose. Level-by-level damage multipliers, the four upgrade tokens and the team modes appear in only one guide each. Robux prices for higher upgrade levels and for timed boosts come from a single tracker. Nothing here is guesswork: if a number is missing, it is because we could not confirm it twice. Want to see the missing pieces? Visit the <a href="{UPGRADES}#unconfirmed">upgrades page</a> or the <a href="{SHOP}#unconfirmed">passes page</a>. If you like physics brawlers, try the other wikis on the <a href="games.html">Games page</a>, such as <a href="roblox-snipe-for-animals.html">Snipe For Animals</a>.</p>
</section>
{_srcs_foot(["roblox", "to5wiki", "to5begin", "to5upg", "hpwiki", "hpwikictl", "hporg", "hporgctl", "hproblox", "rdb", "bloxgg", "rovitals", "dztecs", "rosen", "roonby", "vid"])}
{_faq_sec("Half Punch FAQ", hub_faq())}
</div>"""


# ============================ CONTROLS ============================
def controls_faq():
    return [
        ("How do you punch in Half Punch?", "Hold a mouse button (or a trigger on controller) to lift a hand, then swing it. On PC you move the mouse while the hand is up; on controller you tap the same trigger for a hook. Double-click or double-tap for a jab."),
        ("How do you grab in Half Punch on PC?", "Press Q for the left hand or E for the right hand, once grabbing is unlocked. Press the same key again to let go. On controller there is no grab button: raise a hand with a trigger and use Y with the right stick to let go."),
        ("How do you block in Half Punch?", "Press both mouse buttons on PC, or both triggers on controller, to raise a high guard in front of your face. Throwing a punch releases one of them, so your guard drops when you attack."),
        ("Does Half Punch work on mobile?", "Yes. Guides describe the usual Roblox touch layout, with a stick on the left, camera drag on the right, and separate buttons for grabbing and kicking. The game page does not list supported devices, so no full button map is confirmed."),
        ("Why do my punches miss in Half Punch?", "Usually distance, facing or cursor placement. Walk to about one body length, turn to the target first, and aim the cursor at the head. The first click after switching windows only focuses the game."),
        ("What does V do in Half Punch?", "It frees your mouse so you can click the menus at the top of the screen, such as Upgrades. Press V again to lock the mouse back onto the camera."),
        ("How do you get up after being knocked down?", "Hold any movement direction. If you are being stomped and cannot escape, hold G to give up and press G again to respawn."),
    ]


def controls_body():
    pc = _table(["Input", "What it does", "Reported by"], [
        f'<tr><th scope="row"><span class="sfa-nm">{thumb("hand", a, "#4f9be8")}<span>{esc(i)}</span></span></th><td>{esc(a)}</td><td>{esc(s)}</td></tr>' for i, a, s in PC_ROWS],
        "Half Punch PC controls (keyboard and mouse), checked December 4, 2026")
    pad = _table(["Controller input", "What it does"], [
        f'<tr><th scope="row"><span class="sfa-nm">{thumb("hand", a, "#c07cff")}<span>{esc(i)}</span></span></th><td>{esc(a)}</td></tr>' for i, a in PAD_ROWS],
        "Half Punch controller bindings, from the in-game panel (halfpunch.wiki and halfpunch.org)")
    fix = _table(["Problem", "Likely cause", "Fix"], [
        "<tr><td>Your first click does nothing</td><td>It only focused the Roblox window</td><td>Click once inside the game before the match starts</td></tr>",
        "<tr><td>Your guard drops when you punch</td><td>The guard uses both buttons and a punch releases one</td><td>Raise both hands again after every string</td></tr>",
        "<tr><td>Punches fly past the head</td><td>You are too far away or not facing the target</td><td>Turn first, step to about one body length, then swing</td></tr>",
        "<tr><td>You cannot grab at all</td><td>Grabbing is still locked, or the cooldown is running</td><td>Join the community from the Upgrades menu, then wait out the timer</td></tr>",
        "<tr><td>You cannot click the top menus</td><td>The mouse is locked to the camera</td><td>Press V to free it, then V again</td></tr>",
        "<tr><td>You keep falling after you stand</td><td>Low stamina or a bad landing</td><td>Back off and let your energy come back before you re-enter</td></tr>"],
        "Half Punch control problems and fixes", sort=False)
    return f"""{_hero("Roblox game wiki · The Big G Studio", "Half Punch Controls: <b>PC, Controller &amp; Mobile</b>", "Every input for punching, guarding, grabbing, kicking and climbing in Half Punch, with the mistakes that make your swings miss.", "assets/halfpunch/official-thumb-blue-flame.webp")}
<div class="wrap hub-page sfa-page hp-page">
{_subnav(CONTROLS)}
<p class="lead">Half Punch has no button labelled "punch". You lift a hand, then you swing it, and the game turns the speed and angle of your swing into damage. That feels odd for the first few minutes, and it is the reason most new players whiff. This page lists every control we could confirm on PC, controller and mobile, explains the ones that trip people up and shows how to fix a swing that never connects. Every PC key below is reported by at least two guides, and the controller table matches the game's own help panel.</p>
<h2 id="pc">PC Controls</h2>
<p>On PC the mouse buttons are crossed over: the left button lifts your right hand and the right button lifts your left hand. While a hand is up, the mouse moves that arm, so a quick sweep is the punch. The game keeps a help panel on screen that you can hide with H, and it is worth leaving open for your first few matches. Tap a column to sort.</p>
{pc}
<p class="small">DZTecs and 9to5Gaming agree on this whole table. Keys marked halfpunch.org were also reported there. One guide claims the right mouse button throws the jab, but the others use a double-click, so we show the double-click.</p>
<h2 id="controller">Controller Controls</h2>
<p>The controller layout was transcribed from the game's own help panel by halfpunch.wiki and repeated by halfpunch.org, so it is the firmest of the three. Triggers do the fighting: hold one to raise that hand, tap it for a hook and double-tap it for a jab. There is no grab button, you reach with a raised hand and let go with Y plus the right stick.</p>
{pad}
<p class="small">The panel also lists wall-run and ledge inputs, for example flips off a wall. We show only the inputs that work anywhere; the wall moves are on the <a href="{COMBAT}#wall">combat page</a>.</p>
<h2 id="mobile">Mobile Controls</h2>
<p>Guides describe the standard Roblox touch layout: a virtual stick on the left, camera dragging on the right and on-screen buttons for grabbing and kicking where the game shows them. The game page does not list which devices are supported, so we do not promise a full button map. The advice repeated in two places is to lower your camera sensitivity first, because most missed punches on a phone are camera swings, not bad aim.</p>
<h2 id="mistakes">Control Mistakes That Make You Miss</h2>
{fix}
<p>Lock-on helps with aim. When you raise a hand, the camera locks onto a visible fighter within about 25 studs and puts a ring over them. Press R if you would rather aim yourself. See the <a href="{COMBAT}">combat page</a> for how to use these inputs in a fight, and the <a href="{GUIDE}">beginner guide</a> for a practice plan.</p>
<h2 id="unconfirmed">What Is Not Confirmed</h2>
<ul>
<li>The exact on-screen buttons for mobile appear in only one guide, so they are not listed.</li>
<li>The C key for first person is mentioned by one outlet only.</li>
<li>Combo input tables in one combos guide disagree with the in-game panel on how flips work, so we show the panel's version.</li>
</ul>
{_srcs_foot(["to5begin", "dztecs", "hporgctl", "hpwikictl", "hpgame", "rosen", "roonby", "vbee"])}
{_faq_sec("Half Punch Controls FAQ", controls_faq())}
</div>"""


# ============================ UPGRADES ============================
def upgrades_faq():
    return [
        ("How many upgrades are there in Half Punch?", "Eight levelled stats: Speed, Energy, Jump, Height, Damage, Strength, Grab Strength and Grab Cooldown. Grabbing itself is a separate free unlock that comes from joining The Big G Studio's community."),
        ("What is the best upgrade in Half Punch?", "Guides disagree on one winner. Several put Damage near the top, because faster knockouts mean faster coins, while others rank Energy or Speed first. Pick the stat that fixes your last loss."),
        ("How much does the first upgrade level cost?", "Twenty-five Robux, or 125 KO coins, on most rows. Height is the exception: it costs 49 Robux and has no coin option."),
        ("Can you buy upgrades without Robux?", "Yes. Every levelled row except Height has a coin button next to the Robux button. You pay with one or the other."),
        ("How do you unlock grabbing?", "Join The Big G Studio community. Press V, open Upgrades and press Join Community on the Grab row."),
        ("What does X2 Earnings do for upgrades?", "It doubles the Kill Coins and KO Coins you earn, so you reach each coin-bought level in about half the knockouts."),
        ("How long is Grab Cooldown at the start?", "Thirty seconds. Each level you buy shortens it."),
    ]


def upgrades_body():
    rows = []
    for name, label, mx, start, what, rbx, glyph, col in UPGRADE_ROWS:
        rows.append(f'<tr><th scope="row"><span class="sfa-nm">{thumb(glyph, name, col)}<span>{esc(name)}</span></span></th><td>{esc(label.title())}</td>'
                    f'<td data-sort="{mx}">{mx}</td><td>{esc(start)}</td><td>{esc(what)}</td><td data-sort="{rbx}">R$ {rbx}</td></tr>')
    ut = _table(["Upgrade", "Panel label", "Max level", "Starts at", "What it does", "First level (Robux)"], rows,
                "Half Punch upgrades, from the in-game panel (checked December 4, 2026)")
    costs = _table(["Item", "Robux", "Coins", "Reported by"], [
        "<tr><td>First level of most rows</td><td>25</td><td>125 KO</td><td>9to5Gaming, halfpunchroblox.wiki, halfpunch.wiki, Roblox Database</td></tr>",
        "<tr><td>Levels 3 and 4</td><td>35 each</td><td>—</td><td>halfpunch.wiki, Roblox Database</td></tr>",
        "<tr><td>Height, any level</td><td>49</td><td>Not offered</td><td>9to5Gaming, halfpunchroblox.wiki</td></tr>"],
        "Half Punch upgrade prices confirmed by two sources", sort=False)
    prio = _table(["If this keeps happening", "Buy", "Why", "Backed by"], [
        "<tr><td>You can't reach anyone, or you get run down</td><td>Speed</td><td>Movement decides who starts the fight</td><td>halfpunchroblox.wiki, Rosenberry Rooms</td></tr>",
        "<tr><td>You run dry in the middle of a fight</td><td>Energy</td><td>A bigger stamina pool keeps you swinging</td><td>halfpunchroblox.wiki, Roblox Database</td></tr>",
        "<tr><td>Your punches land but nobody goes down</td><td>Damage</td><td>KO power ends fights sooner and earns coins sooner</td><td>9to5Gaming, halfpunchroblox.wiki, Rosenberry Rooms</td></tr>",
        "<tr><td>You grab someone and they walk out of it</td><td>Grab Strength</td><td>It raises how well you hold a person</td><td>halfpunchroblox.wiki, Rosenberry Rooms</td></tr>",
        "<tr><td>You grab too rarely</td><td>Grab Cooldown</td><td>It starts at 30 seconds, so every level helps</td><td>9to5Gaming, halfpunchroblox.wiki</td></tr>"],
        "Half Punch upgrade priorities by problem", sort=False)
    return f"""{_hero("Roblox game wiki · The Big G Studio", "Half Punch Upgrades: <b>All 8 Stats &amp; Prices</b>", "Every Half Punch upgrade with its max level, starting value and first-level price, plus the free grab unlock and what to buy first.", "assets/halfpunch/official-thumb-pink-fighter.webp")}
<div class="wrap hub-page sfa-page hp-page">
{_subnav(UPGRADES)}
<p class="lead">Every knockout in Half Punch pays coins, and the upgrade menu is where those coins become a stronger fighter. There are eight levelled upgrades plus one free unlock for grabbing. Each upgrade row has two buttons, a Robux button that buys a level instantly and a coin button that spends KO or Kill coins, and you pay with one or the other. This page lists each stat's maximum level and starting value, the price of the first level and the order that guides suggest buying them in. The game has already been repriced once, so check the number on your own panel before you press anything.</p>
<h2 id="all">All Half Punch Upgrades</h2>
<p>Press V to free your mouse, then click Upgrades on the top bar. The panel scrolls, so you only see three rows at a time. Tap a column to sort. Values come from the in-game panel as read by two separate guides, and a dash means the sources disagree or only one gave a number.</p>
{ut}
<p class="small">Energy is called Stamina in some guides and menus. Height is only sold for Robux, and its effect is described two ways (a taller fighter in one guide, jump height in studs in two sibling fan wikis), so we do not state one.</p>
<h2 id="grab">The Free Grab Unlock</h2>
<p>When you first join, the Grab row on the Upgrades panel is locked. It says that grabbing players and objects and climbing walls are unavailable, and it shows a Join Community button. Joining The Big G Studio's Roblox community unlocks all of it. Every guide we read puts this first, because without it you cannot hold, lift or throw anyone, and you cannot climb. It costs nothing and takes under a minute, so do it before your first fight. The steps are in the <a href="{GUIDE}#grab">beginner guide</a>.</p>
<h2 id="costs">What Upgrades Cost</h2>
<p>Prices are the part that moves most, so treat these as a snapshot from the end of November and early December. The numbers that independent guides agree on are:</p>
{costs}
<p>The pattern is simple: the price rises as the level rises, and Height is always Robux-only. A tracker that reads Roblox's developer-product list counts twelve upgrade products between 25 and 300 Robux, which fits that pattern, but only one source gives prices for the top levels, so we do not list them.</p>
<h2 id="order">What to Buy First</h2>
<p>Guides give different orders, which is itself useful. Pick the one that matches the way you lose fights.</p>
{prio}
<p>If you have no particular problem yet, Damage and Energy are the usual first two buys: faster knockouts earn coins sooner, and a bigger stamina pool stops you running dry. Boosters such as the <a href="{SHOP}">X2 Earnings pass</a> make every coin level arrive faster. Spread your spending slowly: put Robux into one stat, play two rounds, then decide. Splitting it across four rows rarely changes anything you can feel.</p>
<h2 id="unconfirmed">What Is Not Confirmed</h2>
<ul>
<li><strong>Level-by-level multipliers</strong> such as the Damage curve are published by one outlet, so we left them out.</li>
<li><strong>Upgrade tokens.</strong> One guide lists four tokens (a basic and a premium upgrade token, a double-earnings token and a Monster token). No second source describes them, so they are not listed.</li>
<li><strong>Coin and Robux level split.</strong> One guide says levels 1 to 5 are coin levels and 6 to 10 are Robux-only. Others describe two buttons on every row, so we do not state a split.</li>
<li><strong>Top-level Robux prices</strong> above level 4, including a total to max one stat, come from a single tracker.</li>
</ul>
<p>Return to the <a href="{HUB}">Half Punch wiki home</a> or see the <a href="{COMBAT}">combat page</a> for how these stats show up in a fight.</p>
{_srcs_foot(["roblox", "to5upg", "to5wiki", "hproblox", "hpwikiupg", "rdb", "rosen", "hpgame"])}
{_faq_sec("Half Punch Upgrades FAQ", upgrades_faq())}
</div>"""


# ============================ PASSES ============================
def shop_faq():
    return [
        ("How many game passes does Half Punch have?", f"Five are on sale on Roblox as of December 4, 2026. They cost {PASS_TOTAL:,} Robux together."),
        ("What is the cheapest Half Punch game pass?", "Private Server Sandbox, at 39 Robux. It gives you a private server, which is where the bots are."),
        ("Does X2 Earnings cost 219 or 249 Robux?", "Roblox lists it at 219. Two guides still say 249, an earlier price; the pass was last edited on November 30."),
        ("How much is the PERMANENT Monster pass?", "4,999 Robux. It lets you become the Monster permanently, and you can toggle it in settings."),
        ("Can you play Half Punch against bots for free?", "No. Bots only appear in private servers, and a private server needs the 39-Robux Private Server Sandbox pass."),
        ("What does the Auras pass do?", "It unlocks the Aura tab and adds a glowing effect around your fighter. It costs 220 Robux and changes how you look, not how you fight."),
        ("Are game passes needed to win in Half Punch?", "No. Skill matters most, and every pass is optional. The only one that changes your progress is X2 Earnings, which doubles coins."),
    ]


def shop_body():
    rows = []
    for name, slug, rb, what, note in PASSES:
        rows.append(f'<tr><th scope="row"><span class="sfa-nm">{pass_thumb(slug, name)}<span>{esc(name)}</span></span></th><td data-sort="{rb}">{rb:,}</td>'
                    f'<td>{esc(what)}</td><td>{esc(note) or "—"}</td></tr>')
    pt = _table(["Game pass", "Robux", "What it does", "Notes"], rows, f"Half Punch game passes, from Roblox (checked {CHECKED_HUMAN})")
    val = _table(["Pass", "Best for", "Verdict"], [
        "<tr><td>Private Server Sandbox (39)</td><td>Practising grabs, jump kicks and spacing against bots</td><td>Best value. It is the only cheap way to train without real players interrupting you.</td></tr>",
        "<tr><td>X2 Earnings (219)</td><td>Players who grind coins for upgrades</td><td>Worth it if you play a lot, since every coin-bought upgrade arrives about twice as fast.</td></tr>",
        "<tr><td>Kill/Ko Custom Sound (89)</td><td>Fun and bragging rights</td><td>Cosmetic. You pick the sound that plays when you win a fight.</td></tr>",
        "<tr><td>Auras (220)</td><td>Looking flashy</td><td>Cosmetic. It changes your glow, not your damage.</td></tr>",
        "<tr><td>PERMANENT Monster (4,999)</td><td>Collectors and big spenders</td><td>Skip it unless you really want the form. It costs more than the other four combined by a wide margin.</td></tr>"],
        "Half Punch passes ranked by value", sort=False)
    return f"""{_hero("Roblox game wiki · The Big G Studio", "Half Punch Passes: <b>Prices &amp; What to Buy</b>", "All five Half Punch game passes with their Robux prices, what each one does and which are worth buying first.", "assets/halfpunch/passes-collage.webp")}
<div class="wrap hub-page sfa-page hp-page">
{_subnav(SHOP)}
<p class="lead">Half Punch is free, and its paid extras are few. Five game passes were on sale on {CHECKED_HUMAN}, from a 39-Robux private-server pass to a 4,999-Robux permanent Monster form. They cost {PASS_TOTAL:,} Robux together, and nearly all of that is the Monster. Only one pass speeds up your progress. The rest give you a place to practise, a cosmetic glow or a custom sound. Below you will find every pass with its price from Roblox's own listing, notes where guides disagree and a short plan for what to buy first.</p>
<h2 id="passes">All Half Punch Game Passes</h2>
<p>Tap a column to sort. The icons are the passes' own artwork from Roblox. A pass is bought once and stays on your account.</p>
{pt}
<p class="small">Descriptions are condensed from each pass's Roblox text. Prices were read from Roblox on {CHECKED_HUMAN}. The Private Server Sandbox icon is Roblox's own plain plus sign.</p>
<h2 id="value">Which Passes Are Worth It</h2>
<p>The price gap between these passes is huge, so ranking them by value is easier than it looks.</p>
{val}
<p>The four cheaper passes cost {PASS_TOTAL - 4999} Robux in total, while the Monster alone is 4,999. If you only spend once, spend 39. If you plan to play every day for weeks, add X2 Earnings next, because it is the only pass that touches your progress.</p>
<h2 id="order">What to Buy First</h2>
<ol class="steps">
<li><strong>Nothing for your first few matches.</strong> Join the community to unlock grabs, then see how the game feels. Our <a href="{GUIDE}">beginner guide</a> covers the free steps.</li>
<li><strong>Private Server Sandbox (39).</strong> Practise against bots until your spacing is solid.</li>
<li><strong>X2 Earnings (219)</strong>, if you want to level up faster. Read the <a href="{UPGRADES}">upgrades page</a> first so you know what the extra coins will buy.</li>
<li><strong>Cosmetics last.</strong> Auras and the custom sound change nothing about how you fight.</li>
</ol>
<h2 id="unconfirmed">What Is Not Confirmed</h2>
<ul>
<li><strong>Timed boosts.</strong> One tracker lists shop deals such as five minutes of invincibility (79 Robux) and five minutes as the Monster (149 Robux). No second source gives prices for them, so they are not in the table.</li>
<li><strong>The sandbox panel.</strong> One guide describes a full admin panel with flying, god mode and spawnable dummies for a pass it calls Private Server Plus. Our other sources do not describe that panel, so we only say the pass gives you a private server.</li>
<li><strong>What the Monster can do.</strong> Two sources say you can become the Monster. Neither lists its stats, so we do not.</li>
<li><strong>Off-sale items.</strong> Roblox's records show at least one other pass that is no longer on sale, with no second source, so it is not listed.</li>
</ul>
<p>Back to the <a href="{HUB}">Half Punch wiki home</a>, or read how <a href="{MAPS}#private">private servers</a> work.</p>
{_srcs_foot(["roblox", "bloxgg", "rdb", "hporg", "hpwiki", "rosen", "to5wiki"])}
{_faq_sec("Half Punch Passes FAQ", shop_faq())}
</div>"""



# ============================ COMBAT ============================
def combat_faq():
    return [
        ("Where should you hit in Half Punch?", "The head. Guides say head and neck hits are what knock people out, while body shots hurt less and leg hits mostly unbalance a fighter."),
        ("How do you throw someone in Half Punch?", "Unlock grabbing, grab with Q or E, then jump while holding them to lift them off the ground. Drop them on the floor or throw them into a wall or fence."),
        ("What is a jump kick?", "Jump, then press the kick key while you turn toward the target. A kick to the head can floor someone. Land on your feet, because a head-first landing can knock you out."),
        ("How do you climb walls in Half Punch?", "Grabbing must be unlocked. Reach for the wall with a hand, then hold the click and drag the mouse down to pull yourself up. Space jumps off or climbs over, and Ctrl drops you."),
        ("What is the difference between a KO and a kill?", "A KO is a knockout, and a kill is finishing someone off. The game counts them separately and pays KO coins and Kill coins."),
        ("How do you recover from a knockdown?", "Hold any movement direction to stand. If you are stuck, hold G to give up and press G again to respawn. You respawn about four seconds after being put down."),
        ("Why does my grab keep failing?", "Usually the cooldown, which starts at 30 seconds before upgrades. Grab after an opponent's punch has missed, not into a swing that is already moving, and wait out the timer before you try again."),
    ]


def combat_body():
    habits = _table(["Habit", "Why it loses", "Do this instead"], [
        "<tr><td>Sprinting everywhere</td><td>Sprinting and attacking spend stamina</td><td>Walk into range and keep energy for swings</td></tr>",
        "<tr><td>Grabbing into a swing</td><td>A grab does not interrupt a punch already moving</td><td>Grab after their punch whiffs</td></tr>",
        "<tr><td>Landing head-first</td><td>It can knock you out</td><td>Land on your feet after every jump and kick</td></tr>",
        "<tr><td>Practising in a crowded lobby</td><td>Seven players interrupt every drill</td><td>Use a private server with bots</td></tr>",
        "<tr><td>Staying in a guard</td><td>You spend stamina and never hit back</td><td>Guard, then trade</td></tr>",
        "<tr><td>Ignoring the third player</td><td>A pile-up punishes whoever is distracted</td><td>Fight at the edge and watch the entries</td></tr>"],
        "Half Punch habits that lose fights", sort=False)
    return f"""{_hero("Roblox game wiki · The Big G Studio", "Half Punch Combat: <b>Punches, Grabs &amp; Kicks</b>", "How a punch works, where to hit, how to grab and throw, when to kick and how to climb walls in Half Punch, with the habits that lose fights.", "assets/halfpunch/official-thumb-fire-punch.webp")}
<div class="wrap hub-page sfa-page hp-page">
{_subnav(COMBAT)}
<p class="lead">Combat in Half Punch is a physics puzzle. Nobody has a health bar you can grind down in a straight line: fighters are ragdolls, damage depends on how fast and where your fist lands, and the fight can swing in a single mistimed grab. This page breaks the fighting into five skills, punching, guarding, grabbing, kicking and wall play, and then lists the habits that cost new players the most fights. Every tip below was repeated by at least two guides, and the keys come from the <a href="{CONTROLS}">controls page</a>.</p>
<h2 id="punch">How a Punch Works</h2>
<p>A punch is two steps. First you lift a hand by holding a mouse button or a controller trigger. Then you swing: on PC you sweep the mouse, and on controller you tap the trigger for a hook. A double-click or double-tap throws a jab instead, which is a short straight punch and the safest way to test whether the target is in range. Hooks arc sideways and are the most reliable knockout punch for beginners, while jabs are quick and easy to land.</p>
<p>Because damage follows momentum, a lazy tap does very little and a committed sweep to the head can floor someone. Two guides also describe a stronger drill for people already in range: hold both mouse buttons and move the mouse side to side, which keeps both hands landing on the head. Treat it as a finisher, not an opener, since it leaves you wide open to a grab.</p>
<h2 id="aim">Where to Hit</h2>
<p>Head and neck hits are what end fights. Body shots hurt but rarely knock anyone out, so aim the cursor at the head as you close in. Once an opponent is on the floor, they cannot guard, so walking up and finishing the job works, though the other players in the server can punish you for ignoring them.</p>
<h2 id="guard">Guarding</h2>
<p>Raising both hands creates a high guard in front of your face: both mouse buttons on PC, both triggers on controller. It protects against head shots, which are the dangerous ones. The catch is that throwing a punch releases one button, so every attack drops your guard. Raise both hands again after each string, and do not stay in the guard for long, since stamina is limited.</p>
<h2 id="grab">Grabbing and Throwing</h2>
<p>You need to join The Big G Studio community before you can grab anything. After that, Q reaches with the left hand and E with the right, on PC, and on controller you raise a hand and let go with Y plus the right stick. One hand holds and drags a person. Using both hands together lifts them, and jumping while you hold them raises them off the floor so you can slam them down or throw them into a wall or fence. Fighters thrown at the edge of the arena can go over the fence, which is a quick way to end a fight.</p>
<p>Grabs have a cooldown, and it starts at 30 seconds before you buy any Grab Cooldown levels. Two guides give the same advice: grab right after an opponent's punch has swung past you, when their hands are empty, and do not grab into a swing that is already moving, because a grab does not interrupt it. If a grab fails, do not mash the key. The same press just whiffs again until the timer runs out.</p>
<h2 id="kick">Kicks and Aerial Moves</h2>
<p>Kicks come from F on PC and X on controller. A jump kick is the move most guides single out: jump, kick and turn toward the head. It can drop an opponent. In the air, W and S flip you forward or back and A and D roll you into a cartwheel, according to the game's help panel. The danger is the landing. A head-first landing from a jump or a kick can knock you out, which hands your opponent a free finish. Land on your feet, and practise against bots first.</p>
<h2 id="wall">Wall Play</h2>
<p>Walls and fences can be grabbed once grabbing is unlocked. When you hang from a ledge with one hand, open the other hand to reach higher. To pull yourself up, hold the click for the hanging arm and drag the mouse down. On a wall, Space jumps off or climbs over and Ctrl drops you. Players climb to gain height before a kick, since extra air time gives the kick more spin and force. The wall jump can be tricky at first, so try it a few times before you rely on it in a live fight.</p>
<h2 id="down">When You Are Down</h2>
<p>A normal knockdown leaves you on the floor with a DOWN prompt. Hold any movement direction and your character gets up. If you are stunned or being stomped and cannot recover, hold G to give up, then press G again to respawn instead of feeding the other fighter a kill. A respawn takes about four seconds after you go down. Spamming buttons while you are ragdolled does nothing. Let the movement settle, step away from the pile and re-enter on your terms.</p>
<h2 id="mistakes">Habits That Lose Fights</h2>
{habits}
<p>For a step-by-step practice plan, read the <a href="{GUIDE}">beginner guide</a>, and see which stats help each skill on the <a href="{UPGRADES}">upgrades page</a>.</p>
<h2 id="unconfirmed">What Is Not Confirmed</h2>
<ul>
<li><strong>Named combos.</strong> One guide lists seven named combos with exact inputs. The in-game panel and other guides disagree with some of them, so we describe the moves but not the combo names.</li>
<li><strong>Damage zones and broken limbs.</strong> One outlet explains a damage-by-body-part system and broken bones. Nobody else does, so we only say that head hits end fights.</li>
<li><strong>Spawn protection length.</strong> One guide says three seconds. We have no second source.</li>
</ul>
{_srcs_foot(["to5begin", "to5wiki", "dztecs", "rosen", "roonby", "hporgctl", "vbee", "vid"])}
{_faq_sec("Half Punch Combat FAQ", combat_faq())}
</div>"""


# ============================ MAPS ============================
def maps_faq():
    return [
        ("How many maps does Half Punch have?", "Two public maps: Arena and Rooftops. Players vote for the next map when a round ends."),
        ("How long is a Half Punch round?", "About ten minutes. The timer starts near 10:00, and when it reaches zero a vote screen offers the next map."),
        ("How many players are in a Half Punch server?", "Up to seven. Public servers contain real players only."),
        ("How do you play Half Punch with bots?", "Join a private server. The developer's description says that is where the bots are, and a private server needs the 39-Robux Private Server Sandbox pass."),
        ("What is the Rooftops map?", "A fight on city rooftops, one of the two maps offered in the vote between rounds."),
        ("How fast do you respawn in Half Punch?", "About four seconds after you go down, or sooner if you hold G."),
    ]


def maps_body():
    mt = _table(["Map", "What it is", "Our read on what matters", "Reported by"], [
        "<tr><td>Arena</td><td>An enclosed fighting pit with a wooden fence at its edge and a sand-coloured floor</td><td>The fence limits where people can run, so throws and grabs against it make strong finishers</td><td>DZTecs, halfpunch.org, Vacancy Bee</td></tr>",
        "<tr><td>Rooftops</td><td>Fighting on the roofs of city buildings</td><td>Ledges and drops are in play, which makes throws and wall climbing more valuable</td><td>9to5Gaming, DZTecs</td></tr>"],
        "Half Punch maps confirmed by two sources", sort=False)
    return f"""{_hero("Roblox game wiki · The Big G Studio", "Half Punch Maps, Modes <b>&amp; Private Servers</b>", "The two Half Punch maps, how rounds and map votes work, how many players fit in a server and how to get bots in a private server.", "assets/halfpunch/official-thumb-flying-kick.webp")}
<div class="wrap hub-page sfa-page hp-page">
{_subnav(MAPS)}
<p class="lead">Half Punch keeps its structure simple. You spawn into a shared map with up to six other fighters, brawl until the round timer runs out, vote on the next map and start again. Only two public maps are confirmed, Arena and Rooftops, and they play differently: one is a walled brawling pit and the other is a city skyline. This page covers both maps, the round loop, public and private servers, and how to practise against bots without anyone interrupting you.</p>
<h2 id="maps">The Two Maps</h2>
{mt}
<p>The official artwork shows stone castle walls, torches and fortress courtyards, but the guides that describe the maps in play list only the two above, so we do not name a third. One guide also mentions a plain Baseplate map in private servers; no second source does, so it is not listed. The last column of the table is our own reading of the sources, not a figure from the game.</p>
<h2 id="rounds">Rounds and Map Votes</h2>
<p>A round lasts around ten minutes. The map name and a countdown sit at the top of the screen, and when the timer hits zero a vote screen offers Arena and Rooftops. Players vote, and the countdown resets so everyone drops straight back into the fight. You respawn about four seconds after you go down, and you can skip the wait by pressing G. Two tallies run in the background: knockouts, which pay KO coins, and kills, which pay Kill coins. You spend those coins on the <a href="{UPGRADES}">upgrades</a> that make you faster, tougher and harder to throw.</p>
<h2 id="servers">Public Servers</h2>
<p>Public servers hold up to seven players, all human. That number matters more than it sounds: with seven fighters, almost every duel gets a third party within a few seconds. A sensible habit is to fight at the edge of a pile, not in the middle, and to circle so your camera sees who is coming. If you want a clean duel against one person, ask a friend to join you, because a public lobby will not give you one.</p>
<h2 id="private">Private Servers and Bots</h2>
<p>The developer's own description says it directly: join a private server if you want to play with bots. A private server needs the <a href="{SHOP}">Private Server Sandbox pass</a> at 39 Robux, and the pass is a one-off purchase, not a free Roblox setting. Inside, you get a quiet place to drill the moves from the <a href="{COMBAT}">combat page</a>. A good routine is five minutes of movement and punches only, five minutes of grabs, then a handful of deliberate jump kicks while counting how many land. Bot behaviour and the number of bots are not documented, so do not expect a particular setup.</p>
<h2 id="tips">Tips for Each Map</h2>
<ul>
<li><strong>Arena:</strong> keep open floor behind you until you want to throw someone into the fence. A grab that ends at the fence is hard to escape.</li>
<li><strong>Rooftops:</strong> watch your footing. Ledges decide fights, and a hanging fighter can use a free hand to climb back, as the <a href="{COMBAT}#wall">combat page</a> explains.</li>
<li><strong>Both maps:</strong> vote for the map where your build is stronger. A grab-heavy fighter has more to work with near a fence, and a thrower with Strength upgrades has more to work with near drops. These two tips are our reading, not data from the game.</li>
</ul>
<h2 id="unconfirmed">What Is Not Confirmed</h2>
<ul>
<li><strong>Game modes.</strong> One guide lists Free For All, 1v1, 2v2 and 3v3. No second source does, so we do not list modes.</li>
<li><strong>The vote key bindings.</strong> One outlet names the keys, so we leave them out.</li>
<li><strong>Global events.</strong> A single guide mentions server-wide events that boost earnings. Without a second source, they are not listed.</li>
</ul>
{_srcs_foot(["roblox", "to5wiki", "to5upg", "dztecs", "hporgctl", "vbee", "hporg"])}
{_faq_sec("Half Punch Maps and Servers FAQ", maps_faq())}
</div>"""


# ============================ write ============================
CSS = r"""
/* ===== Half Punch wiki ===== */
.hp-page .sfa-th-real img{object-fit:cover}
.hp-page .sfa-nm{display:flex;align-items:center;gap:10px}
"""


def write_pages(page, write, BASE, ORG, PERSON):
    crumbs = [("Home", "index.html"), ("Games", "games.html"), (GAME_NAME, HUB)]
    paths = []
    t = "Half Punch Wiki: Controls, Upgrades & Passes"
    d = "Half Punch wiki: PC and controller controls, 8 upgrades, 5 game passes, combat tips, maps, private servers and a beginner guide, all two-source checked."
    _check(t, d, HUB)
    vid, vtitle, vch, vdate = VIDEO
    og = "assets/halfpunch/official-thumb-pink-fighter.webp"
    pages = [(CONTROLS, "Controls"), (UPGRADES, "Upgrades"), (SHOP, "Passes & shop"), (COMBAT, "Combat"), (MAPS, "Maps & servers"), (GUIDE, "Beginner guide"), (CODES, "Codes")]
    ld = [
        {"@context": "https://schema.org", "@type": "CollectionPage", "name": t, "description": d, "url": BASE + HUB, "datePublished": CHECKED,
         "dateModified": CHECKED, "author": PERSON, "publisher": ORG, "about": _game_ld(), "primaryImageOfPage": BASE + og},
        dict({"@context": "https://schema.org"}, **_game_ld(), image=BASE + og, description="A free Roblox physics fighting game by The Big G Studio, inspired by Half Sword: raise and swing each arm, grab, kick and knock out up to six other players."),
        {"@context": "https://schema.org", "@type": "ItemList", "name": "Half Punch wiki pages", "numberOfItems": len(pages), "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "url": BASE + p} for i, (p, n) in enumerate(pages)]},
        {"@context": "https://schema.org", "@type": "VideoObject", "name": vtitle, "description": f"Half Punch tips and tricks by {vch}.",
         "thumbnailUrl": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg", "uploadDate": vdate, "embedUrl": f"https://www.youtube.com/embed/{vid}", "contentUrl": f"https://www.youtube.com/watch?v={vid}"},
        _faq_ld(hub_faq()),
    ]
    write(HUB, page(HUB, t, d, crumbs, hub_body(), active=HUB, og_type="website", image=BASE + _ver(og),
                    image_alt="Official Half Punch artwork of a masked fighter with glowing pink fists in front of a castle", ld=ld).replace("<body>", '<body class="home sfa">', 1))
    paths.append(HUB)
    specs = [
        (CONTROLS, "Half Punch Controls: PC, Controller & Mobile",
         "Every Half Punch control for PC, controller and mobile: punch, guard, jab, grab, kick and climb inputs, plus fixes for missed swings. Learn the controls now!",
         controls_body(), "Controls", "assets/halfpunch/official-thumb-blue-flame.webp", "Official Half Punch artwork of two fighters trading a blue-flame punch",
         "Half Punch controls", [(r[0], "") for r in PC_ROWS], controls_faq()),
        (UPGRADES, "Half Punch Upgrades: All 8 Stats & Prices",
         "All 8 Half Punch upgrades with max levels, starting values and first-level Robux prices, plus the free grab unlock and what to buy first. See the list!",
         upgrades_body(), "Upgrades", "assets/halfpunch/official-thumb-pink-fighter.webp", "Official Half Punch artwork of a masked fighter with glowing pink fists",
         "Half Punch upgrades", [(r[0], "") for r in UPGRADE_ROWS], upgrades_faq()),
        (SHOP, "Half Punch Game Passes & Prices (December 2026)",
         "All 5 Half Punch game passes with Robux prices, what each one does and which are worth buying, from the 39 Robux private server to the Monster. See prices!",
         shop_body(), "Passes & shop", "assets/halfpunch/passes-collage.webp", "Collage of the official Half Punch game pass icons",
         "Half Punch game passes", [(p[0], "") for p in PASSES], shop_faq()),
        (COMBAT, "Half Punch Combat: Punches, Grabs & Kicks",
         "Learn how Half Punch combat works: hooks, jabs, guarding, grabs and throws, jump kicks, wall climbing and the habits that lose fights. Win more fights today!",
         combat_body(), "Combat", "assets/halfpunch/official-thumb-fire-punch.webp", "Official Half Punch artwork of a fire-wrapped punch landing",
         "Half Punch combat skills", [(n, "") for n in ("Punching", "Guarding", "Grabbing", "Kicking", "Wall play")], combat_faq()),
        (MAPS, "Half Punch Maps, Rounds & Private Servers",
         "The two Half Punch maps, Arena and Rooftops, how rounds and map votes work, server size and how to play against bots in a private server. Read the guide!",
         maps_body(), "Maps & servers", "assets/halfpunch/official-thumb-flying-kick.webp", "Official Half Punch artwork of a fighter kicked through the air",
         "Half Punch maps", [("Arena", ""), ("Rooftops", "")], maps_faq()),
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
        print("halfpunch", p)
    return paths, CHECKED
