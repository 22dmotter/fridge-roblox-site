"""Verified ore tables for The Forge guide pages, built from forge_data.json.
That file already applies the two-source rule (conflicts are None and render as a dash, with notes),
so these tables add depth without adding unverified numbers."""
import json, os, re
_D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "forge_data.json"), encoding="utf-8"))
ITEMS = _D["items"]
CHECKED = _D["checked"]
BYNAME = {i["name"]: i for i in ITEMS}
RARITY_ORDER = ["Common","Uncommon","Rare","Epic","Legendary","Mythic","Relic","Divine","Exotic"]

def _v(x): return x if x not in (None, "", "None") else "—"

def at(location): return [i for i in ITEMS if i["location"] == location]
def named(names): return [BYNAME[n] for n in names if n in BYNAME]

def table(items, caption, cols=("rarity","chance","multiplier","price")):
    labels = {"rarity":"Rarity","chance":"Drop chance","multiplier":"Multiplier","price":"Sell price","location":"Area","obtained_from":"Mined from","trait":"Trait"}
    head = '<th scope="col">Ore</th>' + "".join(f'<th scope="col">{labels[c]}</th>' for c in cols)
    rows = []
    for i in items:
        cells = []
        for c in cols:
            v = i.get(c)
            if c == "obtained_from": v = ", ".join(v or []) or None
            cells.append(f"<td>{_v(v)}</td>")
        rows.append(f'<tr><td><a href="{i["slug"]}.html">{i["name"]}</a></td>' + "".join(cells) + "</tr>")
    return (f'<div class="table-wrap"><table><caption>{caption}</caption><thead><tr>{head}</tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>')

def mult(i):
    m = re.match(r"([\d.]+)x", i.get("multiplier") or "")
    return float(m.group(1)) if m else None

def price(i):
    m = re.match(r"\$([\d.,]+)", i.get("price") or "")
    return float(m.group(1).replace(",", "")) if m else None

def note_list(items):
    out = []
    for i in items:
        for u in i.get("unverified") or []:
            out.append(f"<li><strong>{i['name']}:</strong> {u}</li>")
    return f'<ul class="small">{"".join(out)}</ul>' if out else ""

def add_sections(G, sections, sources=()):
    secs = "\n".join(f'<h2 id="{a}">{h}</h2>\n{b}' for a, h, b in sections)
    marker = '<h2 id="more">'
    G["body"] = G["body"].replace(marker, secs + "\n" + marker, 1) if marker in G["body"] else G["body"] + secs
    for s in sources:
        if s not in G["sources"]:
            G["sources"].append(s)
    return G

SRC = [("Roblox Guides: The Forge ores list (two-source stats, checked " + CHECKED + ")", "the-forge-ores.html")]
