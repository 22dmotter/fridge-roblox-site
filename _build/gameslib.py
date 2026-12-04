"""Games library (games.html): the same hero and sticky bar as the codes hub, then a simple icon grid.

Every number is counted from the game catalog and guide list at build time. The grid stays icon-plus-name
(with a short guides/codes count), never large cards. build.py calls build_games(env) once the catalog
and code counts exist."""

SLUG = "games.html"
TITLE = "Roblox Games: Wikis, Guides & Codes | Fridge"
DESC = ("Browse every Roblox game on Fridge: One Block Horrors But Gun, The Forge, Fisch and Snipe For Animals wikis, "
        "plus codes and guides. Pick a game now!")
H1 = "Roblox Games on Roblox Guides"

CSS = r"""
/* ===== Games library (body.cxp on games.html) ===== */
.cx-chip{font:inherit;font-size:.84rem;font-weight:600;cursor:pointer}
.cx-chip[aria-pressed=true]{color:#fff;border-color:var(--acc);box-shadow:inset 0 -2px 0 var(--acc);background:#1a2634}
.gx .game-icons{margin:0}
body.home.cxp .gx .game-icons{grid-template-columns:repeat(3,1fr);gap:16px 10px;margin:0}
body.cxp .gx .game-icon-meta{display:block;line-height:1.25;max-width:11em}
.gx-popular{max-width:74ch;color:#b3c4d2;font-size:.95rem;line-height:1.6}
.gx-popular a{color:#e6eef5;font-weight:600;text-decoration:none;border-bottom:1px solid var(--hl2)}
.gx-popular a:hover{color:var(--acc);border-color:var(--acc)}
.gx .credit{margin:18px 0 0;font-size:.78rem;color:#7f93a4}
@media(min-width:640px){body.home.cxp .gx .game-icons{grid-template-columns:repeat(5,1fr);gap:18px 14px}}
@media(min-width:900px){body.home.cxp .gx .game-icons{grid-template-columns:repeat(6,1fr)}}
@media(min-width:1100px){body.home.cxp .gx .game-icons{grid-template-columns:repeat(8,1fr)}}
@media(max-width:759px){.cx-stats{grid-template-columns:repeat(2,minmax(0,1fr))}.cx-stats li{padding:8px 12px}.cx-stats b{font-size:1.1rem}}
"""


def build_games(env):
    esc, human = env["esc"], env["human"]
    BY, guides, all_games = env["BY"], env["guides"], env["all_games"]
    game_of, g_mod, counts = env["game_of"], env["g_mod"], env["code_counts"]
    CBL, popular, hub_names = env["CBL"], env["popular"], env["hub_names"]
    letter_key = CBL.letter_key

    pages_by = {}
    for g in guides:
        if g.get("robots"):
            continue
        name = game_of(g)
        if name == "Roblox":
            continue
        pages_by.setdefault(name, []).append(g)

    rows = []
    for it in all_games:
        name = it["name"]
        pages = pages_by.get(name, [])
        n_guides = sum(1 for g in pages if g["cat"] != "Codes")
        code_pages = [g for g in pages if g["cat"] == "Codes"]
        n_code_pages = len(code_pages)
        working = None
        if code_pages:
            # Use the count already checked against each codes page; never invent a number.
            vals = [counts.get(g["slug"], g.get("code_count")) for g in code_pages]
            nums = [v for v in vals if v is not None]
            working = sum(nums) if nums else None
        kinds = []
        if name in hub_names:
            kinds.append("hub")
        if n_guides:
            kinds.append("guides")
        if n_code_pages:
            kinds.append("codes")
        letter = letter_key(name)
        search = " ".join([name, " ".join(kinds), "game wiki wikis" if "hub" in kinds else "",
                           "walkthrough guide" if n_guides else "", "codes" if n_code_pages else ""]).lower()
        latest = max((g_mod(g) for g in pages), default=None)
        gid = "g-" + it["hub"].replace(".html", "")
        rows.append(dict(it=it, name=name, letter=letter, kinds=kinds, search=search, gid=gid,
                         n_guides=n_guides, n_code_pages=n_code_pages, working=working, latest=latest, pages=pages))

    n_games = len(rows)
    n_guides = sum(r["n_guides"] for r in rows)
    n_codes = sum(r["n_code_pages"] for r in rows)
    dated = [r["latest"] for r in rows if r["latest"]]
    latest = max(dated) if dated else env.get("today")

    def meta(r):
        bits = []
        if r["n_guides"]:
            bits.append(f'{r["n_guides"]} guide{"s" if r["n_guides"] != 1 else ""}')
        if r["working"]:
            bits.append(f'{r["working"]} code{"s" if r["working"] != 1 else ""}')
        elif r["n_code_pages"] and r["working"] == 0:
            bits.append("No active codes")
        elif r["n_code_pages"]:
            bits.append("Codes page" if r["n_code_pages"] == 1 else f'{r["n_code_pages"]} codes pages')
        if not bits:
            n = r["it"].get("count") or 0
            bits.append(f'{n} page{"s" if n != 1 else ""}' if n else "")
        return " · ".join(b for b in bits if b)

    def icon(r):
        it = r["it"]
        name = esc(r["name"])
        if it["img"]:
            art = (f'<span class="game-icon-art"><img src="{esc(it["img"])}" alt="" width="512" height="512" loading="lazy"></span>')
        else:
            art = (f'<span class="game-icon-art game-icon-ph" style="--ph:{it["color"]}" aria-hidden="true">{esc(it["initials"])}</span>')
        line = meta(r)
        small = f'<small class="game-icon-meta">{esc(line)}</small>' if line else ""
        kind = " ".join(r["kinds"])
        return (f'<a class="game-icon" id="{r["gid"]}" href="{it["hub"]}" title="{name}" data-card data-kind="{esc(kind)}" data-search="{esc(r["search"])}">'
                f'{art}<span class="game-icon-name">{name}</span>{small}</a>')

    def top_link():
        return '<a class="sx-top" href="#top">Back to top <span aria-hidden="true">↑</span></a>'

    def sec(sid, title, intro, items, extra_cls=""):
        if not items:
            return ""
        body = f'<div class="game-icons">{"".join(icon(r) for r in items)}</div>'
        intro_h = f'<p class="sx-intro">{intro}</p>' if intro else ""
        return (f'<section class="sx gx" id="{sid}" aria-labelledby="{sid}-h" data-cx-sec>'
                f'<div class="sx-h"><h2 id="{sid}-h">{title}</h2>{top_link()}</div>{intro_h}{body}</section>')

    hubs = [r for r in rows if "hub" in r["kinds"]]
    rest = [r for r in rows if "hub" not in r["kinds"]]
    # Keep the catalog's coverage-first order inside each letter group.
    letters = []
    seen = []
    for r in rest:
        if r["letter"] not in seen:
            seen.append(r["letter"])
    seen.sort(key=lambda L: (L == "0-9", L))
    for L in seen:
        group = [r for r in rest if r["letter"] == L]
        label = L if L != "0-9" else "0–9"
        letters.append(sec("letter-" + L, label, None, group))

    def fchip(filt, label, n):
        pressed = "true" if filt == "all" else "false"
        return (f'<li><button type="button" class="cx-chip is-text" data-filter="{esc(filt)}" aria-pressed="{pressed}">'
                f'{esc(label)} <small>{n}</small></button></li>')

    n_hub = len(hubs)
    n_walk = sum(1 for r in rows if "guides" in r["kinds"])
    n_has_codes = sum(1 for r in rows if "codes" in r["kinds"])
    chip_items = (
        fchip("all", "All games", n_games)
        + (fchip("hub", "Has a game wiki", n_hub) if n_hub else "")
        + (fchip("guides", "Has a walkthrough", n_walk) if n_walk else "")
        + (fchip("codes", "Has codes", n_has_codes) if n_has_codes else "")
        + '<li class="cx-sep" aria-hidden="true"></li>'
        + "".join(
            f'<li><a class="cx-chip is-text is-letter" href="#letter-{esc(L)}" data-for="letter-{esc(L)}">{esc("#" if L == "0-9" else L)}</a></li>'
            for L in seen)
    )

    hub_list = ", ".join(hub_names[:-1]) + (" and " + hub_names[-1] if len(hub_names) > 1 else (hub_names[0] if hub_names else "our featured games"))
    hero = CBL.hero_html(
        "Games library · December 2026", esc(H1),
        (f"Every game below links to at least one real page on this site. {n_games} games are covered in total. "
         f"{esc(hub_list)} have full game wikis; the other games have a walkthrough, a codes page, or both."),
        [(n_games, "games covered"), (n_guides, "guides"), (n_codes, "codes pages"),
         (f'<time datetime="{latest}">{human(latest)}</time>', "latest update")],
        ('<strong>How we cover games:</strong> a code, stat or date is published as fact only when two independent sources agree, '
         'and codes pages say plainly when a game has no code system. <a href="about.html">How we research and update guides</a>'),
        CBL.byline_html(latest, human(latest)))

    bar = CBL.bar_html(chip_items, placeholder="Search a game, e.g. Fisch or The Forge", label="Filter games")

    # Most popular: keep the existing unique links (popular game guides, the ores list, general Roblox help).
    pop_game = " · ".join(
        f'<a href="{BY[x]["slug"]}.html">{esc(BY[x]["h1"].split(":")[0])}</a>'
        for x in popular if x in BY and BY[x]["game"] != "Roblox")
    pop_plat = " · ".join(
        f'<a href="{BY[x]["slug"]}.html">{esc(BY[x]["h1"].split(":")[0])}</a>'
        for x in popular if x in BY and BY[x]["game"] == "Roblox")
    popular_sec = (
        f'<section class="sx" id="popular" aria-labelledby="popular-h">'
        f'<div class="sx-h"><h2 id="popular-h">Most popular guides</h2>{top_link()}</div>'
        f'<p class="gx-popular">The game pages readers open most: {pop_game}'
        f' · <a href="the-forge-ores.html">The Forge ores list</a>. For general Roblox help, see {pop_plat}.</p></section>'
    )

    hub_intro = "Each game wiki collects every page for one game: reference lists, codes and walkthroughs."
    empty = '<p class="cx-empty" id="cx-empty" role="status">No game matches that. Try a shorter name like "Forge" or "Fisch", or clear the filter.</p>'
    credit = '<p class="credit">Game icons © their Roblox developers. Not affiliated with Roblox Corporation or any game studio.</p>'
    az_label = '<p class="gh-label">Browse by game, A–Z</p>' if letters else ""
    # The A–Z intro should hide when a filter leaves no letter sections; wrap it with the letters.
    az = (f'<div data-cx-wrap>{az_label}{"".join(letters)}</div>' if letters else "")
    main = f'<div class="wrap gx">{popular_sec}{sec("hubs", "Game wikis", hub_intro, hubs)}{az}{empty}{credit}</div>'
    top = '<a class="cx-top" href="#top" aria-label="Back to top">↑</a>'
    body = hero + bar + main + top + f'<script src="assets/codes-hub.js?v={env["asset_ver"]()}" defer></script>'

    # Same coverage-first catalog order, with hubs first in the ItemList as they appear on the page.
    order = hubs + rest
    meta_out = dict(n_games=n_games, n_guides=n_guides, n_codes=n_codes, latest=latest, order=order)
    return body, meta_out
