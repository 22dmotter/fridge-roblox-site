"""Data-driven Fisch wiki pages (rods first, then bait).

Data: fisch_data.json (hub categories), fisch_rods.json (rods, every stat checked against the
Official Fisch Wiki plus at least one other source), fisch_rod_guides.py (hand-written text for
rods that get full indexed guides), fisch_baits.json (bait). Nothing here invents data: a stat
without two agreeing sources is stored as null and rendered as a dash with a note.
"""
import json, os, html, re
import fisch_quests as FQ
import fisch_craft as FC

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(HERE, "fisch_data.json")
RODS_PATH = os.path.join(HERE, "fisch_rods.json")
BAITS_PATH = os.path.join(HERE, "fisch_baits.json")
CHECKED = "2026-12-03"
CHECKED_HUMAN = "December 3, 2026"
INDEX_MIN_PROSE = 250
HUB = "roblox-fisch.html"
RODS_LIST = "fisch-rods.html"
BEST = "fisch-best-rods.html"
BAIT_LIST = "fisch-bait.html"

GROUPS = [
    ("shop", "Shop Rods (Buy with C$)", "Shop rods", "Rods you buy outright with C$ from a shop, stand or NPC once you reach their island (and level, where one is listed)."),
    ("crafted", "Crafted Rods (Ancient Archives and More)", "Crafted rods", "Rods made at a crafting station from materials, usually with a level requirement and sometimes a C$ fee."),
    ("bestiary", "Bestiary Reward Rods", "Bestiary rods", "Rods that unlock after you complete one or more Bestiaries, usually plus a C$ price and a level gate."),
    ("quest", "Quest and NPC Rods", "Quest rods", "Rods handed out by NPC questlines, puzzles and hidden areas rather than a shop."),
    ("other", "Level, Code and Other Rods", "Other rods", "Rods from levelling up, codes, treasure, NPC sales outside normal shops and other one-off sources."),
]
SRC = {
    "wiki": ("Official Fisch Wiki (fischipedia.org)", "https://fischipedia.org/wiki/Fishing_Rods"),
    "Bloxodes": ("Bloxodes: All Fisch Rods (updated November 17, 2026)", "https://bloxodes.com/wiki/fisch/rods"),
    "Pocket Tactics": ("Pocket Tactics: All Fisch rods and how to get them", "https://www.pockettactics.com/fisch-rods"),
    "game.guide": ("game.guide: Fisch Rods", "https://www.game.guide/fisch-rods"),
    "BloxGuidesGG": ("BloxGuidesGG: All 279 Fisch Rods (December 2026)", "https://bloxguidesgg.com/games/fisch/wiki/rods"),
    "Fisch Calculator": ("Fisch Calculator: Best Rod and Progression (checked October 29, 2026)", "https://fischcalculator.com/tools/rod-advisor/"),
    "How to Fisch": ("How to Fisch: Rod Progression (September 2026)", "https://howtofisch.wiki/guides/rod-progression/"),
    "Progression": ("Official Fisch Wiki: Progression Guide", "https://fischipedia.org/wiki/Progression_Guide"),
}
ICON_CREDIT = ('Rod icons: <a href="https://fischipedia.org/wiki/Fishing_Rods" rel="noopener" target="_blank">Official Fisch Wiki (fischipedia.org)</a>, '
               'CC BY-NC-SA 4.0; game artwork © Fisching')

try:
    from fisch_rod_guides import GUIDES, PATH
except Exception:  # pragma: no cover
    GUIDES, PATH = {}, []


def esc(s):
    return html.escape(str(s), quote=True)


def _ver(rel):
    import hashlib
    fp = os.path.join(HERE, "..", rel)
    try:
        return rel + "?v=" + hashlib.md5(open(fp, "rb").read()).hexdigest()[:8]
    except OSError:
        return rel


def load_data():
    with open(DATA_PATH, encoding="utf-8") as f:
        return json.load(f)


OWN_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fisch_rods_own.json")


def load_rods():
    if not os.path.exists(RODS_PATH):
        return []
    with open(RODS_PATH, encoding="utf-8") as f:
        rods = json.load(f)
    own = {}
    if os.path.exists(OWN_PATH):
        with open(OWN_PATH, encoding="utf-8") as f:
            own = json.load(f)
    for r in rods:
        r["img"] = _ver(r["image"])
        o = own.get(r["name"])
        if o is not None:
            # Own-words overlay (Dec 3 2026): the wiki's original wording is never shown; facts are unchanged.
            r["ingame_desc"] = o.get("d") or ""
            r["hint"] = o.get("h") or ""
            r["passive"] = list(o.get("p") or [])
        else:
            r["ingame_desc"] = ""
            r["hint"] = ""
            r["passive"] = []
    return rods


def load_baits():
    if not os.path.exists(BAITS_PATH):
        return []
    with open(BAITS_PATH, encoding="utf-8") as f:
        return json.load(f)


def _check_seo(title, desc, path):
    if len(title) >= 60:
        raise SystemExit(f"SEO title too long ({len(title)}) for {path}: {title}")
    if not (140 <= len(desc) <= 160):
        raise SystemExit(f"SEO desc length {len(desc)} for {path}: {desc}")


# ---------- formatting helpers ----------
def _num(v):
    if v is None:
        return None
    s = str(v).replace(",", "")
    if s in ("inf", "infinite"):
        return float("inf")
    try:
        return float(s)
    except ValueError:
        return None


def fmt_pct(v):
    if v is None:
        return "—"
    n = _num(v)
    if n is None:
        return esc(v)
    if abs(n) >= 1e6:
        return f"{n:,.0f}%"
    return f"{n:g}%"


def fmt_ctrl(v):
    if v is None:
        return "—"
    n = _num(v)
    return f"{n:g}" if n is not None else esc(v)


def fmt_kg(v):
    if v is None:
        return "—"
    s = str(v)
    if s.lower() in ("inf", "infinite"):
        return "No limit (∞)"
    n = _num(v)
    if n is None:
        return esc(v)
    if n == int(n):
        return f"{int(n):,} kg"
    return f"{n:g} kg"


def fmt_c(v, cur="C$"):
    if v is None:
        return None
    return f"{int(v):,} {cur or 'C$'}"


def cost_text(r):
    if r.get("price_short"):
        return r["price_short"]
    p = r.get("price")
    lvl = r.get("level")
    parts = []
    if p:
        parts.append(fmt_c(p, r.get("currency")))
    elif p == 0 and r["group"] in ("other",) and r["name"] == "Flimsy Rod":
        parts.append("Free (starter rod)")
    if lvl:
        parts.append(f"Level {lvl}")
    if not parts:
        if r["group"] == "quest":
            return "Quest reward"
        if r["group"] == "crafted":
            return "Crafted"
        return r.get("source") or "—"
    return " · ".join(parts)


def how_short(r):
    g = r["group"]
    src = (r.get("source") or "").strip()
    loc = r.get("location") or ""
    if r["name"] == "Flimsy Rod":
        return "Given to every new player"
    if g == "shop":
        return f"Buy at {loc}" if loc and loc not in ("Ocean", "Regionless") else "Buy from a shop or merchant"
    if g == "crafted":
        return "Craft at a crafting station"
    if g == "bestiary":
        return src if src and len(src) < 70 else "Complete the listed Bestiaries"
    if g == "quest":
        return f"Quest in {loc}" if loc and loc not in ("Regionless",) else "NPC quest"
    return src if src and len(src) < 70 else "Special unlock"


def _rod_style(r):
    c = r.get("color") or "#9aaabe"
    return f'--rarity:{esc(c)};--rarity-glow:{esc(c)}66'


PASSIVE_MAX_WORDS = 14   # longer wiki sentences are not reproduced (copied-prose rule, Dec 3 2026 audit)


def passive_rows(r):
    """Confirmed passive effects as (trigger, effect) rows for a table; the lines are our own wording.
    Returns (rows, n_long); n_long is kept for callers and is always 0 now."""
    rows = []
    for x in r.get("passive") or []:
        x = re.sub(r"\s+", " ", x).strip()
        m = re.match(r"^([^:]{4,60}):\s+(.+)$", x)
        trig, eff = (m.group(1), m.group(2)) if m else ("Always active", x)
        rows.append((trig, eff.rstrip(".")))
    return rows, 0


def _short_passive(r):
    rows, n_long = passive_rows(r)
    if rows:
        t = rows[0][1] if rows[0][0] == "Always active" else f"{rows[0][0]}: {rows[0][1]}"
        return t if len(t) <= 70 else t[:67].rstrip() + "…"
    if r.get("passive"):
        return "Yes (see rod page)"
    return "None confirmed" if r.get("passive_unverified") else "No passive"


def slug_for(name, rods):
    for r in rods:
        if r["name"] == name:
            return r["slug"]
    return None


def is_full(r):
    return r["name"] in GUIDES


def prose_words(r):
    g = GUIDES.get(r["name"])
    q = FQ.prose_words(r) if FQ.has(r["name"]) else (FC.prose_words(r) if FC.has(r["name"]) else 0)
    if not g:
        return q
    txt = " ".join([g.get("intro", ""), " ".join(g.get("steps", [])), g.get("passive", ""), g.get("who", ""), g.get("fit", ""), " ".join(g.get("tips", []))])
    txt = html.unescape(re.sub(r"<[^>]+>", " ", txt))
    return len(re.findall(r"[A-Za-z0-9][\w'’.-]*", txt)) + q


def rod_title(r):
    n = r["name"]
    if FQ.has(n):
        return FQ.title(r)
    if FC.has(n):
        return FC.title(r)
    for t in (f"{n} Fisch: How to Get, Stats & Passive (2026)",
              f"{n} Fisch: How to Get & Stats (2026)",
              f"{n} in Fisch: Stats & How to Get",
              f"{n} Fisch Guide (2026)"):
        if len(t) < 60:
            return t
    return n[:50] + " (Fisch)"


_USED_DESCS = set()
_DESC_CACHE = {}
_CTAS = ["Read the guide!", "See the full stats!", "Open the guide!", "Check the numbers!", "Get the details!", "Plan your route!", "Compare it now!", "See how it works!", "Learn more!", "Take a look!"]


def _pas_snip(r, lim=46):
    rows, _n = passive_rows(r)
    if not rows:
        return None
    for t0, e in rows:
        t = e.strip().rstrip(".")
        if len(t) <= lim:
            return t[0].lower() + t[1:] if not t[:2].isupper() and not t[0].isdigit() else t
    return "a multi-part effect" if lim >= 22 else "a special effect"


def rod_desc(r):
    """Meta description built from this rod's own facts (cost, route, a stat, passive) with rotating skeletons and CTAs."""
    import hashlib
    n = r["name"]
    if n in _DESC_CACHE:
        return _DESC_CACHE[n]
    if FQ.has(n):
        _DESC_CACHE[n] = FQ.desc(r)
        _USED_DESCS.add(_DESC_CACHE[n])
        return _DESC_CACHE[n]
    if FC.has(n):
        _DESC_CACHE[n] = FC.desc(r)
        _USED_DESCS.add(_DESC_CACHE[n])
        return _DESC_CACHE[n]
    s = r["stats"]
    c = cost_text(r)
    how = how_short(r)
    how = how[0].lower() + how[1:] if how.split(" ")[0] in ("Buy", "Quest", "Craft", "Complete", "Given", "Obtain", "Obtained", "Special", "NPC") else how
    lk = f"{fmt_pct(s.get('luck'))} Luck" if s.get("luck") is not None else "unlisted Luck"
    ln = f"{fmt_pct(s.get('lure'))} Lure Speed" if s.get("lure") is not None else "unlisted Lure Speed"
    h = int(hashlib.md5(n.encode()).hexdigest(), 16)
    for lim in (46, 32, 22, 12):
        pas = _pas_snip(r, lim)
        pas_a = f"its passive ({pas})" if pas else "no confirmed passive"
        pas_b = f"passive: {pas}" if pas else "no confirmed passive"
        sk = [
            f"{n} in Fisch: {how}. Price: {c}. Passive: {pas or 'none confirmed'}. Compare {lk} and {ln} before you buy.",
            f"Where to get the {n} in Fisch and what it does ({pas_b}). It has {lk} and costs {c}. Route: {how}.",
            f"Want the {n}? It sits at {lk} and {ln}, needs {c}, and has {pas_a}. We checked every number against two sources.",
            f"{n} guide for Fisch: {how}, {lk} and {pas_a}. Price: {c}.",
            f"Is the {n} worth {c}? See {lk}, {ln}, {pas_a} and exactly how to get it in Fisch.",
            f"Fisch {n}: {how}, {c}, {lk}. {pas_b[0].upper() + pas_b[1:]}. Numbers verified across two sources.",
            f"{n} in Fisch: {c}, {lk}, {ln}. {pas_b[0].upper() + pas_b[1:]}.",
            f"Get the {n} in Fisch: {how}. Cost: {c}; {pas_b}.",
            f"{n} (Fisch): {lk} and {ln} for {c}, {pas_a}.",
        ]
        extras = ["", " Updated December 2026.", " Checked December 2026.", " All stats verified.", " Stats checked with two sources.", " Route and cost included.", " Every figure was checked against two sources in December 2026.", " Full route, cost and stats inside, checked with two sources.", " Stats, cost and route are all checked."]
        for dk in range(len(sk)):
            body = sk[(h + dk) % len(sk)]
            for ex in extras:
                for dc in range(len(_CTAS)):
                    cta = _CTAS[(h // 7 + dc) % len(_CTAS)]
                    d = f"{body}{ex} {cta}"
                    if 140 <= len(d) <= 160 and d not in _USED_DESCS:
                        _USED_DESCS.add(d)
                        _DESC_CACHE[n] = d
                        return d

    raise SystemExit(f"no valid meta description for rod {n}")


# ---------- shared blocks ----------
def _infobox(r):
    s = r["stats"]
    rows = [
        ("How to get", how_short(r)),
        ("Cost", cost_text(r)),
        ("Location", r.get("location") or "—"),
        ("Lure Speed", fmt_pct(s.get("lure"))),
        ("Luck", fmt_pct(s.get("luck"))),
        ("Control", fmt_ctrl(s.get("control"))),
        ("Resilience", fmt_pct(s.get("resilience"))),
        ("Max weight", fmt_kg(s.get("max_weight"))),
    ]
    if r.get("durability"):
        rows.append(("Durability", str(r["durability"])))
    dl = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in rows)
    return f"""<aside class="wiki-infobox" aria-label="{esc(r['name'])} facts">
<figure class="wiki-art fisch-rod-art rarity-rod" style="{_rod_style(r)}">
<img src="{esc(r['img'])}" width="239" height="450" alt="{esc(r['name'])} rod icon from Fisch">
<figcaption>Icon: <a href="{esc(r['image_file_page'])}" rel="noopener" target="_blank">Official Fisch Wiki</a>, CC BY-NC-SA 4.0; game artwork © Fisching</figcaption>
</figure>
<div class="wiki-ibox-body">
<p class="wiki-ibox-kicker">Fisch · Fishing rod</p>
<p class="wiki-ibox-name"><span class="rod-swatch" style="{_rod_style(r)}" aria-hidden="true"></span>{esc(r['name'])}</p>
<dl>{dl}</dl>
</div>
</aside>"""


def _stat_table(r):
    s = r["stats"]
    rows = [("Lure Speed", fmt_pct(s.get("lure"))), ("Luck", fmt_pct(s.get("luck"))), ("Control", fmt_ctrl(s.get("control"))),
            ("Resilience", fmt_pct(s.get("resilience"))), ("Max weight", fmt_kg(s.get("max_weight")))]
    if r.get("durability"):
        rows.append(("Durability", str(r["durability"])))
    body = "".join(f"<tr><th scope='row'>{esc(k)}</th><td>{esc(v)}</td></tr>" for k, v in rows)
    return ('<div class="table-wrap"><table>'
            f"<caption>{esc(r['name'])} stats (checked {CHECKED_HUMAN})</caption>"
            "<thead><tr><th scope='col'>Stat</th><th scope='col'>Value</th></tr></thead>"
            f"<tbody>{body}</tbody></table></div>")


def _neighbors(r, rods):
    by = {x["name"]: x for x in rods}
    if r["name"] in PATH:
        i = PATH.index(r["name"])
        prev = by.get(PATH[i - 1]) if i > 0 else None
        nxt = by.get(PATH[i + 1]) if i + 1 < len(PATH) else None
        return prev, nxt, True
    grp = sorted([x for x in rods if x["group"] == r["group"]], key=_sort_key)
    i = grp.index(r)
    return (grp[i - 1] if i > 0 else None), (grp[i + 1] if i + 1 < len(grp) else None), False


def _sort_key(x):
    return ((x.get("price") or 0), (x.get("level") or 0), _num(x["stats"].get("luck")) or 0, x["name"])


def _compare(r, rods):
    prev, nxt, on_path = _neighbors(r, rods)
    cols = [x for x in (prev, r, nxt) if x]
    head = "".join(f"<th scope='col'>{'<a href=\"' + esc(x['slug']) + '.html\">' + esc(x['name']) + '</a>' if x is not r else esc(x['name']) + ' (this rod)'}</th>" for x in cols)
    def row(label, fn):
        return f"<tr><th scope='row'>{esc(label)}</th>" + "".join(f"<td>{esc(fn(x))}</td>" for x in cols) + "</tr>"
    body = "".join([
        row("Cost", cost_text),
        row("Lure Speed", lambda x: fmt_pct(x["stats"].get("lure"))),
        row("Luck", lambda x: fmt_pct(x["stats"].get("luck"))),
        row("Control", lambda x: fmt_ctrl(x["stats"].get("control"))),
        row("Resilience", lambda x: fmt_pct(x["stats"].get("resilience"))),
        row("Max weight", lambda x: fmt_kg(x["stats"].get("max_weight"))),
    ])
    basis = ("the rods just before and after it on the community progression path (Official Fisch Wiki Progression Guide, Fisch Calculator and How to Fisch agree on this order)"
             if on_path else f"the next cheaper and next pricier rods in the same group ({dict((g[0], g[2]) for g in GROUPS)[r['group']].lower()})")
    sentences = []
    def diff(a, b, key, label):
        va, vb = _num(a["stats"].get(key)), _num(b["stats"].get(key))
        if va is None or vb is None or va in (float("inf"),) or vb in (float("inf"),):
            return None
        if va == vb:
            return None
        return f"{label} {'+' if vb > va else ''}{vb - va:g}{'' if key == 'control' else ' points'}"
    for other, word in ((prev, "Compared with the"), (nxt, "Moving up to the")):
        if not other:
            continue
        a, b = (other, r) if word.startswith("Compared") else (r, other)
        ds = [d for d in (diff(a, b, "luck", "Luck"), diff(a, b, "lure", "Lure Speed"), diff(a, b, "control", "Control"), diff(a, b, "resilience", "Resilience")) if d]
        if ds:
            subj = f"the {r['name']}" if word.startswith("Compared") else f"the {other['name']}"
            sentences.append(f"{word} {other['name']}, {subj} changes {', '.join(ds)}.")
    return (f"<p>This table compares the {esc(r['name'])} with {basis}.</p>"
            f'<div class="table-wrap"><table><caption>{esc(r["name"])} compared with nearby rods</caption>'
            f"<thead><tr><th scope='col'>Stat</th>{head}</tr></thead><tbody>{body}</tbody></table></div>"
            + (f"<p>{esc(' '.join(sentences))}</p>" if sentences else ""))


def _sources_list(r):
    names = ["wiki"] + [s for s in ("Bloxodes", "Pocket Tactics", "game.guide", "BloxGuidesGG") if s in set(r.get("stat_sources") or []) | set(r.get("price_sources") or []) | {o[0] for o in r.get("passive_other") or []}]
    lis = [f'<li><a href="{esc(r["wiki_url"])}" rel="noopener" target="_blank">Official Fisch Wiki: {esc(r["name"])}</a></li>']
    for s in names[1:]:
        t, u = SRC[s]
        lis.append(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(t)}</a></li>')
    if r["name"] in PATH:
        for s in ("Progression", "Fisch Calculator", "How to Fisch"):
            t, u = SRC[s]
            lis.append(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(t)}</a></li>')
    return "<ul>" + "".join(lis) + "</ul>"


def _verify_block(r):
    agree = ", ".join(sorted(set(r.get("stat_sources") or [])))
    items = []
    for n in r.get("stat_notes") or []:
        items.append(f"<li>{esc(n)} We show the value most sources agree on.</li>")
    nu = len(r.get("passive_unverified") or [])
    if nu:
        items.append(f"<li>{nu} passive detail{'s' if nu != 1 else ''} appear{'' if nu != 1 else 's'} only on the Official Fisch Wiki. No second source confirmed {'them' if nu != 1 else 'it'}, so {'they are' if nu != 1 else 'it is'} left out of this page.</li>")
    if r.get("recipe") and r["recipe"].get("items") and r["name"] not in ("Wisdom Rod",) and not FC.has(r["name"]):
        items.append(f"<li>Crafting recipe ({esc(', '.join(r['recipe']['items']))}) is as listed by the Official Fisch Wiki; we did not find a second source that lists the ingredient counts.</li>")
    unv = ("<h3>Unverified or disputed</h3><ul>" + "".join(items) + "</ul>") if items else f"<p>No disputed values for the {esc(r['name'])}: every source checked for this rod lists matching numbers.</p>"
    return (f"<h3>Confirmed</h3><p>{esc(r['name'])} stats (Lure Speed, Luck, Control, Resilience, and max weight) were verified on {CHECKED_HUMAN} against the Official Fisch Wiki and {esc(agree) or 'other trackers'} under our <a href='editorial-policy.html'>editorial policy</a>.</p>" + unv)


_FAQ_OWN_WORDS = {'1 ruby, 2 mythical driftwood and 1 magic thread. It costs no C$; you pay only with materials.': 'Gather 1 '
                                                                                                  'ruby '
                                                                                                  'together '
                                                                                                  'with 2 '
                                                                                                  'mythical '
                                                                                                  'driftwood '
                                                                                                  'and 1 '
                                                                                                  'magic '
                                                                                                  'thread. '
                                                                                                  'These '
                                                                                                  'materials '
                                                                                                  'are the '
                                                                                                  'only '
                                                                                                  'payment; '
                                                                                                  'no C$ is '
                                                                                                  'charged.',
 'Confirmed effects: 30% chance of Honey; Every 45–90 seconds, bees give you a Comb Cluster, 3–5 Nectar and 1 minute of Pollinated.': 'Confirmed '
                                                                                                                                      'effects: '
                                                                                                                                      "There's "
                                                                                                                                      'a '
                                                                                                                                      '30% '
                                                                                                                                      'chance '
                                                                                                                                      "you'll "
                                                                                                                                      'get '
                                                                                                                                      'Honey. '
                                                                                                                                      'At '
                                                                                                                                      'intervals '
                                                                                                                                      'of '
                                                                                                                                      '45–90 '
                                                                                                                                      'seconds, '
                                                                                                                                      'you '
                                                                                                                                      'receive '
                                                                                                                                      'a '
                                                                                                                                      'Comb '
                                                                                                                                      'Cluster '
                                                                                                                                      'from '
                                                                                                                                      'bees '
                                                                                                                                      'along '
                                                                                                                                      'with '
                                                                                                                                      '3–5 '
                                                                                                                                      'Nectar, '
                                                                                                                                      'plus '
                                                                                                                                      'Pollinated '
                                                                                                                                      'for '
                                                                                                                                      '1 '
                                                                                                                                      'minute.',
 'Confirmed effects: While the fish is inside the control bar: +1% forced progress speed per second, and fishing bar movement speed drops by 90%.': 'Confirmed '
                                                                                                                                                    'effects: '
                                                                                                                                                    'Keeping '
                                                                                                                                                    'the '
                                                                                                                                                    'fish '
                                                                                                                                                    'within '
                                                                                                                                                    'the '
                                                                                                                                                    'control '
                                                                                                                                                    'bar '
                                                                                                                                                    'gives '
                                                                                                                                                    '+1% '
                                                                                                                                                    'forced '
                                                                                                                                                    'progress '
                                                                                                                                                    'speed '
                                                                                                                                                    'for '
                                                                                                                                                    'each '
                                                                                                                                                    'second, '
                                                                                                                                                    'while '
                                                                                                                                                    'the '
                                                                                                                                                    'fishing '
                                                                                                                                                    'bar '
                                                                                                                                                    'moves '
                                                                                                                                                    '90% '
                                                                                                                                                    'more '
                                                                                                                                                    'slowly.',
 'Its numbers: -1,000,000,000,000,000,000,000% Luck, 1,000,000,000,000,000,000,000% Lure Speed, -1,000,000,000,000,000,000,000% Resilience, 0.7 Control, 1,000,000,000,000,000,000,000 kg max weight. We confirmed these with at least two sources on December 3, 2026.': 'Here '
                                                                                                                                                                                                                                                                          'are '
                                                                                                                                                                                                                                                                          'the '
                                                                                                                                                                                                                                                                          'stats: '
                                                                                                                                                                                                                                                                          '-1,000,000,000,000,000,000,000% '
                                                                                                                                                                                                                                                                          'for '
                                                                                                                                                                                                                                                                          'Luck; '
                                                                                                                                                                                                                                                                          '1,000,000,000,000,000,000,000% '
                                                                                                                                                                                                                                                                          'for '
                                                                                                                                                                                                                                                                          'Lure '
                                                                                                                                                                                                                                                                          'Speed; '
                                                                                                                                                                                                                                                                          '-1,000,000,000,000,000,000,000% '
                                                                                                                                                                                                                                                                          'for '
                                                                                                                                                                                                                                                                          'Resilience; '
                                                                                                                                                                                                                                                                          '0.7 '
                                                                                                                                                                                                                                                                          'for '
                                                                                                                                                                                                                                                                          'Control; '
                                                                                                                                                                                                                                                                          '1,000,000,000,000,000,000,000 '
                                                                                                                                                                                                                                                                          'kg '
                                                                                                                                                                                                                                                                          'as '
                                                                                                                                                                                                                                                                          'its '
                                                                                                                                                                                                                                                                          'maximum '
                                                                                                                                                                                                                                                                          'weight. '
                                                                                                                                                                                                                                                                          'We '
                                                                                                                                                                                                                                                                          'confirmed '
                                                                                                                                                                                                                                                                          'these '
                                                                                                                                                                                                                                                                          'with '
                                                                                                                                                                                                                                                                          'at '
                                                                                                                                                                                                                                                                          'least '
                                                                                                                                                                                                                                                                          'two '
                                                                                                                                                                                                                                                                          'sources '
                                                                                                                                                                                                                                                                          'on '
                                                                                                                                                                                                                                                                          'December '
                                                                                                                                                                                                                                                                          '3, '
                                                                                                                                                                                                                                                                          '2026.',
 "The Apollo's Sunshot costs 17,500,000 C$ · Level 350.": "To get the Apollo's Sunshot, you'll need "
                                                          '17,500,000 C$. You must also have reached level '
                                                          '350.',
 "The Bellona's Waraxe costs 5,000,000 C$ · Level 200.": "You'll need 5,000,000 C$ for the Bellona's Waraxe, "
                                                         'along with a minimum level of 200.',
 'The Cryolash costs 3,500,000 C$ · Level 650.': 'Plan to spend 3,500,000 C$ on the Cryolash, and reach '
                                                 'level 650 first.',
 'The Dreambreaker costs 5,000,000 C$ · Level 750.': 'For the Dreambreaker, budget 5,000,000 C$ and make '
                                                     "sure you've reached level 750.",
 'The Duskwire costs 1,750,001 C$ · Level 275.': "To get the Duskwire, you'll need 1,750,001 C$. You must "
                                                 'also have reached level 275.',
 'The Eidolon Rod costs 2,000,000 C$ · Level 350.': "You'll need 2,000,000 C$ for the Eidolon Rod, along "
                                                    'with a minimum level of 350.',
 'The Elder Mossripper costs 2,500,000 C$ · Level 350.': 'Plan to spend 2,500,000 C$ on the Elder '
                                                         'Mossripper, and reach level 350 first.',
 'The Evil Pitchfork costs 1,666,000 C$ · Level 666.': 'For the Evil Pitchfork, budget 1,666,000 C$ and make '
                                                       "sure you've reached level 666.",
 'The Great Rod of Oscar costs 2,500,000 C$ · Level 250.': "To get the Great Rod of Oscar, you'll need "
                                                           '2,500,000 C$. You must also have reached level '
                                                           '250.',
 'The Halibut Harpoon costs 50,000,000 C$ · Level 1000.': "You'll need 50,000,000 C$ for the Halibut "
                                                          'Harpoon, along with a minimum level of 1000.',
 'The Igneous Rupturer costs 5,000,000 C$ · Level 500.': 'Plan to spend 5,000,000 C$ on the Igneous '
                                                         'Rupturer, and reach level 500 first.',
 'The Luminescent Oath costs 1,000,000 C$ · Level 500.': 'For the Luminescent Oath, budget 1,000,000 C$ and '
                                                         "make sure you've reached level 500.",
 'The Olympian Godbreaker costs 50,000,000 C$ · Level 981.': "To get the Olympian Godbreaker, you'll need "
                                                             '50,000,000 C$. You must also have reached '
                                                             'level 981.',
 'The Oppressor costs 70,000,000 C$.': "To get the Oppressor, you'll need 70,000,000 C$.",
 'The Plaguereaver costs 13,750,000 C$ · Level 650.': "You'll need 13,750,000 C$ for the Plaguereaver, along "
                                                      'with a minimum level of 650.',
 "The Poseidon's Lance costs 13,000,000 C$ · Level 500.": "Plan to spend 13,000,000 C$ on the Poseidon's "
                                                          'Lance, and reach level 500 first.',
 'The Requiem costs 15,000,000 C$ · Level 1000.': 'For the Requiem, budget 15,000,000 C$ and make sure '
                                                  "you've reached level 1000.",
 'The Ruinous Oath costs 5,000,000 C$ · Level 750.': "To get the Ruinous Oath, you'll need 5,000,000 C$. You "
                                                     'must also have reached level 750.',
 'The Tidemourner costs 1,200,000 C$ · Level 200.': "You'll need 1,200,000 C$ for the Tidemourner, along "
                                                    'with a minimum level of 200.',
 'The Verdant Oath costs 12,500,000 C$ · Level 1000.': 'Plan to spend 12,500,000 C$ on the Verdant Oath, and '
                                                       'reach level 1000 first.',
 "The Zeus's Thundermaul costs 18,750,000 C$ · Level 600.": "For the Zeus's Thundermaul, budget 18,750,000 "
                                                            "C$ and make sure you've reached level 600."}


def _faq(r, rods):
    n = r["name"]
    s = r["stats"]
    g = GUIDES.get(n, {})
    how = " ".join(g["steps"]) if g.get("steps") else _auto_steps_text(r)
    faqs = FQ.faq(r) if FQ.has(n) else (FC.faq(r) if FC.has(n) else [(f"How do you get the {n} in Fisch?", how)])
    c = cost_text(r)
    faqs.append(((f"What is the C$ price of the {n}?" if FC.has(n) else f"How much does the {n} cost in Fisch?"),
                 f"The {n} costs {c}." if r.get("price") else f"The {n} is not bought with C$ from a shop: {c}."))
    stat_bits = []
    for key, lab, f in (("luck", "Luck", fmt_pct), ("lure", "Lure Speed", fmt_pct), ("resilience", "Resilience", fmt_pct), ("control", "Control", fmt_ctrl), ("max_weight", "max weight", fmt_kg)):
        if s.get(key) is not None:
            stat_bits.append(f"{f(s.get(key))} {lab}")
    faqs.append(((f"Which stats does the {n} have?" if FC.has(n) else f"What are the {n} stats in Fisch?"), "Its numbers: " + ", ".join(stat_bits) + f". We confirmed these with at least two sources on {CHECKED_HUMAN}."))
    if r.get("passive"):
        prow, _nl = passive_rows(r)
        auto = ("Confirmed effects: " + "; ".join((e if t == "Always active" else f"{t}: {e}") for t, e in prow[:6]) + ".") if prow else \
               f"The {n} has a confirmed passive that changes how the catch plays out. The effects table on this page and the Official Fisch Wiki page linked in Sources cover the details."
        faqs.append((f"What does the {n} passive do?", g.get("passive") or auto))
    else:
        faqs.append((f"Does the {n} have a passive?", (f"The {n} has no two-source confirmed passive; single-source wiki ability notes are left out." if r.get("passive_unverified") else f"Sources list no passive ability for the {n}.")))
    prev, nxt, on_path = _neighbors(r, rods)
    if on_path:
        faqs.append((f"Is the {n} good in Fisch?",
                     f"It is a step on the community rod progression path" + (f", after the {prev['name']}" if prev else "") + (f" and before the {nxt['name']}" if nxt else "") + ". " + (g.get("who") or "")))
    seen, out = set(), []
    for q, a in faqs:
        k = re.sub(r"[^a-z0-9]", "", q.lower())
        if k not in seen:
            seen.add(k)
            out.append((q, a))
    return [(q, _FAQ_OWN_WORDS.get(a, a)) for q, a in out]


def _auto_steps(r):
    g = r["group"]
    loc = r.get("location")
    steps = []
    if r.get("level"):
        steps.append(f"Reach Level {r['level']}.")
    if g == "shop":
        if loc and loc not in ("Ocean", "Regionless"):
            steps.append(f"Travel to {loc}.")
        if r.get("hint"):
            steps.append(f"In practice: {r['hint']}")
        if r.get("price"):
            steps.append(f"Buy it for {fmt_c(r['price'], r.get('currency'))}.")
    elif g == "crafted":
        if r.get("recipe") and r["recipe"].get("items"):
            steps.append("Collect the crafting materials. The Official Fisch Wiki lists: " + ", ".join(r["recipe"]["items"]) + ".")
        steps.append("Use the crafting station" + (f" (this rod is listed under {loc})" if loc else "") + ".")
        if r.get("price"):
            steps.append(f"Pay the {fmt_c(r['price'], r.get('currency'))} crafting fee.")
    elif g == "bestiary":
        if r.get("source"):
            steps.append(f"Complete the requirement: {r['source']}.")
        if loc:
            steps.append(f"Go to {loc}.")
        if r.get("price"):
            steps.append(f"Buy it for {fmt_c(r['price'], r.get('currency'))}.")
    else:
        if loc and loc not in ("Regionless",):
            steps.append(f"Go to {loc}.")
        if r.get("source"):
            steps.append(f"Obtain it from: {r['source']}.")
        if r.get("hint"):
            steps.append(f"In practice: {r['hint']}")
        if r.get("price"):
            steps.append(f"Pay {fmt_c(r['price'], r.get('currency'))}.")
    if not steps:
        steps.append("See the Official Fisch Wiki page linked below for the full unlock.")
    return steps


def _auto_steps_text(r):
    return " ".join(_auto_steps(r))


def rod_body(r, rods):
    n = r["name"]
    s = r["stats"]
    g = GUIDES.get(n)
    steps = g["steps"] if g else _auto_steps(r)
    steps_html = "<ol>" + "".join(f"<li>{esc(x)}</li>" for x in steps) + "</ol>"
    if g:
        intro = esc(g["intro"])
    else:
        bits = [f"{fmt_pct(s.get('luck'))} Luck" if s.get("luck") is not None else None,
                f"{fmt_pct(s.get('lure'))} Lure Speed" if s.get("lure") is not None else None,
                f"{fmt_ctrl(s.get('control'))} Control" if s.get("control") is not None else None,
                f"{fmt_pct(s.get('resilience'))} Resilience" if s.get("resilience") is not None else None,
                f"a max weight of {fmt_kg(s.get('max_weight'))}" if s.get("max_weight") is not None else None]
        bits = [b for b in bits if b]
        grp = dict((x[0], x[2]) for x in GROUPS)[r["group"]]
        intro = esc(f"The {n} is one of the {grp.lower()} in Fisch" + (f", listed under {r['location']}" if r.get("location") else "") +
                    f". It has {', '.join(bits)}. Cost: {cost_text(r)}.")
    isq = FQ.has(n)
    isc = FC.has(n)
    if isq:
        intro = FQ.lead(r) + (f"</p><p>{esc(g['intro'])}" if g else "")
    if isc:
        intro = FC.lead(r) + (f"</p><p>{esc(g['intro'])}" if g else "")
    if r.get("ingame_desc"):
        intro += f'</p><p class="small">What the game\'s own blurb says, put in our words: {esc(r["ingame_desc"])}'
    cost_p = (f"The {esc(n)} costs <strong>{esc(fmt_c(r['price'], r.get('currency')))}</strong>" + (f" and needs <strong>Level {esc(r['level'])}</strong>" if r.get("level") else "") + "."
              if r.get("price") else (esc(r["price_text"]) + "." if r.get("price_text") else f"The {esc(n)} is not sold for a fixed C$ price in a shop. Requirement: <strong>{esc(cost_text(r))}</strong>."))
    if r.get("currency") and r["currency"] != "C$" and r.get("price"):
        cost_p += f" Note the price is in {esc(r['currency'])}, not C$; the Official Fisch Wiki, Bloxodes and Pocket Tactics all list it that way."
    if r.get("price_sources"):
        cost_p += f" The price matches across the Official Fisch Wiki and {esc(', '.join(r['price_sources']))}."
    if r.get("passive"):
        prow, n_long = passive_rows(r)
        plist = ""
        if prow:
            plist = ('<div class="table-wrap"><table>'
                     f"<caption>{esc(n)} passive effects (Official Fisch Wiki, matched in a second source, {CHECKED_HUMAN})</caption>"
                     "<thead><tr><th scope='col'>When</th><th scope='col'>Effect</th></tr></thead><tbody>"
                     + "".join(f"<tr><td>{esc(t)}</td><td>{esc(e)}</td></tr>" for t, e in prow) + "</tbody></table></div>")
        if n_long:
            plist += (f"<p>{'The passive also has' if prow else 'This passive has'} {n_long} longer mechanic description{'s' if n_long != 1 else ''}. "
                      f'We don\'t reproduce that wording here; the <a href="{esc(r["wiki_url"])}" rel="noopener" target="_blank">Official Fisch Wiki page</a> explains {"them" if n_long != 1 else "it"} in full.</p>')
    else:
        plist = (f"<p>No passive effect for the {esc(n)} was confirmed across two sources; unverified wiki notes are omitted per our <a href='editorial-policy.html'>editorial policy</a>.</p>" if r.get("passive_unverified") else f"<p>Sources do not list a passive ability for the {esc(n)}.</p>")
    passive_p = f"<p>{esc(g['passive'])}</p>" if g else ""
    who = (f'<h2 id="who">Is the {esc(n)} Good? Who It\'s For</h2><p>{esc(g["who"])}</p>' + (f'<h3>Where the {esc(n)} fits in progression</h3><p>{esc(g["fit"])}</p>' if g.get("fit") else "")) if g else ""
    tips = ('<h2 id="tips">' + esc(n) + ' Tips</h2><ul>' + "".join(f"<li>{esc(t)}</li>" for t in g["tips"]) + "</ul>") if g and g.get("tips") else ""
    faq = _faq(r, rods)
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)
    related = f"""<ul>
<li><a href="{RODS_LIST}">All Fisch rods list with stats</a></li>
<li><a href="{BEST}">Best Fisch rods (2026): progression tier list</a></li>
<li><a href="fisch-codes.html">Fisch codes (December 2026)</a></li>
<li><a href="fisch-macro.html">Fisch macro guide</a>, <a href="fisch-exopanda-macro.html">ExoPanda Fisch macro setup</a> and <a href="is-macroing-allowed-in-fisch.html">is macroing allowed in Fisch?</a></li>
<li><a href="{HUB}">Fisch wiki</a></li>
</ul>"""
    h1 = esc(FQ.h1(r)) if isq else (esc(FC.h1(r)) if isc else f"{esc(n)} in Fisch: How to Get It, Stats and Passive")
    upd, upd_h = (FQ.QCHECKED, FQ.QCHECKED_HUMAN) if (isq or isc) else (CHECKED, CHECKED_HUMAN)
    get_html = (FQ.sections(r, rods) if isq else (FC.sections(r, rods) if isc else f'<h2 id="get">How Do You Get the {esc(n)} in Fisch?</h2>\n{steps_html}'))
    stats_h = f"{esc(n)} Stats" if (isq or isc) else f"What Are the {esc(n)} Stats?"
    if isq:
        related = related.replace("<ul>\n", f'<ul>\n<li><a href="{RODS_LIST}#quest-h">All Fisch rod quest guides</a></li>\n', 1)
    if isc:
        related = related.replace("<ul>\n", f'<ul>\n<li><a href="{FC.CRAFT_PAGE}">All Fisch rod crafting recipes</a> and the <a href="{RODS_LIST}#crafted-h">crafted rods table</a></li>\n', 1)
    cx = _craft_related(r, rods)
    if cx:
        related = related.replace("<ul>\n", f'<ul>\n{cx}\n', 1)
    return f"""<div class="wrap wiki-page">{{CRUMBS}}
<article>
<div class="wiki-item">
<header class="wiki-head">
<p class="wiki-kicker"><a href="{RODS_LIST}">Fisch rods</a></p>
<h1>{h1}</h1>
<p class="updated">By <a href="about.html" rel="author">Fridge</a> · Last updated: <time datetime="{upd}">{upd_h}</time></p>
</header>
<div class="wiki-main">
<p class="lead">{intro}</p>
{get_html}
<h2 id="cost">How Much Does the {esc(n)} Cost?</h2>
<p>{cost_p}</p>
<h2 id="stats">{stats_h}</h2>
<div class="small">Source check: <a href="editorial-policy.html">Editorial policy</a> (a dash means sources disagreed).</div>
{_stat_table(r)}
<h2 id="passive">What Does the {esc(n)} Passive Do?</h2>
{passive_p}
{plist}
{who}
<h2 id="compare">{esc(n)} vs Nearby Rods</h2>
{_compare(r, rods)}
{tips}
<h2 id="verify">Confirmed and Unverified Info</h2>
{_verify_block(r)}
<h2 id="related">Related Fisch Pages</h2>
{related}
<h2 id="src-h">Sources</h2>
{_sources_list(r)}
<section class="faq" id="faq" aria-labelledby="faq-h">
<h2 id="faq-h">{esc(n)} FAQ</h2>
{faq_html}
</section>
</div>
{_infobox(r)}
</div>
</article>
</div>"""


def _craft_related(r, rods):
    """Links to crafting recipes that are close to this rod: its progression neighbours and any crafted rod that needs it."""
    by = {x["name"]: x for x in rods}
    out = []
    n = r["name"]
    if FC.has(n):
        return ""
    prev, nxt, _on = _neighbors(r, rods)
    for lab, o in (("Next step up", nxt), ("Step before", prev)):
        if o and FC.has(o["name"]):
            out.append(f'<li>{lab}: <a href="{esc(o["slug"])}.html#craft">{esc(FC.anchor(o["name"]))}</a></li>')
    for cn in FC.USED_BY.get(n, []):
        if cn in by:
            out.append(f'<li>Used in a recipe: <a href="{esc(by[cn]["slug"])}.html#craft">{esc(FC.anchor(cn))}</a></li>')
    return "\n".join(out)


def _rod_ld(r, rods, BASE, ORG, PERSON):
    url = BASE + r["slug"] + ".html"
    if FC.has(r["name"]):
        n = r["name"]
        return [
            {"@context": "https://schema.org", "@type": "Article", "headline": FC.h1(r)[:110],
             "description": rod_desc(r), "image": [BASE + r["img"]], "datePublished": CHECKED, "dateModified": FC.CCHECKED,
             "author": PERSON, "publisher": ORG, "mainEntityOfPage": {"@type": "WebPage", "@id": url},
             "articleSection": "Fisch Wiki", "keywords": f"how to craft {n.lower()} in fisch, {n.lower()} crafting recipe, how to get {n.lower()} fisch, {n.lower()} materials, {n.lower()} stats",
             "about": [{"@type": "VideoGame", "name": "Fisch", "gamePlatform": "Roblox"}, {"@type": "Thing", "name": f"{n} crafting recipe"}]},
            FC.howto_ld(r, url, BASE + r["img"]),
            {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in _faq(r, rods)]},
        ]
    if FQ.has(r["name"]):
        n = r["name"]
        ql = FQ.qlabel(n)
        return [
            {"@context": "https://schema.org", "@type": "Article", "headline": FQ.h1(r)[:110],
             "description": rod_desc(r), "image": [BASE + r["img"]], "datePublished": CHECKED, "dateModified": FQ.QCHECKED,
             "author": PERSON, "publisher": ORG, "mainEntityOfPage": {"@type": "WebPage", "@id": url},
             "articleSection": "Fisch Wiki", "keywords": f"how to get {n.lower()} fisch, {ql.lower()} fisch, {ql.lower()}, {FQ.npc_short(n).lower()} fisch, {n.lower()} stats",
             "about": [{"@type": "VideoGame", "name": "Fisch", "gamePlatform": "Roblox"}, {"@type": "Thing", "name": f"{n} ({ql})"}]},
            FQ.howto_ld(r, url, BASE + r["img"]),
            {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in _faq(r, rods)]},
        ]
    return [
        {"@context": "https://schema.org", "@type": "Article", "headline": f"{r['name']} in Fisch: How to Get It, Stats and Passive",
         "description": rod_desc(r), "image": [BASE + r["img"]], "datePublished": CHECKED, "dateModified": CHECKED,
         "author": PERSON, "publisher": ORG, "mainEntityOfPage": {"@type": "WebPage", "@id": url},
         "articleSection": "Fisch Wiki", "keywords": f"{r['name'].lower()} fisch, how to get {r['name'].lower()} fisch, {r['name'].lower()} stats",
         "about": {"@type": "VideoGame", "name": "Fisch", "gamePlatform": "Roblox"}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in _faq(r, rods)]},
    ]


# ---------- list page ----------
def _tiles(group):
    out = []
    for x in group:
        out.append(f'<a class="wiki-icon" href="{esc(x["slug"])}.html">'
                   f'<span class="wiki-icon-art rod-tile rarity-rod" style="{_rod_style(x)}"><img src="{esc(x["img"])}" width="239" height="450" alt="{esc(x["name"])} rod icon" loading="lazy"></span>'
                   f'<span class="wiki-icon-name">{esc(x["name"])}</span>'
                   f'<span class="wiki-icon-sub">{esc(cost_text(x))}</span></a>')
    return '<div class="wiki-icons wiki-icons-lg">' + "".join(out) + "</div>"


def _rod_table(group, caption):
    rows = []
    for x in group:
        s = x["stats"]
        rows.append("<tr>"
                    f'<th scope="row"><span class="rod-swatch" style="{_rod_style(x)}" aria-hidden="true"></span><a href="{esc(x["slug"])}.html">{esc(x["name"])}</a></th>'
                    f'<td data-sort="{x.get("price") or 0}">{esc(cost_text(x))}</td>'
                    f'<td>{esc(how_short(x))}</td>'
                    f'<td>{esc(x.get("location") or "—")}</td>'
                    f'<td data-sort="{_num(s.get("lure")) if s.get("lure") is not None else ""}">{esc(fmt_pct(s.get("lure")))}</td>'
                    f'<td data-sort="{_num(s.get("luck")) if s.get("luck") is not None else ""}">{esc(fmt_pct(s.get("luck")))}</td>'
                    f'<td data-sort="{_num(s.get("control")) if s.get("control") is not None else ""}">{esc(fmt_ctrl(s.get("control")))}</td>'
                    f'<td data-sort="{_num(s.get("resilience")) if s.get("resilience") is not None else ""}">{esc(fmt_pct(s.get("resilience")))}</td>'
                    f'<td data-sort="{(1e30 if str(s.get("max_weight")).lower() in ("inf","infinite") else _num(s.get("max_weight"))) if s.get("max_weight") is not None else ""}">{esc(fmt_kg(s.get("max_weight")))}</td>'
                    f'<td>{esc(_short_passive(x))}</td>'
                    "</tr>")
    heads = ["Rod", "Cost", "How to get", "Location", "Lure", "Luck", "Control", "Resil.", "Max kg", "Passive (confirmed)"]
    th = "".join(f'<th scope="col"><button type="button">{h}</button></th>' for h in heads)
    return (f'<div class="table-wrap"><table class="wiki-sort"><caption>{caption}</caption>'
            f"<thead><tr>{th}</tr></thead><tbody>{''.join(rows)}</tbody></table></div>")


def _grouped(rods):
    out = []
    for gid, heading, short, blurb in GROUPS:
        chunk = sorted([x for x in rods if x["group"] == gid], key=_sort_key)
        if chunk:
            out.append((gid, heading, short, blurb, chunk))
    return out


def list_faq(rods):
    n = len(rods)
    by = {x["name"]: x for x in rods}
    return [
        ("What is the best rod in Fisch?", "The Official Fisch Wiki's progression guide ends with the Olympian Godbreaker and the Stellarwave Melody as the two best all-round rods, and Fisch Calculator gives the same two. Both are long-term endgame goals; see our best rods page for every step before them."),
        ("How many rods are in Fisch?", f"This list covers {n} currently obtainable Fisch rods whose stats we could confirm with two or more sources. Limited, event-only and unobtainable rods are left out because players cannot get them right now."),
        ("What is the best early rod in Fisch?", "Most guides go Flimsy Rod, then the free Magma Rod from the Orc at Roslit Bay (one Pufferfish), then the Midas Rod from the Travelling Merchant for 55,000 C$."),
        ("Which Fisch rod has the most Luck?", "Sort the Luck column in the tables above. Among obtainable rods, extreme values such as the Tryhard Rod, Cinder Block Rod and Random Rod come with big drawbacks or unusual requirements, so check each rod's page before buying."),
        ("Do Fisch rods have rarities?", "No. Fisch does not give rods rarity tiers. Each rod has its own name color in the in-game rod menu, and we use that color for its swatch and icon border on this site."),
    ]


def list_body(rods):
    groups = _grouped(rods)
    nav = '<nav class="wiki-world-nav" aria-label="Jump to a rod group">' + "".join(
        f'<a class="wiki-world-jump" href="#{gid}" title="{esc(heading)} ({len(chunk)} rods)">{esc(short)}</a>' for gid, heading, short, blurb, chunk in groups) + \
        f'<a class="wiki-world-jump" href="{BEST}">Best rods</a></nav>'
    counts = ", ".join(f"{short.lower()} ({len(chunk)})" for gid, heading, short, blurb, chunk in groups)
    disputed = sum(1 for x in rods if x.get("stat_notes"))
    secs = []
    for gid, heading, short, blurb, chunk in groups:
        secs.append(f'<h2 id="{gid}">{esc(heading)}</h2><p>{esc(blurb)}</p>{_tiles(chunk)}'
                    f'{_rod_table(chunk, esc(heading) + " in Fisch (checked " + CHECKED_HUMAN + "). Tap a column to sort.")}')
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in list_faq(rods))
    full = [x for x in rods if is_full(x)]
    popular = " · ".join(f'<a href="{esc(x["slug"])}.html">{esc(x["name"])}</a>' for x in sorted(full, key=_sort_key))
    return f"""<div class="wrap wiki-page">{{CRUMBS}}
<article>
<header>
<p class="wiki-kicker"><a href="{HUB}">Fisch</a></p>
<h1>All Fisch Rods: Stats, Passives and How to Get Each</h1>
<p class="updated">By <a href="about.html" rel="author">Fridge</a> · Last updated: <time datetime="{CHECKED}">{CHECKED_HUMAN}</time></p>
</header>
<p class="lead">Every obtainable rod in Roblox Fisch, grouped by how you get it, with its cost, location, Lure Speed, Luck, Control, Resilience, max weight and confirmed passive. Each stat was checked on {CHECKED_HUMAN} against the Official Fisch Wiki and at least one other tracker (Bloxodes, Pocket Tactics, game.guide or BloxGuidesGG). Tap any rod for a full page with how to get it step by step.</p>
{nav}
<div class="callout"><strong>{len(rods)} obtainable rods:</strong> {esc(counts)}. Limited, event-only and unobtainable rods are not listed. Fisch has no rod rarity tiers, so each swatch and icon border uses the rod's own name color from the in-game rod menu. For {disputed} rods one tracker (almost always Pocket Tactics) lists an older figure for a stat; those notes are on each rod's page, and we show the value the other sources agree on.</div>
<p><strong>Popular rod guides:</strong> {popular}</p>
{''.join(secs)}
<p class="small wiki-credit" id="icon-credit">{ICON_CREDIT}. Fridge is not affiliated with Fisching or the wiki.</p>
<h2 id="choose">How Do You Choose a Rod in Fisch?</h2>
<p>Lure Speed decides how fast fish bite, Luck shifts catches toward rarer fish, Control widens the reeling bar, Resilience calms the fish while you reel, and max weight caps how heavy a fish you can land. Early on, a rod's passive (for example the Midas Rod's guaranteed Midas mutation) often matters more than raw Luck. Our <a href="{BEST}">best Fisch rods page</a> walks through the progression order that the Official Fisch Wiki, Fisch Calculator and How to Fisch agree on.</p>
<h2 id="related">Related Fisch Guides</h2>
<ul>
<li><a href="{BEST}">Best Fisch rods (2026): progression tier list</a></li>
<li><a href="{BAIT_LIST}">Fisch bait list</a></li>
<li><a href="fisch-codes.html">Fisch codes (December 2026)</a></li>
<li><a href="fisch-macro.html">Fisch macro guide</a>, <a href="fisch-exopanda-macro.html">ExoPanda Fisch macro setup</a> and <a href="is-macroing-allowed-in-fisch.html">is macroing allowed in Fisch?</a></li>
<li><a href="{HUB}">Fisch wiki</a></li>
</ul>
<h2 id="src-h">Sources</h2>
<ul>
<li><a href="https://fischipedia.org/wiki/Fishing_Rods" rel="noopener" target="_blank">Official Fisch Wiki: Fishing Rods</a> and each rod's page (rod data read {CHECKED_HUMAN})</li>
<li><a href="{SRC['Bloxodes'][1]}" rel="noopener" target="_blank">{esc(SRC['Bloxodes'][0])}</a></li>
<li><a href="{SRC['Pocket Tactics'][1]}" rel="noopener" target="_blank">{esc(SRC['Pocket Tactics'][0])}</a></li>
<li><a href="{SRC['game.guide'][1]}" rel="noopener" target="_blank">{esc(SRC['game.guide'][0])}</a></li>
<li><a href="{SRC['BloxGuidesGG'][1]}" rel="noopener" target="_blank">{esc(SRC['BloxGuidesGG'][0])}</a></li>
</ul>
<p class="small">Several trackers appear to draw on the Official Fisch Wiki, so agreement mainly protects against typos and stale numbers. Pocket Tactics often lists older stats from before rod rebalances; where it disagrees with every other source, the note sits on that rod's page.</p>
<section class="faq" id="faq" aria-labelledby="faq-h">
<h2 id="faq-h">Fisch Rods FAQ</h2>
{faq_html}
</section>
</article>
</div>"""


# ---------- best rods page ----------
def best_body(rods):
    by = {x["name"]: x for x in rods}
    stages = [("Early game", PATH[0:4]), ("Mid game", PATH[4:6]), ("Late game", PATH[6:11]), ("Endgame", PATH[11:])]
    secs = []
    n = 0
    for label, names in stages:
        cards = []
        for nm in names:
            r = by.get(nm)
            if not r:
                continue
            n += 1
            s = r["stats"]
            note = GUIDES.get(nm, {}).get("path_note", "")
            ql = (f' <a class="small" href="{esc(r["slug"])}.html#quest">{esc(FQ.anchor(nm))} →</a>' if FQ.has(nm) else "")
            if FC.has(nm):
                ql = f' <a class="small" href="{esc(r["slug"])}.html#craft">{esc(FC.anchor(nm))} →</a>'
            cards.append(f"""<li class="best-step"><a class="best-ic rarity-rod" style="{_rod_style(r)}" href="{esc(r['slug'])}.html"><img src="{esc(r['img'])}" width="239" height="450" alt="{esc(nm)} icon" loading="lazy"></a>
<div><h3><a href="{esc(r['slug'])}.html">{n}. {esc(nm)}</a></h3>
<p class="small">{esc(cost_text(r))} · Luck {esc(fmt_pct(s.get('luck')))} · Lure {esc(fmt_pct(s.get('lure')))} · Control {esc(fmt_ctrl(s.get('control')))} · Max {esc(fmt_kg(s.get('max_weight')))}</p>
<p>{esc(note)}{ql}</p></div></li>""")
        secs.append(f'<h2 id="{label.lower().replace(" ", "-")}">{label} Rods</h2><ol class="best-list">' + "".join(cards) + "</ol>")
    rows = []
    for i, nm in enumerate(PATH, 1):
        r = by.get(nm)
        if not r:
            continue
        s = r["stats"]
        rows.append(f"<tr><td>{i}</td><th scope='row'><a href='{esc(r['slug'])}.html'>{esc(nm)}</a></th><td>{esc(cost_text(r))}</td><td>{esc(fmt_pct(s.get('luck')))}</td><td>{esc(fmt_pct(s.get('lure')))}</td><td>{esc(fmt_ctrl(s.get('control')))}</td><td>{esc(fmt_pct(s.get('resilience')))}</td><td>{esc(fmt_kg(s.get('max_weight')))}</td></tr>")
    table = ('<div class="table-wrap"><table><caption>Fisch rod progression at a glance (stats checked ' + CHECKED_HUMAN + ')</caption>'
             "<thead><tr><th scope='col'>Step</th><th scope='col'>Rod</th><th scope='col'>Cost</th><th scope='col'>Luck</th><th scope='col'>Lure</th><th scope='col'>Control</th><th scope='col'>Resil.</th><th scope='col'>Max kg</th></tr></thead><tbody>"
             + "".join(rows) + "</tbody></table></div>")
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in best_faq(rods))
    return f"""<div class="wrap wiki-page">{{CRUMBS}}
<article>
<header>
<p class="wiki-kicker"><a href="{RODS_LIST}">Fisch rods</a></p>
<h1>Best Fisch Rods (2026): Rod Progression Tier List</h1>
<p class="updated">By <a href="about.html" rel="author">Fridge</a> · Last updated: <time datetime="{CHECKED}">{CHECKED_HUMAN}</time></p>
</header>
<p class="lead">The best rod in Fisch right now is the Olympian Godbreaker or the Stellarwave Melody, the two endgame picks the Official Fisch Wiki's progression guide ends with. Until you can reach them, the best rod for you is the next one on the path below. This order is the one that the Official Fisch Wiki Progression Guide, Fisch Calculator (checked October 29, 2026) and How to Fisch (September 2026) agree on, and every stat comes from our two-source <a href="{RODS_LIST}">Fisch rods list</a>.</p>
<nav class="wiki-world-nav" aria-label="Jump to a stage"><a class="wiki-world-jump" href="#early-game">Early</a><a class="wiki-world-jump" href="#mid-game">Mid</a><a class="wiki-world-jump" href="#late-game">Late</a><a class="wiki-world-jump" href="#endgame">Endgame</a><a class="wiki-world-jump" href="{RODS_LIST}">All rods</a></nav>
<h2 id="quick">What Is the Best Rod in Fisch Right Now?</h2>
<p>For money and everyday fishing, aim for the <a href="{esc(slug_for('Olympian Godbreaker', rods) or '')}.html">Olympian Godbreaker</a> (50,000,000 C$, Level 981, six full bestiaries) or the <a href="{esc(slug_for('Stellarwave Melody', rods) or '')}.html">Stellarwave Melody</a> (Lyren's questline during a Celestial Congregation). This is a progression list rather than a ranking of every rod: each step is the one guides recommend next because it unlocks faster money, XP or the area you need for the step after.</p>
{table}
{''.join(secs)}
<h2 id="quest-guides">Rod Quest Guides</h2>
<p>Many rods on this path, and plenty off it, come from NPC questlines rather than a shop. Each guide below walks through one quest from the first conversation to the reward.</p>
{quest_links_html(rods)}
<h2 id="craft-guides">Rod Crafting Recipes</h2>
<p>Several rods are crafted at the Ancient Archives anvil instead of bought. Each recipe guide lists every material, where to get it, the level and the C$ cost. The <a href="fisch-crafting.html">crafting overview</a> puts all {len([x for x in rods if FC.has(x["name"])])} recipes in one table.</p>
{craft_links_html(rods)}
<h2 id="why">Why This Order?</h2>
<p>Early rods are about getting out of Moosewood and earning C$: the Magma Rod is free, and the Midas Rod's guaranteed Midas mutation raises every sale. The Wisdom Rod is an XP rod for level gates. Mid-game rods open the deep sea (Fallen Rod in Tidefall, Rod Of The Depths in The Depths maze). Late-game rods add big Luck and passives with slashes or extra fish, and endgame rods need high levels, multiple bestiaries and millions of C$. Skipping steps usually means grinding with a weaker rod for longer.</p>
<h2 id="tips">Rod Progression Tips</h2>
<ul>
<li>Save Enchant Relics for the Midas Rod and later; enchanting starter rods slows you down.</li>
<li>If a step needs a Bestiary you have not finished, finish that island before buying a random merchant rod.</li>
<li>Keep an XP rod (Wisdom Rod, Great Rod of Oscar or Pinion's Aria) for level gates and a money rod for C$.</li>
<li>Check <a href="fisch-codes.html">Fisch codes</a> for free rewards that speed up the early steps.</li>
</ul>
<h2 id="related">Related Fisch Guides</h2>
<ul>
<li><a href="{RODS_LIST}">All Fisch rods with stats, filters and unlock guides</a></li>
<li><a href="{BAIT_LIST}">Fisch bait list</a></li>
<li><a href="fisch-enchantments.html">Fisch enchantments</a> and <a href="fisch-mutations.html">mutations</a>: what to add to a rod once you own it</li>
<li><a href="fisch-fish.html">Fisch fish list</a> and <a href="fisch-locations.html">locations</a>: where each rod pays off</li>
<li><a href="fisch-codes.html">Fisch codes</a> · <a href="fisch-macro.html">Fisch macro guide</a> · <a href="is-macroing-allowed-in-fisch.html">Is macroing allowed in Fisch?</a></li>
<li><a href="{HUB}">Fisch wiki</a></li>
</ul>
<h2 id="src-h">Sources</h2>
<ul>
<li><a href="{SRC['Progression'][1]}" rel="noopener" target="_blank">{esc(SRC['Progression'][0])}</a> (rod progression summary, read {CHECKED_HUMAN})</li>
<li><a href="{SRC['Fisch Calculator'][1]}" rel="noopener" target="_blank">{esc(SRC['Fisch Calculator'][0])}</a></li>
<li><a href="{SRC['How to Fisch'][1]}" rel="noopener" target="_blank">{esc(SRC['How to Fisch'][0])}</a> (lists the same order but skips the optional Celestial Rod step)</li>
<li>Stats: see the sources on the <a href="{RODS_LIST}">Fisch rods list</a>.</li>
</ul>
<section class="faq" id="faq" aria-labelledby="faq-h">
<h2 id="faq-h">Best Fisch Rods FAQ</h2>
{faq_html}
</section>
</article>
</div>"""


def best_faq(rods):
    return [
        ("What is the best rod in Fisch in 2026?", "The Olympian Godbreaker and the Stellarwave Melody. The Official Fisch Wiki's progression guide ends with both and recommends them for money-making and general use, and Fisch Calculator agrees."),
        ("What is the best beginner rod in Fisch?", "The Magma Rod. It is free from the Orc at Roslit Bay in exchange for one Pufferfish, beats the starter Flimsy Rod in every stat and can fish in lava."),
        ("What is the best money rod in Fisch early on?", "The Midas Rod from the Travelling Merchant (55,000 C$). Every fish it catches gets the Midas mutation, which raises its sell value."),
        ("What is the best XP rod in Fisch?", "Early on, the Wisdom Rod (crafted at Level 50) rewards perfect-catch streaks with extra XP. Later, the Great Rod of Oscar (1.35× XP) and Pinion's Aria are the XP picks on the progression path."),
        ("What level do you need for the best Fisch rods?", "The Olympian Godbreaker needs Level 981 and the Verdant Oath needs Level 1000. The Stellarwave Melody comes from a questline rather than a level gate."),
    ]


# ---------- bait ----------
BAIT_RARITY_ORDER = ["Trash", "Common", "Uncommon", "Unusual", "Rare", "Legendary", "Mythical", "Exotic", "Secret", "Limited", "Special"]


def _rc(color):
    c = color or "inherit"
    if c.startswith("linear-gradient"):
        m = re.search(r"#[0-9a-fA-F]{3,8}|rgba?\([^)]*\)", c)   # unslop: no gradient text, use the first color stop
        return f"color:{m.group(0) if m else 'inherit'};font-weight:600"
    return f"color:{c};font-weight:600"


def _bait_guide(baits):
    """Original how-to-choose section computed from the two-source bait stats above (no new facts)."""
    def top(k, n=3, special=True):
        v = [b for b in baits if b.get(k) is not None and (special or b["rarity"] != "Special")]
        return sorted(v, key=lambda b: -b[k])[:n]
    def names(lst, k):
        return ", ".join(f"{b['name']} ({b[k]:g}%, {b['rarity']})" for b in lst)
    neg_res = [b for b in baits if (b.get("resilience") or 0) < 0]
    neg_lure = [b for b in baits if (b.get("lure") or 0) < 0]
    neg_univ = [b for b in baits if (b.get("univ_luck") or 0) < 0]
    rods = {r["name"]: r for r in load_rods()}
    low = [r for r in rods.values() if r["stats"].get("resilience") not in (None, "") and _num(r["stats"]["resilience"]) is not None and _num(r["stats"]["resilience"]) < 0]
    low_names = sorted(r["name"] for r in low if is_full(r))[:4] or sorted(r["name"] for r in low)[:4]
    res_pick = top("resilience", 3, special=False)
    return f"""<h2 id="choose">Which Fisch Bait Should You Use?</h2>
<p>The tables above are long, so here is how we read them. These picks are worked out from the two-source stats on this page, not from extra claims: we sorted each column and looked at what you give up. Rarity is not the same as quality: lower-rarity baits sometimes beat higher-rarity ones in a single stat, and some high-rarity baits pay for one big number with a negative one.</p>
<h3>For rare fish on every cast: Universal Luck</h3>
<p>Universal Luck is the stat that helps no matter what you are fishing for. The highest values on the list are {names(top("univ_luck"), "univ_luck")}. Outside the Special group, the top picks are {names(top("univ_luck", 3, special=False), "univ_luck")}. {len(neg_univ)} baits have negative Universal Luck, so check that column before you load a bait just because its rarity looks impressive.</p>
<h3>For one target fish: Preferred Luck</h3>
<p>Preferred Luck only counts when the fish you want prefers that bait, which makes it a targeting tool rather than an all-round boost. The biggest Preferred Luck numbers are {names(top("pref_luck"), "pref_luck")}. If you are hunting a specific fish, look up what it prefers first; if you are just farming, a bait with Universal Luck is usually the safer choice.</p>
<h3>For heavy or slippery fish: Resilience</h3>
<p>Resilience calms the fish while you reel, which matters most on rods with low or negative Resilience. Rods in our list with a negative Resilience stat include {", ".join(low_names) or "a few late-game rods"}. Outside the Special group, the strongest Resilience baits are {names(res_pick, "resilience")}. {len(neg_res)} baits lower Resilience instead, so avoid those on a rod that already struggles in the reeling bar.</p>
<h3>For speed farming: Lure</h3>
<p>Lure changes how fast fish bite. The fastest baits are {names(top("lure"), "lure")}. {len(neg_lure)} baits have negative Lure, which means slower bites in exchange for their other stats; that trade is usually only worth it when you want the Luck or Resilience on that bait.</p>
<p class="small">Want the rod side of the equation? The <a href="{BEST}">best Fisch rods</a> page explains the progression order, and every rod page lists its Resilience so you can pair it with the right bait.</p>"""


def bait_list_body(baits):
    if not baits:
        return ""
    by = {}
    for b in baits:
        by.setdefault(b["rarity"], []).append(b)
    order = [r for r in BAIT_RARITY_ORDER if r in by] + [r for r in by if r not in BAIT_RARITY_ORDER]
    nav = '<nav class="wiki-world-nav" aria-label="Jump to a bait rarity">' + "".join(
        f'<a class="wiki-world-jump" href="#{esc(r.lower())}">{esc(r)}</a>' for r in order) + "</nav>"
    secs = []
    for r in order:
        rows = []
        for b in sorted(by[r], key=lambda x: x["name"]):
            st = lambda k: ("—" if b.get(k) is None else f"{b[k]:g}%")
            rows.append("<tr>"
                        f'<th scope="row"><span class="bait-name" style="{esc(_rc(b.get("color")))}">{esc(b["name"])}</span></th>'
                        f'<td data-sort="{b.get("pref_luck") if b.get("pref_luck") is not None else ""}">{st("pref_luck")}</td>'
                        f'<td data-sort="{b.get("univ_luck") if b.get("univ_luck") is not None else ""}">{st("univ_luck")}</td>'
                        f'<td data-sort="{b.get("lure") if b.get("lure") is not None else ""}">{st("lure")}</td>'
                        f'<td data-sort="{b.get("resilience") if b.get("resilience") is not None else ""}">{st("resilience")}</td>'
                        f'<td>{esc(b.get("where") or "—")}</td>'
                        f'<td>{esc(b.get("note") or "")}</td>'
                        "</tr>")
        heads = ["Bait", "Preferred Luck", "Universal Luck", "Lure", "Resilience", "Where to get (wiki)", "Notes"]
        th = "".join(f'<th scope="col"><button type="button">{h}</button></th>' for h in heads)
        color = by[r][0].get("color") or "inherit"
        secs.append(f'<h2 id="{esc(r.lower())}"><span style="{esc(_rc(color))}">{esc(r)}</span> Bait</h2>'
                    f'<div class="table-wrap"><table class="wiki-sort"><caption>{esc(r)} bait in Fisch (checked {CHECKED_HUMAN})</caption><thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>')
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in bait_faq(baits))
    return f"""<div class="wrap wiki-page">{{CRUMBS}}
<article>
<header>
<p class="wiki-kicker"><a href="{HUB}">Fisch</a></p>
<h1>Fisch Bait List: Every Bait, Stats and Where to Get It</h1>
<p class="updated">By <a href="about.html" rel="author">Fridge</a> · Last updated: <time datetime="{CHECKED}">{CHECKED_HUMAN}</time></p>
</header>
<p class="lead">All {len(baits)} non-limited Fisch baits we could confirm, grouped by their in-game rarity with the rarity colors the game uses. Each stat was checked on {CHECKED_HUMAN} against the Official Fisch Wiki and at least one other source; a dash means the sources did not agree.</p>
{nav}
<div class="callout"><strong>How bait works:</strong> Preferred Luck only applies to fish that prefer that bait, Universal Luck applies to every fish, Lure changes how fast fish bite and Resilience calms fish during reeling. Bait stacks with your <a href="{RODS_LIST}">rod's stats</a>. Limited (seasonal event) bait is left out of this list. Stats were matched between the Official Fisch Wiki and Bloxodes; the Where to get column comes from the Official Fisch Wiki only.</div>
{''.join(secs)}
{_bait_guide(baits)}
<h2 id="related">Related Fisch Guides</h2>
<ul><li><a href="{RODS_LIST}">All Fisch rods</a></li><li><a href="{BEST}">Best Fisch rods (2026)</a></li><li><a href="fisch-fish.html">Fisch fish list: which fish take which bait</a></li><li><a href="fisch-mutations.html">Fisch mutations</a></li><li><a href="fisch-codes.html">Fisch codes</a></li><li><a href="{HUB}">Fisch wiki</a></li></ul>
<h2 id="src-h">Sources</h2>
<ul>
<li><a href="https://fischipedia.org/wiki/Bait" rel="noopener" target="_blank">Official Fisch Wiki: Bait</a> (read {CHECKED_HUMAN})</li>
<li><a href="https://bloxodes.com/wiki/fisch/baits" rel="noopener" target="_blank">Bloxodes: Fisch baits</a></li>
</ul>
<section class="faq" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">Fisch Bait FAQ</h2>{faq_html}</section>
</article>
</div>"""


def bait_faq(baits):
    return [
        ("What is the difference between Preferred and Universal Luck in Fisch?", "Preferred Luck only boosts fish that prefer that bait. Universal Luck boosts every fish, but the Official Fisch Wiki notes it does not apply to a fish that already prefers that bait."),
        ("How do you get bait in Fisch?", "Most bait comes from Bait Crates, the Personal Aquarium and specific shops or NPCs. The Where to get column lists the sources the Official Fisch Wiki gives for each bait; Bloxodes confirms the stats but does not list sources, so treat that column as single-source."),
        ("What bait helps with Resilience in Fisch?", "Sort the Resilience column in the tables above. Resilience bait is the usual fix for rods with low or negative Resilience, such as the Midas Rod."),
    ]


# ---------- hub helpers ----------
def categories(data=None):
    data = data or load_data()
    return list(data.get("categories") or [])


def wiki_cats_html(data=None):
    rods = load_rods()
    baits = load_baits()
    cards = []
    if rods:
        cards.append(f'<a class="wiki-cat" role="listitem" href="{RODS_LIST}">Fishing Rods<small>{len(rods)} rods</small></a>')
        cards.append(f'<a class="wiki-cat" role="listitem" href="{BEST}">Best Rods<small>Progression</small></a>')
    if baits:
        cards.append(f'<a class="wiki-cat" role="listitem" href="{BAIT_LIST}">Bait<small>{len(baits)} baits</small></a>')
    try:
        import fischwiki2lib as F2
        c = F2.counts()
        for href, nm, sm in [(F2.FISH, "Fish", f"{c['fish']:,} fish"), (F2.LOCS, "Locations", f"{c['loc']} places"), (F2.MUTS, "Mutations", f"{c['mut']} mutations"),
                             (F2.ENCH, "Enchantments", f"{c['ench']} effects"), (F2.TOTS, "Totems", f"{c['tot']} totems"), (F2.NPCS, "NPCs", f"{c['npc']} NPCs"), (F2.EVTS, "Events", f"{c['ev']} dated events")]:
            cards.append(f'<a class="wiki-cat" role="listitem" href="{href}">{nm}<small>{sm}</small></a>')
    except ImportError:
        pass
    cards.append('<a class="wiki-cat" role="listitem" href="fisch-codes.html">Codes<small>Working codes</small></a>')
    cards.append('<a class="wiki-cat" role="listitem" href="fisch-macro.html">Macro<small>AFK guide</small></a>')
    return '<div class="wiki-cats" role="list">\n' + "\n".join(cards) + "\n</div>"


def popular_links_html():
    rods = load_rods()
    full = sorted([x for x in rods if is_full(x)], key=_sort_key)
    return ", ".join(f'<a href="{esc(x["slug"])}.html">{esc(x["name"])}</a>' for x in full)


def planned_names(data=None):
    return []


LASTMOD = {}


def quest_links_html(rods=None, cls=""):
    """Keyword-anchored links to every rod quest guide (rods table, best rods, hub)."""
    rods = rods or load_rods()
    qs = sorted([x for x in rods if FQ.has(x["name"])], key=lambda x: x["name"].lower())
    return f'<ul class="fq-links{cls}">' + "".join(f'<li><a href="{esc(x["slug"])}.html#quest">{esc(FQ.anchor(x["name"]))}</a> <span class="small">({esc(FQ.qlabel(x["name"]))}, {esc(FQ.npc_short(x["name"]))})</span></li>' for x in qs) + "</ul>"


def craft_links_html(rods=None, cls=""):
    """Keyword-anchored links to every rod crafting guide (rods table, best rods, hub)."""
    return FC.links_html(rods or load_rods(), cls)


def write_pages(page, write, BASE, ORG, PERSON):
    rods = load_rods()
    paths = []
    noindex = []
    if not rods:
        return paths, CHECKED
    hub_crumb = [("Home", "index.html"), ("Games", "games.html"), ("Fisch", HUB)]

    # rods list
    t = "Fisch Rods List (2026): Stats, Passives & How to Get"
    d = f"All {len(rods)} obtainable Fisch rods with Lure, Luck, Control, Resilience, max weight, passives and how to get each, checked with two sources. See the list."
    _check_seo(t, d, RODS_LIST)
    item_list = {"@context": "https://schema.org", "@type": "ItemList", "name": "Fisch fishing rods", "numberOfItems": len(rods),
                 "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": x["name"], "url": BASE + x["slug"] + ".html"}
                                     for i, x in enumerate([y for g in _grouped(rods) for y in g[4]])]}
    write(RODS_LIST, page(RODS_LIST, t, d, hub_crumb + [("Rods", RODS_LIST)], list_body(rods), active=HUB, og_type="website",
                          image=BASE + _ver("assets/fisch/rods-og.webp"), image_alt="Fisch rods list: rod icons from the Official Fisch Wiki",
                          ld=[{"@context": "https://schema.org", "@type": "CollectionPage", "name": t, "description": d, "url": BASE + RODS_LIST,
                               "datePublished": CHECKED, "dateModified": CHECKED, "publisher": ORG,
                               "about": {"@type": "VideoGame", "name": "Fisch", "gamePlatform": "Roblox"}},
                              item_list,
                              {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                                  {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in list_faq(rods)]}]))
    paths.append(RODS_LIST)
    LASTMOD[RODS_LIST] = FQ.QCHECKED
    print("fisch", RODS_LIST, "T", len(t), "D", len(d))

    # best rods
    t = "Best Fisch Rods (2026): Rod Progression Tier List"
    d = "The best rods in Fisch for 2026 in progression order, from the free Magma Rod to the Olympian Godbreaker, with costs and two-source stats. See the list."
    _check_seo(t, d, BEST)
    by = {x["name"]: x for x in rods}
    best_items = [by[n] for n in PATH if n in by]
    write(BEST, page(BEST, t, d, hub_crumb + [("Rods", RODS_LIST), ("Best rods", BEST)], best_body(rods), active=HUB, og_type="article",
                     image=BASE + _ver("assets/fisch/rods-og.webp"), image_alt="Best Fisch rods progression",
                     ld=[{"@context": "https://schema.org", "@type": "Article", "headline": "Best Fisch Rods (2026): Rod Progression Tier List", "description": d,
                          "image": [BASE + _ver("assets/fisch/rods-og.webp")], "datePublished": CHECKED, "dateModified": CHECKED, "author": PERSON, "publisher": ORG,
                          "mainEntityOfPage": {"@type": "WebPage", "@id": BASE + BEST}, "about": {"@type": "VideoGame", "name": "Fisch", "gamePlatform": "Roblox"}},
                         {"@context": "https://schema.org", "@type": "ItemList", "name": "Fisch rod progression", "itemListOrder": "https://schema.org/ItemListOrderAscending",
                          "numberOfItems": len(best_items),
                          "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": x["name"], "url": BASE + x["slug"] + ".html"} for i, x in enumerate(best_items)]},
                         {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                             {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in best_faq(rods)]}]))
    paths.append(BEST)
    LASTMOD[BEST] = FQ.QCHECKED
    print("fisch", BEST, "T", len(t), "D", len(d))

    # rod pages
    for r in rods:
        path = r["slug"] + ".html"
        t, d = rod_title(r), rod_desc(r)
        _check_seo(t, d, path)
        indexable = (prose_words(r) >= INDEX_MIN_PROSE) and (not FC.has(r["name"]))
        write(path, page(path, t, d, hub_crumb + [("Rods", RODS_LIST), (r["name"], path)], rod_body(r, rods), active=HUB, og_type="article",
                         image=BASE + r["img"], image_alt=(f"{r['name']} rod icon, the reward for the {FQ.qlabel(r['name'])} at {FQ.Q[r['name']]['area']} in Fisch" if FQ.has(r["name"]) else (f"{r['name']} rod icon, crafted at the Ancient Archives anvil in Fisch" if FC.has(r["name"]) else f"{r['name']} rod icon from Fisch")), ld=_rod_ld(r, rods, BASE, ORG, PERSON),
                         robots=None if indexable else "noindex,follow"))
        (paths if indexable else noindex).append(path)
        if FQ.has(r["name"]):
            LASTMOD[path] = FQ.QCHECKED
        if FC.has(r["name"]):
            LASTMOD[path] = FC.CCHECKED
    print(f"fisch rods: {len(rods)} rod pages, {len(paths) - 2} indexed, {len(noindex)} noindex (prose < {INDEX_MIN_PROSE} words)")
    for r in rods:
        if is_full(r) and prose_words(r) < INDEX_MIN_PROSE:
            print("  full guide under threshold:", r["name"], prose_words(r))

    baits = load_baits()
    if baits:
        t = "Fisch Bait List (2026): All Bait Stats & Where to Get"
        d = f"All {len(baits)} Fisch baits by rarity with Preferred Luck, Universal Luck, Lure and Resilience, plus where to get each, checked with two sources. See the list."
        _check_seo(t, d, BAIT_LIST)
        write(BAIT_LIST, page(BAIT_LIST, t, d, hub_crumb + [("Bait", BAIT_LIST)], bait_list_body(baits), active=HUB, og_type="website",
                              ld=[{"@context": "https://schema.org", "@type": "CollectionPage", "name": t, "description": d, "url": BASE + BAIT_LIST,
                                   "datePublished": CHECKED, "dateModified": CHECKED, "publisher": ORG,
                                   "about": {"@type": "VideoGame", "name": "Fisch", "gamePlatform": "Roblox"}},
                                  {"@context": "https://schema.org", "@type": "ItemList", "name": "Fisch bait", "numberOfItems": len(baits),
                                   "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": b["name"], "url": BASE + BAIT_LIST + "#" + b["rarity"].lower()} for i, b in enumerate(baits)]},
                                  {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                                      {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in bait_faq(baits)]}]))
        paths.append(BAIT_LIST)
        print("fisch", BAIT_LIST, "T", len(t), "D", len(d))
    return paths, CHECKED
