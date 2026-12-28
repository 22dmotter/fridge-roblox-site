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

December 28, 2026 blog schema enrichment (Daniel: "update the blogs schemea markup a bit"):
  * Every BlogPosting gets wordCount (from rendered <main>), inLanguage "en-US", isAccessibleForFree true,
    url, mainEntityOfPage, articleSection (defaulting to "Blog"), and keywords (when missing);
  * publisher.logo is upgraded from a bare URL string to a Schema.org ImageObject (512x512) on BlogPosting and Blog;
  * guides.html Blog node gets inLanguage "en-US" and isAccessibleForFree true;
  * BreadcrumbList items pointing to guides.html named "Roblox Guides" or "Guides" become "Blog" across all posts.
Titles, keyword descriptions, game wiki hubs ("game wikis"), URLs, canonicals and dates are not touched."""
import glob, html as _html, json, os, re

BLOG = {"@type": "Blog", "name": "Roblox Guides Blog", "url": "https://robloxguides.org/guides.html"}
LOGO_OBJ = {"@type": "ImageObject", "url": "https://robloxguides.org/assets/icon-512.png", "width": 512, "height": 512}
ARTICLE_TYPES = ("Article", "NewsArticle")

_LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(<\/script>)', re.S)
_CANON = re.compile(r'rel="canonical"\s+href="([^"]+)"')
_MAIN = re.compile(r'<main\b[^>]*>(.*?)</main>', re.S)
_STRIP_BLOCKS = re.compile(r'<(script|style|nav)\b[^>]*>.*?</\1>', re.S | re.I)
_TAGS = re.compile(r'<[^>]+>')
_WORDS = re.compile(r'[A-Za-z0-9][A-Za-z0-9\'-]*')
_SECTION = re.compile(r'("@type":"BlogPosting".*?"articleSection":")Guides(")')
_COMMENT = re.compile(r'<!--.*?-->', re.S)


def _count_words(s):
    m = _MAIN.search(s)
    chunk = m.group(1) if m else s
    chunk = _STRIP_BLOCKS.sub(" ", chunk)
    chunk = _TAGS.sub(" ", chunk)
    chunk = _html.unescape(chunk)
    return len(_WORDS.findall(chunk))


def _upgrade_logo(o, stats):
    pub = o.get("publisher")
    if isinstance(pub, dict) and isinstance(pub.get("logo"), str) and pub["logo"].endswith("/icon-512.png"):
        pub["logo"] = dict(LOGO_OBJ)
        stats["logo"] += 1


def _enrich_blog_posting(o, canon, wc, stats):
    if "isPartOf" not in o:
        o["isPartOf"] = dict(BLOG)
    if canon and "url" not in o:
        o["url"] = canon
    if canon and "mainEntityOfPage" not in o:
        o["mainEntityOfPage"] = {"@type": "WebPage", "@id": canon}
        stats["main_entity"] += 1
    if o.get("inLanguage") != "en-US":
        o["inLanguage"] = "en-US"
        stats["lang"] += 1
    if "isAccessibleForFree" not in o:
        o["isAccessibleForFree"] = True
        stats["free"] += 1
    if wc > 0 and "wordCount" not in o:
        o["wordCount"] = wc
        stats["word_count"] += 1
    if not o.get("articleSection"):
        o["articleSection"] = "Blog"
        stats["section_added"] += 1
    elif o.get("articleSection") == "Guides":
        o["articleSection"] = "Blog"
        stats["section"] += 1
    if not o.get("keywords"):
        kws = ["Roblox", "Roblox Blog"]
        about = o.get("about")
        if isinstance(about, dict) and about.get("name"):
            nm = str(about["name"]).strip()
            if nm and nm not in kws:
                kws.insert(0, nm)
        elif isinstance(about, list):
            for ab in about:
                if isinstance(ab, dict) and ab.get("name"):
                    nm = str(ab["name"]).strip()
                    if nm and nm not in kws:
                        kws.append(nm)
        o["keywords"] = ", ".join(kws)
        stats["keywords_added"] += 1
    _upgrade_logo(o, stats)


def _fix_node(o, canon, wc, stats):
    if isinstance(o, list):
        return [_fix_node(x, canon, wc, stats) for x in o]
    if not isinstance(o, dict):
        return o
    o = {k: _fix_node(v, canon, wc, stats) for k, v in o.items()}
    t = o.get("@type")
    if t in ARTICLE_TYPES or (isinstance(t, list) and any(x in ARTICLE_TYPES for x in t)):
        o["@type"] = "BlogPosting"
        stats["schema"] += 1
    if o.get("@type") == "BlogPosting":
        _enrich_blog_posting(o, canon, wc, stats)
    if o.get("@type") == "BreadcrumbList":
        for it in o.get("itemListElement", []):
            if isinstance(it, dict) and str(it.get("item", "")).endswith("/guides.html") and it.get("name") in ("Guides", "Roblox Guides"):
                it["name"] = "Blog"
                stats["crumb"] += 1
    return o


def _item_to_blog(n, canon, wc, stats):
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
    _enrich_blog_posting(out, canon, wc, stats)
    stats["items"] += 1
    return out


def schema(s, path, stats):
    is_item_article = path.startswith("roblox-item-") and 'property="og:type" content="article"' in s
    cm = _CANON.search(s)
    canon = cm.group(1) if cm else f"https://robloxguides.org/{path}"
    wc = _count_words(s)
    listing = []

    def rep(m):
        try:
            d = json.loads(m.group(2))
        except Exception:
            return m.group(0)
        d = _fix_node(d, canon, wc, stats)
        if is_item_article and isinstance(d, dict) and d.get("@type") == "WebPage":
            d = _item_to_blog(d, canon, wc, stats)
        if path == "guides.html":
            nodes = d if isinstance(d, list) else [d]
            for n in nodes:
                if isinstance(n, dict) and n.get("@type") == "CollectionPage" and n.get("url", "").endswith("/guides.html"):
                    n["@type"] = "Blog"
                    n["name"] = "Roblox Guides Blog"
                    n["inLanguage"] = "en-US"
                    n["isAccessibleForFree"] = True
                    _upgrade_logo(n, stats)
                    stats["blog"] += 1
                if isinstance(n, dict) and n.get("@type") == "ItemList":
                    listing.extend(n.get("itemListElement", []))
        return m.group(1) + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + m.group(3)

    s = _LD.sub(rep, s)
    if path == "guides.html" and listing:
        s = _add_blog_posts(s, listing, stats)
    return s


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

_CRUMB_NAV = re.compile(r'(<nav\b[^>]*class="[^"]*crumb[^"]*"[^>]*>)(.*?)(</nav>)', re.S)


def labels(s, path):
    saved = []

    def keep(m):
        saved.append(m.group(0))
        return f"\x00C{len(saved)-1}\x00"

    s = _COMMENT.sub(keep, s)
    pairs = LABELS + (GUIDES_PAGE if path == "guides.html" else [])
    for a, b in pairs:
        s = s.replace(a, b)
    # Standardize visible breadcrumb link text "Roblox Guides" -> "Blog" inside breadcrumb navs only
    s = _CRUMB_NAV.sub(lambda m: m.group(1) + m.group(2).replace('href="guides.html">Roblox Guides</a>', 'href="guides.html">Blog</a>') + m.group(3), s)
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
    stats = {
        "schema": 0, "blog": 0, "files": 0, "items": 0, "section": 0, "section_added": 0,
        "crumb": 0, "blogposts": 0, "word_count": 0, "lang": 0, "free": 0,
        "main_entity": 0, "keywords_added": 0, "logo": 0,
    }
    for fp in sorted(glob.glob(os.path.join(out_dir, "*.html"))):
        path = os.path.basename(fp)
        with open(fp, encoding="utf-8") as f:
            s = f.read()
        t = head_labels(labels(schema(s, path, stats), path), path)
        if t != s:
            with open(fp, "w", encoding="utf-8") as f:
                f.write(t)
            stats["files"] += 1
    return stats
