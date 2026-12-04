"""Shared look for every game hub (Snipe For Animals, The Forge, Fisch, and any hub added later).

Blurred game-art hero with breadcrumbs, gold kicker, H1 with a gold tail, lede, link row, byline and
last-updated date; chip tabs for the hub's pages; and real-count stat boxes. All counts are passed in
by the caller from page data. Nothing here invents content."""
import html, os, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))


def esc(s):
    return html.escape(str(s), quote=True)


def _ver(rel):
    fp = os.path.join(HERE, "..", rel)
    try:
        return rel + "?v=" + hashlib.md5(open(fp, "rb").read()).hexdigest()[:8]
    except OSError:
        return rel


def hero(kicker, h1_html, lede, bg, links, iso, human, crumbs="{CRUMBS}"):
    """links: list of (href, label, external?) tuples."""
    row = "".join(
        f'<a href="{esc(h)}"' + (' rel="noopener" target="_blank"' if ext else "") + f'>{esc(t)}{" ↗" if ext else ""}</a>'
        for h, t, *rest in links for ext in [bool(rest and rest[0])])
    links_html = f'<p class="hh-links">{row}</p>' if row else ""
    return (f'<section class="hub-hero"><div class="hub-hero-bg" aria-hidden="true" style="background-image:url(\'{esc(_ver(bg))}\')"></div>'
            f'<div class="wrap">{crumbs}<div class="hub-hero-in">'
            f'<p class="hh-kicker">{esc(kicker)}</p><h1>{h1_html}</h1><p class="hh-lede">{lede}</p>{links_html}'
            f'<p class="hh-meta">By <a href="about.html" rel="author">Daniel Motter (Fridge)</a> · '
            f'<strong>Last updated: <time datetime="{iso}">{esc(human)}</time></strong></p></div></div></section>')


def subnav(items, active, label):
    return (f'<nav class="hub-subnav" aria-label="{esc(label)}">' + "".join(
        f'<a href="{esc(h)}"' + (' aria-current="page"' if h == active else "") + f'>{esc(t)}</a>' for h, t in items) + "</nav>")


def stats(pairs):
    return ('<div class="hub-stats" role="list">' + "".join(
        f'<div role="listitem"><b>{esc(v)}</b><span>{esc(l)}</span></div>' for v, l in pairs) + "</div>")


CSS = r"""
/* ===== Shared game hub look (hubkit.py) ===== */
.hub-hero{position:relative;isolation:isolate;overflow:hidden;border-bottom:1px solid var(--hl);padding:18px 0 34px;background:#0a0f14}
.hub-hero-bg{position:absolute;inset:-12px;z-index:-2;background:center 45%/cover no-repeat;filter:blur(4px) saturate(1.15);opacity:.55}
.hub-hero:after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(10,15,20,.97) 0,rgba(10,15,20,.82) 45%,rgba(10,15,20,.35) 100%),linear-gradient(0deg,#0a0f14 0,rgba(10,15,20,0) 40%)}
.hub-hero-in{max-width:680px;margin-top:18px}
.hub-hero h1{font-size:clamp(1.9rem,5.5vw,2.8rem);line-height:1.1;letter-spacing:-.025em;font-weight:800;margin:0 0 14px}
.hub-hero h1 b{color:var(--acc)}
.hub-page{line-height:1.6}
.hub-subnav{display:flex;gap:6px;overflow-x:auto;padding:14px 0;margin:0 0 6px;border-bottom:1px solid var(--hl);scrollbar-width:thin;background:#0a0f14}
.hub-subnav a{flex:none;padding:7px 13px;border-radius:999px;border:1px solid var(--hl2);font-weight:700;font-size:.88rem;text-decoration:none;color:#cbd8e3}
.hub-subnav a:hover,.hub-subnav a[aria-current=page]{background:var(--acc);border-color:var(--acc);color:var(--ink)}
.hub-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:10px;margin:22px 0 0}
.hub-stats div{background:var(--card);border:1px solid var(--hl);border-radius:12px;padding:12px 14px;display:flex;flex-direction:column}
.hub-stats b{font-size:1.5rem;color:var(--acc);line-height:1.1}.hub-stats span{font-size:.8rem;color:var(--mut)}
.hub-page .sx:first-of-type{margin-top:28px}
.hub-page .wiki-cats{margin:14px 0}
@media(min-width:900px){.hub-hero{padding:22px 0 48px}.hub-subnav{position:sticky;top:57px;z-index:4;margin-left:-8px;margin-right:-8px;padding-left:8px;padding-right:8px}}
"""
