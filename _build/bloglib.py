"""Guides -> Blog pass (Daniel, December 17, 2026: "make the guides marked as blogs", "lets also change guides to blogs").

Runs once at the end of build.py over every written file. It changes only markup labels and JSON-LD:
  * schema.org Article / NewsArticle (and ["Article","BlogPosting"]) become BlogPosting, and every BlogPosting
    gets isPartOf = the Roblox Guides Blog (guides.html);
  * guides.html becomes a schema.org Blog;
  * UI labels that point at guides.html and read "Guides" read "Blog" (nav, breadcrumbs, card tags, footer),
    plus the search labels and the framing of guides.html itself.
URLs never change (guides.html stays guides.html), the brand "Roblox Guides" stays, and no dates are touched.
HTML comments (internal notes) are left alone.

December 27, 2026 follow-up (Daniel: "update the meta data to make everything regarding guides be blogs
And make it a blog schema"):
  * Roblox item article pages (og:type article) used a WebPage node; it becomes BlogPosting, part of the Blog;
  * guides.html (the Blog) lists its ItemList posts as blogPost BlogPosting entries;
  * BlogPosting articleSection "Guides" becomes "Blog";
  * the guides.html breadcrumb JSON-LD said "Guides" while the visible crumb says "Blog";
  * head metadata labels that called the blog a guide collection (guides.html description, og/twitter image alt
    prefixes such as "Fridge guide cover image") now say blog.
Titles, keyword descriptions, game wiki hubs ("game wikis"), URLs, canonicals and dates are not touched."""
import glob, json, os, re

BLOG = {"@type": "Blog", "name": "Roblox Guides Blog", "url": "https://robloxguides.org/guides.html"}
ARTICLE_TYPES = ("Article", "NewsArticle")

def _fix_node(o, stats):
    if isinstance(o, list):
        return [_fix_node(x, stats) for x in o]
    if not isinstance(o, dict):
        return o
    o = {k: _fix_node(v, stats) for k, v in o.items()}
    t = o.get("@type")
    if t in ARTICLE_TYPES or (isinstance(t, list) and any(x in ARTICLE_TYPES for x in t)):
        o["@type"] = "BlogPosting"; stats["schema"] += 1
    if o.get("@type") == "BlogPosting" and "isPartOf" not in o:
        o["isPartOf"] = dict(BLOG)
    return o

_LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(<\/script>)', re.S)

def _item_to_blog(n, stats):
    """Item article pages: the page's WebPage node becomes a BlogPosting that belongs to the Blog."""
    out = {"@context": n.get("@context", "https://schema.org"), "@type": "BlogPosting"}
    for k, v in n.items():
        if k in ("@context", "@type"):
            continue
        out[k] = v
    img = n.get("primaryImageOfPage")
    if "image" not in out and isinstance(img, dict) and img.get("url"):
        out["image"] = [img["url"]]
    out["isPartOf"] = dict(BLOG)
    stats["items"] += 1
    return out

def schema(s, path, stats):
    is_item_article = path.startswith("roblox-item-") and 'property="og:type" content="article"' in s
    listing = []
    def rep(m):
        try:
            d = json.loads(m.group(2))
        except Exception:
            return m.group(0)
        d = _fix_node(d, stats)
        if is_item_article and isinstance(d, dict) and d.get("@type") == "WebPage":
            d = _item_to_blog(d, stats)
        if path == "guides.html":
            nodes = d if isinstance(d, list) else [d]
            for n in nodes:
                if isinstance(n, dict) and n.get("@type") == "CollectionPage" and n.get("url", "").endswith("/guides.html"):
                    n["@type"] = "Blog"; n["name"] = "Roblox Guides Blog"; stats["blog"] += 1
                if isinstance(n, dict) and n.get("@type") == "ItemList":
                    listing.extend(n.get("itemListElement", []))
                if isinstance(n, dict) and n.get("@type") == "BreadcrumbList":
                    for it in n.get("itemListElement", []):
                        if it.get("name") == "Guides" and str(it.get("item", "")).endswith("/guides.html"):
                            it["name"] = "Blog"; stats["crumb"] += 1
        return m.group(1) + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + m.group(3)
    s = _LD.sub(rep, s)
    def sec(m):
        stats["section"] += 1
        return m.group(1) + "Blog" + m.group(2)
    s = _SECTION.sub(sec, s)
    if path == "guides.html" and listing:
        s = _add_blog_posts(s, listing, stats)
    return s

_SECTION = re.compile(r'("@type":"BlogPosting".*?"articleSection":")Guides(")')

def _add_blog_posts(s, listing, stats):
    """Add blogPost entries (the posts in the page's own ItemList) to the guides.html Blog node."""
    posts = [{"@type": "BlogPosting", "headline": it.get("name", ""), "url": it.get("url", "")}
             for it in listing if isinstance(it, dict) and it.get("url")]
    def rep(m):
        try:
            d = json.loads(m.group(2))
        except Exception:
            return m.group(0)
        if isinstance(d, dict) and d.get("@type") == "Blog" and "blogPost" not in d:
            d["blogPost"] = posts
            stats["blogposts"] += len(posts)
            return m.group(1) + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + m.group(3)
        return m.group(0)
    return _LD.sub(rep, s)

# Visible / attribute label swaps. Each is an exact string so nothing else (brand, URLs, prose) is touched.
LABELS = [
    ('href="guides.html">Guides</a>', 'href="guides.html">Blog</a>'),
    ('href="guides.html" aria-current="page">Guides</a>', 'href="guides.html" aria-current="page">Blog</a>'),
    ('<li aria-current="page">Guides</li>', '<li aria-current="page">Blog</li>'),
    ('<span>Guides</span>', '<span>Blog</span>'),
    ('>All guides →<', '>All blog posts →<'),
    ('>All guides<', '>All blog<'),
    ('placeholder="Search guides…"', 'placeholder="Search blog…"'),
    ('>Search guides</label>', '>Search blog</label>'),
    ('>Related Guides<', '>Related Blog Posts<'),
    ('aria-label="Read guide: ', 'aria-label="Read blog post: '),
    ('>Read guide →<', '>Read post →<'),
]
GUIDES_PAGE = [
    ("<title>Roblox Guides, Codes &amp; Walkthroughs (2026) | Fridge</title>", "<title>Roblox Guides Blog: Codes, Walkthroughs &amp; Events | Fridge</title>"),
    ('content="Roblox Guides, Codes &amp; Walkthroughs (2026) | Fridge"', 'content="Roblox Guides Blog: Codes, Walkthroughs &amp; Events | Fridge"'),
    ("<h1>Roblox Guides, Codes and Walkthroughs</h1>", "<h1>Roblox Guides Blog: Codes, Walkthroughs and Events</h1>"),
    (">Guides library · December 2026<", ">Roblox Guides Blog · December 2026<"),
    ("Every written guide behind the Fridge YouTube channel:", "Every blog post and guide behind the Fridge YouTube channel:"),
    ("</b>guides and codes pages</li>", "</b>blog posts and codes pages</li>"),
    ('aria-label="Search and filter guides"', 'aria-label="Search and filter blog posts"'),
    (">Search guides</label>", ">Search blog</label>"),
    ('placeholder="Search guides, e.g. Forge armor or Fisch"', 'placeholder="Search blog, e.g. Forge armor or Fisch"'),
    (">All guides <small>", ">All posts <small>"),
    (">Most popular guides</h2>", ">Most popular blog posts</h2>"),
    ("No guides match that.", "No blog posts match that."),
    (">How to use this library</h2>", ">How to use this blog</h2>"),
]

_COMMENT = re.compile(r'<!--.*?-->', re.S)

def labels(s, path):
    saved = []
    def keep(m):
        saved.append(m.group(0)); return f"\x00C{len(saved)-1}\x00"
    s = _COMMENT.sub(keep, s)
    pairs = LABELS + (GUIDES_PAGE if path == "guides.html" else [])
    for a, b in pairs:
        s = s.replace(a, b)
    if path == "guides.html":
        s = re.sub(r'("(?:name|headline)":\s*")Roblox Guides, Codes and Walkthroughs(")', r'\1Roblox Guides Blog: Codes, Walkthroughs and Events\2', s)
        s = s.replace('"name":"All Fridge Roblox guides"', '"name":"All Roblox Guides Blog posts"')
    return re.sub(r'\x00C(\d+)\x00', lambda m: saved[int(m.group(1))], s)

# Head metadata labels (December 27, 2026). Exact strings / prefixes, so titles and keyword descriptions stay.
HEAD_LABELS = [
    ("Every Fridge Roblox guide in one place:", "Every Fridge Roblox blog post in one place:"),
    ("events and tips. Search or browse a section.", "events and tips. Start browsing now."),
    ('content="Fridge Roblox guides and codes hub"', 'content="Fridge Roblox blog and codes hub"'),
    ('content="Fridge guide cover image: ', 'content="Fridge blog cover image: '),
    (" guide thumbnail", " blog thumbnail"),
    (" guide cover from Roblox Guides", " blog cover from Roblox Guides"),
]

def head_labels(s, path):
    head, sep, rest = s.partition("</head>")
    if not sep:
        return s
    for a, b in HEAD_LABELS:
        if path != "guides.html" and (a.startswith("events and tips.") or a.startswith("Every Fridge")):
            continue
        head = head.replace(a, b)
    return head + sep + rest

def apply(out_dir):
    stats = {"schema": 0, "blog": 0, "files": 0, "items": 0, "section": 0, "crumb": 0, "blogposts": 0}
    for fp in sorted(glob.glob(os.path.join(out_dir, "*.html"))):
        path = os.path.basename(fp)
        with open(fp, encoding="utf-8") as f: s = f.read()
        t = head_labels(labels(schema(s, path, stats), path), path)
        if t != s:
            with open(fp, "w", encoding="utf-8") as f: f.write(t)
            stats["files"] += 1
    return stats
