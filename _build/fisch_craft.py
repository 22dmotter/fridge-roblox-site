"""Crafting-recipe sections for the crafted Fisch rods (Dec 2026).
Each crafted rod keeps its existing slug (fisch-<rod>.html) and gains a full crafting guide (#craft) built from fisch_craft_data.C."""
import html, json, os, re, hashlib, urllib.parse
from fisch_craft_data import C, M

HERE = os.path.dirname(os.path.abspath(__file__))
CCHECKED = "2026-12-04"
CCHECKED_HUMAN = "December 4, 2026"
CRAFT_PAGE = "fisch-crafting.html"
LOCS_PAGE = "fisch-locations.html"
FISH_PAGE = "fisch-fish.html"
NPCS_PAGE = "fisch-npcs.html"
IMG = "assets/fisch/img/"
CREDIT = ('Images: <a href="https://fischipedia.org/" rel="noopener" target="_blank">Official Fisch Wiki</a>, '
          '<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" rel="noopener" target="_blank">CC BY-NC-SA 4.0</a>; game artwork © Fisching')
WIKI = "https://fischipedia.org/wiki/"

STATION_SRC = [("Fisch Wiki (fisch.wiki): Ancient Archives", "https://fisch.wiki/wiki/ancient-archives/"),
               ("Fisch Calculator: Celestial Rod and Magic Thread guides", "https://fischcalculator.com/guides/rods/celestial-rod/"),
               ("Video Games Chronicle: Ancient Archives door and fragments", "https://www.videogameschronicle.com/guide/fisch-ancient-archives-fragments/"),
               ("Beebom: How to open the Ancient Archives door", "https://beebom.com/fisch-ancient-archives-fragments-guide/"),
               ("VG247: Ancient Archives puzzle", "https://www.vg247.com/roblox-fisch-ancient-archives-puzzle")]


def esc(s):
    return html.escape(str(s), quote=True)


def _slug(n):
    return re.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-")


def _j(n):
    return json.load(open(os.path.join(HERE, n)))


_FISH = {f["n"]: f for f in _j("fisch2/fish.json")}
_LOCSET = set()
for _f in _FISH.values():
    if _f.get("a"):
        _LOCSET.add(_f["a"])
for _x in _j("fisch2/npc.json"):
    _LOCSET.add(_x["l"])
for _x in _j("fisch_rods.json"):
    if _x.get("location"):
        _LOCSET.add(_x["location"])
_LOC_IMG = {x["n"]: x for x in _j("fisch2/loc.json")}


def has(name):
    return name in C


def names():
    return list(C)


def anchor(name):
    return f"{name} crafting recipe"


def lv(name):
    return C[name]["level"]


def cost_txt(name, short=False):
    c = C[name]["cost"]
    return ("No C$ cost" if not short else "Free") if not c else f"{c:,} C$"


def _mat_phrase(name):
    ms = [f"{q} {m}" if q > 1 else f"1 {m}" for m, q in C[name]["mats"]]
    return ms[0] if len(ms) == 1 else ", ".join(ms[:-1]) + " and " + ms[-1]


def n_items(name):
    return len(C[name]["mats"])


def n_pieces(name):
    return sum(q for _, q in C[name]["mats"])


def title(r):
    n = r["name"]
    for t in (f"How to Craft {n} in Fisch: Full Recipe & Materials", f"How to Craft {n} in Fisch: Recipe & Materials",
              f"How to Craft {n} in Fisch: Full Recipe", f"How to Craft {n} in Fisch: Recipe", f"How to Craft {n} in Fisch"):
        if len(t) < 60:
            return t
    return f"{n} Crafting Recipe in Fisch"[:59]


def h1(r):
    return f"How to Craft the {r['name']} in Fisch: Crafting Recipe and Materials"


_USED = set()
_CTAS = ["Start crafting now!", "See every material!", "Get the recipe!", "Plan your craft!", "Open the guide!", "Follow the steps!", "Check the recipe!", "Gather the items!"]


def desc(r):
    n = r["name"]
    h = int(hashlib.md5(("craft" + n).encode()).hexdigest(), 16)
    k, lvl, cs = n_items(n), lv(n), cost_txt(n)
    costp = "no C$ cost" if not C[n]["cost"] else cs
    items = _mat_phrase(n)
    sk = [
        f"How to craft the {n} in Fisch: Level {lvl}, {costp} and the full recipe, with where to get all {k} material{'s' if k != 1 else ''}.",
        f"{n} crafting recipe for Fisch: {k} material{'s' if k != 1 else ''}, Level {lvl} and {costp}. Where to find each item and how to use the anvil.",
        f"Want the {n} in Fisch? Craft it at the Ancient Archives anvil. Recipe, {costp}, Level {lvl} and a source for every material.",
        f"Craft the {n} in Fisch: {items} for {costp} at Level {lvl}. Every material and the anvil explained.",
        f"Full {n} recipe for Fisch with Level {lvl}, {costp}, material sources, crafting steps and the mistakes to avoid.",
        f"Your {n} crafting guide for Fisch: what to bring to the Ancient Archives, where each of the {k} item{'s' if k != 1 else ''} comes from and what it costs.",
        f"Where to get every {n} material in Fisch, plus the Level {lvl} requirement, {costp} and how to craft it step by step.",
        f"How to get the {n} in Fisch: a crafting rod. Level {lvl}, {costp}, the recipe and where each ingredient drops.",
    ]
    extras = ["", " Sources compared.", " Updated December 2026.", " Checked with two sources.", " With a materials table."]
    for i in range(len(sk)):
        body = sk[(h + i) % len(sk)]
        for ex in extras:
            for c in range(len(_CTAS)):
                d = f"{body}{ex} {_CTAS[(h // 7 + c) % len(_CTAS)]}"
                if 140 <= len(d) <= 160 and d not in _USED:
                    _USED.add(d)
                    return d
    raise SystemExit("no craft description for " + n)


def lead(r):
    n = r["name"]
    c = C[n]
    first = (f"To craft the {n} in Fisch, take {_mat_phrase(n)} to the Crafting Anvil in the Ancient Archives"
             + (f" and pay {cost_txt(n)}." if c["cost"] else "; it costs no C$.") + f" The recipe unlocks at Level {c['level']}.")
    return esc(first) + " " + esc(c["intro"])


# ---- generic text, used both in the page and in the word count ----
def station_paras(n):
    return [
        f"The {n} is made at the Crafting Anvil at the far end of the Ancient Archives, the cave under Ancient Isle. Sail to the island, then drop into the cave behind the waterfall on its west side (GPS 5870, 160, 415) and take the rope down.",
        "A round stone door guards the archive. You open it with four fragments (Ancient, Solar, Earth and Deep Sea) placed on matching pillars and turned to face front during an Eclipse. Current guides say one player can do this alone, and the door stays open for you once it is unlocked.",
        "Inside, glide across the gaps in the broken bridge to reach the anvil at the end. Interact with it, choose the rod, check that each material counter is full and confirm the craft."]


def how_para(n):
    c = C[n]
    return (f"You need Level {c['level']} before the anvil lists this recipe. The craft consumes every item in the table above together with the C$ price, "
            f"so double-check that you are holding {n_pieces(n)} item{'s' if n_pieces(n) != 1 else ''} across {n_items(n)} material{'s' if n_items(n) != 1 else ''} before you press craft. "
            "Items that must carry a mutation need that exact mutated version in your inventory; a plain copy will not count.")


FINAL_STEPS = ["Open the Ancient Archives door if you have not already, then glide over the broken bridge to the Crafting Anvil.",
               "Interact with the anvil, open the rod list and select the rod.",
               "Check that every material counter is full, then confirm the craft and pay any C$ cost.",
               "Equip the rod from your inventory."]


def _link_html(link, rods_by_name):
    if not link:
        return ""
    k = link[0]
    if k == "fish":
        return f'<a href="{FISH_PAGE}?q={urllib.parse.quote(link[1])}">{esc(link[1])} fish page</a>'
    if k == "loc":
        if link[1] in _LOCSET:
            return f'<a href="{LOCS_PAGE}#{_slug(link[1])}">{esc(link[1])}</a>'
        return esc(link[1])
    if k == "rod":
        r = rods_by_name.get(link[1])
        return f'<a href="{esc(r["slug"])}.html">{esc(link[1])}</a>' if r else esc(link[1])
    if k == "npcs":
        return f'<a href="{NPCS_PAGE}">NPC directory</a>'
    return ""


def _mat_img(m, rod):
    f = _FISH.get(m)
    if f and f.get("i") and os.path.exists(os.path.join(HERE, "..", IMG, "fish", f["i"] + ".webp")):
        return (f'<img src="{IMG}fish/{esc(f["i"])}.webp" alt="{esc(m)}, a crafting material for the {esc(rod)} in Fisch" width="40" height="40" loading="lazy" decoding="async"> ')
    return ""


def recipe_table(r, rods_by_name):
    n = r["name"]
    rows = []
    for m, q in C[n]["mats"]:
        where, link = M[m]
        rows.append(f"<tr><th scope='row'>{_mat_img(m, n)}{esc(m)}</th><td>{q}</td><td>{esc(where)}</td><td>{_link_html(link, rods_by_name)}</td></tr>")
    cost = f"<tr><th scope='row'>C$ cost</th><td>1</td><td>{esc(cost_txt(n))} at the anvil.</td><td></td></tr>"
    return ('<div class="table-wrap"><table class="sfa-table"><caption>' + esc(n) + ' crafting recipe: materials, quantity and where to get each (Official Fisch Wiki and game.guide agree on the recipe)</caption>'
            "<thead><tr><th scope='col'>Material</th><th scope='col'>Qty</th><th scope='col'>Where to get it</th><th scope='col'>More</th></tr></thead>"
            f"<tbody>{''.join(rows)}{cost}</tbody></table></div>")


def fish_table(r):
    n = r["name"]
    names_ = [m for m, _ in C[n]["mats"] if m in _FISH]
    if not names_:
        return ""
    rows = []
    for nm in names_:
        f = _FISH[nm]
        j = lambda xs: esc(", ".join(xs)) if xs else "Any"
        rows.append(f"<tr><th scope='row'>{_mat_img(nm, n)}{esc(nm)}</th><td>{esc(f['r'])}</td><td>{esc(f['a'] or '—')}</td><td>{j(f['b'])}</td><td>{j(f['w'])}</td><td>{j(f['s'])}</td><td>{j(f['t'])}</td></tr>")
    return (f'<h3 id="craft-fish">Where to catch the {esc(n)} materials</h3>'
            "<p>Base catch conditions for the materials above that are fish. Mutations and the hunts or cages named in the steps still decide how you actually land them.</p>"
            '<div class="table-wrap"><table class="sfa-table"><caption>Craft materials you fish up: where and when they bite (Official Fisch Wiki and a second fish database agree)</caption>'
            "<thead><tr><th scope='col'>Material</th><th scope='col'>Rarity</th><th scope='col'>Location</th><th scope='col'>Bait</th><th scope='col'>Weather</th><th scope='col'>Season</th><th scope='col'>Time</th></tr></thead>"
            f"<tbody>{''.join(rows)}</tbody></table></div>")


def related_crafts(r, rods):
    n = r["name"]
    by = {x["name"]: x for x in rods}
    mine = {m for m, _ in C[n]["mats"]}
    shared = [k for k in C if k != n and k in by and mine & {m for m, _ in C[k]["mats"]}]
    near = sorted([k for k in C if k != n and k in by and k not in shared], key=lambda k: abs(int(C[k]["level"]) - int(C[n]["level"])))
    return (shared[:4] + near)[:6]


def sections(r, rods, locs_page=LOCS_PAGE):
    n = r["name"]
    c = C[n]
    by = {x["name"]: x for x in rods}
    out = []
    li = "ancient-isle"
    fig = ""
    if os.path.exists(os.path.join(HERE, "..", IMG, "loc", li + ".webp")):
        fig = (f'<div class="fq-figs"><figure class="fq-fig fq-wide"><img src="{IMG}loc/{li}.webp" width="480" height="270" alt="Ancient Isle in Fisch, the island above the Ancient Archives where the {esc(n)} is crafted" loading="lazy" decoding="async">'
               f'<figcaption>Ancient Isle, home of the crafting anvil for the {esc(n)}</figcaption></figure></div><p class="small wiki-credit">{CREDIT}</p>')
    facts = [("Station", "Crafting Anvil, Ancient Archives (under Ancient Isle)"), ("Level", c["level"]), ("C$ cost", cost_txt(n)),
             ("Materials", f"{n_items(n)} item type{'s' if n_items(n) != 1 else ''}, {n_pieces(n)} piece{'s' if n_pieces(n) != 1 else ''} in total")]
    dl = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in facts)
    out.append(f'<h2 id="craft">How to Craft the {esc(n)} in Fisch</h2>'
               f'<p>{esc(n)} is a crafted rod, so no shop sells it. You build it at the Crafting Anvil in the <a href="{locs_page}#ancient-archives">Ancient Archives</a> with the items below. '
               f'Every recipe is also on our <a href="{CRAFT_PAGE}">Fisch rod crafting recipes</a> page.</p><dl class="fq-facts">{dl}</dl>{fig}')
    out.append(f'<h2 id="recipe">{esc(n)} Crafting Recipe</h2><p>{esc(how_para(n))}</p>{recipe_table(r, by)}')
    st = [f'<h2 id="craft-steps">{esc(n)} Crafting Steps</h2><p>Gather the materials first, then make one trip to the anvil.</p>']
    for i, (t, steps) in enumerate(c["gather"], 1):
        st.append(f'<h3 id="stage-{i}">{i}. {esc(t)}</h3><ol>' + "".join(f"<li>{esc(s)}</li>" for s in steps) + "</ol>")
    k = len(c["gather"]) + 1
    st.append(f'<h3 id="stage-{k}">{k}. Craft the {esc(n)} at the Ancient Archives</h3><ol>' + "".join(f"<li>{esc(s)}</li>" for s in FINAL_STEPS) + "</ol>")
    out.append("".join(st))
    out.append(fish_table(r))
    out.append(f'<h2 id="craft-station">Where Is the Crafting Station for the {esc(n)}?</h2>' + "".join(f"<p>{esc(p)}</p>" for p in station_paras(n)))
    out.append(f'<h2 id="craft-tips">{esc(n)} Crafting Tips</h2><ul>' + "".join(f"<li>{esc(x)}</li>" for x in c["tips"] if x) + "</ul>")
    out.append(f'<h3 id="mistakes">Common {esc(n)} crafting mistakes</h3><ul>' + "".join(f"<li>{esc(x)}</li>" for x in c["mistakes"] if x) + "</ul>")
    if c.get("notes"):
        out.append('<h3 id="conflicts">Where the sources disagree</h3><ul>' + "".join(f"<li>{esc(x)}</li>" for x in c["notes"]) + "</ul>")
    src = "".join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(l)}</a></li>' for l, u in c["src"])
    src += "".join(f'<li><a href="{WIKI}{esc(p)}" rel="noopener" target="_blank">Official Fisch Wiki: {esc(urllib.parse.unquote(p).replace("_", " "))}</a></li>' for p in c.get("wiki", []))
    st_src = "".join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(l)}</a></li>' for l, u in STATION_SRC[:3])
    out.append(f'<h3 id="craft-src">Crafting sources (read {CCHECKED_HUMAN})</h3><p class="small">A recipe line or a material source is kept only when two or more of these sources agree; anything only one source mentions is left out. Recipe numbers follow the Official Fisch Wiki and game.guide; older guides that disagree are listed above.</p>'
               f'<ul class="small">{src}{st_src}</ul>')
    rel = related_crafts(r, rods)
    if rel:
        out.append('<h3 id="more-crafts">More Fisch rod crafting recipes</h3><ul>' + "".join(f'<li><a href="{esc(by[k]["slug"])}.html#craft">{esc(anchor(k))}</a> (Level {esc(C[k]["level"])}, {esc(cost_txt(k))})</li>' for k in rel) + "</ul>")
    return "\n".join(x for x in out if x)


def faq(r):
    n = r["name"]
    c = C[n]
    cost_s = "It costs no C$; you pay only with materials." if not c["cost"] else f"It costs {cost_txt(n)} at the anvil, on top of the materials."
    out = [(f"How can I craft the {n} in Fisch, step by step?", f"Reach Level {c['level']}, collect {_mat_phrase(n)}, then use the Crafting Anvil in the Ancient Archives under Ancient Isle." + ("" if not c["cost"] else f" Pay {cost_txt(n)} to finish.")),
           (f"Which materials go into the {n} recipe?", f"{_mat_phrase(n).capitalize()}. " + cost_s),
           (f"Where do you craft the {n}?", "At the Crafting Anvil at the end of the Ancient Archives, the cave behind the waterfall on the west side of Ancient Isle (GPS 5870, 160, 415)."),
           (f"Which level unlocks the {n} recipe?", f"Level {c['level']}. " + cost_s)]
    seen = {a.lower() for a, _ in out}
    for a, b in c.get("faq", []):
        if a.lower() not in seen:
            out.append((a, b))
            seen.add(a.lower())
    return out


def prose_text(r):
    n = r["name"]
    c = C[n]
    parts = [c["intro"], how_para(n)] + station_paras(n) + FINAL_STEPS + [s for _, ss in c["gather"] for s in ss] + [t for t, _ in c["gather"]]
    parts += c["tips"] + c["mistakes"] + c.get("notes", []) + [a + " " + b for a, b in faq(r)] + [M[m][0] for m, _ in c["mats"]]
    return " ".join(x for x in parts if x)


def prose_words(r):
    return len(re.findall(r"[A-Za-z0-9][\w'’.-]*", prose_text(r)))


def howto_ld(r, url, image):
    n = r["name"]
    c = C[n]
    steps = [{"@type": "HowToStep", "position": i, "name": t, "text": " ".join(ss), "url": f"{url}#stage-{i}"} for i, (t, ss) in enumerate(c["gather"], 1)]
    k = len(c["gather"]) + 1
    steps.append({"@type": "HowToStep", "position": k, "name": f"Craft the {n} at the Ancient Archives", "text": " ".join(FINAL_STEPS), "url": f"{url}#stage-{k}"})
    supply = [{"@type": "HowToSupply", "name": m, "requiredQuantity": q} for m, q in c["mats"]]
    if c["cost"]:
        supply.append({"@type": "HowToSupply", "name": "C$ (in-game currency)", "requiredQuantity": c["cost"]})
    return {"@context": "https://schema.org", "@type": "HowTo", "name": f"How to craft the {n} in Fisch",
            "description": f"Crafting recipe for the {n} in Roblox Fisch: Level {c['level']}, {cost_txt(n)}, {_mat_phrase(n)}, and the steps to make it at the Ancient Archives anvil.",
            "image": image, "supply": supply, "tool": [{"@type": "HowToTool", "name": "Crafting Anvil (Ancient Archives)"}], "step": steps, "inLanguage": "en"}


def _sort(rods):
    return sorted([x for x in rods if has(x["name"])], key=lambda x: (int(C[x["name"]]["level"]), x["name"]))


def links_html(rods, cls=""):
    cr = _sort(rods)
    return (f'<ul class="fq-links{cls}">' + "".join(
        f'<li><a href="{esc(x["slug"])}.html#craft">{esc(anchor(x["name"]))}</a> <span class="small">(Level {esc(C[x["name"]]["level"])}, {esc(cost_txt(x["name"], True))})</span></li>' for x in cr) + "</ul>")


def overview_table(rods):
    cr = _sort(rods)
    rows = []
    for x in cr:
        n = x["name"]
        c = C[n]
        mats = ", ".join(f"{q}× {m}" for m, q in c["mats"])
        col = esc(x.get("color") or "#9aaabe")
        thumb = ""
        if x.get("img"):
            thumb = (f'<span class="sfa-th sfa-th-real rodth" style="--rar:{col}">'
                     f'<img src="{esc(x["img"])}" alt="{esc(n)} rod in Fisch" width="56" height="56" loading="lazy" decoding="async">'
                     f'</span>')
        rows.append(f'<tr><th scope="row"><span class="sfa-nm">{thumb}<a href="{esc(x["slug"])}.html#craft">{esc(anchor(n))}</a></span></th>'
                    f'<td data-sort="{c["level"]}">{esc(c["level"])}</td>'
                    f'<td data-sort="{c["cost"]}">{esc(cost_txt(n))}</td><td>{esc(mats)}</td></tr>')
    return ('<div class="table-wrap"><table class="wiki-sort sfa-table" id="craft-table"><caption>Every crafted Fisch rod: level, C$ cost and materials (checked ' + CCHECKED_HUMAN + ')</caption>'
            '<thead><tr><th scope="col"><button type="button">Rod recipe</button></th><th scope="col"><button type="button">Level</button></th><th scope="col"><button type="button">C$ cost</button></th><th scope="col">Materials</th></tr></thead>'
            f"<tbody>{''.join(rows)}</tbody></table></div>")


def material_index(rods):
    """material -> list of rods that use it, for the overview page."""
    idx = {}
    for x in _sort(rods):
        for m, q in C[x["name"]]["mats"]:
            idx.setdefault(m, []).append((x, q))
    return idx


# crafted rods that need another rod to farm a material (for "related" links on that rod's page)
USED_BY = {"Trident Rod": ["Riptide Rod"], "Magma Rod": ["Rod Of The Eternal King"], "Mythical Rod": ["Wisdom Rod"],
           "Great Dreamer Rod": ["Lucid Rod"], "Decayed Rod": ["Toxinburst Rod"]}
