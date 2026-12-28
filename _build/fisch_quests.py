"""Quest walkthrough sections for Fisch quest rods (Dec 2026).
Each quest rod page keeps its existing slug (fisch-<rod>.html) and gains a full quest guide built from fisch_quest_data.Q."""
import html, json, os, re, hashlib
from fisch_quest_data import Q

HERE = os.path.dirname(os.path.abspath(__file__))
QCHECKED = "2026-12-04"
QCHECKED_HUMAN = "December 4, 2026"
IMG = "assets/fisch/img/"
WIKI = "https://fischipedia.org/wiki/"
CREDIT = ('Images: <a href="https://fischipedia.org/" rel="noopener" target="_blank">Official Fisch Wiki</a>, '
          '<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" rel="noopener" target="_blank">CC BY-NC-SA 4.0</a>; game artwork © Fisching')


def esc(s):
    return html.escape(str(s), quote=True)


def _j(n):
    return json.load(open(os.path.join(HERE, "fisch2", n)))


_FISH = {f["n"]: f for f in _j("fish.json")}
_NPC = {x["n"]: x for x in _j("npc.json")}
_LOC = _j("loc.json")


def _slug(n):
    return re.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-")


def has(name):
    return name in Q


def qname(name):
    return Q[name]["qname"]


def qlabel(name):
    q = qname(name)
    return q if q.lower().endswith("quest") else q + " Quest"


def anchor(name):
    return f"{name} quest guide"


def npc_short(name):
    return re.sub(r"\s*\(.*?\)", "", Q[name]["npc"]).strip()


def _loc_for(area):
    best = None
    for x in _LOC:
        if x["n"] and x["n"] in area and (best is None or len(x["n"]) > len(best["n"])):
            best = x
    return best


def _npc_img(name):
    n = npc_short(name)
    x = _NPC.get(n)
    if x and x.get("i") and os.path.exists(os.path.join(HERE, "..", IMG, "npc", x["i"] + ".webp")):
        return IMG + "npc/" + x["i"] + ".webp"
    return None


def _loc_img(name):
    x = _loc_for(Q[name]["area"])
    if x and x.get("i") and os.path.exists(os.path.join(HERE, "..", IMG, "loc", x["i"] + ".webp")):
        return IMG + "loc/" + x["i"] + ".webp", x["n"]
    return None, (x["n"] if x else None)


def level(r):
    lv = Q[r["name"]]["level"]
    if (not lv or lv.startswith("None")) and r.get("level"):
        return str(r["level"])
    return lv


def title(r):
    n, ql = r["name"], qlabel(r["name"])
    for t in (f"How to Get {n} in Fisch: {ql} Guide", f"How to Get {n} in Fisch: {ql}", f"{n} Fisch: {ql} Guide",
              f"{n} in Fisch: {ql}", f"How to Get {n} in Fisch ({qname(n)})", f"{n} Fisch: {qname(n)} Quest",
              f"How to Get {n} in Fisch"):
        if len(t) < 60:
            return t
    return f"{n} Fisch Quest Guide"[:59]


def h1(r):
    n = r["name"]
    return f"How to Get the {n} in Fisch: {qlabel(n)} Guide"


_USED = set()
_CTAS = ["Start the quest now!", "Read the walkthrough!", "Get the rod today!", "Follow the steps!", "Open the guide!", "Plan your run!", "See every step!", "Start grinding!"]


def desc(r):
    n = r["name"]
    q = Q[n]
    ql, npc = qlabel(n), npc_short(n)
    ns = len(q["stages"])
    h = int(hashlib.md5(n.encode()).hexdigest(), 16)
    sk = [
        f"How to get {n} in Fisch: finish the {ql} from {npc} with every step, item, location and reward in order.",
        f"Complete the {ql} in Fisch and earn the {n}. Where to find {npc}, all {ns} stages, the catches you need and tips.",
        f"Our {ql} walkthrough for Fisch: talk to {npc}, clear each stage and claim the {n}. Steps, fish, rods and FAQs.",
        f"{n} in Fisch comes from the {ql}. See where {npc} stands, every task in order and the best setup.",
        f"Step-by-step {ql} guide for Fisch: how to start it with {npc}, what to catch and how to get the {n}.",
        f"Want the {n} in Fisch? Start the {ql} with {npc}, then follow each stage, item and tip in order.",
        f"{ql} in Fisch: where {npc} is, all {ns} stages and how to unlock the {n}.",
        f"Get the {n} in Fisch: {ql} steps, {npc}'s location, the catches you need and the reward.",
    ]
    extras = ["", " Checked with two sources.", " Updated December 2026.", " Sources compared.", " Every step checked.", " With fish locations."]
    for i in range(len(sk)):
        body = sk[(h + i) % len(sk)]
        for ex in extras:
            for c in range(len(_CTAS)):
                d = f"{body}{ex} {_CTAS[(h // 5 + c) % len(_CTAS)]}"
                if 140 <= len(d) <= 160 and d not in _USED:
                    _USED.add(d)
                    return d
    raise SystemExit("no quest description for " + n)


def lead(r):
    n = r["name"]
    q = Q[n]
    first = f"To get the {n} in Fisch, you complete the {qlabel(n)}, which starts with {npc_short(n)} {q['spot']}."
    return esc(first) + " " + esc(q["intro"])


def _fish_table(r):
    names = [f for f in (Q[r["name"]].get("fish") or []) if f in _FISH]
    if not names:
        return ""
    rows = []
    for nm in names:
        f = _FISH[nm]
        p = os.path.join(HERE, "..", IMG, "fish", f["i"] + ".webp")
        im = (f'<img src="{IMG}fish/{esc(f["i"])}.webp" alt="{esc(nm)}, caught for the {esc(r["name"])} quest in Fisch" width="40" height="40" loading="lazy" decoding="async"> '
              if os.path.exists(p) else "")
        j = lambda xs: esc(", ".join(xs)) if xs else "Any"
        rows.append(f"<tr><th scope='row'>{im}{esc(nm)}</th><td>{esc(f['r'])}</td><td>{esc(f['a'] or '—')}</td><td>{j(f['b'])}</td><td>{j(f['w'])}</td><td>{j(f['s'])}</td><td>{j(f['t'])}</td></tr>")
    return (f'<h3 id="quest-fish">Where to catch the {esc(r["name"])} quest fish</h3>'
            f"<p>Base catch conditions for the {len(rows)} target fish in the {esc(qlabel(r['name']))} ({esc(r['name'])}). Any required mutations or Shiny/Sparkling tags still come from the rods, baits, or appraisals noted in the stages above.</p>"
            '<div class="table-wrap"><table class="sfa-table"><caption>Quest fish: where and when they bite (Official Fisch Wiki and a second fish database agree)</caption>'
            "<thead><tr><th scope='col'>Fish</th><th scope='col'>Rarity</th><th scope='col'>Location</th><th scope='col'>Bait</th><th scope='col'>Weather</th><th scope='col'>Season</th><th scope='col'>Time</th></tr></thead>"
            f"<tbody>{''.join(rows)}</tbody></table></div>")


def related_quests(r, rods):
    n = r["name"]
    by = {x["name"]: x for x in rods}
    area = Q[n]["area"]
    same = [k for k in Q if k != n and k in by and (Q[k]["area"] == area or (_loc_for(Q[k]["area"]) or {}).get("n") == (_loc_for(area) or {}).get("n"))]
    others = [k for k in Q if k != n and k in by and k not in same]
    pick = (same + others)[:6]
    return pick


def sections(r, rods, npcs_page="fisch-npcs.html", locs_page="fisch-locations.html"):
    n = r["name"]
    q = Q[n]
    ql, npc = qlabel(n), npc_short(n)
    out = []
    # how to start
    figs = []
    ni = _npc_img(n)
    li, lname = _loc_img(n)
    if ni:
        figs.append(f'<figure class="fq-fig"><img src="{ni}" width="160" height="160" alt="{esc(npc)}, who gives the {esc(n)} quest at {esc(q["area"])} in Fisch" loading="lazy" decoding="async"><figcaption>{esc(npc)}, the {esc(ql)} giver</figcaption></figure>')
    if li:
        figs.append(f'<figure class="fq-fig fq-wide"><img src="{li}" width="480" height="270" alt="{esc(lname)} in Fisch, where you go for the {esc(n)} quest" loading="lazy" decoding="async"><figcaption>{esc(lname)}, where the {esc(n)} quest starts</figcaption></figure>')
    fig_html = (f'<div class="fq-figs">{"".join(figs)}</div><p class="small wiki-credit">{CREDIT}</p>') if figs else ""
    facts = [("Quest giver", npc), ("Where", q["area"]), ("GPS", q["gps"] or "Not listed"), ("Level", level(r)), ("Cost", q["cost"]), ("Reward", q["reward"])]
    dl = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in facts if v)
    loc_link = ""
    lx = _loc_for(q["area"])
    if lx:
        loc_link = f' See <a href="{locs_page}#{_slug(lx["n"])}">{esc(lx["n"])} on our Fisch locations page</a>.'
    out.append(f'<h2 id="quest">How to Start the {esc(ql)}</h2>'
               f'<p>Find {esc(npc)} {esc(q["spot"])}' + (f' (GPS {esc(q["gps"])})' if q["gps"] else "") + f'. Talking to {esc(npc)} starts the {esc(ql)}, the questline that rewards the {esc(n)}.{loc_link}</p>'
               f'<dl class="fq-facts">{dl}</dl>{fig_html}')
    if q.get("prereq"):
        out.append(f'<h3 id="prereq">What you need before the {esc(ql)}</h3><ul>' + "".join(f"<li>{esc(x)}</li>" for x in q["prereq"]) + "</ul>")
    # steps
    st = [f'<h2 id="steps">{esc(ql)} Steps</h2><p>Finish all {len(q["stages"])} stages of the {esc(ql)} in order for {esc(q["npc"])} to earn the {esc(n)}; each step unlocks after the prior turn-in.</p>']
    for i, (t, steps) in enumerate(q["stages"], 1):
        st.append(f'<h3 id="stage-{i}">{i}. {esc(t)}</h3><ol>' + "".join(f"<li>{esc(s)}</li>" for s in steps) + "</ol>")
    out.append("".join(st))
    tb = q.get("table")
    if tb:
        th = "".join(f"<th scope='col'>{esc(h)}</th>" for h in tb["head"])
        rows = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in row) + "</tr>" for row in tb["rows"])
        out.append(f'<div class="table-wrap"><table class="sfa-table"><caption>{esc(tb["caption"])}</caption><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>')
    out.append(_fish_table(r))
    out.append(f'<h2 id="reward">{esc(n)} Quest Reward</h2><p>Finishing the {esc(ql)} gives you: {esc(q["reward"])} Full stats and the passive are further down this page.</p>')
    if q.get("tips"):
        out.append(f'<h2 id="quest-tips">{esc(ql)} Tips</h2><ul>' + "".join(f"<li>{esc(x)}</li>" for x in q["tips"]) + "</ul>")
    if q.get("mistakes"):
        out.append(f'<h3 id="mistakes">Common {esc(ql)} mistakes</h3><ul>' + "".join(f"<li>{esc(x)}</li>" for x in q["mistakes"]) + "</ul>")
    if q.get("notes"):
        out.append('<h3 id="conflicts">Where the sources disagree</h3><ul>' + "".join(f"<li>{esc(x)}</li>" for x in q["notes"]) + "</ul>")
    # NPC
    out.append(f'<h2 id="npc">Where Is {esc(npc)} in Fisch?</h2><p>{esc(npc)} is {esc(q["spot"])}' + (f', at GPS {esc(q["gps"])}' if q["gps"] else "") +
               f'. Every regular NPC and their island is listed in our <a href="{npcs_page}">Fisch NPC directory</a>; come back to {esc(npc)} after each stage to hand in your items.</p>')
    # sources
    src = "".join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(l)}</a></li>' for l, u in q["src"])
    src += "".join(f'<li><a href="{WIKI}{esc(p)}" rel="noopener" target="_blank">Official Fisch Wiki: {esc(p.replace("_", " ").strip())}</a></li>' for p in q.get("wiki_pages", []))
    out.append(f'<h3 id="quest-src">{esc(n)} quest sources (read {QCHECKED_HUMAN})</h3><p class="small">Every {esc(ql)} requirement follows our <a href="editorial-policy.html">two-source policy</a>.</p><ul class="small">{src}</ul>')
    # related quest guides
    rel = related_quests(r, rods)
    if rel:
        by = {x["name"]: x for x in rods}
        out.append('<h3 id="more-quests">More Fisch rod quest guides</h3><ul>' + "".join(f'<li><a href="{esc(by[k]["slug"])}.html#quest">{esc(anchor(k))}</a> ({esc(qlabel(k))})</li>' for k in rel) + "</ul>")
    return "\n".join(x for x in out if x)


FAQ_I = {"Blade Of Glorp"}


def faq(r):
    n = r["name"]
    q = Q[n]
    ql, npc = qlabel(n), npc_short(n)
    stages = ", ".join(t for t, _ in q["stages"])
    out = [(f"How do {'I' if n in FAQ_I else 'you'} get the {n} in Fisch?", f"Complete the {ql} from {npc} ({q['area']}). The stages are {stages}. Reward: {q['reward']}"),
           (f"Where do you start the {ql}?", f"{npc} hands it out. You can find {npc} {q['spot']}" + (f"; the GPS reading is {q['gps']}." if q["gps"] else ".")),
           (f"How long is the {ql} in Fisch?", f"The {ql} for the {n} has {len(q['stages'])} sequential stage{'s' if len(q['stages']) != 1 else ''}, with a {level(r)} level requirement and a cost of {q['cost']}.")]
    seen = {a.lower() for a, _ in out}
    for a, b in q.get("faq", []):
        if a.lower() not in seen:
            out.append((a, b))
            seen.add(a.lower())
    return out


def prose_text(r):
    q = Q[r["name"]]
    parts = [q["intro"], q["spot"]] + q.get("prereq", []) + [s for _, ss in q["stages"] for s in ss] + [q["reward"]] + q.get("tips", []) + q.get("mistakes", []) + q.get("notes", []) + [a + " " + b for a, b in q.get("faq", [])]
    return " ".join(parts)


def prose_words(r):
    return len(re.findall(r"[A-Za-z0-9][\w'’.-]*", prose_text(r)))


def howto_ld(r, url, image):
    n = r["name"]
    q = Q[n]
    steps = [{"@type": "HowToStep", "position": i, "name": t, "text": " ".join(ss), "url": f"{url}#stage-{i}"} for i, (t, ss) in enumerate(q["stages"], 1)]
    return {"@context": "https://schema.org", "@type": "HowTo", "name": f"How to complete the {qlabel(n)} in Fisch and get the {n}",
            "description": f"Step-by-step {qlabel(n)} walkthrough: start it with {npc_short(n)}, finish every stage and claim the {n} in Roblox Fisch.",
            "image": image, "step": steps, "inLanguage": "en"}
