"""Guide template upgrades (Dec 2026, benchmarked against cocajola.com's structure):
read time, Key takeaways, in-article table of contents, author box, wider related block,
and the guides.html content hub. Everything here is derived from each guide's own verified text."""
import re, html as _html

WPM = 220
_TAG = re.compile(r"<[^>]+>")

def plain(s):
    s = re.sub(r"<!--.*?-->", " ", s or "", flags=re.S)
    t = re.sub(r"\s+", " ", _html.unescape(_TAG.sub(" ", s))).strip()
    return re.sub(r"\s+([,.;:!?)%])", r"\1", re.sub(r"([(])\s+", r"\1", t))

def word_count(g):
    t = plain(g["body"]) + " " + " ".join(q + " " + a for q, a in g.get("faq", []))
    return len(re.findall(r"[\w'+.&-]+", t))

def read_time(g):
    if "_rt" not in g:
        g["_rt"] = max(1, round(word_count(g) / WPM))
    return g["_rt"]

def _sentences(text):
    return [x.strip() for x in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'])", text) if x.strip()]

def excerpt(g, limit=34):
    m = re.search(r'<p class="lead">(.*?)</p>', g["body"], flags=re.S)
    text = plain(m.group(1)) if m else plain(g["body"])[:400]
    words = text.split()
    if len(words) <= limit:
        return text
    cut = " ".join(words[:limit])
    return cut.rstrip(",;:") + "…"

def takeaways(g):
    """Explicit takeaways win. Otherwise use the guide's HowTo steps, then the first sentence of
    up to four FAQ answers. All of it is text already published and verified on the page."""
    if g.get("takeaways"):
        return list(g["takeaways"])
    if g.get("howto"):
        steps = g["howto"][1]
        if len(steps) >= 3:
            return [f"<strong>{_html.escape(n)}:</strong> {_html.escape(t)}" for n, t, _a in steps[:5]]
    out = []
    for q, a in g.get("faq", [])[:4]:
        s = _sentences(a)
        if not s:
            continue
        # Each takeaway must make sense on its own: keep the question, and add the next sentence
        # when the first one is only a short answer such as "No." (Dec 3, 2026 thin-content audit).
        ans = s[0]
        if len(ans.split()) < 8 and len(s) > 1:
            ans = ans + " " + s[1]
        out.append(f"<strong>{_html.escape(q)}</strong> {_html.escape(ans)}")
    return out

def takeaways_html(g):
    items = takeaways(g)
    if len(items) < 2:
        return ""
    lis = "".join(f"<li>{x}</li>" for x in items)
    return f'<section class="takeaways" aria-labelledby="kt-h"><h2 id="kt-h" class="kt-h">Key takeaways</h2><ul>{lis}</ul></section>'

def inline_toc(h2s):
    if len(h2s) < 3:
        return ""
    lis = "".join(f'<li><a href="#{i}">{plain(t)}</a></li>' for i, t in h2s)
    return f'<details class="toc-inline"><summary>In this guide ({len(h2s) + 1} sections)</summary><ol>{lis}<li><a href="#faq">FAQ</a></li></ol></details>'

def insert_after_lead(body, block):
    m = re.search(r'<p class="lead">.*?</p>', body, flags=re.S)
    if not m:
        return block + body
    return body[:m.end()] + "\n" + block + body[m.end():]

AUTHOR_BOX = """<section class="author-box" aria-labelledby="author-h">
<img src="assets/logo.svg" alt="Roblox Guides logo" width="64" height="64" loading="lazy">
<div><h2 id="author-h" class="author-h">About the author: Daniel Motter (Fridge)</h2>
<p>Daniel Motter runs Roblox Guides and the Fridge YouTube channel (<a href="https://www.youtube.com/@Fridgetherealone" rel="noopener" target="_blank">@Fridgetherealone</a>). He has been an independent Roblox creator since August 2025, and the channel passed 30,000 subscribers in October 2026. Every guide on this site follows the same two-source rule: a code, stat or date is published as fact only when two independent sources agree. Where they disagree, the page says so.</p>
<p class="small"><a href="about.html">How we research and update guides</a> · <a href="editorial-policy.html">Editorial policy</a> · <a href="contact.html">Report a correction</a></p></div>
</section>"""

def related_list(g, guides, BY, n=6):
    out, seen = [], {g["slug"]}
    def add(x):
        if x["slug"] not in seen and len(out) < n:
            seen.add(x["slug"]); out.append(x)
    for s in g.get("related", []):
        if s in BY: add(BY[s])
    for x in guides:
        if x["game"] == g["game"] and g["game"] != "Roblox": add(x)
    for x in guides:
        if x["cat"] == g["cat"]: add(x)
    return out

CSS_EXTRA = r"""
.takeaways{background:var(--bg2);border:1px solid var(--line);border-left:4px solid var(--acc);border-radius:var(--r);padding:14px 18px;margin:18px 0}
.takeaways .kt-h{font-size:1.05rem;margin:0 0 8px;color:var(--acc)}.takeaways ul{margin:0;padding-left:20px}.takeaways li{margin:4px 0}
.toc-inline{background:var(--bg2);border:1px solid var(--line);border-radius:var(--r);padding:10px 16px;margin:16px 0}
.toc-inline summary{cursor:pointer;font-weight:800}.toc-inline ol{margin:10px 0 4px;padding-left:22px}.toc-inline a{color:var(--mut);text-decoration:none}.toc-inline a:hover{color:var(--acc)}
.author-box{display:flex;gap:16px;align-items:flex-start;background:var(--bg2);border:1px solid var(--line);border-radius:var(--r);padding:18px;margin:28px 0}
.author-box img{flex:0 0 64px;border-radius:14px}.author-box .author-h{font-size:1.05rem;margin:0 0 6px}.author-box p{margin:0 0 6px}
.rt{white-space:nowrap}
.hub-intro{max-width:78ch}.hub-intro p{color:#cfe0ec}
.hub-stats{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0 4px;padding:0;list-style:none}
.hub-stats li{background:var(--bg2);border:1px solid var(--line);border-radius:999px;padding:6px 14px;font-size:.88rem;color:var(--mut)}.hub-stats strong{color:var(--txt)}
.hub-jump{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 0}
.hub-jump a{background:var(--bg2);border:1px solid var(--line);border-radius:999px;padding:6px 12px;font-size:.88rem;text-decoration:none;color:var(--txt)}.hub-jump a:hover{border-color:var(--acc);color:var(--acc)}
.hub-sec{margin:34px 0}.hub-sec>p{color:var(--mut);max-width:80ch}
.card .excerpt{color:#c3d3df}
"""

JS_EXTRA = r"""(function(){
var input=document.getElementById('guide-search');if(!input)return;
var secs=[].slice.call(document.querySelectorAll('.hub-sec[data-hub]'));var pop=document.querySelectorAll('.hub-pinned');
function sync(){var q=input.value.trim();var act=document.querySelector('.filters button[aria-pressed="true"]');var filtering=q||(act&&act.dataset.cat!=='all');
pop.forEach(function(p){p.hidden=!!filtering;});
secs.forEach(function(s){var any=s.querySelector('.card[data-search]:not([hidden])');s.hidden=!any;});}
input.addEventListener('input',sync);[].slice.call(document.querySelectorAll('.filters button')).forEach(function(b){b.addEventListener('click',function(){setTimeout(sync,0);});});
setTimeout(sync,0);
})();
"""
