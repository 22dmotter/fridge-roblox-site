"""Stop indexable pages from linking to noindex pages (noindex nav/internal link cleanup, December 19, 2026).

Runs once at the end of the build, after the substance gate and the blog pass, so the final robots
state of every page is known. Rules:
  * Only pages that are indexable are edited; noindex pages keep their own links, and no page's
    robots value is changed.
  * Roblox item pages and the no-JS item list pages (roblox-items-page-N.html) stay linked: the Items
    hub, category hubs, item pages and the Giftsplosion guide are built around those cards, so
    removing them would break the Items UX.
  * Sidebar lists ("More Guides") and related-guide cards that point at a noindex page: the entry is removed.
  * Tables, icon tiles and prose: the link is unwrapped so the name/text stays visible as plain text.
  * ItemList JSON-LD on an indexable page drops entries that point at a noindex Forge/Fisch page.
"""
import glob, json, os, re

KEEP_PREFIXES = ("roblox-item",)   # item pages + roblox-items-page-N.html: kept for Items hub UX

A_RE = re.compile(r'<a\b([^>]*?)href="([^"#?]+)((?:[?#][^"]*)?)"([^>]*)>(.*?)</a>', re.S)


def _robots_noindex(path):
    with open(path, encoding="utf-8") as f:
        t = f.read()
    m = re.search(r'<meta[^>]+name="robots"[^>]*content="([^"]*)"', t)
    return "noindex" in (m.group(1) if m else "")


def _target(h):
    if h.startswith("http"):
        if "robloxguides.org/" not in h:
            return None
        h = h.split("robloxguides.org/", 1)[1]
    h = h.lstrip("./")
    return h or "index.html"


def _fix_itemlist(block, drop):
    try:
        data = json.loads(block)
    except ValueError:
        return block, 0
    n = 0

    def walk(o):
        nonlocal n
        if isinstance(o, dict):
            if o.get("@type") == "ItemList" and isinstance(o.get("itemListElement"), list):
                keep = []
                for it in o["itemListElement"]:
                    u = it.get("url") if isinstance(it, dict) else None
                    if isinstance(u, str) and _target(u) in drop:
                        n += 1
                        continue
                    keep.append(it)
                for i, it in enumerate(keep):
                    if isinstance(it, dict) and "position" in it:
                        it["position"] = i + 1
                o["itemListElement"] = keep
                if "numberOfItems" in o:
                    o["numberOfItems"] = len(keep)
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    walk(data)
    if not n:
        return block, 0
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")), n


def apply(out_dir):
    pages = sorted(os.path.basename(p) for p in glob.glob(os.path.join(out_dir, "*.html")))
    noindex = {p for p in pages if _robots_noindex(os.path.join(out_dir, p))}
    drop = {p for p in noindex if not p.startswith(KEEP_PREFIXES)}
    stats = {"pages_changed": 0, "sidebar_removed": 0, "cards_removed": 0, "unwrapped": 0, "jsonld_removed": 0}
    changed = []
    for p in pages:
        if p in noindex:
            continue
        fp = os.path.join(out_dir, p)
        with open(fp, encoding="utf-8") as f:
            s = f.read()
        orig = s

        def is_drop(h):
            t = _target(h)
            return t in drop

        # 1. sidebar list entries
        def li_sub(m):
            if is_drop(m.group(1)):
                stats["sidebar_removed"] += 1
                return ""
            return m.group(0)
        s = re.sub(r'<li><a href="([^"#?]+)">[^<]*</a></li>', li_sub, s)

        # 2. related-guide cards and Events hub cards
        def card_sub(m):
            hrefs = re.findall(r'href="([^"#?]+)"', m.group(0))
            if any(is_drop(h) for h in hrefs):
                stats["cards_removed"] += 1
                return ""
            return m.group(0)
        s = re.sub(r'<article class="card"[^>]*>.*?</article>', card_sub, s, flags=re.S)
        s = re.sub(r'<article class="eh-card[^"]*"[^>]*>.*?</article>', card_sub, s, flags=re.S)

        # 3. remaining anchors: unwrap (icon tiles become <span>, text links become plain text)
        def a_sub(m):
            if not is_drop(m.group(2)):
                return m.group(0)
            stats["unwrapped"] += 1
            attrs = m.group(1) + m.group(4)
            inner = m.group(5)
            if "wiki-icon" in attrs:
                cls = re.search(r'class="([^"]*)"', attrs)
                return f'<span class="{cls.group(1)}">{inner}</span>'
            return inner
        s = A_RE.sub(a_sub, s)

        # 4. ItemList JSON-LD
        def ld_sub(m):
            nb, n = _fix_itemlist(m.group(1), drop)
            stats["jsonld_removed"] += n
            return f'<script type="application/ld+json">{nb}</script>'
        s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld_sub, s, flags=re.S)

        if s != orig:
            with open(fp, "w", encoding="utf-8") as f:
                f.write(s)
            stats["pages_changed"] += 1
            changed.append(p)
    stats["changed_pages"] = changed
    return stats
