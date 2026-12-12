"""Roblox Items landing page (roblox-items.html).

Scope: landing page. The item card grid and the item pages themselves live in itempageslib.py.
Every fact below was checked against at least two independent sources (listed in SOURCES and on the page).
No specific item names, prices or stats are published; prices change, so the page tells readers where to
check the current price instead."""
import html as _h
import itempageslib as IPL
import itemshublib as IH
import datetime as _dt

SLUG = "roblox-items.html"
TITLE = "Roblox Items: Marketplace Prices and How to Get Them"
DESC = ("Learn how the Roblox Marketplace works, what avatar items cost in Robux, and how to get them, including free items and Limiteds. Read the guide now!")
H1 = "Roblox Items: Marketplace Prices and How to Get Them"
SOURCES_CHECKED_HUMAN = "December 10, 2026"
# The hub changes when an item is re-checked or added, and when the hub layout itself changes (IH.HUB_MOD_TZ).
MODIFIED_TZ = max(IPL.LATEST_MOD_TZ, IH.HUB_MOD_TZ, key=lambda s: _dt.datetime.fromisoformat(s))   # dateModified with a timezone
UPDATED_ISO = max(IPL.LATEST_ISO, IH.HUB_MOD_ISO)
UPDATED_HUMAN = IH.D.human(UPDATED_ISO)
PUBLISHED_TZ = "2026-12-09T20:36:00-05:00"
IMAGE_ALT = "Roblox Items landing page on Roblox Guides"

SOURCES = [
    ("The Marketplace (Roblox Support)", "https://en.help.roblox.com/hc/en-us/articles/203313300-The-Marketplace", "categories, search and filters"),
    ("Understanding an item's details page (Roblox Support)", "https://en.help.roblox.com/hc/en-us/articles/206142306-Understanding-an-item-s-details-page", "Limited and Limited U tags"),
    ("Trading on Roblox (Roblox Support)", "https://en.help.roblox.com/hc/en-us/articles/203313310-Trading-on-Roblox", "what Limited and Limited U items are"),
    ("Marketplace overview (Roblox Creator Hub)", "https://create.roblox.com/docs/marketplace", "what the Marketplace sells"),
    ("Marketplace fees and commissions (Roblox Creator Hub)", "https://create.roblox.com/docs/en-us/marketplace/marketplace-fees-and-commissions.md", "price ranges and free Limiteds"),
    ("Ways to Get Robux (Roblox Support)", "https://en.help.roblox.com/hc/en-us/articles/203313200-Ways-to-Get-Robux", "what Robux is and how it is bought"),
    ("Roblox: a guide for parents and carers (Childnet)", "https://www.childnet.com/blog/what-do-i-need-to-know-about-roblox-a-guide-for-parents-and-carers/", "Robux is bought with real money"),
    ("Roblox (Wikipedia)", "https://en.wikipedia.org/wiki/Roblox", "Robux, community-made items, Limited pricing"),
    ("Introducing Home View for Creator Marketplace Web (Roblox Developer Forum)", "https://devforum.roblox.com/t/introducing-home-view-for-creator-marketplace-web/2287902", "the Catalog and Avatar Shop names"),
    ("Marketplace (Roblox Wiki on Fandom)", "https://roblox.fandom.com/wiki/Marketplace", "old names, price rules, free items"),
    ("How to get a free avatar in Roblox (The Spike)", "https://www.thespike.gg/roblox/beginner-guides/how-to-get-free-avatar-roblox", "free-item price filter, equipping"),
    ("Free Roblox Items: How to Get UGC and Free Hair (Golrox)", "https://golrox.com/en/blog/item-gratis-roblox", "free-item price filter, free Limited stock"),
]

CATS = [
    ("Clothing", "Shirts, pants and full outfits that change how your avatar is dressed."),
    ("Accessories", "Hats, hair and other pieces you wear on top of your avatar."),
    ("Heads and bodies", "Character bodies and heads that change what your avatar looks like underneath."),
    ("Animations and emotes", "Animation packs and emotes that change how your avatar moves."),
    ("Limited items", "Collectibles. When Roblox stops selling one, every copy still around belongs to a player, so these items are passed from one player to another."),
    ("Free items", "Items listed at 0 Robux, including some with a fixed number of copies."),
]

PRICE_ROWS = [
    ("Regular items", "A fixed Robux price set by the creator, within the range Roblox allows.", "Open the item's page and buy it while it is on sale."),
    ("Free items", "0 Robux.", "Set the Price filter to 0, open the item and press Get."),
    ("Free items with limited copies", "0 Robux, but only a set number of copies exist.", "Claim one while copies last. Check the item's page first."),
    ("Limited and Limited U", "No fixed price once Roblox stops selling it. Players set the price, and it moves with demand.", "While Roblox still sells it, buy it there. Once it is off sale, the sellers are other players."),
]

CSS = r"""
/* ===== Roblox Items landing (it-) ===== */
.it-p{max-width:70ch;color:#cbd8e3;line-height:1.7;margin:0 0 12px}
.it-p a{color:#fff;font-weight:600}
.it-cats{display:grid;grid-template-columns:1fr;gap:12px;list-style:none;margin:0;padding:0}
.it-cats li{background:var(--card);border:1px solid var(--hl);border-radius:14px;padding:16px 18px;box-shadow:var(--sh)}
.it-cats h3{margin:0 0 6px;font-size:1.02rem;font-weight:800;letter-spacing:-.005em}
.it-cats p{margin:0;color:var(--mut);font-size:.93rem;line-height:1.55}
.it-price{background:var(--card);border:1px solid var(--hl);border-radius:14px;overflow:hidden;margin:6px 0 14px}
.it-price .table-wrap{margin:0;border:0;border-radius:0}
.it-price table{font-size:.93rem}
.it-price th{text-align:left;padding:12px 16px;color:var(--mut);font-size:.78rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;border-bottom:1px solid var(--hl);white-space:nowrap}
.it-price td{padding:14px 16px;vertical-align:top;border-top:1px solid var(--hl);line-height:1.5}
.it-price tr:first-child td{border-top:0}
.it-price td:first-child{font-weight:800;color:#fff;white-space:nowrap}
.it-steps{counter-reset:s;list-style:none;margin:0;padding:0;display:grid;gap:10px;max-width:760px}
.it-steps li{counter-increment:s;position:relative;background:var(--card);border:1px solid var(--hl);border-radius:14px;padding:14px 16px 14px 56px;line-height:1.55;color:#cbd8e3}
.it-steps li:before{content:counter(s);position:absolute;left:16px;top:13px;width:28px;height:28px;border-radius:50%;background:var(--acc);color:var(--ink);font-weight:800;display:flex;align-items:center;justify-content:center;font-size:.9rem}
.it-steps b{color:#fff}
.it-soon{display:flex;gap:14px;align-items:flex-start;background:rgba(255,176,32,.08);border:1px solid rgba(255,176,32,.35);border-radius:14px;padding:16px 18px}
.it-soon b{color:var(--acc2)}
.it-soon p{margin:0;color:#cbd8e3;line-height:1.6}
.it-src{margin:0;padding:0;list-style:none;display:grid;gap:8px;font-size:.9rem;color:var(--mut)}
.it-src a{color:#e6eef5;font-weight:600}
.it-src span{display:block}
.it-ctas{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 0}
@media(min-width:640px){.it-cats{grid-template-columns:repeat(2,1fr)}}
@media(min-width:960px){.it-cats{grid-template-columns:repeat(3,1fr)}}
@media(max-width:620px){.it-price thead{display:none}.it-price table,.it-price tbody,.it-price tr,.it-price td{display:block;width:100%}.it-price tr{padding:12px 16px;border-top:1px solid var(--hl)}.it-price tr:first-child{border-top:0}.it-price td{border:0;padding:4px 0}.it-price td:first-child{white-space:normal;font-size:1rem;padding-bottom:6px}.it-price td[data-l]:before{content:attr(data-l);display:block;font-size:.72rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--mut)}.it-price td[data-l]{padding-bottom:8px}}

/* ===== redesign (ix-): hero, stat tiles, newest strip, help cards, accordions ===== */
body.cxp .it .sx:first-child{margin-top:34px}
.ix-hero{padding:26px 0 24px}
.ix-hero:before{opacity:.38}
.ix-hero:after{background:radial-gradient(520px 260px at 88% 0,rgba(255,176,32,.16),rgba(255,176,32,0) 70%),linear-gradient(90deg,rgba(10,15,20,.97) 0,rgba(10,15,20,.88) 55%,rgba(10,15,20,.7) 100%),linear-gradient(0deg,#0a0f14 0,rgba(10,15,20,0) 38%)}
.ix-hero-in{max-width:880px}
.ix-hero .hh-kicker{margin-bottom:10px}
.ix-hero h1{font-size:clamp(1.65rem,5.4vw,2.5rem);line-height:1.12;margin:0 0 10px;max-width:28ch}
.ix-hero .hh-lede{font-size:1rem;margin:0 0 18px;max-width:52ch}
.ix-search{position:relative;display:flex;gap:8px;max-width:620px;margin:0 0 10px}
.ix-search[hidden]{display:none}
.ix-search input{flex:1;min-width:0;height:54px;background:rgba(10,15,20,.82);border:1px solid var(--hl2);color:var(--txt);border-radius:999px;padding:0 18px 0 48px;font:inherit;font-size:16px;box-shadow:0 8px 24px rgba(0,0,0,.35)}
.ix-search input::placeholder{color:#8ea3b5}
.ix-search input:focus{outline:2px solid var(--acc);border-color:transparent}
.ix-search .ix-si{position:absolute;left:17px;top:17px;color:var(--acc);pointer-events:none}
.ix-search button{height:54px;border:0;border-radius:999px;background:var(--acc);color:var(--ink);font:inherit;font-weight:800;padding:0 22px;cursor:pointer}
.ix-search button:hover{background:var(--acc2)}
.ix-found{margin:0 0 8px;font-size:.9rem;color:#cbd8e3;font-weight:700}.ix-found a{color:var(--acc);margin-left:6px}.ix-found[hidden]{display:none}
.ix-help-line{margin:0;font-size:.88rem;color:var(--mut)}.ix-help-line a{color:#e6eef5;font-weight:700}
.ix-stats{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;list-style:none;margin:18px 0 14px;padding:0;max-width:760px}
.ix-stats a{--sc:var(--acc);display:block;height:100%;padding:12px 14px 12px;border-radius:14px;background:rgba(19,29,40,.78);border:1px solid var(--hl2);border-top:3px solid var(--sc);color:#fff;text-decoration:none;backdrop-filter:blur(6px);transition:transform .16s,border-color .16s}
.ix-stats a:hover{transform:translateY(-2px);border-color:var(--sc)}
.ix-stats .st-free{--sc:#4ade80}.ix-stats .st-paid{--sc:#ffc966}.ix-stats .st-off{--sc:#c4b5fd}
.ix-stats b{display:block;font-size:1.85rem;line-height:1;font-weight:800;letter-spacing:-.02em;color:var(--sc)}
.ix-stats span{display:block;margin-top:5px;font-size:.72rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#b4c4d2}
.ix-hero .hh-meta{margin-top:4px}
.ix-strip{display:flex;gap:10px;list-style:none;margin:0;padding:2px 2px 12px;overflow-x:auto;overscroll-behavior-x:contain;scroll-snap-type:x proximity;scrollbar-width:none;-webkit-overflow-scrolling:touch}
.ix-strip::-webkit-scrollbar{display:none}
.ix-strip li{flex:0 0 138px;scroll-snap-align:start}
.ix-mini{display:flex;flex-direction:column;gap:7px;height:100%;padding:8px 8px 12px;border-radius:14px;background:linear-gradient(180deg,#16212d 0,#101821 100%);border:1px solid rgba(74,222,128,.3);text-decoration:none;color:#fff;transition:border-color .16s,transform .16s}
.ix-mini:hover{border-color:#4ade80;transform:translateY(-2px)}
.ix-mi{display:block;aspect-ratio:1;border-radius:10px;background:radial-gradient(circle at 50% 36%,rgba(74,222,128,.2) 0,rgba(16,24,33,0) 62%),radial-gradient(circle at 50% 40%,#22344a 0,#101821 78%);overflow:hidden}
.ix-mi img{display:block;width:100%;height:100%;object-fit:contain;padding:8%}
.ix-mini b{font-size:.88rem;line-height:1.25;font-weight:800;padding:0 4px;overflow-wrap:anywhere}
.ix-mini .ip-badge{margin:0 4px;font-size:.8rem;padding:2px 9px}
.ix-help{display:grid;gap:14px;margin:44px 0 0}
.ix-hc{padding:20px 20px 18px;border-radius:18px;background:linear-gradient(180deg,#16212d 0,#101821 100%);border:1px solid var(--hl2);border-top:3px solid var(--acc)}
.ix-hc-free{border-top-color:#4ade80}.ix-hc-ltd{border-top-color:#c4b5fd}
.ix-hc h2{margin:0 0 8px;font-size:1.2rem;font-weight:800;letter-spacing:-.01em}
.ix-hc p{margin:0 0 6px;color:#cbd8e3;line-height:1.65}
.ix-hc .it-ctas{margin-top:12px}
.ix-basics{margin-top:48px}
.ix-acc{background:#101821;border:1px solid var(--hl2);border-radius:16px;margin:0 0 10px;overflow:hidden}
.ix-acc summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:14px 18px;min-height:56px}
.ix-acc summary::-webkit-details-marker{display:none}
.ix-acc summary:hover{background:rgba(255,255,255,.03)}
.ix-acc summary:focus-visible{outline:2px solid var(--acc);outline-offset:-2px}
.ix-acc summary h2{margin:0;font-size:1.05rem;font-weight:800;letter-spacing:-.01em}
.ix-acc summary:after{content:"";flex:none;width:9px;height:9px;margin-right:4px;border-right:2px solid var(--acc);border-bottom:2px solid var(--acc);transform:rotate(45deg);transition:transform .2s}
.ix-acc[open] summary:after{transform:rotate(-135deg)}
.ix-acc[open] summary{border-bottom:1px solid var(--hl)}
.ix-acc-b{padding:16px 18px 18px}
.ix-acc-b .sx-intro{margin-top:0}
.ix-acc .it-cats li,.ix-acc .it-steps li,.ix-acc .it-price{background:#16212d}
@media(min-width:640px){.ix-hero{padding:34px 0 30px}.ix-stats{grid-template-columns:repeat(4,minmax(0,1fr))}.ix-strip li{flex-basis:156px}}
@media(min-width:960px){.ix-help{grid-template-columns:1fr 1fr}.ix-strip{flex-wrap:wrap;overflow:visible}.ix-strip li{flex:0 1 calc(12.5% - 9px)}}
@media(min-width:1100px){.it .ip-grid{grid-template-columns:repeat(5,minmax(0,1fr))}}
@media(prefers-reduced-motion:reduce){.ix-stats a,.ix-mini,.ix-acc summary:after{transition:none!important}}

/* ===== v2: Fridge identity (studs, angled edge, showcase, spotlight, rarity glows) ===== */
.ix-hero{position:relative;padding:24px 0 44px;border-bottom:0;clip-path:polygon(0 0,100% 0,100% calc(100% - 24px),0 100%)}
.ix-hero:after{background:radial-gradient(560px 300px at 86% 8%,rgba(167,139,250,.2),rgba(167,139,250,0) 70%),radial-gradient(520px 260px at 96% 90%,rgba(255,176,32,.16),rgba(255,176,32,0) 70%),linear-gradient(90deg,rgba(10,15,20,.97) 0,rgba(10,15,20,.86) 50%,rgba(10,15,20,.62) 100%),linear-gradient(0deg,#0a0f14 0,rgba(10,15,20,0) 30%)}
.ix-hero .wrap{position:relative;z-index:1}
.ix-kick:before{display:none}
.ix-kick{display:inline-flex;align-items:center;gap:10px;padding:0;border:0;background:none;color:var(--acc);font-weight:800;letter-spacing:.14em}
.ix-kick i{display:inline-block;width:11px;height:15px;background:var(--acc);transform:skewX(-14deg);box-shadow:3px 3px 0 rgba(0,0,0,.55)}
.ix-hero h1{text-shadow:0 2px 0 rgba(0,0,0,.4)}
.ix-stats{grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin:16px 0 4px}
.ix-stats a{padding:10px 9px 9px;border-radius:12px;box-shadow:0 4px 0 rgba(0,0,0,.5);transition:transform .12s,box-shadow .12s,border-color .16s}
.ix-stats a:hover{transform:translateY(-2px);box-shadow:0 6px 0 rgba(0,0,0,.5)}
.ix-stats a:active{transform:translateY(3px);box-shadow:0 1px 0 rgba(0,0,0,.5)}
.ix-stats b{font-size:1.75rem;font-weight:900;letter-spacing:-.04em;font-variant-numeric:tabular-nums;text-shadow:2px 2px 0 rgba(0,0,0,.55)}
.ix-stats span{font-size:.64rem;letter-spacing:.07em;margin-top:4px}
.ix-show{list-style:none;margin:10px 0 0;padding:0 0 0 14px;display:flex;justify-content:center;height:104px;pointer-events:none}
.ix-sc{--g:rgba(255,176,32,.45);position:relative;flex:none;width:78px;margin-left:-14px;transform:rotate(var(--r));border-radius:14px;background:linear-gradient(180deg,#1b2938 0,#101821 100%);border:1px solid var(--kc);box-shadow:0 10px 22px rgba(0,0,0,.5),0 0 24px -4px var(--g)}
.ix-sc.ip-k-free{--g:rgba(74,222,128,.5)}.ix-sc.ip-k-limited,.ix-sc.ip-k-offsale{--g:rgba(167,139,250,.6)}
.ix-sci{display:block;aspect-ratio:1;border-radius:13px 13px 0 0;overflow:hidden;background:radial-gradient(circle at 50% 38%,var(--kg) 0,rgba(16,24,33,0) 65%),radial-gradient(circle at 50% 40%,#22344a 0,#101821 80%)}
.ix-sci img{display:block;width:100%;height:100%;object-fit:contain;padding:8%}
.ix-scl{display:none;padding:6px 8px 7px;font-size:.74rem;font-weight:800;color:var(--kc);text-align:center;white-space:nowrap;border-top:1px solid var(--hl)}
.it .sx-h h2:before{content:"";display:inline-block;width:9px;height:1.05em;margin-right:10px;vertical-align:-.14em;background:var(--acc);transform:skewX(-14deg);box-shadow:3px 3px 0 rgba(0,0,0,.5)}
#ix-spot .sx-h h2:before{background:#c4b5fd}#ix-new .sx-h h2:before{background:#4ade80}
.ix-spot-list{display:flex;gap:12px;list-style:none;margin:0;padding:2px 2px 12px;overflow-x:auto;overscroll-behavior-x:contain;scroll-snap-type:x proximity;scrollbar-width:none;-webkit-overflow-scrolling:touch}
.ix-spot-list::-webkit-scrollbar{display:none}
.ix-spot-list li{flex:0 0 268px;scroll-snap-align:start}
.ix-sp{position:relative;display:flex;gap:13px;align-items:center;height:100%;padding:13px 14px 13px 13px;border-radius:16px;background:linear-gradient(135deg,rgba(167,139,250,.22) 0,#101821 62%);border:1px solid rgba(167,139,250,.5);color:#fff;text-decoration:none;overflow:hidden;box-shadow:0 0 28px -10px rgba(167,139,250,.7);transition:transform .16s,border-color .16s}
.ix-sp:hover{transform:translateY(-3px);border-color:#c4b5fd}
.ix-sp:after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(115deg,transparent 36%,rgba(255,255,255,.13) 50%,transparent 64%);transform:translateX(-130%);animation:ix-sheen 6s ease-in-out infinite}
.ix-spot-list li:nth-child(2) .ix-sp:after{animation-delay:1.2s}.ix-spot-list li:nth-child(3) .ix-sp:after{animation-delay:2.4s}.ix-spot-list li:nth-child(4) .ix-sp:after{animation-delay:3.6s}
.ix-rk{position:absolute;top:4px;right:12px;font-size:1.6rem;font-weight:900;letter-spacing:-.04em;color:rgba(255,255,255,.12)}
.ix-spi{flex:none;width:78px;height:78px;border-radius:14px;overflow:hidden;background:radial-gradient(circle at 50% 38%,#4a3f8a 0,#101821 80%)}
.ix-spi img{display:block;width:100%;height:100%;object-fit:contain;padding:7%}
.ix-spb{display:flex;flex-direction:column;align-items:flex-start;gap:3px;min-width:0}
.ix-spt{font-size:.64rem;font-weight:800;letter-spacing:.09em;text-transform:uppercase;color:var(--mut)}
.ix-spn{font-size:.98rem;line-height:1.2;font-weight:800}
.ix-rap{font-size:1.5rem;line-height:1.1;font-weight:900;letter-spacing:-.04em;color:#c4b5fd;font-variant-numeric:tabular-nums;text-shadow:2px 2px 0 rgba(0,0,0,.45)}
.ix-rap small{margin-right:6px;font-size:.62rem;font-weight:800;letter-spacing:.1em;color:var(--mut);text-shadow:none}
#ix-spot .sx-h,#ix-new .sx-h{flex-direction:column;align-items:flex-start;gap:4px}#ix-spot .sx-h h2,#ix-new .sx-h h2{font-size:1.2rem}
.ix-spot-note{margin:4px 0 0;max-width:72ch;color:var(--mut);font-size:.86rem;line-height:1.6}
@keyframes ix-sheen{0%,55%{transform:translateX(-130%)}85%,100%{transform:translateX(130%)}}
@keyframes ix-float{0%,100%{transform:translateY(0) rotate(var(--r))}50%{transform:translateY(-11px) rotate(calc(var(--r) * .6))}}
.ix-hc{clip-path:polygon(0 0,calc(100% - 24px) 0,100% 24px,100% 100%,0 100%);border-right:0}
@media(min-width:640px){#ix-spot .sx-h,#ix-new .sx-h{flex-direction:row;align-items:baseline}#ix-spot .sx-h h2,#ix-new .sx-h h2{font-size:1.35rem}.ix-stats b{font-size:2.35rem}.ix-stats span{font-size:.72rem}.ix-stats a{padding:13px 14px 12px}.ix-spot-list li{flex-basis:290px}}
@media(min-width:960px){
.ix-hero{padding:46px 0 70px}
.ix-hero-in{max-width:560px;min-height:420px}
.ix-show{position:absolute;right:0;top:4px;width:min(490px,44%);height:480px;margin:0;padding:0;display:block}
.ix-show:before{content:"";position:absolute;inset:4% 0;background:radial-gradient(closest-side at 36% 38%,rgba(167,139,250,.34),transparent 72%),radial-gradient(closest-side at 72% 70%,rgba(74,222,128,.2),transparent 72%),radial-gradient(closest-side at 64% 22%,rgba(255,176,32,.22),transparent 72%);filter:blur(8px)}
.ix-sc{position:absolute;left:var(--x);top:var(--y);width:var(--w);margin:0;animation:ix-float 7s ease-in-out var(--d) infinite}
.ix-sc:first-child{z-index:3}
.ix-scl{display:block}
.ix-spot-list{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));overflow:visible}
.ix-spot-list li{flex:none}
}
/* spotlight text fix: stacked card content so names and RAP numbers fit at every width */
.ix-sp{flex-direction:column;align-items:stretch;gap:0;padding:14px 14px 13px}
.ix-rk{position:static;align-self:flex-start;order:-1;margin:0 0 6px;padding:2px 9px 1px;border-radius:999px;font-size:.72rem;line-height:1.4;letter-spacing:.02em;color:#e9e3ff;background:rgba(167,139,250,.2);border:1px solid rgba(196,181,253,.45)}
.ix-spi{align-self:center;width:92px;height:92px;margin:0 0 10px}
.ix-spb{flex:1;width:100%;gap:0}
.ix-spt{display:block}
.ix-spn{display:block;margin:3px 0 0;min-height:2.7em;font-size:1rem;line-height:1.35;text-wrap:balance;overflow-wrap:break-word}
.ix-rap{display:flex;flex-direction:column;align-items:flex-start;gap:1px;margin-top:8px;padding-top:8px;border-top:1px solid rgba(196,181,253,.22);width:100%;font-size:clamp(1.2rem,5.4vw,1.45rem);line-height:1.15;letter-spacing:-.02em;white-space:nowrap}
.ix-rap small{display:block;margin:0}
.ix-sp .ip-dis{margin-top:8px;align-self:flex-start}
.ix-spb:not(:has(.ip-dis)):after{content:"";display:block;height:1.45rem;margin-top:8px}
@media(min-width:960px){.ix-spi{width:84px;height:84px}.ix-spn{font-size:.95rem}.ix-rap{font-size:clamp(1.05rem,1.75vw,1.4rem)}}
@media(min-width:1160px){.ix-spi{width:96px;height:96px}.ix-spn{font-size:1.02rem}}
/* hero pattern: faint offset brick outlines, faded at the edges and behind the text */
.ix-hero>.ix-pat{position:absolute;inset:0;z-index:0;pointer-events:none;background:url("data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='112'%20height='56'%20viewBox='0%200%20112%2056'%3E%3Cpath%20d='M0%20.5H112M0%2028.5H112M.5%200V28M56.5%200V28M28.5%2028V56M84.5%2028V56'%20fill='none'%20stroke='%23c8c2ff'%20stroke-opacity='.045'%20stroke-width='1'/%3E%3C/svg%3E") 0 0/112px 56px;-webkit-mask-image:radial-gradient(ellipse 62% 78% at 8% 38%,#000 0,rgba(0,0,0,.75) 38%,rgba(0,0,0,.28) 70%,transparent 100%),linear-gradient(180deg,transparent 0,#000 14%,#000 78%,transparent 100%);mask-image:radial-gradient(ellipse 62% 78% at 8% 38%,#000 0,rgba(0,0,0,.75) 38%,rgba(0,0,0,.28) 70%,transparent 100%),linear-gradient(180deg,transparent 0,#000 14%,#000 78%,transparent 100%);-webkit-mask-composite:source-in;mask-composite:intersect}
@media(prefers-reduced-motion:reduce){.ix-sc,.ix-sp:after{animation:none!important}.ix-sp:after{display:none}.ix-stats a,.ix-sp{transition:none!important}}
"""


def esc(s):
    return _h.escape(str(s), quote=True)


def _ranked():
    """Limiteds we cover, highest RAP first. RAP is Roblox's own figure and comes from the data file."""
    return sorted([i for i in IPL.ITEMS if i.get("rap")], key=lambda i: -i["rap"])


def _newest_free(n):
    return sorted([i for i in IPL.ITEMS if i["kind"] == "free"], key=lambda i: IH._ts(i["pub"]), reverse=True)[:n]


def _showcase():
    """Decorative collage for the hero: the three highest-RAP Limiteds and the two newest free items, all from the data file."""
    ltd = _ranked()[:3]
    free = _newest_free(2)
    pos = [(ltd[0], "33%", "0%", "178px", "-5deg", "0s"), (ltd[1], "0%", "25%", "146px", "6deg", "-2s"), (ltd[2], "66%", "23%", "140px", "7deg", "-4s"),
           (free[0], "12%", "66%", "114px", "-6deg", "-1s"), (free[1], "50%", "64%", "114px", "5deg", "-3s")]
    cards = "".join(
        f'<li class="ix-sc ip-k-{i["kind"]}" style="--x:{x};--y:{y};--w:{w};--r:{r};--d:{d}"><span class="ix-sci"><img src="{i["img"]}" width="196" height="196" alt="" loading="lazy" decoding="async"></span>'
        f'<span class="ix-scl">{esc(i["badge"])}</span></li>' for i, x, y, w, r, d in pos)
    return f'<ul class="ix-show" aria-hidden="true">{cards}</ul>'


def _spotlight():
    top = _ranked()[:4]
    cards = "".join(
        f'<li><a class="ix-sp" href="{i["slug"]}"><span class="ix-rk">#{n}</span><span class="ix-spi"><img src="{i["img"]}" width="120" height="120" alt="{esc(i["img_alt"])}" loading="lazy" decoding="async"></span>'
        f'<span class="ix-spb"><span class="ix-spt">{esc(i["type_label"])}</span><b class="ix-spn">{esc(i["name"])}</b>'
        f'<span class="ix-rap"><small>RAP</small>{i["rap"]:,}</span>'
        + ('<span class="ip-dis">Value disputed</span>' if i.get("value_disputed") else "") + '</span></a></li>' for n, i in enumerate(top, 1))
    checked = max(i["checked_iso"] for i in top)
    return sec_plain("ix-spot", "Spotlight: highest RAP in our guides",
        f'<ul class="ix-spot-list">{cards}</ul>'
        f'<p class="ix-spot-note">RAP is Roblox\'s own recent average price, worked out from what buyers paid lately. Treat it as a guide rather than a price tag. '
        f'The amber tag marks items where trading sites disagree on value. RAP checked {IH.D.human(checked)}.</p>',
        f'<a class="sx-top" href="{SLUG}?status=offsale#items">All off-sale and Limited items <span aria-hidden="true">\u2192</span></a>')


def body(byline_html):
    cats = "".join(f'<li><h3>{esc(n)}</h3><p>{esc(d)}</p></li>' for n, d in CATS)
    rows = "".join(f'<tr><td>{esc(a)}</td><td data-l="How the price works">{esc(b)}</td><td data-l="How you get it">{esc(c)}</td></tr>' for a, b, c in PRICE_ROWS)
    src = "".join(f'<li><a href="{esc(u)}" rel="nofollow noopener" target="_blank">{esc(t)}</a><span>Used for: {esc(w)}</span></li>' for t, u, w in SOURCES)

    def acc(i, h, inner, open_=False):
        return (f'<details class="ix-acc" id="{i}"{" open" if open_ else ""}><summary><h2 id="{i}-h">{h}</h2></summary>'
                f'<div class="ix-acc-b">{inner}</div></details>')

    # Every number in the hero comes from the item data, so it moves when an item is added.
    grp = {g: sum(1 for i in IPL.ITEMS if IH.GROUP_OF[i["kind"]] == g) for g in ("free", "paid", "offsale")}
    stats = (f'<ul class="ix-stats" aria-label="Item counts">'
             f'<li><a class="st-all" href="{SLUG}#items" aria-label="{len(IPL.ITEMS)} item guides"><b>{len(IPL.ITEMS)}</b><span>Guides</span></a></li>'
             f'<li><a class="st-free" href="{SLUG}?status=free#items" aria-label="{grp["free"]} free items"><b>{grp["free"]}</b><span>Free</span></a></li>'
             f'<li><a class="st-paid" href="{SLUG}?status=paid#items" aria-label="{grp["paid"]} paid items"><b>{grp["paid"]}</b><span>Paid</span></a></li>'
             f'<li><a class="st-off" href="{SLUG}?status=offsale#items" aria-label="{grp["offsale"]} off-sale and Limited items"><b>{grp["offsale"]}</b><span>Off sale</span></a></li></ul>')
    hero = f"""<section class="hh ix-hero" id="top"><span class="ix-pat" aria-hidden="true"></span><div class="wrap">{{CRUMBS}}<div class="ix-hero-in">
<p class="hh-kicker ix-kick"><i aria-hidden="true"></i>Fridge's Roblox items hub</p>
<h1>{esc(H1)}</h1>
<p class="hh-lede">Every Roblox item we have a guide for, in one searchable list. Open an item to see its ID, its price or RAP and the steps to get it.</p>
<form class="ix-search" role="search" action="#items" onsubmit="return false" data-scroll data-js hidden><label class="skip" for="ih-q">Search items</label>
<svg class="ix-si" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
<input id="ih-q" class="ih-qin" type="search" placeholder="Search by item name or type" autocomplete="off" enterkeyhint="search"><button type="submit">Search</button></form>
<p class="ix-found" data-js hidden><span class="ih-fn"></span> <a href="#items">View results \u2193</a></p>
<p class="ix-help-line">New to the Marketplace? <a href="#how">Read how prices and Robux work</a>.</p>
{stats}
<p class="hh-meta">{byline_html}</p>
</div>{_showcase()}</div></section>"""
    newest = sorted([i for i in IPL.ITEMS if i["kind"] == "free"], key=lambda i: IH._ts(i["pub"]), reverse=True)[:8]
    mini = "".join(f'<li><a class="ix-mini" href="{i["slug"]}"><span class="ix-mi"><img src="{i["img"]}" width="96" height="96" alt="{esc(i["img_alt"])}" loading="lazy" decoding="async"></span>'
                   f'<b>{esc(i["name"])}</b><span class="ip-badge ip-free">Free</span></a></li>' for i in newest)
    strip = sec_plain("ix-new", "Fresh from Fridge: newest free items",
        f'<ul class="ix-strip">{mini}</ul>', f'<a class="sx-top" href="{SLUG}?status=free#items">See all {grp["free"]} free items <span aria-hidden="true">\u2192</span></a>')
    spot = _spotlight()
    items = IH.hub_browse(1)
    helpcards = ('<div class="ix-help">'
        '<article class="ix-hc ix-hc-free" id="free"><h2>Getting items for free</h2>'
        '<p>Plenty of items cost nothing. Choose 0 as the price in the Marketplace filters to hide everything that costs Robux. To see only items made by Roblox, pick Roblox in the creator filter. '
        'Free items from community creators sometimes come in a limited number of copies, so they can sell out.</p>'
        '<div class="it-ctas"><a class="btn" href="how-to-get-free-items-roblox.html">How to get free items on Roblox</a><a class="btn ghost" href="how-to-get-free-items-in-roblox.html">Our November free items guide</a>'
        '<a class="btn ghost" href="roblox-promo-codes.html">Roblox promo codes</a></div></article>'
        '<article class="ix-hc ix-hc-ltd" id="offsale"><h2>Getting items that are off sale</h2>'
        '<p>Some items you want are no longer sold by Roblox. A Limited or Limited U can still be bought from another player or won in a trade, while a plain off-sale item only returns if Roblox brings it back. Our guide explains resellers, RAP, trading rules, event items and the scams to avoid.</p>'
        '<div class="it-ctas"><a class="btn" href="how-to-get-off-sale-roblox-items.html">How to get off-sale Roblox items</a></div></article></div>')
    how = acc("how", "How the Marketplace works",
        '<p class="it-p">The Marketplace is Roblox\'s store for avatar items. Roblox used the names Catalog and Avatar Shop for it in the past, and its web address still uses the word catalog. '
        'You can open it on the Roblox website or in the app, browse by category or search by keyword, then narrow the results with filters such as price and creator.</p>'
        '<p class="it-p">Roblox makes some items, and community creators make many others. Players often call the community-made ones UGC items. '
        'Selecting an item opens its own page, where you can see the price before you decide.</p>', True)
    found = acc("found", "What you can find", f'<p class="sx-intro">The main kinds of items in the Marketplace. For specific items, see our item guides above.</p><ul class="it-cats">{cats}</ul>')
    cost = acc("cost", "What items cost",
        '<p class="it-p">Items are bought with Robux, Roblox\'s virtual currency. You buy Robux with real money. '
        'The price depends on the kind of item:</p>'
        f'<div class="it-price"><div class="table-wrap"><table><thead><tr><th scope="col">Type</th><th scope="col">How the price works</th><th scope="col">How you get it</th></tr></thead><tbody>{rows}</tbody></table></div></div>'
        '<p class="it-p">Because prices and stock change, always read the price on the item\'s own page before you buy. Our item guides show the date each price was checked.</p>')
    steps = acc("get", "How to get an item",
        '<ol class="it-steps">'
        '<li><b>Open the Marketplace.</b> Go to the Marketplace on the Roblox website or in the app.</li>'
        '<li><b>Find the item.</b> Pick a category or search by keyword, then use the filters to narrow the list by price or creator.</li>'
        '<li><b>Check the item page.</b> Make sure the item type and the price are what you expect, and look for a Free label if you want a free item.</li>'
        '<li><b>Buy it or press Get.</b> Paid items use Buy and need enough Robux. Free items use Get. Read the confirmation screen before you confirm.</li>'
        '<li><b>Wear it.</b> Your new item is in your inventory, and you put it on your avatar in the Avatar Editor.</li></ol>')
    srcs = acc("sources", "Sources",
        f'<p class="sx-intro">Each fact in the Marketplace guide above was checked on {SOURCES_CHECKED_HUMAN} against at least two sources. Item prices are checked per item, and each item page shows its own date. Facts that only one source reported were left out.</p><ul class="it-src">{src}</ul>')
    basics = ('<section class="sx ix-basics" aria-labelledby="ix-basics-h"><div class="sx-h"><h2 id="ix-basics-h">Marketplace basics</h2>'
              '<a class="sx-top" href="#top">Back to top <span aria-hidden="true">\u2191</span></a></div>'
              '<p class="sx-intro">New here? These short sections explain how the store works, what things cost and how to get an item. Tap a heading to open it.</p>'
              f'{how}{cost}{steps}{found}{srcs}</section>')
    also = '<p class="sx-also" style="margin-top:28px">More from Roblox Guides: <a href="roblox-codes-november-2026.html">all game codes</a> · <a href="guides.html">all guides</a> · <a href="games.html">every game</a></p>'
    main = f'<div class="wrap it">{spot}{strip}{items}{helpcards}{basics}{also}</div>'
    return hero + main


def sec_plain(i, h, inner, link=""):
    return (f'<section class="sx" id="{i}" aria-labelledby="{i}-h"><div class="sx-h"><h2 id="{i}-h">{h}</h2>{link}</div>{inner}</section>')


def word_count(html_body):
    import re
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", html_body, flags=re.S)
    t = _h.unescape(re.sub(r"<[^>]+>", " ", t))
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", t))
