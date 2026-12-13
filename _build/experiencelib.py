"""'From Fridge's Playthrough' sections built only from Fridge's own videos (experience_data.py, experience_forge.py)."""
import html, os, re
from experience_data import EXP
from experience_forge import EXP_FORGE

ALL = dict(EXP); ALL.update(EXP_FORGE)
UPDATED = "2026-12-13"
UPDATED_TS = "2026-12-13T00:30:00-05:00"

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

def _secs(t):
    m, s = t.split(":"); return int(m) * 60 + int(s)

def has(slug): return slug in ALL

def section(slug, page_video_ids, video_embed, game, titles=None):
    items = ALL.get(slug)
    if not items: return ""
    esc = lambda x: html.escape(x, quote=True)
    lis = "".join(
        f'<li><a class="ts" href="https://www.youtube.com/watch?v={v}&amp;t={_secs(t)}s" rel="noopener" target="_blank" title="Open the video at {t}">{t}</a> {esc(txt)}</li>'
        for v, t, txt in items)
    vids = []
    for v, _, _ in items:
        if v not in vids: vids.append(v)
    extra = [v for v in vids if v not in page_video_ids]
    tt = dict(_titles()); tt.update(titles or {})
    embeds = "".join(video_embed(v, tt.get(v, f"Fridge {game} video"), game) for v in extra[:1])
    more = ""
    if len(extra) > 1:
        more = "<p class=\"small\">Also from my videos: " + ", ".join(
            f'<a href="https://www.youtube.com/watch?v={v}" rel="noopener" target="_blank">{esc(tt.get(v, "Fridge video"))}</a>' for v in extra[1:]) + ".</p>"
    return (f'<section class="xp" aria-labelledby="fridge-playthrough"><h2 id="fridge-playthrough">From Fridge\'s Playthrough</h2>'
            f'<p>This part is just my own experience: what I did, saw and would do again in my {esc(game)} videos. Each timestamp opens the video at that moment.</p>'
            f'<ul class="xp-list">{lis}</ul>{embeds}{more}</section>')

def video_ids(slug):
    out = []
    for v, _, _ in ALL.get(slug, []):
        if v not in out: out.append(v)
    return out
