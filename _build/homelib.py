"""Homepage (index.html) layout: one hero, then six sections that share one heading, intro and card style. build.py calls build_home(env) after the guides, codes and games data exist.
Slug lists live here so the page can be re-curated without touching build.py."""

import re, os, glob
HOME_FAQ = []   # (question, plain-text answer) pairs; build.py turns them into FAQPage JSON-LD
HOME_MOD = "2026-12-07"              # last time the homepage layout/content was edited (ISO, shown as Last updated)
HOME_MOD_HUMAN = "December 7, 2026"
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
               "RIVALS": "rivals-", "Half Punch": "half-punch-", "Snipe For Animals": "snipe-for-animals-", "One Block Horrors But Gun": "one-block-horrors-but-gun-"}
POPULAR_NOW_CHECKED = "December 7, 2026"   # date the 7-day page-view ranking below was read from the site's analytics
# Ranked by page views over the 7 days to Dec 7, 2026 (site analytics), top content pages only (hubs and the homepage excluded).
# (slug, short title, label, game for the icon or None, blurb). Blurbs describe what each page contains and avoid figures that go stale.
POPULAR_NOW = [
    ("fisch-rods", "Fisch rods list", "Reference", "Fisch", "Every obtainable rod with Lure, Luck, Control and Resilience stats, passives and how to unlock it. Sort and filter."),
    ("tag-codes", "Roblox codes by game", "Codes", None, "Browse every codes page by game. Each code is checked against two sources before it is listed as working."),
    ("fisch-best-rods", "Best Fisch rods", "Guide", "Fisch", "The best rods in progression order, from the free Magma Rod up, with costs and two-source stats."),
    ("steal-an-egg-codes", "Steal an Egg codes", "Codes", "Steal an Egg", "The latest code check for Steal an Egg, plus free ways to get Speed and pets while no code works."),
    ("roblox-codes-november-2026", "All Roblox codes", "Codes hub", None, "Working codes for every game we track, with last-checked dates and expired lists, all on one page."),
    ("fisch-mutations", "Fisch mutations", "Reference", "Fisch", "Every mutation with a two-source multiplier, plus how appraisal works and how to raise sell value."),
    ("murder-mystery-2-codes", "Murder Mystery 2 codes", "Codes", "Murder Mystery 2", "Which MM2 codes work, which have expired, how to redeem new ones and what free event rewards exist."),
    ("roblox-christmas-event-2026-leak", "Roblox Christmas event 2026", "Event", None, "Which Christmas events are confirmed by game and date, and which leaks are still unconfirmed."),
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


_CUBE = '<svg viewBox="0 0 32 32" width="100%" height="100%" aria-hidden="true" focusable="false"><path d="M16 3 28 9.5 16 16 4 9.5z" fill="#ffd98a"/><path d="M16 16v13L4 22.5v-13z" fill="#e8890c"/><path d="M16 16 28 9.5v13L16 29z" fill="#ffb020"/></svg>'
_CUBE_G = _CUBE.replace("#ffd98a", "#a6efc0").replace("#e8890c", "#2f9e5c").replace("#ffb020", "#5fd68a")
_CUBE_B = _CUBE.replace("#ffd98a", "#b9d9ff").replace("#e8890c", "#2f6fc0").replace("#ffb020", "#5aa9ff")
_STAR = '<svg viewBox="0 0 32 32" width="100%" height="100%" aria-hidden="true" focusable="false"><path d="M16 1.5 19.4 12.6 30.5 16 19.4 19.4 16 30.5 12.6 19.4 1.5 16 12.6 12.6z" fill="#ffc966"/></svg>'
_STAR_W = _STAR.replace("#ffc966", "#e6eef5")
_PLAY = '<svg viewBox="0 0 32 32" width="100%" height="100%" aria-hidden="true" focusable="false"><rect x="2" y="6" width="28" height="20" rx="6" fill="#ff4e45"/><path d="M13 11.2 21 16l-8 4.8z" fill="#fff"/></svg>'
_BLOCK = '<svg viewBox="0 0 32 32" width="100%" height="100%" aria-hidden="true" focusable="false"><rect x="4" y="4" width="24" height="24" rx="6" fill="none" stroke="#9fb3c4" stroke-width="3"/></svg>'

def hero_art(yt):
    """Floating channel avatar with an amber glow ring and orbiting Roblox-ish shapes. Pure CSS motion, hidden below 900px."""
    def slot(angle, r, size, inner, cls=""):
        return (f'<span class="ha-slot" style="--a:{angle}deg;--r:{r}px;--sz:{size}px"><span class="ha-un"><span class="ha-it {cls}">{inner}</span></span></span>')
    o1 = "".join([slot(10, 148, 34, _CUBE), slot(130, 148, 26, _STAR), slot(250, 148, 0, '<b class="ha-chip">CODE</b>', "chip")])
    o2 = "".join([slot(70, 176, 24, _CUBE_G), slot(190, 176, 34, _PLAY), slot(310, 176, 20, _BLOCK)])
    drift = "".join([
        f'<span class="ha-d d1" style="width:22px;height:22px">{_STAR_W}</span>',
        f'<span class="ha-d d2" style="width:30px;height:30px">{_CUBE_B}</span>',
        f'<span class="ha-d d3" style="width:16px;height:16px">{_STAR}</span>',
        f'<span class="ha-d d4" style="width:18px;height:18px">{_BLOCK}</span>',
    ])
    return (f'<div class="hh-art"><div class="ha-fx" aria-hidden="true"><span class="ha-glow"></span><span class="ha-ring"></span><span class="ha-ring r2"></span>'
            f'<span class="ha-orbit">{o1}</span><span class="ha-orbit rev">{o2}</span>{drift}</div>'
            f'<a class="ha-av" href="{yt}" rel="noopener" target="_blank" title="Fridge on YouTube">'
            f'<img src="assets/fridge-avatar.webp" alt="Fridge YouTube channel icon" width="200" height="200" loading="lazy" decoding="async"></a></div>')


def build_home(env):
    esc, human, game_icon = env["esc"], env["human"], env["game_icon"]
    BY, guides, all_games, counts = env["BY"], env["guides"], env["all_games"], env["code_counts"]
    SUB, YT, email_link, codes_checked = env["SUB"], env["YT"], env["email_link"], env["codes_checked"]
    g_img, g_img_alt, game_of, card_mod = env["g_img"], env["g_img_alt"], env["game_of"], env["card_mod"]
    icons = {i["name"]: i for i in all_games}
    OUT = env.get("OUT")

    def link(slug):
        if slug.endswith(".html"):
            return slug, {"games.html": "Browse by game", "about.html": "About Fridge"}.get(slug, slug)
        g = BY[slug]
        return slug + ".html", g["h1"].split(":")[0].split(" (")[0]

    def links(slugs, sep=" · "):
        out = []
        for s in slugs:
            if s == "the-forge-ores":
                out.append('<a href="the-forge-ores.html">The Forge ores list (114 ores)</a>')
            elif s.endswith(".html") or s in BY:
                u, t = link(s)
                out.append(f'<a href="{u}">{esc(t)}</a>')
        return sep.join(out)

    hc, grid = make_cards(env)

    def sec(sid, title, intro, body, more_href=None, after=""):
        right = f'<a class="sx-all" href="{more_href[0]}">{more_href[1]} <span aria-hidden="true">→</span></a>' if more_href else ""
        return (f'<section class="sx" aria-labelledby="{sid}"><div class="sx-h"><h2 id="{sid}">{title}</h2>{right}</div>'
                + (f'<p class="sx-intro">{intro}</p>' if intro else "") + body + after + '</section>')

    live = [g for g in guides if not g.get("robots")]
    n_pages = len(live)
    n_games = len({game_of(g) for g in live if game_of(g) != "Roblox"})
    hub_names = list(env.get("hub_names") or [])
    by_name = {i["name"]: i for i in all_games}
    wikis = [by_name[n] for n in hub_names if n in by_name]

    def n_working(g):
        c = counts.get(g["slug"], g.get("code_count"))
        return c if isinstance(c, int) else None
    code_pages = [g for g in live if g["cat"] == "Codes" and g["slug"] != CODES_HUB]
    total_working = sum(n_working(g) or 0 for g in code_pages)

    hero = f"""<section class="hh"><div class="wrap">{hero_art(YT)}<div class="hh-in">
<p class="hh-kicker">By the Fridge YouTube channel</p>
<h1>Roblox <b>Guides, Codes &amp; Game Wikis</b></h1>
<p class="hh-lede">Copy working Roblox codes, look up stats and follow step-by-step guides without scrubbing through a video. Every code, stat and date is checked against at least two sources.</p>
<form class="hh-search" action="guides.html" method="get" role="search"><label class="skip" for="home-q">Search all guides</label><input id="home-q" name="q" type="search" placeholder="Search guides, e.g. Fisch rods or Blox Fruits codes" autocomplete="off"><button type="submit">Search</button></form>
<p class="hh-links"><span>Jump to</span><a href="{CODES_HUB}.html">All codes</a><a class="is-feat" href="roblox-promo-codes.html">Roblox promo codes</a><a href="#wikis">Game wikis</a><a href="fisch-rods.html">Fisch rods</a><a href="steal-an-egg-codes.html">Steal an Egg codes</a><a href="{EVENT_SLUG}.html">Christmas event</a></p>
<ul class="cx-stats"><li><b>{total_working}</b>working codes</li><li><b>{len(wikis)}</b>game wikis</li><li><b>{n_pages}</b>guides and codes pages</li><li><b>{n_games}</b>games covered</li></ul>
<div class="hh-cred"><img src="assets/fridge-avatar.webp" alt="Fridge YouTube channel icon" width="48" height="48" decoding="async"><p>By <strong><a href="about.html" rel="author">Fridge</a></strong>, an independent Roblox creator with <strong>30,000+ subscribers</strong> on <a href="{YT}" rel="noopener" target="_blank">YouTube</a>.</p><a class="btn yt-sub" href="{SUB}" rel="noopener" target="_blank">Subscribe</a></div>
<p class="hh-meta"><strong>Last updated: <time datetime="{HOME_MOD}">{HOME_MOD_HUMAN}</time></strong> · codes rechecked {codes_checked}</p>
</div></div></section>"""

    # --- Game wikis: one tile per name in GAME_HUB_NAMES, official icon from the catalog ---
    def wiki_meta(it):
        pages = [g for g in live if game_of(g) == it["name"]]
        ng = sum(1 for g in pages if g["cat"] != "Codes")
        cps = [g for g in pages if g["cat"] == "Codes"]
        w = sum(n_working(g) or 0 for g in cps)
        pre = WIKI_PREFIX.get(it["name"])
        disk = len(glob.glob(os.path.join(OUT, pre + "*.html"))) if pre and OUT else 0
        bits = []
        if disk > ng + len(cps):
            bits.append(f"{disk} pages")
        elif ng:
            bits.append(f'{ng} guide{"s" if ng != 1 else ""}')
        if w:
            bits.append(f'{w} working code{"s" if w != 1 else ""}')
        elif cps and disk <= ng + len(cps):
            bits.append("Codes page")
        return " · ".join(bits)

    def wiki_tile(it):
        name = esc(it["name"])
        if it.get("img"):
            art = f'<span class="wk-ic"><img src="{esc(it["img"])}" alt="" width="64" height="64" loading="lazy"></span>'
        else:
            art = f'<span class="wk-ic wk-ph" style="--ph:{it["color"]}" aria-hidden="true">{esc(it["initials"])}</span>'
        m = wiki_meta(it)
        small = f'<small>{esc(m)}</small>' if m else ""
        return (f'<li><a class="wk" href="{it["hub"]}">{art}<span class="wk-t"><b>{name}</b>{small}</span>'
                f'<span class="wk-go" aria-hidden="true">→</span></a></li>')

    wiki_sec = ""
    if wikis:
        wiki_sec = sec("wikis", "Game wikis",
            "Full wikis that collect every page for one game: guides, reference lists and codes.",
            f'<ul class="wk-grid">{"".join(wiki_tile(it) for it in wikis)}</ul>', ("games.html", f"View all {len(all_games)} games"))

    # --- Latest codes: the most recently updated codes pages that have working codes, not repeated under Popular ---
    pop_set = set(POPULAR_CARDS)
    cand = [g for g in code_pages if (n_working(g) or 0) > 0 and g["slug"] not in pop_set]
    cand.sort(key=lambda g: (card_mod(g), n_working(g), g["slug"]), reverse=True)
    latest_slugs = [g["slug"] for g in cand[:6]]
    promo_feat = ('<a class="promo-feat" href="roblox-promo-codes.html"><span class="pf-t"><span class="pf-k">Featured · Roblox promo codes</span>'
                  '<b>Roblox promo codes for Roblox itself</b><small>SPIDERCOLA is the only working platform promo code as of December 8, 2026. Redeem it at roblox.com/redeem.</small></span>'
                  '<span class="pf-code">SPIDERCOLA</span><span class="pf-go" aria-hidden="true">→</span></a>')
    latest_codes = sec("codes-h", "Latest codes",
        f"Codes pages with working codes, newest first, each with the date it was last checked. A code is listed as working only when two sources agree.",
        promo_feat + '<div class="hgrid">' + "".join(hc(x, label="Last checked") for x in latest_slugs) + '</div>', (CODES_HUB + ".html", "View the codes hub"))

    # --- Popular right now: ranked by the site's own 7-day page views (order fixed in POPULAR_NOW) ---
    def pn_item(slug, title, label, game, blurb):
        it = icons.get(game) if game else None
        if it and it.get("img"):
            art = f'<span class="pn-ic"><img src="{esc(it["img"])}" alt="" width="52" height="52" loading="lazy"></span>'
        else:
            svg = _ICONS["Events"] if label == "Event" else _ICONS["Codes"]
            art = f'<span class="pn-ic"><svg viewBox="0 0 24 24" aria-hidden="true">{svg}</svg></span>'
        return (f'<li><a href="{slug}.html"><span class="pn-n" aria-hidden="true"></span>{art}'
                f'<span class="pn-b"><small>{esc(label)}</small><b>{esc(title)}</b><p>{esc(blurb)}</p></span></a></li>')
    popular = sec("pop-h", "Popular right now",
        f"The pages readers opened most over the last 7 days, ranked from this site's own analytics (checked {POPULAR_NOW_CHECKED}).",
        '<ol class="pn">' + "".join(pn_item(*x) for x in POPULAR_NOW) + '</ol>', ("guides.html", "View all guides"))

    # --- Event spotlight ---
    ev_art = '<a class="ev-m" href="%s.html" tabindex="-1" aria-hidden="true"><span class="ev-flake">&#10052;</span>' % EVENT_SLUG
    for n in ("Adopt Me!", "Grow a Garden", "RIVALS", "Fisch"):
        it = icons.get(n)
        if it and it.get("img"):
            ev_art += f'<img src="{esc(it["img"])}" alt="" width="96" height="96" loading="lazy" decoding="async">'
    ev_art += '</a>'
    event = f"""<section class="sx" aria-labelledby="event-h"><article class="ev">
{ev_art}
<div class="ev-b"><p class="ev-k">Event spotlight</p>
<h2 id="event-h"><a href="{EVENT_SLUG}.html">Roblox Christmas event 2026: what is confirmed</a></h2>
<p>As of {EVENT_CHECKED_HUMAN}, Roblox has not announced a platform-wide Christmas event. Several games have their own holiday updates, and our event page separates the confirmed dates from the Slippers leak.</p>
<ul><li><i>Live</i> · Adopt Me Xmas Update</li><li><i>Live</i> · Grow a Garden Christmas</li><li>RIVALS Festive Event · Dec 11, 9 PM ET</li><li>Fischmas · Dec 12, 12 PM ET</li></ul>
<a class="btn" href="{EVENT_SLUG}.html">See every date and the leak</a>
<span class="ev-s">Last checked {EVENT_CHECKED_HUMAN}. Scheduled times can change.</span></div></article></section>"""

    # --- Recently updated guides: newest non-codes page per game, so one game's batch of pages does not fill the row ---
    skip = {EVENT_SLUG, CODES_HUB} | {s for s, *_ in POPULAR_NOW}
    seen, rec = set(), []
    for g in sorted((g for g in live if g["cat"] != "Codes" and g["slug"] not in skip), key=lambda g: (card_mod(g), g["slug"]), reverse=True):
        gm = game_of(g)
        if gm in seen:
            continue
        seen.add(gm)
        rec.append(g["slug"])
        if len(rec) == 6:
            break
    recent = sec("new-h", "Recently updated guides",
        "The newest guide or event page for each game, each showing the date it was last edited.",
        grid(rec), ("guides.html", "View all guides"))

    tiles = ""
    for href, name, blurb in TOPICS:
        cat = TOPIC_CAT.get(name)
        if href == "games.html":
            cnt = f"{len(all_games)} games"
        else:
            cnt = f"{sum(1 for g in live if g['cat'] == cat) if cat else n_pages} pages"
        tiles += f'<a class="tile" href="{href}"><h3>{name}<small>{cnt}</small></h3><p>{blurb}</p></a>'
    topics = sec("topic-h", "Browse by topic", None, f'<div class="tiles">{tiles}</div>')

    about = f"""<section class="sx" aria-labelledby="about-h"><div class="about-wide"><div class="ab-grid">
<div><div class="ab-h"><img src="assets/logo.svg" alt="Roblox Guides logo" width="48" height="48" loading="lazy"><h2 id="about-h">Roblox guides, codes and game wikis in one place</h2></div>
<p>Roblox Guides is the written companion to the <a href="{YT}" rel="noopener" target="_blank">Fridge YouTube channel</a>, run by Fridge. Fridge has been an independent Roblox creator since August 2025, and the channel passed 30,000 subscribers in October 2026. Videos are great for watching a boss fight or a trade, but they are slow when all you need is a code, a stat table or the order of a few steps. Each page here pulls the useful part out of the video and puts it where you can skim, search and copy it.</p>
<p>The site is organized around three things. Codes pages list every code we could verify for a game, with the date it was last checked and a separate list of expired codes, so you do not waste time on dead ones. Game wikis go deeper on a single game and collect walkthroughs, reference tables and codes under one roof, which keeps Fisch rods, Adopt Me! pets or RIVALS details a click away. Guides and event pages cover the rest: leveling routes, performance fixes, macro setups and what is really confirmed about upcoming updates.</p>
<p>Accuracy matters more than being first. A code, stat or date is published as fact only when two independent sources agree, and rumors are labeled as rumors. Every page shows a last-updated date and its sources, and when a game changes the page is rechecked and the date moves with it. If you spot something out of date, send a correction and it will be looked at.</p>
<div class="ab-cta"><a class="btn yt-sub" href="{YT}/videos" rel="noopener" target="_blank">Watch Fridge's videos</a><a class="btn ghost" href="about.html">How we research guides</a></div></div>
<div class="ab-side"><h3>How we keep pages trustworthy</h3><ul><li>A code, stat or date is published as fact only when two independent sources agree.</li><li>Every guide shows a last-updated date and lists its sources.</li><li>Found something out of date? <a href="contact.html">Send a correction</a> or email {email_link()}.</li><li>Fridge is not affiliated with Roblox Corporation. Read the <a href="disclaimer.html">disclaimer</a>.</li></ul></div>
</div></div></section>"""

    FAQ = [
        ('Are the Roblox codes on this site working?', f'Every codes page shows the date it was last checked. A code is listed as working only when two sources agree, expired codes are kept in a separate list, and some games have no active codes at the moment. When that is the case, the page says so instead of listing guesses.'),
        ('What is a game wiki on Roblox Guides?', f'A game wiki collects everything we have published for one game, including guides, reference lists and codes, on one page that links to each of them. Start from the game wikis section above to open the wiki for Fisch, Adopt Me!, RIVALS, The Forge and more.'),
        ('Who writes Roblox Guides?', f'Fridge, the YouTube creator behind this site. The guides follow the channel\'s videos and are rechecked when a game updates. Read how pages are researched on the <a href="about.html">about page</a> and in the <a href="editorial-policy.html">editorial policy</a>.'),
        ('How do I report a wrong code or an outdated guide?', f'Use the <a href="contact.html">contact page</a> or email {email_link()}. Include the page and the code or detail you think is wrong, and the page gets rechecked.'),
        ('Is Roblox Guides affiliated with Roblox?', f'No. This is an independent fan site and is not affiliated with Roblox Corporation or any game developer. Game names and icons belong to their owners. See the <a href="disclaimer.html">disclaimer</a>.'),
    ]
    faq = ('<section class="sx" aria-labelledby="faq-h"><div class="sx-h"><h2 id="faq-h">Frequently asked questions</h2></div><div class="faq">'
           + "".join(f'<details><summary>{esc(q)}</summary><p>{a}</p></details>' for q, a in FAQ) + '</div></section>')
    HOME_FAQ[:] = [(q, re.sub(r"<[^>]+>", "", a)) for q, a in FAQ]

    return hero + '<div class="wrap">' + wiki_sec + popular + latest_codes + event + recent + topics + about + faq + '</div>'
