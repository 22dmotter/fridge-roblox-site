"""Video screenshots: frames taken from Daniel's (Fridge) own YouTube videos, inserted into guides.

The data lives in screenshots.json (one entry per slug). Each shot names the section it belongs to, the file in
assets/shots/, the video and timestamp it came from, and what the frame shows. build.py calls insert() for every
guide body and adds the image URLs to the page's Article JSON-LD."""
import json, os, re, html
HERE = os.path.dirname(os.path.abspath(__file__))
_p = os.path.join(HERE, "screenshots.json")
DATA = json.load(open(_p)) if os.path.exists(_p) else {}
BASE_DEFAULT = "https://robloxguides.org/"

def _esc(s): return html.escape(s, quote=True)
def mod_for(slug): return (DATA.get(slug) or {}).get("modified")
def image_urls(slug, base=BASE_DEFAULT):
    return [base + "assets/shots/" + s["file"] for s in (DATA.get(slug) or {}).get("shots", [])]

def figure(s):
    t = int(s["t"]); vid = s["video"]
    link = f"https://www.youtube.com/watch?v={vid}&amp;t={t}s"
    return (f'<figure class="shot"><img src="assets/shots/{s["file"]}" alt="{_esc(s["alt"])}" width="{s["w"]}" height="{s["h"]}" loading="lazy" decoding="async">'
            f'<figcaption>Screenshot from Fridge\'s video: <a href="{link}" rel="noopener" target="_blank">{_esc(s["video_title"])}</a> (at {t//60}:{t%60:02d}). {_esc(s["caption"])}</figcaption></figure>')

def insert(slug, body):
    entry = DATA.get(slug)
    if not entry: return body
    for s in entry["shots"]:
        m = re.search(r'<h2 id="%s"[^>]*>.*?</h2>' % re.escape(s["section"]), body, flags=re.S)
        if not m:
            raise SystemExit(f"shotslib: section #{s['section']} not found on {slug}")
        start = m.end()
        nxt = re.search(r'<h2[ >]|<section[ >]', body[start:])
        end = start + (nxt.start() if nxt else len(body) - start)
        sec = body[start:end]
        if s.get("where", "after_first_block") == "end":
            pos = end
        else:
            # after the first paragraph / list / table / callout block that follows the heading
            blocks = list(re.finditer(r'</p>|</ol>|</ul>|</table></div>', sec))
            n = min(int(s.get("block", 1)), len(blocks)) if blocks else 0
            pos = start + (blocks[n-1].end() if blocks else len(sec))
        body = body[:pos] + "\n" + figure(s) + "\n" + body[pos:]
    return body
