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
    ("Limited items", "Collectible items. Once Roblox no longer sells one, the only copies left are the ones players already own, and those change hands between players."),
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
body.cxp .it .sx:first-child{margin-top:34px}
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
"""


def esc(s):
    return _h.escape(str(s), quote=True)


def body(byline_html):
    cats = "".join(f'<li><h3>{esc(n)}</h3><p>{esc(d)}</p></li>' for n, d in CATS)
    rows = "".join(f'<tr><td>{esc(a)}</td><td data-l="How the price works">{esc(b)}</td><td data-l="How you get it">{esc(c)}</td></tr>' for a, b, c in PRICE_ROWS)
    src = "".join(f'<li><a href="{esc(u)}" rel="nofollow noopener" target="_blank">{esc(t)}</a><span>Used for: {esc(w)}</span></li>' for t, u, w in SOURCES)
    def sec(i, h, inner, top=True):
        return (f'<section class="sx" id="{i}" aria-labelledby="{i}-h"><div class="sx-h"><h2 id="{i}-h">{h}</h2>'
                f'<a class="sx-top" href="#top">Back to top <span aria-hidden="true">\u2191</span></a></div>{inner}</section>')
    hero = f"""<section class="hh" id="top"><div class="wrap">{{CRUMBS}}<div class="hh-in" style="max-width:720px">
<p class="hh-kicker">Roblox items · Marketplace basics</p>
<h1>{esc(H1)}</h1>
<p class="hh-lede">The Roblox Marketplace is the store where players buy clothing, accessories and other items for their avatars. This page explains how it works, how prices in Robux work, and the ways to get an item, including free ones.</p>
<p class="cx-note"><strong>{len(IPL.ITEMS)} item guides, one place.</strong> Search the list below, filter it by free, paid or off sale, sort it, or open a category such as hats, hair or emotes. Every item page shows the date its price was checked.</p>
<p class="hh-meta">{byline_html}</p>
</div></div></section>"""
    how = sec("how", "How the Marketplace works",
        '<p class="it-p">The Marketplace is Roblox\'s store for avatar items. Roblox used the names Catalog and Avatar Shop for it in the past, and its web address still uses the word catalog. '
        'You can open it on the Roblox website or in the app, browse by category or search by keyword, then narrow the results with filters such as price and creator.</p>'
        '<p class="it-p">Roblox makes some items, and community creators make many others. Players often call the community-made ones UGC items. '
        'Selecting an item opens its own page, where you can see the price before you decide.</p>')
    found = sec("found", "What you can find", f'<p class="sx-intro">The main kinds of items in the Marketplace. For specific items, see our item guides above.</p><ul class="it-cats">{cats}</ul>')
    cost = sec("cost", "What items cost",
        '<p class="it-p">Items are bought with Robux, Roblox\'s virtual currency. You buy Robux with real money. '
        'The price depends on the kind of item:</p>'
        f'<div class="it-price"><div class="table-wrap"><table><thead><tr><th scope="col">Type</th><th scope="col">How the price works</th><th scope="col">How you get it</th></tr></thead><tbody>{rows}</tbody></table></div></div>'
        '<p class="it-p">Because prices and stock change, always read the price on the item\'s own page before you buy. Our item guides show the date each price was checked.</p>')
    steps = sec("get", "How to get an item",
        '<ol class="it-steps">'
        '<li><b>Open the Marketplace.</b> Go to the Marketplace on the Roblox website or in the app.</li>'
        '<li><b>Find the item.</b> Pick a category or search by keyword, then use the filters to narrow the list by price or creator.</li>'
        '<li><b>Check the item page.</b> Make sure the item type and the price are what you expect, and look for a Free label if you want a free item.</li>'
        '<li><b>Buy it or press Get.</b> Paid items use Buy and need enough Robux. Free items use Get. Read the confirmation screen before you confirm.</li>'
        '<li><b>Wear it.</b> Your new item is in your inventory, and you put it on your avatar in the Avatar Editor.</li></ol>')
    free = sec("free", "Getting items for free",
        '<p class="it-p">Plenty of items cost nothing. Choose 0 as the price in the Marketplace filters to hide everything that costs Robux. To see only items made by Roblox, pick Roblox in the creator filter. '
        'Free items from community creators sometimes come in a limited number of copies, so they can sell out.</p>'
        '<p class="it-p">Our existing guides cover the free methods in detail:</p>'
        '<div class="it-ctas"><a class="btn" href="how-to-get-free-items-roblox.html">How to get free items on Roblox</a><a class="btn ghost" href="how-to-get-free-items-in-roblox.html">Our November free items guide</a>'
        '<a class="btn ghost" href="roblox-promo-codes.html">Roblox promo codes</a></div>')
    offsale = sec("offsale", "Getting items that are off sale",
        '<p class="it-p">Some items you want are no longer sold by Roblox. A Limited or Limited U can still be bought from another player or won in a trade, while a plain off-sale item only returns if Roblox brings it back. Our guide explains resellers, RAP, trading rules, event items and the scams to avoid.</p>'
        '<div class="it-ctas"><a class="btn" href="how-to-get-off-sale-roblox-items.html">How to get off-sale Roblox items</a></div>')
    items = IH.hub_browse(1) + sec("categories", "Browse by category",
        '<p class="sx-intro">Each category has its own page with a short guide to that kind of item and every item we cover in it.</p>' + IH.category_grid())
    srcs = sec("sources", "Sources",
        f'<p class="sx-intro">Each fact in the Marketplace guide above was checked on {SOURCES_CHECKED_HUMAN} against at least two sources. Item prices are checked per item, and each item page shows its own date. Facts that only one source reported were left out.</p><ul class="it-src">{src}</ul>')
    also = '<p class="sx-also" style="margin-top:28px">More from Roblox Guides: <a href="roblox-codes-november-2026.html">all game codes</a> · <a href="guides.html">all guides</a> · <a href="games.html">every game</a></p>'
    main = f'<div class="wrap it">{items}{how}{found}{cost}{steps}{free}{offsale}{srcs}{also}</div>'
    return hero + main


def word_count(html_body):
    import re
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", html_body, flags=re.S)
    t = _h.unescape(re.sub(r"<[^>]+>", " ", t))
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", t))
