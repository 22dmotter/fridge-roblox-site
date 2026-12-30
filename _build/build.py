import glob, importlib.util, json, os, re, html, shutil, datetime
BASE = os.environ.get("SITE_BASE", "https://robloxguides.org/").rstrip("/") + "/"
OUT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SITE = "Fridge"
YT = "https://www.youtube.com/@Fridgetherealone"
SUB = YT + "?sub_confirmation=1"
TODAY = "2026-11-16"
MOD_HUMAN = "November 16, 2026"
CODES_CHECKED_HUMAN = "December 12, 2026"  # every codes page rechecked on this date; TODAY/MOD_HUMAN stay the site-wide baseline for pages not edited since
CODES_CHECKED = "2026-12-12"
CODES_CHECKED_TIME = "T09:15:00-05:00"
CATS = {
 "Codes": ("tag-codes.html", "Roblox Codes", "Working Roblox codes for December 2026 for the top 20 games by players (Steal an Egg, Blox Fruits, RIVALS, Fisch, Steal a Brainrot, Anime Adventures and more) plus The Forge, Dress To Impress, King Legacy, Blade Ball, Bee Swarm Simulator, Arise Crossover, Anime Dice, Huzz Valley and more, all collected in the December 2026 codes hub. Each code is checked against at least two live sources, and games with no codes say so."),
 "Guides": ("guides.html", "Roblox Guides", "Step-by-step Roblox walkthroughs: uploading audio, voice chat, Trusted Friends, appearing offline, parental controls, gift cards, account status and accessories, free items, leveling, pets, reporting players, Communities, age checks and username changes, plus The Forge (races, pickaxes and money), Scrooms, Bloxstrap, account recovery and more."),
 "Events": ("tag-events.html", "Roblox Events", "Roblox event guides: a November 2026 leak about a Twin Atlas test place named Slippers that trackers tie to a possible Christmas or winter event, the Hollow 2026 recap, and the Steal an Egg Halloween Dimension, Candy Corn and the Phantom Express."),
"Tips": ("tag-tips.html", "Roblox Tips", "Fast Roblox tips: beginner guides for Throw Food For Animals and 99 Nights in the Forest, avatar outfit ideas, emotes, Steal an Egg Speed and Scrooms leveling, plus safe ways to unlock FPS, fix lag and AFK."),
 "Macro": ("tag-macro.html", "Roblox Macros", "Guides to Roblox macros and auto clickers: what they are, whether they can get you banned, safer download habits, TinyTask and AutoHotkey, Mac tools, and game-specific notes for Grow a Garden, Fisch and Bee Swarm Simulator. Every page includes a Roblox Terms of Use and malware warning. Fridge is not affiliated with any macro vendor, and no tool is described as allowed or undetectable."),
}
def esc(s): return html.escape(s, quote=True)

def email_link(text=None):
    enc = "".join(f"&#{ord(c)};" for c in "blazingblox49@gmail.com")
    return f'<a href="mailto:{enc}">{text if text is not None else enc}</a>'

def page_url(path):
    """Absolute canonical URL for a site path. Home is the bare origin with a trailing slash."""
    if not path or path in ("index.html", "/", "/index.html"):
        return BASE
    if path.startswith("https://") or path.startswith("http://"):
        return path
    return BASE + path.lstrip("/")

_YT_DATES_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "youtube_upload_dates.json")
try:
    with open(_YT_DATES_PATH, encoding="utf-8") as _ytf:
        _YT_UPLOAD_DATES = json.load(_ytf)
except OSError:
    _YT_UPLOAD_DATES = {}

def iso_upload_date(value, video_id=None):
    """Return a full ISO 8601 datetime with a timezone offset for VideoObject.uploadDate."""
    if video_id and _YT_UPLOAD_DATES.get(video_id):
        value = _YT_UPLOAD_DATES[video_id]
    raw = (value or "").strip()
    if not raw:
        raise ValueError("uploadDate is empty")
    if raw.endswith("Z"):
        raw = raw[:-1] + "+00:00"
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?[+-]\d{2}:\d{2}", raw):
        return raw
    from zoneinfo import ZoneInfo
    eastern = ZoneInfo("America/New_York")
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}$", raw):
        dt = datetime.datetime.strptime(raw, "%Y-%m-%d").replace(hour=12, minute=0, second=0, tzinfo=eastern)
        return dt.isoformat()
    m = re.match(r"^(\d{4}-\d{2}-\d{2})[T ](\d{2}:\d{2})(?::(\d{2}))?(?:\.\d+)?$", raw)
    if m:
        stub = f"{m.group(1)}T{m.group(2)}:{m.group(3) or '00'}"
        dt = datetime.datetime.strptime(stub, "%Y-%m-%dT%H:%M:%S").replace(tzinfo=eastern)
        return dt.isoformat()
    raise ValueError(f"unrecognized uploadDate: {value!r}")


# ---------- load guides ----------
guides = []
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), "g", "*.py"))):
    spec = importlib.util.spec_from_file_location("m", f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    guides.append(m.G)
guides.sort(key=lambda g: g["date"], reverse=True)
BY = {g["slug"]: g for g in guides}
import shotslib as SHOTS  # screenshots from Fridge's own videos (screenshots.json); sets the page's last-updated date
for _g in guides:
    _sm = SHOTS.mod_for(_g["slug"])
    if _sm: _g["modified"] = max(_g.get("modified") or "", _sm)
# Search-click title rewrites for codes pages that Google shows often (Search Console, Nov 3 - Dec 2, 2026).
# The month comes from each codes module's own title, so whoever re-checks the codes keeps control of the
# month and the codes list; only the wording around it changes here. Descriptions are left to the modules.
CODES_TITLE_OVERRIDES = {}
for _slug, _pat in CODES_TITLE_OVERRIDES.items():
    if _slug in BY:
        _m = re.search(r"\(([A-Z][a-z]+ \d{4})\)", BY[_slug]["title"])
        if _m:
            _t = _pat.format(month=_m.group(1))
            if len(_t) <= 60:
                BY[_slug]["title"] = _t
def human(d): return datetime.date.fromisoformat(d).strftime("%B %-d, %Y")
# Per-page "last modified" date. A guide module can set modified="YYYY-MM-DD" when its content
# changes; MODIFIED_OVERRIDES covers small edits made from build.py or by other modules. The same
# value feeds the visible "Last updated" line, BlogPosting.dateModified and the sitemap <lastmod>.
MODIFIED_OVERRIDES = {"throw-food-for-animals-guide": "2026-12-03",
    # The Forge guides expanded with two-source ore data in commit d1b0a45 (December 3, 2026)
    **{x: "2026-12-03" for x in ("the-forge-afk-farming","the-forge-goblin-cave","the-forge-volcanic-depths","the-forge-heavenly-pickaxe",
                                 "the-forge-prismatic-pickaxe","the-forge-pickaxe-progression","the-forge-dragon-head-pickaxe",
                                 "the-forge-island-3-guide","the-forge-raven-cave")}}
import experiencelib as XP
for _g in guides:
    if XP.has(_g["slug"]):   # guides that gained a "From Fridge's Playthrough" section
        _xu, _xts = XP.updated_for(_g["slug"])
        _g["modified"] = max(_g.get("modified") or "", _xu); _g["modified_tz"] = _xts
# Pages whose intro or body wording was rewritten in the December 13, 2026 plain-copy pass (filler "This guide covers..." lines removed)
UNSLOP_PAGES = {"snipe-for-animals-guide","one-block-horrors-but-gun-guide","sols-rng-ado-event-guide","run-multiple-roblox-accounts","make-roblox-thumbnails",
                "the-forge-archangel-race","fisch-fischmas-3-update","steal-an-egg-win-races","steal-an-egg-phantom-express-ticket","roblox-hollow-event-guide",
                "how-to-level-up-fast-in-roblox","roblox-gift-card-guide","how-to-get-free-items-roblox","how-to-get-off-sale-roblox-items","how-to-turn-on-voice-chat-roblox","99-nights-in-the-forest-guide"}
for _g in guides:
    if _g["slug"] in UNSLOP_PAGES:
        if (_g.get("modified") or "") <= "2026-12-13":
            _g["modified"] = "2026-12-13"; _g["modified_tz"] = "2026-12-13T22:30:00-05:00"
# Pages edited in the December 13, 2026 Google publisher-policy pass (link to an unofficial multi-client tool removed)
# Pages whose visible prose changed in the December 23, 2026 internal linking pass (UNSLOP_PAGES above resets modified_tz, so this runs after it)
for _g in guides:
    if _g["slug"] == "how-to-get-free-items-roblox":
        _g["modified"] = "2026-12-23"; _g["modified_tz"] = "2026-12-23T16:20:00-05:00"
POLICY_PAGES = {"run-multiple-roblox-accounts"}
for _g in guides:
    if _g["slug"] in POLICY_PAGES:
        _g["modified"] = max(_g.get("modified") or "", "2026-12-13"); _g["modified_tz"] = "2026-12-13T23:30:00-05:00"
def g_mod(g): return max(g.get("modified") or MODIFIED_OVERRIDES.get(g["slug"]) or TODAY, g["date"])
SITE_MOD = max([TODAY] + [g_mod(g) for g in guides])

# ---------- generated covers for guides without a video ----------
def make_cover(g):
    from PIL import Image, ImageDraw, ImageFont
    d = os.path.join(OUT, "assets", "thumbs"); os.makedirs(d, exist_ok=True)
    W,H = 1280,720
    im = Image.new("RGB",(W,H),"#0a0f14"); dr = ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; dr.line([(0,y),(W,y)], fill=(int(10+24*t),int(15+14*t),int(20+2*t)))
    F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    f_tag=ImageFont.truetype(F,34); f_brand=ImageFont.truetype(F,40)
    dr.rounded_rectangle([70,70,70+dr.textlength(g["cat"].upper(),font=f_tag)+40,124],radius=12,fill="#ffb020")
    dr.text((90,76),g["cat"].upper(),font=f_tag,fill="#0a0f14")
    title=g["h1"].split(" (")[0]
    size=78
    while True:
        f=ImageFont.truetype(F,size); words=title.split(); lines=[""]
        for w in words:
            tst=(lines[-1]+" "+w).strip()
            if dr.textlength(tst,font=f)<=W-140: lines[-1]=tst
            else: lines.append(w)
        if len(lines)<=4 or size<=48: break
        size-=6
    y=190
    for ln in lines: dr.text((70,y),ln,font=f,fill="#e6eef5"); y+=int(size*1.18)
    dr.rectangle([70,H-120,W-70,H-116],fill="#3a2a10")
    dr.text((70,H-95),"FRIDGE",font=f_brand,fill="#ffb020")
    dr.text((250,H-88),"Roblox Codes & Guides · 2026",font=ImageFont.truetype(F,30),fill="#9fb3c4")
    im.save(os.path.join(d, g["slug"]+".png"), optimize=True)

for _g in guides:
    cover = _g.get("cover") or ""
    if cover.endswith(f"/thumbs/{_g['slug']}.png") or cover.endswith(f"thumbs/{_g['slug']}.png") or (not _g["videos"] and not _g.get("cover")):
        make_cover(_g)

# ---------- CSS ----------
CSS = r"""
.bg-fx{position:fixed;inset:0;z-index:-1;pointer-events:none;overflow:hidden}
.bg-fx canvas{display:block;width:100%;height:100%}
@media (prefers-reduced-motion:reduce){.bg-fx{display:none}html{scroll-behavior:auto}}
.short-slot{margin:22px auto;max-width:300px}.short-ph{aspect-ratio:9/16;width:100%;border:2px dashed var(--acc);border-radius:18px;background:var(--bg2);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;text-align:center;padding:18px;color:var(--mut)}
.short-ph strong{color:var(--txt)}.short-ic{width:56px;height:56px;border-radius:14px;background:#FF0000;color:#fff;display:flex;align-items:center;justify-content:center;font-size:1.4rem}
.shorts-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:16px;margin:18px 0}.shorts-grid .short-slot{margin:0;max-width:none}
.short-slot iframe{aspect-ratio:9/16;width:100%;height:auto;border:0;border-radius:18px}.short-slot figcaption{text-align:center;margin-top:6px}
figure.shot{margin:20px 0;background:var(--bg2);border:1px solid var(--line);border-radius:var(--r);overflow:hidden}figure.shot img{width:100%;height:auto;display:block;background:#000}figure.shot figcaption{padding:10px 14px;font-size:.85rem;color:var(--mut);line-height:1.45}figure.shot figcaption a{font-weight:600}
:root{--bg:#0a0f14;--bg2:#101821;--card:#131d28;--line:#1f2e3d;--txt:#e6eef5;--mut:#9fb3c4;--acc:#ffb020;--acc2:#ffc966;--accd:#e8890c;--acc3:#f5a623;--ink:#1a1000;--ok:#4ade80;--bad:#f87171;--warn:#fbbf24;--r:14px;--max:1160px}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--txt);font:16px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,Ubuntu,sans-serif}
a{color:var(--acc)}a:hover{color:var(--accd)}img{max-width:100%;height:auto;display:block}
.wrap{max-width:var(--max);margin:0 auto;padding:0 16px}
.skip{position:absolute;left:-999px}.skip:focus{left:8px;top:8px;background:var(--acc);color:#000;padding:8px;z-index:9}
header.top{position:sticky;top:0;z-index:5;background:rgba(10,15,20,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.bar{display:flex;flex-wrap:wrap;align-items:center;gap:10px;padding:10px 0}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--txt);font-weight:600;font-size:1.25rem;letter-spacing:.3px}
.brand img{width:34px;height:34px;border-radius:8px;flex:none}.brand span b{color:var(--acc)}
nav.main{order:3;width:100%;overflow-x:auto}nav.main ul{display:flex;gap:4px;list-style:none;margin:0;padding:0}
nav.main a{display:block;padding:6px 12px;border-radius:999px;color:var(--mut);text-decoration:none;font-weight:600;white-space:nowrap}
nav.main a:hover,nav.main a[aria-current=page]{color:var(--ink);background:var(--acc)}
/* nine top tabs: tighten the phone layout so the wrapped menu stays at two rows */
@media(max-width:480px){header.top nav.main ul{gap:2px}header.top nav.main a{padding-left:9px;padding-right:9px}header.top nav.main a.nav-dd-link{padding-left:9px;padding-right:5px}}
form.hs{margin-left:auto;display:flex}form.hs input{width:140px;background:var(--bg2);border:1px solid var(--line);color:var(--txt);border-radius:999px;padding:7px 12px;font:inherit;font-size:.9rem}
form.hs input:focus{outline:2px solid var(--acc);border-color:transparent}
.crumbs{font-size:.85rem;color:var(--mut);margin:18px 0 8px}.crumbs ol{list-style:none;display:flex;flex-wrap:wrap;gap:6px;margin:0;padding:0}
.crumbs li+li:before{content:"›";margin-right:6px;color:var(--line)}.crumbs a{color:var(--mut)}
.hero{padding:44px 0 28px;background:rgba(255,255,255,.03)}
.hero h1{font-size:clamp(1.9rem,6vw,3.2rem);line-height:1.1;margin:.2em 0}.hero h1 b{color:var(--acc)}
.hero p{color:var(--mut);font-size:1.1rem;max-width:640px}
.btn{display:inline-block;padding:11px 20px;border-radius:999px;background:var(--acc);color:var(--ink);font-weight:600;text-decoration:none;margin:6px 8px 0 0}
.btn:hover{background:var(--accd);color:var(--ink)}.btn.ghost:hover{background:rgba(255,176,32,.12);color:var(--acc2);border-color:var(--acc2)}.btn.ghost{background:transparent;color:var(--acc);border:1px solid var(--acc)}
.yt-sub{background:transparent;color:#FF4D4D!important;font-weight:600;text-decoration:none;border-radius:999px;border:2px solid #FF0000;transition:background-color .2s ease,color .2s ease,border-color .2s ease,box-shadow .2s ease}
a.yt-sub:not(.btn){display:inline-block;padding:2px 12px;margin:2px 0;line-height:1.4}
.btn.yt-sub{background:transparent;color:#FF4D4D!important;border:2px solid #FF0000;font-size:1.2rem;padding:10px 22px}
.yt-sub:hover,.yt-sub:focus-visible,.yt-sub:active,
a.btn.yt-sub:hover,a.btn.yt-sub:focus-visible,a.btn.yt-sub:active{
background:#FF0000;color:#fff!important;border-color:#FF0000}
.yt-sub:focus-visible,a.btn.yt-sub:focus-visible{outline:3px solid #fff;outline-offset:2px;box-shadow:0 0 0 6px #FF0000}
h1,h2,h3{line-height:1.25}h2{font-size:1.5rem;margin:1.8em 0 .6em}h3{font-size:1.15rem;margin:1.4em 0 .4em}
.sec-h{display:flex;justify-content:space-between;align-items:baseline;gap:10px}.sec-h a{font-weight:600;text-decoration:none}
.grid{display:grid;gap:18px;grid-template-columns:1fr}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--r);overflow:hidden;display:flex;flex-direction:column;transition:transform .15s,border-color .15s}
.card:hover{transform:translateY(-3px);border-color:var(--accd)}
.card a.thumb{position:relative;aspect-ratio:16/9;overflow:hidden;background:#000}.card a.thumb img{width:100%;height:100%;object-fit:cover}
.card .bd{padding:14px 16px 16px;display:flex;flex-direction:column;gap:6px;flex:1}
.card h2,.card h3{margin:0;font-size:1.08rem}.card h2 a,.card h3 a{color:var(--txt);text-decoration:none}.card h2 a:hover,.card h3 a:hover{color:var(--acc)}
[hidden]{display:none!important}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.card p{margin:0;color:var(--mut);font-size:.93rem}.meta{font-size:.8rem;color:var(--mut);display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.tag{display:inline-block;font-size:.72rem;font-weight:600;letter-spacing:0;padding:3px 9px;border-radius:999px;background:rgba(255,176,32,.12);color:var(--acc);text-decoration:none;border:1px solid rgba(255,176,32,.35)}
.more{margin-top:auto;font-weight:600;text-decoration:none;font-size:.9rem}
.cats{display:grid;gap:12px;grid-template-columns:repeat(2,1fr)}
.cats a{display:block;padding:18px;border-radius:var(--r);background:var(--bg2);border:1px solid var(--line);text-decoration:none;color:var(--txt);font-weight:600}
.cats a small{display:block;color:var(--mut);font-weight:500;margin-top:4px}.cats a:hover{border-color:var(--acc)}
.intro{display:grid;gap:20px;background:var(--bg2);border:1px solid var(--line);border-radius:var(--r);padding:22px;margin:36px 0}
.layout{display:grid;gap:28px;grid-template-columns:1fr}
article.post{min-width:0}article.post h1{font-size:clamp(1.7rem,5vw,2.5rem);margin:.2em 0 .3em}
.post .lead{font-size:1.1rem;color:#cfe0ec}.post p,.post li{max-width:72ch}
.post ol.steps{counter-reset:s;list-style:none;padding:0}.post ol.steps>li{counter-increment:s;position:relative;padding:10px 12px 10px 50px;margin:8px 0;background:var(--bg2);border:1px solid var(--line);border-radius:10px}
.post ol.steps>li:before{content:counter(s);position:absolute;left:12px;top:10px;width:26px;height:26px;border-radius:50%;background:var(--acc);color:var(--ink);font-weight:600;text-align:center;line-height:26px;font-size:.85rem}
.callout{border-left:4px solid var(--acc);background:rgba(255,176,32,.08);padding:12px 16px;border-radius:0 10px 10px 0;margin:18px 0}
.chapters{background:var(--bg2);border:1px solid var(--line);border-radius:var(--r);padding:14px 18px;margin:18px 0}.chapters h2{margin:0 0 4px;font-size:1.2rem}.chapters ol{margin:8px 0 0;padding-left:22px}.chapters .ts{display:inline-block;min-width:3.2em;font-variant-numeric:tabular-nums;color:var(--acc);font-weight:600}.am-note{scroll-margin-top:210px;border-top:1px solid var(--line);padding-top:10px;margin-top:14px}.am-note h3{display:flex;align-items:center;gap:8px;margin:0 0 4px}.xp,#route{scroll-margin-top:84px}.xp{margin:28px 0}.xp h3{margin:20px 0 6px;font-size:1.15rem}.xp-watch{font-size:.92rem;margin-top:14px}.xp-watch a{color:var(--muted);text-decoration:underline}
.callout.warn{border-left-color:#ff6b3d;background:rgba(255,107,61,.10)}.callout.warn strong:first-child{color:#ff9a75}.side-box ul{margin:0;padding-left:20px}
.table-wrap{overflow-x:auto;margin:16px 0;border:1px solid var(--line);border-radius:10px}
.table-wrap,nav.main,.sfa-chips{scrollbar-width:thin;scrollbar-color:#5a6670 transparent}
.table-wrap::-webkit-scrollbar,nav.main::-webkit-scrollbar,.sfa-chips::-webkit-scrollbar{height:6px;width:6px}
.table-wrap::-webkit-scrollbar-track,nav.main::-webkit-scrollbar-track,.sfa-chips::-webkit-scrollbar-track{background:transparent}
.table-wrap::-webkit-scrollbar-thumb,nav.main::-webkit-scrollbar-thumb,.sfa-chips::-webkit-scrollbar-thumb{background:#5a6670;border-radius:6px}
table{border-collapse:collapse;width:100%;font-size:.95rem}caption{text-align:left;padding:10px 12px;color:var(--mut);font-size:.85rem;caption-side:top}
th,td{padding:10px 12px;border-top:1px solid var(--line);text-align:left;vertical-align:top}th{background:var(--bg2);color:var(--acc2)}
code{background:#2a1d06;color:var(--acc2);padding:2px 7px;border-radius:6px;font-size:.92em;user-select:all}code.code-on,.code-on{color:var(--ok);background:rgba(74,222,128,.12)}code.code-off,.code-off{color:var(--bad);background:rgba(248,113,113,.12)}code.code-maybe,.code-maybe{color:var(--warn);background:rgba(251,191,36,.12)}.status-on{color:var(--ok);font-weight:600}.status-off{color:var(--bad);font-weight:600}.status-maybe{color:var(--warn);font-weight:600}kbd{background:var(--bg2);border:1px solid var(--line);border-radius:5px;padding:1px 6px;font-size:.85em}
.small{font-size:.85rem;color:var(--mut)}
.updated{display:inline-block;font-size:.85rem;color:var(--mut);margin-bottom:6px}.updated strong{color:var(--acc)}
.yt{position:relative;aspect-ratio:16/9;border-radius:var(--r);overflow:hidden;background:#000;border:1px solid var(--line);margin:14px 0}
.yt a,.yt iframe{position:absolute;inset:0;width:100%;height:100%;border:0}.yt img{width:100%;height:100%;object-fit:cover;opacity:.85}
.yt-play{position:absolute;left:50%;top:50%;width:72px;height:50px;margin:-25px 0 0 -36px;background:var(--acc);border-radius:14px}
.yt-play:after{content:"";position:absolute;left:29px;top:14px;border-style:solid;border-width:11px 0 11px 18px;border-color:transparent transparent transparent var(--ink)}
.yt a:hover img{opacity:1}
.toc,.side-box{background:var(--bg2);border:1px solid var(--line);border-radius:var(--r);padding:16px 18px}
.toc ol{margin:0;padding-left:20px}.toc a{color:var(--mut);text-decoration:none}.toc a:hover{color:var(--acc)}
.faq details{background:var(--bg2);border:1px solid var(--line);border-radius:10px;margin:10px 0;padding:12px 16px}
.faq summary{cursor:pointer;font-weight:600}.faq details p{margin:.6em 0 0;color:#cfe0ec}
.related{margin:40px 0}.searchbox{display:flex;gap:10px;flex-wrap:wrap;margin:16px 0}
.searchbox input{flex:1;min-width:220px;background:var(--bg2);border:1px solid var(--line);color:var(--txt);border-radius:999px;padding:12px 18px;font:inherit}
.searchbox input:focus{outline:2px solid var(--acc);border-color:transparent}
.filters{display:flex;gap:8px;flex-wrap:wrap}.filters button{background:var(--bg2);border:1px solid var(--line);color:var(--mut);border-radius:999px;padding:8px 14px;font:inherit;font-weight:600;cursor:pointer}
.filters button[aria-pressed=true]{background:var(--acc);color:var(--ink);border-color:var(--acc)}
.empty{display:none;color:var(--mut)}
footer.site{margin-top:60px;border-top:1px solid var(--line);background:var(--bg2);padding:30px 0;color:var(--mut);font-size:.9rem}
footer.site .cols{display:grid;gap:20px;grid-template-columns:1fr}footer.site h2{font-size:1rem;color:var(--txt);margin:0 0 8px}.foot-brand{display:flex;align-items:center;gap:10px;margin:0 0 10px}.foot-brand img{width:28px;height:28px;border-radius:7px;flex:none}footer.site .foot-brand h2{margin:0}
footer.site ul{list-style:none;margin:0;padding:0}footer.site li{margin:4px 0}footer.site a{color:var(--mut)}footer.site a:hover{color:var(--acc)}footer.site .legal{margin-top:18px;padding-top:16px;border-top:1px solid var(--line)}footer.site .legal-nav{display:flex;flex-wrap:wrap;gap:6px 18px;margin:0 0 12px}footer.site .legal-nav a{color:var(--txt);font-weight:600}footer.site .disclosure{max-width:70rem;margin:0 0 8px;line-height:1.55}
.notfound{text-align:center;padding:60px 0}.notfound h1{font-size:clamp(3rem,14vw,6rem);margin:0;color:var(--acc)}
@media(min-width:640px){.grid{grid-template-columns:repeat(2,1fr)}.cats{grid-template-columns:repeat(4,1fr)}footer.site .cols{grid-template-columns:2fr 1fr 1fr}}
@media(min-width:900px){nav.main{order:0;width:auto;overflow:visible}form.hs{margin-left:auto}form.hs input{width:190px}.grid{grid-template-columns:repeat(3,1fr)}
.layout{grid-template-columns:minmax(0,1fr) 300px}.layout aside{position:sticky;top:80px;align-self:start;display:grid;gap:16px}.intro{grid-template-columns:2fr 1fr;align-items:center}}
/* Games nav dropdown: the Games label links to games.html; the caret toggles the menu */
nav.main .nav-dd{position:static}
nav.main .nav-dd-label{display:inline-flex;align-items:center;border-radius:999px;color:var(--mut);background:transparent}
nav.main a.nav-dd-link{padding:6px 8px 6px 12px;border-radius:999px 0 0 999px;color:inherit;background:transparent}
nav.main a.nav-dd-link:hover,nav.main a.nav-dd-link[aria-current=page]{color:inherit;background:transparent}
nav.main .nav-dd-btn{display:flex;align-items:center;justify-content:center;margin:0;padding:6px 12px 6px 4px;border-radius:0 999px 999px 0;color:inherit;background:transparent;border:0;font:inherit;cursor:pointer;line-height:1}
nav.main .nav-dd-btn .caret{display:inline-block;width:0;height:0;border-left:4px solid transparent;border-right:4px solid transparent;border-top:5px solid currentColor}
nav.main .nav-dd-label:hover,nav.main .nav-dd:hover>.nav-dd-label,nav.main .nav-dd:focus-within>.nav-dd-label,nav.main .nav-dd.is-open>.nav-dd-label,nav.main .nav-dd-label.is-current{color:var(--ink);background:var(--acc)}
nav.main .nav-dd-btn:focus-visible,nav.main a.nav-dd-link:focus-visible{outline:2px solid var(--acc2);outline-offset:2px;z-index:1}
.games-page h1{font-size:clamp(1.8rem,5vw,2.5rem);margin:.15em 0 .9em}
.game-icons{display:grid;gap:16px 10px;grid-template-columns:repeat(3,1fr);margin:0 0 48px}
.game-icon{display:flex;flex-direction:column;align-items:center;gap:8px;text-decoration:none;color:var(--txt);text-align:center;min-width:0;padding:2px;border-radius:16px}
.game-icon:hover,.game-icon:focus-visible{color:var(--acc)}
.game-icon:hover .game-icon-art,.game-icon:focus-visible .game-icon-art{border-color:var(--acc);transform:translateY(-2px)}
.game-icon-art{display:block;width:100%;aspect-ratio:1;border-radius:18px;overflow:hidden;background:var(--card);border:1px solid var(--line);transition:transform .15s,border-color .15s}
.game-icon-meta{display:block;font-size:.72rem;color:var(--mut);font-weight:600}
.game-icon-art img{width:100%;height:100%;object-fit:cover;object-position:center;display:block}
.game-icon-ph{display:flex;align-items:center;justify-content:center;background:var(--ph,var(--acc));color:var(--ink);font-weight:600;font-size:clamp(1.1rem,3.4vw,1.55rem);letter-spacing:.04em}
.game-icon-name{font-weight:600;font-size:.82rem;line-height:1.25;max-width:100%;hyphens:auto}
@media(min-width:640px){.game-icons{grid-template-columns:repeat(5,1fr);gap:18px 14px}.game-icon-name{font-size:.85rem}}
@media(min-width:900px){.game-icons{grid-template-columns:repeat(6,1fr)}}
@media(min-width:1100px){.game-icons{grid-template-columns:repeat(8,1fr)}}
/* Mobile: wrap instead of clipping a panel inside overflow-x:auto; panel sits under the whole nav */
@media(max-width:899px){
nav.main{overflow:visible;position:relative}
nav.main>ul{flex-wrap:wrap}
}
@media(min-width:900px){
nav.main .nav-dd{position:relative}
}

/* Fisch wiki: rods use portrait icons and their own in-game name color (Fisch rods have no rarity tiers) */
.fisch-rod-art{display:flex;flex-direction:column;align-items:center;padding-top:2px}
.wiki-art.fisch-rod-art img,.fisch-rod-art img{width:auto;max-width:100%;height:200px;aspect-ratio:auto;object-fit:contain;box-shadow:none!important}
.fisch-rod-art{border-top:4px solid var(--rarity)}
.wiki-infobox:has(.fisch-rod-art) .wiki-art figcaption{padding:2px 10px 0}
.wiki-infobox:has(.fisch-rod-art) .wiki-ibox-body{padding:3px 12px 6px}
.wiki-infobox:has(.fisch-rod-art) .wiki-ibox-name{margin:0 0 2px}
.wiki-infobox:has(.fisch-rod-art) dl div{padding:5px 0}
.rod-tile{max-width:120px;aspect-ratio:3/4}
.rod-tile img{object-fit:contain!important;padding:6px;box-sizing:border-box}
.rod-swatch{display:inline-block;width:.8em;height:.8em;border-radius:3px;background:var(--rarity);box-shadow:0 0 6px var(--rarity-glow);margin-right:7px;vertical-align:-1px}
.best-list{list-style:none;padding:0;margin:12px 0 20px;display:grid;gap:12px}
.best-step{display:flex;gap:14px;align-items:flex-start;background:var(--card);border:1px solid var(--line);border-left:4px solid var(--acc);border-radius:var(--r);padding:12px 14px}
.best-step h3{margin:0 0 4px;font-size:1.05rem}
.best-step p{margin:4px 0}
.best-ic{flex:0 0 56px;height:96px;display:flex;align-items:center;justify-content:center;border-radius:10px;background:#0e1620;border:2px solid var(--rarity)}
.best-ic img{max-height:88px;width:auto;object-fit:contain}
/* The Forge wiki pilot */
.wiki-page{padding-bottom:40px}
.wiki-page h2[id]{scroll-margin-top:11rem}
@media(min-width:900px){.wiki-page h2[id]{scroll-margin-top:6rem}}
.wiki-world-nav{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0 8px}
.wiki-world-jump{display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box;min-height:44px;min-width:44px;padding:10px 20px;border-radius:999px;background:var(--acc);color:var(--ink);font-weight:600;text-decoration:none;line-height:1.2}
.wiki-world-jump:hover,.wiki-world-jump:focus-visible{background:var(--accd);color:var(--ink)}
.wiki-kicker{margin:0 0 6px;font-size:.8rem;font-weight:600;letter-spacing:0;color:var(--acc)}
.wiki-kicker a{color:var(--acc);text-decoration:none}
.wiki-item{display:flex;flex-direction:column;gap:24px}
.wiki-head{order:0}
.wiki-main{order:2}
.wiki-infobox{order:1;background:var(--card);border:1px solid var(--line);border-radius:var(--r);overflow:hidden}
.wiki-art{margin:0;background:#0e1620}
.wiki-art img{width:100%;height:auto;aspect-ratio:1;object-fit:cover}
.wiki-art figcaption{padding:3px 10px 0;font-size:.58rem;line-height:1.25;color:var(--mut);text-align:center}
.wiki-ibox-body{padding:4px 12px 8px}
.wiki-ibox-kicker{margin:0;font-size:.65rem;font-weight:600;letter-spacing:0;color:var(--mut)}
.wiki-ibox-name{margin:1px 0 4px;font-size:1.05rem;font-weight:600}
.wiki-infobox dl{margin:0}
.wiki-infobox dl div{display:grid;grid-template-columns:auto minmax(0,1fr);gap:2px 10px;padding:6px 0;border-top:1px solid var(--line);align-items:start}
.wiki-infobox dt{margin:0;font-size:.7rem;font-weight:600;letter-spacing:0;color:var(--mut);white-space:nowrap;padding-top:.12em}
.wiki-infobox dd{margin:0;font-size:.88rem;font-weight:600;text-align:right;line-height:1.3;overflow-wrap:anywhere}
.wiki-icons{display:grid;grid-template-columns:repeat(2,1fr);gap:14px 10px;margin:8px 0 24px}
.wiki-icons-lg{margin-bottom:8px}
.wiki-icon{display:flex;flex-direction:column;align-items:center;gap:6px;text-decoration:none;color:var(--txt);text-align:center;min-width:0}
.wiki-icon:hover .wiki-icon-name,.wiki-icon:focus-visible .wiki-icon-name{color:var(--acc)}
.wiki-icon-art{display:block;width:100%;max-width:140px;aspect-ratio:1;border-radius:16px;overflow:hidden;background:var(--card);border:2px solid var(--line)}
.wiki-icon:hover .wiki-icon-art:not([class*="rarity-"]),.wiki-icon:focus-visible .wiki-icon-art:not([class*="rarity-"]){border-color:var(--acc)}
.wiki-icon-art img{width:100%;height:100%;object-fit:cover}
.wiki-icon-name{font-weight:600;font-size:.88rem;line-height:1.25}
.wiki-icon-sub{font-size:.75rem;color:var(--mut)}
/* Rarity colors: Common/Uncommon/Rare/Epic sampled from in-game labels (most frequent solid glyph pixels). Higher tiers from official Forge Wiki .ep-tag-rarity-* CSS on item pages. */
.rarity-common{--rarity:#757575;--rarity-glow:rgba(117,117,117,.45)}
.rarity-uncommon{--rarity:#6ad538;--rarity-glow:rgba(106,213,56,.45)}
.rarity-rare{--rarity:#41aafd;--rarity-glow:rgba(65,170,253,.45)}
.rarity-epic{--rarity:#b822fe;--rarity-glow:rgba(184,34,254,.45)}
.rarity-legendary{--rarity:#ffcc00;--rarity-glow:rgba(255,204,0,.4)}
.rarity-mythic,.rarity-mythical{--rarity:#ff8888;--rarity-glow:rgba(255,136,136,.4)}
.rarity-relic{--rarity:#ffee44;--rarity-glow:rgba(255,238,68,.4)}
.rarity-exotic,.rarity-divine{--rarity:#ddaaff;--rarity-glow:rgba(221,170,255,.4)}
span.rarity{font-weight:600;color:var(--rarity)}
.wiki-icon-art[class*="rarity-"]{border-color:var(--rarity);box-shadow:0 0 12px var(--rarity-glow)}
.wiki-icon:hover .wiki-icon-art[class*="rarity-"],.wiki-icon:focus-visible .wiki-icon-art[class*="rarity-"]{box-shadow:0 0 18px var(--rarity-glow)}
.wiki-art[class*="rarity-"] img{box-shadow:0 0 0 2px var(--rarity),0 0 22px var(--rarity-glow)}
.wiki-credit{margin-top:12px}
.wiki-sort th button{all:unset;cursor:pointer;font:inherit;font-weight:600;color:inherit;display:inline-flex;align-items:center;gap:4px}
.wiki-sort th button:after{content:"↕";font-size:.7em;color:var(--mut)}
.wiki-sort th button[aria-sort=ascending]:after{content:"↑";color:var(--acc)}
.wiki-sort th button[aria-sort=descending]:after{content:"↓";color:var(--acc)}
.wiki-cats{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;margin:16px 0 28px}
.wiki-cat{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;padding:18px 12px;min-height:96px;background:var(--card);border:1px solid var(--line);border-radius:var(--r);text-decoration:none;color:var(--txt);text-align:center;font-weight:600}
a.wiki-cat:hover,a.wiki-cat:focus-visible{border-color:var(--acc);color:var(--acc);transform:translateY(-2px)}
.wiki-cat.is-soon{opacity:.55;cursor:default;font-weight:600}
.wiki-cat small{display:block;font-weight:600;color:var(--mut);font-size:.72rem;letter-spacing:0}
@media(min-width:640px){
.wiki-icons{grid-template-columns:repeat(4,1fr)}
.wiki-icons-lg{grid-template-columns:repeat(5,1fr)}
.wiki-cats{grid-template-columns:repeat(3,1fr)}
}
@media(min-width:900px){
.wiki-item{display:grid;grid-template-columns:minmax(0,1fr) 300px;grid-template-areas:"head box" "main box";gap:8px 28px;align-items:start}
.wiki-head{grid-area:head;order:0}
.wiki-main{grid-area:main;order:0}
.wiki-infobox{grid-area:box;order:0;position:sticky;top:84px}
.wiki-infobox.wiki-infobox-unstick{position:static;top:auto}
.wiki-art.fisch-rod-art figcaption{white-space:nowrap}
.wiki-infobox .wiki-art:not(.fisch-rod-art) img{max-height:116px;width:auto;max-width:100%;height:auto;aspect-ratio:auto;object-fit:contain;margin-inline:auto}
.wiki-cats{grid-template-columns:repeat(6,1fr)}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
"""
import templatelib as TL
import codecolor as CC
import homelib as HL
import codeshublib as CBL
import guideslib as GL
import gameslib as GML
import itemslib as IL
import itempageslib as IPL
import itemshublib as IH
import macrohublib as MH
CSS += TL.CSS_EXTRA
CSS += ".os-dis{color:#fbbf24;font-weight:600}"
CSS += HL.CSS
CSS += CBL.CSS
CSS += GL.CSS
CSS += GML.CSS
CSS += IL.CSS
CSS += IPL.CSS
CSS += IH.CSS
CSS += MH.CSS
import hubkit as HK
import gamesmenulib as GM
import eventsnavlib as EVN
CSS += GM.CSS
CSS += EVN.CSS
CSS += HK.CSS
import snipewikilib
CSS += snipewikilib.CSS
import obhbglib
CSS += obhbglib.CSS
CSS += ".sfa-fields{flex-wrap:wrap}.sfa-fields select{max-width:100%}.sfa-fields input{min-width:160px}.rodth img{object-fit:contain}.fw-loc{display:block;width:100%;max-width:480px;height:auto;border-radius:12px;border:1px solid var(--hl);margin:6px 0 10px}\n"
import halfpunchlib
CSS += halfpunchlib.CSS
import nightslib
CSS += nightslib.CSS
import rivalslib
CSS += rivalslib.CSS
import adoptmelib
CSS += adoptmelib.CSS
import area51lib
CSS += area51lib.CSS
CSS += ".fq-facts{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px;margin:12px 0;padding:0}.fq-facts div{background:var(--bg2);border:1px solid var(--line);border-radius:10px;padding:8px 10px}.fq-facts dt{font-size:.75rem;color:var(--mut);letter-spacing:0}.fq-facts dd{margin:2px 0 0;font-weight:600}.fq-figs{display:flex;flex-wrap:wrap;gap:12px;margin:10px 0 4px;align-items:flex-start}.fq-fig{margin:0;background:var(--bg2);border:1px solid var(--line);border-radius:12px;overflow:hidden;max-width:160px}.fq-fig.fq-wide{max-width:480px;flex:1 1 280px}.fq-fig img{width:100%;height:auto}.fq-fig figcaption{font-size:.8rem;color:var(--mut);padding:6px 8px}.fq-link{font-size:.82rem;font-weight:600;white-space:nowrap}.fq-links{columns:2 240px;padding-left:18px}.fq-links li{break-inside:avoid;margin:2px 0}.fq-links.fq-inline{columns:auto;display:block;padding:0;margin:4px 0 0;list-style:none}.fq-links.fq-inline li{display:inline;margin:0}.fq-links.fq-inline li:not(:last-child):after{content:' · ';color:var(--mut)}.fq-links.fq-inline .small{display:none}#rods-table td .fq-link{display:inline-block;margin-top:2px}"
CSS += "#craft-table .sfa-th{width:56px;height:56px;flex:none}#craft-table .sfa-nm{display:flex;min-width:0;flex-wrap:nowrap;align-items:center}#craft-table .sfa-nm a{min-width:0;white-space:normal}#craft-table th[scope=row]{white-space:normal}"
def minify_css(c):
    c = re.sub(r"/\*.*?\*/", "", c, flags=re.S); c = re.sub(r"\s+", " ", c)
    c = re.sub(r"\s*([{};,>])\s*", r"\1", c); c = re.sub(r";}", "}", c)
    return c.strip()

JS = r"""
(function(){
document.querySelectorAll('.yt[data-id]').forEach(function(box){var a=box.querySelector('a');if(!a)return;a.addEventListener('click',function(e){e.preventDefault();var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+box.dataset.id+'?autoplay=1&rel=0';f.title=box.dataset.title||'YouTube video';f.allow='accelerometer;autoplay;clipboard-write;encrypted-media;gyroscope;picture-in-picture';f.allowFullscreen=true;f.loading='lazy';box.innerHTML='';box.appendChild(f);});});
var input=document.getElementById('guide-search');if(!input)return;
var cards=[].slice.call(document.querySelectorAll('.card[data-search]'));var btns=[].slice.call(document.querySelectorAll('.filters button'));var empty=document.querySelector('.empty');var cat='all';
function run(){var q=input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);var shown=0;cards.forEach(function(c){var t=c.dataset.search;var ok=(cat==='all'||c.dataset.cat===cat)&&q.every(function(w){return t.indexOf(w)>-1});c.hidden=!ok;if(ok)shown++;});if(empty)empty.style.display=shown?'none':'block';}
btns.forEach(function(b){b.addEventListener('click',function(){cat=b.dataset.cat;btns.forEach(function(x){x.setAttribute('aria-pressed',x===b)});run();});});
var p=new URLSearchParams(location.search);if(p.get('q'))input.value=p.get('q');input.addEventListener('input',run);run();
})();
(function(){
var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var root=document.querySelector('.bg-fx');
if(!root)return;
if(reduce){root.parentNode&&root.parentNode.removeChild(root);return;}
var c=root.querySelector('canvas');
if(!c){c=document.createElement('canvas');root.appendChild(c);}
var ctx=c.getContext('2d',{alpha:true});
if(!ctx){root.parentNode&&root.parentNode.removeChild(root);return;}
var particles=[],running=false,raf=0,dpr=1,w=0,h=0,last=0;
function cap(){return window.innerWidth<640?25:60;}
function spawn(anywhere){
  var amber=Math.random()<0.55;
  return {x:Math.random()*w,y:anywhere?Math.random()*h:h+Math.random()*24,r:1+Math.random()*2,vx:(Math.random()-0.5)*8,vy:-(4+Math.random()*10),a:0.15+Math.random()*0.25,color:amber?'255,176,32':'230,238,245'};
}
function make(){var n=cap(),i;particles=[];for(i=0;i<n;i++)particles.push(spawn(true));}
function resize(){
  dpr=Math.min(window.devicePixelRatio||1,2);
  w=Math.max(1,window.innerWidth);h=Math.max(1,window.innerHeight);
  c.width=Math.floor(w*dpr);c.height=Math.floor(h*dpr);
  c.style.width=w+'px';c.style.height=h+'px';
  ctx.setTransform(dpr,0,0,dpr,0,0);
  if(particles.length!==cap())make();
}
function tick(ts){
  if(!running)return;
  var dt=last?Math.min(0.05,(ts-last)/1000):0.016,i,p;last=ts;
  ctx.clearRect(0,0,w,h);
  for(i=0;i<particles.length;i++){
    p=particles[i];
    p.vx+=(Math.random()-0.5)*2*dt;
    if(p.vx>10)p.vx=10;if(p.vx<-10)p.vx=-10;
    p.x+=p.vx*dt;p.y+=p.vy*dt;
    if(p.y+p.r<0){particles[i]=p=spawn(false);}
    if(p.x<-8)p.x=w+8;else if(p.x>w+8)p.x=-8;
    ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,Math.PI*2);
    ctx.fillStyle='rgba('+p.color+','+p.a+')';ctx.fill();
  }
  raf=requestAnimationFrame(tick);
}
function start(){if(running)return;running=true;last=0;raf=requestAnimationFrame(tick);}
function stop(){running=false;last=0;if(raf)cancelAnimationFrame(raf);}
window.addEventListener('resize',resize,{passive:true});
document.addEventListener('visibilitychange',function(){if(document.hidden)stop();else start();});
resize();start();
})();

(function(){
var tables=[].slice.call(document.querySelectorAll('table.wiki-sort'));
if(!tables.length)return;
function cellVal(cell){
  var s=((cell&& (cell.getAttribute('data-sort')||cell.textContent))||'').trim();
  var frac=s.match(/^1\/(\d+)$/);
  if(frac) return parseInt(frac[1],10);
  var num=s.replace(/[$,]/g,'');
  if(/^-?\d+(\.\d+)?x?$/.test(num)) return parseFloat(num);
  return s.toLowerCase();
}
function cmp(a,b){
  if(typeof a==='number' && typeof b==='number') return a-b;
  a=String(a); b=String(b);
  return a<b?-1:a>b?1:0;
}
tables.forEach(function(table){
  var heads=table.querySelectorAll('thead th');
  heads.forEach(function(th,idx){
    var btn=th.querySelector('button');
    if(!btn)return;
    btn.addEventListener('click',function(){
      var tbody=table.tBodies[0];
      var rows=[].slice.call(tbody.rows);
      var cur=btn.getAttribute('aria-sort');
      var dir=cur==='ascending'?'descending':'ascending';
      heads.forEach(function(h){var b=h.querySelector('button'); if(b)b.removeAttribute('aria-sort');});
      btn.setAttribute('aria-sort',dir);
      rows.sort(function(r1,r2){
        var v1=cellVal(r1.cells[idx]), v2=cellVal(r2.cells[idx]);
        var d=cmp(v1,v2);
        return dir==='ascending'?d:-d;
      });
      rows.forEach(function(r){tbody.appendChild(r);});
    });
  });
});
})();
"""""

JS += "\n" + TL.JS_EXTRA
JS += "\n" + GM.JS
JS += "\n" + EVN.JS

# Dropdown viewport clamp (Dec 20, 2026): on desktop the Games/Events panels are left-aligned to their own button;
# if a panel would run past the right edge of the viewport (narrower desktop widths), shift it left just enough,
# never past the left edge. Runs after open/close (class change), on resize, and when the Games filter changes height.
JS += r"""
(function(){
var dds=[].slice.call(document.querySelectorAll('.nav-dd'));if(!dds.length)return;
var desk=window.matchMedia?window.matchMedia('(min-width:900px)'):{matches:true};
function place(dd){var p=dd.querySelector('.gm-panel,.ev-panel');if(!p)return;p.style.left='';
 if(!desk.matches||!dd.classList.contains('is-open'))return;
 var vw=document.documentElement.clientWidth,m=16,r=p.getBoundingClientRect(),dx=0;
 if(r.right>vw-m)dx=(vw-m)-r.right;
 if(r.left+dx<m)dx=m-r.left;
 if(dx)p.style.left=Math.round(dx)+'px';}
function all(){dds.forEach(place);}
if(window.MutationObserver)dds.forEach(function(dd){new MutationObserver(function(){place(dd);}).observe(dd,{attributes:true,attributeFilter:['class']});});
dds.forEach(function(dd){dd.addEventListener('click',function(){setTimeout(function(){place(dd);},0);});dd.addEventListener('mouseenter',function(){setTimeout(function(){place(dd);},0);});});
window.addEventListener('resize',all);
})();
"""

JS += r"""
(function(){
function wikiFitInfobox(){
  var box=document.querySelector(".wiki-infobox");
  if(!box) return;
  if(!window.matchMedia("(min-width: 900px)").matches){
    box.classList.remove("wiki-infobox-unstick");
    return;
  }
  box.classList.remove("wiki-infobox-unstick");
  var top=parseFloat(getComputedStyle(box).top);
  if(isNaN(top)) top=84;
  var budget=window.innerHeight-top-16;
  if(box.offsetHeight>budget) box.classList.add("wiki-infobox-unstick");
}
var wikiFitT;
function wikiFitSoon(){ clearTimeout(wikiFitT); wikiFitT=setTimeout(wikiFitInfobox,100); }
if(document.readyState==="complete") wikiFitInfobox();
else window.addEventListener("load", wikiFitInfobox);
window.addEventListener("resize", wikiFitSoon);
})();
"""

JS += r"""
(function(){
function bindSubnav(wrap){
  var nav=wrap.querySelector(".hub-subnav");
  if(!nav) return;
  var prev=wrap.querySelector(".hub-subnav-btn.prev");
  var next=wrap.querySelector(".hub-subnav-btn.next");
  function sync(){
    var max=nav.scrollWidth-nav.clientWidth;
    wrap.classList.toggle("can-left", nav.scrollLeft>2);
    wrap.classList.toggle("can-right", max>2 && nav.scrollLeft<max-2);
  }
  function go(dir){ nav.scrollBy({left:dir*Math.max(180,nav.clientWidth*0.7),behavior:"smooth"}); }
  if(prev) prev.addEventListener("click",function(){go(-1);});
  if(next) next.addEventListener("click",function(){go(1);});
  nav.addEventListener("scroll",sync,{passive:true});
  window.addEventListener("resize",sync);
  var cur=nav.querySelector("[aria-current=page]");
  if(cur) cur.scrollIntoView({inline:"center",block:"nearest",behavior:"auto"});
  sync();
  requestAnimationFrame(function(){ if(cur) cur.scrollIntoView({inline:"center",block:"nearest",behavior:"auto"}); sync(); });
}
document.querySelectorAll(".hub-subnav-wrap").forEach(bindSubnav);
})();
"""
JS += "\n" + getattr(HL, "JS", "")
FAVICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-labelledby="t"><title id="t">Roblox Guides icon</title><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffc966"/><stop offset="1" stop-color="#e8890c"/></linearGradient></defs><rect width="64" height="64" rx="16" fill="url(#g)"/><g fill="#0a0f14"><path transform="translate(3.942 44.920) scale(0.019356 -0.019356)" d="M96 0V1490H738Q904 1490 1028.5 1429.5Q1153 1369 1222.5 1255.5Q1292 1142 1292 984Q1292 824 1221.0 714.0Q1150 604 1022.0 548.0Q894 492 724 492H340V806H642Q714 806 765.0 824.0Q816 842 843.0 881.0Q870 920 870 984Q870 1048 843.0 1088.0Q816 1128 765.0 1147.0Q714 1166 642 1166H500V0ZM902 0 538 684H968L1342 0Z"/><path transform="translate(29.747 44.920) scale(0.019356 -0.019356)" d="M800 -20Q583 -20 418.5 72.5Q254 165 162.0 336.0Q70 507 70 742Q70 988 168.5 1159.5Q267 1331 432.0 1420.5Q597 1510 798 1510Q930 1510 1043.5 1472.5Q1157 1435 1245.0 1366.0Q1333 1297 1386.5 1203.5Q1440 1110 1452 998H1044Q1035 1036 1014.5 1066.0Q994 1096 963.5 1116.5Q933 1137 893.5 1147.5Q854 1158 806 1158Q705 1158 633.0 1109.5Q561 1061 523.5 969.0Q486 877 486 748Q486 617 522.0 524.0Q558 431 628.5 381.5Q699 332 804 332Q896 332 957.5 359.0Q1019 386 1049.5 435.5Q1080 485 1080 552L1150 544H810V832H1470V626Q1470 422 1384.0 277.5Q1298 133 1146.5 56.5Q995 -20 800 -20Z"/></g></svg>"""
LOGO_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-labelledby="t"><title id="t">Roblox Guides</title><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffc966"/><stop offset="1" stop-color="#e8890c"/></linearGradient></defs><rect width="64" height="64" rx="16" fill="url(#g)"/><g fill="#0a0f14"><path transform="translate(4.824 44.085) scale(0.018503 -0.018503)" d="M96 0V1490H738Q904 1490 1028.5 1429.5Q1153 1369 1222.5 1255.5Q1292 1142 1292 984Q1292 824 1221.0 714.0Q1150 604 1022.0 548.0Q894 492 724 492H340V806H642Q714 806 765.0 824.0Q816 842 843.0 881.0Q870 920 870 984Q870 1048 843.0 1088.0Q816 1128 765.0 1147.0Q714 1166 642 1166H500V0ZM902 0 538 684H968L1342 0Z"/><path transform="translate(30.200 44.085) scale(0.018503 -0.018503)" d="M800 -20Q583 -20 418.5 72.5Q254 165 162.0 336.0Q70 507 70 742Q70 988 168.5 1159.5Q267 1331 432.0 1420.5Q597 1510 798 1510Q930 1510 1043.5 1472.5Q1157 1435 1245.0 1366.0Q1333 1297 1386.5 1203.5Q1440 1110 1452 998H1044Q1035 1036 1014.5 1066.0Q994 1096 963.5 1116.5Q933 1137 893.5 1147.5Q854 1158 806 1158Q705 1158 633.0 1109.5Q561 1061 523.5 969.0Q486 877 486 748Q486 617 522.0 524.0Q558 431 628.5 381.5Q699 332 804 332Q896 332 957.5 359.0Q1019 386 1049.5 435.5Q1080 485 1080 552L1150 544H810V832H1470V626Q1470 422 1384.0 277.5Q1298 133 1146.5 56.5Q995 -20 800 -20Z"/></g></svg>"""


def nav(active, prefix=""):
    before = [("index.html","Home"),("guides.html","Guides"),("tag-codes.html","Codes"),("roblox-items.html","Items")]
    after = [("tag-tips.html","Tips"),("tag-macro.html","Macro"),("about.html","About")]
    def item(h,t):
        return f'<li><a href="{h}"{" aria-current=\"page\"" if h==active else ""}>{t}</a></li>'
    # The Games dropdown is rendered from the game catalog at write() time (gamesmenulib.fill).
    games = f"<!--GM:{prefix}|{active}-->"
    # The Events dropdown (Daniel, Dec 18, 2026) is filled by eventsnavlib.fill in write().
    events = f"<!--EV:{prefix}|{active}-->"
    return "".join(item(h,t) for h,t in before) + games + events + "".join(item(h,t) for h,t in after)

def _asset_ver():
    import hashlib
    return hashlib.md5((minify_css(CSS)+JS+CBL.JS).encode()).hexdigest()[:8]

# AdSense program policy: no ads on non-content pages; Publisher Policies: no ads on dead-end (error) screens.
NO_ADS_PAGES = {"404.html", "privacy-policy.html", "terms.html", "disclaimer.html", "contact.html"}
# Daniel, Dec 14, 2026: keep the macro guides and the ExoPanda #1 badge, but load no AdSense on these macro pages.
NO_ADS_PAGES |= {s + ".html" for s in ("tag-macro", "best-roblox-macros", "fisch-exopanda-macro", "is-exopanda-safe", "fisch-macro", "bee-swarm-simulator-macro", "grow-a-garden-macro", "roblox-auto-clicker", "roblox-macros-windows-mac", "what-is-a-roblox-macro", "is-macroing-allowed-in-fisch", "the-forge-afk-farming")}
ADSENSE_TAG = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6703417075646187" crossorigin="anonymous"></script>'

def head(title, desc, path, og_type="website", image=None, image_alt=None, extra_ld=None, prefix="", robots="index,follow,max-image-preview:large"):
    url = BASE + ("" if path=="index.html" else path)
    image = image or BASE + "assets/og-default.png"
    image_alt = image_alt or "Fridge Roblox guides and codes hub"
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False, separators=(",",":"))}</script>' for x in (extra_ld or []))
    return f"""<!doctype html>
<html lang="en">
<head>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('consent', 'default', {{'ad_storage':'denied','ad_user_data':'denied','ad_personalization':'denied','analytics_storage':'denied','region':['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE','IS','LI','NO','GB','CH']}});
</script>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-54BMLPB9"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#ffb020">
<meta property="og:site_name" content="Roblox Guides">
<meta property="og:locale" content="en_US">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta property="og:image:alt" content="{esc(image_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{image}">
<meta name="twitter:image:alt" content="{esc(image_alt)}">
<link rel="icon" href="{prefix}assets/favicon.svg?v=rg3" type="image/svg+xml">
<link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png?v=rg3">
<link rel="icon" href="{prefix}favicon.ico?v=rg3" sizes="any">
<link rel="manifest" href="{prefix}site.webmanifest">
<link rel="preconnect" href="https://i.ytimg.com">
<link rel="stylesheet" href="{prefix}assets/style.min.css?v={_asset_ver()}">
<script src="{prefix}assets/site.js?v={_asset_ver()}" defer></script>
{"" if path in NO_ADS_PAGES else ADSENSE_TAG}
{lds}
</head>
<body>
<div class="bg-fx" aria-hidden="true"><canvas></canvas></div>
<a class="skip" href="#content">Skip to content</a>
"""

def header(active, prefix=""):
    n = nav(active, prefix)
    if prefix: n = re.sub(r'href="', f'href="{prefix}', n)
    return f"""<header class="top"><div class="wrap bar">
<a class="brand" href="{prefix}index.html" aria-label="Roblox Guides home"><img src="{prefix}assets/logo.svg?v=rg3" width="34" height="34" alt=""><span><b>Roblox</b> Guides</span></a>
<nav class="main" aria-label="Main"><ul>{n}</ul></nav>
<form class="hs" action="{prefix}guides.html" method="get" role="search"><label class="skip" for="hs-q">Search guides</label><input id="hs-q" name="q" type="search" placeholder="Search guides…" autocomplete="off"></form>
</div></header>
<main id="content">
"""

def footer(prefix="", post_main=""):
    latest = "".join(f'<li><a href="{prefix}{g["slug"]}.html">{esc(g["h1"].split(":")[0])}</a></li>' for g in guides[:5])
    cats = "".join(f'<li><a href="{prefix}{v[0]}">{v[1]}</a></li>' for v in CATS.values() if v[0] not in ("tag-events.html", "tag-tips.html"))
    cats += f'<li><a href="{prefix}roblox-fisch.html">Fisch wiki</a></li><li><a href="{prefix}roblox-the-forge.html">The Forge wiki</a></li>'
    _pm = f'<div class="wrap post-main">{post_main}</div>\n' if post_main else ''
    return f"""</main>
{_pm}<footer class="site"><div class="wrap cols">
<div><div class="foot-brand"><img src="{prefix}assets/logo.svg?v=rg3" width="28" height="28" alt=""><h2>Fridge</h2></div><p>Roblox codes, guides and event coverage from the Fridge YouTube channel. Guides are updated with new videos and re-checked for accuracy.</p><p><a class="btn yt-sub" href="{SUB}" rel="noopener" target="_blank">Subscribe on YouTube</a></p></div>
<div><h2>Latest guides</h2><ul>{latest}</ul></div>
<div><h2>Categories</h2><ul>{cats}<li><a href="{prefix}games.html">Games</a></li><li><a href="{prefix}about.html">About Fridge</a></li><li><a href="{prefix}sitemap.xml">Sitemap</a></li></ul></div>
</div><div class="wrap legal">
<p class="legal-nav"><a href="{prefix}about.html">About</a><a href="{prefix}contact.html">Contact</a><a href="{prefix}editorial-policy.html">Editorial policy</a><a href="{prefix}privacy-policy.html">Privacy Policy</a><a href="{prefix}terms.html">Terms of Use</a><a href="{prefix}disclaimer.html">Disclaimer</a><a href="{prefix}site-updates.html">Site updates</a></p>
<p class="small">Site email: {email_link()} · <a href="{prefix}site-updates.html">Site updates</a></p>
<p class="small disclosure">This site may show ads, including ads served by Google. Cookie and ad choices are in the <a href="{prefix}privacy-policy.html">Privacy Policy</a>.</p>
<p class="small">© 2026 Fridge (@Fridgetherealone). Not affiliated with Roblox Corporation or any game developer.</p>
</div></footer>
</body>
</html>
"""

def crumbs(items, page_path=None):
    # items: list of (name, path or None). Kept for callers; HTML + JSON-LD always include a URL.
    return bc_html(items), bc_ld(items, page_path)

def bc_ld(items, page_path=None):
    """Build a BreadcrumbList where every ListItem has position, name, and an absolute item URL."""
    els = []
    last = len(items) - 1
    for i, (n, p) in enumerate(items):
        if not p:
            if i == 0:
                p = "index.html"
            elif i == last and page_path:
                p = page_path
            elif page_path:
                p = page_path
            else:
                p = "index.html"
        els.append({"@type": "ListItem", "position": i + 1, "name": n, "item": page_url(p)})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": els}
def bc_html(items):
    li=[]
    for i,(n,p) in enumerate(items):
        if i < len(items)-1:
            li.append(f'<li><a href="{p}">{esc(n)}</a></li>' if p else f'<li>{esc(n)}</li>')
        else: li.append(f'<li aria-current="page">{esc(n)}</li>')
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{"".join(li)}</ol></nav>'

def thumb(vid): return f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"
def g_img(g, absolute=False):
    if g.get("cover"): return (BASE if absolute else "") + g["cover"]
    if g["videos"]: return thumb(g["videos"][0][0])
    if g.get("shorts"): return thumb(g["shorts"][0][0])
    return (BASE if absolute else "") + f"assets/thumbs/{g['slug']}.png"
def g_img_alt(g):
    if g.get("image_alt"): return g["image_alt"]
    if g["videos"]: return f"{g['game']} guide thumbnail: {g['videos'][0][1]}"
    if g.get("shorts"): return f"{g['game']} guide thumbnail from Fridge's Short: {g['shorts'][0][1]}"
    return f"Fridge guide cover image: {g['h1']}"
PLACEHOLDER = """<!-- YOUTUBE EMBED PLACEHOLDER: no matching Fridge video yet.
     When a video exists, add ("VIDEO_ID", "Video title") to this guide's videos=[...] list in _build/g/
     and replace {VIDEO_PLACEHOLDER} in the body with {VIDEO0}, then run python3 _build/build.py.
     Raw HTML alternative: copy any <div class="yt" data-id="VIDEO_ID_HERE"> block from another guide. -->
<!-- /YOUTUBE EMBED PLACEHOLDER -->"""

SHORT_PLACEHOLDER = """<!-- YOUTUBE SHORTS EMBED SLOT (9:16): no matching Fridge Short yet.
     When the Short is live, replace the inner <div class="short-ph"> with:
     <iframe src="https://www.youtube-nocookie.com/embed/SHORT_ID_HERE" title="Fridge YouTube Short" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
     (SHORT_ID_HERE = the 11-character ID from youtube.com/shorts/SHORT_ID_HERE). -->
<!-- Short placeholder hidden until a real Short ID is added to this guide. -->
<!-- /YOUTUBE SHORTS EMBED SLOT -->"""

def _card_mod(g):
    return g_mod(g) if "g_mod" in globals() else max(TODAY, g["date"])
def card(g, lvl="h3", excerpt=False, updated=False, extra=None, show_desc=True):
    cat = g["cat"]
    # Search index for the on-page filter: title, H1, game and category only. Keyword lists were
    # dropped from the markup in the Dec 3, 2026 spam-policy audit (no hidden keyword blocks).
    search = " ".join([g["title"], g["h1"], g["game"], cat]).lower()
    return f"""<article class="card" data-cat="{cat}" data-search="{esc(search)}">
<a class="thumb" href="{g['slug']}.html" tabindex="-1" aria-hidden="true"><img src="{g_img(g)}" alt="{esc(g_img_alt(g))}" loading="lazy" width="480" height="270"></a>
<div class="bd"><div class="meta"><a class="tag" href="{CATS[cat][0]}">{cat}</a>{(f'<span>Updated <time datetime="{_card_mod(g)}">{human(_card_mod(g))}</time></span>') if updated else f'<time datetime="{g["date"]}">{human(g["date"])}</time>'}<span class="rt">{TL.read_time(g)} min read</span></div>
{(f'<div class="flag">{esc(extra)}</div>') if extra else ''}<{lvl}><a href="{g['slug']}.html">{esc(g['h1'])}</a></{lvl}>
{f'<p{" class=\"excerpt\"" if excerpt else ""}>{esc(TL.excerpt(g) if excerpt else g["desc"])}</p>' if show_desc else ''}<a class="more" href="{g['slug']}.html" aria-label="Read: {esc(g['h1'])}">Read guide →</a></div></article>"""

def video_embed(vid, title, game, poster=None):
    src = poster or thumb(vid)
    # 16:9 posters (local maxres) use 480x270; YouTube hqdefault is 4:3 480x360
    wh = (480, 270) if poster else (480, 360)
    return f"""<!-- YOUTUBE EMBED: Fridge video "{esc(title)}" (ID {vid}).
     To swap in a different video, replace the 11-character ID in ALL THREE places below
     (data-id, the watch?v= link and the thumbnail URL). Placeholder for a new video: VIDEO_ID_HERE -->
<div class="yt" data-id="{vid}" data-title="{esc(title)}">
<a href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noopener" aria-label="Play video: {esc(title)}"><img src="{src}" alt="Fridge YouTube video thumbnail: {esc(title)} ({esc(game)})" loading="lazy" width="{wh[0]}" height="{wh[1]}"><span class="yt-play" aria-hidden="true"></span></a>
</div>
<!-- /YOUTUBE EMBED -->"""

def short_embed(vid, title, date=None):
    d = f" · {human(date)}" if date else ""
    return f"""<!-- YOUTUBE SHORT EMBED (vertical 9:16): Fridge Short "{esc(title)}" (ID {vid}). To swap it, replace the ID in the iframe src and the link. -->
<figure class="short-slot"><iframe src="https://www.youtube-nocookie.com/embed/{vid}?rel=0" title="Fridge YouTube Short: {esc(title)}" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe><figcaption class="small"><a href="https://www.youtube.com/shorts/{vid}" rel="noopener" target="_blank">{esc(title)}</a>{d}</figcaption></figure>"""

# Outbound promo/download links. Not affiliate links today, so rel="nofollow"; if an
# affiliate or referral URL, list its host in AFFILIATE_HOSTS to get rel="sponsored nofollow".
PROMO_HOSTS = ("exopanda.com",)
import macrolib as _ML
AFFILIATE_HOSTS = ("exopanda.com",) if _ML.EXO_CTA_IS_AFFILIATE else ()   # follows the CTA switch in macrolib.py
def _promo_rel(m):
    tag = m.group(0)
    host = m.group(2).lower()
    want = ["sponsored", "nofollow"] if any(host.endswith(h) for h in AFFILIATE_HOSTS) else ["nofollow"]
    r = re.search(r'\srel="([^"]*)"', tag)
    if r:
        vals = r.group(1).split()
        vals = [v for v in want if v not in vals] + vals
        return tag[:r.start()] + f' rel="{" ".join(vals)}"' + tag[r.end():]
    return tag[:-1] + f' rel="{" ".join(want + ["noopener"])}">'
_GM_PENDING = []
WRITTEN = []
# ---------- crawl hygiene (applied to every HTML page in write) ----------
# 1) /index.html answers with a 301 to / (nginx.conf), so internal links point straight at the root instead of
#    sending crawlers through a redirect on every page ("./" also works when SITE_BASE is a subfolder).
# 2) JSON-LD and Open Graph dates that are a bare YYYY-MM-DD get an explicit America/New_York offset, so every
#    datePublished/dateModified carries a timezone (Google reads bare dates ambiguously).
from zoneinfo import ZoneInfo as _ZI
from datetime import datetime as _DT
_NY = _ZI("America/New_York")
def _ny_midnight(d):
    t = _DT.strptime(d, "%Y-%m-%d").replace(tzinfo=_NY)
    o = t.strftime("%z"); return d + "T00:00:00" + o[:3] + ":" + o[3:]
def _crawl_hygiene(s):
    s = re.sub(r'href="(/?)index\.html(?=[#?"])', lambda m: 'href="' + (m.group(1) or "./"), s)
    s = re.sub(r'("date(?:Modified|Published)":\s*")(\d{4}-\d{2}-\d{2})(")', lambda m: m.group(1) + _ny_midnight(m.group(2)) + m.group(3), s)
    s = re.sub(r'(<meta property="article:(?:modified|published)_time" content=")(\d{4}-\d{2}-\d{2})(")', lambda m: m.group(1) + _ny_midnight(m.group(2)) + m.group(3), s)
    return s
_MERGED = {}
def merged_urls():
    """Old one-page-per-item URLs (Adopt Me pets, RIVALS weapons) that now live as sections of their parent page."""
    if not _MERGED:
        import adoptmelib as _am, rivalslib as _rv
        for x in _am.PL() + _rv.W():
            _MERGED[x["old"]] = x["path"]
    return _MERGED

_MERGED_RE = re.compile(r'(?<![\w/-])((?:adopt-me|rivals)-[a-z0-9-]+\.html)')

def write(path, s):
    if path.endswith(".html") or path == "llms.txt":
        mu = merged_urls()
        s = _MERGED_RE.sub(lambda m: mu.get(m.group(1), m.group(1)), s)
        s = re.sub(r'(https://[a-z.]+/)((?:adopt-me|rivals)-[a-z0-9-]+\.html)', lambda m: m.group(1) + mu.get(m.group(2), m.group(2)), s)
    if path.endswith(".html"):
        s = EVN.fill(s)   # Events nav dropdown (eventsnavlib.py)
        if path not in WRITTEN: WRITTEN.append(path)
        if "_all_games" in globals():
            s = GM.fill(s, _all_games, GAME_HUB_NAMES, esc, OUT)
        elif "<!--GM:" in s:
            _GM_PENDING.append(path)   # filled right after the game catalog exists
        s = re.sub(r'<a\s[^>]*href="(https?://(?:www\.)?([a-z0-9.-]+))[^"]*"[^>]*>',
                   lambda m: _promo_rel(m) if any(m.group(2).lower().endswith(h) for h in PROMO_HOSTS + AFFILIATE_HOSTS) else m.group(0), s)
        s = _crawl_hygiene(s)
    if path == "llms.txt" and NOINDEX:
        # keep llms.txt in step with the sitemap: no links to pages the substance gate (or a builder) set to noindex
        s = "\n".join(l for l in s.split("\n") if not any(f"({BASE}{p})" in l for p in NOINDEX))
    with open(os.path.join(OUT, path), "w") as f: f.write(s)

ORG = {"@type":"Organization","@id":BASE+"#organization","name":"Roblox Guides","alternateName":"Fridge","url":BASE,"logo":BASE+"assets/icon-512.png","sameAs":[YT],"founder":{"@type":"Person","name":"Fridge","url":BASE+"about.html"}}
PERSON = {"@type":"Person","@id":BASE+"about.html#person","name":"Fridge","url":BASE+"about.html","jobTitle":"Roblox YouTube creator","sameAs":[YT],"worksFor":{"@id":BASE+"#organization"}}
WEBSITE = {"@type":"WebSite","@id":BASE+"#website","name":"Roblox Guides","url":BASE,"publisher":{"@id":BASE+"#organization"},"sameAs":[YT],
           "potentialAction":{"@type":"SearchAction","target":BASE+"guides.html?q={search_term_string}","query-input":"required name=search_term_string"}}

def site_ld():
    """Organization, WebSite and Person, included on every page."""
    return [{"@context":"https://schema.org", **WEBSITE},
            {"@context":"https://schema.org", **ORG},
            {"@context":"https://schema.org", **PERSON}]

# Pages written with robots="noindex,follow" stay reachable for readers but are left out of the sitemap.
NOINDEX = set()
def page(path, title, desc, crumbs_items, body, active=None, og_type="website", image=None, image_alt=None, ld=None, robots=None, post_main=""):
    body = CC.colorize(body)
    ld = site_ld() + (ld or []) + [bc_ld(crumbs_items, path)]
    if robots and "noindex" in robots:
        NOINDEX.add(path)
    return head(title, desc, path, og_type, image, image_alt, ld, robots=robots or "index,follow,max-image-preview:large") + header(active or path) + body.replace("{CRUMBS}", bc_html(crumbs_items)) + footer(post_main=post_main)

# working-code counts per codes page (from each page's verified table); None = game has no code system
CODE_COUNTS = {"steal-an-egg-codes":None,"blox-fruits-codes":24,"rivals-codes":8,"99-nights-in-the-forest-codes":3,"jujutsu-shenanigans-codes":2,
 "murder-mystery-2-codes":0,"adopt-me-codes":0,"brookhaven-codes":None,"throw-food-for-animals-codes":None,"break-and-steal-an-egg-codes":None,
 "anime-adventures-codes":10,"forsaken-codes":None,"dandys-world-codes":2,"fisch-codes":5,"survive-your-ideas-codes":4,"fish-it-codes":5,
 "violence-district-codes":None,"dont-splash-codes":2,"steal-a-brainrot-codes":0,"catalog-avatar-creator-codes":0,"the-strongest-battlegrounds-codes":None,
 "anime-dice-codes":27,"huzz-valley-codes":12}
def codes_table():
    for x in guides:
        if "code_count" in x: CODE_COUNTS[x["slug"]] = x["code_count"]
    rows=[]
    for x in sorted([x for x in guides if x["cat"]=="Codes" and x["slug"] in CODE_COUNTS], key=lambda x:(CODE_COUNTS[x["slug"]] is None, -(CODE_COUNTS[x["slug"]] or 0), x["game"].lower())):
        c=CODE_COUNTS[x["slug"]]
        cnt = ('<span class="status-off">No code system</span>' if c is None else (f'<span class="status-on">{c} working</span>' if c else '<span class="status-off">0 confirmed right now</span>'))
        rows.append(f'<tr><td>{esc(x["game"])}</td><td>{cnt}</td><td><a href="{x["slug"]}.html">{esc(x["game"])} codes</a></td></tr>')
    return '<div class="table-wrap"><table><caption>Every Fridge codes page, sorted by working codes (checked '+CODES_CHECKED_HUMAN+')</caption><thead><tr><th scope="col">Game</th><th scope="col">Working codes</th><th scope="col">Page</th></tr></thead><tbody>'+"".join(rows)+'</tbody></table></div>'
report = []
# ---------- popular guides (from Google Analytics views, last 28 days to December 2, 2026) ----------
# Ordered by views. The Forge ores list is a wiki page, so it is linked as text next to the cards.
POPULAR = ["unlock-fps-roblox","the-forge-armor-guide","blox-fruits-codes","murder-mystery-2-codes",
           "equip-multiple-accessories-roblox","the-forge-races-guide","roblox-shaders","fisch-macro"]
POPULAR = [x for x in POPULAR if x in BY]
POP_EXTRA = [("the-forge-ores.html","The Forge Ores: Stats and Locations")]
def popular_cards(exclude=(), lvl="h3", strip_search=False, only=None):
    out = []
    for slug in POPULAR:
        if slug in exclude or (only and not only(BY[slug])):
            continue
        c = card(BY[slug], lvl)
        if strip_search:
            c = c.replace(' data-search="', ' data-pop-search="', 1)
        out.append(c)
    return "".join(out)
def popular_links(exclude=()):
    items = [(BY[x]["slug"]+".html", BY[x]["h1"].split(":")[0]) for x in POPULAR if x not in exclude] + list(POP_EXTRA)
    return "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for u,t in items)

# ---------- guide pages ----------
import experiencelib as XP
for g in guides:
    body = g["body"]
    if XP.has(g["slug"]):
        # Fridge's own experience from his videos, placed before the closing sections of the guide body
        body = body + "\n" + XP.section(g["slug"], [v[0] for v in g["videos"]], video_embed, g["game"])
    for i,v in enumerate(g["videos"]):
        body = body.replace("{VIDEO%d}"%i, video_embed(v[0],v[1],g["game"], poster=(g["cover"] if i==0 and g.get("cover") else None)))
    sh = g.get("shorts", [])
    for i,v in enumerate(sh):
        body = body.replace("{SHORT%d}"%i, short_embed(v[0],v[1],v[2] if len(v)>2 else None))
    if "{SHORTS}" in body:
        body = body.replace("{SHORTS}", '<div class="shorts-grid">' + "".join(short_embed(v[0],v[1],v[2] if len(v)>2 else None) for v in sh) + '</div>')
    body = body.replace("{VIDEO_PLACEHOLDER}", PLACEHOLDER)
    body = body.replace("{SHORT_PLACEHOLDER}", SHORT_PLACEHOLDER)
    if "{CODES_TABLE}" in body: body = body.replace("{CODES_TABLE}", codes_table())
    if g.get("chapters") and (g["videos"] or g.get("shorts")):
        ch = "".join(f'<li><span class="ts">{esc(ts)}</span> <a href="#{an}">{esc(t)}</a></li>' for ts,t,an in g["chapters"])
        body = body.replace("{CHAPTERS}", f"""<!-- VIDEO CHAPTERS: suggested YouTube chapter timestamps for the matching Fridge video. Each chapter maps to the linked section below; paste them into the video description as "0:00 Title" lines. -->
<section class="chapters" aria-labelledby="chap-h"><h2 id="chap-h">Video Chapters</h2><p class="small">Segments of the Fridge video on this page. Each one jumps to the section it covers, so you can read along or skip ahead.</p><ol>{ch}</ol></section>""")
    body = body.replace("{CHAPTERS}", "")
    h2s = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    toc = "".join(f'<li><a href="#{i}">{re.sub("<[^>]+>","",t)}</a></li>' for i,t in h2s) + '<li><a href="#faq">FAQ</a></li>'
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q,a in g["faq"])
    rel = TL.related_list(g, guides, BY, 6)
    sources_html = ""
    if g.get("sources"):
        sources_html = '<section class="side-box" aria-labelledby="src-h" style="margin-top:28px"><h2 id="src-h" style="margin-top:0">Sources</h2><ul>' + "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{esc(n)}</a></li>' for n,u in g["sources"]) + '</ul></section>'
    rel_html = "".join(card(r, show_desc=False) for r in rel)
    body_out = TL.insert_after_lead(SHOTS.insert(g["slug"], body), TL.takeaways_html(g) + TL.inline_toc(h2s))
    catp, catn, _ = CATS[g["cat"]]
    items = [("Home","index.html"),(catn,catp),(g["h1"].split(":")[0], g["slug"]+".html")]
    url = BASE + g["slug"] + ".html"
    vids_ld = [{"@type":"VideoObject","name":v[1],"embedUrl":f"https://www.youtube.com/embed/{v[0]}","contentUrl":f"https://www.youtube.com/watch?v={v[0]}","thumbnailUrl":(g_img(g, True) if i==0 and g.get("cover") else thumb(v[0])),"uploadDate":iso_upload_date((v[2] if len(v)>2 else g["date"]), v[0]),"description":f"Fridge's Roblox video: {v[1]}"} for i,v in enumerate(g["videos"]) if len(v)<3 or v[2]] + \
              [{"@type":"VideoObject","name":v[1],"embedUrl":f"https://www.youtube.com/embed/{v[0]}","contentUrl":f"https://www.youtube.com/shorts/{v[0]}","thumbnailUrl":thumb(v[0]),"uploadDate":iso_upload_date(v[2], v[0]),"description":f"Fridge's Roblox YouTube Short: {v[1]}"} for v in g.get("shorts",[]) if len(v)>2 and v[2]]
    ld_post = {"@context":"https://schema.org","@type":g.get("ld_type") or "BlogPosting","headline":g["h1"],"description":g["desc"],"image":[g_img(g, True)] + SHOTS.image_urls(g["slug"], BASE),
      "datePublished":g["date"],"dateModified":g_mod(g),"author":PERSON,"publisher":ORG,"mainEntityOfPage":{"@type":"WebPage","@id":url},
      "articleSection":g["cat"],"keywords":", ".join([g["kw_primary"]]+g["kw_secondary"]),"about":{"@type":"VideoGame","name":g["game"],"gamePlatform":"Roblox"},
      **({} if not vids_ld else {"video":vids_ld})}
    ld_faq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in g["faq"]]}
    if g.get("published_tz"): ld_post["datePublished"] = g["published_tz"]
    if g.get("modified_tz"): ld_post["dateModified"] = g["modified_tz"]
    elif g.get("cat") == "Codes" and g.get("modified") == CODES_CHECKED: ld_post["dateModified"] = CODES_CHECKED + CODES_CHECKED_TIME  # codes pages rechecked today: date plus Eastern offset
    lds_extra = [ld_post, ld_faq]
    if g.get("howto"):
        hn, steps = g["howto"]
        lds_extra.append({"@context":"https://schema.org","@type":"HowTo","name":hn,"description":g["desc"],"image":g_img(g, True),
          "step":[{"@type":"HowToStep","position":i+1,"name":n,"text":t,"url":url+"#"+a} for i,(n,t,a) in enumerate(steps)]})
    content = f"""<div class="wrap">{{CRUMBS}}
<div class="layout">
<article class="post">
<header>
<a class="tag" href="{catp}">{g['cat']}</a>
<h1>{esc(g['h1'])}</h1>
<p class="updated">By <a href="about.html" rel="author">Fridge</a> · Published <time datetime="{g['date']}">{human(g['date'])}</time> · <span class="rt">{TL.read_time(g)} min read</span> · <strong>Last updated: <time datetime="{g_mod(g)}">{human(g_mod(g))}</time></strong></p>
</header>
{body_out}
{sources_html}
<section class="faq" id="faq" aria-labelledby="faq-h">
<h2 id="faq-h">{esc(g['game'])} FAQ</h2>
{faq_html}
</section>

</article>
<aside>
<nav class="toc" aria-label="Table of contents"><strong>On this page</strong><ol>{toc}</ol></nav>
<div class="side-box"><strong>More {esc(g['cat'])}</strong><ul>{''.join(f'<li><a href="{x["slug"]}.html">{esc(x["h1"].split(":")[0])}</a></li>' for x in guides if x["cat"]==g["cat"] and x is not g)}</ul><a href="{catp}">See all {g['cat'].lower()} →</a></div>
<div class="side-box" style="margin-top:16px"><strong>Popular guides</strong><ul>{popular_links(exclude=(g["slug"],))}</ul><a href="guides.html">All guides →</a></div>
</aside>
</div>
<section class="related" aria-labelledby="rel-h"><div class="sec-h"><h2 id="rel-h">Related Guides</h2><a href="guides.html">All guides →</a></div><div class="grid">{rel_html}</div></section>
</div>"""
    _post_main = f'''<p class="callout">Found this helpful? <a class="yt-sub" href="{SUB}" rel="noopener" target="_blank">Subscribe to Fridge on YouTube</a> for new {esc(g['game'])} videos. {"This guide is updated with every new upload." if (g["videos"] or g.get("shorts")) else "This guide is re-checked against official Roblox sources when things change."}</p>\n{TL.AUTHOR_BOX}'''
    write(g["slug"]+".html", page(g["slug"]+".html", g["title"], g["desc"], items, content, active="guides.html", og_type="article",
        image=g_img(g, True), image_alt=g_img_alt(g), ld=lds_extra, robots=g.get("robots"), post_main=_post_main))
    # stats
    text = re.sub(r"<!--.*?-->", " ", body, flags=re.S); text = re.sub(r"<[^>]+>", " ", text)
    fq = " ".join(q+" "+a for q,a in g["faq"])
    words = re.findall(r"[\w'+.&-]+", html.unescape(text+" "+fq).lower())
    full = " ".join(words)
    kw = g["kw_primary"].lower()
    occ = full.count(kw)
    first100 = " ".join(re.findall(r"[\w'+.&-]+", html.unescape(re.sub(r"<[^>]+>"," ",body)).lower())[:100])
    links = len(re.findall(r'<a href="[a-z0-9-]+\.html">', body))
    report.append(dict(slug=g["slug"], title_len=len(g["title"]), desc_len=len(g["desc"]), words=len(words), kw=kw, occ=occ,
        density=round(100*occ*len(kw.split())/len(words),2), kw_first100=kw in first100, body_links=links, h1=g["h1"], title=g["title"], sec=g["kw_secondary"]))

TRENDING = HL.TRENDING_CARDS + HL.TRENDING_MORE   # shared with the guides hub "Trending" block

# (guides.html is built by guideslib.py once the game catalog exists, see the "guides library" block further down)

# ---------- tag pages ----------
TAGMETA = {
 "Codes": ("Roblox Codes by Game: Every Codes Page | Fridge", "Browse every Roblox codes page on Fridge by game, from Anime Dice and Huzz Valley to Blox Fruits. Each code is checked against two sources. Pick a game now."),
 "Guides": ("Roblox Game Guides & Walkthroughs | Fridge", "Step-by-step Roblox guides from Fridge: how to play Scrooms, every Scrooms statue, and all 9 Monkey Escape shards. Pick a walkthrough and start now."),
 "Events": ("Roblox Event Guides 2026 – Hollow & Christmas Leak | Fridge", "Roblox event guides for 2026: the Slippers Christmas leak, the Hollow recap, and Steal an Egg Halloween Dimension guides. See what is confirmed."),
 "Tips": ("Roblox Tips: Speed, XP & Racing Tricks | Fridge", "Quick Roblox tips from Fridge: how to get speed in Steal an Egg, level up fast in Scrooms, and win every race. Use these tricks to progress faster today."),
 "Macro": ("Roblox Macro Guides: Top Pick and Every Page | Fridge", "Our #1 Roblox macro pick, ExoPanda, plus every Fridge macro guide: Fisch setup, Fisch rules, auto clickers and download checks. Browse the guides now."),
}
for k,(p,n,intro) in CATS.items():
    if k in ("Codes", "Macro", "Guides", "Events", "Tips"):
        continue   # Events is the Roblox Events hub written by eventshublib.py below   # Codes and Macro are written after the game catalog exists; Guides is guides.html (guides library block)
    gs = [g for g in guides if g["cat"]==k]
    t, d = TAGMETA[k]
    ld = [{"@context":"https://schema.org","@type":"CollectionPage","name":n,"description":d,"url":BASE+p,"mainEntity":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"url":BASE+g["slug"]+".html","name":g["h1"]} for i,g in enumerate(gs)]}}]
    others = " · ".join(f'<a href="{v[0]}">{v[1]}</a>' for kk,v in CATS.items() if kk!=k)
    extra = ""
    b = f"""<div class="wrap">{{CRUMBS}}
<h1>{n} by Fridge</h1>
<p class="updated">By <a href="about.html" rel="author">Fridge</a> · <strong>Last updated: <time datetime="{max([TODAY]+[g_mod(x) for x in gs])}">{human(max([TODAY]+[g_mod(x) for x in gs]))}</time></strong> · {len(gs)} guides</p>
<p>{intro}</p>
{extra}
{(f'<section aria-labelledby="tp-h"><h2 id="tp-h">Most Popular {n}</h2><div class="grid">' + popular_cards(only=lambda x: x["cat"]==k) + '</div></section>') if any(BY[x]["cat"]==k for x in POPULAR) else ""}
<div class="side-box" style="margin:18px 0"><strong>Popular across the site</strong><ul>{popular_links(exclude=[x for x in POPULAR if BY[x]["cat"]==k])}</ul></div>
<h2 id="all-h">All {n}</h2>
<div class="grid">{"".join(card(g,"h2") for g in gs)}</div>
<p style="margin-top:28px">More categories: {others} · <a href="guides.html">All guides</a></p>
</div>"""
    write(p, page(p, t, d, [("Home","index.html"),(n,p)], b, active=p, ld=ld))

# ---------- Roblox Events hub (eventshublib.py; Daniel, December 18, 2026) ----------
import eventshublib as EH
CSS += EH.CSS
CSS += EH.GIFT_CSS
JS += "\n" + EH.GIFT_JS
_eh_p = CATS["Events"][0]
write(_eh_p, page(_eh_p, EH.TITLE, EH.DESC, [("Home","index.html"),(EH.H1,_eh_p)], EH.body(esc), active=_eh_p, ld=EH.ld(BASE),
                 image=BASE+"assets/thumbs/roblox-giftsplosion-2026.webp",
                 image_alt="Official Roblox Giftsplosion 2026 artwork showing avatars and a white cat peeking over a festive green striped ledge beneath the Giftsplosion logo."))

# ---------- Roblox Tips hub (tipshublib.py; noindex nav cleanup, December 19, 2026) ----------
import tipshublib as TH
CSS += TH.CSS
_th_p = CATS["Tips"][0]
write(_th_p, page(_th_p, TH.TITLE, TH.DESC, [("Home","index.html"),(TH.H1,_th_p)], TH.body(esc), active=_th_p, ld=TH.ld(BASE)))

# Lightweight redirect so old /tag-the-forge.html links do not 404. Excluded from the sitemap.
write("tag-the-forge.html", f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Forge Guides moved | Fridge</title>
<meta name="description" content="This old Forge tag page moved to the Roblox Guides category, where every Forge walkthrough, quest guide and ore page is listed. Follow the link and browse them.">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="{BASE}guides.html">
<meta http-equiv="refresh" content="0;url=guides.html">
</head>
<body>
<p>The Forge guides now live in the <a href="guides.html">Roblox Guides library</a>. The Forge codes are under <a href="tag-codes.html">Roblox Codes</a> and in the <a href="roblox-codes-november-2026.html">codes hub</a>.</p>
</body>
</html>
""")

# ---------- Games index ----------
# Attach a few platform-tagged pages to the game they actually cover.
GAME_PAGE_ALIASES = {
    "grow-a-garden-macro": "Grow a Garden",
    "fisch-macro": "Fisch",
    "bee-swarm-simulator-macro": "Bee Swarm Simulator",
}
# The Forge is pinned first on the icon grid; remaining titles follow this
# coverage-first order, then the rest alphabetically.
GAME_ORDER = [
    "Half Punch",
    "One Block Horrors But Gun",
    "The Forge",
    "Fisch",
    "RIVALS",
    "Adopt Me!",
    "Snipe For Animals",
    "Anime Crusaders X",
    "Sol's RNG",
    "Steal an Egg",
    "Scrooms",
    "Anime Dice",
    "The Hollow",
    "+1 Speed Monkey Escape",
    "99 Nights in the Forest",
    "Throw Food For Animals",
]
# Games with a full hub page. Add a name here (and its hub path in GAME_HUBS) and it leads the header menu and games.html automatically.
GAME_HUB_NAMES = ("Road to Area 51", "Adopt Me!", "RIVALS", "99 Nights in the Forest", "Half Punch", "One Block Horrors But Gun", "The Forge", "Fisch", "Snipe For Animals")
GAME_HUBS = {
    "Half Punch": "roblox-half-punch.html",
    "One Block Horrors But Gun": "roblox-one-block-horrors-but-gun.html",
    "The Forge": "roblox-the-forge.html",
    "Fisch": "roblox-fisch.html",
    "Snipe For Animals": "roblox-snipe-for-animals.html",
    "Anime Crusaders X": "anime-crusaders-x-codes.html",
    "Sol's RNG": "sols-rng-ado-event-guide.html",
    "Steal an Egg": "steal-an-egg-codes.html",
    "Scrooms": "scrooms-beginners-guide.html",
    "Anime Dice": "anime-dice-codes.html",
    "The Hollow": "roblox-hollow-event-guide.html",
    "+1 Speed Monkey Escape": "monkey-escape-sunken-shards.html",
    "99 Nights in the Forest": nightslib.HUB,
    "RIVALS": rivalslib.HUB,
    "Adopt Me!": adoptmelib.HUB,
    "Road to Area 51": area51lib.HUB,
    "Throw Food For Animals": "throw-food-for-animals-codes.html",
}
_GAME_ICON_COLORS = ("#ffb020","#e8890c","#5b8def","#3dbe8c","#e36b6b","#b07cff","#f08ab8","#4ecdc4")

def _game_name_for(g):
    return GAME_PAGE_ALIASES.get(g["slug"], g["game"])

def _game_initials(name):
    words = re.findall(r"[A-Za-z0-9]+", name.replace("'", ""))
    small = {"the", "a", "an", "and", "of", "in", "for"}
    main = [w for w in words if w.lower() not in small] or words
    if len(main) == 1:
        if words and words[0].lower() in small:
            return (words[0][0] + main[0][0]).upper()
        w = main[0]
        return (w if w.isdigit() else w[:2]).upper()
    parts = []
    if words and words[0].lower() == "the" and len(main) >= 2:
        parts.append("T")
    for w in main:
        parts.append(w if w.isdigit() else w[0].upper())
        if sum(len(p) for p in parts) >= 3 and len(parts) >= 2:
            break
    return "".join(parts)[:4]

def _game_icon_color(name):
    return _GAME_ICON_COLORS[sum(map(ord, name)) % len(_GAME_ICON_COLORS)]

def _pick_hub(name, pages):
    if name in GAME_HUBS:
        return GAME_HUBS[name]
    for g in pages:
        if "beginners" in g["slug"]:
            return g["slug"] + ".html"
    for g in pages:
        if g["cat"] not in ("Codes", "Macro") and g["slug"].endswith("-guide"):
            return g["slug"] + ".html"
    for g in pages:
        if g["cat"] == "Codes":
            return g["slug"] + ".html"
    return pages[0]["slug"] + ".html"

def _yt_icon(vid):
    # mqdefault is 16:9, so a center square crop avoids hqdefault letterbox bars.
    return f"https://i.ytimg.com/vi/{vid}/mqdefault.jpg"

def _is_generated_cover(g, rel):
    # 16:9 typography covers crop badly as square icons; skip them.
    slug_png = f"assets/thumbs/{g['slug']}.png"
    cover = (g.get("cover") or "").lstrip("/")
    return rel == slug_png or cover.endswith(f"thumbs/{g['slug']}.png")

def _game_image(pages, hub_path):
    # Prefer a real video thumb (crops cleanly to a square icon). Skip the
    # auto-generated 16:9 title cards; those become initials fallbacks.
    hub_slug = hub_path.replace(".html", "")
    ordered = [g for g in pages if g["slug"] == hub_slug] + [g for g in pages if g["slug"] != hub_slug]
    for g in ordered:
        if g.get("videos"):
            return _yt_icon(g["videos"][0][0]), g_img_alt(g)
        if g.get("shorts"):
            return _yt_icon(g["shorts"][0][0]), g_img_alt(g)
    for g in ordered:
        if g.get("cover"):
            rel = g["cover"].lstrip("/")
            if not _is_generated_cover(g, rel) and os.path.exists(os.path.join(OUT, rel)):
                return rel, g_img_alt(g)
        for ext in (".png", ".webp"):
            rel = f"assets/thumbs/{g['slug']}{ext}"
            if os.path.exists(os.path.join(OUT, rel)) and not _is_generated_cover(g, rel):
                return rel, g_img_alt(g)
    return None, None


GAME_ICONS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "game_icons.json")

def _file_ver(rel):
    import hashlib
    fp = os.path.join(OUT, rel)
    try:
        return rel + "?v=" + hashlib.md5(open(fp, "rb").read()).hexdigest()[:8]
    except OSError:
        return rel

def _load_game_icons():
    try:
        with open(GAME_ICONS_PATH, encoding="utf-8") as f:
            data = json.load(f)
        return {g["name"]: g for g in data.get("games") or []}
    except OSError:
        return {}

def _build_game_catalog():
    by = {}
    for g in guides:
        name = _game_name_for(g)
        if name == "Roblox":
            continue
        by.setdefault(name, []).append(g)
    official = _load_game_icons()
    catalog = []
    for name, pages in by.items():
        pages = sorted(pages, key=lambda x: (0 if x["cat"] != "Codes" else 1, x.get("date", ""), x["slug"]))
        hub = _pick_hub(name, pages)
        rec = official.get(name) or {}
        rel = rec.get("icon")
        if rel and os.path.exists(os.path.join(OUT, rel)):
            img, img_alt = _file_ver(rel), f"{name} official Roblox game icon"
        else:
            img, img_alt = None, f"{name} icon"
        catalog.append({
            "name": name,
            "hub": hub,
            "img": img,
            "img_alt": img_alt or f"{name} icon",
            "initials": _game_initials(name),
            "count": len(pages),
            "kinds": sorted({("codes" if x["cat"] == "Codes" else "guides") for x in pages}),
            "color": _game_icon_color(name),
        })
    pin = {n: i for i, n in enumerate(GAME_ORDER)}
    catalog.sort(key=lambda x: (0, pin[x["name"]]) if x["name"] in pin else (1, x["name"].lower()))
    return catalog

def game_icon(item):
    name = esc(item["name"])
    if item["img"]:
        art = (
            f'<span class="game-icon-art">'
            f'<img src="{esc(item["img"])}" alt="" width="512" height="512" loading="lazy">'
            f"</span>"
        )
    else:
        art = (
            f'<span class="game-icon-art game-icon-ph" style="--ph:{item["color"]}" aria-hidden="true">'
            f'{esc(item["initials"])}</span>'
        )
    n = item.get("count", 0)
    meta = f'<small class="game-icon-meta">{n} page{"s" if n != 1 else ""}</small>' if n else ""
    return f'<a class="game-icon" href="{item["hub"]}" title="{name}">{art}<span class="game-icon-name">{name}</span>{meta}</a>'

_all_games = _build_game_catalog()
for _pp in _GM_PENDING:
    _fp = os.path.join(OUT, _pp)
    with open(_fp) as _f: _t = _f.read()
    with open(_fp, "w") as _f: _f.write(EVN.fill(GM.fill(_t, _all_games, GAME_HUB_NAMES, esc, OUT)))
_GM_PENDING.clear()
# ---------- index (homepage layout lives in homelib.py) ----------
_home_counts = dict(CODE_COUNTS)
codes_table()  # folds each codes module's code_count into CODE_COUNTS
_home_counts.update(CODE_COUNTS)
idx_ld = []   # filled after the page body is built (needs the FAQ and the trending list)
idx_body = HL.build_home(dict(esc=esc, human=human, game_icon=game_icon, BY=BY, guides=guides, all_games=_all_games,
    code_counts=_home_counts, SUB=SUB, YT=YT, email_link=email_link, codes_checked=CODES_CHECKED_HUMAN,
    g_img=g_img, g_img_alt=g_img_alt, game_of=_game_name_for, card_mod=_card_mod, hub_names=GAME_HUB_NAMES, OUT=OUT))
_wk = [it for n in GAME_HUB_NAMES for it in _all_games if it["name"] == n]
_idx_img = BASE + "assets/og-default.png"
idx_ld.append({"@context":"https://schema.org","@type":"CollectionPage","@id":BASE+"#webpage","name":"Roblox Guides, Codes & Game Wikis","url":BASE,
    "description":"Working Roblox codes, game wikis and step-by-step guides from the Fridge YouTube channel, every code checked against two sources.",
    "inLanguage":"en","dateModified":HL.HOME_MOD_TZ,"author":PERSON,"publisher":ORG,"isPartOf":{"@type":"WebSite","name":"Roblox Guides","url":BASE},
    "primaryImageOfPage":{"@type":"ImageObject","url":_idx_img,"width":1200,"height":630},"image":_idx_img,
    "about":[{"@type":"Thing","name":"Roblox"}]})
idx_ld.append({"@context":"https://schema.org","@type":"ItemList","name":"Roblox game wikis on Roblox Guides","numberOfItems":len(_wk),
    "itemListElement":[{"@type":"ListItem","position":i+1,"name":it["name"]+" wiki","url":BASE+it["hub"]} for i,it in enumerate(_wk)]})
idx_ld.append({"@context":"https://schema.org","@type":"ItemList","name":"Popular on Roblox Guides this week","numberOfItems":len(HL.POPULAR_NOW),
    "itemListElement":[{"@type":"ListItem","position":i+1,"name":x[1],"url":BASE+x[0]+".html"} for i,x in enumerate(HL.POPULAR_NOW)]})
idx_ld.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
    {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in HL.HOME_FAQ]})
_idx_title = "Roblox Guides, Codes & Game Wikis | Fridge"
_idx_desc = "Working Roblox codes, game wikis and step-by-step guides from the Fridge YouTube channel. Every code is checked against two sources. Explore the latest now."
assert len(_idx_title) < 60 and 140 <= len(_idx_desc) <= 160, (len(_idx_title), len(_idx_desc))
write("index.html", (lambda h: h.replace("<body>", '<body class="home">', 1))(page("index.html", _idx_title, _idx_desc,
 [("Home","index.html")], idx_body, active="index.html", ld=idx_ld)))

# ---------- codes hub (layout lives in codeshublib.py; overwrites the plain guide render above) ----------
_hub = BY[CBL.HUB_SLUG]
_hub_body, _hub_games, _hub_trend, _hub_az, _hub_none = CBL.build_hub(dict(esc=esc, human=human, g_mod=g_mod, BY=BY, guides=guides, all_games=_all_games,
    code_counts=_home_counts, game_of=_game_name_for, BASE=BASE, HL=HL, codes_checked=CODES_CHECKED_HUMAN, codes_checked_iso=CODES_CHECKED, asset_ver=_asset_ver), _hub)
_hub_url = BASE + _hub["slug"] + ".html"
_hub_ld = [
  {"@context":"https://schema.org","@type":"BlogPosting","headline":_hub["h1"],"description":_hub["desc"],"image":[g_img(_hub, True)],
   "datePublished":_hub["date"],"dateModified":g_mod(_hub),"author":PERSON,"publisher":ORG,"mainEntityOfPage":{"@type":"WebPage","@id":_hub_url},
   "articleSection":"Codes","keywords":", ".join([_hub["kw_primary"]]+_hub["kw_secondary"]),"about":{"@type":"VideoGame","name":"Roblox","gamePlatform":"Roblox"}},
  {"@context":"https://schema.org","@type":"ItemList","name":"Roblox codes by game","numberOfItems":len(_hub_games),
   "itemListElement":[{"@type":"ListItem","position":i+1,"name":r["name"]+" codes","url":BASE+r["slug"]+".html"} for i,r in enumerate(_hub_trend+_hub_az+_hub_none)]},
  {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in _hub["faq"]]},
]
if _hub.get("howto"):
    _hn, _hsteps = _hub["howto"]
    _hub_ld.append({"@context":"https://schema.org","@type":"HowTo","name":_hn,"description":_hub["desc"],"image":g_img(_hub, True),
      "step":[{"@type":"HowToStep","position":i+1,"name":n,"text":t,"url":_hub_url+"#"+a} for i,(n,t,a) in enumerate(_hsteps)]})
write(_hub["slug"]+".html", (lambda h: h.replace("<body>", '<body class="home cxp cxh">', 1))(page(_hub["slug"]+".html", _hub["title"], _hub["desc"],
    [("Home","index.html"),(CATS["Codes"][1],CATS["Codes"][0]),(_hub["h1"].split(":")[0], _hub["slug"]+".html")], _hub_body, active="tag-codes.html",
    og_type="article", image=g_img(_hub, True), image_alt=g_img_alt(_hub), ld=_hub_ld)))

# ---------- guides library (guides.html; layout lives in guideslib.py) ----------
import hashlib as _hl
_gl_body, _gl = GL.build_guides(dict(esc=esc, human=human, game_icon=game_icon, BY=BY, guides=guides, all_games=_all_games, code_counts=_home_counts,
    game_of=_game_name_for, card_mod=_card_mod, g_img=g_img, g_img_alt=g_img_alt, HL=HL, CBL=CBL, BASE=BASE,
    js_ver=_hl.md5(GL.JS.encode()).hexdigest()[:8]))
assert 140 <= len(GL.DESC) <= 160 and len(GL.TITLE) < 60, "guides.html title/description length"
_gl_ld = [
  {"@context":"https://schema.org","@type":"CollectionPage","name":GL.H1,"description":GL.DESC,"url":BASE+"guides.html","dateModified":_gl["latest"],
   "author":PERSON,"publisher":ORG,"isPartOf":{"@type":"WebSite","name":"Roblox Guides","url":BASE}},
  {"@context":"https://schema.org","@type":"ItemList","name":"All Fridge Roblox guides","numberOfItems":len(_gl["order"]),
   "itemListElement":[{"@type":"ListItem","position":i+1,"name":g["h1"],"url":BASE+g["slug"]+".html"} for i,g in enumerate(_gl["order"])]},
]
write("guides.html", (lambda h: h.replace("<body>", '<body class="home cxp">', 1))(page("guides.html", GL.TITLE, GL.DESC,
    [("Home","index.html"),("Guides","guides.html")], _gl_body, active="guides.html", ld=_gl_ld)))

# ---------- games library (games.html; layout lives in gameslib.py) ----------
_HUB_NAMES = GAME_HUB_NAMES
_gm_body, _gm = GML.build_games(dict(esc=esc, human=human, BY=BY, guides=guides, all_games=_all_games,
    game_of=_game_name_for, g_mod=g_mod, code_counts=_home_counts, CBL=CBL, popular=POPULAR,
    hub_names=_HUB_NAMES, asset_ver=_asset_ver, today=TODAY))
assert 140 <= len(GML.DESC) <= 160 and len(GML.TITLE) < 60, "games.html title/description length"
_gm_ld = [
  {"@context":"https://schema.org","@type":"CollectionPage","name":GML.H1,"description":GML.DESC,"url":BASE+"games.html","dateModified":_gm["latest"],
   "author":PERSON,"publisher":ORG,"isPartOf":{"@type":"WebSite","name":"Roblox Guides","url":BASE}},
  {"@context":"https://schema.org","@type":"ItemList","name":"Roblox games on Roblox Guides","numberOfItems":len(_gm["order"]),
   "itemListElement":[{"@type":"ListItem","position":i+1,"name":r["name"],"url":BASE+r["it"]["hub"]} for i,r in enumerate(_gm["order"])]},
]
write("games.html", (lambda h: h.replace("<body>", '<body class="home cxp">', 1))(page("games.html", GML.TITLE, GML.DESC,
    [("Home","index.html"),("Games","games.html")], _gm_body, active="games.html",
    image=BASE+"assets/thumbs/the-forge-races-guide.png", image_alt="Roblox game guides and codes on Roblox Guides", ld=_gm_ld)))

# ---------- Roblox Items landing page (roblox-items.html; copy and sources live in itemslib.py) ----------
assert 30 <= len(IL.TITLE) < 60 and 140 <= len(IL.DESC) <= 160, "roblox-items.html title/description length"
_il_body = IL.body(CBL.byline_html(IL.UPDATED_ISO, IL.UPDATED_HUMAN))
IL.WORDS = IL.word_count(_il_body)
# Thin-content rule: under 250 words of original text means noindex,follow and no sitemap entry.
IL.INDEXED = IL.WORDS >= 250
_il_ld = [{"@context":"https://schema.org","@type":"WebPage","@id":BASE+IL.SLUG+"#webpage","name":IL.H1,"description":IL.DESC,"url":BASE+IL.SLUG,
           "datePublished":IL.PUBLISHED_TZ,"dateModified":IL.MODIFIED_TZ,"inLanguage":"en","author":PERSON,"publisher":ORG,
           "isPartOf":{"@type":"WebSite","name":"Roblox Guides","url":BASE}}, IH.hub_itemlist_ld(BASE)]
write(IL.SLUG, (lambda h: h.replace("<body>", '<body class="home cxp">', 1))(page(IL.SLUG, IL.TITLE, IL.DESC,
    [("Home","index.html"),("Items",IL.SLUG)], _il_body, active=IL.SLUG, ld=_il_ld, image_alt=IL.IMAGE_ALT,
    robots=None if IL.INDEXED else "noindex,follow")))
print("roblox-items.html words:", IL.WORDS, "indexed:", IL.INDEXED)

# ---------- Items hub: static pages 2+ and category pages (data/item_categories.json; renderer in itemshublib.py) ----------
# Pages 2+ exist so crawlers and no-JS readers can reach every card; they are thin, so always noindex,follow (not in the sitemap).
IH.INDEXED = []          # (path, lastmod) for the sitemap
IH.ALL_PAGES = []        # every items-hub page written, for the checks
def _ih_write(path, title, desc, crumbs_items, body, ld, robots):
    assert len(title) < 60 and 140 <= len(desc) <= 160, path + " title/description length"
    write(path, (lambda h: h.replace("<body>", '<body class="home cxp">', 1))(page(path, title, desc, crumbs_items, body,
        active=IL.SLUG, ld=ld, image_alt=IL.IMAGE_ALT, robots=robots)))
    IH.ALL_PAGES.append(path)
_ih_hub_pages = IH.hub_pages()
for _n in range(2, _ih_hub_pages + 1):
    _p = IH.page_slug(IL.SLUG, _n)
    _t, _d = IH.page_meta("hub", _n, _ih_hub_pages)
    _hb = (f'<section class="hh" id="top"><div class="wrap">{{CRUMBS}}<div class="hh-in" style="max-width:760px"><p class="hh-kicker">Roblox items</p>'
           f'<h1>Roblox items: page {_n} of {_ih_hub_pages}</h1><p class="hh-lede">More item guides, newest first. The <a href="{IL.SLUG}">main items page</a> has search, filters and a guide to how the Marketplace works.</p>'
           f'<p class="hh-meta">{CBL.byline_html(IL.UPDATED_ISO, IL.UPDATED_HUMAN)}</p></div></div></section>'
           f'<div class="wrap it">{IH.hub_browse(_n)}</div>')
    _ih_write(_p, _t, _d, [("Home","index.html"),("Items",IL.SLUG),(f"Page {_n}",_p)], _hb,
              [{"@context":"https://schema.org","@type":"CollectionPage","@id":BASE+_p+"#webpage","name":_t,"description":_d,"url":BASE+_p,
                "dateModified":IL.MODIFIED_TZ,"inLanguage":"en","author":PERSON,"publisher":ORG}], "noindex,follow")
for _c in IH.cats_in_use():
    _scope = IH.items_in(_c["id"])
    _pages = IH.paginate(IH.default_order(_scope))
    _last, _last_h, _mod = IH.cat_dates(_c)
    _c["words"] = IH.cat_word_count(_c)
    # Thin-content rule: an intro under 250 own words means noindex,follow and no sitemap entry.
    _c["indexed"] = _c["words"] >= 250
    for _n in range(1, len(_pages) + 1):
        _p = IH.page_slug(_c["slug"], _n)
        if _n == 1:
            _t, _d = _c["title"], _c["description"]
        else:
            _t, _d = IH.page_meta("cat", _n, len(_pages), _c["label"])
        _cb = IH.cat_body(_c, CBL.byline_html(_last, _last_h), _n)
        _crumbs = [("Home","index.html"),("Items",IL.SLUG),(_c["label"],_c["slug"])] + ([(f"Page {_n}",_p)] if _n > 1 else [])
        _idx = _c["indexed"] and _n == 1
        _ih_write(_p, _t, _d, _crumbs, _cb, IH.cat_ld(_c, BASE, PERSON, ORG, _pages[_n-1]) if _n == 1 else
                  [{"@context":"https://schema.org","@type":"CollectionPage","@id":BASE+_p+"#webpage","name":_t,"description":_d,"url":BASE+_p,
                    "dateModified":_mod,"inLanguage":"en","author":PERSON,"publisher":ORG}],
                  None if _idx else "noindex,follow")
        if _idx: IH.INDEXED.append((_p, _last))
    print(_c["slug"], "words:", _c["words"], "indexed:", _c["indexed"], "pages:", len(_pages))
# Remove static list pages left over from a bigger list (e.g. after items move category) so they do not linger as orphans.
for _old in glob.glob(os.path.join(OUT, "roblox-items*-page-*.html")):
    if os.path.basename(_old) not in IH.ALL_PAGES:
        os.remove(_old); print("removed stale items list page", os.path.basename(_old))

# ---------- Roblox item pages (roblox-item-<slug>.html; data and copy live in itempageslib.py) ----------
# Same thin-content rule: under 250 words of original text means noindex,follow and no sitemap entry.
IPL.INDEXED_PATHS = []
for _it in IPL.ITEMS:
    assert len(_it["title"]) < 60 and 140 <= len(_it["desc"]) <= 160, _it["slug"] + " title/description length"
    _it["words"] = IPL.word_count(_it)
    INDEXED_ITEMS = ["roblox-item-adidas-community-animation-pack.html","roblox-item-dominus-empyreus.html","roblox-item-headless-horseman.html","roblox-item-korblox-deathspeaker.html","roblox-item-pal-hair.html","roblox-item-robloxian-2-0.html","roblox-item-shrug.html","roblox-item-sparkle-time-fedora.html","roblox-item-super-super-happy-face.html","roblox-item-the-classic-roblox-fedora.html","roblox-item-true-blue-hair.html","roblox-item-valkyrie-helm.html"]
    _it["indexed"] = (_it["words"] >= 250) and (_it["slug"] in INDEXED_ITEMS)
    _ib = IPL.body(_it, CBL.byline_html(_it["checked_iso"], _it["checked_human"], extra=f"Price checked {_it['checked_human']}"))
    write(_it["slug"], (lambda h: h.replace("<body>", '<body class="home cxp">', 1))(page(_it["slug"], _it["title"], _it["desc"],
        [("Home","index.html"),("Items",IL.SLUG),(_it["name"],_it["slug"])], _ib, active=IL.SLUG, og_type="article",
        image=BASE+_it["img"], image_alt=_it["img_alt"], ld=IPL.ld(_it, BASE, PERSON, ORG),
        robots=None if _it["indexed"] else "noindex,follow")))
    if _it["indexed"]: IPL.INDEXED_PATHS.append(_it["slug"])
    print(_it["slug"], "words:", _it["words"], "indexed:", _it["indexed"])

# ---------- codes index (tag-codes.html): the pages, as opposed to the hub that holds the codes ----------
_ck = "Codes"; _cp, _cn, _cintro = CATS[_ck]
_cgs = [g for g in guides if g["cat"]==_ck]
_ct, _cd = TAGMETA[_ck]
_cmod = max([TODAY]+[g_mod(x) for x in _cgs])
_c_hc, _c_grid = HL.make_cards(dict(esc=esc, human=human, BY=BY, all_games=_all_games, code_counts=_home_counts, g_img=g_img, g_img_alt=g_img_alt, game_of=_game_name_for, card_mod=_card_mod))
_cothers = " · ".join(f'<a href="{v[0]}">{v[1]}</a>' for kk,v in CATS.items() if kk!=_ck)
_cb, _cn_pages, _cn_with, _cn_codes = CBL.build_index(dict(
    esc=esc, human=human, all_games=_all_games, code_counts=_home_counts, game_of=_game_name_for, g_mod=g_mod,
    codes_checked=CODES_CHECKED_HUMAN, codes_checked_iso=CODES_CHECKED, updated=_cmod, updated_human=human(_cmod),
    others=_cothers, asset_ver=_asset_ver), _cgs, _c_hc)
_cld = [{"@context":"https://schema.org","@type":"CollectionPage","name":CBL.INDEX_H1,"description":_cd,"url":BASE+_cp,
         "dateModified":_cmod,"author":PERSON,"publisher":ORG,
         "mainEntity":{"@type":"ItemList","numberOfItems":_cn_pages,
                       "itemListElement":[{"@type":"ListItem","position":i+1,"url":BASE+g["slug"]+".html","name":g["h1"]}
                                          for i,g in enumerate(_cgs)]}}]
write(_cp, (lambda h: h.replace("<body>", '<body class="home cxp">', 1))(page(
    _cp, _ct, _cd, [("Home","index.html"),(_cn,_cp)], _cb, active=_cp, ld=_cld)))

# ---------- macro landing (tag-macro.html): #1 pick feature block, notices, comparison, then every macro guide as a card ----------
_mk = "Macro"; _mp, _mn, _mintro = CATS[_mk]
_mgs = [g for g in guides if g["cat"]==_mk and not g.get("robots")]
_mt, _md = TAGMETA[_mk]
_mmod = max([TODAY, MH.MH_MOD]+[g_mod(x) for x in _mgs])
_mothers = " · ".join(f'<a href="{v[0]}">{v[1]}</a>' for kk,v in CATS.items() if kk!=_mk)
_mb = MH.build_index(dict(esc=esc, others=_mothers, asset_ver=_asset_ver, updated=_mmod, updated_human=human(_mmod)), _mgs, _c_hc)
_mld = [{"@context":"https://schema.org","@type":"CollectionPage","name":_mn,"description":_md,"url":BASE+_mp,"dateModified":_mmod,"author":PERSON,"publisher":ORG,
         "mainEntity":{"@type":"ItemList","numberOfItems":len(_mgs),"itemListElement":[{"@type":"ListItem","position":i+1,"url":BASE+g["slug"]+".html","name":g["h1"]} for i,g in enumerate(_mgs)]}},
        {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in MH.FAQ]}]
write(_mp, (lambda h: h.replace("<body>", '<body class="home cxp mxp">', 1))(page(
    _mp, _mt, _md, [("Home","index.html"),(_mn,_mp)], _mb, active=_mp, ld=_mld)))

# ---------- Games placeholder hubs ----------
_forge_hub_desc = "Roblox The Forge wiki: a two-source ores list with 114 ores, a codes page, and walkthroughs for forging, races, pickaxes and money. Open the wiki now."
_forge_cards = []
for _slug in ("the-forge-codes", "the-forge-beginners-guide", "the-forge-forging-guide", "the-forge-races-guide"):
    if _slug not in BY:
        raise SystemExit(f"missing forge guide {_slug}")
    _forge_cards.append(card(BY[_slug], "h2"))
_guides_card = """<article class="card">
<div class="bd"><div class="meta"><span class="tag">Guides</span></div>
<h2><a href="guides.html">All Guides (including The Forge)</a></h2>
<p>Open the guides library for The Forge walkthroughs already on the site, plus guides for other Roblox games.</p>
<a class="more" href="guides.html">Browse Guides →</a></div></article>"""
_ORE_PAGE_COUNT = len(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "forge_data.json"), encoding="utf-8"))["items"])
_forge_wiki_cats = f"""

<div class="wiki-cats" role="list">
<a class="wiki-cat" role="listitem" href="the-forge-ores.html">Ores<small>{_ORE_PAGE_COUNT} ores</small></a>
<a class="wiki-cat" role="listitem" href="the-forge-races-guide.html">Races<small>Guide</small></a>
<a class="wiki-cat" role="listitem" href="the-forge-pickaxe-progression.html">Pickaxes<small>Guide</small></a>
<a class="wiki-cat" role="listitem" href="the-forge-runes-guide.html">Runes<small>Guide</small></a>
<a class="wiki-cat" role="listitem" href="the-forge-armor-guide.html">Armor<small>Guide</small></a>
<a class="wiki-cat" role="listitem" href="the-forge-codes.html">Codes<small>Codes page</small></a>
</div>"""
_FORGE_GAME_URL = "https://www.roblox.com/games/76558904092080/"
_forge_n_guides = sum(1 for g in guides if g["game"]=="The Forge" and g["cat"]!="Codes" and not g.get("robots"))
_forge_working = CODE_COUNTS.get("the-forge-codes")
_forge_stats = [(_ORE_PAGE_COUNT, "ores listed"), (_forge_n_guides, "walkthrough guides")] + ([(_forge_working, "working codes")] if _forge_working is not None else [])
_forge_lede = (f"The written companion to Fridge's The Forge videos: a {_ORE_PAGE_COUNT}-ore list with two-source stats, working codes and walkthroughs for forging, races, pickaxes, armor and money.")
_forge_hero = HK.hero("Roblox game wiki · The Forge Community", "Roblox <b>The Forge</b>", _forge_lede, "assets/forge/hub-hero.webp",
    [("the-forge-codes.html","Codes"),("the-forge-beginners-guide.html","Beginner guide"),("the-forge-ores.html","Ores"),(_FORGE_GAME_URL,"Play on Roblox",True)], XP.UPDATED, "December 13, 2026")
_forge_tabs = HK.subnav([("roblox-the-forge.html","Overview"),("the-forge-ores.html","Ores"),("the-forge-races-guide.html","Races"),("the-forge-pickaxe-progression.html","Pickaxes"),("the-forge-runes-guide.html","Runes"),("the-forge-armor-guide.html","Armor"),("the-forge-codes.html","Codes")],"roblox-the-forge.html","The Forge pages")

_forge_faq = [('What should I do first in The Forge?', 'Pick a race, take the starter pickaxe and quest, mine pebbles in the first cave and forge your first weapon from about three ores. Then sell the weaker weapon and buy the bronze pickaxe. The beginner guide walks through every step.'), ('Which pickaxe should I skip?', "In Fridge's playthrough he skipped the platinum pickaxe on the first island (5,000 for 24 mine power) and bought the cheaper Stonewalker's pickaxe in the cave instead, then skipped mythril and uranium in World 2 to save for Lightite."), ('What is the fastest way to make money?', 'Kill mobs in caves for essences and sell them to the Greedy Cey, and forge leftover ores into armor before selling, because raw ore sells for very little. The money guide covers the best spot for each island.'), ('Can you AFK in The Forge without a macro?', 'Yes. Hold your mouse down while mining, press Escape while still holding, then click Resume. Your character keeps mining while your mouse is free. The AFK guide shows the best spots.'), ('How do I reroll my race?', 'Open the backpack, click Shop, scroll to Rolls and choose Go to Race Menu. Free rerolls come from codes, so check the codes page for working ones.')]
_forge_faq_html = '<section class="faq" id="faq" aria-labelledby="faq-h"><h2 id="faq-h">The Forge FAQ</h2>' + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q,a in _forge_faq) + '</section>'
_forge_route = XP.hub_route_html()
_forge_body = f"""{_forge_hero}
<div class="wrap hub-page">
{_forge_tabs}
{HK.stats(_forge_stats)}
<article>
<p>This is the Roblox The Forge wiki on Roblox Guides, the written companion to Fridge's The Forge videos. Use it to jump to the ores list, codes, and the walkthroughs already on the site. Every ore stat on the ores list was checked against at least two independent sources; where sources disagree, the list shows a dash and explains why instead of guessing.</p>
<div class="sx-h"><h2 id="wiki">The Forge Wiki</h2></div>
<p>The ores wiki now covers 114 confirmed ores, from Stonewake's Cross through Goblin Cave, Frostspire Expanse, The Peak, Raven Cave, Bamboo Forest, and the Holy Tree, with official icons and two-source stats.</p>
{_forge_wiki_cats}
<p>New players should start with the <a href="the-forge-beginners-guide.html">beginner guide</a>, then the <a href="the-forge-forging-guide.html">forging guide</a> and <a href="the-forge-money-guide.html">money guide</a>. Planned next: weapons and a fuller armor list, added only once each entry has two agreeing sources.</p>
{_forge_route}
<div class="grid">{_guides_card}{''.join(_forge_cards)}</div>
{_forge_faq_html}
</article>
</div>"""
write("roblox-the-forge.html", (lambda h: h.replace("<body>", '<body class="home hubp">', 1))(page(
    "roblox-the-forge.html",
    "Roblox The Forge Wiki | Codes and Guides",
    _forge_hub_desc,
    [("Home","index.html"),("Games","games.html"),("Roblox The Forge","roblox-the-forge.html")],
    _forge_body,
    active="roblox-the-forge.html",
    image=BASE+"assets/forge/hub-hero.webp",
    image_alt="Official The Forge artwork from Roblox",
    ld=[{"@context":"https://schema.org","@type":"WebPage","name":"Roblox The Forge","url":BASE+"roblox-the-forge.html","dateModified":XP.UPDATED_TS,"publisher":ORG,
         "about":{"@type":"VideoGame","name":"The Forge","gamePlatform":"Roblox","url":_FORGE_GAME_URL}},
        {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in _forge_faq]}],
)))

# ---------- The Forge wiki pilot (data-driven from forge_data.json) ----------
import forgewikilib
_WIKI_PATHS, _WIKI_CHECKED = forgewikilib.write_pages(page, write, BASE, ORG, PERSON)

# ---------- Fisch hub and wiki scaffold (data-driven from fisch_data.json) ----------
import fischwikilib
_FISCH_WIKI_PATHS, _FISCH_CHECKED = fischwikilib.write_pages(page, write, BASE, ORG, PERSON)
import fischwiki2lib
_FISCH2_PATHS, _FISCH2_CHECKED, _FISCH2_REPORT = fischwiki2lib.write_pages(page, write, BASE, ORG, PERSON)
_SNIPE_PATHS, _SNIPE_CHECKED = snipewikilib.write_pages(page, write, BASE, ORG, PERSON)
_OBH_PATHS, _OBH_CHECKED = obhbglib.write_pages(page, write, BASE, ORG, PERSON)
_HP_PATHS, _HP_CHECKED = halfpunchlib.write_pages(page, write, BASE, ORG, PERSON)
_N99_PATHS, _N99_CHECKED, _N99_REPORT = nightslib.write_pages(page, write, BASE, ORG, PERSON)
_RIV_PATHS, _RIV_CHECKED, _RIV_REPORT = rivalslib.write_pages(page, write, BASE, ORG, PERSON)
_AM_PATHS, _AM_CHECKED, _AM_REPORT = adoptmelib.write_pages(page, write, BASE, ORG, PERSON)
_A51_PATHS, _A51_CHECKED = area51lib.write_pages(page, write, BASE, ORG, PERSON)
_FISCH_CHECKED_HUMAN = "November 16, 2026"  # hub sources (Roblox API, wiki nav); rod data uses fischwikilib.CHECKED_HUMAN
_fisch_title = "Roblox Fisch Wiki: Rods, Fish, Bait & Codes"
_F2C = fischwiki2lib.counts()
_fisch_desc = f"Roblox Fisch wiki: {len(fischwikilib.load_rods())} rods, {_F2C['fish']:,} fish, {_F2C['mut']} mutations, {_F2C['loc']} locations, {_F2C['ench']} enchantments, totems, NPCs, bait and codes. Open the Fisch wiki now."
if not (140 <= len(_fisch_desc) <= 160) or len(_fisch_title) > 60:
    raise SystemExit(f"Fisch hub SEO T {len(_fisch_title)} D {len(_fisch_desc)}")
_fisch_icon = BASE + _file_ver("assets/game-icons/fisch.webp")
_fisch_codes_card = ""
if "fisch-codes" in BY:
    _fisch_codes_card = card(BY["fisch-codes"], "h2")
_fisch_macro_card = ""
if "fisch-macro" in BY:
    _fisch_macro_card = card(BY["fisch-macro"], "h2")
_fisch_rules_card = card(BY["is-macroing-allowed-in-fisch"], "h2") if "is-macroing-allowed-in-fisch" in BY else ""
_fisch_exo_card = card(BY["fisch-exopanda-macro"], "h2") if "fisch-exopanda-macro" in BY else ""
_fisch_xmas_cards = "".join(card(BY[x], "h3") for x in ("fisch-fischmas-3-update","fisch-fischmas-3-rods") if x in BY)
_FISCH_HUB_MOD = max(["2026-12-20", _FISCH_CHECKED, _FISCH2_CHECKED, fischwikilib.FQ.QCHECKED, fischwikilib.FC.CCHECKED] + [g_mod(BY[x]) for x in ("fisch-codes","fisch-macro","is-macroing-allowed-in-fisch","fisch-exopanda-macro","fisch-fischmas-3-update","fisch-fischmas-3-rods") if x in BY])
_FISCH_GAME_URL = "https://www.roblox.com/games/16732694052/Fisch"
_fisch_n_guides = sum(1 for g in guides if g["game"]=="Fisch" and g["cat"]!="Codes" and not g.get("robots"))
_fisch_working = CODE_COUNTS.get("fisch-codes")
_fisch_stats = [(len(fischwikilib.load_rods()), "rods"), (f"{_F2C['fish']:,}", "fish"), (_F2C["mut"], "mutations"), (_F2C["loc"], "locations"), (_F2C["ench"], "enchantments"), (_F2C["tot"], "totems"), (_F2C["npc"], "NPCs"), (len(fischwikilib.load_baits()), "baits"), (_fisch_n_guides, "walkthrough guides")] + ([(_fisch_working, "working codes")] if _fisch_working is not None else [])
_fisch_lede = f"Every Fisch rod, fish, mutation, enchantment, totem and NPC that two sources agree on, plus a best-rods progression list, the bait list, working codes and the AFK macro guide, from the written companion to Fridge's Fisch videos."
_fisch_hero = HK.hero("Roblox game wiki · Fisching", "Roblox <b>Fisch Wiki</b>", _fisch_lede, "assets/fisch/hub-hero.webp",
    [("fisch-codes.html","Codes"),("fisch-best-rods.html","Best rods"),("fisch-rods.html","Rods list"),("fisch-fish.html","Fish"),("fisch-mutations.html","Mutations"),("fisch-locations.html","Locations"),("fisch-bait.html","Bait"),(_FISCH_GAME_URL,"Play on Roblox",True)], _FISCH_HUB_MOD, human(_FISCH_HUB_MOD))
_fisch_tabs = fischwiki2lib.subnav("roblox-fisch.html")
_fisch_body = f"""{_fisch_hero}
<div class="wrap hub-page">
{_fisch_tabs}
{HK.stats(_fisch_stats)}
<article>
<p>Fisch is a Roblox fishing adventure published by the <strong>Fisching</strong> group. The official Roblox game page describes it as a fishing adventure focused on exploration and progression, with many possible fish variations. The <a href="https://fischipedia.org/wiki/Fisch_Wiki" rel="noopener" target="_blank">Official Fisch Wiki</a> likewise calls it an open-world adventure and exploration fishing game.</p>
<p>Play the official experience on <a href="https://www.roblox.com/games/16732694052/Fisch" rel="noopener" target="_blank">Roblox: Fisch</a>. This page is the Fisch wiki on <a href="games.html">Roblox Guides</a>.</p>
<p class="small">Game icon © Fisching, via Roblox. We do not hotlink the live CDN file; the copy on this site was downloaded from the official 512×512 Roblox thumbnail.</p>
<div class="sx-h"><h2 id="wiki">Fisch Wiki</h2></div>
<p>Our Fisch wiki covers every obtainable <a href="fisch-rods.html">fishing rod</a> with two-source stats, a <a href="fisch-best-rods.html">best rods progression list</a> and the <a href="fisch-bait.html">bait list</a>. New this week: a <a href="fisch-fish.html">fish list with {_F2C['fish']:,} fish</a> by location, <a href="fisch-locations.html">{_F2C['loc']} locations</a>, <a href="fisch-mutations.html">{_F2C['mut']} mutations</a>, <a href="fisch-enchantments.html">{_F2C['ench']} enchantments</a>, <a href="fisch-totems.html">{_F2C['tot']} totems</a>, <a href="fisch-npcs.html">{_F2C['npc']} NPCs</a> and an <a href="fisch-events.html">events timeline</a>. Alongside them sit the checked codes list, the macro guide and a page on Fisch's macro rules. Rod and bait stats were last checked {fischwikilib.CHECKED_HUMAN}; the new pages were checked {fischwiki2lib.CH}.</p>
<p>Every number on these pages was kept only if at least two sources agreed on it, and each page ends with a list of what we left out and why. Not sure where to start? Read the <a href="fisch-locations.html">locations page</a> to plan your trip, check the <a href="fisch-fish.html">fish list</a> for what lives there, then use the <a href="fisch-mutations.html">mutations</a> and <a href="fisch-enchantments.html">enchantments</a> pages to raise what each catch is worth.</p>
{fischwikilib.wiki_cats_html()}
<div class="sx-h"><h2 id="fischmas-3">Fischmas 3 Update (December 2026)</h2></div>
<p>The Fisch Fischmas 3 update went live on December 12, 2026 and runs until January 9, 2027. Our <a href="fisch-fischmas-3-update.html">Fischmas 3 update guide</a> covers the trip to the North Pole, Santa's questline, Peppermints and the 47 new fish, and the <a href="fisch-fischmas-3-rods.html">new Fisch rods guide</a> compares the Nutcracker Caster, Gift Rod, Santa's Wishkeeper and Snowman Rod. All nine Fischmas 3 rods now appear in the <a href="fisch-rods.html">Fisch rods list</a> under the Event filter.</p>
<p>The other five Fischmas 3 rods were added to that list on December 20, 2026. The <a href="fisch-rods.html#cookie-caster">Cookie Caster</a> (500 Peppermints) and the <a href="fisch-rods.html#northstar-line">Northstar Line</a> (12,000 Peppermints) are sold in Winter Village. The <a href="fisch-rods.html#milk-rod">Milk Rod</a> is the reward for Santa's Tradition quest, where you collect 8 milk and cookies sets after his main questline. The <a href="fisch-rods.html#krampus-kutter">Krampus-Kutter</a> costs 10,000 Peppermints once Santa's questline is done and the Supercomputer has opened its tube. The <a href="fisch-rods.html#candy-cane-clobber">Candy Cane-Clobber</a> costs 20,000 Peppermints and sits across a bridge in Gingerbread Town that you build from all six Gumdrops.</p>
<div class="sx-h"><h2 id="frozen-furnace">Frozen Furnace Update (December 19, 2026)</h2></div>
<p>Fisch's next Saturday update, Frozen Furnace, arrived on December 19, 2026. Sportskeeda and RBXByte both describe it as a new cave area off the Northern Expedition: an earthquake opens an entrance on the mountainside, and players help Dr. Isbert drill through Packed Ice to reach a frozen-over volcanic chamber. Both reports say existing Northern Expedition progress is not affected. The same two sources name three new rods: Fallen Divinity, which switches between Angel and Devil modes and comes from Sno's trials; the Gemstone Rod, crafted after helping the Frost-Born Smith restore his forge; and the Rod of The Nevermoor, earned through Yorick's riddles. They also agree that Santa's Wish returns from December 24 to 26, 2026, when players of any level can wish for a rod. Stats for all three are now confirmed by two or more sources, and each rod is listed in the <a href="fisch-rods.html">Fisch rods list</a> under the Event filter.</p>
<h3 id="frozen-furnace-rods">How to get the Frozen Furnace rods</h3>
<ul>
<li><strong><a href="fisch-rods.html#fallen-divinity">Fallen Divinity</a>:</strong> finish Sno's three trials at the top of Snowcap Island: Halo of Divinity, the Unholy Trial and the Divine Trial. It has 339% Luck and 111% Lure Speed, no weight limit, and Angel and Devil modes.</li>
<li><strong><a href="fisch-rods.html#gemstone-rod">Gemstone Rod</a>:</strong> complete the Frost-Born Smith's three quests in the Frozen Furnace to unlock the recipe, then craft it for 1,500,000 C$. It starts restricted until you finish The Beauty of Geology. It has 108% Luck and no weight limit, and Bedazzled catches can bring up a gemstone.</li>
<li><strong><a href="fisch-rods.html#rod-of-the-nevermoor">Rod of The Nevermoor</a>:</strong> work through Yorick's night tasks, riddles and mutated Nevermoor Chunks, beat the Permafrost Hydra, craft the rod for 3,000,000 C$, then clear Shoulder the Burden to lift its restriction. It has 280% Luck and rolls Black Ice, Glacial, Blue Ice and Dry Ice.</li>
</ul>
<p>Step-by-step unlock lists for all eight rods added on December 20 are in the <a href="fisch-rods.html#new-rods">new rods section of the Fisch rods list</a>. For the year-round route from starter rod to endgame, use the <a href="fisch-best-rods.html">best Fisch rods</a> progression list.</p>
<div class="grid">{_fisch_xmas_cards}</div>
<div class="sx-h"><h2 id="rods">Fisch Rods</h2></div>
<p>Start with the <a href="fisch-best-rods.html">best Fisch rods (2026)</a> progression list if you want to know what to buy next, or open the <a href="fisch-rods.html">full Fisch rods list</a> to sort every rod by Luck, Lure Speed, Control, Resilience and max weight. Popular rod guides: {fischwikilib.popular_links_html()}.</p>
<div class="sx-h"><h2 id="rod-quests">Rod Quest Guides</h2></div>
<p>{len(fischwikilib.FQ.Q)} Fisch rods come from NPC questlines. Each guide covers where the quest giver stands, every stage in order, the catches and mutations you need, the reward and the mistakes that cost people hours. Pick a rod:</p>
{fischwikilib.quest_links_html()}
<div class="sx-h"><h2 id="rod-crafting">Rod Crafting Recipes</h2></div>
<p>{len(fischwikilib.FC.C)} Fisch rods are crafted at the Ancient Archives anvil. Each recipe guide lists every material and where to get it, the level, the C$ cost and the steps. See all of them in one table on the <a href="fisch-crafting.html">Fisch rod crafting recipes</a> page, or pick a rod:</p>
{fischwikilib.craft_links_html()}
<p>Working codes are on the <a href="fisch-codes.html">Fisch codes</a> guide, last updated {human(g_mod(BY["fisch-codes"])) if "fisch-codes" in BY else "November 16, 2026"}. The <a href="fisch-macro.html">Fisch macro</a> page pairs Fridge's November 16, 2026 AFK macro video with unofficial auto-fishing tools and the ban risk; it is not an official Fisch feature. Wondering whether you can macro at all? <a href="is-macroing-allowed-in-fisch.html">Is macroing allowed in Fisch?</a> sums up what Fisch's rules say and why memory-reading tools are treated differently. If you do decide to automate, the <a href="fisch-exopanda-macro.html">ExoPanda Fisch macro guide</a> covers setup, documented settings and fixes.</p>
<div class="grid">{_fisch_codes_card}{_fisch_macro_card}{_fisch_exo_card}{_fisch_rules_card}</div>
<div class="sx-h"><h2 id="src-h">Sources</h2></div>
<ul>
<li><a href="https://www.roblox.com/games/16732694052/Fisch" rel="noopener" target="_blank">Official Roblox game page: Fisch</a> (place 16732694052, universe 5750914919; publisher listed as the Fisching group; description and genre fetched from the Roblox games API on {_FISCH_CHECKED_HUMAN})</li>
<li><a href="https://fischipedia.org/wiki/Fisch_Wiki" rel="noopener" target="_blank">Official Fisch Wiki (fischipedia.org)</a> and the <a href="https://fischipedia.org/wiki/Fisch" rel="noopener" target="_blank">Fisch</a> article (checked {_FISCH_CHECKED_HUMAN}), including the main-page category navigation and Popular sidebar</li>
<li>Rod and bait stats: the Official Fisch Wiki cross-checked with Bloxodes, Pocket Tactics, game.guide and BloxGuidesGG on {fischwikilib.CHECKED_HUMAN}; each rod page lists its own sources</li>
</ul>
</article>
</div>"""
write("roblox-fisch.html", (lambda h: h.replace("<body>", '<body class="home hubp">', 1))(page(
    "roblox-fisch.html",
    _fisch_title,
    _fisch_desc,
    [("Home","index.html"),("Games","games.html"),("Fisch","roblox-fisch.html")],
    _fisch_body,
    active="roblox-fisch.html",
    image=BASE+"assets/fisch/hub-hero.webp",
    image_alt="Official Fisch artwork from Roblox",
    ld=[
        {"@context":"https://schema.org","@type":"WebPage","name":"Roblox Fisch","url":BASE+"roblox-fisch.html","dateModified":("2026-12-12T17:30:00-05:00" if _FISCH_HUB_MOD == "2026-12-12" else _FISCH_HUB_MOD),"publisher":ORG,
         "about":{"@type":"VideoGame","name":"Fisch","gamePlatform":"Roblox","url":"https://www.roblox.com/games/16732694052/Fisch","author":{"@type":"Organization","name":"Fisching"}}},
        {"@context":"https://schema.org","@type":"VideoGame","name":"Fisch","gamePlatform":"Roblox","url":"https://www.roblox.com/games/16732694052/Fisch","author":{"@type":"Organization","name":"Fisching"},"image":_fisch_icon},
    ],
)))


# ---------- about / legal ----------
from legalpages import privacy_body, terms_body, contact_body, about_body, disclaimer_body, editorial_body
import legalpages

def write_legal(path, title, desc, crumb, body, page_type="WebPage"):
    ld = [{"@context":"https://schema.org","@type":page_type,"name":title.split("|")[0].strip(),"url":BASE+path,"dateModified":(legalpages.PRIVACY_UPDATED_TS if path=="privacy-policy.html" else legalpages.TRUST_UPDATED_TS),"publisher":ORG,"author":PERSON}]
    if path == "about.html":
        ld[0]["mainEntity"] = {**PERSON,
                               "description":"Independent YouTube creator since August 2025. Grew from 0 to 30,000+ subscribers on the Fridge channel and runs Roblox Guides.",
                               "homeLocation":{"@type":"Place","name":"Georgia, United States"}}
    write(path, page(path, title, desc, [("Home","index.html"),(crumb,path)], body, active="about.html" if path=="about.html" else path, ld=ld))

def _about_videos_html():
    vg = [g for g in guides if g.get("videos")]
    if not vg:
        return ""
    items = "".join(f'<li><a href="{g["slug"]}.html">{esc(g["h1"].split(":")[0])}</a></li>' for g in sorted(vg, key=lambda g: g["date"], reverse=True)[:12])
    return (f'<h2 id="videos">Guides built around Fridge videos</h2><p>{len(vg)} written guides on this site are paired with a Fridge video or Short. A few of the newest:</p><ul>{items}</ul>')

ab_ld_name = "About Roblox Guides and Fridge"
write_legal("about.html",
    "About Roblox Guides and Fridge | Independent Fan Site",
    "Meet Roblox Guides and Fridge (@Fridgetherealone): who runs the site, how we verify codes with a two-source rule, and how often pages are updated. Read it.",
    "About", about_body(_about_videos_html()), page_type="AboutPage")
write_legal("privacy-policy.html",
    "Privacy Policy | Roblox Guides",
    "How Roblox Guides handles logs, YouTube embeds, cookies and ads, including Google AdSense disclosures, COPPA, GDPR and CCPA rights. Read the policy.",
    "Privacy Policy", privacy_body())
write_legal("terms.html",
    "Terms of Use | Roblox Guides",
    "Terms of Use for Roblox Guides: informational content, editorial rules, third-party links, ads, and unofficial-tool disclaimers. Read the terms today.",
    "Terms of Use", terms_body())
write_legal("disclaimer.html",
    "Disclaimer | Roblox Guides (Not Affiliated with Roblox)",
    "Roblox Guides is an independent fan site, not affiliated with Roblox. How codes are checked, the risks of macros, ads and external links. Read it first.",
    "Disclaimer", disclaimer_body())
write_legal("contact.html",
    "Contact Roblox Guides | Fridge on YouTube",
    "Contact Roblox Guides by email for corrections, expired codes, privacy requests or feedback, or reach Fridge on YouTube. The address is on this page.",
    "Contact", contact_body())
_ed_desc = "How Roblox Guides researches codes and guides: a two-source rule, dated rechecks, and how to send a correction. Read the editorial policy now."
write_legal("editorial-policy.html",
    "Editorial Policy | Roblox Guides",
    _ed_desc,
    "Editorial policy", editorial_body())

# ---------- 404 (absolute paths so it works at any depth) ----------
P = "/"
nf = head("Page Not Found (404) | Fridge Roblox Guides", "This page doesn't exist or has moved. Search Fridge's Roblox guides or jump to the latest codes for Steal an Egg, Anime Dice and Huzz Valley right here.", "404.html", prefix=P, extra_ld=[bc_ld([("Home","index.html"),("Page not found","404.html")])], robots="noindex,follow")
nf += header("", prefix=P) + f"""<div class="wrap">{bc_html([("Home",P+"index.html"),("Page not found","")])}
<section class="notfound"><h1>404</h1><h2>This page melted.</h2><p>The guide you're looking for doesn't exist or has moved. Try a search or pick a popular guide below.</p>
<form action="{P}guides.html" method="get" role="search" class="searchbox" style="max-width:520px;margin:20px auto"><label class="skip" for="nf-q">Search guides</label><input id="nf-q" name="q" type="search" placeholder="Search guides…"></form>
<a class="btn" href="{P}index.html">Back to home</a><a class="btn ghost" href="{P}guides.html">All guides</a></section>
<div class="grid">{"".join(card(BY[s]).replace('href="', 'href="'+P).replace('href="'+P+'http','href="http') for s in ["steal-an-egg-codes","anime-dice-codes","scrooms-beginners-guide"])}</div></div>""" + footer(prefix=P)
write("404.html", nf)

# ---------- unique-substance gate ----------
# A page is offered to search engines only if enough of its main text is its own. We count word 5-grams in <main>
# (nav removed) that appear on at most two pages of this build. Pages under SUBSTANCE_MIN own 5-grams are rewritten
# to noindex,follow and dropped from the sitemap. Trust pages and the main hubs are exempt.
SUBSTANCE_MIN = 300
SUBSTANCE_EXEMPT = {"index.html","about.html","contact.html","privacy-policy.html","terms.html","disclaimer.html","editorial-policy.html","site-updates.html","404.html","guides.html","games.html"}
def _main_tokens(h):
    m = re.search(r'<main[^>]*>([\s\S]*?)</main>', h); b = m.group(1) if m else h
    b = re.sub(r'<(script|style|svg|noscript)[\s\S]*?</\1>', ' ', b); b = re.sub(r'<nav[\s\S]*?</nav>', ' ', b)
    b = html.unescape(re.sub(r'<[^>]+>', ' ', b))
    return re.findall(r"[a-z0-9']+", b.lower())
_SH = {}
for _p in WRITTEN:
    with open(os.path.join(OUT, _p)) as _f: _t = _main_tokens(_f.read())
    _SH[_p] = {' '.join(_t[i:i+5]) for i in range(max(0, len(_t) - 4))}
_DF = {}
for _s in _SH.values():
    for _x in _s: _DF[_x] = _DF.get(_x, 0) + 1
SUBSTANCE = {}
GATED = []
for _p in WRITTEN:
    SUBSTANCE[_p] = sum(1 for _x in _SH[_p] if _DF[_x] <= 2)
    if _p in SUBSTANCE_EXEMPT or _p in NOINDEX or SUBSTANCE[_p] >= SUBSTANCE_MIN:
        continue
    _fp = os.path.join(OUT, _p)
    with open(_fp) as _f: _h = _f.read()
    _h2 = re.sub(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex,follow">', _h, count=1)
    if _h2 != _h:
        with open(_fp, "w") as _f: _f.write(_h2)
        NOINDEX.add(_p); GATED.append(_p)
del _SH, _DF
print(f"substance gate: {len(GATED)} pages set to noindex (under {SUBSTANCE_MIN} own 5-grams)")
with open(os.path.join(os.path.dirname(__file__), "substance-report.json"), "w") as _f:
    json.dump({"min": SUBSTANCE_MIN, "gated": sorted(GATED), "scores": dict(sorted(SUBSTANCE.items()))}, _f, indent=1)

write_legal("site-updates.html",
    "Site Updates and Changelog | Roblox Guides",
    "See what changed on Roblox Guides: new game wikis, codes rechecks, new item guides and clean-up work, each with its date. Check the latest updates.",
    "Site updates", legalpages.updates_body(len(GATED)))

# ---------- sitemap / robots ----------
urls = [("",max(SITE_MOD,HL.HOME_MOD),"1.0","daily"),("guides.html",SITE_MOD,"0.9","daily"),("games.html",SITE_MOD,"0.8","weekly"),(IL.SLUG,IL.UPDATED_ISO,"0.7","weekly"),("about.html",legalpages.TRUST_UPDATED_ISO,"0.5","monthly"),("privacy-policy.html",legalpages.PRIVACY_UPDATED_ISO,"0.5","yearly"),("terms.html",legalpages.EFFECTIVE_ISO,"0.5","yearly"),("contact.html",legalpages.TRUST_UPDATED_ISO,"0.5","yearly"),("disclaimer.html",legalpages.TRUST_UPDATED_ISO,"0.5","yearly"),("editorial-policy.html",legalpages.TRUST_UPDATED_ISO,"0.5","monthly"),("site-updates.html",legalpages.TRUST_UPDATED_ISO,"0.5","weekly"),("roblox-the-forge.html",TODAY,"0.7","weekly"),("roblox-fisch.html",_FISCH_HUB_MOD,"0.7","weekly")] + \
       [(v[0],TH.UPDATED_ISO if k=="Tips" else max([TODAY]+[g_mod(g) for g in guides if g["cat"]==k]),"0.7","weekly") for k,v in CATS.items() if v[0]!="guides.html"] + [(g["slug"]+".html",g_mod(g),"0.8","weekly") for g in guides] + \
       [(p, forgewikilib.ORES_LIST_MOD if p == "the-forge-ores.html" else _WIKI_CHECKED, "0.7", "weekly") for p in _WIKI_PATHS] + \
       [(p, fischwikilib.LASTMOD.get(p, _FISCH_CHECKED), "0.7", "weekly") for p in _FISCH_WIKI_PATHS] + \
       [(p, fischwikilib.LASTMOD.get(p, _FISCH2_CHECKED), "0.7", "weekly") for p in _FISCH2_PATHS] + \
       [(p, _SNIPE_CHECKED, "0.7", "weekly") for p in _SNIPE_PATHS] + \
       [(p, _OBH_CHECKED, "0.7", "weekly") for p in _OBH_PATHS] + \
       [(p, _HP_CHECKED, "0.7", "weekly") for p in _HP_PATHS] + \
       [(p, _N99_CHECKED, "0.7", "weekly") for p in _N99_PATHS] + \
       [(p, _RIV_CHECKED, "0.7", "weekly") for p in _RIV_PATHS] + \
       [(p, _AM_CHECKED, "0.7", "weekly") for p in _AM_PATHS] + \
       [(p, _A51_CHECKED, "0.7", "weekly") for p in _A51_PATHS] + \
       [(p, IPL.BY_KEY_PATH[p]["checked_iso"], "0.6", "weekly") for p in IPL.INDEXED_PATHS] + \
       [(p, d, "0.6", "weekly") for p, d in IH.INDEXED]
urls = [u for u in urls if (u[0] or "index.html") not in NOINDEX]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url><loc>{BASE}{u}</loc><lastmod>{d}</lastmod><changefreq>{c}</changefreq><priority>{p}</priority></url>\n" for u,d,p,c in urls) + "</urlset>\n"
write("sitemap.xml", sm)
_AI_BOTS = (
    "OAI-SearchBot", "ChatGPT-User", "GPTBot", "PerplexityBot", "Perplexity-User",
    "ClaudeBot", "Claude-SearchBot", "Google-Extended", "Applebot-Extended", "Bingbot",
)
_robots = "User-agent: Mediapartners-Google\nAllow: /\n\n"
_robots += "".join(f"User-agent: {b}\nAllow: /\n\n" for b in _AI_BOTS)
_robots += f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n"
write("robots.txt", _robots)

_llms_wikis = "\n".join(
    f"- [{n} wiki]({BASE}{GAME_HUBS[n]}): Full written wiki for {n} on Roblox Guides."
    for n in GAME_HUB_NAMES if n in GAME_HUBS
)
_llms_items = "".join(f"- [{i['name']} Roblox item guide]({BASE}{i['slug']}): Price checked {i['checked_human']} and how to get it.\n" for i in IPL.ITEMS if i.get("indexed"))
_llms_items = (f"- [Roblox items]({BASE}{IL.SLUG}): How the Roblox Marketplace works, what avatar items cost in Robux and how to get them, including free items.\n" if IL.INDEXED else "") + _llms_items
_llms_items += "".join(f"- [{c['label']} on Roblox Guides]({BASE}{c['slug']}): Every Roblox {c['label'].lower()} item guide, with prices and how to get each.\n" for c in IH.cats_in_use() if c.get("indexed"))
_llms_items += f"- [How to get free items on Roblox]({BASE}how-to-get-free-items-roblox.html): Marketplace Free filter steps, free Roblox-made items, free UGC limiteds, promo codes and scams to avoid.\n"
_llms_items += f"- [How to get off-sale Roblox items]({BASE}how-to-get-off-sale-roblox-items.html): Limited vs plain off-sale items, buying from resellers, RAP, trading rules, event items and scams to avoid.\n"
_llms_items += f"- [Fisch Fischmas 3 update]({BASE}fisch-fischmas-3-update.html): The December 12, 2026 Fisch Christmas update: North Pole, Santa questline, Peppermints, 47 new fish, relics and codes.\n"
_llms_items += f"- [New Fisch rods in Fischmas 3]({BASE}fisch-fischmas-3-rods.html): Nutcracker Caster and Gift Rod stats and abilities, plus how to get Santa's Wishkeeper and the Snowman Rod.\n"
write("llms.txt", f"""# Roblox Guides

> Independent Roblox codes, game wikis and written guides from Fridge, the written companion to the Fridge YouTube channel.

Roblox Guides (https://robloxguides.org/) publishes working-code lists, game wikis and step-by-step guides. It is not affiliated with Roblox Corporation or with any game developer. A code, stat or date is published as fact only when at least two independent sources agree. Codes pages are rechecked and show a last-checked date.

Fridge has been an independent YouTube creator since August 2025. The Fridge channel, https://www.youtube.com/@Fridgetherealone, grew from 0 to 30,000+ subscribers and covers Roblox games such as Fisch, Scrooms, Steal an Egg, Anime Dice and The Forge.

## Key pages

- [All Roblox codes]({BASE}{CBL.HUB_SLUG}.html): Working and expired codes, listed only when two sources agree.
- [Roblox promo codes]({BASE}roblox-promo-codes.html): Platform promo codes from Roblox itself, redeemed at roblox.com/redeem, with working, disputed and expired lists.
- [Games]({BASE}games.html): Every game the site covers, including game wikis.
{_llms_items}- [Guides]({BASE}guides.html): Searchable walkthroughs, event pages, tips and Roblox help.
- [Macros]({BASE}tag-macro.html): What macros are, with a Roblox Terms of Use and malware warning.

## Newest codes pages

- [Anime Pixel Legends codes]({BASE}anime-pixel-legends-codes.html): Working codes with their level 25 requirement, checked December 28.
- [100 Miles Down the River codes]({BASE}100-miles-down-the-river-codes.html): Working codes for the Starlight Otter pet and Embers.
- [Stand Out codes]({BASE}stand-out-codes.html): Working codes for free Arrows and Dalas, and how to redeem on the in-game phone.
- [Criminal Simulator codes]({BASE}criminal-simulator-codes.html): Working codes for free Cash.

## Game wikis

{_llms_wikis}

## About the site

- [About]({BASE}about.html): Who runs Roblox Guides and how pages are researched.
- [Editorial and corrections policy]({BASE}editorial-policy.html): The two-source rule, dating, and how to send a correction.
- [Contact]({BASE}contact.html): Public email for corrections and questions.
- [Sitemap]({BASE}sitemap.xml): Every indexable URL on the site.
""")

_indexnow_key = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "indexnow.key"), encoding="utf-8").read().strip()
write(_indexnow_key + ".txt", _indexnow_key + "\n")

write("ads.txt", """# ads.txt for robloxguides.org
google.com, pub-6703417075646187, DIRECT, f08c47fec0942fa0
""")

# ---------- assets ----------
os.makedirs(os.path.join(OUT,"assets"), exist_ok=True)
write("assets/style.min.css", minify_css(CSS))
write("assets/site.js", JS)
write("assets/codes-hub.js", CBL.JS)
write("assets/guides-hub.js", GL.JS)
write(IH.JS_PATH, IH.JS)
write(IH.INDEX_PATH, IH.index_json())
write("assets/logo.svg", LOGO_SVG)
write("assets/favicon.svg", FAVICON_SVG)
write("site.webmanifest", '{"name":"Roblox Guides","short_name":"Roblox Guides","icons":[{"src":"/assets/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/assets/icon-512.png","sizes":"512x512","type":"image/png"}],"theme_color":"#ffb020","background_color":"#0a0f14","display":"browser","start_url":"/"}')
write(".nojekyll", "")
json.dump(report, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"seo-report.json"),"w"), indent=1)
for r in report: print(r["slug"], "T",r["title_len"], "D",r["desc_len"], "W",r["words"], "kw",r["occ"], r["density"], "first100",r["kw_first100"], "links",r["body_links"])
# ---------- guides -> blog pass (schema BlogPosting + Blog UI labels; Daniel, December 17, 2026) ----------
import bloglib as BL
print("blog pass:", BL.apply(OUT))

# ---------- noindex link cleanup (noindexlinks.py; December 19, 2026) ----------
import noindexlinks as NIL
_nil = NIL.apply(OUT)
print("noindex link cleanup:", {k: v for k, v in _nil.items() if k != "changed_pages"}, "pages:", len(_nil["changed_pages"]))

from validate_jsonld import validate_site
validate_site(OUT, BASE)
