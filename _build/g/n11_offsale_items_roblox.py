import itempageslib as IPL

NOW_TZ = "2026-12-12T12:45:00-05:00"

def _n(v):
    return f"{int(v):,}"

def _L(slug):
    it = IPL.BY_KEY[slug]
    return f'<a href="roblox-item-{slug}.html">{it["name"]}</a>'

_ROWS = [
    ("headless-horseman", "Seasonal bundle from Roblox, not a Limited"),
    ("valkyrie-helm", "Limited hat"),
    ("dominus-empyreus", "Limited U hat"),
    ("sparkle-time-fedora", "Limited hat"),
    ("the-classic-roblox-fedora", "Limited hat"),
    ("super-super-happy-face", "Limited U face"),
    ("korblox-deathspeaker", "Roblox bundle, not a Limited"),
]

def _price_cell(it):
    if it["status_id"] == "off-sale":
        return f'Last price {_n(it["last_price_robux"])} Robux'
    if it["status_id"] == "paid":
        return f'Still on sale for {_n(it["price_robux"])} Robux'
    cell = f'RAP {_n(it["rap"])}'
    if it.get("value_disputed"):
        cell += ' · <span class="os-dis">trading value disputed</span>'
    elif it.get("value"):
        cell += f' · trading value {_n(it["value"])}'
    return cell

def _table():
    rows = []
    for slug, kind in _ROWS:
        it = IPL.BY_KEY[slug]
        rows.append(f'<tr><td>{_L(slug)}</td><td>{kind}</td><td>{it["status"]}</td><td>{_price_cell(it)}</td><td>{it["checked_human"]}</td></tr>')
    return ('<div class="table-wrap"><table><caption>Seven items from our Roblox items hub, read from the same data file as the item pages</caption>'
            '<thead><tr><th>Item</th><th>What it is</th><th>Status</th><th>Price signal</th><th>Checked</th></tr></thead><tbody>'
            + "".join(rows) + '</tbody></table></div>')

_BODY = """
<p class="lead">Here is <strong>how to get off-sale Roblox items</strong>: first find out which kind you are chasing. If it is a Limited or a Limited U, you can still buy a copy from another player's listing or win one in a trade. If it is an ordinary off-sale item, only Roblox decides whether it ever comes back. This guide covers both routes, the event and promo-code items, the scams that target people hunting for rare items, and a short safety checklist.</p>

<h2 id="meaning">What "off sale" means on Roblox</h2>
<p>An off-sale item is one that Roblox or its creator is not selling right now. The quickest test is the item's details page: Roblox's help page says a faded Buy button means the item is not for sale at the moment. Anyone who already bought the item keeps it, so the supply simply stops growing.</p>
<p>The label does not tell you why the item stopped selling or whether it will return. Rotrail makes the same point: off sale only means the item is unavailable through the normal route, and you cannot conclude anything else from the tag alone. That is why the next step matters so much, because what you can do about an off-sale item depends on its type.</p>

<h2 id="kinds">Limited, Limited U and plain off-sale items</h2>
<p>In Roblox's wording, a Limited is a collectible avatar item. It goes through a normal sale period first, then leaves the shop, and from that point copies change hands only between players. It comes in two types:</p>
<ul>
<li><strong>Limited:</strong> sold normally for a while with no fixed copy count, then collectible once it leaves the shop.</li>
<li><strong>Limited U ("Unique"):</strong> a capped print run, where every copy carries its own serial, so you can see exactly which one you hold, for example #45 out of 100.</li>
</ul>
<p>Everything else that goes off sale is a plain item. A plain item cannot be resold or traded, because Roblox's help pages say only Limited and Limited U items can be resold, and only Roblox-made Limiteds can be traded. If the item you want is plain and off sale, nobody can sell it to you, and anyone who claims otherwise is selling you a scam or a lookalike.</p>
<p>Community-made Limiteds (UGC Limiteds) are a third group. They can be resold on the item page, but TimeSaver and RBXInvest both note that they cannot go into a trade. Roblox's details page ties trading to the Tradable field and the Limited tags, so an item without those tags is not something you can buy from players, whatever a seller says.</p>

<h2 id="examples">Real examples from our items hub</h2>
<p>Here are seven items we track, each linked to its own page. The numbers below come straight from the same data file that feeds those pages, so they stay in step with the item pages instead of being retyped here. Open the page for the full notes and sources.</p>
@@TABLE@@
<p>Two lessons stand out. First, the seasonal bundle and the Limiteds are very different things even though all of them can be "off sale": the bundle returns on Roblox's schedule, while the Limiteds only move between players. Second, the Korblox bundle is a handy reminder to check before you hunt. It is still sold by Roblox, so there is no reason to pay a reseller for a lookalike. Where the trading sites disagree about an item's worth, we show it in amber as disputed and do not pick a side.</p>

<h2 id="resellers">Step 1: buy off-sale items from a reseller</h2>
<p>This is the simplest way to get a Limited or Limited U that is off sale, and it works for any account. You do not need a subscription to buy, only to resell later.</p>
<ol class="steps">
<li>Open the item's details page and confirm it carries the <strong>Limited</strong> or <strong>Limited U</strong> tag and that the Tradable field says Yes.</li>
<li>Look at the price shown. For a Limited that Roblox no longer sells, that price is the cheapest listing a player is asking right now.</li>
<li>Scroll to the <strong>Resellers</strong> list, which runs from the lowest price to the highest, and look at the <strong>Price Chart</strong> (30, 90 or 180 days) to see whether the listing is fair.</li>
<li>Press <strong>Buy</strong> and read the confirmation. Roblox says purchases are final and it cannot refund them after you confirm.</li>
</ol>
<p>Roblox also limits how fast you can grab Limiteds. Creator Hub and RBXInvest both give the same rate limits: 9 successful purchases per minute and one purchase request every 2 seconds per item. Expect scarce items to have few or no listings, and expect the cheapest copy to change through the day.</p>
<p><strong>Holding periods.</strong> A copy you buy is locked for a while before you can resell it. Roblox's current help page only says "up to 30 days." Roblox's 2023 announcement is more specific: up to 7 days after a resale purchase and up to 2 days after a trade, with the 30-day figure reserved for the first sale of a UGC Limited. RBXInvest lays out the same split. We use the specific numbers and treat 30 days as the ceiling.</p>

<h2 id="rap">How RAP works and why it is not a price tag</h2>
<p>RAP stands for Recent Average Price. Rolimon's explains that a Limited starts with a RAP of 0, the first sale sets it, and later sales nudge it. Its formula adds a tenth of the gap between the latest sale and the current RAP, and RBXInvest describes the same slow nudge. Vexu points out that Roblox has not published the formula, so read "one tenth" as a very close description and not a promise.</p>
<p>Because a rare item sells so seldom, RAP can be badly out of date. That is the reason the Dominus Empyreus row above looks odd: its trading value is far from its RAP, since its last sales are years apart. Trading sites therefore publish a separate "value," a community estimate of what an item can be traded for. Those sites do not always agree, which is why we flag it as disputed on several item pages. Vexu adds a warning worth remembering: buying at the peak of a RAP spike is one of the easiest ways to lose value. For buying, the live reseller price is the number that matters.</p>

<h2 id="trading">Step 2: trade for the item</h2>
<p>Trading only applies to Limiteds that Roblox itself created. The help page lists what both players need before a trade can be sent, accepted or countered:</p>
<ul>
<li>A completed age check, for everyone.</li>
<li>Roblox Plus for unlimited trading, or a free trade left over: Roblox says non-subscribers get 2 free trades each month.</li>
<li>Trading and inventory visibility switched on in Account Settings under Privacy and content restrictions.</li>
<li>A supported region, as Roblox says trading is currently unavailable in South Korea.</li>
</ul>
<p><strong>Plus replaced Premium.</strong> Roblox stopped selling Premium on April 30, 2026, and Roblox Plus took its place at about $4.99 a month, according to TimeSaver and RBXInvest. People who already had Premium can keep it, and Roblox says they can still trade and resell. A note on conflicts: Roblox's own fraud page still says "Premium members," but its trading page is newer and says Plus, so we follow the trading page.</p>
<p><strong>Free trades.</strong> Roblox's current wording gives two free trades a month with no mention of a country limit, and a December 2026 report agrees. Two trackers from October said free trades were for the United States only. We go with Roblox's wording, so if the option is missing for you, check your own account settings first.</p>
<p>To start a trade, open the other player's profile, use the three-dot menu and choose Trade Items, then build your offer and request. You can add Robux to even things out, but Roblox takes a 30% fee from it, and the Robux you add cannot be more than half the value of the items you offer. Trades are final, so Roblox will not reverse one. Turn on the <strong>Trade quality filter</strong> in the same settings screen to hide offers that look lopsided.</p>

<h2 id="return">Will an off-sale item ever come back?</h2>
<p>Sometimes, but only on Roblox's own timetable. The clearest case is the Headless Horseman bundle: Endgame and Tesoro both report that it returns around the first days of October each year and leaves in early November, and Roblox does not announce the end date. Our item page shows its 2026 run. Neither source treats a return as guaranteed, and Gaming Endsights says returns of past seasonal items are the exception rather than the rule. Because the Horseman is not a Limited, it can never be resold, so waiting for the next season is the only legitimate route.</p>
<p>For Limiteds the answer is different. They are already past the point of being sold by Roblox, so the practical question is price, not timing.</p>

<h2 id="events">Event and promo-code items</h2>
<p>Roblox's support page on promotional items lists holidays, special events, contests and promotions as the ways these items are handed out, and says some may go on sale later. Gaming Endsights describes the usual ways an event item is awarded: a quest chain, an event shop, a timed drop, or a stock-limited release. Items already in your inventory stay yours after an event, but unclaimed rewards and leftover event currency are usually lost.</p>
<p>Promo codes follow the same pattern. Roblox says codes may expire or work only for a short time, and Levvvel keeps a separate list of expired ones. If you hear about a code, redeem it quickly on Roblox's official redeem page, and check our <a href="roblox-promo-codes.html">Roblox promo codes</a> page rather than a random list.</p>
<p>Some items can only be claimed inside one experience. Rotrail separates experience-only availability from a normal off-sale item, and Gaming Endsights lists stock-limited drops that vanish once the stock is gone, so read the game's own page before assuming an item is lost. For free examples, read our guide on <a href="how-to-get-free-items-roblox.html">how to get free items on Roblox</a>.</p>

<h2 id="scams">Scams that target off-sale hunters</h2>
<p>Rare items attract fake offers, so assume any shortcut is a trap. Roblox says plainly that free Robux, subscriptions or valuable items are a scam and that there is no trick or generator for them. These are the patterns to watch for:</p>
<ul>
<li><strong>"Free off-sale item" generators and glitch videos.</strong> Tesoro warns about sites that ask for a login and "tutorials" that tell you to run a script or paste something into your browser. Roblox's help page calls such offers an attempt to steal your account.</li>
<li><strong>Lookalike login pages.</strong> MyConsumer lists fake giveaway messages whose link has extra letters or an odd ending, and Roblox says to enter your password only on the real Roblox login page.</li>
<li><strong>Chat and Discord bait.</strong> MyConsumer describes a promise of a free Limited or a fake trade bot sent through Discord or group chat, with a lookalike link at the end. Roblox's own advice is to avoid suspicious links that leave the site.</li>
<li><strong>Trust-me trades.</strong> Roblox lists deals where one person must go first, "borrowing" an account or item, and paying for accounts, groups or real money through trades. It cannot return anything lost outside the official Trade feature.</li>
</ul>

<h2 id="safety">Safety checklist before you spend or trade</h2>
<p>The short version of how to get off-sale Roblox items without losing your account is to stay inside Roblox's own buying and trading tools. Use this list before every purchase or offer.</p>
<ul>
<li>Type the address yourself and log in only on the real Roblox site.</li>
<li>Turn on 2-Step Verification in your account settings under the Security tab.</li>
<li>Check the item's Tradable field and the Price Chart before buying.</li>
<li>Never send first, never lend an item and never pay outside Roblox.</li>
<li>Use the trade quality filter, and report scammers with Report Abuse.</li>
<li>If a deal feels urgent, stop. Pressure is the scammer's main tool.</li>
</ul>
<p class="callout warn"><strong>Heads up:</strong> never share your password or a verification code, even with someone who claims to be Roblox staff or a trader you trust.</p>
"""

G = dict(

slug="how-to-get-off-sale-roblox-items",
title="How to Get Off-Sale Roblox Items (2026 Guide)",
h1="How to Get Off-Sale Roblox Items in 2026: Resell, Trade and Avoid Scams",
desc="Learn how to get off-sale Roblox items: buy Limiteds from resellers, trade safely, understand RAP, spot scams and see when items return. Read the guide!",
cat="Guides", game="Roblox", date="2026-12-12", modified="2026-12-12", videos=[],
ld_type="Article",
published_tz=NOW_TZ, modified_tz=NOW_TZ,
kw_primary="how to get off-sale roblox items",
kw_secondary=["off sale roblox items","how to buy offsale items roblox","roblox limiteds","roblox rap","roblox trading requirements","roblox offsale scams"],
related=["how-to-get-free-items-roblox","roblox-promo-codes","how-to-get-free-items-in-roblox","roblox-gift-card-guide"],
body=_BODY.replace("@@TABLE@@", _table()),
image_alt="How to get off-sale Roblox items guide cover from Roblox Guides",
sources=[
("Trading on Roblox (Roblox Support)","https://en.help.roblox.com/hc/en-us/articles/203313310-Trading-on-Roblox"),
("Understanding an item's details page (Roblox Support)","https://en.help.roblox.com/hc/en-us/articles/206142306-Understanding-an-item-s-details-page"),
("How to sell items (Roblox Support)","https://en.help.roblox.com/hc/en-us/articles/203313260-How-to-sell-items"),
("How to avoid trading scams (Roblox Support)","https://en.help.roblox.com/hc/en-us/articles/203312390-How-to-avoid-trading-scams"),
("Roblox Plus (Roblox Support)","https://en.help.roblox.com/hc/en-us/articles/47967913158164-Roblox-Plus"),
("Roblox Premium Membership (Roblox Support)","https://en.help.roblox.com/hc/en-us/articles/360024256251-Roblox-Premium-Membership"),
("How Do I Get Promotional or Contest Items? (Roblox Support)","https://en.help.roblox.com/hc/en-us/articles/203313270-How-Do-I-Get-Promotional-or-Contest-Items"),
("How Do I Redeem a Promo Code? (Roblox Support)","https://en.help.roblox.com/hc/en-us/articles/360029650831-How-Do-I-Redeem-a-Promo-Code"),
("Free Robux or Subscription Generators (Roblox Support)","https://en.help.roblox.com/hc/en-us/articles/204262550-Free-Robux-or-Subscription-Generators"),
("Add 2-Step Verification to Your Account (Roblox Support)","https://en.help.roblox.com/hc/en-us/articles/212459863-Add-2-Step-Verification-to-Your-Account"),
("Updates to Item Holding Periods (Roblox Developer Forum, July 2023)","https://devforum.roblox.com/t/updates-to-item-holding-periods-marketplace/2468674"),
("Marketplace fees and commissions, purchase rate limits (Roblox Creator Hub)","https://create.roblox.com/docs/marketplace/marketplace-fees-and-commissions"),
("How to Trade on Roblox (TimeSaver)","https://timesaver.gg/blog/how-to-trade-on-roblox"),
("How to buy a Roblox Limited (RBXInvest)","https://rbxinvest.com/articles/how-to-buy-a-roblox-limited"),
("Roblox Limited holding periods (RBXInvest)","https://rbxinvest.com/articles/roblox-limited-holding-periods"),
("Trade Roblox Limiteds without Roblox Plus (RBXInvest)","https://rbxinvest.com/articles/trade-roblox-limiteds-without-roblox-plus"),
("Roblox trading terms guide, RAP (Rolimon's)","https://www.rolimons.com/article/roblox-trading-terms-guide"),
("What is RAP in Roblox (Vexu)","https://www.vexu.gg/guides/what-is-rap-roblox"),
("What do off sale and sold out mean on Roblox (Rotrail)","https://rotrail.net/blog/roblox-item-off-sale-sold-out"),
("Roblox Headless Horseman (Endgame Tools)","https://endgametools.com/en/roblox/news/roblox-headless-horseman"),
("How to get Headless on Roblox (Tesoro)","https://tesoro.gg/blog/how-to-get-headless-roblox"),
("Roblox seasonal events explained (Gaming Endsights)","https://endsights.com/roblox-seasonal-event-items"),
("Roblox promo codes (Levvvel)","https://levvvel.com/roblox/promo-codes/"),
("How to spot fake Roblox Limited item scams (MyConsumer)","https://myconsumerfinance.com/guides/how-to-spot-fake-roblox-limited-item-scams/"),
],
faq=[
("How do I get an off-sale item on Roblox?","If it is a Limited or Limited U, buy the cheapest copy from the Resellers list on its details page, or trade for it. If it is a plain off-sale item, only Roblox can bring it back, and nobody can sell it to you."),
("Can I buy off-sale items without Roblox Plus?","Yes for buying. RBXInvest says buying a Limited needs only a Roblox account and enough Robux. Reselling needs Plus or legacy Premium, and trading needs Plus unless you still have one of the 2 free monthly trades."),
("What is RAP on Roblox?","RAP means Recent Average Price. It starts at 0, the first sale sets it, and later sales move it a small step. It follows past sales, so use the live reseller price when you buy."),
("Do off-sale items come back?","Some seasonal Roblox bundles return on Roblox's own schedule, such as the Headless Horseman each October. Roblox does not announce dates ahead, and Gaming Endsights says returns are the exception."),
("Can I get an off-sale item for free?","No. Roblox's help center treats every promise of free Robux, memberships or rare items as a scam, so stay away from generators, glitch videos and anyone who wants your password."),
("Is it safe to trade for off-sale items?","It is safe only inside Roblox's official Trade feature. Never send first, never pay outside Roblox and turn on the trade quality filter."),
],
)
