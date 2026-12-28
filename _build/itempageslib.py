"""Roblox item pages (roblox-item-<slug>.html) and the item cards they share with the items hub.

Data comes from data/items.json through itemsdata.py; this module only renders. Prices change: each page
shows the date its price was checked (last_verified in the JSON)."""
import html as _h
import re


def esc(s):
    return _h.escape(str(s), quote=True)


def rbx(n):
    return f"{n:,}"


import itemsdata as _D

# All item data lives in data/items.json (see _build/ITEMS.md). itemsdata validates it and maps each entry
# to the field names used below, so adding an item means adding one JSON entry and its thumbnail.
ITEMS, CATEGORIES = _D.load()
LATEST_ISO = max(i["checked_iso"] for i in ITEMS)
LATEST_HUMAN = [i["checked_human"] for i in ITEMS if i["checked_iso"] == LATEST_ISO][0]
LATEST_MOD_TZ = max(i["mod_tz"] for i in ITEMS)
# Order used by the "More Roblox item guides" strip on item pages: free first, then paid, then off-sale
# (stable, so items keep their order in data/items.json inside each group).
_ORDER = {"free": 0, "paid": 1, "limited": 2, "offsale": 2}
ITEMS.sort(key=lambda i: _ORDER[i["kind"]])

BY_KEY = {i["key"]: i for i in ITEMS}
BY_KEY_PATH = {i["slug"]: i for i in ITEMS}

CSS = r"""
/* ===== Roblox item pages + item cards (ip-) ===== */
.ip-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;list-style:none;margin:0;padding:0}
.ip-card{container-type:inline-size;--kc:var(--acc);--kg:rgba(255,176,32,.2);position:relative;display:flex;flex-direction:column;background:rgba(255,255,255,.03);border:1px solid var(--hl2);border-radius:16px;overflow:hidden;box-shadow:var(--sh);transition:border-color .18s,transform .18s,box-shadow .18s}
.ip-k-free{--kc:#4ade80;--kg:rgba(74,222,128,.2)}.ip-k-paid{--kc:#ffc966;--kg:rgba(255,201,102,.2)}.ip-k-limited,.ip-k-offsale{--kc:#c4b5fd;--kg:rgba(167,139,250,.24)}
.ip-card:hover,.ip-card:focus-within{border-color:var(--kc);transform:translateY(-3px);box-shadow:0 14px 30px rgba(0,0,0,.42),0 0 0 1px var(--kc)}
.ip-card:active{transform:translateY(-1px)}
.ip-grid .ip-card{box-shadow:var(--sh),0 0 26px -14px var(--kc)}
.ip-card .ip-img{overflow:hidden}
.ip-card .ip-img:after{content:"";position:absolute;inset:0;background:linear-gradient(115deg,transparent 38%,rgba(255,255,255,.2) 50%,transparent 62%);transform:translateX(-130%);pointer-events:none}
.ip-k-limited .ip-img:before,.ip-k-offsale .ip-img:before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(115deg,rgba(196,181,253,.07) 0 2px,transparent 2px 14px);pointer-events:none}
.ip-ltd{position:relative;overflow:hidden}
.ip-ltd:after{content:"";position:absolute;inset:0;background:linear-gradient(115deg,transparent 35%,rgba(255,255,255,.35) 50%,transparent 65%);transform:translateX(-130%)}
@media(hover:hover) and (pointer:fine){
.ip-grid .ip-card:nth-child(odd):hover{transform:perspective(900px) translateY(-5px) rotateX(2deg) rotateY(-3deg)}
.ip-grid .ip-card:nth-child(even):hover{transform:perspective(900px) translateY(-5px) rotateX(2deg) rotateY(3deg)}
.ip-card:hover .ip-img:after,.ip-card:hover .ip-ltd:after{transform:translateX(130%);transition:transform .75s ease}}
@media(prefers-reduced-motion:reduce){.ip-grid .ip-card:hover{transform:none!important}.ip-card .ip-img:after,.ip-ltd:after{display:none}}
.ip-card .ip-img{position:relative;display:block;aspect-ratio:1;background:rgba(255,255,255,.03)}
.ip-card .ip-img img{display:block;width:100%;height:100%;object-fit:contain;padding:11%;transition:transform .25s ease}
.ip-card:hover .ip-img img{transform:scale(1.07)}
.ip-chip{position:absolute;left:10px;top:10px;padding:3px 9px;border-radius:999px;font-size:.68rem;font-weight:600;letter-spacing:0;background:rgba(10,15,20,.78);border:1px solid var(--kc);color:var(--kc)}
.ip-card .ip-b{display:flex;flex-direction:column;gap:7px;padding:12px 14px 14px;flex:1;border-top:1px solid var(--hl)}
.ip-card .ip-t{margin:0;font-size:.7rem;font-weight:600;letter-spacing:0;color:var(--mut)}
.ip-card h3{margin:0;font-size:1.02rem;line-height:1.25;font-weight:600;letter-spacing:-.005em}
.ip-card h3 a{color:#fff;text-decoration:none}
.ip-card h3 a:after{content:"";position:absolute;inset:0}
.ip-pr{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.ip-dis{display:inline-block;padding:2px 8px;border-radius:999px;font-size:.66rem;font-weight:600;letter-spacing:0;color:#fbbf24;background:rgba(251,191,36,.1);border:1px solid rgba(251,191,36,.5)}
.ip-card .ip-go{margin-top:auto;padding-top:2px;font-size:.84rem;font-weight:600;color:var(--kc)}
.ip-badge{align-self:flex-start;display:inline-block;padding:4px 11px;border-radius:999px;font-size:.92rem;font-weight:600;white-space:nowrap;letter-spacing:-.005em}
.ip-free{background:rgba(74,222,128,.14);color:var(--ok);border:1px solid rgba(74,222,128,.4)}
.ip-paid{background:rgba(255,176,32,.12);color:var(--acc2);border:1px solid rgba(255,176,32,.4)}
.ip-ltd{background:rgba(167,139,250,.14);color:#c4b5fd;border:1px solid rgba(167,139,250,.45)}
.ip-event{background:rgba(125,211,252,.1);color:#7dd3fc;border:1px solid rgba(125,211,252,.55)}
/* Event items (Giftsplosion 2026): set apart from regular Free items (Daniel, December 18, 2026) */
.ip-badge.ip-event{display:inline-block;padding:4px 12px;border-radius:999px;background:rgba(56,189,248,.14);color:#7dd3fc;border:1px solid rgba(125,211,252,.55);font-weight:600;font-size:.92rem;line-height:inherit;letter-spacing:-.005em;white-space:nowrap}
.ip-ev-s{display:none}
@container (max-width:200px){.ip-badge.ip-event .ip-ev-l{display:none}.ip-badge.ip-event .ip-ev-s{display:inline}}
.hh-kicker .ip-badge.ip-event{padding:3px 12px;font-size:.8rem;vertical-align:1px}
.ip-ev-chip{position:absolute;right:10px;top:10px;z-index:1;display:inline-block;padding:3px 10px;border-radius:999px;font-size:.68rem;font-weight:600;letter-spacing:0;line-height:normal;background:rgba(8,38,58,.88);color:#7dd3fc;border:1px solid rgba(125,211,252,.7)}
.ip-card.ip-ev,.ip-grid .ip-card.ip-ev,.ip-sec-free .ip-card.ip-ev{border-color:rgba(125,211,252,.6);background:rgba(125,211,252,.055);box-shadow:var(--sh),inset 0 3px 0 #7dd3fc}
.ip-card.ip-ev:hover,.ip-card.ip-ev:focus-within{border-color:#7dd3fc;box-shadow:0 14px 30px rgba(0,0,0,.42),0 0 0 1px #7dd3fc,inset 0 3px 0 #7dd3fc}
.ip-card.ip-ev .ip-b{border-top-color:rgba(125,211,252,.22)}
.ip-card.ip-ev .ip-go{color:#7dd3fc}
.ip-ev-note{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;margin:0 0 22px;padding:12px 14px;border-radius:12px;border:1px solid rgba(125,211,252,.45);border-left:4px solid #7dd3fc;background:rgba(125,211,252,.07);color:#d7e9f5;font-size:.95rem;line-height:1.55}
.ip-ev-note p{margin:0;flex:1 1 320px}
.ip-ev-note b{color:#e6f6ff}
.ip-ev-note a{color:#7dd3fc;font-weight:600}
.ip-box.ip-box-ev{border-color:rgba(125,211,252,.5);box-shadow:var(--sh),inset 0 3px 0 #7dd3fc}
.ip-groups{display:grid;gap:22px}
.ip-groups h3.ip-gh{margin:0 0 10px;font-size:.82rem;font-weight:600;letter-spacing:0;color:var(--mut)}
.ip-checked{margin:12px 0 0;font-size:.85rem;color:var(--mut)}
/* item page */
.ip-wrap{display:grid;grid-template-columns:minmax(0,1fr);gap:22px;margin-top:28px}
.ip-box{background:var(--card);border:1px solid var(--hl);border-radius:14px;box-shadow:var(--sh);overflow:hidden;align-self:start}
.ip-box figure{margin:0;background:radial-gradient(circle at 50% 40%,#1c2a38 0%,#101821 75%);border-bottom:1px solid var(--hl);position:relative}
.ip-box figure img{display:block;width:100%;max-width:300px;height:auto;margin:0 auto;padding:16px}
.ip-box figcaption{position:absolute;right:10px;bottom:8px;font-size:.7rem;color:var(--mut)}
.ip-box dl{margin:0;padding:6px 16px 4px}
.ip-box dl div{display:flex;justify-content:space-between;gap:12px;padding:9px 0;border-top:1px solid var(--hl);font-size:.92rem}
.ip-box dl div:first-child{border-top:0}
.ip-box dt{color:var(--mut);flex:0 0 auto;max-width:45%}
.ip-box dd{margin:0;flex:1 1 auto;text-align:right;font-weight:600;color:#fff;min-width:0;overflow-wrap:anywhere}
.ip-box .ip-buy{display:block;margin:6px 16px 16px;text-align:center}
.ip-box .ip-chk{margin:0;padding:0 16px 14px;font-size:.8rem;color:var(--mut);text-align:center}
.ip-main .sx:first-child{margin-top:0}
.ip-note{background:rgba(167,139,250,.08);border:1px solid rgba(167,139,250,.35);border-radius:14px;padding:14px 16px;color:#cbd8e3;line-height:1.6;font-size:.93rem;margin:12px 0 0;max-width:70ch}
.ip-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px;margin:0 0 4px;max-width:760px}
.ip-stats div{background:var(--card);border:1px solid var(--hl);border-radius:12px;padding:12px 14px}
.ip-stats span{display:block;font-size:.72rem;font-weight:600;letter-spacing:0;color:var(--mut)}
.ip-stats b{display:block;font-size:1.15rem;color:#fff;margin-top:2px}
.ip-stats .ip-dis{border-color:rgba(251,191,36,.45)}.ip-stats .ip-dis b{color:#fbbf24}.ip-stats .ip-dis em{display:block;font-style:normal;font-size:.72rem;font-weight:600;letter-spacing:0;color:#fbbf24;margin-top:2px}
.ip-tips{margin:0;padding-left:20px;color:#cbd8e3;line-height:1.7;max-width:70ch}
.ip-tips li{margin:0 0 8px}
.ip-free{border-color:#4ade80;color:#4ade80;background:rgba(74,222,128,.14)}
.ip-pills{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 4px;padding:0;list-style:none}
.ip-pills a{display:inline-flex;align-items:center;gap:6px;padding:8px 14px;border-radius:999px;border:1px solid var(--hl2);background:var(--card);color:#e6eef5;font-weight:600;font-size:.88rem;text-decoration:none}
.ip-pills a:hover{border-color:var(--acc);color:#fff}
.ip-pills a span{font-size:.75rem;color:var(--mut);font-weight:600}
.ip-pills a.p-free{border-color:rgba(74,222,128,.55)}.ip-pills a.p-paid{border-color:rgba(255,176,32,.55)}.ip-pills a.p-ltd{border-color:rgba(167,139,250,.6)}
.ip-sec{scroll-margin-top:84px}
.ip-sec-intro{max-width:70ch;color:#cbd8e3;line-height:1.65;margin:0 0 14px}
.ip-sec-free .sx-h h2{color:#4ade80}.ip-sec-paid .sx-h h2{color:var(--acc2)}.ip-sec-ltd .sx-h h2{color:#c4b5fd}
.ip-sec-free .ip-card{border-color:rgba(74,222,128,.28)}.ip-sec-ltd .ip-card{border-color:rgba(167,139,250,.3)}
.ip-explain{background:rgba(167,139,250,.08);border:1px solid rgba(167,139,250,.35);border-radius:12px;padding:12px 14px;color:#cbd8e3;font-size:.92rem;line-height:1.55;margin:0 0 14px;max-width:70ch}
.ip-explain b{color:#e1d9ff}
@media(min-width:640px){.ip-grid{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(min-width:960px){.ip-grid{grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}.ip-wrap{grid-template-columns:minmax(0,1fr) 320px}.ip-box{position:sticky;top:84px;order:2}.ip-main{order:1}}
"""


def badge_html(it):
    cls = {"free": "ip-free", "paid": "ip-paid", "limited": "ip-ltd", "offsale": "ip-ltd"}[it["kind"]]
    return f'<span class="ip-badge {cls}">{esc(it["badge"])}</span>'


def event_badge(it, label=None):
    """Visible Event marker for items earned in a Roblox event (Daniel, December 18, 2026)."""
    if not it.get("event"):
        return ""
    if label:
        return f'<span class="ip-badge ip-event" title="{esc(it["event"])} event item">{label}</span>'
    # Cards: "Giftsplosion"; very narrow cards (phones) show "Event" via a container query.
    short = esc(it["event"]).replace(" 2026", "")
    return (f'<span class="ip-badge ip-event" title="{esc(it["event"])} event item">'
            f'<span class="ip-ev-l">{short}</span><span class="ip-ev-s">Event</span></span>')


def event_chip(it):
    """Solid Event tag on the card thumbnail, opposite the green Free chip."""
    if not it.get("event"):
        return ""
    return f'<span class="ip-ev-chip" title="{esc(it["event"])} event item">Event</span>'


def event_note(it):
    """Callout at the top of an Event item's page, linking to the event guide."""
    if not it.get("event"):
        return ""
    ev = esc(it["event"])
    return (f'<aside class="ip-ev-note" aria-label="{ev} event item">{event_badge(it)}'
            f'<p><b>Limited-time event reward.</b> You can only earn this item during the Roblox {ev} holiday event, which runs December 17 to 31, 2026.</p>'
            f'<a href="roblox-giftsplosion-2026.html">See every {ev} item and how to get it <span aria-hidden="true">\u2192</span></a></aside>')


_KIND_LABEL = {"free": "Free", "paid": "On sale", "limited": "Limited", "offsale": "Off sale"}


def card(it, prefix=""):
    dis = '<span class="ip-dis">Value disputed</span>' if it.get("value_disputed") else ""
    ev = " ip-ev" if it.get("event") else ""
    return (f'<li class="ip-card ip-k-{it["kind"]}{ev}"><span class="ip-img"><img src="{prefix}{it["img"]}" width="420" height="420" alt="{esc(it["img_alt"])}" loading="lazy" decoding="async">'
            f'<span class="ip-chip">{_KIND_LABEL[it["kind"]]}</span>{event_chip(it)}</span>'
            f'<div class="ip-b"><p class="ip-t">{esc(it["type_label"])}</p><h3><a href="{prefix}{it["slug"]}">{esc(it["name"])}</a></h3>'
            f'<div class="ip-pr">{badge_html(it)}{event_badge(it)}{dis}</div><span class="ip-go">How to get it \u2192</span></div></li>')


SECTIONS = [
    ("free", "free-items", "Free items", "ip-sec-free", "ip-free",
     "Roblox-made items that cost 0 Robux and are on sale right now. Press Get on the item page and they are yours to keep. Nothing here has a copy limit."),
    ("paid", "paid-items", "Paid items", "ip-sec-paid", "ip-paid",
     "Popular items you buy with Robux while Roblox still sells them. The price on each card is what Roblox charged when we checked."),
    ("limited", "offsale-items", "Off-sale and resale-only items", "ip-sec-ltd", "ip-ltd",
     "Items Roblox is not selling right now. Limiteds are resold between players and show RAP, the recent average price: the average Robux paid in recent sales, which is a guide and not a fixed price. Seasonal items such as Headless Horseman show Off sale until Roblox brings them back."),
]


def grid_section(sec):
    """Item guides for roblox-items.html: a pill row, then one section per kind. sec(id, heading, inner) is the landing page's helper."""
    _grp = {"free": ("free",), "paid": ("paid",), "limited": ("limited", "offsale")}
    counts = {k: sum(1 for i in ITEMS if i["kind"] in _grp[k]) for k in _grp}
    pcls = {"free": "p-free", "paid": "p-paid", "limited": "p-ltd"}
    pills = ('<ul class="ip-pills" aria-label="Jump to a section"><li><a href="#items">All <span>%d</span></a></li>' % len(ITEMS)
             + "".join(f'<li><a class="{pcls[k]}" href="#{sid}">{lbl.split(" and ")[0] if k=="limited" else lbl.replace(" items","")} <span>{counts[k]}</span></a></li>' for k, sid, lbl, *_ in SECTIONS).replace(">Off-sale <", ">Off sale <")
             + '</ul>')
    first = (f'<p class="sx-intro">Every item below has its own page with the item ID, the price, and steps to get it. '
             f'Each page shows the date its price was checked, most recently {LATEST_HUMAN}. Free and paid prices are Roblox\'s own, and Limited items show RAP. Item images: Roblox.</p>{pills}')
    out = sec("items", "Item guides", first)
    for k, sid, h, scls, bcls, intro in SECTIONS:
        its = [i for i in ITEMS if i["kind"] in _grp[k]]
        cards = "".join(card(i) for i in its)
        out += (f'<section class="sx ip-sec {scls}" id="{sid}" aria-labelledby="{sid}-h"><div class="sx-h"><h2 id="{sid}-h">{h}</h2>'
                f'<a class="sx-top" href="#items">Back to items <span aria-hidden="true">\u2191</span></a></div>'
                f'<p class="ip-sec-intro">{esc(intro)}</p><ul class="ip-grid">{cards}</ul></section>')
    return out


def _sec(i, h, inner):
    return (f'<section class="sx" id="{i}" aria-labelledby="{i}-h"><div class="sx-h"><h2 id="{i}-h">{h}</h2>'
            f'<a class="sx-top" href="#top">Back to top <span aria-hidden="true">\u2191</span></a></div>{inner}</section>')


def limited_explain(it):
    nm = it["name"]
    rap_s = rbx(it["rap"])
    val_s = it.get("value_text") or rbx(it["value"])
    return [
        f"Roblox no longer sells {nm} directly in the catalog, so every copy is player-owned and changes hands only through Limited resales or trades.",
        f"For {nm}, the {rap_s} Robux RAP (Recent Average Price) reflects what buyers actually paid in recent Roblox sales rather than a fixed sticker price, so active listings can sit above or below that average.",
        f"Community value estimates for {nm} (around {val_s} on trackers like Rolimons) are derived from trader demand and offers rather than direct checkout prices, so different trackers can disagree.",
    ]


def prose_parts(it):
    """Original text only (no infobox, no sources), used for the word count."""
    parts = [it["lede"]] + it["about"] + (limited_explain(it) if it["kind"] == "limited" else it.get("explain", [])) + [f"{a} {b}" for a, b in it["steps"]] + it["tips"] + [f"{q} {a}" for q, a in it["faq"]]
    if it.get("value_note"):
        parts.append(it["value_note"])
    return parts


def word_count(it):
    t = " ".join(prose_parts(it))
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\u2019\-,.]*", t))


def body(it, byline_html):
    rows = [("Type", it["type_label"]), ("Creator", it["creator"])]
    if it["kind"] == "limited":
        rows.append(("RAP", f"{rbx(it['rap'])} Robux"))
    else:
        rows.append(("Price" if it["kind"] != "offsale" else "Price", it["price_label"]))
    rows.append(("Status", it["status"]))
    rows += it["extra_rows"]
    dl = "".join(f"<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>" for a, b in rows)
    box = (f'<aside class="ip-box{" ip-box-ev" if it.get("event") else ""}" aria-label="{esc(it["name"])} details"><figure>{event_chip(it)}<img src="{it["img"]}" width="420" height="420" alt="{esc(it["img_alt"])}" fetchpriority="high" decoding="async">'
           f'<figcaption>Image: Roblox</figcaption></figure><dl>{dl}</dl>'
           f'<a class="btn ip-buy" href="{esc(it["roblox_url"])}" target="_blank" rel="noopener">View on the Roblox Marketplace</a>'
           f'<p class="ip-chk">Price checked {it["checked_human"]}</p></aside>')
    about = _sec("about", f"What is {esc(it['name'])}?", "".join(f'<p class="it-p">{esc(p)}</p>' for p in it["about"]))
    price_inner = ""
    CH = it["checked_human"]
    if it["kind"] == "limited":
        vlabel = it.get("value_label", "Value (Rolimons)")
        vtext = it.get("value_text") or rbx(it["value"])
        stats = [("RAP", f"{rbx(it['rap'])}", False), (vlabel, vtext, bool(it.get("value_disputed")))]
        if it.get("best"):
            stats.append(("Cheapest resale", rbx(it["best"]), False))
        price_inner = ('<div class="ip-stats">' + "".join(f'<div{" class=\"ip-dis\"" if d else ""}><span>{esc(a)}</span><b>{esc(b)}</b>{"<em>Disputed</em>" if d else ""}</div>' for a, b, d in stats) + '</div>'
                       f'<p class="ip-note"><b>Price checked {CH}.</b> {esc(it["value_note"])}</p>')
        price = _sec("price", f"{esc(it['name'])} RAP and value", price_inner)
    elif it["kind"] == "offsale":
        price = _sec("price", f"{esc(it['name'])} price",
                     f'<p class="it-p"><b>Price checked {CH}:</b> off sale. Roblox\'s last listed price was {esc(it["last_price"])} and the Buy button was gone, so there is no price to pay right now. Check the official item page for the current status before you plan around it.</p>')
    else:
        what = "free (0 Robux)" if it["kind"] == "free" else it["price_label"]
        price = _sec("price", f"{esc(it['name'])} price",
                     f'<p class="it-p"><b>{esc(it["name"])} price checked {CH}:</b> {esc(what)}, listed on sale by {esc(it["creator"])}. Verify the live price on the official Roblox item page before claiming or buying.</p>')
    explain = (_sec("rap", "Resale and RAP in plain words", "".join(f'<p class="it-p">{esc(p)}</p>' for p in limited_explain(it))) if it["kind"] == "limited" else "")
    if it["kind"] == "offsale":
        explain = _sec("offsale", "Off sale in plain words", "".join(f'<p class="it-p">{esc(p)}</p>' for p in it["explain"]))
    steps = _sec("get", f"How to get {esc(it['name'])}",
                 '<ol class="it-steps">' + "".join(f"<li><b>{esc(a)}</b> {esc(b)}</li>" for a, b in it["steps"]) + "</ol>")
    tips = _sec("tips", "Tips and who it suits", '<ul class="ip-tips">' + "".join(f"<li>{esc(t)}</li>" for t in it["tips"]) + "</ul>")
    faq = (f'<section class="sx faq" id="faq" aria-labelledby="faq-h"><div class="sx-h"><h2 id="faq-h">{esc(it["name"])} FAQ</h2>'
           f'<a class="sx-top" href="#top">Back to top <span aria-hidden="true">\u2191</span></a></div>'
           + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in it["faq"]) + "</section>")
    src = "".join(f'<li><a href="{esc(u)}" rel="nofollow noopener" target="_blank">{esc(t)}</a><span>Used for: {esc(w)}</span></li>' for t, u, w in it["sources"])
    srcs = _sec("sources", "Sources", f'<p class="sx-intro">Sources for {esc(it["name"])}, checked on {CH} under our <a href="editorial-policy.html">editorial policy</a>.</p><ul class="it-src">{src}</ul>')
    _g = ("limited", "offsale") if it["kind"] in ("limited", "offsale") else (it["kind"],)
    same = [i for i in ITEMS if i["kind"] in _g]
    _k = same.index(it)
    others = [same[(_k + n) % len(same)] for n in range(1, min(len(same), 6))]
    others = others[:5] if len(same) > 5 else others
    if len(others) < 4:
        others += [i for i in ITEMS if i["kind"] not in _g][: 4 - len(others)]
    more = _sec("more", "More Roblox item guides", f'<ul class="ip-grid">{"".join(card(i) for i in others)}</ul>'
                '<p class="sx-also" style="margin-top:18px">Back to <a href="roblox-items.html">all Roblox items</a> · <a href="how-to-get-free-items-roblox.html">how to get free items on Roblox</a> · <a href="roblox-promo-codes.html">Roblox promo codes</a></p>')
    kicker = {"free": "Free Roblox item", "paid": "Roblox Marketplace item", "limited": "Roblox Limited", "offsale": "Off-sale Roblox item"}[it["kind"]]
    hero = (f'<section class="hh" id="top"><div class="wrap">{{CRUMBS}}<div class="hh-in" style="max-width:760px">'
            f'<p class="hh-kicker">{event_badge(it, esc(it["event"]) + " Event") + " " if it.get("event") else ""}{esc(kicker)} · {esc("RAP " + rbx(it["rap"]) if it["kind"] == "limited" else ("Last price " + it["last_price"] if it["kind"] == "offsale" else it["price_label"]))}</p><h1>{esc(it["h1"])}</h1>'
            f'<p class="hh-lede">{esc(it["lede"])}</p><p class="hh-meta">{byline_html}</p></div></div></section>')
    main = f'<div class="wrap it"><div class="ip-wrap">{box}<div class="ip-main">{event_note(it)}{about}{price}{explain}{steps}{tips}{faq}{srcs}</div></div>{more}</div>'
    return hero + main


def ld(it, base, person, org):
    url = base + it["slug"]
    return [
        {"@context": "https://schema.org", "@type": "WebPage", "@id": url + "#webpage", "name": it["h1"], "headline": it["title"],
         "description": it["desc"], "url": url, "datePublished": it["pub"], "dateModified": it["mod_tz"], "inLanguage": "en",
         "author": person, "publisher": org, "isPartOf": {"@type": "WebSite", "name": "Roblox Guides", "url": base},
         "primaryImageOfPage": {"@type": "ImageObject", "url": base + it["img"], "width": 420, "height": 420, "creditText": "Roblox"},
         "about": {"@type": "Thing", "name": it["name"], "url": it["roblox_url"]}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in it["faq"]]},
    ]
