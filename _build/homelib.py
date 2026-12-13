"""Homepage (index.html) layout (Dec 9, 2026 reboot): codes-first hero with a codes board, game wiki launcher, most read + just updated lists, codes by game, channel band, about + FAQ. build.py calls build_home(env) after the guides, codes and games data exist.
Slug lists live here so the page can be re-curated without touching build.py."""

import re, os, glob, json
import codeshublib as CBL
HOME_FAQ = []   # (question, plain-text answer) pairs; build.py turns them into FAQPage JSON-LD
HOME_MOD = "2026-12-09"              # last time the homepage layout/content was edited (ISO, shown as Last updated)
HOME_MOD_HUMAN = "December 9, 2026"
HOME_MOD_TZ = "2026-12-09T21:30:00-05:00"   # same edit, with a timezone, for dateModified in JSON-LD
ITEMS_SLUG = "roblox-items.html"
BOARD_ROWS = 6   # games listed on the hero codes board (most working codes first)
_YT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "youtube_upload_dates.json")
try:
    with open(_YT_PATH) as _f:
        YT_DATES = json.load(_f)   # video id -> upload time, used to pick the channel band videos
except OSError:
    YT_DATES = {}
TRENDING_CHECKED_HUMAN = "December 4, 2026"   # date the trending picks were checked against Roblox's charts

TRENDING_CARDS = ["snipe-for-animals-guide", "snipe-for-animals-codes", "anime-crusaders-x-codes"]
TRENDING_MORE = ["sols-rng-ado-event-guide", "sols-rng-codes"]
CODES_CARDS = ["anime-dice-codes", "huzz-valley-codes", "rivals-codes", "the-forge-codes", "fisch-codes", "99-nights-in-the-forest-codes"]
HERO_SHOT = "shots/steal-an-egg-race-rally-lineup.webp"   # frame from Fridge's own Steal an Egg video (path relative to assets/style.min.css)
POPULAR_CARDS = ["unlock-fps-roblox", "the-forge-armor-guide", "blox-fruits-codes", "murder-mystery-2-codes",
                 "equip-multiple-accessories-roblox", "the-forge-races-guide"]
POPULAR_MORE = ["roblox-shaders", "fisch-macro", "the-forge-ores"]
GAMES_VISIBLE = 16
# File-name prefix of each game wiki's pages, used to count how many pages a wiki holds on disk.
WIKI_PREFIX = {"Adopt Me!": "adopt-me-", "Fisch": "fisch-", "The Forge": "the-forge-", "99 Nights in the Forest": "99-nights-in-the-forest-",
               "RIVALS": "rivals-", "Road to Area 51": "road-to-area-51-", "Half Punch": "half-punch-", "Snipe For Animals": "snipe-for-animals-", "One Block Horrors But Gun": "one-block-horrors-but-gun-"}
POPULAR_NOW_CHECKED = "December 8, 2026"   # last day of the 7-day page-view window below (site analytics, read Dec 9, 2026)
# Ranked by page views Dec 2-8, 2026 (GA4), content pages only: the homepage, hubs, tag pages, game wiki hubs and the codes hub are excluded.
# (slug, short title, label, game for the icon or None)
POPULAR_NOW = [
    ("fisch-rods", "Fisch rods list", "Reference", "Fisch"),
    ("fisch-best-rods", "Best Fisch rods", "Guide", "Fisch"),
    ("roblox-christmas-event-2026-leak", "Roblox Christmas event 2026", "Event", None),
    ("steal-an-egg-codes", "Steal an Egg codes", "Codes", "Steal an Egg"),
    ("fisch-mutations", "Fisch mutations", "Reference", "Fisch"),
    ("murder-mystery-2-codes", "Murder Mystery 2 codes", "Codes", "Murder Mystery 2"),
]
EVENT_SLUG = "roblox-christmas-event-2026-leak"
EVENT_CHECKED_HUMAN = "December 6, 2026"
CODES_HUB = "roblox-codes-november-2026"   # slug kept so the live URL does not change

# (tag page, heading, blurb). Blurbs only state what each page type does.
TOPICS = [
    ("tag-codes.html", "Codes", "Every codes page lists a code as working only when two sources agree."),
    ("guides.html", "Guides", "The whole library: step-by-step walkthroughs, tips and event pages. Search or filter by game or topic."),
    ("tag-events.html", "Events", "Event coverage that separates confirmed details from leaks and rumors."),
    ("tag-tips.html", "Tips", "Short, practical pages: speed and leveling tricks and safe ways to fix FPS and lag."),
    ("games.html", "Games", "Every game we cover, with its game wiki, walkthroughs or codes page, and official icons."),
    ("tag-macro.html", "Macros", "Our #1 macro pick, ExoPanda, plus setup guides, Fisch macro rules and auto clicker pages."),
]
TOPIC_CAT = {"Codes": "Codes", "Events": "Events", "Tips": "Tips", "Macros": "Macro"}

# Inline stroke icons for guides that have neither a video thumbnail nor a game icon.
_ICONS = {
 "Tips": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 "Guides": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M8 7h7M8 11h7"/>',
 "Codes": '<path d="M3 8a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v2a2 2 0 0 0 0 4v2a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-2a2 2 0 0 0 0-4z"/><path d="M14 6v12" stroke-dasharray="2 2"/>',
 "Events": '<path d="m12 3 2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.5 6.6 19.5l1.2-6L3.3 9.3l6.1-.7z"/>',
 "Macro": '<path d="m5 3 14 8-6 1.5L10 19z"/>',
 "Items": '<path d="M7 7V6a5 5 0 0 1 10 0v1"/><path d="M4 7h16l-1 13H5z"/>',
 "Guides2": '<path d="M12 6c-2-1.5-5-2-8-1.5v14c3-.5 6 0 8 1.5 2-1.5 5-2 8-1.5v-14c-3-.5-6 0-8 1.5z"/><path d="M12 6v14"/>',
 "Games": '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
}

CSS = r"""
/* ===== Homepage polish (scoped to body.home unless noted) ===== */
:root{--hl:rgba(255,255,255,.07);--hl2:rgba(255,255,255,.12);--ok:#4ade80;--bad:#f87171;--warn:#fbbf24;--sh:0 1px 2px rgba(0,0,0,.35),0 8px 24px rgba(0,0,0,.18)}
/* shared header and footer: quieter, less orange (applies site-wide) */
header.top{background:rgba(10,15,20,.88);border-bottom:1px solid var(--hl)}
header.top .bar{padding:10px 16px}
nav.main a{border-radius:8px;font-weight:600;font-size:.93rem;padding:7px 11px}
nav.main a:hover,nav.main a[aria-current=page]{color:#fff;background:var(--hl)}
nav.main a[aria-current=page]{box-shadow:inset 0 -2px 0 var(--acc)}
nav.main .nav-dd-label{border-radius:8px}
nav.main a.nav-dd-link{border-radius:8px 0 0 8px}nav.main .nav-dd-btn{border-radius:0 8px 8px 0}
nav.main .nav-dd-label:hover,nav.main .nav-dd:hover>.nav-dd-label,nav.main .nav-dd:focus-within>.nav-dd-label,nav.main .nav-dd.is-open>.nav-dd-label,nav.main .nav-dd-label.is-current{color:#fff;background:var(--hl)}
form.hs input{border-radius:10px;border-color:var(--hl2);background:rgba(255,255,255,.04)}
footer.site{margin-top:72px;background:#0c1218;border-top:1px solid var(--hl);padding:44px 0 34px}
footer.site .cols{gap:32px}
footer.site h2{font-size:.78rem;text-transform:uppercase;letter-spacing:.09em;color:var(--mut);font-weight:700;margin:0 0 12px}
footer.site li{margin:6px 0}footer.site a{text-decoration:none}footer.site a:hover{text-decoration:underline;color:#fff}
footer.site .legal-nav a{text-decoration:none}
footer.site .wrap.legal{border-top:0;margin-top:26px;padding-top:0}
footer.site .wrap.legal:before{content:"";display:block;border-top:1px solid var(--hl);margin-bottom:20px}
footer.site .btn.yt-sub{font-size:.92rem;padding:8px 18px;border-width:1.5px}
/* hide the animated particle canvas on the homepage */
body.home .bg-fx{display:none}
body.home{line-height:1.6}
/* hero */
.hh{position:relative;isolation:isolate;overflow:hidden;border-bottom:1px solid var(--hl);padding:44px 0 36px;background:#0a0f14}
.hh:before{content:"";position:absolute;inset:-12px;z-index:-2;background:url(HERO_SHOT) center 40%/cover no-repeat;filter:blur(5px) saturate(1.15);opacity:.5}
.hh:after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(10,15,20,.97) 0,rgba(10,15,20,.88) 48%,rgba(10,15,20,.55) 100%),linear-gradient(0deg,#0a0f14 0,rgba(10,15,20,0) 40%)}
.hh .wrap{max-width:var(--max)}
.hh-in{max-width:640px}
.hh-kicker{margin:0 0 14px;font-size:.78rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--acc)}
.hh h1{font-size:clamp(2rem,6vw,3rem);line-height:1.08;letter-spacing:-.025em;font-weight:800;margin:0 0 14px}
.hh h1 b{color:var(--acc)}
.hh-lede{margin:0 0 24px;color:#cbd8e3;font-size:1.08rem;line-height:1.6;max-width:56ch}
.hh-search{display:flex;gap:8px;max-width:540px;margin:0 0 16px}
.hh-search input{flex:1;min-width:0;height:48px;background:rgba(10,15,20,.7);border:1px solid var(--hl2);color:var(--txt);border-radius:10px;padding:0 16px;font:inherit}
.hh-search input::placeholder{color:#8ea3b5}
.hh-search input:focus{outline:2px solid var(--acc);border-color:transparent}
.hh-search button{height:48px;border:0;cursor:pointer;border-radius:10px;background:var(--acc);color:var(--ink);font:inherit;font-weight:800;padding:0 22px}
.hh-search button:hover{background:var(--acc2)}
.hh-links{margin:0 0 26px;font-size:.92rem;color:var(--mut);display:flex;flex-wrap:wrap;gap:4px 18px}
.hh-links a{color:#e6eef5;text-decoration:none;font-weight:600}.hh-links a:hover{color:var(--acc)}
.hh-foot{display:flex;flex-wrap:wrap;align-items:center;gap:12px 20px}
.hh .btn.yt-sub{margin:0;font-size:.92rem;padding:8px 18px;border-width:1.5px}
.hh-meta{margin:0;font-size:.84rem;color:var(--mut)}.hh-meta a{color:#cbd8e3}.hh-meta strong{color:#cbd8e3;font-weight:600}
/* sections */
.sx{margin:44px 0 0}
.sx-h{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding-bottom:12px;margin-bottom:16px;border-bottom:1px solid var(--hl)}
.sx-h h2{margin:0;font-size:1.35rem;font-weight:800;letter-spacing:-.015em;line-height:1.2}
.sx-all{font-size:.88rem;font-weight:700;color:var(--mut);text-decoration:none;white-space:nowrap}
.sx-all span{color:var(--acc);display:inline-block;transition:transform .15s}
.sx-all:hover{color:#fff}.sx-all:hover span{transform:translateX(3px)}
.sx-intro{margin:-2px 0 16px;color:var(--mut);font-size:.93rem;max-width:70ch}
.sx-also{margin:18px 0 0;font-size:.9rem;color:var(--mut)}.sx-also a{color:#cbd8e3;font-weight:600;text-decoration:none;border-bottom:1px solid var(--hl2)}.sx-also a:hover{color:var(--acc);border-color:var(--acc)}
/* cards: one component, row layout on phones, stacked from 640px */
.hgrid{display:grid;gap:12px;grid-template-columns:1fr}
.hc{position:relative;display:flex;align-items:stretch;gap:14px;background:var(--card);border:1px solid var(--hl);border-radius:14px;padding:10px;box-shadow:var(--sh);transition:transform .18s,border-color .18s,box-shadow .18s}
.hc:hover,.hc:focus-within{transform:translateY(-2px);border-color:rgba(255,176,32,.4);box-shadow:0 2px 4px rgba(0,0,0,.4),0 14px 32px rgba(0,0,0,.3)}
.hc-m{position:relative;flex:0 0 112px;align-self:flex-start;aspect-ratio:16/9;border-radius:9px;overflow:hidden;background:#0b1118;display:block}
.hc-m>img{width:100%;height:100%;object-fit:cover;transition:transform .35s}
.hc:hover .hc-m>img{transform:scale(1.04)}
.hc-art{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;background:#0b1118}
.hc-art .bg{position:absolute;inset:-20%;width:140%;height:140%;object-fit:cover;filter:blur(14px) brightness(.5) saturate(1.3)}
.hc-art .fg{position:relative;height:72%;width:auto;aspect-ratio:1;border-radius:18%;box-shadow:0 4px 14px rgba(0,0,0,.5);object-fit:cover}
.hc-art.ic{background:linear-gradient(135deg,#16222e,#0e1620)}
.hc-art.ic svg{width:34%;height:auto;fill:none;stroke:#9fb3c4;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round;opacity:.9}
.hc-b{display:flex;flex-direction:column;gap:5px;min-width:0;flex:1;padding:2px 4px 2px 0}
.hc-k{display:flex;flex-wrap:wrap;align-items:center;gap:2px 10px;font-size:.72rem;font-weight:700;letter-spacing:.07em;text-transform:uppercase;color:var(--mut)}
.hc-k .ok{color:var(--ok)}.hc-k .no{color:var(--bad)}
.hc h3{margin:0;font-size:.98rem;line-height:1.3;font-weight:700;letter-spacing:-.005em}
.hc h3 a{color:var(--txt);text-decoration:none}
.hc h3 a:after{content:"";position:absolute;inset:0;border-radius:14px}
.hc h3 a:hover{color:#fff}
.hc-d,.hc-u{display:none}
.hc-u{font-size:.78rem;color:var(--mut);margin-top:auto}
.hc-d{margin:0;font-size:.88rem;line-height:1.5;color:#b3c4d2;display:none;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.hc--row{flex-direction:row}
.hc--row .hc-d{display:none}
/* games */
body.home .game-icons{margin:0;grid-template-columns:repeat(4,1fr);gap:18px 12px}
body.home .game-icon-art{border-radius:16px;border-color:var(--hl);box-shadow:var(--sh)}
body.home .game-icon-meta{display:none}
body.home .game-icon-name{font-weight:600;font-size:.8rem;color:#cbd8e3}
.more-games{margin-top:18px}
.more-games summary{cursor:pointer;display:inline-block;font-weight:700;font-size:.9rem;color:var(--mut);padding:8px 0;list-style:none}
.more-games summary::-webkit-details-marker{display:none}
.more-games summary:hover{color:#fff}.more-games summary:before{content:"+ ";color:var(--acc)}
.more-games[open] summary:before{content:"– "}
.more-games .game-icons{margin-top:16px}
.credit{margin:18px 0 0;font-size:.78rem;color:#7f93a4}
/* topics */
.tiles{display:grid;gap:12px;grid-template-columns:1fr 1fr}
.tile{display:flex;flex-direction:column;gap:4px;background:var(--card);border:1px solid var(--hl);border-radius:14px;padding:16px 16px 14px;text-decoration:none;color:var(--txt);box-shadow:var(--sh);transition:transform .18s,border-color .18s}
.tile:hover,.tile:focus-visible{transform:translateY(-2px);border-color:rgba(255,176,32,.4)}
.tile h3{margin:0;font-size:1rem;font-weight:700;display:flex;justify-content:space-between;align-items:baseline;gap:8px}
.tile h3 small{white-space:nowrap;font-size:.74rem;font-weight:600;color:var(--mut)}
.tile p{display:none;margin:0;font-size:.86rem;line-height:1.5;color:#b3c4d2;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
/* about */
.about{display:grid;gap:22px;background:linear-gradient(180deg,rgba(255,255,255,.035),rgba(255,255,255,.015));border:1px solid var(--hl);border-radius:16px;padding:24px 20px}
.about h2{margin:0;font-size:1.35rem;font-weight:800;letter-spacing:-.015em}
.about .ab-h{display:flex;align-items:center;gap:14px;margin-bottom:12px}.about .ab-h img{border-radius:12px;flex:none}
.about p{margin:0 0 16px;color:#cbd8e3;font-size:.96rem}
.about .ab-cta{display:flex;flex-wrap:wrap;gap:10px;align-items:center}.about .ab-cta .btn{margin:0;font-size:.92rem;padding:9px 18px}
.about .btn.ghost{color:#e6eef5;border-color:var(--hl2)}.about .btn.ghost:hover{color:#fff;border-color:var(--acc);background:transparent}
.about ul{margin:0;padding:0;list-style:none;display:grid;gap:12px;font-size:.9rem;color:#b3c4d2}
.about li{padding-left:22px;position:relative}.about li:before{content:"";position:absolute;left:2px;top:.55em;width:7px;height:7px;border-radius:50%;background:var(--acc)}
.about li a{color:#e6eef5}
@media(min-width:640px){
.hgrid{grid-template-columns:repeat(3,1fr);gap:18px}
.hc:not(.hc--row){flex-direction:column;gap:0;padding:0;overflow:hidden}
.hc:not(.hc--row) .hc-m{flex:none;width:100%;border-radius:0;align-self:stretch}
.hc:not(.hc--row) .hc-b{padding:16px 18px 18px;gap:8px}
.hc:not(.hc--row) h3{font-size:1.05rem}
.hc:not(.hc--row) .hc-d{display:-webkit-box}
.hc:not(.hc--row) .hc-u{display:block}
.hc:not(.hc--row) h3 a:after{border-radius:14px}
.hgrid.rows{grid-template-columns:repeat(2,1fr);gap:14px}
.hc--row .hc-m{flex-basis:152px}
.hc--row h3{font-size:1rem}
body.home .game-icons{grid-template-columns:repeat(4,1fr)}
.tiles{grid-template-columns:repeat(3,1fr);gap:16px}
.tile p{display:-webkit-box}
.about{padding:30px 32px}
}
@media(min-width:900px){
.hh{padding:60px 0 52px}
.hh:after{background:linear-gradient(90deg,rgba(10,15,20,.97) 0,rgba(10,15,20,.82) 42%,rgba(10,15,20,.35) 100%),linear-gradient(0deg,#0a0f14 0,rgba(10,15,20,0) 35%)}
.sx{margin-top:64px}
body.home .game-icons{grid-template-columns:repeat(8,1fr);gap:22px 16px}
.about{grid-template-columns:1.4fr 1fr;gap:48px;align-items:center}
}
/* hero art: floating channel avatar (hidden below 900px so it never crowds the text) */
.hh-art{display:none}
.hh .wrap{position:relative}
@media(min-width:900px){
.hh-art{display:block;position:absolute;right:24px;top:50%;width:380px;height:380px;margin-top:-190px;transform:scale(var(--s,.6));transform-origin:right center;pointer-events:none}
.ha-fx,.ha-av{position:absolute;left:50%;top:50%}
.ha-fx{width:0;height:0}
.ha-glow{position:absolute;left:-190px;top:-190px;width:380px;height:380px;border-radius:50%;background:radial-gradient(circle,rgba(255,176,32,.34) 0,rgba(255,176,32,.12) 42%,rgba(255,176,32,0) 68%);animation:ha-pulse 6s ease-in-out infinite}
.ha-ring{position:absolute;left:-118px;top:-118px;width:236px;height:236px;border-radius:50%;border:2px dashed rgba(255,201,102,.55);animation:ha-spin 60s linear infinite}
.ha-ring.r2{left:-132px;top:-132px;width:264px;height:264px;border:1px solid rgba(255,255,255,.14);border-top-color:rgba(255,176,32,.75);border-right-color:rgba(255,176,32,.35);animation:ha-spin 22s linear infinite reverse}
.ha-orbit{position:absolute;left:0;top:0;width:0;height:0;animation:ha-spin 38s linear infinite}
.ha-orbit.rev{animation-duration:64s;animation-direction:reverse}
.ha-slot{position:absolute;left:0;top:0;width:0;height:0;transform:rotate(var(--a)) translateX(var(--r))}
.ha-un{position:absolute;left:0;top:0;width:0;height:0;transform:rotate(calc(var(--a) * -1))}
.ha-it{position:absolute;display:block;width:var(--sz);height:var(--sz);margin:calc(var(--sz) / -2) 0 0 calc(var(--sz) / -2);animation:ha-spin 38s linear infinite reverse;filter:drop-shadow(0 4px 8px rgba(0,0,0,.45))}
.ha-orbit.rev .ha-it{animation-duration:64s;animation-direction:normal}
.ha-it.chip{width:0;height:0;margin:0}
.ha-chip{position:absolute;left:0;top:0;transform:translate(-50%,-50%);display:block;white-space:nowrap;font:800 .72rem/1 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.08em;color:#fff;background:#0b1118;border:1px solid rgba(255,255,255,.22);border-left:3px solid var(--acc);border-radius:8px;padding:7px 10px;animation:ha-tilt 9s ease-in-out infinite}
.ha-d{position:absolute;display:block;filter:drop-shadow(0 3px 6px rgba(0,0,0,.4));animation:ha-drift 9s ease-in-out infinite}
.ha-d.d1{left:-160px;top:-150px;animation-duration:7s}
.ha-d.d2{left:140px;top:104px;animation-duration:11s;animation-delay:-3s}
.ha-d.d3{left:-176px;top:96px;animation-duration:8s;animation-delay:-5s}
.ha-d.d4{left:150px;top:-128px;animation-duration:12s;animation-delay:-2s}
.ha-av{width:200px;height:200px;margin:-100px 0 0 -100px;border-radius:50%;padding:5px;background:conic-gradient(from 210deg,#ffd98a,#ffb020,#e8890c,#ffc966,#ffd98a);box-shadow:0 0 0 6px rgba(255,176,32,.12),0 0 56px rgba(255,176,32,.42),0 18px 40px rgba(0,0,0,.5);pointer-events:auto;animation:ha-bob 7s ease-in-out infinite;transition:box-shadow .25s}
.ha-av:hover,.ha-av:focus-visible{box-shadow:0 0 0 6px rgba(255,176,32,.28),0 0 76px rgba(255,176,32,.62),0 18px 40px rgba(0,0,0,.5)}
.ha-av img{display:block;width:100%;height:100%;border-radius:50%;object-fit:cover;border:3px solid #0a0f14;background:#0a1626}
}
@media(min-width:960px){.hh-art{--s:.8}}
@media(min-width:1080px){.hh-art{--s:1}}
@keyframes ha-spin{to{transform:rotate(360deg)}}
@keyframes ha-bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-12px)}}
@keyframes ha-pulse{0%,100%{opacity:.8;transform:scale(1)}50%{opacity:1;transform:scale(1.08)}}
@keyframes ha-drift{0%,100%{transform:translate(0,0) rotate(0)}33%{transform:translate(8px,-12px) rotate(14deg)}66%{transform:translate(-6px,8px) rotate(-10deg)}}
@keyframes ha-tilt{0%,100%{rotate:-4deg}50%{rotate:5deg}}
@media(prefers-reduced-motion:reduce){.ha-glow,.ha-ring,.ha-orbit,.ha-it,.ha-chip,.ha-d,.ha-av{animation:none!important}.ha-av{transition:none}}
/* v4: hero stats, game wiki tiles, tidier rhythm */
.hh .cx-stats{margin:0 0 22px}
.hh-links{margin:0 0 20px;gap:8px}
.hh-links a{display:inline-flex;align-items:center;height:32px;padding:0 13px;border:1px solid var(--hl2);border-radius:999px;background:rgba(10,15,20,.55);font-size:.84rem}
.hh-links a:hover{border-color:var(--acc);background:rgba(255,176,32,.08)}
.wk-grid{display:grid;gap:12px;grid-template-columns:1fr 1fr;list-style:none;margin:0;padding:0}
.wk{position:relative;display:flex;flex-direction:column;align-items:flex-start;gap:12px;height:100%;background:var(--card);border:1px solid var(--hl);border-radius:14px;padding:14px;box-shadow:var(--sh);text-decoration:none;color:var(--txt);transition:transform .18s,border-color .18s,box-shadow .18s}
.wk:hover,.wk:focus-visible{transform:translateY(-2px);border-color:rgba(255,176,32,.45);box-shadow:0 2px 4px rgba(0,0,0,.4),0 14px 32px rgba(0,0,0,.3)}
.wk-ic{flex:none;width:64px;height:64px;border-radius:16px;overflow:hidden;display:block;background:var(--bg2);border:1px solid var(--hl2);box-shadow:0 4px 14px rgba(0,0,0,.4)}
.wk-ic img{width:100%;height:100%;object-fit:cover;display:block}
.wk-ph{display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,var(--ph,var(--acc)),var(--accd));color:var(--ink);font-weight:800;font-size:1.2rem}
.wk-t{display:flex;flex-direction:column;gap:3px;min-width:0}
.wk-t b{font-size:1rem;line-height:1.25;font-weight:700;letter-spacing:-.005em}
.wk-t small{font-size:.78rem;color:var(--mut);line-height:1.35}
.wk-go{position:absolute;right:14px;top:14px;color:var(--acc);font-weight:700;opacity:.0;transform:translateX(-4px);transition:opacity .18s,transform .18s}
.wk:hover .wk-go,.wk:focus-visible .wk-go{opacity:1;transform:none}
@media(min-width:640px){.wk-grid{grid-template-columns:repeat(3,1fr);gap:16px}}
@media(min-width:1000px){.wk-grid{grid-template-columns:repeat(4,1fr);gap:16px}.wk{flex-direction:row;align-items:center;padding:16px}.wk-go{top:50%;margin-top:-.7em}}
body.home .sx-intro{max-width:72ch}
@media(max-width:759px){.hh .cx-stats{grid-template-columns:repeat(2,minmax(0,1fr))}.hh .cx-stats li{padding:8px 12px}.hh .cx-stats b{font-size:1.1rem}}
@media(prefers-reduced-motion:reduce){.hc,.tile,.hc-m>img,.sx-all span{transition:none}.hc:hover,.tile:hover{transform:none}}

/* ===== Homepage redesign v5 (all scoped to body.home) ===== */
body.home .hh-kicker{display:inline-flex;align-items:center;gap:8px;padding:5px 12px;border:1px solid rgba(255,176,32,.35);border-radius:999px;background:rgba(255,176,32,.08);font-size:.72rem;letter-spacing:.12em}
body.home .hh-kicker:before{content:"";width:7px;height:7px;border-radius:50%;background:var(--acc);box-shadow:0 0 0 3px rgba(255,176,32,.2)}
body.home .hh h1{font-size:clamp(2.1rem,6.4vw,3.3rem)}
body.home .hh-links{align-items:center;gap:8px;margin:0 0 22px}
body.home .hh-links>span{font-size:.8rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--mut);margin-right:2px}
body.home .hh-links a{display:inline-block;padding:6px 13px;border:1px solid var(--hl2);border-radius:999px;background:rgba(10,15,20,.55);font-size:.86rem;transition:border-color .15s,color .15s,background .15s}
body.home .hh-links a:hover,body.home .hh-links a:focus-visible{border-color:var(--acc);background:rgba(255,176,32,.1);color:#fff}
.hh-cred{display:flex;align-items:center;gap:14px;margin:22px 0 0;padding:12px 14px;max-width:560px;background:rgba(10,15,20,.7);border:1px solid var(--hl2);border-radius:14px}
.hh-cred>img{flex:none;width:48px;height:48px;border-radius:50%;border:2px solid rgba(255,176,32,.55);object-fit:cover;background:#0b1118}
.hh-cred p{margin:0;font-size:.88rem;line-height:1.45;color:#b3c4d2}
.hh-cred strong{color:#fff;font-weight:700}
.hh-cred a{color:#e6eef5;font-weight:600}.hh-cred a:hover{color:var(--acc)}
.hh-cred .btn.yt-sub{flex:none;margin:0 0 0 auto;font-size:.84rem;padding:7px 14px;border-width:1.5px;white-space:nowrap}
body.home .hh-meta{margin-top:12px}
@media(max-width:560px){.hh-cred{flex-wrap:wrap}.hh-cred .btn.yt-sub{margin:0}}
/* popular right now */
.pn{list-style:none;margin:0;padding:0;display:grid;gap:12px;grid-template-columns:1fr;counter-reset:pn}
.pn li{counter-increment:pn;position:relative}
.pn a{position:relative;display:flex;gap:14px;align-items:flex-start;height:100%;padding:14px 14px 14px 12px;background:var(--card);border:1px solid var(--hl);border-radius:14px;box-shadow:var(--sh);text-decoration:none;color:var(--txt);transition:transform .18s,border-color .18s,box-shadow .18s}
.pn a:hover,.pn a:focus-visible{transform:translateY(-2px);border-color:rgba(255,176,32,.45);box-shadow:0 2px 4px rgba(0,0,0,.4),0 14px 32px rgba(0,0,0,.3)}
.pn-n{flex:none;width:30px;font-size:1.6rem;line-height:1;font-weight:800;letter-spacing:-.04em;color:rgba(255,176,32,.9);text-align:center;padding-top:2px}
.pn-n:before{content:counter(pn)}
.pn-ic{flex:none;width:52px;height:52px;border-radius:13px;overflow:hidden;background:#0e1620;border:1px solid var(--hl2);display:flex;align-items:center;justify-content:center}
.pn-ic img{width:100%;height:100%;object-fit:cover;display:block}
.pn-ic svg{width:26px;height:26px;fill:none;stroke:#9fb3c4;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.pn-b{min-width:0;display:flex;flex-direction:column;gap:3px}
.pn-b b{font-size:1rem;line-height:1.3;font-weight:700}
.pn-b small{font-size:.7rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--mut)}
.pn-b p{margin:2px 0 0;font-size:.86rem;line-height:1.5;color:#b3c4d2}
.pn a:hover .pn-b b{color:#fff}
@media(min-width:760px){.pn{grid-template-columns:1fr 1fr;gap:14px}}
/* event spotlight */
.ev{position:relative;display:grid;overflow:hidden;border:1px solid rgba(255,176,32,.3);border-radius:18px;background:linear-gradient(135deg,rgba(255,176,32,.09),rgba(255,255,255,.02) 55%);box-shadow:var(--sh)}
.ev-m{position:relative;display:grid;grid-template-columns:repeat(2,minmax(0,112px));gap:16px;justify-content:center;align-content:center;padding:26px 16px;min-height:200px;overflow:hidden;background:radial-gradient(circle at 25% 20%,rgba(255,255,255,.1),transparent 45%),linear-gradient(135deg,#7a1f2b,#1d4a36)}
.ev-m img{width:100%;height:auto;aspect-ratio:1;border-radius:20%;object-fit:cover;display:block;box-shadow:0 6px 18px rgba(0,0,0,.45);border:2px solid rgba(255,255,255,.22);transition:transform .25s}
.ev:hover .ev-m img{transform:translateY(-3px) rotate(-2deg)}
.ev-flake{position:absolute;right:14px;top:6px;font-size:2.2rem;line-height:1;color:rgba(255,255,255,.35);pointer-events:none}
.ev-b{padding:20px 20px 22px;display:flex;flex-direction:column;gap:12px;align-items:flex-start}
.ev-k{margin:0;font-size:.74rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--acc)}
.ev h2{margin:0;font-size:1.4rem;line-height:1.2;font-weight:800;letter-spacing:-.015em}
.ev h2 a{color:var(--txt);text-decoration:none}.ev h2 a:hover{color:#fff}
.ev p{margin:0;color:#cbd8e3;font-size:.95rem}
.ev ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.ev li{padding:6px 12px;border-radius:999px;border:1px solid var(--hl2);background:rgba(10,15,20,.55);font-size:.8rem;color:#e6eef5;font-weight:600}
.ev li i{font-style:normal;color:var(--ok)}
.ev .btn{margin:4px 0 0;font-size:.92rem;padding:9px 20px}
.ev-s{font-size:.78rem;color:var(--mut)}
@media(min-width:800px){.ev{grid-template-columns:minmax(0,5fr) minmax(0,6fr);align-items:stretch}.ev-m{min-height:100%}.ev-b{padding:30px 32px;justify-content:center}.ev h2{font-size:1.65rem}}
/* faq */
.faq{display:grid;gap:10px;margin-top:6px}
.faq details{background:var(--card);border:1px solid var(--hl);border-radius:12px;transition:border-color .18s}
.faq details:hover,.faq details[open]{border-color:rgba(255,176,32,.35)}
.faq summary{cursor:pointer;list-style:none;padding:14px 44px 14px 16px;font-weight:700;font-size:.97rem;position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:"+";position:absolute;right:16px;top:50%;transform:translateY(-50%);color:var(--acc);font-size:1.3rem;font-weight:700;line-height:1}
.faq details[open] summary:after{content:"–"}
.faq summary:focus-visible{outline:2px solid var(--acc);outline-offset:2px;border-radius:12px}
.faq details p{margin:0;padding:0 16px 16px;color:#b3c4d2;font-size:.92rem;line-height:1.6}
.faq details p a{color:#e6eef5}
/* about / intro text */
body.home .about-wide{background:linear-gradient(180deg,rgba(255,255,255,.035),rgba(255,255,255,.015));border:1px solid var(--hl);border-radius:16px;padding:24px 20px}
body.home .about-wide .ab-h{display:flex;align-items:center;gap:14px;margin-bottom:14px}
body.home .about-wide .ab-h img{border-radius:12px;flex:none}
body.home .about-wide h2{margin:0;font-size:1.4rem;font-weight:800;letter-spacing:-.015em;line-height:1.2}
body.home .about-wide p{margin:0 0 14px;color:#cbd8e3;font-size:.97rem;line-height:1.7;max-width:78ch}
body.home .about-wide p a{color:#fff}
body.home .about-wide .ab-cta{display:flex;flex-wrap:wrap;gap:10px;margin-top:6px}
body.home .about-wide .ab-cta .btn{margin:0;font-size:.92rem;padding:9px 18px}
body.home .about-wide .btn.ghost{color:#e6eef5;border-color:var(--hl2)}body.home .about-wide .btn.ghost:hover{color:#fff;border-color:var(--acc);background:transparent}
.ab-grid{display:grid;gap:26px}
.ab-side{display:grid;gap:12px;align-content:start}
.ab-side h3{margin:0;font-size:.78rem;text-transform:uppercase;letter-spacing:.09em;color:var(--mut);font-weight:700}
.ab-side ul{margin:0;padding:0;list-style:none;display:grid;gap:12px;font-size:.9rem;color:#b3c4d2}
.ab-side li{padding-left:22px;position:relative}.ab-side li:before{content:"";position:absolute;left:2px;top:.55em;width:7px;height:7px;border-radius:50%;background:var(--acc)}
.ab-side li a{color:#e6eef5}
@media(min-width:640px){body.home .about-wide{padding:30px 32px}}
@media(min-width:900px){.ab-grid{grid-template-columns:1.6fr 1fr;gap:48px}}
@media(prefers-reduced-motion:reduce){.pn a,.ev-m img,.hc,.wk,.tile{transition:none}.ev:hover .ev-m img{transform:none}}
.hh-links a.is-feat{border-color:rgba(255,176,32,.6);background:rgba(255,176,32,.12);color:#ffd27a}
body.home .promo-feat{display:flex;flex-wrap:wrap;align-items:center;gap:12px 16px;margin:0 0 18px;padding:14px 16px;border:1px solid rgba(255,176,32,.45);border-radius:14px;background:linear-gradient(135deg,rgba(255,176,32,.12),rgba(255,255,255,.02));text-decoration:none;color:var(--txt);transition:border-color .18s,transform .18s}
body.home .promo-feat:hover,body.home .promo-feat:focus-visible{border-color:var(--acc);transform:translateY(-2px)}
body.home .promo-feat .pf-k{font-size:.72rem;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--acc)}
body.home .promo-feat b{font-size:1rem}
body.home .promo-feat .pf-t{display:flex;flex-direction:column;gap:2px;flex:1;min-width:220px}
body.home .promo-feat small{color:var(--mut);font-size:.84rem}
body.home .promo-feat .pf-code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-weight:700;color:var(--ok);background:rgba(74,222,128,.12);border:1px solid rgba(74,222,128,.35);border-radius:8px;padding:6px 10px}
body.home .promo-feat .pf-go{color:var(--acc);font-weight:700}
/* ===== Homepage reboot, Dec 9 2026: every rule below is scoped to body.home ===== */
body.home .hr-hero{position:relative;overflow:hidden;border-bottom:1px solid var(--line);background:radial-gradient(600px 320px at 88% 10%,rgba(74,222,128,.10),transparent 70%),radial-gradient(520px 300px at 8% 0,rgba(255,176,32,.10),transparent 70%),#0a0f14}
body.home .hr-hero:before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.06) 1px,transparent 1px);background-size:22px 22px;-webkit-mask-image:linear-gradient(180deg,#000,transparent 85%);mask-image:linear-gradient(180deg,#000,transparent 85%);pointer-events:none}
body.home .hr-hero-in{position:relative;display:grid;gap:22px;padding-top:26px;padding-bottom:30px}
body.home .hr-kick{display:flex;align-items:center;gap:8px;margin:0 0 12px;font-size:.88rem;color:var(--mut);font-weight:600}
body.home .hr-kick img{width:28px;height:28px;border-radius:50%;border:1.5px solid var(--acc)}
body.home .hr-kick a{color:var(--txt);text-decoration:none;font-weight:800}body.home .hr-kick a:hover{color:var(--acc)}
body.home .hr-hero h1{margin:0 0 12px;font-size:clamp(2.05rem,7.4vw,3.5rem);line-height:1.04;letter-spacing:-.035em;font-weight:900;max-width:14ch}
body.home .hr-hero h1 em{font-style:normal;color:var(--ok);background:linear-gradient(transparent 72%,rgba(74,222,128,.22) 72%)}
body.home .hr-lede{margin:0 0 18px;color:#c3d2de;font-size:1.04rem;line-height:1.55;max-width:50ch}
body.home .hr-search{display:flex;gap:8px;max-width:520px;margin:0 0 16px}
body.home .hr-search input{flex:1;min-width:0;height:50px;border-radius:12px;border:1px solid #2a3b4c;background:#0f1720;color:var(--txt);font:inherit;padding:0 16px}
body.home .hr-search input::placeholder{color:#8fa4b6}
body.home .hr-search input:focus{outline:2px solid var(--acc);outline-offset:1px;border-color:transparent}
body.home .hr-search button{height:50px;border:0;border-radius:12px;background:var(--acc);color:var(--ink);font:inherit;font-weight:800;padding:0 20px;cursor:pointer}
body.home .hr-search button:hover{background:var(--acc2)}
body.home .hr-doors ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:8px;max-width:560px}
body.home .hr-doors a{position:relative;display:flex;flex-direction:column;align-items:center;gap:5px;padding:10px 4px 9px;border-radius:12px;background:rgba(255,255,255,.035);border:1px solid #1f2e3d;color:#dbe6ef;text-decoration:none;font-size:.82rem;font-weight:700;line-height:1.2;text-align:center;transition:border-color .15s,background .15s}
body.home .hr-doors a:hover,body.home .hr-doors a:focus-visible{border-color:var(--acc);background:rgba(255,176,32,.08);color:#fff}
body.home .hr-doors svg{width:22px;height:22px;fill:none;stroke:var(--acc);stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
body.home .hr-doors i{position:absolute;top:-7px;right:-4px;font-style:normal;font-size:.62rem;font-weight:900;letter-spacing:.05em;text-transform:uppercase;background:var(--ok);color:#052e14;border-radius:999px;padding:1px 6px}
body.home .hr-upd{margin:14px 0 0;font-size:.82rem;color:var(--mut)}body.home .hr-upd time{color:#c3d2de;font-weight:700}
/* codes board */
body.home .hr-board{align-self:start;background:#0f1821;border:1px solid #23364a;border-radius:18px;padding:16px;box-shadow:0 18px 50px rgba(0,0,0,.35)}
body.home .hr-board-top{padding:2px 2px 14px;border-bottom:1px dashed #2a3d50}
body.home .hr-board-k{margin:0 0 6px;font-size:.72rem;font-weight:900;letter-spacing:.14em;text-transform:uppercase;color:var(--mut);display:flex;align-items:center;gap:8px}
body.home .hr-board-k:before{content:"";width:8px;height:8px;border-radius:50%;background:var(--ok);box-shadow:0 0 0 4px rgba(74,222,128,.18)}
body.home .hr-total{margin:0;display:flex;align-items:baseline;flex-wrap:wrap;gap:4px 10px}
body.home .hr-total b{font-size:3rem;line-height:1;font-weight:900;color:var(--ok);letter-spacing:-.03em}
body.home .hr-total b.hr-count{display:inline-block;font-variant-numeric:tabular-nums;font-feature-settings:"tnum" 1;text-align:left}
body.home .hr-total span{font-weight:700;color:#dbe6ef}
body.home .hr-board-s{margin:6px 0 0;font-size:.8rem;color:var(--mut)}
body.home .hr-board-l{margin:12px 2px 6px;font-size:.72rem;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}
body.home .hr-rows{list-style:none;margin:0;padding:0;display:grid;gap:2px}
body.home .hr-rows a{display:flex;align-items:center;gap:10px;padding:6px;border-radius:10px;color:var(--txt);text-decoration:none}
body.home .hr-rows a:hover,body.home .hr-rows a:focus-visible{background:rgba(255,255,255,.05)}
body.home .hr-bn{flex:1;min-width:0;font-weight:700;font-size:.94rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
body.home .hr-ok{flex:none;font-weight:900;color:var(--ok);background:rgba(74,222,128,.1);border:1px solid rgba(74,222,128,.28);border-radius:999px;padding:1px 10px;font-size:.88rem}
body.home .hr-ok small{font-weight:600;font-size:.76rem}
body.home .hr-promo{position:relative;display:grid;grid-template-columns:1fr auto;gap:2px 10px;margin:12px 0 0;padding:11px 14px;border-radius:12px;border:1.5px dashed rgba(255,176,32,.6);background:rgba(255,176,32,.07);color:var(--txt);text-decoration:none}
body.home .hr-promo:hover,body.home .hr-promo:focus-visible{background:rgba(255,176,32,.13);border-style:solid}
body.home .hr-promo-k{font-size:.7rem;font-weight:900;letter-spacing:.12em;text-transform:uppercase;color:var(--acc)}
body.home .hr-promo code{grid-row:2;justify-self:start;margin:4px 0;font:800 1.1rem/1.2 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:var(--ok);letter-spacing:.06em;background:rgba(74,222,128,.1);border:1px solid rgba(74,222,128,.35);border-radius:8px;padding:3px 10px;user-select:all}
body.home .hr-promo-s{grid-row:3;font-size:.78rem;color:var(--mut)}
body.home .hr-promo .hr-go{grid-row:1/4;grid-column:2;align-self:center;color:var(--acc);font-weight:900}
body.home .hr-board-all{display:block;margin:12px 0 0;padding:11px;border-radius:12px;background:var(--ok);color:#052e14;font-weight:800;text-align:center;text-decoration:none}
body.home .hr-board-all:hover{background:#6ee7a0}
/* shared icon */
body.home .hr-ic{flex:none;width:40px;height:40px;border-radius:10px;overflow:hidden;background:#16222e;display:inline-flex;align-items:center;justify-content:center}
body.home .hr-rows .hr-ic{width:36px;height:36px;border-radius:9px}
body.home .hr-ic img,body.home .hr-app-ic img,body.home .hr-chip-ic img{width:100%;height:100%;object-fit:cover;display:block}
body.home .hr-ph{background:var(--ph,#2a3a4a);color:#fff;font-weight:900;font-size:.8rem}
body.home .hr-ic-svg svg{width:22px;height:22px;fill:none;stroke:#b7c7d4;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
/* sections */
body.home .hr-main{padding-top:6px}
body.home .hr-sec{margin:40px 0 0}
body.home .hr-h{display:flex;align-items:baseline;justify-content:space-between;gap:12px;margin:0 0 4px}
body.home .hr-h h2{margin:0;font-size:1.45rem;font-weight:900;letter-spacing:-.02em;line-height:1.2}
body.home .hr-h a{flex:none;font-size:.88rem;font-weight:800;color:var(--acc);text-decoration:none}body.home .hr-h a:hover{color:var(--acc2);text-decoration:underline}
body.home .hr-intro{margin:0 0 14px;color:var(--mut);font-size:.92rem;max-width:68ch}
body.home .hr-about-l>p.hr-note,body.home .hr-note{margin:14px 0 0;font-size:.86rem;color:var(--mut)}body.home .hr-note a{color:#dbe6ef}
/* game wiki launcher */
body.home .hr-apps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:16px 10px}
body.home .hr-app{display:flex;flex-direction:column;align-items:center;text-align:center;gap:4px;color:var(--txt);text-decoration:none}
body.home .hr-app-ic{width:100%;max-width:120px;aspect-ratio:1;border-radius:24%;overflow:hidden;background:#16222e;box-shadow:0 8px 22px rgba(0,0,0,.45);margin-bottom:4px;transition:transform .18s,box-shadow .18s;display:flex;align-items:center;justify-content:center}
body.home .hr-app:hover .hr-app-ic,body.home .hr-app:focus-visible .hr-app-ic{transform:translateY(-3px) scale(1.03);box-shadow:0 0 0 2px var(--acc),0 12px 26px rgba(0,0,0,.5)}
body.home .hr-app b{font-size:.84rem;line-height:1.2;font-weight:800;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
body.home .hr-app small{font-size:.74rem;color:var(--mut);line-height:1.35}body.home .hr-app small span{display:block;color:var(--ok);font-weight:700}
/* two lists */
body.home .hr-two{display:grid;gap:34px}
body.home .hr-list{list-style:none;margin:0;padding:0;border:1px solid var(--line);border-radius:16px;background:#0f1720;overflow:hidden}
body.home .hr-list li+li{border-top:1px solid var(--line)}
body.home .hr-list a{display:flex;align-items:center;gap:12px;padding:11px 14px;color:var(--txt);text-decoration:none}
body.home .hr-list a:hover,body.home .hr-list a:focus-visible{background:rgba(255,255,255,.04)}
body.home .hr-list a:hover b{color:var(--acc)}
body.home .hr-t{display:flex;flex-direction:column;min-width:0}
body.home .hr-t b{font-size:.96rem;line-height:1.3;font-weight:800}
body.home .hr-t small{font-size:.8rem;color:var(--mut)}
body.home .hr-n{flex:none;width:22px;text-align:center;font-weight:900;font-size:1.15rem;color:var(--acc)}
/* code chips */
body.home .hr-chips{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
body.home .hr-chips a{display:inline-flex;align-items:center;gap:7px;padding:4px 5px 4px 4px;border-radius:999px;border:1px solid var(--line);background:#0f1720;color:#dbe6ef;font-size:.86rem;font-weight:700;text-decoration:none;line-height:1.2}
body.home .hr-chips a:hover,body.home .hr-chips a:focus-visible{border-color:rgba(74,222,128,.6);color:#fff}
body.home .hr-chip-ic{flex:none;width:24px;height:24px;border-radius:50%;overflow:hidden;background:#16222e;display:inline-flex;align-items:center;justify-content:center;font-size:.6rem}
body.home .hr-chips b{color:var(--ok);background:rgba(74,222,128,.12);border-radius:999px;padding:1px 8px;font-size:.78rem}
/* channel band */
body.home .hr-chan{display:grid;gap:20px;padding:20px;border-radius:20px;border:1px solid #3a2224;background:linear-gradient(135deg,rgba(255,78,69,.12),rgba(255,78,69,.02) 55%),#0f1720}
body.home .hr-chan-me{display:flex;gap:16px;align-items:flex-start}
body.home .hr-chan-av{flex:none;width:72px;height:72px;border-radius:50%;border:3px solid #ff4e45}
body.home .hr-chan-k{margin:0;font-size:.72rem;font-weight:900;letter-spacing:.12em;text-transform:uppercase;color:#ff8a84}
body.home .hr-chan h2{margin:2px 0 6px;font-size:1.45rem;font-weight:900;letter-spacing:-.02em}
body.home .hr-chan-me p{margin:0 0 12px;color:#c3d2de;font-size:.94rem}
body.home .hr-chan-cta{display:flex;flex-wrap:wrap;gap:10px}
body.home .hr-sub,body.home .hr-ghost{display:inline-block;padding:9px 18px;border-radius:999px;font-weight:800;font-size:.92rem;text-decoration:none}
body.home .hr-sub{background:#ff4e45;color:#fff}body.home .hr-sub:hover{background:#ff6a62}
body.home .hr-ghost{border:1.5px solid #3b4d5e;color:#e6eef5}body.home .hr-ghost:hover{border-color:#fff}
body.home .hr-vids{list-style:none;margin:0;padding:0;display:grid;gap:12px}
body.home .hr-vids a{display:grid;grid-template-columns:128px 1fr;grid-template-rows:auto 1fr;gap:2px 12px;color:var(--txt);text-decoration:none}
body.home .hr-vt{grid-row:1/3;position:relative;aspect-ratio:16/9;border-radius:10px;overflow:hidden;background:#000}
body.home .hr-vt img{width:100%;height:100%;object-fit:cover;display:block}
body.home .hr-vt i{position:absolute;left:50%;top:50%;width:34px;height:24px;margin:-12px 0 0 -17px;border-radius:7px;background:rgba(255,78,69,.92)}
body.home .hr-vt i:after{content:"";position:absolute;left:13px;top:6px;border-left:10px solid #fff;border-top:6px solid transparent;border-bottom:6px solid transparent}
body.home .hr-vids b{font-size:.9rem;line-height:1.3;font-weight:800;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
body.home .hr-vids small{font-size:.78rem;color:var(--mut)}
body.home .hr-vids a:hover b{color:var(--acc)}
/* about + faq */
body.home .hr-about{display:grid;gap:28px;padding-top:30px;border-top:1px solid var(--line)}
body.home .hr-about h2{margin:0 0 10px;font-size:1.3rem;font-weight:900;letter-spacing:-.015em}
body.home .hr-about-l>p{color:#c3d2de;font-size:.95rem;margin:0 0 14px}body.home .hr-about-l a{color:#fff}
body.home .hr-trust{list-style:none;margin:0;padding:0;display:grid;gap:10px}
body.home .hr-trust li{position:relative;padding-left:26px;font-size:.92rem;color:#b3c4d2}
body.home .hr-trust li:before{content:"✓";position:absolute;left:0;top:0;width:18px;height:18px;border-radius:50%;background:rgba(74,222,128,.15);color:var(--ok);font-size:.72rem;font-weight:900;display:flex;align-items:center;justify-content:center;margin-top:3px}
body.home .hr-trust b{color:#e6eef5}
body.home .hr-faq details{border-bottom:1px solid var(--line)}
body.home .hr-faq summary{cursor:pointer;list-style:none;padding:12px 28px 12px 0;font-weight:800;font-size:.95rem;position:relative}
body.home .hr-faq summary::-webkit-details-marker{display:none}
body.home .hr-faq summary:after{content:"+";position:absolute;right:4px;top:8px;font-size:1.3rem;color:var(--acc);font-weight:700}
body.home .hr-faq details[open] summary:after{content:"–"}
body.home .hr-faq p{margin:0 0 14px;color:#b3c4d2;font-size:.92rem}body.home .hr-faq p a{color:#fff}
@media(max-width:959px){body.home .hr-hero-l{display:contents}body.home .hr-kick{order:1}body.home .hr-hero h1{order:2;margin:0}body.home .hr-lede{order:3;margin:0}body.home .hr-search{order:4;margin:0}body.home .hr-board{order:5}body.home .hr-doors{order:6}body.home .hr-upd{order:7;margin:0}body.home .hr-hero-in{gap:14px}}
@media(max-width:639px){body.home .hr-chan-me{flex-direction:column;gap:10px}body.home .hr-chan-av{width:64px;height:64px}body.home .hr-chan{padding:18px}body.home .hr-ok small{display:none}body.home .hr-ok{padding:1px 9px}
 body.home .hr-chips{display:grid;grid-auto-flow:column;grid-template-rows:repeat(4,auto);grid-auto-columns:max-content;overflow-x:auto;overscroll-behavior-x:contain;padding:2px 24px 10px 0;margin-right:-16px;scrollbar-width:thin;-webkit-mask-image:linear-gradient(90deg,#000 85%,transparent);mask-image:linear-gradient(90deg,#000 85%,transparent)}
 body.home .hr-swipe{display:block}}
body.home .hr-swipe{display:none;margin:-6px 0 8px;font-size:.8rem;color:var(--mut)}
@media(min-width:640px){body.home .hr-apps{grid-template-columns:repeat(8,1fr)}body.home .hr-doors ul{grid-template-columns:repeat(8,1fr);max-width:none}body.home .hr-doors a{font-size:.78rem}
 body.home .hr-vids{grid-template-columns:repeat(3,1fr)}body.home .hr-vids a{grid-template-columns:1fr;grid-template-rows:auto}body.home .hr-vt{grid-row:auto;margin-bottom:6px}}
@media(min-width:960px){body.home .hr-hero-in{grid-template-columns:minmax(0,1.25fr) minmax(340px,.9fr);gap:48px;align-items:center;padding-top:48px;padding-bottom:52px}
 body.home .hr-doors ul{grid-template-columns:repeat(4,1fr);max-width:560px}body.home .hr-doors a{flex-direction:row;justify-content:flex-start;padding:10px 12px;font-size:.86rem}
 body.home .hr-two{grid-template-columns:1fr 1fr;gap:28px}
 body.home .hr-chan{grid-template-columns:minmax(0,.85fr) minmax(0,1.6fr);align-items:center;padding:26px 28px;gap:28px}
 body.home .hr-about{grid-template-columns:1fr 1fr;gap:48px}}
@media(prefers-reduced-motion:reduce){body.home .hr-app-ic{transition:none}body.home .hr-app:hover .hr-app-ic{transform:none}}
""".replace("HERO_SHOT", HERO_SHOT)

def make_cards(env):
    """The homepage card component, shared with the codes index. Returns (hc, grid)."""
    esc, human = env["esc"], env["human"]
    BY, all_games, counts = env["BY"], env["all_games"], env["code_counts"]
    g_img, g_img_alt, game_of, card_mod = env["g_img"], env["g_img_alt"], env["game_of"], env["card_mod"]
    icons = {i["name"]: i for i in all_games}

    def flag(slug):
        g = BY[slug]
        if g["cat"] != "Codes" or slug == CODES_HUB:
            return ""
        c = counts.get(slug, g.get("code_count"))
        if c is None:
            return ""
        return f'<span class="ok">{c} working code{"s" if c != 1 else ""}</span>' if c else '<span class="no">No active codes</span>'

    def media(g):
        src = g_img(g)
        generated = (src == f"assets/thumbs/{g['slug']}.png") and not g.get("cover")
        if not generated:
            return f'<img src="{src}" alt="{esc(g_img_alt(g))}" loading="lazy" width="480" height="270">'
        it = icons.get(game_of(g))
        if it and it.get("img"):
            return (f'<span class="hc-art"><img class="bg" src="{esc(it["img"])}" alt="" width="64" height="64" loading="lazy">'
                    f'<img class="fg" src="{esc(it["img"])}" alt="" width="96" height="96" loading="lazy"></span>')
        svg = _ICONS.get(g["cat"], _ICONS["Guides"])
        return f'<span class="hc-art ic"><svg viewBox="0 0 24 24" aria-hidden="true">{svg}</svg></span>'

    def hc(slug, row=False, search=False, label="Updated"):
        g = BY[slug]
        m = card_mod(g)
        sa = f' data-search="{esc(" ".join([g["title"], g["h1"], g["game"], g["cat"]]).lower())}"' if search else ""
        return (f'<article class="hc{" hc--row" if row else ""}"{sa}><div class="hc-m" aria-hidden="true">{media(g)}</div>'
                f'<div class="hc-b"><div class="hc-k"><span>{esc(g["cat"])}</span>{flag(slug)}</div>'
                f'<h3><a href="{slug}.html">{esc(g["h1"])}</a></h3>'
                f'<p class="hc-d">{esc(g["desc"])}</p>'
                f'<span class="hc-u">{label} <time datetime="{m}">{human(m)}</time></span></div></article>')

    def grid(slugs, row=False):
        return f'<div class="hgrid{" rows" if row else ""}">' + "".join(hc(s, row) for s in slugs if s in BY) + '</div>'
    return hc, grid


def build_home(env):
    """Homepage, Dec 9, 2026 reboot: a codes-first hero with a live codes board, an app-style game wiki launcher,
    a two-column 'most read / just updated' band, a codes-by-game index, a channel band and a compact about + FAQ."""
    esc, human = env["esc"], env["human"]
    BY, guides, all_games, counts = env["BY"], env["guides"], env["all_games"], env["code_counts"]
    SUB, YT, email_link, codes_checked = env["SUB"], env["YT"], env["email_link"], env["codes_checked"]
    game_of, card_mod = env["game_of"], env["card_mod"]
    icons = {i["name"]: i for i in all_games}
    OUT = env.get("OUT")

    live = [g for g in guides if not g.get("robots")]
    hub_names = list(env.get("hub_names") or [])
    wikis = [icons[n] for n in hub_names if n in icons]

    def n_working(g):
        c = counts.get(g["slug"], g.get("code_count"))
        return c if isinstance(c, int) else None
    code_pages = [g for g in live if g["cat"] == "Codes" and g["slug"] not in (CODES_HUB, CBL.PROMO_SLUG)]
    with_codes = [g for g in code_pages if (n_working(g) or 0) > 0]
    total_working = sum(n_working(g) for g in with_codes)

    def ic(name, size=40, cls="hr-ic"):
        it = icons.get(name)
        if it and it.get("img"):
            return f'<span class="{cls}"><img src="{esc(it["img"])}" alt="" width="{size}" height="{size}" loading="lazy" decoding="async"></span>'
        ini = esc(it["initials"]) if it else "RG"
        col = it["color"] if it else "#2a3a4a"
        return f'<span class="{cls} hr-ph" style="--ph:{col}" aria-hidden="true">{ini}</span>'

    def svg(key):
        return f'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">{_ICONS[key]}</svg>'

    def short(h1):
        return re.sub(r"<[^>]+>", "", h1).split(":")[0].split(" (")[0].strip()

    # ---------- hero: headline + search + topic doors on the left, live codes board on the right ----------
    promo_pg = BY.get(CBL.PROMO_SLUG)
    promo = CBL._promo_working(promo_pg["body"]) if promo_pg else []
    promo_html = ""
    if len(promo) == 1:
        pm = card_mod(promo_pg)
        promo_html = (f'<a class="hr-promo" href="{CBL.PROMO_SLUG}.html"><span class="hr-promo-k">Roblox promo code</span>'
                      f'<code>{esc(promo[0][0])}</code><span class="hr-promo-s">Working as of <time datetime="{pm}">{human(pm)}</time>. Redeem at roblox.com/redeem</span>'
                      f'<span class="hr-go" aria-hidden="true">→</span></a>')
    top = sorted(with_codes, key=lambda g: (-n_working(g), game_of(g).lower()))[:BOARD_ROWS]
    rows = "".join(
        f'<li><a href="{g["slug"]}.html">{ic(game_of(g), 36)}<span class="hr-bn">{esc(game_of(g))} codes</span>'
        f'<span class="hr-ok">{n_working(g)}<small> working</small></span></a></li>' for g in top)
    board = f"""<aside class="hr-board" aria-labelledby="board-h">
<div class="hr-board-top"><p class="hr-board-k" id="board-h">Codes board</p><p class="hr-total"><b>{total_working}</b><span>working codes across {len(with_codes)} games</span></p>
<p class="hr-board-s">Every code confirmed by two sources · checked {codes_checked}</p></div>
<p class="hr-board-l">Most working codes right now</p><ol class="hr-rows">{rows}</ol>
{promo_html}
<a class="hr-board-all" href="{CODES_HUB}.html">Open all {len(with_codes)} games in the codes hub <span aria-hidden="true">→</span></a></aside>"""

    doors = [
        (CODES_HUB + ".html", "Codes", "Codes", ""),
        ("#wikis", "Game wikis", "Guides", ""),
        (ITEMS_SLUG, "Items", "Items", "New"),
        ("guides.html", "Guides", "Guides2", ""),
        ("tag-events.html", "Events", "Events", ""),
        ("tag-tips.html", "Tips", "Tips", ""),
        ("tag-macro.html", "Macros", "Macro", ""),
        ("games.html", "All games", "Games", ""),
    ]
    door_html = "".join(f'<li><a href="{h}">{svg(k)}<span>{t}</span>{f"<i>{b}</i>" if b else ""}</a></li>' for h, t, k, b in doors)
    hero = f"""<section class="hr-hero"><div class="wrap hr-hero-in"><div class="hr-hero-l">
<p class="hr-kick"><img src="assets/fridge-avatar.webp" alt="" width="28" height="28" decoding="async">By <a href="about.html" rel="author">Fridge</a> · Roblox YouTuber</p>
<h1>Roblox <em>codes</em>, guides &amp; game wikis</h1>
<p class="hr-lede">Working codes for {len(with_codes)} games, full game wikis and step-by-step guides from the Fridge YouTube channel, laid out so you can copy, skim and get back to playing.</p>
<form class="hr-search" action="guides.html" method="get" role="search"><label class="skip" for="home-q">Search all guides</label><input id="home-q" name="q" type="search" placeholder="Try “Fisch rods” or “Blox Fruits codes”" autocomplete="off"><button type="submit">Search</button></form>
<nav class="hr-doors" aria-label="Browse the site"><ul>{door_html}</ul></nav>
<p class="hr-upd">Last updated <time datetime="{HOME_MOD}">{HOME_MOD_HUMAN}</time></p>
</div>{board}</div></section>"""

    # ---------- game wikis: app-launcher grid ----------
    def wiki_meta(it):
        pages = [g for g in live if game_of(g) == it["name"]]
        pre = WIKI_PREFIX.get(it["name"])
        disk = len(glob.glob(os.path.join(OUT, pre + "*.html"))) if pre and OUT else 0
        n = max(disk, len(pages))
        w = sum(n_working(g) or 0 for g in pages if g["cat"] == "Codes")
        return f'{n} page{"s" if n != 1 else ""}', (f'{w} code{"s" if w != 1 else ""}' if w else "")

    def wiki_tile(it):
        pg, cd = wiki_meta(it)
        return (f'<li><a class="hr-app" href="{it["hub"]}">{ic(it["name"], 96, "hr-app-ic")}<b>{esc(it["name"])}</b>'
                f'<small>{pg}{f"<span>{cd}</span>" if cd else ""}</small></a></li>')
    wiki_sec = ""
    if wikis:
        wiki_sec = (f'<section class="hr-sec" id="wikis" aria-labelledby="wikis-h"><div class="hr-h"><h2 id="wikis-h">Game wikis</h2>'
                    f'<a href="games.html">All {len(all_games)} games <span aria-hidden="true">→</span></a></div>'
                    f'<p class="hr-intro">One hub per game with every guide, reference list and codes page we have for it.</p>'
                    f'<ul class="hr-apps">{"".join(wiki_tile(it) for it in wikis)}</ul></section>')

    # ---------- most read (site analytics) + just updated (build data) ----------
    def pop_row(i, slug, title, label, game):
        art = ic(game, 40) if game in icons else f'<span class="hr-ic hr-ic-svg">{svg("Events" if label == "Event" else "Codes")}</span>'
        return (f'<li><a href="{slug}.html"><span class="hr-n">{i}</span>{art}<span class="hr-t"><b>{esc(title)}</b>'
                f'<small>{esc(label)}</small></span></a></li>')
    skip = {CODES_HUB} | {s for s, *_ in POPULAR_NOW}
    seen, rec = set(), []
    for g in sorted((g for g in live if g["cat"] != "Codes" and g["slug"] not in skip), key=lambda g: (card_mod(g), g["slug"]), reverse=True):
        gm = game_of(g)
        if gm in seen:
            continue
        seen.add(gm)
        rec.append(g)
        if len(rec) == len(POPULAR_NOW):
            break

    def rec_row(g):
        m = card_mod(g)
        gm = game_of(g)
        art = ic(gm, 40) if gm in icons else f'<span class="hr-ic hr-ic-svg">{svg(g["cat"] if g["cat"] in _ICONS else "Guides")}</span>'
        return (f'<li><a href="{g["slug"]}.html">{art}<span class="hr-t"><b>{esc(short(g["h1"]))}</b>'
                f'<small>{esc(g["cat"])} · updated <time datetime="{m}">{human(m)}</time></small></span></a></li>')
    lists = f"""<section class="hr-sec hr-two" aria-label="Most read and recently updated pages">
<div class="hr-col"><div class="hr-h"><h2 id="pop-h">Most read this week</h2></div>
<p class="hr-intro">Ranked by page views over the 7 days to {POPULAR_NOW_CHECKED}, from this site's own analytics.</p>
<ol class="hr-list hr-rank">{"".join(pop_row(i + 1, *x) for i, x in enumerate(POPULAR_NOW))}</ol></div>
<div class="hr-col"><div class="hr-h"><h2 id="new-h">Recently updated</h2><a href="guides.html">All guides <span aria-hidden="true">→</span></a></div>
<p class="hr-intro">The newest guide for each game, with the date it was last edited.</p>
<ul class="hr-list">{"".join(rec_row(g) for g in rec)}</ul></div></section>"""

    # ---------- codes for every game: compact A to Z index ----------
    chips = "".join(f'<li><a href="{g["slug"]}.html">{ic(game_of(g), 24, "hr-chip-ic")}{esc(game_of(g))}<b>{n_working(g)}</b></a></li>'
                    for g in sorted(with_codes, key=lambda g: game_of(g).lower()))
    codes_sec = (f'<section class="hr-sec" aria-labelledby="codes-h"><div class="hr-h"><h2 id="codes-h">Codes for every game</h2>'
                 f'<a href="{CODES_HUB}.html">Codes hub <span aria-hidden="true">→</span></a></div>'
                 f'<p class="hr-intro">All {len(with_codes)} games with working codes, A to Z. The green number is how many codes work today.</p>'
                 f'<p class="hr-swipe" aria-hidden="true">Swipe the list sideways to see every game →</p><ul class="hr-chips">{chips}</ul>'
                 f'<p class="hr-note">Games with no working codes right now are listed in the <a href="tag-codes.html">codes index</a>.</p></section>')

    # ---------- channel band: Fridge + videos that have a written guide ----------
    vids = []
    for g in live:
        if g["cat"] == "Events":   # event videos go out of date fast; keep the band evergreen
            continue
        for v in g.get("videos") or []:
            d = YT_DATES.get(v[0])
            if d:
                vids.append((d, v[0], v[1], g))
    vids.sort(key=lambda x: x[0], reverse=True)
    pick, used = [], set()
    for d, vid, title, g in vids:   # one video per game, so the three cards are three different videos
        if vid in used or game_of(g) in used:
            continue
        used.update((vid, game_of(g)))
        pick.append((vid, title, g))
        if len(pick) == 3:
            break
    vcards = "".join(
        f'<li><a href="{g["slug"]}.html"><span class="hr-vt"><img src="https://i.ytimg.com/vi/{vid}/mqdefault.jpg" alt="" width="320" height="180" loading="lazy" decoding="async"><i aria-hidden="true"></i></span>'
        f'<b>{esc(title)}</b><small>Video + written guide</small></a></li>' for vid, title, g in pick)
    channel = f"""<section class="hr-sec hr-chan" aria-labelledby="chan-h"><div class="hr-chan-me">
<img class="hr-chan-av" src="assets/fridge-avatar.webp" alt="Fridge YouTube channel icon" width="88" height="88" loading="lazy" decoding="async">
<div><p class="hr-chan-k">The channel</p><h2 id="chan-h">Fridge on YouTube</h2>
<p>An independent Roblox creator since August 2025, with 30,000+ subscribers. Each video gets a written page here with the codes, stats and steps pulled out.</p>
<div class="hr-chan-cta"><a class="hr-sub" href="{SUB}" rel="noopener" target="_blank">Subscribe</a><a class="hr-ghost" href="{YT}/videos" rel="noopener" target="_blank">Watch videos</a></div></div></div>
<ul class="hr-vids">{vcards}</ul></section>"""

    # ---------- about + FAQ ----------
    FAQ = [
        ('Are the Roblox codes on this site working?', 'Every codes page shows the date it was last checked. A code is listed as working only when two sources agree, expired codes are kept in a separate list, and some games have no active codes at the moment. When that is the case, the page says so instead of listing guesses.'),
        ('What is a game wiki on Roblox Guides?', 'A game wiki collects everything we have published for one game, including guides, reference lists and codes, on one page that links to each of them. Open one from the game wikis section above, for example Fisch, Adopt Me!, RIVALS or The Forge.'),
        ('Who writes Roblox Guides?', 'Fridge, the YouTube creator behind this site. The guides follow the channel\'s videos and are rechecked when a game updates. Read how pages are researched on the <a href="about.html">about page</a> and in the <a href="editorial-policy.html">editorial policy</a>.'),
        ('How do I report a wrong code or an outdated guide?', f'Use the <a href="contact.html">contact page</a> or email {email_link()}. Include the page and the code or detail you think is wrong, and the page gets rechecked.'),
        ('Is Roblox Guides affiliated with Roblox?', 'No. This is an independent fan site and is not affiliated with Roblox Corporation or any game developer. Game names and icons belong to their owners. See the <a href="disclaimer.html">disclaimer</a>.'),
    ]
    HOME_FAQ[:] = [(q, re.sub(r"<[^>]+>", "", a)) for q, a in FAQ]
    about = f"""<section class="hr-sec hr-about" aria-labelledby="about-h"><div class="hr-about-l">
<h2 id="about-h">About Roblox Guides</h2>
<p>Roblox Guides is the written side of the <a href="{YT}" rel="noopener" target="_blank">Fridge YouTube channel</a>. A video is the best way to see a boss fight or a trade, but it is slow when you only need a code, a stat or the next step. Each page here keeps the useful part where you can skim it, search it and copy it.</p>
<ul class="hr-trust"><li><b>Two sources.</b> A code, stat or date goes up as fact only when two independent sources agree. Rumors are labeled as rumors.</li>
<li><b>Dated pages.</b> Every page shows when it was last checked and lists its sources.</li>
<li><b>Corrections welcome.</b> Spot something wrong? <a href="contact.html">Tell us</a> and the page gets rechecked.</li></ul>
<p class="hr-note">Fan-made and not affiliated with Roblox Corporation. Read the <a href="disclaimer.html">disclaimer</a> and <a href="editorial-policy.html">editorial policy</a>.</p></div>
<div class="hr-about-r"><h2 id="faq-h">Frequently asked questions</h2><div class="hr-faq">{"".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in FAQ)}</div></div></section>"""

    top = [("fisch-rods.html", "Fisch Rods List", "Every rod with stats and how to get it"),
           ("fisch-codes.html", "Fisch Codes", "Working and expired codes with check dates"),
           ("fisch-fischmas-3-update.html", "Fisch Fischmas 3 Update", "North Pole, event rods and quests"),
           ("fisch-macro.html", "Fisch Macro", "How AFK fishing macros work"),
           ("roblox-promo-codes.html", "Roblox Promo Codes", "Free items you can still redeem"),
           ("murder-mystery-2-codes.html", "MM2 Codes", "Do any Murder Mystery 2 codes work?"),
           ("the-forge-codes.html", "The Forge Codes", "Free rerolls and rewards"),
           ("the-forge-ores.html", "The Forge Ores", "114 ores with stats and locations"),
           ("how-to-get-free-items-roblox.html", "Free Roblox Items", "How to get free items on Roblox")]
    top_sec = ('<section class="hr-sec" id="top-guides" aria-labelledby="top-h"><div class="hr-h"><h2 id="top-h">Top guides</h2>'
               '<a href="guides.html">All guides <span aria-hidden="true">→</span></a></div>'
               '<p class="hr-intro">The pages readers open most, all in one place.</p><ul class="hr-list hr-top">'
               + "".join(f'<li><a href="{h}"><span class="hr-t"><b>{esc(t)}</b><small>{esc(d)}</small></span></a></li>' for h, t, d in top)
               + '</ul></section>')
    return hero + '<div class="wrap hr-main">' + top_sec + wiki_sec + lists + codes_sec + channel + about + '</div>'

# Homepage codes board: count the big working-codes total up from 0 to the value already in the HTML.
# The HTML keeps the real number (SEO, no-JS visitors); JS only reads it and animates the text.
JS = r"""
(function(){
  var el=document.querySelector("body.home .hr-board .hr-total b");
  if(!el) return;
  var raw=el.textContent.trim();
  var target=parseInt(raw.replace(/[^0-9]/g,""),10);
  if(!isFinite(target)||target<=0) return;
  var reduce=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if(reduce||!("IntersectionObserver" in window)||!window.requestAnimationFrame) return;
  // Reserve the width of the final number so the label beside it does not shift while counting.
  el.style.minWidth=raw.length+"ch";
  el.classList.add("hr-count");
  var DUR=1200, started=false;
  function easeOut(t){return 1-(1-t)*(1-t)*(1-t);}
  function run(){
    if(started) return;
    started=true;
    var t0=null;
    el.textContent="0";
    function frame(ts){
      if(t0===null) t0=ts;
      var p=Math.min(1,(ts-t0)/DUR);
      el.textContent=p<1?String(Math.round(target*easeOut(p))):raw;
      if(p<1) requestAnimationFrame(frame);
    }
    requestAnimationFrame(frame);
  }
  var io=new IntersectionObserver(function(entries){
    for(var i=0;i<entries.length;i++){
      if(entries[i].isIntersecting){ io.disconnect(); run(); break; }
    }
  },{threshold:0.35});
  io.observe(el.closest(".hr-board")||el);
})();
"""
