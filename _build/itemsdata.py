"""Roblox items data layer: loads data/items.json (the single source of truth for every item page,
the items hub and the category pages), validates it, and turns each entry into the dict the renderers use.

Adding an item = adding one entry to data/items.json plus its 420x420 thumbnail at
assets/items/roblox-item-<slug>.webp. See _build/ITEMS.md for the schema and the checklist."""
import datetime as _dt
import json as _json
import os as _os
import re as _re

ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), ".."))
DATA_PATH = _os.path.join(ROOT, "data", "items.json")
CATS_PATH = _os.path.join(ROOT, "data", "item_categories.json")

STATUSES = ("free", "paid", "off-sale", "limited")
# Hub filter groups. "Off sale" covers both plain off-sale items and resale-only Limiteds.
STATUS_GROUPS = [("free", "Free", ("free",)), ("paid", "Paid", ("paid",)), ("offsale", "Off sale", ("off-sale", "limited"))]
# Old renderer "kind" names, kept so the item page HTML is unchanged.
_KIND = {"free": "free", "paid": "paid", "limited": "limited", "off-sale": "offsale"}
_TZ = _re.compile(r"^\d{4}-\d\d-\d\dT\d\d:\d\d(:\d\d)?[+-]\d\d:\d\d$")
_PARTIAL = _re.compile(r"^\d{4}(-\d\d(-\d\d)?)?$")
_SLUG = _re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def human(iso):
    d = _dt.date.fromisoformat(iso)
    return d.strftime("%B ") + str(d.day) + d.strftime(", %Y")


def load_categories(path=CATS_PATH):
    with open(path, encoding="utf-8") as f:
        data = _json.load(f)
    cats = data["categories"]
    seen = set()
    for c in cats:
        for k in ("id", "slug", "label", "singular", "title", "description", "h1", "kicker", "intro", "sources", "published"):
            assert k in c, f"item_categories.json: {c.get('id')} is missing {k}"
        assert c["id"] not in seen, f"duplicate category {c['id']}"
        seen.add(c["id"])
        assert len(c["title"]) < 60, f"category {c['id']} title is {len(c['title'])} chars"
        assert 140 <= len(c["description"]) <= 160, f"category {c['id']} description is {len(c['description'])} chars"
        assert _TZ.match(c["published"]), f"category {c['id']} published needs a timezone offset"
        assert _re.fullmatch(r"roblox-items-[a-z0-9-]+\.html", c["slug"]), f"category {c['id']} slug must be roblox-items-<name>.html"
        assert len(c["sources"]) >= 2, f"category {c['id']} needs at least 2 sources"
    return cats


def validate(raw, categories, root=ROOT):
    """Fail the build on bad data instead of publishing it."""
    errs = []
    cat_ids = {c["id"] for c in categories}
    slugs, descs, titles = set(), {}, {}
    for n, x in enumerate(raw):
        s = x.get("slug", f"#{n}")
        def need(cond, msg):
            if not cond:
                errs.append(f"{s}: {msg}")
        for k in ("slug", "name", "category", "status", "type_label", "creator", "price_label", "badge", "status_label",
                  "catalog", "image", "seo", "infobox_rows", "about", "steps", "tips", "faq", "sources", "added", "last_verified", "modified"):
            need(x.get(k) not in (None, "", []), f"missing {k}")
        if errs and errs[-1].startswith(f"{s}: missing"):
            continue
        need(bool(_SLUG.match(s)), "slug must be lowercase words joined by hyphens")
        need(s not in slugs, "duplicate slug"); slugs.add(s)
        need(x["category"] in cat_ids, f"unknown category {x['category']!r} (add it to data/item_categories.json)")
        need(x["status"] in STATUSES, f"status must be one of {STATUSES}")
        st = x["status"]
        if st == "free":
            need(x.get("price_robux") == 0, "free items need price_robux 0")
        elif st == "paid":
            need(isinstance(x.get("price_robux"), int) and x["price_robux"] > 0, "paid items need a price_robux above 0")
        else:
            need(x.get("price_robux") is None, "off-sale and limited items are not sold by Roblox, so price_robux must be null")
        if st == "limited":
            need(isinstance(x.get("rap"), int), "limited items need rap")
            need(isinstance(x.get("value"), int) or x.get("value_text"), "limited items need value or value_text")
            need(bool(x.get("value_note")), "limited items need value_note (where the RAP/value came from and on which date)")
        if st == "off-sale":
            need(bool(x.get("last_price_label")), "off-sale items need last_price_label")
        cat = x["catalog"]
        need(isinstance(cat.get("id"), int) and cat.get("type") in ("Asset", "Bundle") and str(cat.get("url", "")).startswith("https://www.roblox.com/"),
             "catalog needs an int id, type Asset or Bundle and a roblox.com url")
        need(x["image"] == f"assets/items/roblox-item-{s}.webp", "image must be assets/items/roblox-item-<slug>.webp")
        need(_os.path.exists(_os.path.join(root, x["image"])), f"image file {x['image']} not found")
        seo = x["seo"]
        for k in ("title", "description", "h1", "lede"):
            need(bool(seo.get(k)), f"seo.{k} missing")
        t, d = seo.get("title", ""), seo.get("description", "")
        need(len(t) < 60, f"seo.title is {len(t)} chars (must be under 60)")
        need(140 <= len(d) <= 160, f"seo.description is {len(d)} chars (must be 140-160)")
        need(d.rstrip().endswith(("!", ".")), "seo.description should end with a call to action")
        need(d not in descs, f"seo.description duplicates {descs.get(d)}"); descs[d] = s
        need(t not in titles, f"seo.title duplicates {titles.get(t)}"); titles[t] = s
        need(len(x["sources"]) >= 2, "every item needs at least 2 sources")
        for src in x["sources"]:
            need(src.get("title") and str(src.get("url", "")).startswith("http") and src.get("used_for"), "each source needs title, url and used_for")
        for k in ("added", "modified"):
            need(bool(_TZ.match(x[k])), f"{k} must be an ISO datetime with a timezone offset, e.g. 2026-12-12T09:20:00-05:00")
        try:
            _dt.date.fromisoformat(x["last_verified"])
        except ValueError:
            errs.append(f"{s}: last_verified must be YYYY-MM-DD")
        for k in ("released", "offsale_date"):
            if x.get(k) is not None:
                need(bool(_PARTIAL.match(x[k])), f"{k} must be YYYY, YYYY-MM or YYYY-MM-DD")
        need(all(len(r) == 2 for r in x["infobox_rows"]), "infobox_rows are [label, value] pairs")
        need(all(len(r) == 2 for r in x["steps"]), "steps are [bold lead, text] pairs")
        need(all(len(r) == 2 for r in x["faq"]), "faq entries are [question, answer] pairs")
    if errs:
        raise SystemExit("data/items.json has problems:\n  " + "\n  ".join(errs))


def to_render(x):
    """Map a JSON entry to the field names the page templates use."""
    it = {
        "key": x["slug"], "name": x["name"], "kind": _KIND[x["status"]], "status_id": x["status"], "category": x["category"],
        "rid": x["catalog"]["id"], "itype": x["catalog"]["type"], "type_label": x["type_label"],
        "roblox_url": x["catalog"]["url"], "creator": x["creator"], "price_label": x["price_label"],
        "badge": x["badge"], "status": x["status_label"],
        "title": x["seo"]["title"], "desc": x["seo"]["description"], "h1": x["seo"]["h1"], "lede": x["seo"]["lede"],
        "extra_rows": [tuple(r) for r in x["infobox_rows"]], "about": list(x["about"]),
        "steps": [tuple(r) for r in x["steps"]], "tips": list(x["tips"]), "faq": [tuple(r) for r in x["faq"]],
        "sources": [(s["title"], s["url"], s["used_for"]) for s in x["sources"]],
        "pub": x["added"], "checked_iso": x["last_verified"], "checked_human": human(x["last_verified"]), "mod_tz": x["modified"],
        "price_robux": x.get("price_robux"), "last_price_robux": x.get("last_price_robux"),
        "released": x.get("released"), "offsale_date": x.get("offsale_date"),
        "event": x.get("event"),
        "slug": f"roblox-item-{x['slug']}.html", "img": x["image"], "img_alt": f"{x['name']} Roblox item thumbnail",
    }
    for k in ("rap", "value", "value_label", "value_text", "value_note", "explain"):
        if x.get(k) is not None:
            it[k] = x[k]
    if x.get("value_disputed"):
        it["value_disputed"] = True
    if x.get("last_price_label"):
        it["last_price"] = x["last_price_label"]
    return it


def sort_value(it):
    """One number for the hub's price sort: Roblox price, else RAP for Limiteds, else the last Roblox price."""
    for k in ("price_robux", "rap", "last_price_robux"):
        if it.get(k) is not None:
            return it[k]
    return None


def load(path=DATA_PATH):
    with open(path, encoding="utf-8") as f:
        data = _json.load(f)
    assert data.get("schema_version") == 1, "data/items.json schema_version must be 1"
    cats = load_categories()
    validate(data["items"], cats)
    return [to_render(x) for x in data["items"]], cats
