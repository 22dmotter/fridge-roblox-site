"""Article-style sections built only from Fridge's own videos (experience_articles.py).
The claim-to-timestamp map for every paragraph is internal: /workspace/fridge-video-transcripts/claims.md."""
import html, os, re
from experience_articles import ART, HUB_ROUTE

ALL = ART
UPDATED = "2026-12-13"
UPDATED_TS = "2026-12-13T13:00:00-05:00"

_TITLES = {}
def _titles():
    if not _TITLES:
        d = "/workspace/fridge-video-transcripts"
        for fn in ("list_videos.txt", "list_shorts.txt", "list_streams.txt"):
            p = os.path.join(d, fn)
            if os.path.exists(p):
                for line in open(p, encoding="utf-8"):
                    parts = line.rstrip("\n").split("|", 2)
                    if len(parts) == 3: _TITLES[parts[1]] = parts[2]
    return _TITLES

def has(slug): return slug in ART
def updated_for(slug):
    a = ART.get(slug) or {}
    return a.get("updated", UPDATED), a.get("updated_tz", UPDATED_TS)

_TOK = re.compile(r"\[\[([^|\]]+)\|([^\]]+)\]\]")
def _fmt(text):
    t = html.escape(text, quote=True)
    def rep(m):
        label, tgt = m.group(1), m.group(2)
        if tgt.startswith("vid:"):
            _, v, sec = tgt.split(":")
            return f'<a href="https://www.youtube.com/watch?v={v}&amp;t={sec}s" rel="noopener" target="_blank">{label}</a>'
        return f'<a href="{tgt}">{label}</a>'
    return _TOK.sub(rep, t)

def _parts_html(parts, level="h3"):
    out = []
    for head, paras in parts:
        out.append(f"<{level}>{html.escape(head)}</{level}>")
        out += [f"<p>{_fmt(txt)}</p>" for txt, _ in paras]
    return "".join(out)

def section(slug, page_video_ids, video_embed, game, titles=None):
    a = ART.get(slug)
    if not a: return ""
    w = a["watch"]
    tt = dict(_titles()); tt.update(titles or {})
    embed = video_embed(w, tt.get(w, f"Fridge {game} video"), game) if w not in page_video_ids else ""
    link = (f'<p class="xp-watch"><a href="https://www.youtube.com/watch?v={w}" rel="noopener" target="_blank">Watch the full playthrough on YouTube</a></p>')
    return (f'<section class="xp" aria-labelledby="fridge-playthrough"><h2 id="fridge-playthrough">{html.escape(a["h2"])}</h2>'
            f'{_parts_html(a["parts"])}{embed}{link}</section>')

def hub_route_html():
    """Article text for The Forge hub (roblox-the-forge.html)."""
    return f'<div class="sx-h"><h2 id="route">{html.escape(HUB_ROUTE["h2"])}</h2></div>' + _parts_html(HUB_ROUTE["parts"])
