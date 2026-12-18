"""Roblox Events hub (tag-events.html), upgraded December 18, 2026 at Daniel's request
("lets also improve the hub for event a bit more").

Live Now spotlight for Roblox Giftsplosion 2026, a Live Holiday & Game Events section and a Past & Archive
section, so current events are not buried under older Halloween posts. Every date and count below is taken
from the linked page on this site."""

UPDATED_ISO = "2026-12-18"
UPDATED_HUMAN = "December 18, 2026"

TITLE = "Roblox Events Hub: Giftsplosion 2026 & Holiday Events"
DESC = ("Roblox events hub: the live Giftsplosion 2026 holiday event, all 32 event items, Fischmas 3, Adopt Me Christmas, "
        "and past Hollow guides. See what is live now.")
H1 = "Roblox Events Hub"

# (href, title, blurb, image or None, image alt, status label, status class)
LIVE = [
    ("roblox-giftsplosion-2026.html", "Roblox Giftsplosion 2026",
     "Roblox's own holiday event, open December 17 to 31, 2026. Covers daily gift wrapping, the three Unwrapping Days and every free reward.",
     "assets/thumbs/roblox-giftsplosion-2026.webp", "Official Roblox Giftsplosion 2026 artwork", "Live until Dec 31", "live"),
    ("roblox-items.html?status=event", "Giftsplosion Event Items",
     "The 32 catalog-listed Giftsplosion rewards in the Items hub, each marked as an Event item and linked to its own how-to-get page.",
     "assets/items/roblox-item-snow-dog-shoulder-pal.webp", "Snow Dog Shoulder Pal, a free Giftsplosion 2026 item", "32 event items", "live"),
    ("fisch-fischmas-3-update.html", "Fisch Fischmas 3 Update",
     "Fisch's third Christmas event started December 12, 2026 and runs until January 9, 2027, with the North Pole map, Peppermints and new rods.",
     "assets/fisch/fischmas-3-update.webp", "Fisch Fischmas 3 update cover", "Live until Jan 9", "live"),
    ("adopt-me-christmas-update-2026.html", "Adopt Me Christmas Update 2026",
     "Week 1 of the Adopt Me Christmas event, Mistletoe Mimics, began December 5, 2026. Lists the four new pets, Gingerbread items and prices.",
     "assets/adoptme/hero/xmas-2026.webp", "Adopt Me Christmas update 2026 cover", "Holiday update", ""),
    ("sols-rng-ado-event-guide.html", "Sol's RNG x Ado Event",
     "Ado's TAKEOVER started November 28, 2026. Gives the odds for all five Ado auras, Miracle Roses and how to spend Fan Points.",
     "assets/thumbs/sols-rng-ado-event-guide.png", "Sol's RNG x Ado event guide cover", "Game event", ""),
]

PAST = [
    ("roblox-christmas-event-2026-leak.html", "Roblox Christmas Event 2026: Leak Recap",
     "What trackers said before the holidays, including the private Slippers place, checked on December 6, 2026. Giftsplosion later became the official Roblox holiday event.",
     None, "", "Pre-event recap"),
    ("roblox-hollow-event-guide.html", "Roblox Hollow Event 2026",
     "Recap of the October 2026 Hollow event: its dates, the 9 monsters, maze rewards, partner game quests, tickets and badges.",
     None, "", "Ended"),
    ("steal-an-egg-candy-corn.html", "Steal an Egg Candy Corn",
     "How to farm Candy Corn during the Steal an Egg Halloween event, including Blood Moon 2x and the Halloween Dimension Egg.",
     None, "", "Halloween 2026"),
    ("steal-an-egg-phantom-express-ticket.html", "Phantom Express Ticket in Steal an Egg",
     "Where to find the 4 Lost Echo Dog items, the Haunted Rod and the train times for the Halloween Phantom Express.",
     None, "", "Halloween 2026"),
    ("the-forge-christmas-event.html", "The Forge Christmas Event (2025)",
     "A record of The Forge's 2025 Christmas event on the Frostspire Expanse: Santa's quests, Xmas Tickets and the Christmas Pickaxe.",
     None, "", "Ended"),
]


def _card(c, esc, archive=False):
    href, title, blurb, img, alt, status = c[:6]
    cls = c[6] if len(c) > 6 else ""
    if img:
        art = (f'<a class="eh-art{" eh-art-sq" if img.startswith("assets/items/") else ""}" href="{href}" tabindex="-1" aria-hidden="true">'
               f'<img src="{img}" alt="{esc(alt)}" loading="lazy" decoding="async" width="480" height="270"></a>')
    else:
        art = ""
    st = f'<span class="eh-st{" eh-st-" + cls if cls else ""}">{esc(status)}</span>' if status else ""
    return (f'<article class="eh-card{" eh-arch" if archive else ""}{"" if img else " eh-noart"}">{art}'
            f'<div class="eh-b">{st}<h3><a href="{href}">{esc(title)}</a></h3><p>{esc(blurb)}</p></div></article>')


def body(esc, crumbs="{CRUMBS}"):
    live = "".join(_card(c, esc) for c in LIVE)
    past = "".join(_card(c, esc, True) for c in PAST)
    thumbs = [("snow-dog-shoulder-pal", "Snow Dog Shoulder Pal"), ("huge-present-cat-shoulder-pal", "Huge Present Cat Shoulder Pal"),
              ("red-polka-dot-lampshade", "Red Polka Dot Lampshade"), ("cookie-gun-backbling", "Cookie Gun Backbling")]
    arts = "".join(f'<img src="assets/items/roblox-item-{s}.webp" alt="{esc(n)}, a free Giftsplosion 2026 item" width="420" height="420" loading="lazy" decoding="async">' for s, n in thumbs)
    return f"""<div class="wrap eh">
{crumbs}
<h1>{H1}</h1>
<p class="updated">By <a href="about.html" rel="author">Fridge</a> · <strong>Last updated: <time datetime="{UPDATED_ISO}">{UPDATED_HUMAN}</time></strong></p>
<p class="eh-lead">This is the home for Roblox event coverage on Roblox Guides. The big one right now is <a href="roblox-giftsplosion-2026.html">Roblox Giftsplosion 2026</a>, the platform-wide holiday event that opened on December 17. Below it you will find the holiday updates running inside individual games, and further down, the older event posts kept as a record. Each card links to the full post, where every date and reward was checked against at least two sources.</p>

<section class="eh-spot" aria-labelledby="eh-spot-h">
<div class="eh-spot-b">
<p class="eh-k"><span class="eh-dot" aria-hidden="true"></span>Live now · Roblox holiday event</p>
<h2 id="eh-spot-h">Roblox Giftsplosion 2026</h2>
<div class="eh-dates"><time datetime="2026-12-17">December 17</time> to <time datetime="2026-12-31">December 31, 2026</time></div>
<p>Giftsplosion is back for the 2026 holidays inside the official hub run by Roblox Presents. There are three ways to earn rewards: wrap one daily mystery gift at Roblox HQ, finish holiday badge quests in 29 featured games, or catch lampshade hats launched inside the hub. Every reward costs 0 Robux, and Roblox Plus is not needed.</p>
<dl class="eh-stats">
<div><dt>Featured game rewards</dt><dd>29</dd></div>
<div><dt>Hub lampshades</dt><dd>4</dd></div>
<div><dt>Unwrapping Days</dt><dd>3</dd></div>
<div><dt>Daily gift</dt><dd>1 per day</dd></div>
</dl>
<p class="eh-next"><strong>Unwrapping Days:</strong> December 22 at 12:00 AM ET, December 26 at 8:00 PM ET, and December 31 at 12:00 PM ET.</p>
<div class="eh-cta"><a class="btn eh-btn-main" href="roblox-giftsplosion-2026.html">Read the Giftsplosion 2026 Guide</a><a class="btn eh-btn-alt" href="roblox-items.html?status=event">Browse 32 Event Items</a></div>
</div>
<a class="eh-spot-m" href="roblox-giftsplosion-2026.html" aria-label="Roblox Giftsplosion 2026 guide"><span class="eh-spot-grid">{arts}</span></a>
</section>

<section class="eh-sec" aria-labelledby="eh-live-h">
<h2 id="eh-live-h">Live Holiday &amp; Game Events</h2>
<p>Start here if you want rewards you can still earn today. Giftsplosion 2026 is the Roblox-wide event, while Fischmas 3 and the Adopt Me Christmas update run inside their own games, so you can work on more than one at the same time. The Items hub has a separate Event filter that shows only the Giftsplosion rewards.</p>
<div class="eh-grid">{live}</div>
</section>

<section class="eh-sec" aria-labelledby="eh-how-h">
<h2 id="eh-how-h">How We Cover Roblox Events</h2>
<p>Events change quickly, and early posts about them often mix confirmed details with guesses. We date every event post and say when it was last checked, so you can tell whether a detail is current. A date, reward or requirement is printed as fact only when at least two independent sources agree on it. When sources disagree and none has a majority, the detail is marked as disputed instead of picking one.</p>
<p>When an event ends, its post stays up as a record rather than being deleted, because many seasonal events return the next year with similar quests. Older posts are moved to the archive section below so the current events stay at the top. If you spot an event reward that changed after our last check, send a note through the <a href="contact.html">contact page</a> and the post gets rechecked.</p>
</section>

<section class="eh-sec" aria-labelledby="eh-past-h">
<h2 id="eh-past-h">Past &amp; Archive Events</h2>
<p>These posts cover events that have finished, or coverage written before an event was announced. They are kept for reference and for players comparing this year's holiday events with earlier ones.</p>
<div class="eh-grid eh-grid-arch">{past}</div>
</section>

<p class="eh-more">More to browse: <a href="fisch-events.html">Fisch events timeline</a> · <a href="how-to-get-free-items-roblox.html">Free Roblox items</a> · <a href="roblox-items.html">Roblox Items hub</a> · <a href="guides.html">All blog posts</a></p>
</div>"""


def ld(base):
    items = [(c[0], c[1]) for c in LIVE + PAST]
    return [{"@context": "https://schema.org", "@type": "CollectionPage", "name": H1, "description": DESC,
             "url": base + "tag-events.html", "dateModified": UPDATED_ISO + "T12:30:00-05:00",
             "mainEntity": {"@type": "ItemList", "itemListElement": [
                 {"@type": "ListItem", "position": i + 1, "url": base + h, "name": n} for i, (h, n) in enumerate(items)]}}]


CSS = r"""
/* ===== Events hub (eventshublib.py) ===== */
.eh-lead{max-width:72ch;color:var(--txt)}
.eh-spot{display:grid;gap:0;margin:22px 0 34px;border:1px solid rgba(125,211,252,.45);border-top:4px solid #7dd3fc;border-radius:14px;background:var(--card);overflow:hidden}
.eh-spot-b{padding:20px 20px 22px;min-width:0}
.eh-k{display:flex;align-items:center;gap:8px;margin:0 0 6px;font-size:.8rem;font-weight:600;color:#7dd3fc}
.eh-dot{width:8px;height:8px;border-radius:50%;background:#7dd3fc;flex:none}
.eh-spot h2{margin:0 0 4px;font-size:clamp(1.4rem,3.5vw,1.9rem)}
.eh-dates{margin:0 0 10px;color:var(--mut);font-weight:600}
.eh-spot-b>p{max-width:68ch}
.eh-stats{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin:14px 0}
.eh-stats div{background:var(--bg2);border:1px solid var(--line);border-radius:10px;padding:8px 10px}
.eh-stats dt{font-size:.76rem;color:var(--mut)}
.eh-stats dd{margin:2px 0 0;font-weight:700;font-size:1.15rem;color:#e6f6ff}
.eh-next{font-size:.92rem;color:var(--mut)}
.eh-next strong{color:var(--txt)}
.eh-cta{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}
.eh-cta .btn{display:inline-flex;align-items:center;justify-content:center;padding:10px 16px;border-radius:10px;font-weight:600;text-decoration:none;border:1px solid transparent;text-align:center}
.eh-btn-main{background:#7dd3fc;color:#08263a}
.eh-btn-main:hover{background:#bae6fd;color:#08263a}
.eh-btn-alt{background:transparent;color:#e6f6ff;border-color:rgba(125,211,252,.55)}
.eh-btn-alt:hover{background:rgba(125,211,252,.1);color:#fff}
.eh-spot-m{display:block;padding:18px;background:var(--bg2);border-top:1px solid var(--line)}
.eh-spot-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
.eh-spot-grid img{width:100%;height:auto;aspect-ratio:1;object-fit:contain;border-radius:12px;background:#0e1620;border:1px solid rgba(125,211,252,.35)}
.eh-sec{margin:0 0 34px}
.eh-sec>p{max-width:74ch}
.eh-grid{display:grid;gap:14px;grid-template-columns:1fr;margin-top:14px}
.eh-card{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden;min-width:0}
.eh-art{display:block;background:#0e1620;border-bottom:1px solid var(--line)}
.eh-art img{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover}
.eh-art-sq img{object-fit:contain;aspect-ratio:16/9;padding:6px}
.eh-b{padding:14px 16px 16px}
.eh-b h3{margin:6px 0 6px;font-size:1.05rem;line-height:1.3}
.eh-b h3 a{color:var(--txt);text-decoration:none}
.eh-b h3 a:hover{color:var(--acc)}
.eh-b p{margin:0;color:var(--mut);font-size:.92rem;line-height:1.5}
.eh-st{display:inline-block;padding:2px 8px;border-radius:999px;font-size:.72rem;font-weight:600;border:1px solid var(--line);color:var(--mut)}
.eh-st-live{background:rgba(125,211,252,.14);border-color:rgba(125,211,252,.5);color:#bae6fd}
.eh-card:has(.eh-st-live){border-color:rgba(125,211,252,.4)}
.eh-arch{background:var(--bg2)}
.eh-more{margin-top:10px;color:var(--mut)}
@media(min-width:640px){.eh-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.eh-stats{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media(min-width:900px){.eh-spot{grid-template-columns:minmax(0,7fr) minmax(0,4fr)}.eh-spot-m{display:flex;align-items:center;border-top:0;border-left:1px solid var(--line)}.eh-spot-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.eh-grid{grid-template-columns:repeat(3,minmax(0,1fr))}}
"""

# Giftsplosion 2026 blog post upgrades (quick facts bar, jump links, unwrapping timeline, rewards showcase, table filter).
GIFT_CSS = r"""
/* ===== Giftsplosion 2026 page upgrades (eventshublib.py) ===== */
.gs-snap{margin:18px 0;border:1px solid rgba(125,211,252,.45);border-left:4px solid #7dd3fc;border-radius:12px;background:var(--card);padding:14px 16px}
.gs-facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin:0 0 12px}
.gs-facts div{background:var(--bg2);border:1px solid var(--line);border-radius:10px;padding:8px 10px;min-width:0}
.gs-facts dt{font-size:.74rem;color:var(--mut)}
.gs-facts dd{margin:2px 0 0;font-weight:700;color:#e6f6ff}
.gs-live{display:inline-flex;align-items:center;gap:7px;color:#bae6fd}
.gs-dot{width:8px;height:8px;border-radius:50%;background:#7dd3fc;flex:none}
.gs-jump{display:flex;flex-wrap:wrap;gap:8px}
.gs-jump a{display:inline-flex;align-items:center;padding:7px 12px;border-radius:999px;border:1px solid var(--line);background:var(--bg2);color:var(--txt);font-size:.86rem;font-weight:600;text-decoration:none}
.gs-jump a:hover{border-color:rgba(125,211,252,.6);color:#fff}
.gs-jump a.gs-jump-cta{background:#7dd3fc;border-color:#7dd3fc;color:#08263a}
.gs-jump a.gs-jump-cta:hover{background:#bae6fd;color:#08263a}
.gs-tl{list-style:none;display:grid;grid-template-columns:1fr;gap:10px;margin:14px 0 18px;padding:0}
.gs-tl .gs-tl-i{position:relative;display:flex;flex-direction:column;gap:2px;padding:12px 14px;border:1px solid rgba(125,211,252,.35);border-top:3px solid #7dd3fc;border-radius:10px;background:var(--card);min-width:0}
.gs-tl .gs-tl-start{border-color:var(--line);border-top-color:var(--mut)}
.gs-tl-n{font-size:.72rem;font-weight:600;color:#7dd3fc}
.gs-tl-start .gs-tl-n{color:var(--mut)}
.gs-tl strong{color:var(--txt)}
.gs-tl-d{font-weight:600;color:#e6f6ff}
.gs-tl-t{font-size:.84rem;color:var(--mut)}
.gs-show{margin:16px 0 20px}
.gs-show-h{margin:0 0 4px;font-size:1.1rem}
.gs-show-p{margin:0 0 10px;color:var(--mut);font-size:.9rem}
.gs-rw-list{list-style:none;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:0;padding:0}
.gs-rw a{display:flex;flex-direction:column;gap:3px;height:100%;padding:8px;border:1px solid rgba(125,211,252,.35);border-top:3px solid #7dd3fc;border-radius:10px;background:var(--card);color:var(--txt);text-decoration:none;min-width:0}
.gs-rw a:hover{border-color:#7dd3fc}
.gs-rw img{display:block;width:100%;height:auto;aspect-ratio:1;object-fit:contain;border-radius:8px;background:#0e1620}
.gs-rw-n{font-weight:600;font-size:.86rem;line-height:1.3;overflow-wrap:anywhere}
.gs-rw-g{font-size:.76rem;color:var(--mut);line-height:1.3}
.gs-rw-lamp .gs-rw-g{color:#bae6fd}
.gs-filter{display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px;margin:0 0 10px}
.gs-filter label{font-weight:600;font-size:.9rem}
.gs-filter input{flex:1 1 220px;min-width:0;height:40px;border-radius:10px;border:1px solid var(--hl2,var(--line));background:var(--bg2);color:var(--txt);font:inherit;padding:0 12px}
.gs-filter input:focus-visible{outline:2px solid #7dd3fc;outline-offset:1px}
.gs-filter-n{margin:0;font-size:.84rem;color:var(--mut);flex-basis:100%}
#game-items,#game-quests,#hub-lampshades,#unwrapping-schedule,#daily-wrapping{scroll-margin-top:90px}
@media(min-width:560px){.gs-rw-list{grid-template-columns:repeat(3,minmax(0,1fr))}.gs-facts{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media(min-width:760px){.gs-tl{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media(min-width:1000px){.gs-rw-list{grid-template-columns:repeat(4,minmax(0,1fr))}}
"""

GIFT_JS = r"""(function(){
var box=document.querySelector('.gs-filter');if(!box)return;
var h=document.getElementById('game-items');if(!h)return;
var tbl=null,n=h.nextElementSibling;while(n&&!tbl){if(n.matches&&n.matches('.tw'))tbl=n;else if(n.querySelector)tbl=n.querySelector('.tw');n=n.nextElementSibling;}
if(!tbl)return;
var rows=[].slice.call(tbl.querySelectorAll('tbody tr[data-gs]')),inp=box.querySelector('input'),out=box.querySelector('.gs-filter-n');
box.hidden=false;
function run(){var q=inp.value.trim().toLowerCase(),c=0;rows.forEach(function(r){var ok=!q||r.getAttribute('data-gs').indexOf(q)>-1;r.hidden=!ok;if(ok)c++;});
out.textContent=q?(c?c+' of '+rows.length+' featured games match':'No featured game or item matches that name.'):'';}
inp.addEventListener('input',run);
})();
"""
