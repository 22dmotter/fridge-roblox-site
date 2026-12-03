"""Homepage (index.html) layout: one hero, then six sections that each use the same heading, intro
and card styles. build.py calls build_home(env) after the guides, codes and games data exist.
Slug lists live here so the page can be re-curated without touching build.py."""

HOME_MOD = "2026-12-03"              # last time the homepage layout/content was edited (ISO, shown as Last updated)
HOME_MOD_HUMAN = "December 3, 2026"
TRENDING_CHECKED_HUMAN = "December 3, 2026"   # date the trending picks were checked against Roblox's charts

TRENDING_CARDS = ["snipe-for-animals-guide", "snipe-for-animals-codes", "anime-crusaders-x-codes"]
TRENDING_MORE = ["sols-rng-ado-event-guide", "sols-rng-codes"]
CODES_CARDS = ["anime-dice-codes", "huzz-valley-codes", "rivals-codes", "the-forge-codes", "fisch-codes", "99-nights-in-the-forest-codes"]
POPULAR_CARDS = ["unlock-fps-roblox", "the-forge-armor-guide", "blox-fruits-codes", "murder-mystery-2-codes",
                 "equip-multiple-accessories-roblox", "the-forge-races-guide"]
POPULAR_MORE = ["roblox-shaders", "fisch-macro", "the-forge-ores"]
GAMES_VISIBLE = 24
CODES_HUB = "roblox-codes-november-2026"   # slug kept so the live URL does not change

# (tag page, heading, blurb, pick-links). Blurbs only state what each page type does.
TOPICS = [
    ("tag-codes.html", "Codes", "Every codes page lists a code as working only when two sources agree, and says so when a game has no codes.",
     [CODES_HUB, "steal-an-egg-codes", "adopt-me-codes"]),
    ("tag-guides.html", "Guides", "Step-by-step walkthroughs, from The Forge and Scrooms to Roblox account, safety and voice chat settings.",
     ["how-to-turn-on-voice-chat-roblox", "roblox-parental-controls-guide", "bloxstrap-guide"]),
    ("tag-events.html", "Events", "Event coverage that separates confirmed details from leaks and rumors.",
     ["roblox-christmas-event-2026-leak", "roblox-hollow-event-guide", "steal-an-egg-candy-corn"]),
    ("tag-tips.html", "Tips", "Short, practical pages: speed and leveling tricks, beginner tips, and safe ways to fix FPS and lag.",
     ["steal-an-egg-speed-guide", "fix-roblox-lag", "how-to-afk-in-roblox"]),
    ("tag-macro.html", "Macros", "What macros and auto clickers are and the ban risk. Every page carries a Roblox Terms of Use and malware warning, and Fridge is not affiliated with any macro vendor.",
     ["what-is-a-roblox-macro", "fisch-exopanda-macro", "is-macroing-allowed-in-fisch"]),
    ("guides.html", "All guides", "Search and filter the whole library by game, topic or keyword.",
     ["games.html", "about.html"]),
]
TOPIC_CAT = {"Codes": "Codes", "Guides": "Guides", "Events": "Events", "Tips": "Tips", "Macros": "Macro"}

CSS = r"""
/* Homepage: one hero + six sections sharing the same heading, intro and card styles */
.home-hero{padding:26px 0 4px}
.home-hero h1{font-size:clamp(1.85rem,5.6vw,2.7rem);margin:.3em 0 .25em}
.home-hero .home-lede{color:#cfe0ec;font-size:1.05rem;max-width:62ch;margin:0 0 6px}
.home-hero .home-byline{color:var(--mut);font-size:.88rem;margin:0 0 16px;max-width:none}
.home-hero .home-byline a{color:var(--acc2)}.home-hero .home-byline strong{color:var(--acc)}
.home-search{display:flex;gap:8px;max-width:620px;margin:0 0 12px}
.home-search input{flex:1;min-width:0;background:var(--bg2);border:1px solid var(--line);color:var(--txt);border-radius:999px;padding:11px 18px;font:inherit}
.home-search input:focus{outline:2px solid var(--acc);border-color:transparent}
.home-search button{border:0;cursor:pointer;border-radius:999px;background:var(--acc);color:var(--ink);font:inherit;font-weight:800;padding:0 20px}
.home-search button:hover{background:var(--accd)}
.chips{display:flex;flex-wrap:wrap;gap:8px;list-style:none;margin:0;padding:0}
.chips a{display:inline-block;background:var(--bg2);border:1px solid var(--line);border-radius:999px;padding:6px 13px;font-size:.88rem;font-weight:600;text-decoration:none;color:var(--txt)}
.chips a:hover,.chips a:focus-visible{border-color:var(--acc);color:var(--acc)}
.home-hero .home-cta{display:flex;flex-wrap:wrap;align-items:center;gap:10px 14px;margin:16px 0 4px}
.home-hero .home-cta .btn{margin:0;font-size:1rem;padding:10px 20px}
.home-hero .hub-stats{margin:0}
.home-sec{margin:44px 0 0}
.home-sec .sec-h{margin:0 0 8px}
.home-sec .sec-h h2{margin:0;font-size:1.5rem;padding-left:12px;border-left:4px solid var(--acc)}
.home-sec .sec-intro{margin:0 0 16px;color:var(--mut);max-width:80ch;font-size:.95rem}
.home-sec .also{margin:14px 0 0;font-size:.9rem;color:var(--mut)}
.home-sec .also a{font-weight:600;text-decoration:none}.home-sec .also a:hover{text-decoration:underline}
.card .flag{font-size:.8rem;font-weight:800;color:var(--acc);margin-bottom:-2px}
.home-sec .game-icons{margin:0}
.more-games{margin-top:14px}
.more-games summary{cursor:pointer;display:inline-block;font-weight:700;color:var(--acc);padding:6px 0}
.more-games .game-icons{margin-top:14px}
.topics{display:grid;gap:14px;margin-top:14px;grid-template-columns:1fr}
.topic{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:16px 18px;display:flex;flex-direction:column;gap:8px;transition:border-color .15s}
.topic:hover{border-color:var(--accd)}
.topic h3{margin:0;font-size:1.08rem}.topic h3 a{color:var(--txt);text-decoration:none}.topic h3 a:hover{color:var(--acc)}
.topic h3 small{color:var(--mut);font-weight:600;font-size:.8rem;margin-left:6px}
.topic p{margin:0;color:var(--mut);font-size:.93rem}
.topic ul{margin:auto 0 0;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:4px 14px;font-size:.9rem}
.topic ul a{font-weight:600;text-decoration:none}.topic ul a:hover{text-decoration:underline}
.home-about{display:grid;gap:18px;background:var(--bg2);border:1px solid var(--line);border-radius:var(--r);padding:20px}
.home-about .ha-head{display:flex;gap:14px;align-items:center}.home-about .ha-head img{flex:0 0 56px;border-radius:14px}
.home-about h2{margin:0;font-size:1.5rem}
.home-about p{margin:0 0 10px;color:#cfe0ec}
.home-about .trust{margin:0;padding-left:20px;color:var(--mut);font-size:.93rem}.home-about .trust li{margin:4px 0}
.home-about .ha-cta{display:flex;flex-wrap:wrap;gap:10px;align-items:center}.home-about .ha-cta .btn{margin:0}
@media(min-width:640px){.topics{grid-template-columns:repeat(2,1fr)}}
@media(min-width:900px){.topics{grid-template-columns:repeat(3,1fr)}.home-hero{padding-top:36px}
.home-about{grid-template-columns:1.5fr 1fr;gap:28px;padding:26px;align-items:start}}
"""

def build_home(env):
    esc, human, card, game_icon = env["esc"], env["human"], env["card"], env["game_icon"]
    BY, guides, all_games, counts = env["BY"], env["guides"], env["all_games"], env["code_counts"]
    SUB, YT, email_link, codes_checked = env["SUB"], env["YT"], env["email_link"], env["codes_checked"]

    def link(slug):
        if slug.endswith(".html"):
            return slug, {"games.html": "Browse by game", "about.html": "About Fridge"}.get(slug, slug)
        g = BY[slug]
        return slug + ".html", g["h1"].split(":")[0].split(" (")[0]

    def links(slugs, sep=" · "):
        out = []
        for s in slugs:
            if s.endswith(".html") or s in BY:
                u, t = link(s)
                out.append(f'<a href="{u}">{esc(t)}</a>')
            elif s == "the-forge-ores":
                out.append('<a href="the-forge-ores.html">The Forge ores list (114 ores)</a>')
        return sep.join(out)

    def badge(slug):
        g = BY[slug]
        c = counts.get(slug, g.get("code_count"))
        if g["cat"] != "Codes" or slug == CODES_HUB:
            return None
        if c is None:
            return None
        return f"{c} working code{'s' if c != 1 else ''}" if c else "No active codes"

    def cards(slugs):
        return "".join(card(BY[s], "h3", excerpt=True, updated=True, extra=badge(s)) for s in slugs if s in BY)

    def sec(sid, title, intro, body, more_href=None, more_text=None, after=""):
        right = f'<a href="{more_href}">{more_text} →</a>' if more_href else ""
        return (f'<section class="home-sec" aria-labelledby="{sid}"><div class="sec-h"><h2 id="{sid}">{title}</h2>{right}</div>'
                + (f'<p class="sec-intro">{intro}</p>' if intro else "") + body + after + '</section>')

    n_codes = sum(1 for g in guides if g["cat"] == "Codes")
    n_games = len({g["game"] for g in guides if g["game"] != "Roblox"})

    hero = f"""<section class="hero home-hero"><div class="wrap">
<p class="tag">Roblox codes · guides · events</p>
<h1>Roblox Codes &amp; Guides by <b>Fridge</b></h1>
<p class="home-lede">Working Roblox codes, step-by-step guides and event coverage from the Fridge YouTube channel. Every code and stat is checked against at least two sources.</p>
<p class="home-byline">By <a href="about.html" rel="author">Daniel Motter (Fridge)</a> · <strong>Last updated: <time datetime="{HOME_MOD}">{HOME_MOD_HUMAN}</time></strong></p>
<form class="home-search" action="guides.html" method="get" role="search"><label class="skip" for="home-q">Search all guides</label><input id="home-q" name="q" type="search" placeholder="Search guides, e.g. Fisch rods, Blox Fruits codes…" autocomplete="off"><button type="submit">Search</button></form>
<ul class="chips" aria-label="Quick links"><li><a href="{CODES_HUB}.html">All codes</a></li><li><a href="roblox-the-forge.html">The Forge</a></li><li><a href="roblox-fisch.html">Fisch</a></li><li><a href="tag-macro.html">Macros</a></li><li><a href="guides.html">All guides</a></li><li><a href="games.html">All games</a></li></ul>
<div class="home-cta"><a class="btn yt-sub" href="{SUB}" rel="noopener" target="_blank">Subscribe on YouTube</a>
<ul class="hub-stats"><li><strong>{len(guides)}</strong> guides</li><li><strong>{n_codes}</strong> codes pages</li><li><strong>{n_games}</strong> games</li></ul></div>
</div></section>"""

    trending = sec("trend-h", "Trending this week",
        f"Guides for the games climbing Roblox's Top Trending and Top Playing Now charts, checked on {TRENDING_CHECKED_HUMAN}.",
        f'<div class="grid">{cards(TRENDING_CARDS)}</div>', "games.html", "All games",
        after=f'<p class="also">Also trending: {links(TRENDING_MORE)}</p>')

    latest_codes = sec("codes-h", "Latest codes",
        f"Codes pages rechecked on {codes_checked}. Each one lists a code as working only when two sources agree.",
        f'<div class="grid">{cards(CODES_CARDS)}</div>', CODES_HUB + ".html", "Codes hub",
        after=f'<p class="also">The <a href="{CODES_HUB}.html">Roblox codes hub</a> lists every codes page with its working-code count. <a href="tag-codes.html">Browse all codes pages</a>. Blox Fruits and Murder Mystery 2 codes are under Most popular below.</p>')

    popular = sec("pop-h", "Most popular guides",
        "The pages readers open most, from this site's own analytics over the last four weeks.",
        f'<div class="grid">{cards(POPULAR_CARDS)}</div>', "guides.html", "All guides",
        after=f'<p class="also">Also popular: {links(POPULAR_MORE)}</p>')

    vis = all_games[:GAMES_VISIBLE]
    rest = all_games[GAMES_VISIBLE:]
    games_body = f'<div class="game-icons">{"".join(game_icon(i) for i in vis)}</div>'
    if rest:
        games_body += (f'<details class="more-games"><summary>Show the other {len(rest)} games</summary>'
                       f'<div class="game-icons">{"".join(game_icon(i) for i in rest)}</div></details>')
    games_body += '<p class="also small">Game icons © their Roblox developers. Not affiliated with Roblox Corporation or any game studio.</p>'
    by_game = sec("game-h", "Browse by game",
        f"{len(all_games)} games, each with a hub, a walkthrough or a codes page. The Forge and Fisch have full hubs.",
        games_body, "games.html", "All games")

    tiles = ""
    for href, name, blurb, picks in TOPICS:
        cat = TOPIC_CAT.get(name)
        n = sum(1 for g in guides if g["cat"] == cat and not g.get("robots")) if cat else len(guides)
        tiles += (f'<div class="topic"><h3><a href="{href}">{name}</a><small>{n} pages</small></h3><p>{blurb}</p>'
                  f'<ul>' + "".join(f'<li>{links([p])}</li>' for p in picks) + '</ul></div>')
    topics = sec("topic-h", "Browse by topic", None, f'<div class="topics">{tiles}</div>')

    about = f"""<section class="home-sec" aria-labelledby="about-h"><div class="home-about">
<div><div class="ha-head"><img src="assets/logo.svg" alt="Fridge logo" width="56" height="56" loading="lazy"><h2 id="about-h">About Fridge</h2></div>
<p>Fridge is Daniel Motter's Roblox YouTube channel (<a href="{YT}" rel="noopener" target="_blank">@Fridgetherealone</a>). He has been an independent Roblox creator since August 2025, and the channel passed 30,000 subscribers in October 2026. This site is the written companion to the videos, so you can copy codes, check tables and skim steps without scrubbing through a video.</p>
<div class="ha-cta"><a class="btn yt-sub" href="{YT}/videos" rel="noopener" target="_blank">Watch Fridge's videos</a><a class="btn ghost" href="about.html">How we research guides</a></div></div>
<ul class="trust"><li>A code, stat or date is published as fact only when two independent sources agree.</li><li>Every guide shows a last-updated date and lists its sources.</li><li>Found something out of date? <a href="contact.html">Send a correction</a> or email {email_link()}.</li><li>Fridge is not affiliated with Roblox Corporation. Read the <a href="disclaimer.html">disclaimer</a>.</li></ul>
</div></section>"""

    body = hero + '<div class="wrap">' + trending + latest_codes + popular + by_game + topics + about + '</div>'
    return body
